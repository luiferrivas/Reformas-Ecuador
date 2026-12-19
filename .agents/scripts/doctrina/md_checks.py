"""Validación de archivos Markdown: KaTeX, USD, Fecha ISO, trampas limpias, enlaces, staged diff e histórico."""

from __future__ import annotations

import re
from pathlib import Path

from . import common
from .common import (
    CURRENCY_DOLLAR_RE,
    ISO_DATE_RE,
    MD_LINK_RE,
    UNESCAPED_DOLLAR_RE,
    is_active_md,
    is_meta_doc,
    is_separator_row,
    run_git,
    split_table_cells,
    strip_inline_code,
    strip_inline_math,
)

TRAPS_RE = re.compile(
    r"\b(fácilmente|óptimo|óptima|se\s+asume|aprovechando\s+la\s+sinergia|garantizado|garantizada|marginal)\b",
    re.IGNORECASE,
)

_TECH_MARGINAL_BEFORE_RE = re.compile(
    r"(?:costo|tarifa|rebaja|descuento|desc\.|exoneraci[óo]n|precio|upside|tramo|bloque|"
    r"tope|operativo|adicional|t[eé]rmic\w*|horari\w*|el[eé]ctric\w*|kwh(?:/mes)?|efecto|"
    r"beneficio|diferencial|estrictamente|50%|%)\s+`?$",
    re.IGNORECASE,
)
_TECH_MARGINAL_AFTER_RE = re.compile(
    r"^`?\s+(?:de\s+generaci|de\s+red|horari\w*|t[eé]rmic\w*|por\s+tramos|"
    r"secundari\w*|sobre\s+primeros|cenace|del\s+cincuenta|en\s+|3ra\s+edad)",
    re.IGNORECASE,
)


def _mask_inline_code(line: str) -> str:
    return re.sub(r"`[^`\n]*`", lambda m: " " * len(m.group(0)), line)


def _is_legit_technical_marginal(text: str, start: int, end: int) -> bool:
    before = text[max(0, start - 35) : start]
    after = text[end : min(len(text), end + 35)]
    if before.rstrip().endswith("(") and after.lstrip().startswith(")"):
        return True
    if _TECH_MARGINAL_BEFORE_RE.search(before):
        return True
    if _TECH_MARGINAL_AFTER_RE.search(after):
        return True
    return False


def _format_trap_context(text: str, start: int, end: int, radius: int = 45) -> str:
    left = max(0, start - radius)
    right = min(len(text), end + radius)
    pre = ("..." if left > 0 else "") + text[left:start]
    post = text[end:right] + ("..." if right < len(text) else "")
    return f"{pre}[{text[start:end]}]{post}".strip()


def _compute_line_states(lines: list[str]) -> list[tuple[bool, bool, bool]]:
    """Devuelve por cada línea (0-indexed): (skip_fence, skip_math, in_bitacora_section)."""
    states: list[tuple[bool, bool, bool]] = []
    in_fence = False
    in_math = False
    in_bit = False

    for line in lines:
        s = line.strip()
        if s.startswith("```") or s.startswith("~~~"):
            states.append((True, in_math, in_bit))
            in_fence = not in_fence
            continue
        if in_fence:
            states.append((True, in_math, in_bit))
            continue

        if s == "$$" or (s.startswith("$$") and not s.endswith("$$")):
            states.append((False, True, in_bit))
            in_math = not in_math
            continue
        if s.startswith("$$") and s.endswith("$$") and len(s) > 2:
            states.append((False, True, in_bit))
            continue
        if in_math:
            states.append((False, True, in_bit))
            continue

        if re.match(r"^#{1,6}\s+", s):
            in_bit = bool(re.search(r"bit[áa]cora.*decision", s, re.IGNORECASE))
        states.append((False, False, in_bit))

    return states


def check_links_in_file(path: Path) -> list[str]:
    root = common.REPO_ROOT
    errors: list[str] = []
    rel = path.relative_to(root)
    lines = path.read_text(encoding="utf-8").splitlines()
    states = _compute_line_states(lines)
    for idx, line in enumerate(lines, 1):
        in_fence, _, _ = states[idx - 1]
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


def check_full_file(
    path: Path, check_traps: bool = False, check_links: bool = False
) -> tuple[list[str], list[str], list[str]]:
    root = common.REPO_ROOT
    errors: list[str] = []
    warnings: list[str] = []
    traps: list[str] = []
    rel = path.relative_to(root)
    rel_str = rel.as_posix()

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

    states = _compute_line_states(lines)
    bitacora_table_state: str | None = None
    fecha_col_idx: int | None = None
    skip_traps = (not check_traps) or is_meta_doc(rel_str)

    for idx, line in enumerate(lines, 1):
        in_fence, in_math, in_bitacora_sec = states[idx - 1]
        if in_fence or in_math:
            continue

        stripped = line.strip()
        if re.match(r"^#{1,6}\s+", stripped):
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

        if not skip_traps:
            masked_line = _mask_inline_code(line)
            for m in TRAPS_RE.finditer(masked_line):
                if m.group(1).lower() == "marginal" and _is_legit_technical_marginal(
                    line.replace("`", ""),
                    m.start() - line[: m.start()].count("`"),
                    m.end() - line[: m.end()].count("`"),
                ):
                    continue
                snippet = _format_trap_context(line, m.start(), m.end(), radius=45)
                traps.append(f"TRAP [Fase-0] {rel}:{idx} [{m.group(1)}]: {snippet}")

    if check_links:
        errors.extend(check_links_in_file(path))

    return errors, warnings, traps


def check_staged_diff() -> tuple[list[str], list[str]]:
    root = common.REPO_ROOT
    errors: list[str] = []
    warnings: list[str] = []

    staged_files = [
        p.strip()
        for p in run_git(
            ["diff", "--cached", "--name-only", "--diff-filter=ACMR"], cwd=root
        ).splitlines()
        if p.strip()
    ]
    md_files = [p for p in staged_files if is_active_md(p)]
    if not md_files:
        return errors, warnings

    staged_blobs: dict[str, tuple[list[str], list[tuple[bool, bool, bool]]]] = {}
    for rel in md_files:
        content = run_git(["show", f":{rel}"], cwd=root)
        b_lines = content.splitlines()
        staged_blobs[rel] = (b_lines, _compute_line_states(b_lines))
        if Path(rel).name == "SUMMARY.md":
            size_b = len(content.encode("utf-8"))
            if size_b > 46080:
                errors.append(f"ERROR [M9-Summary-Truncado] {rel}: {size_b:,} B > 46,080 B")
            elif size_b > 14000:
                warnings.append(f"WARN [M9-Summary-Size] {rel}: {size_b:,} B > 14,000 B")

    diff_txt = run_git(["diff", "--cached", "-U0", "--", *md_files], cwd=root)
    cur_file = ""
    cur_line = 0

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
        if cur_file and cur_file in staged_blobs:
            b_lines, states = staged_blobs[cur_file]
            if 1 <= cur_line <= len(states):
                in_fence, in_math, in_bit = states[cur_line - 1]
            else:
                in_fence, in_math, in_bit = False, False, False

            if in_fence or in_math:
                cur_line += 1
                continue

            stripped = line.strip()
            no_code = strip_inline_code(line)
            is_table = stripped.startswith("|") and stripped.endswith("|")

            if is_table:
                if r"\begin{array}" in no_code or UNESCAPED_DOLLAR_RE.search(no_code):
                    errors.append(
                        f"ERROR [M5-KaTeX-Tabla] {cur_file}:{cur_line}: símbolo '$' o '\\begin{{array}}' en tabla Markdown"
                    )
                if re.search(r"\bAlternativa\b", stripped, re.I) and re.search(
                    r"\bDecisi[óo]n\b", stripped, re.I
                ):
                    if not re.search(r"\bFecha\b", stripped, re.I):
                        errors.append(
                            f"ERROR [M6-Bitacora-Fecha-ISO] {cur_file}:{cur_line}: cabecera de Bitácora sin columna 'Fecha'"
                        )
                elif in_bit and not is_separator_row(stripped):
                    in_table_body = False
                    for back_idx in range(min(cur_line - 1, len(b_lines) - 1), -1, -1):
                        b_str = b_lines[back_idx].strip()
                        if re.match(r"^#{1,6}\s+", b_str):
                            break
                        if b_str and not (b_str.startswith("|") and b_str.endswith("|")):
                            in_table_body = False
                            break
                        if is_separator_row(b_str):
                            in_table_body = True
                            break
                    if in_table_body:
                        cells = split_table_cells(stripped)
                        if (
                            cells
                            and not re.search(r"\bFecha\b", cells[0], re.I)
                            and not ISO_DATE_RE.search(cells[0])
                        ):
                            errors.append(
                                f"ERROR [M6-Bitacora-Fecha-ISO] {cur_file}:{cur_line}: fila de Bitácora sin fecha ISO YYYY-MM-DD"
                            )
            else:
                prose_check = strip_inline_math(no_code)
                if CURRENCY_DOLLAR_RE.search(prose_check):
                    errors.append(
                        f"ERROR [M8-Moneda-USD] {cur_file}:{cur_line}: literal monetario con '$' en vez de 'USD'"
                    )
                lb = len(line.encode("utf-8"))
                if lb > 800:
                    warnings.append(
                        f"WARN [M9-Linea-Larga] {cur_file}:{cur_line}: {lb:,} B > 800 B (línea nueva)"
                    )
        cur_line += 1

    return errors, warnings


def check_historico_headers() -> list[str]:
    root = common.REPO_ROOT
    warnings: list[str] = []
    hist_root = root / "proyectos_ley"
    if not hist_root.is_dir():
        return warnings
    for md in sorted(hist_root.glob("*/historico/*.md")):
        if md.name.upper() == "README.MD":
            continue
        head = "\n".join(md.read_text(encoding="utf-8").splitlines()[:40])
        if "file:///" not in head:
            rel = md.relative_to(root).as_posix()
            warnings.append(
                f"WARN [M12-Historico-Header] {rel}: cabecera sin enlace file:/// a versión canónica vigente"
            )
    return warnings
