#!/usr/bin/env python3
"""Linter determinista y auto-corrector de doctrina Olimpo (0 tokens LLM) para Reformas-Ecuador."""

from __future__ import annotations

import argparse
from datetime import datetime
import difflib
import json
import math
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[2]

INLINE_CODE_RE = re.compile(r"(`[^`\n]*`)")
UNESCAPED_DOLLAR_RE = re.compile(r"(?<!\\)\$")
CURRENCY_DOLLAR_RE = re.compile(r"(?<!\\)\$\d[\d,.]*(?:\s*[MKmk]\b|(?=\s|\)|,|;|\.|]|$))")
ISO_DATE_RE = re.compile(r"(?:\b\d{4}-\d{2}-\d{2}\b|YYYY-MM-DD)")
TRAPS_RE = re.compile(
    r"\b(fácilmente|óptimo|óptima|se\s+asume|aprovechando\s+la\s+sinergia|garantizado|garantizada|marginal)\b",
    re.IGNORECASE,
)
MD_LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")

# Patrones seguros para Fix-1 (solo fuera de code spans, code fences y bloques $$ ... $$)
FIX_RANGE_SLASH_UNIT_RE = re.compile(
    r"(?<!\\)\$(\d[\d,.]*)(\s*(?:[-–a]|y)\s*)(?<!\\)\$(\d[\d,.]*)(/(?:kWh|mes|año|gal|km|día|h)\b)"
)
FIX_RANGE_USD_RE = re.compile(
    r"(?<!\\)\$(\d[\d,.]*)(\s*(?:[-–a]|y)\s*)(?<!\\)\$(\d[\d,.]*)(?=\s*(?:M\b|K\b|millones\b|USD\b))"
)
FIX_RANGE_MILLONES_NO_USD_RE = re.compile(
    r"(?<!\\)\$(\d[\d,.]*)(\s*(?:[-–a]|y)\s*)(?<!\\)\$(\d[\d,.]*)\s+(millones)\b(?!\s*(?:de\s+)?(?:USD|dólares)\b)"
)
FIX_BEFORE_UNIT_RE = re.compile(
    r"(?<!\\)\$(\d[\d,.]*)(?=\s*(?:M\b|K\b|millones\b)?\s*(?:de\s+)?(?:USD|dólares)\b)"
)
FIX_SINGULAR_DOLAR_RE = re.compile(r"(?<!\\)\$(\d[\d,.]*)\s+dólar\b")
FIX_MILLONES_NO_USD_RE = re.compile(
    r"(?<!\\)\$(\d[\d,.]*)\s+(millones)\b(?!\s*(?:de\s+)?(?:USD|dólares)\b)"
)
FIX_COMPACT_MK_RE = re.compile(r"(?<!\\)\$(\d[\d,.]*)\s*([MK])(?![a-zA-Z])(?!\s*USD)")
FIX_SLASH_UNIT_RE = re.compile(r"(?<!\\)\$(\d[\d,.]*)(/(?:kWh|mes|año|gal|km|día|h)\b)")

FIX_INLINE_SYMBOLS = (
    (re.compile(r"\$\\rightarrow\$"), "→"),
    (re.compile(r"\$\\ge\$"), ">="),
    (re.compile(r"\$\\le\$"), "<="),
    (re.compile(r"\$\\pm\$"), "±"),
)


def is_active_md(path_str: str) -> bool:
    norm = path_str.replace("\\", "/")
    if not norm.endswith(".md"):
        return False
    parts = norm.split("/")
    return "historico" not in parts and ".git" not in parts


def strip_inline_code(line: str) -> str:
    return INLINE_CODE_RE.sub("", line)


def strip_inline_math(line: str) -> str:
    cleaned = re.sub(r"\$\$[^$]+?\$\$", "", line)
    cleaned = re.sub(r"(?<!\\)\$[^$\n]*?(?<![\\\d.,])\b[a-zA-Z\\_{}^][^$\n]*?(?<!\\)\$", "", cleaned)
    return cleaned


def run_git(args: list[str]) -> str:
    res = subprocess.run(
        ["git", *args],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    return res.stdout


def list_all_active_mds() -> list[Path]:
    out = run_git(["ls-files", "*.md", "**/*.md"])
    untracked = run_git(["ls-files", "--others", "--exclude-standard", "*.md", "**/*.md"])
    rel_paths = {p.strip() for p in (out + "\n" + untracked).splitlines() if p.strip()}
    if not rel_paths:
        rel_paths = {str(p.relative_to(REPO_ROOT)) for p in REPO_ROOT.rglob("*.md")}
    return sorted(
        REPO_ROOT / p for p in rel_paths if is_active_md(p) and (REPO_ROOT / p).is_file()
    )


def list_changed_active_mds() -> list[Path]:
    changed = run_git(["diff", "--name-only", "HEAD"])
    staged = run_git(["diff", "--name-only", "--cached"])
    untracked = run_git(["ls-files", "--others", "--exclude-standard"])
    rel_paths = {
        p.strip()
        for p in (changed + "\n" + staged + "\n" + untracked).splitlines()
        if p.strip()
    }
    return sorted(
        REPO_ROOT / p for p in rel_paths if is_active_md(p) and (REPO_ROOT / p).is_file()
    )


def is_separator_row(line: str) -> bool:
    cells = [c.strip() for c in line.strip().strip("|").split("|")]
    return bool(cells) and all(re.fullmatch(r":?-{3,}:?", c) for c in cells if c)


def split_table_cells(line: str) -> list[str]:
    return [c.strip() for c in line.strip().strip("|").split("|")]


def load_yaml_file(path: Path) -> Any:
    try:
        import yaml  # type: ignore

        with path.open("r", encoding="utf-8") as fh:
            return yaml.safe_load(fh)
    except ImportError:
        pass

    ruby = shutil.which("ruby")
    if ruby:
        proc = subprocess.run(
            [ruby, "-ryaml", "-rjson", "-e", "puts JSON.generate(YAML.load_file(ARGV[0]))", str(path)],
            capture_output=True,
            text=True,
            check=False,
        )
        if proc.returncode != 0:
            raise ValueError(proc.stderr.strip() or f"Error de sintaxis YAML en {path.name}")
        return json.loads(proc.stdout)

    raise RuntimeError("NO_YAML_PARSER")


def check_links_in_file(path: Path) -> list[str]:
    errors: list[str] = []
    rel = path.relative_to(REPO_ROOT)
    lines = path.read_text(encoding="utf-8").splitlines()
    in_fence = False
    for idx, line in enumerate(lines, 1):
        stripped = line.strip()
        if stripped.startswith("```") or stripped.startswith("~~~"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        for m in MD_LINK_RE.finditer(strip_inline_code(line)):
            target = m.group(1).strip()
            if (
                not target
                or target.startswith(("http://", "https://", "mailto:", "#"))
                or "/path/to/" in target
                or "/ruta/" in target
            ):
                continue
            clean_target = target.split("#")[0]
            if not clean_target:
                continue
            if clean_target.startswith("file:///"):
                tpath = Path(clean_target.replace("file://", ""))
            else:
                tpath = (path.parent / clean_target).resolve()
            if not tpath.exists():
                errors.append(f"ERROR [Links-Roto] {rel}:{idx}: destino inexistente '{target}'")
    return errors


def check_configs() -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []

    json_targets: list[Path] = []
    hooks_json = REPO_ROOT / ".agents/hooks.json"
    if hooks_json.is_file():
        json_targets.append(hooks_json)
    schemas_dir = REPO_ROOT / "config/schemas"
    if schemas_dir.is_dir():
        json_targets.extend(sorted(schemas_dir.glob("*.json")))

    for jp in json_targets:
        try:
            json.loads(jp.read_text(encoding="utf-8"))
        except Exception as exc:
            errors.append(f"ERROR [Config-JSON] {jp.relative_to(REPO_ROOT)}: {exc}")

    yaml_targets = sorted((REPO_ROOT / "config").rglob("*.yaml")) if (REPO_ROOT / "config").is_dir() else []
    warned_no_parser = False
    for yp in yaml_targets:
        try:
            load_yaml_file(yp)
        except RuntimeError as exc:
            if str(exc) == "NO_YAML_PARSER" and not warned_no_parser:
                warnings.append("WARN [Config-YAML] sin parser pyyaml ni ruby disponible; sintaxis YAML omitida")
                warned_no_parser = True
        except Exception as exc:
            errors.append(f"ERROR [Config-YAML] {yp.relative_to(REPO_ROOT)}: {exc}")

    return errors, warnings


def _num_variants(val: Any) -> list[str]:
    if isinstance(val, bool) or val is None:
        return []
    if isinstance(val, int):
        variants = [str(val), f"{val:,}"]
        if abs(val) >= 1_000_000 and val % 100_000 == 0:
            m_val = val / 1_000_000.0
            variants.extend([f"{m_val:.2f}", f"{m_val:.1f}", f"{m_val:g}", f"{m_val:,.2f}", f"{m_val:,.1f}"])
        return list(dict.fromkeys(variants))
    if isinstance(val, float):
        variants = [f"{val:g}", f"{val:.2f}", f"{val:.1f}", f"{val:,.2f}", f"{val:,.1f}"]
        if val.is_integer():
            iv = int(val)
            variants.extend([str(iv), f"{iv:,}", f"{iv}.0"])
        return list(dict.fromkeys(variants))
    return [str(val)]


def check_yaml_summary_parity() -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []

    specs = [
        (
            "config/reformas/subsidios_electricos.yaml",
            "proyectos_ley/subsidios_electricos/SUMMARY.md",
            [
                ("umbrales_consumo.residencial.limite_preferente_base_kwh_mes", ("umbrales_consumo", "residencial", "limite_preferente_base_kwh_mes")),
                ("umbrales_consumo.residencial.limite_preferente_induccion_kwh_mes", ("umbrales_consumo", "residencial", "limite_preferente_induccion_kwh_mes")),
                ("umbrales_consumo.soberania_alimentaria.nivel_1", ("umbrales_consumo", "soberania_alimentaria", "nivel_1_comercio_minorista", "limite_preferente_kwh_mes")),
                ("umbrales_consumo.soberania_alimentaria.nivel_2", ("umbrales_consumo", "soberania_alimentaria", "nivel_2_procesamiento_artesanal", "limite_preferente_kwh_mes")),
                ("modelo_tarifario.piso_residencial_usd_kwh", ("modelo_tarifario", "piso_tarifario_minimo_legal", "tarifa_residencial_piso_usd_kwh")),
                ("capping_vad.tope_perdidas_pct", ("capping_perdidas_distribucion_vad", "limite_maximo_perdidas_reconocidas_pct")),
            ],
        ),
        (
            "config/reformas/subsidios_combustibles.yaml",
            "proyectos_ley/subsidios_combustibles/SUMMARY.md",
            [
                ("paquete_base.ano_1_m_usd", ("balance_consolidado_5_anos", "paquete_base_modular", "ano_1_alivio_fiscal_caja_garantizado_m_usd")),
                ("paquete_ampliado.ano_6_5_m_usd", ("balance_consolidado_5_anos", "paquete_ampliado_con_transporte_pesado", "ano_6_5_alivio_fiscal_permanente_m_usd")),
                ("buses.monto_extinguido_usd_anio", ("fletes_especiales_y_derivados_menores", "buses_pasajeros", "monto_extinguido_usd_anio")),
                ("buses.umbral_ev_usd", ("fletes_especiales_y_derivados_menores", "buses_pasajeros", "umbral_capex_bus_electrico_competitivo_usd")),
                ("galapagos_amazonia.monto_usd_anio", ("fletes_especiales_y_derivados_menores", "galapagos_amazonia", "monto_extinguido_usd_anio")),
            ],
        ),
        (
            "config/reformas/reforma_fiscal_tributaria.yaml",
            "proyectos_ley/reforma_fiscal_tributaria/SUMMARY.md",
            [
                ("iva.tarifa_objetivo_pct", ("iva", "tarifa_objetivo_pct")),
                ("sm_ir.alicuota_pct", ("impuestos_municipales_patrimonio", "mecanismo_sustitucion_aprobado", "alicuota_regulada_pct")),
                ("sm_ir.recaudacion_gads_usd", ("impuestos_municipales_patrimonio", "mecanismo_sustitucion_aprobado", "recaudacion_total_reforma_gads_usd")),
                ("devolucion_iva.tercera_edad_sbu", ("devolucion_iva", "segmentacion", "tercera_edad", "limite_ingresos_mensuales_sbu")),
                ("balance.ano_1_neto_usd", ("balance_consolidado", "ano_1", "balance_neto_usd")),
                ("balance.ano_3_neto_usd", ("balance_consolidado", "ano_3_regimen_permanente", "balance_neto_usd")),
            ],
        ),
    ]

    for yaml_rel, sum_rel, checks in specs:
        yp = REPO_ROOT / yaml_rel
        sp = REPO_ROOT / sum_rel
        if not yp.is_file() or not sp.is_file():
            continue
        try:
            data = load_yaml_file(yp)
        except RuntimeError as exc:
            if str(exc) == "NO_YAML_PARSER":
                warnings.append("WARN [M9-Paridad-YAML] sin parser pyyaml ni ruby disponible; paridad omitida")
                return errors, warnings
            continue
        except Exception as exc:
            errors.append(f"ERROR [M9-Paridad-YAML] {yaml_rel}: {exc}")
            continue

        sum_txt = sp.read_text(encoding="utf-8")
        for label, key_path in checks:
            cur = data
            missing = False
            for k in key_path:
                if isinstance(cur, dict) and k in cur:
                    cur = cur[k]
                else:
                    missing = True
                    break
            if missing or cur is None:
                continue
            variants = _num_variants(cur)
            if not any(v in sum_txt for v in variants):
                errors.append(
                    f"ERROR [M9-Paridad-YAML] {sum_rel}: falta valor '{cur}' de {yaml_rel} ({label})"
                )

    return errors, warnings


def _transform_outside_code(line: str, fn) -> str:
    parts = INLINE_CODE_RE.split(line)
    for i in range(0, len(parts), 2):
        parts[i] = fn(parts[i])
    return "".join(parts)


def _fix_prose_segment(seg: str) -> str:
    for rx, repl in FIX_INLINE_SYMBOLS:
        seg = rx.sub(repl, seg)
    seg = FIX_RANGE_SLASH_UNIT_RE.sub(r"\1\2\3 USD\4", seg)
    seg = FIX_RANGE_USD_RE.sub(r"\1\2\3", seg)
    seg = FIX_RANGE_MILLONES_NO_USD_RE.sub(r"\1\2\3 \4 de USD", seg)
    seg = FIX_BEFORE_UNIT_RE.sub(r"\1", seg)
    seg = FIX_SINGULAR_DOLAR_RE.sub(r"\1 USD", seg)
    seg = FIX_MILLONES_NO_USD_RE.sub(r"\1 \2 de USD", seg)
    seg = FIX_COMPACT_MK_RE.sub(r"\1 \2 USD", seg)
    seg = FIX_SLASH_UNIT_RE.sub(r"\1 USD\2", seg)
    return seg


def _git_blame_dates(rel_path: str, start_line: int, end_line: int, fallback_date: str) -> dict[int, str]:
    out = run_git(["blame", "--date=short", "-L", f"{start_line},{end_line}", rel_path])
    dates: dict[int, str] = {}
    if not out.strip():
        for ln in range(start_line, end_line + 1):
            dates[ln] = fallback_date
        return dates

    for idx, b_line in enumerate(out.splitlines(), start=start_line):
        m = re.search(r"\b(\d{4}-\d{2}-\d{2})\b", b_line)
        if m and "Not Committed Yet" not in b_line:
            dates[idx] = m.group(1)
        else:
            dates[idx] = fallback_date
    return dates


def fix_file_content(path: Path) -> tuple[str, str]:
    orig_text = path.read_text(encoding="utf-8")
    had_trailing_nl = orig_text.endswith("\n")
    lines = orig_text.splitlines()
    rel_str = path.relative_to(REPO_ROOT).as_posix()
    fallback_date = datetime.fromtimestamp(path.stat().st_mtime).strftime("%Y-%m-%d")

    # Localizar tablas de Bitacora sin columna Fecha sobre las lineas originales (para blame exacto)
    bit_tables_to_patch: list[tuple[int, int, int]] = []
    in_fence = False
    in_math = False
    in_bit = False
    i = 0
    while i < len(lines):
        s = lines[i].strip()
        if s.startswith("```") or s.startswith("~~~"):
            in_fence = not in_fence
            i += 1
            continue
        if in_fence:
            i += 1
            continue
        if s == "$$" or (s.startswith("$$") and not s.endswith("$$")):
            in_math = not in_math
            i += 1
            continue
        if in_math:
            i += 1
            continue
        if re.match(r"^#{1,6}\s+", s):
            in_bit = bool(re.search(r"bit[áa]cora.*decision", s, re.I))
            i += 1
            continue
        if in_bit and s.startswith("|") and s.endswith("|"):
            hdr_cells = split_table_cells(s)
            has_fecha = any(re.search(r"\bfecha\b", c, re.I) for c in hdr_cells)
            j = i + 1
            while j < len(lines):
                sj = lines[j].strip()
                if not (sj.startswith("|") and sj.endswith("|")):
                    break
                j += 1
            if not has_fecha and j >= i + 2 and is_separator_row(lines[i + 1]):
                bit_tables_to_patch.append((i, i + 1, j - 1))
            i = j
            in_bit = False
            continue
        i += 1

    # Consultar git blame en 1 llamada por tabla antes de editar texto
    row_dates: dict[int, str] = {}
    sep_indices: set[int] = set()
    hdr_indices: set[int] = set()
    for hdr_idx, sep_idx, end_idx in bit_tables_to_patch:
        hdr_indices.add(hdr_idx)
        sep_indices.add(sep_idx)
        if end_idx > sep_idx:
            dates = _git_blame_dates(rel_str, sep_idx + 2, end_idx + 1, fallback_date)
            for row_idx in range(sep_idx + 1, end_idx + 1):
                row_dates[row_idx] = dates.get(row_idx + 1, fallback_date)

    # Aplicar Fix-1, Fix-2 y Fix-3
    new_lines: list[str] = []
    in_fence = False
    in_math = False
    for idx0, line in enumerate(lines):
        s = line.strip()
        if s.startswith("```") or s.startswith("~~~"):
            in_fence = not in_fence
            new_lines.append(line)
            continue
        if in_fence:
            new_lines.append(line)
            continue
        if s == "$$" or (s.startswith("$$") and not s.endswith("$$")):
            in_math = not in_math
            new_lines.append(line)
            continue
        if s.startswith("$$") and s.endswith("$$") and len(s) > 2:
            new_lines.append(line)
            continue
        if in_math:
            new_lines.append(line)
            continue

        updated = _transform_outside_code(line, _fix_prose_segment)

        if idx0 in hdr_indices:
            updated = "| Fecha " + updated.lstrip()
        elif idx0 in sep_indices:
            updated = "| :--- " + updated.lstrip()
        elif idx0 in row_dates:
            updated = f"| {row_dates[idx0]} " + updated.lstrip()

        new_lines.append(updated)

    new_text = "\n".join(new_lines) + ("\n" if had_trailing_nl else "")
    return orig_text, new_text


def check_full_file(
    path: Path, check_traps: bool = False, check_links: bool = False
) -> tuple[list[str], list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    traps: list[str] = []
    rel = path.relative_to(REPO_ROOT)

    try:
        raw = path.read_bytes()
        text = raw.decode("utf-8")
    except OSError as exc:
        return [f"ERROR [IO] {rel}: {exc}"], warnings, traps

    lines = text.splitlines()
    size_b = len(raw)

    if path.name == "SUMMARY.md":
        if size_b > 46080:
            errors.append(
                f"ERROR [M9-Summary-Truncado] {rel}: {size_b:,} B > 46,080 B (supera lectura única view_file)"
            )
        elif size_b > 14000:
            warnings.append(
                f"WARN [M9-Summary-Size] {rel}: {size_b:,} B > 14,000 B (objetivo L1 <= 12,000 B)"
            )
        for idx, line in enumerate(lines, 1):
            lb = len(line.encode("utf-8"))
            if lb > 1200:
                warnings.append(f"WARN [M9-Linea-Larga] {rel}:{idx}: {lb:,} B > 1,200 B")

    in_fence = False
    in_math_block = False
    in_bitacora_sec = False
    bitacora_table_state: str | None = None
    fecha_col_idx: int | None = None

    for idx, line in enumerate(lines, 1):
        stripped = line.strip()

        if stripped.startswith("```") or stripped.startswith("~~~"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue

        if stripped == "$$" or (stripped.startswith("$$") and not stripped.endswith("$$")):
            in_math_block = not in_math_block
            continue
        if stripped.startswith("$$") and stripped.endswith("$$") and len(stripped) > 2:
            continue
        if in_math_block:
            continue

        if re.match(r"^#{1,6}\s+", stripped):
            in_bitacora_sec = bool(re.search(r"bit[áa]cora.*decision", stripped, re.IGNORECASE))
            bitacora_table_state = None
            fecha_col_idx = None

        no_code = strip_inline_code(line)
        is_table = stripped.startswith("|") and stripped.endswith("|")

        if is_table:
            if r"\begin{array}" in no_code or UNESCAPED_DOLLAR_RE.search(no_code):
                errors.append(
                    f"ERROR [M5-KaTeX-Tabla] {rel}:{idx}: símbolo '$' o '\\begin{{array}}' en tabla Markdown"
                )

            if in_bitacora_sec:
                if bitacora_table_state is None:
                    cells = split_table_cells(stripped)
                    fecha_col_idx = next(
                        (i for i, c in enumerate(cells) if re.search(r"\bfecha\b", c, re.I)),
                        None,
                    )
                    if fecha_col_idx is None:
                        errors.append(
                            f"ERROR [M6-Bitacora-Fecha-ISO] {rel}:{idx}: tabla de Bitácora sin columna 'Fecha'"
                        )
                        bitacora_table_state = "invalid_header"
                    else:
                        bitacora_table_state = "expect_sep"
                elif bitacora_table_state == "expect_sep":
                    bitacora_table_state = "rows" if is_separator_row(stripped) else "invalid_header"
                elif bitacora_table_state == "rows" and not is_separator_row(stripped):
                    cells = split_table_cells(stripped)
                    if fecha_col_idx is not None and fecha_col_idx < len(cells):
                        if not ISO_DATE_RE.search(cells[fecha_col_idx]):
                            errors.append(
                                f"ERROR [M6-Bitacora-Fecha-ISO] {rel}:{idx}: fila sin fecha ISO YYYY-MM-DD"
                            )
        else:
            if bitacora_table_state and stripped:
                bitacora_table_state = None
                fecha_col_idx = None
            prose_check = strip_inline_math(no_code)
            if CURRENCY_DOLLAR_RE.search(prose_check):
                errors.append(
                    f"ERROR [M8-Moneda-USD] {rel}:{idx}: literal monetario con '$' en vez de 'USD'"
                )

        if check_traps:
            for m in TRAPS_RE.finditer(no_code):
                traps.append(f"TRAP [Fase-0] {rel}:{idx} [{m.group(1)}]: {stripped[:100]}")

    if check_links:
        errors.extend(check_links_in_file(path))

    return errors, warnings, traps


def check_staged_diff() -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []

    staged_files = [
        p.strip()
        for p in run_git(["diff", "--cached", "--name-only", "--diff-filter=ACMR"]).splitlines()
        if p.strip()
    ]
    md_files = [p for p in staged_files if is_active_md(p)]
    if not md_files:
        return errors, warnings

    for rel in md_files:
        if Path(rel).name == "SUMMARY.md":
            content = run_git(["show", f":{rel}"])
            size_b = len(content.encode("utf-8"))
            if size_b > 46080:
                errors.append(f"ERROR [M9-Summary-Truncado] {rel}: {size_b:,} B > 46,080 B")
            elif size_b > 14000:
                warnings.append(f"WARN [M9-Summary-Size] {rel}: {size_b:,} B > 14,000 B")

    diff_txt = run_git(["diff", "--cached", "-U0", "--", *md_files])
    cur_file = ""
    cur_line = 0
    staged_lines_cache: dict[str, list[str]] = {}

    for raw_line in diff_txt.splitlines():
        if raw_line.startswith("+++ b/"):
            cur_file = raw_line[6:].strip()
            continue
        if raw_line.startswith("@@ "):
            m = re.search(r"\+(\d+)", raw_line)
            cur_line = int(m.group(1)) if m else 1
            continue
        if not raw_line.startswith("+") or raw_line.startswith("+++"):
            continue

        line = raw_line[1:]
        if cur_file and is_active_md(cur_file):
            stripped = line.strip()
            no_code = strip_inline_code(line)
            is_table = stripped.startswith("|") and stripped.endswith("|")

            if is_table:
                if r"\begin{array}" in no_code or UNESCAPED_DOLLAR_RE.search(no_code):
                    errors.append(
                        f"ERROR [M5-KaTeX-Tabla] {cur_file}:{cur_line}: símbolo '$' o '\\begin{{array}}' en tabla Markdown"
                    )
                if re.search(r"\bAlternativa\b", stripped, re.I) and re.search(r"\bDecisi[óo]n\b", stripped, re.I):
                    if not re.search(r"\bFecha\b", stripped, re.I):
                        errors.append(
                            f"ERROR [M6-Bitacora-Fecha-ISO] {cur_file}:{cur_line}: cabecera de Bitácora sin columna 'Fecha'"
                        )
                elif not is_separator_row(stripped):
                    if cur_file not in staged_lines_cache:
                        staged_lines_cache[cur_file] = run_git(["show", f":{cur_file}"]).splitlines()
                    f_lines = staged_lines_cache[cur_file]
                    in_bit = False
                    for back_idx in range(min(cur_line - 1, len(f_lines) - 1), -1, -1):
                        b_str = f_lines[back_idx].strip()
                        if re.match(r"^#{1,6}\s+", b_str):
                            in_bit = bool(re.search(r"bit[áa]cora.*decision", b_str, re.I))
                            break
                        if b_str and not (b_str.startswith("|") and b_str.endswith("|")):
                            break
                    if in_bit:
                        cells = split_table_cells(stripped)
                        if cells and not re.search(r"\bFecha\b", cells[0], re.I) and not ISO_DATE_RE.search(cells[0]):
                            errors.append(
                                f"ERROR [M6-Bitacora-Fecha-ISO] {cur_file}:{cur_line}: fila de Bitácora sin fecha ISO YYYY-MM-DD"
                            )
            else:
                prose_check = strip_inline_math(no_code)
                if CURRENCY_DOLLAR_RE.search(prose_check):
                    errors.append(
                        f"ERROR [M8-Moneda-USD] {cur_file}:{cur_line}: literal monetario con '$' en vez de 'USD'"
                    )
        cur_line += 1

    return errors, warnings


def check_doctrina_sync() -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    required = [
        REPO_ROOT / "AGENTS.md",
        REPO_ROOT / "config/agentes/doctrina.yaml",
        REPO_ROOT / "config/agentes/system_prompt_base.md",
        REPO_ROOT / "config/agentes/SUMMARY_TEMPLATE.md",
    ]
    model_sync_files = {"AGENTS.md", "doctrina.yaml", "system_prompt_base.md"}
    for path in required:
        if not path.is_file():
            errors.append(f"ERROR [ZeroDrift-Doctrina] Falta archivo requerido: {path.relative_to(REPO_ROOT)}")
            continue
        rel = path.relative_to(REPO_ROOT)
        txt = path.read_text(encoding="utf-8")
        if "YYYY-MM-DD" not in txt or not re.search(r"\bfecha\b", txt, re.IGNORECASE):
            errors.append(
                f"ERROR [ZeroDrift-Doctrina] {rel}: falta regla de Fecha ISO YYYY-MM-DD"
            )
        if path.name in model_sync_files:
            low = txt.lower()
            if "flash" not in low or "inherit" not in low:
                errors.append(
                    f"ERROR [ZeroDrift-Doctrina] {rel}: falta regla sincronizada flash/inherit (#2.1)"
                )
        if path.name == "AGENTS.md":
            size_b = len(path.read_bytes())
            if size_b > 7500:
                errors.append(
                    f"ERROR [ZeroDrift-Doctrina] {rel}: {size_b:,} B > 7,500 B (supera límite máximo de sistema)"
                )
            elif size_b > 6800:
                warnings.append(
                    f"WARN [ZeroDrift-Doctrina] {rel}: {size_b:,} B > 6,800 B (supera presupuesto objetivo)"
                )
    return errors, warnings


def _parse_num(cell: str) -> float | None:
    cleaned = re.sub(r"[*_`]", "", cell).strip()
    m = re.search(r"([+-]?\d[\d,]*(?:\.\d+)?)", cleaned)
    if not m:
        return None
    return float(m.group(1).replace(",", ""))


def _iter_md_tables(lines: list[str]) -> list[list[tuple[int, list[str]]]]:
    tables: list[list[tuple[int, list[str]]]] = []
    in_fence = False
    i = 0
    while i < len(lines):
        s = lines[i].strip()
        if s.startswith("```") or s.startswith("~~~"):
            in_fence = not in_fence
            i += 1
            continue
        if in_fence:
            i += 1
            continue
        if s.startswith("|") and s.endswith("|"):
            tbl: list[tuple[int, list[str]]] = []
            while i < len(lines):
                si = lines[i].strip()
                if not (si.startswith("|") and si.endswith("|")):
                    break
                if not is_separator_row(si):
                    tbl.append((i + 1, split_table_cells(si)))
                i += 1
            if tbl:
                tables.append(tbl)
            continue
        i += 1
    return tables


def _chk_close(
    bucket: list[str],
    tag: str,
    loc: str,
    label: str,
    actual: float,
    expected: float,
    tol: float,
) -> None:
    if abs(actual - expected) > tol:
        bucket.append(
            f"{tag} {loc}: {label} — calculado {actual:.4f} vs declarado {expected:.4f} (dif {actual - expected:+.4f})"
        )


def check_financial_math() -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []

    def _safe_yaml(rel: str) -> dict[str, Any] | None:
        yp = REPO_ROOT / rel
        if not yp.is_file():
            return None
        try:
            data = load_yaml_file(yp)
            return data if isinstance(data, dict) else None
        except RuntimeError as exc:
            if str(exc) == "NO_YAML_PARSER":
                warnings.append(f"WARN [M2-Math-YAML] {rel}: sin parser pyyaml ni ruby disponible")
                return None
            errors.append(f"ERROR [M2-Math-YAML] {rel}: {exc}")
            return None
        except Exception as exc:
            errors.append(f"ERROR [M2-Math-YAML] {rel}: {exc}")
            return None

    # 1. Identidades aritméticas en YAML de los 3 subproyectos + Mandamiento 10
    _chk_close(
        errors,
        "ERROR [M2-Math-M10]",
        "AGENTS.md",
        "tasa efectiva Ecuador 15%+25%",
        (1.0 - (1.0 - 0.15) * (1.0 - 0.25)) * 100.0,
        36.25,
        0.001,
    )

    e_rel = "config/reformas/subsidios_electricos.yaml"
    e_yaml = _safe_yaml(e_rel)
    if e_yaml:
        ben = e_yaml.get("balance_energetico_nacional", {})
        dp = ben.get("demanda_protegida", {})
        if dp:
            dp_sum = (
                dp["residencial_demanda_gwh_mes"]
                + dp["alimentaria_demanda_gwh_mes"]
                + dp["agroindustria_consumo_nacional_gwh_mes"]
                + dp["salud_publica_rpis_gwh_mes"]
                + dp["educacion_publica_fiscal_gwh_mes"]
                + dp["agua_potable_y_saneamiento_gads_gwh_mes"]
                + dp["juntas_riego_campesino_comunitario_gwh_mes"]
                + dp["industria_farmaceutica_genericos_gwh_mes"]
            )
            _chk_close(errors, "ERROR [M2-Math-YAML]", e_rel, "demanda_protegida GWh/mes", dp_sum, dp["demanda_protegida_total_gwh_mes"], 0.05)
            _chk_close(errors, "ERROR [M2-Math-YAML]", e_rel, "demanda_protegida GWh/año", dp_sum * 12.0, dp["demanda_protegida_total_gwh_ano"], 0.5)

        oh = ben.get("oferta_hidroelectrica_nacional", {})
        if oh and dp:
            tot_mes = dp["demanda_protegida_total_gwh_mes"]
            _chk_close(errors, "ERROR [M2-Math-YAML]", e_rel, "cobertura_normal_pct", oh["promedio_mensual_normal_gwh_mes"] / tot_mes * 100.0, oh["cobertura_normal_pct"], 0.15)
            _chk_close(errors, "ERROR [M2-Math-YAML]", e_rel, "cobertura_peor_mes_pct", oh["peor_mes_estiaje_historico_gwh_mes"] / tot_mes * 100.0, oh["cobertura_peor_mes_pct"], 0.15)
            _chk_close(errors, "ERROR [M2-Math-YAML]", e_rel, "margen_excedente_peor_mes", oh["peor_mes_estiaje_historico_gwh_mes"] - tot_mes, oh["margen_excedente_peor_mes_gwh_mes"], 0.05)

        sh = ben.get("serie_historica_subsidios_2023_2025", {})
        for yr_key in ("ejercicio_2023", "ejercicio_2024", "proyeccion_2025_sin_reforma"):
            sec = sh.get(yr_key, {})
            if sec:
                comp_sum = sum(
                    v
                    for k, v in sec.items()
                    if k.endswith("_usd") and k != "total_subsidios_directos_indirectos_usd"
                )
                _chk_close(errors, "ERROR [M2-Math-YAML]", e_rel, f"{yr_key}.total_subsidios", comp_sum, sec["total_subsidios_directos_indirectos_usd"], 1.0)
        ah = sh.get("ahorro_fiscal_anual_recurrente_reforma", {})
        if ah:
            _chk_close(errors, "ERROR [M2-Math-YAML]", e_rel, "ahorro_fiscal promedio", (ah["rango_min_usd"] + ah["rango_max_usd"]) / 2.0, ah["promedio_anual_usd"], 1.0)

        pt = e_yaml.get("modelo_tarifario", {}).get("piso_tarifario_minimo_legal", {})
        if pt:
            desg = pt["desglose_auditado_bt_residencial_usd_kwh"]
            sub = (
                desg["generacion_hidro_reposicion_en_medidor"]
                + desg["transmision_snt_en_medidor"]
                + desg["servicios_auxiliares_cenace_arconel"]
                + desg["distribucion_vad_bt_eficiente"]
            )
            _chk_close(errors, "ERROR [M2-Math-YAML]", e_rel, "piso subtotal BT", sub, desg["subtotal_costo_real_auditado"], 0.0002)
            _chk_close(errors, "ERROR [M2-Math-YAML]", e_rel, "piso residencial con +10% EBIT", desg["subtotal_costo_real_auditado"] * (1.0 + pt["margen_minimo_operativo_ebit_pct"] / 100.0), pt["tarifa_residencial_piso_usd_kwh"], 0.0005)

        ami = e_yaml.get("medicion_inteligente_ami", {})
        if ami:
            _chk_close(errors, "ERROR [M2-Math-YAML]", e_rel, "cuota AMI 36m", ami["modelo_costo_garantia"]["deposito_garantia_total_usd"] / ami["amortizacion_usuario"]["plazo_cuotas_meses"], ami["amortizacion_usuario"]["cuota_mensual_planilla_usd"], 0.01)

        ag = e_yaml.get("autogeneracion_solar", {})
        if ag:
            ret_sum = sum(ag["desglose_retencion_30pct"].values())
            _chk_close(errors, "ERROR [M2-Math-YAML]", e_rel, "desglose_retencion_30pct", ret_sum, (1.0 - ag["factor_reconocimiento_inyeccion_industrial"]) * 100.0, 0.05)
            rl = ag["incentivo_bess_via_70_30"]["rentabilidad_largo_plazo"]
            _chk_close(errors, "ERROR [M2-Math-YAML]", e_rel, "reduccion_costo_estructural_pct", (rl["tarifa_historica_subsidiada_usd_kwh"] - rl["lcoe_solar_25_anos_usd_kwh"]) / rl["tarifa_historica_subsidiada_usd_kwh"] * 100.0, rl["reduccion_costo_estructural_industria_pct"], 0.1)
            br = ag["brecha_remanente_deficit_estado"]
            _chk_close(errors, "ERROR [M2-Math-YAML]", e_rel, "brecha_remanente_deficit_estado", br["subsidio_diesel_transporte_pesado_usd"] + br["subsidio_glp_domestico_15kg_usd"] + br["deficit_pensiones_salud_iess_usd"], br["total_brecha_remanente_deficit_cero_usd"], 1.0)

    c_rel = "config/reformas/subsidios_combustibles.yaml"
    c_yaml = _safe_yaml(c_rel)
    if c_yaml:
        mc = c_yaml.get("macroeconomia_deficit_pge", {})
        if mc:
            _chk_close(errors, "ERROR [M2-Math-YAML]", c_rel, "ano_2026_subsidio_bruto_total", mc["ano_2026_subsidio_combustibles_no_elec_sin_carga_pesada_m_usd"] + mc["ano_2026_subsidio_diesel_carga_pesada_paridad_wti_m_usd"], mc["ano_2026_subsidio_combustibles_bruto_total_m_usd"], 0.05)

        cam = c_yaml.get("etapa_1_diesel_camaronero", {})
        if cam:
            diff_cam = cam["precio_paridad_internacional_wti_usd_galon"] - cam["precio_subsidiado_historico_usd_galon"]
            _chk_close(errors, "ERROR [M2-Math-YAML]", c_rel, "camaronero subsidio_unitario", diff_cam, cam["subsidio_unitario_eliminado_usd_galon"], 0.002)
            _chk_close(errors, "ERROR [M2-Math-YAML]", c_rel, "camaronero ahorro_fiscal_anual", cam["volumen_anual_afectado_galones"] * diff_cam / 1e6, cam["ahorro_fiscal_anual_m_usd"], 0.05)

        glp_dom = c_yaml.get("etapa_2_glp_domestico_residencial", {})
        if glp_dom:
            base_g = glp_dom["precio_base_inicial_usd_cilindro_15kg"]
            tasa_g = glp_dom["tasa_incremento_anual_compuesta"]
            for k in range(1, 6):
                _chk_close(errors, "ERROR [M2-Math-YAML]", c_rel, f"glp precio_ano_{k}", base_g * ((1.0 + tasa_g) ** k), glp_dom[f"precio_ano_{k}_usd"], 0.002)
            _chk_close(errors, "ERROR [M2-Math-YAML]", c_rel, "glp plazo_convergencia_anos", math.log(glp_dom["precio_objetivo_paridad_internacional_usd"] / base_g) / math.log(1.0 + tasa_g), glp_dom["plazo_convergencia_anos"], 0.05)

        d308 = c_yaml.get("capping_compensacion_decreto_308_5_anos", {})
        if d308:
            _chk_close(errors, "ERROR [M2-Math-YAML]", c_rel, "d308 unidades_beneficiarias_total", d308["taxis_unidades"] + d308["camionetas_mixtas_rurales_unidades"] + d308["tricimotos_unidades"], d308["unidades_beneficiarias_total"], 0.5)
            a6_d308 = d308["ahorro_ano_6_extincion_total_m_usd"]
            for k in range(1, 7):
                field = "ahorro_ano_6_extincion_total_m_usd" if k == 6 else f"ahorro_ano_{k}_m_usd"
                _chk_close(errors, "ERROR [M2-Math-YAML]", c_rel, f"d308 {field}", a6_d308 * (k - 1) / 5.0, d308[field], 0.05)

        pesca = c_yaml.get("pesca_artesanal_subsidio_directo", {})
        if pesca:
            a11_p = pesca["ahorro_ano_11_extincion_total_m_usd"]
            for k in range(1, 6):
                _chk_close(errors, "ERROR [M2-Math-YAML]", c_rel, f"pesca ahorro_ano_{k}", a11_p * (k - 1) / 10.0, pesca[f"ahorro_ano_{k}_m_usd"], 0.05)

        tp = c_yaml.get("transporte_pesado_carga_diesel_10_pct", {})
        if tp:
            vol_tp = tp["parque_automotor_unidades"] * tp["consumo_promedio_mensual_galones_unidad"] * 12
            _chk_close(errors, "ERROR [M2-Math-YAML]", c_rel, "transporte_pesado volumen_anual", vol_tp, tp["volumen_anual_nacional_galones"], 1.0)
            base_d = tp["precio_base_inicial_usd_galon"]
            tasa_d = tp["tasa_ajuste_anual_compuesta"]
            for k in range(1, 6):
                _chk_close(errors, "ERROR [M2-Math-YAML]", c_rel, f"diesel precio_ano_{k}", base_d * ((1.0 + tasa_d) ** k), tp[f"precio_ano_{k}_usd"], 0.002)
            _chk_close(errors, "ERROR [M2-Math-YAML]", c_rel, "transporte_pesado paridad_plena", vol_tp * (tp["precio_paridad_internacional_wti_usd"] - base_d) / 1e6, tp["ahorro_fiscal_ano_6_5_paridad_plena_m_usd"], 0.05)

        bc = c_yaml.get("balance_consolidado_5_anos", {})
        if bc and tp and mc:
            pb = bc["paquete_base_modular"]
            pa = bc["paquete_ampliado_con_transporte_pesado"]
            pge26 = abs(mc["ano_2026_deficit_pge_m_usd"])
            for yr, kb, ktp, ka in (
                ("A1", "ano_1_alivio_fiscal_caja_garantizado_m_usd", "ahorro_fiscal_ano_1_m_usd", "ano_1_alivio_fiscal_consolidado_m_usd"),
                ("A2", "ano_2_alivio_fiscal_m_usd", "ahorro_fiscal_ano_2_m_usd", "ano_2_alivio_fiscal_consolidado_m_usd"),
                ("A3", "ano_3_alivio_fiscal_m_usd", "ahorro_fiscal_ano_3_m_usd", "ano_3_alivio_fiscal_consolidado_m_usd"),
                ("A4", "ano_4_alivio_fiscal_m_usd", "ahorro_fiscal_ano_4_m_usd", "ano_4_alivio_fiscal_consolidado_m_usd"),
                ("A5", "ano_5_alivio_fiscal_m_usd", "ahorro_fiscal_ano_5_m_usd", "ano_5_alivio_fiscal_consolidado_m_usd"),
                ("A6", "ano_6_alivio_fiscal_permanente_m_usd", "ahorro_fiscal_ano_6_m_usd", "ano_6_alivio_fiscal_consolidado_m_usd"),
                ("A6.5", "ano_6_alivio_fiscal_permanente_m_usd", "ahorro_fiscal_ano_6_5_paridad_plena_m_usd", "ano_6_5_alivio_fiscal_permanente_m_usd"),
            ):
                _chk_close(errors, "ERROR [M2-Math-YAML]", c_rel, f"paquete_ampliado {yr}", pb[kb] + tp[ktp], pa[ka], 0.05)

            for lbl, val_m, pct_decl in (
                ("pb.A1%", pb["ano_1_alivio_fiscal_caja_garantizado_m_usd"], pb["alivio_al_deficit_pge_ano_1_pct"]),
                ("pb.A5%", pb["ano_5_alivio_fiscal_m_usd"], pb["alivio_al_deficit_pge_ano_5_pct"]),
                ("pb.A6%", pb["ano_6_alivio_fiscal_permanente_m_usd"], pb["alivio_al_deficit_pge_ano_6_pct"]),
                ("pa.A1%", pa["ano_1_alivio_fiscal_consolidado_m_usd"], pa["alivio_al_deficit_pge_ano_1_pct"]),
                ("pa.A5%", pa["ano_5_alivio_fiscal_consolidado_m_usd"], pa["alivio_al_deficit_pge_ano_5_pct"]),
                ("pa.A6%", pa["ano_6_alivio_fiscal_consolidado_m_usd"], pa["alivio_al_deficit_pge_ano_6_pct"]),
                ("pa.A6.5%", pa["ano_6_5_alivio_fiscal_permanente_m_usd"], pa["alivio_al_deficit_pge_ano_6_5_pct"]),
            ):
                _chk_close(errors, "ERROR [M2-Math-YAML]", c_rel, f"{lbl} sobre PGE 2026", val_m / pge26 * 100.0, pct_decl, 0.05)

            # Deriva entre GLP comercial Variante A (110.00 M) y balance consolidado histórico (180.00 M)
            glp_com_va = c_yaml.get("etapa_2_glp_comercial_industrial", {}).get("ahorro_fiscal_inmediato_variante_a_m_usd")
            iva_art66 = c_yaml.get("reforma_tributaria_iva_combustibles", {}).get("recaudacion_fiscal_recuperada_m_usd_ano")
            if cam and glp_dom and glp_com_va is not None and iva_art66 is not None:
                sum_va = cam["ahorro_fiscal_anual_m_usd"] + glp_com_va + glp_dom["ahorro_fiscal_ano_1_neto_garantizado_m_usd"] + iva_art66
                pb_a1 = pb["ano_1_alivio_fiscal_caja_garantizado_m_usd"]
                if abs(sum_va - pb_a1) > 0.1:
                    warnings.append(
                        f"WARN [M2-Math-VarianteA-Drift] {c_rel}: suma A1 con GLP comercial Variante A ({sum_va:.2f} M USD) difiere en {sum_va - pb_a1:+.2f} M USD de paquete_base.ano_1 ({pb_a1:.2f} M USD, tabla consolidada aún conserva 180.00 M pre-Variante A)"
                    )

    f_rel = "config/reformas/reforma_fiscal_tributaria.yaml"
    f_yaml = _safe_yaml(f_rel)
    if f_yaml:
        iva = f_yaml.get("iva", {})
        if iva:
            _chk_close(errors, "ERROR [M2-Math-YAML]", f_rel, "iva perdida_bruta_anual", (iva["tarifa_vigente_pct"] - iva["tarifa_objetivo_pct"]) * iva["recaudacion_por_punto_usd"], iva["perdida_bruta_anual_usd"], 1.0)
        im = f_yaml.get("impuestos_municipales_patrimonio", {})
        if im:
            lb = im["recaudacion_historica_linea_base"]
            sm = im["mecanismo_sustitucion_aprobado"]
            _chk_close(errors, "ERROR [M2-Math-YAML]", f_rel, "total_gad_actual", lb["patente_municipal_actual_usd"] + lb["impuesto_1_5_por_mil_actual_usd"], lb["total_gad_actual_usd"], 1.0)
            _chk_close(errors, "ERROR [M2-Math-YAML]", f_rel, "recaudacion_estimada_sm_ir", sm["base_imponible_total_usd"] * sm["alicuota_regulada_pct"] / 100.0, sm["recaudacion_estimada_sm_ir_usd"], 1.0)
            _chk_close(errors, "ERROR [M2-Math-YAML]", f_rel, "recaudacion_total_reforma_gads", sm["recaudacion_estimada_sm_ir_usd"] + sm["tasa_habilitacion_rimpe_usd"], sm["recaudacion_total_reforma_gads_usd"], 1.0)
        glp_f = f_yaml.get("gas_glp", {})
        if glp_f:
            _chk_close(errors, "ERROR [M2-Math-YAML]", f_rel, "subsidio_unitario_actual", glp_f["costo_real_importacion_logistica_usd"] - glp_f["precio_cilindro_base_usd"], glp_f["subsidio_unitario_actual_usd"], 0.01)
            sc = glp_f["sistema_cupos_antifrontera_y_nacional"]
            _chk_close(errors, "ERROR [M2-Math-YAML]", f_rel, "ahorro_total_glp_ano_1", sc["fase_1_piloto_frontera"]["ahorro_contrabando_fronterizo_usd"] + sc["fase_2_nacional"]["ahorro_nacional_ano_1_usd"] + sc["ahorro_ajuste_precio_10pct_ano_1_usd"], sc["ahorro_total_glp_ano_1_usd"], 1.0)
        di = f_yaml.get("devolucion_iva", {})
        if di:
            seg = di["segmentacion"]
            disc = seg["discapacidad"]
            te = seg["tercera_edad"]
            _chk_close(errors, "ERROR [M2-Math-YAML]", f_rel, "devolucion_iva gasto_actual", disc["costo_anual_anterior_usd"] + te["costo_anual_anterior_usd"], di["gasto_actual_anual_usd"], 1.0)
            _chk_close(errors, "ERROR [M2-Math-YAML]", f_rel, "discapacidad ahorro", disc["costo_anual_anterior_usd"] - disc["costo_anual_reducido_usd"], disc["ahorro_fiscal_neto_usd"], 1.0)
            _chk_close(errors, "ERROR [M2-Math-YAML]", f_rel, "tercera_edad ahorro", te["costo_anual_anterior_usd"] - te["costo_anual_reducido_usd"], te["ahorro_fiscal_neto_usd"], 1.0)
            _chk_close(errors, "ERROR [M2-Math-YAML]", f_rel, "ahorro_total_devolucion_iva", disc["ahorro_fiscal_neto_usd"] + te["ahorro_fiscal_neto_usd"], di["ahorro_total_devolucion_iva_usd"], 1.0)
        bf = f_yaml.get("balance_consolidado", {})
        if bf:
            _chk_close(errors, "ERROR [M2-Math-YAML]", f_rel, "balance_neto Y1", bf["deficit_base_pge_usd"] + bf["perdida_iva_12pct_usd"] + bf["ano_1"]["total_medidas_compensatorias_usd"], bf["ano_1"]["balance_neto_usd"], 1.0)
            _chk_close(errors, "ERROR [M2-Math-YAML]", f_rel, "balance_neto Y3", bf["deficit_base_pge_usd"] + bf["perdida_iva_12pct_usd"] + bf["ano_3_regimen_permanente"]["total_medidas_compensatorias_usd"], bf["ano_3_regimen_permanente"]["balance_neto_usd"], 1.0)

    # 2. Tablas y líneas CAPEX en SUMMARY.md activos
    summary_paths = sorted((REPO_ROOT / "proyectos_ley").glob("*/SUMMARY.md"))
    for sp in summary_paths:
        rel_s = sp.relative_to(REPO_ROOT).as_posix()
        s_lines = sp.read_text(encoding="utf-8").splitlines()

        for tbl in _iter_md_tables(s_lines):
            hdr_cells = tbl[0][1]
            capex_col = next((idx for idx, c in enumerate(hdr_cells) if "capex" in c.lower()), None)
            if capex_col is None:
                continue
            tot_idx = next(
                (r_idx for r_idx, (_, cells) in enumerate(tbl[1:], start=1) if "total" in cells[0].lower() and "capex" in cells[0].lower()),
                None,
            )
            if tot_idx is not None and capex_col < len(tbl[tot_idx][1]):
                declared_tot = _parse_num(tbl[tot_idx][1][capex_col])
                phase_vals = [_parse_num(cells[capex_col]) for _, cells in tbl[1:tot_idx] if capex_col < len(cells)]
                if declared_tot is not None and phase_vals and all(v is not None for v in phase_vals):
                    calc_tot = sum(v for v in phase_vals if v is not None)
                    _chk_close(errors, "ERROR [M2-Math-CAPEX]", f"{rel_s}:{tbl[tot_idx][0]}", "suma tabla TOTAL CAPEX", calc_tot, declared_tot, 0.05)

        for ln, line in enumerate(s_lines, 1):
            st = line.strip()
            if st.startswith("|") or "TOTAL CAPEX" not in line.upper() or "|" not in line:
                continue
            segs = line.split("|")
            tot_pos = next((i for i, sg in enumerate(segs) if "TOTAL CAPEX" in sg.upper()), None)
            if tot_pos is None:
                continue
            m_tot = re.search(r":[\s*`]*([+-]?\d[\d,]*(?:\.\d+)?)\s*M\b", segs[tot_pos])
            if not m_tot:
                continue
            phase_nums: list[float] = []
            for sg in segs[:tot_pos]:
                m_ph = re.search(r":[\s*`]*([+-]?\d[\d,]*(?:\.\d+)?)\s*M\b", sg)
                if m_ph:
                    phase_nums.append(float(m_ph.group(1).replace(",", "")))
            if len(phase_nums) >= 2:
                _chk_close(errors, "ERROR [M2-Math-CAPEX]", f"{rel_s}:{ln}", "suma fases inline TOTAL CAPEX", sum(phase_nums), float(m_tot.group(1).replace(",", "")), 0.05)

    # 3. Verificaciones específicas de SUMMARY.md (PGE, ahorros, Payback y CNT drift)
    se_sum = REPO_ROOT / "proyectos_ley/subsidios_electricos/SUMMARY.md"
    if se_sum.is_file():
        se_rel = se_sum.relative_to(REPO_ROOT).as_posix()
        for ln, line in enumerate(se_sum.read_text(encoding="utf-8").splitlines(), 1):
            if "Cobertura Déficit PGE" in line:
                for yr, pct_s, num_s, den_s in re.findall(r"(\d{4})\s+`?([\d,.]+)%`?\s*\(`?([\d,.]+)\s*M`?\s*de\s*`?([\d,.]+)\s*M\s*USD`?\)", line):
                    pct_calc = float(num_s.replace(",", "")) / float(den_s.replace(",", "")) * 100.0
                    _chk_close(errors, "ERROR [M2-Math-Summary]", f"{se_rel}:{ln}", f"Cobertura PGE {yr}", pct_calc, float(pct_s.replace(",", "")), 0.15)
            elif "Ingresos / Ahorros" in line and "Total" in line and "→" in line:
                left, right = line.split("→", 1)
                comps = re.findall(r"\+([\d,.]+)(?:[–-]([\d,.]+))?\s*M\b", left)
                m_tot = re.search(r"Total\s+`?([\d,.]+)[–-]([\d,.]+)\s*M\s*USD", right)
                if comps and m_tot:
                    s_min = sum(float(a.replace(",", "")) for a, _ in comps)
                    s_max = sum(float((b or a).replace(",", "")) for a, b in comps)
                    d_min = float(m_tot.group(1).replace(",", ""))
                    d_max = float(m_tot.group(2).replace(",", ""))
                    _chk_close(errors, "ERROR [M2-Math-Summary]", f"{se_rel}:{ln}", "ahorro anual mínimo", s_min, d_min, 0.1)
                    if abs(s_max - d_max) > 0.1:
                        warnings.append(
                            f"WARN [M2-Math-Drift] {se_rel}:{ln}: suma techo de rubros ({s_max:.2f} M USD, por LOPAM/LOD +45–75 M) supera en {s_max - d_max:+.2f} M USD al Total declarado ({d_max:.2f} M USD heredado de Memoria_Tecnica_Economica.md:349)"
                        )

    sc_sum = REPO_ROOT / "proyectos_ley/subsidios_combustibles/SUMMARY.md"
    if sc_sum.is_file():
        sc_rel = sc_sum.relative_to(REPO_ROOT).as_posix()
        capex_cam: float | None = None
        for ln, line in enumerate(sc_sum.read_text(encoding="utf-8").splitlines(), 1):
            m_cr = re.search(r"Payback Crudo.*?`?([\d,.]+)\s*USD`?\s*CAPEX.*?`?([\d,.]+)\s*USD/año`?\s*ahorro bruto.*?`?([\d,.]+)%`?\s*fiscal\s*=\s*`?([\d,.]+)\s*USD/año.*?`?([\d,.]+)\s*años", line)
            if m_cr:
                capex_cam = float(m_cr.group(1).replace(",", ""))
                bruto = float(m_cr.group(2).replace(",", ""))
                tasa = float(m_cr.group(3).replace(",", ""))
                neto = float(m_cr.group(4).replace(",", ""))
                pb_cr = float(m_cr.group(5).replace(",", ""))
                _chk_close(errors, "ERROR [M2-Math-Payback]", f"{sc_rel}:{ln}", "flujo neto tras tasa 36.25%", bruto * (1.0 - tasa / 100.0), neto, 0.5)
                _chk_close(errors, "ERROR [M2-Math-Payback]", f"{sc_rel}:{ln}", "Payback Crudo camaronera", capex_cam / neto, pb_cr, 0.02)
            m_ac = re.search(r"Payback Acelerado.*?=\s*`?([\d,.]+)\s*USD/año.*?`?([\d,.]+)\s*años", line)
            if m_ac and capex_cam is not None:
                neto_ac = float(m_ac.group(1).replace(",", ""))
                pb_ac = float(m_ac.group(2).replace(",", ""))
                _chk_close(errors, "ERROR [M2-Math-Payback]", f"{sc_rel}:{ln}", "Payback Acelerado camaronera", capex_cam / neto_ac, pb_ac, 0.02)

    rf_sum = REPO_ROOT / "proyectos_ley/reforma_fiscal_tributaria/SUMMARY.md"
    if rf_sum.is_file():
        rf_rel = rf_sum.relative_to(REPO_ROOT).as_posix()
        rf_lines = rf_sum.read_text(encoding="utf-8").splitlines()
        for ln, line in enumerate(rf_lines, 1):
            m_tr = re.search(r"Trayectoria Fiscal.*?`?([\d,.]+)%`?.*?\(`?(-?[\d,.]+)`?\s*→.*?`?(-?[\d,.]+)\s*M\s*USD", line)
            if m_tr:
                pct_d = float(m_tr.group(1).replace(",", ""))
                base_d = abs(float(m_tr.group(2).replace(",", "")))
                y1_d = abs(float(m_tr.group(3).replace(",", "")))
                _chk_close(errors, "ERROR [M2-Math-Summary]", f"{rf_rel}:{ln}", "reducción déficit Año 1", (base_d - y1_d) / base_d * 100.0, pct_d, 0.15)
            m_pb = re.search(r"Payback Crudo.*?Flujo neto Año 1 de\s*`?([\d,.]+)\s*M\s*USD`?\s*frente a\s*`?([\d,.]+)\s*M\s*USD`?\s*CAPEX.*?`?([\d,.]+)\s*años", line)
            if m_pb:
                flujo = float(m_pb.group(1).replace(",", ""))
                capex = float(m_pb.group(2).replace(",", ""))
                pb_yr = float(m_pb.group(3).replace(",", ""))
                _chk_close(errors, "ERROR [M2-Math-Payback]", f"{rf_rel}:{ln}", "Payback Crudo fiscal", capex / flujo, pb_yr, 0.001)
            if f_yaml and re.search(r"\b140\s*M\s*Y3\b", line):
                cnt_y3 = f_yaml.get("cnt_sociedad_anonima", {}).get("impacto_financiero", {}).get("ano_3_dividendos_netos_usd")
                if cnt_y3 == 150000000:
                    warnings.append(
                        f"WARN [M2-Math-Drift] {rf_rel}:{ln}: cita '140 M Y3 CNT' vs 150.0 M USD en {f_rel.replace('SUMMARY.md', 'reforma_fiscal_tributaria.yaml')} y Memoria_Tecnica_Economica.md:264"
                    )

    # 4. Tablas consolidadas de Memorias profundas
    rf_mem = REPO_ROOT / "proyectos_ley/reforma_fiscal_tributaria/Memoria_Tecnica_Economica.md"
    if rf_mem.is_file():
        rf_mrel = rf_mem.relative_to(REPO_ROOT).as_posix()
        for tbl in _iter_md_tables(rf_mem.read_text(encoding="utf-8").splitlines()):
            tot_idx = next((i for i, (_, c) in enumerate(tbl) if "TOTAL MEDIDAS COMPENSATORIAS" in c[0].upper()), None)
            bal_idx = next((i for i, (_, c) in enumerate(tbl) if "BALANCE FISCAL NETO" in c[0].upper()), None)
            if tot_idx is None or bal_idx is None:
                continue
            def_idx = next((i for i, (_, c) in enumerate(tbl[:tot_idx]) if "DÉFICIT FISCAL BASE" in c[0].upper()), None)
            iva_idx = next((i for i, (_, c) in enumerate(tbl[:tot_idx]) if "PÉRDIDA BRUTA REDUCCIÓN IVA" in c[0].upper()), None)
            start_m = (iva_idx + 1) if iva_idx is not None else 1
            for col_idx, col_lbl in ((1, "Año 1"), (2, "Año 3")):
                m_sum = sum(_parse_num(tbl[r][1][col_idx]) or 0.0 for r in range(start_m, tot_idx))
                tot_decl = _parse_num(tbl[tot_idx][1][col_idx])
                bal_decl = _parse_num(tbl[bal_idx][1][col_idx])
                if tot_decl is not None:
                    _chk_close(errors, "ERROR [M2-Math-Tabla]", f"{rf_mrel}:{tbl[tot_idx][0]}", f"TOTAL MEDIDAS {col_lbl}", m_sum, tot_decl, 0.1)
                if def_idx is not None and iva_idx is not None and tot_decl is not None and bal_decl is not None:
                    d_v = _parse_num(tbl[def_idx][1][col_idx])
                    i_v = _parse_num(tbl[iva_idx][1][col_idx])
                    if d_v is not None and i_v is not None:
                        _chk_close(errors, "ERROR [M2-Math-Tabla]", f"{rf_mrel}:{tbl[bal_idx][0]}", f"BALANCE FISCAL {col_lbl}", d_v + i_v + tot_decl, bal_decl, 0.1)

    cb_bal = REPO_ROOT / "proyectos_ley/subsidios_combustibles/Balance_Subsidios_Dinamicos_Hoy.md"
    if cb_bal.is_file():
        cb_brel = cb_bal.relative_to(REPO_ROOT).as_posix()
        for tbl in _iter_md_tables(cb_bal.read_text(encoding="utf-8").splitlines()):
            t1_tot = next((i for i, (_, c) in enumerate(tbl) if "TOTAL SUBSIDIOS DIRECTOS" in c[0].upper()), None)
            if t1_tot is not None:
                sums = [0.0, 0.0, 0.0]
                for ln, c in tbl[1:t1_tot]:
                    v1, v2, v3, v4 = _parse_num(c[1]), _parse_num(c[2]), _parse_num(c[3]), _parse_num(c[4])
                    if None not in (v1, v2, v3):
                        assert v1 is not None and v2 is not None and v3 is not None
                        sums[0] += v1
                        sums[1] += v2
                        sums[2] += v3
                        _chk_close(errors, "ERROR [M2-Math-Tabla]", f"{cb_brel}:{ln}", f"fila '{c[0][:30]}' Base+Ahorro=Remanente", v1 + v2, v3, 0.05)
                        if v4 is not None and abs(v1) > 0:
                            _chk_close(errors, "ERROR [M2-Math-Tabla]", f"{cb_brel}:{ln}", f"fila '{c[0][:30]}' variación %", v2 / v1 * 100.0, v4, 0.05)
                tot_ln, tot_c = tbl[t1_tot]
                for idx_c, nm in ((1, "Base Previo"), (2, "Ahorro HOY"), (3, "Remanente")):
                    dv = _parse_num(tot_c[idx_c])
                    if dv is not None:
                        _chk_close(errors, "ERROR [M2-Math-Tabla]", f"{cb_brel}:{tot_ln}", f"TOTAL {nm}", sums[idx_c - 1], dv, 0.05)

            t2_sub = next((i for i, (_, c) in enumerate(tbl) if "SUBTOTAL AHORRO DIRECTO" in c[0].upper()), None)
            t2_tot = next((i for i, (_, c) in enumerate(tbl) if "ALIVIO FISCAL TOTAL CONSOLIDADO" in c[0].upper()), None)
            if t2_sub is not None and t2_tot is not None:
                tot_val = _parse_num(tbl[t2_tot][1][2])
                sub_calc = sum(_parse_num(c[2]) or 0.0 for _, c in tbl[1:t2_sub])
                sub_decl = _parse_num(tbl[t2_sub][1][2])
                if sub_decl is not None:
                    _chk_close(errors, "ERROR [M2-Math-Tabla]", f"{cb_brel}:{tbl[t2_sub][0]}", "SUBTOTAL AHORRO DIRECTO", sub_calc, sub_decl, 0.05)
                extra_rows = sum(_parse_num(c[2]) or 0.0 for _, c in tbl[t2_sub + 1 : t2_tot])
                if sub_decl is not None and tot_val is not None:
                    _chk_close(errors, "ERROR [M2-Math-Tabla]", f"{cb_brel}:{tbl[t2_tot][0]}", "ALIVIO FISCAL TOTAL", sub_decl + extra_rows, tot_val, 0.05)
                    pct_sum = 0.0
                    for r_i, (ln, c) in enumerate(tbl[1:t2_tot], start=1):
                        if r_i == t2_sub:
                            continue
                        mv = _parse_num(c[2])
                        pv = _parse_num(c[3])
                        if mv is not None and pv is not None:
                            pct_sum += pv
                            _chk_close(errors, "ERROR [M2-Math-Tabla]", f"{cb_brel}:{ln}", f"% sobre Total '{c[0][:25]}'", mv / tot_val * 100.0, pv, 0.05)
                    _chk_close(errors, "ERROR [M2-Math-Tabla]", f"{cb_brel}:{tbl[t2_tot][0]}", "suma % componentes", pct_sum, 100.0, 0.1)

    cb_mem = REPO_ROOT / "proyectos_ley/subsidios_combustibles/Memoria_Tecnica_Economica_Combustibles.md"
    if cb_mem.is_file():
        cb_mrel = cb_mem.relative_to(REPO_ROOT).as_posix()
        for tbl in _iter_md_tables(cb_mem.read_text(encoding="utf-8").splitlines()):
            s1 = next((i for i, (_, c) in enumerate(tbl) if "SUBTOTAL AHORRO SUBSIDIOS" in c[0].upper()), None)
            s2 = next((i for i, (_, c) in enumerate(tbl) if "SUBTOTAL AHORRO DIRECTO" in c[0].upper()), None)
            st_tot = next((i for i, (_, c) in enumerate(tbl) if "TOTAL ALIVIO FISCAL CONSOLIDADO" in c[0].upper()), None)
            if None not in (s1, s2, st_tot):
                assert s1 is not None and s2 is not None and st_tot is not None
                ncols = len(tbl[st_tot][1])
                for col in range(1, ncols):
                    col_name = tbl[0][1][col] if col < len(tbl[0][1]) else f"col{col}"
                    base_calc = sum(_parse_num(tbl[r][1][col]) or 0.0 for r in range(1, s1))
                    base_decl = _parse_num(tbl[s1][1][col])
                    dir_decl = _parse_num(tbl[s2][1][col])
                    tot_decl = _parse_num(tbl[st_tot][1][col])
                    if base_decl is not None:
                        _chk_close(errors, "ERROR [M2-Math-Tabla]", f"{cb_mrel}:{tbl[s1][0]}", f"{col_name} SUBTOTAL BASE", base_calc, base_decl, 0.05)
                    if base_decl is not None and dir_decl is not None:
                        tp_val = sum(_parse_num(tbl[r][1][col]) or 0.0 for r in range(s1 + 1, s2))
                        _chk_close(errors, "ERROR [M2-Math-Tabla]", f"{cb_mrel}:{tbl[s2][0]}", f"{col_name} SUBTOTAL DIRECTO", base_decl + tp_val, dir_decl, 0.05)
                    if dir_decl is not None and tot_decl is not None:
                        iva_val = sum(_parse_num(tbl[r][1][col]) or 0.0 for r in range(s2 + 1, st_tot))
                        _chk_close(errors, "ERROR [M2-Math-Tabla]", f"{cb_mrel}:{tbl[st_tot][0]}", f"{col_name} TOTAL CONSOLIDADO", dir_decl + iva_val, tot_decl, 0.05)

    se_bom = REPO_ROOT / "proyectos_ley/subsidios_electricos/Especificacion_Tecnica_Placa_Induccion_HeavyDuty_220V.md"
    if se_bom.is_file():
        bom_rel = se_bom.relative_to(REPO_ROOT).as_posix()
        for tbl in _iter_md_tables(se_bom.read_text(encoding="utf-8").splitlines()):
            fob_idx = next((i for i, (_, c) in enumerate(tbl) if "COSTO TOTAL INDUSTRIAL FOB" in c[0].upper()), None)
            pvp_idx = next((i for i, (_, c) in enumerate(tbl) if "PVP FINAL" in c[0].upper()), None)
            if fob_idx is not None:
                fob_calc = sum(_parse_num(tbl[r][1][2]) or 0.0 for r in range(1, fob_idx))
                fob_decl = _parse_num(tbl[fob_idx][1][2])
                if fob_decl is not None:
                    _chk_close(errors, "ERROR [M2-Math-Tabla]", f"{bom_rel}:{tbl[fob_idx][0]}", "BOM Placa 220V FOB", fob_calc, fob_decl, 0.05)
                if pvp_idx is not None and fob_decl is not None:
                    pvp_calc = fob_decl + sum(_parse_num(tbl[r][1][2]) or 0.0 for r in range(fob_idx + 1, pvp_idx))
                    pvp_decl = _parse_num(tbl[pvp_idx][1][2])
                    if pvp_decl is not None:
                        _chk_close(errors, "ERROR [M2-Math-Tabla]", f"{bom_rel}:{tbl[pvp_idx][0]}", "BOM Placa 220V PVP", pvp_calc, pvp_decl, 0.05)

    return errors, warnings


def main() -> int:
    parser = argparse.ArgumentParser(description="Linter determinista y auto-corrector de doctrina Olimpo")
    parser.add_argument("files", nargs="*", help="Rutas específicas de archivos .md")
    parser.add_argument("--all", action="store_true", help="Auditar todos los .md activos + enlaces, configs, paridad YAML y aritmética financiera")
    parser.add_argument("--changed", action="store_true", help="Auditar .md modificados o sin rastrear")
    parser.add_argument("--staged-diff", action="store_true", help="Auditar solo líneas añadidas en staging")
    parser.add_argument("--check-doctrina", action="store_true", help="Verificar sincronía de doctrina")
    parser.add_argument("--check-links", action="store_true", help="Verificar enlaces rotos en .md objetivos")
    parser.add_argument("--check-configs", action="store_true", help="Verificar sintaxis YAML/JSON")
    parser.add_argument("--check-parity", action="store_true", help="Verificar paridad YAML <-> SUMMARY.md")
    parser.add_argument("--check-math", action="store_true", help="Verificar aritmética financiera en YAML, SUMMARY.md y tablas consolidadas")
    parser.add_argument("--traps", action="store_true", help="Reportar palabras trampa léxica (Fase 0)")
    parser.add_argument("--fix", action="store_true", help="Autocorregir monedas USD, símbolos KaTeX y Fecha ISO en Bitácoras")
    parser.add_argument("--dry-run", action="store_true", help="Con --fix, mostrar diff sin escribir cambios")
    args = parser.parse_args()

    all_errors: list[str] = []
    all_warnings: list[str] = []
    all_traps: list[str] = []

    run_md_scan = not (
        (args.check_math or args.check_configs or args.check_parity or args.check_doctrina)
        and not (args.all or args.changed or args.staged_diff or args.files or args.fix or args.check_links or args.traps)
    )

    if args.staged_diff:
        errs, warns = check_staged_diff()
        all_errors.extend(errs)
        all_warnings.extend(warns)
    elif run_md_scan:
        targets: list[Path] = []
        if args.files:
            for f in args.files:
                p = Path(f) if Path(f).is_absolute() else (REPO_ROOT / f)
                if p.is_file() and is_active_md(str(p.relative_to(REPO_ROOT))):
                    targets.append(p)
        elif args.all:
            targets = list_all_active_mds()
        elif args.changed:
            targets = list_changed_active_mds()
        else:
            targets = list_changed_active_mds()

        if args.fix:
            modified_count = 0
            for path in targets:
                orig, updated = fix_file_content(path)
                if updated != orig:
                    modified_count += 1
                    rel = path.relative_to(REPO_ROOT).as_posix()
                    if args.dry_run:
                        diff = difflib.unified_diff(
                            orig.splitlines(),
                            updated.splitlines(),
                            fromfile=f"a/{rel}",
                            tofile=f"b/{rel}",
                            lineterm="",
                        )
                        print("\n".join(diff))
                    else:
                        path.write_text(updated, encoding="utf-8")
                        print(f"FIXED: {rel}")
            if args.dry_run:
                print(f"DRY-RUN: {modified_count} archivo(s) tendrían correcciones automáticas.")
                return 0
            print(f"FIX aplicado en {modified_count} archivo(s).")

        do_links = args.check_links or args.all
        for path in targets:
            errs, warns, traps = check_full_file(path, check_traps=args.traps, check_links=do_links)
            all_errors.extend(errs)
            all_warnings.extend(warns)
            all_traps.extend(traps)

    if args.check_configs or args.all:
        cerrs, cwarns = check_configs()
        all_errors.extend(cerrs)
        all_warnings.extend(cwarns)

    if args.check_parity or args.all:
        perrs, pwarns = check_yaml_summary_parity()
        all_errors.extend(perrs)
        all_warnings.extend(pwarns)

    if args.check_math or args.all:
        merrs, mwarns = check_financial_math()
        all_errors.extend(merrs)
        all_warnings.extend(mwarns)

    if args.check_doctrina or args.all:
        derrs, dwarns = check_doctrina_sync()
        all_errors.extend(derrs)
        all_warnings.extend(dwarns)

    for msg in all_errors + all_warnings + all_traps:
        print(msg)

    if not all_errors and not all_warnings and not all_traps:
        print("OK: sin violaciones doctrinales.")
    elif not all_errors:
        print(f"OK (0 errores; {len(all_warnings)} warnings, {len(all_traps)} traps).")

    return 1 if all_errors else 0


if __name__ == "__main__":
    sys.exit(main())
