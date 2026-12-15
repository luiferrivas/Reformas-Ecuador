#!/usr/bin/env python3
"""Linter determinista de doctrina Olimpo (0 tokens LLM) para Reformas-Ecuador."""

from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]

INLINE_CODE_RE = re.compile(r"`[^`\n]*`")
UNESCAPED_DOLLAR_RE = re.compile(r"(?<!\\)\$")
CURRENCY_DOLLAR_RE = re.compile(r"(?<!\\)\$\d[\d,.]*(?:\s*[MKmk]\b|(?=\s|\)|,|;|\.|]|$))")
ISO_DATE_RE = re.compile(r"(?:\b\d{4}-\d{2}-\d{2}\b|YYYY-MM-DD)")
TRAPS_RE = re.compile(
    r"\b(fácilmente|óptimo|óptima|se\s+asume|aprovechando\s+la\s+sinergia|garantizado|garantizada|marginal)\b",
    re.IGNORECASE,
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
    # Remove single-line $$...$$ or $...$ math expressions when scanning prose outside tables.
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
        rel_paths = {
            str(p.relative_to(REPO_ROOT))
            for p in REPO_ROOT.rglob("*.md")
        }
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


def check_full_file(path: Path, check_traps: bool = False) -> tuple[list[str], list[str], list[str]]:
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

    # Check staged SUMMARY.md size and line lengths
    for rel in md_files:
        if Path(rel).name == "SUMMARY.md":
            content = run_git(["show", f":{rel}"])
            size_b = len(content.encode("utf-8"))
            if size_b > 46080:
                errors.append(
                    f"ERROR [M9-Summary-Truncado] {rel}: {size_b:,} B > 46,080 B"
                )
            elif size_b > 14000:
                warnings.append(
                    f"WARN [M9-Summary-Size] {rel}: {size_b:,} B > 14,000 B"
                )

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
    parser = argparse.ArgumentParser(description="Linter determinista de doctrina Olimpo")
    parser.add_argument("files", nargs="*", help="Rutas específicas de archivos .md")
    parser.add_argument("--all", action="store_true", help="Auditar todos los .md activos (excl. historico/)")
    parser.add_argument("--changed", action="store_true", help="Auditar .md modificados o sin rastrear")
    parser.add_argument("--staged-diff", action="store_true", help="Auditar solo líneas añadidas en staging")
    parser.add_argument("--check-doctrina", action="store_true", help="Verificar sincronía de doctrina")
    parser.add_argument("--traps", action="store_true", help="Reportar palabras trampa léxica (Fase 0)")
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
                if p.is_file():
                    targets.append(p)
        elif args.all:
            targets = list_all_active_mds()
        elif args.changed:
            targets = list_changed_active_mds()
        else:
            targets = list_changed_active_mds()

        for path in targets:
            errs, warns, traps = check_full_file(path, check_traps=args.traps)
            all_errors.extend(errs)
            all_warnings.extend(warns)
            all_traps.extend(traps)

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
