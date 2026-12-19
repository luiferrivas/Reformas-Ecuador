"""Auto-corrección determinista de monedas USD, símbolos KaTeX y columna Fecha en Bitácoras."""

from __future__ import annotations

import re
from datetime import datetime
from pathlib import Path

from . import common
from .common import INLINE_CODE_RE, is_separator_row, run_git, split_table_cells

_UNITS_RE = r"(?:kWh|MWh|kWp|mes|año|gal|bbl|cilindro|cil\.|km|día|h|t)"

# Patrones seguros para Fix-1 (solo fuera de code spans, code fences y bloques $$ ... $$)
FIX_RANGE_SLASH_UNIT_RE = re.compile(
    rf"(?<!\\)\$(\d[\d,.]*)(\s*(?:[-–a]|y)\s*)(?<!\\)\$(\d[\d,.]*)(/{_UNITS_RE}\b)"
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
FIX_SLASH_UNIT_RE = re.compile(rf"(?<!\\)\$(\d[\d,.]*)(/{_UNITS_RE}\b)")

FIX_INLINE_SYMBOLS = (
    (re.compile(r"\$\\rightarrow\$"), "→"),
    (re.compile(r"\$\\ge\$"), ">="),
    (re.compile(r"\$\\le\$"), "<="),
    (re.compile(r"\$\\pm\$"), "±"),
)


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


def _git_blame_dates(
    rel_path: str, start_line: int, end_line: int, fallback_date: str
) -> dict[int, str]:
    out = run_git(
        ["blame", "--date=short", "-L", f"{start_line},{end_line}", rel_path],
        cwd=common.REPO_ROOT,
    )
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
    rel_str = path.relative_to(common.REPO_ROOT).as_posix()
    fallback_date = datetime.fromtimestamp(path.stat().st_mtime).strftime("%Y-%m-%d")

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
