#!/usr/bin/env python3
"""Linter determinista y auto-corrector de doctrina Olimpo (0 tokens LLM) para Reformas-Ecuador."""

from __future__ import annotations

import argparse
from datetime import datetime
import difflib
import json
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


def check_doctrina_sync() -> list[str]:
    errors: list[str] = []
    required = [
        REPO_ROOT / "AGENTS.md",
        REPO_ROOT / "config/agentes/doctrina.yaml",
        REPO_ROOT / "config/agentes/system_prompt_base.md",
        REPO_ROOT / "config/agentes/SUMMARY_TEMPLATE.md",
    ]
    for path in required:
        if not path.is_file():
            errors.append(f"ERROR [ZeroDrift-Doctrina] Falta archivo requerido: {path.relative_to(REPO_ROOT)}")
            continue
        txt = path.read_text(encoding="utf-8")
        if "YYYY-MM-DD" not in txt or not re.search(r"\bfecha\b", txt, re.IGNORECASE):
            errors.append(
                f"ERROR [ZeroDrift-Doctrina] {path.relative_to(REPO_ROOT)}: falta regla de Fecha ISO YYYY-MM-DD"
            )
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Linter determinista y auto-corrector de doctrina Olimpo")
    parser.add_argument("files", nargs="*", help="Rutas específicas de archivos .md")
    parser.add_argument("--all", action="store_true", help="Auditar todos los .md activos + enlaces, configs y paridad YAML")
    parser.add_argument("--changed", action="store_true", help="Auditar .md modificados o sin rastrear")
    parser.add_argument("--staged-diff", action="store_true", help="Auditar solo líneas añadidas en staging")
    parser.add_argument("--check-doctrina", action="store_true", help="Verificar sincronía de doctrina")
    parser.add_argument("--check-links", action="store_true", help="Verificar enlaces rotos en .md objetivos")
    parser.add_argument("--check-configs", action="store_true", help="Verificar sintaxis YAML/JSON")
    parser.add_argument("--check-parity", action="store_true", help="Verificar paridad YAML <-> SUMMARY.md")
    parser.add_argument("--traps", action="store_true", help="Reportar palabras trampa léxica (Fase 0)")
    parser.add_argument("--fix", action="store_true", help="Autocorregir monedas USD, símbolos KaTeX y Fecha ISO en Bitácoras")
    parser.add_argument("--dry-run", action="store_true", help="Con --fix, mostrar diff sin escribir cambios")
    args = parser.parse_args()

    all_errors: list[str] = []
    all_warnings: list[str] = []
    all_traps: list[str] = []

    if args.staged_diff:
        errs, warns = check_staged_diff()
        all_errors.extend(errs)
        all_warnings.extend(warns)
    else:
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

    if args.check_doctrina or args.all:
        all_errors.extend(check_doctrina_sync())

    for msg in all_errors + all_warnings + all_traps:
        print(msg)

    if not all_errors and not all_warnings and not all_traps:
        print("OK: sin violaciones doctrinales.")
    elif not all_errors:
        print(f"OK (0 errores; {len(all_warnings)} warnings, {len(all_traps)} traps).")

    return 1 if all_errors else 0


if __name__ == "__main__":
    sys.exit(main())
