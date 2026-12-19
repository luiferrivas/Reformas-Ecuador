"""Utilidades compartidas, parsing Markdown y caché YAML en memoria."""

from __future__ import annotations

import json
import re
import shutil
import subprocess
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[3]
_YAML_CACHE: dict[Path, Any] = {}

INLINE_CODE_RE = re.compile(r"(`[^`\n]*`)")
UNESCAPED_DOLLAR_RE = re.compile(r"(?<!\\)\$")
CURRENCY_DOLLAR_RE = re.compile(
    r"(?<!\\)\$\d[\d,.]*(?:\s*[MKmk]\b|(?=\s|\)|,|;|\.|]|$))"
)
ISO_DATE_RE = re.compile(r"(?:\b\d{4}-\d{2}-\d{2}\b|YYYY-MM-DD)")
MD_LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")


def get_repo_root() -> Path:
    return REPO_ROOT


def set_repo_root(path: Path) -> None:
    global REPO_ROOT
    REPO_ROOT = path
    clear_yaml_cache()


def clear_yaml_cache() -> None:
    _YAML_CACHE.clear()


def is_active_md(path_str: str) -> bool:
    norm = path_str.replace("\\", "/")
    if not norm.endswith(".md"):
        return False
    parts = norm.split("/")
    return "historico" not in parts and ".git" not in parts


def is_meta_doc(path_str: str) -> bool:
    norm = path_str.replace("\\", "/")
    while norm.startswith("./"):
        norm = norm[2:]
    return (
        norm == "AGENTS.md"
        or norm.startswith(".agents/")
        or norm.startswith("config/agentes/")
    )


def strip_inline_code(line: str) -> str:
    return INLINE_CODE_RE.sub("", line)


def strip_inline_math(line: str) -> str:
    cleaned = re.sub(r"\$\$[^$]+?\$\$", "", line)
    cleaned = re.sub(
        r"(?<!\\)\$[^$\n]*?(?<![\\\d.,])\b[a-zA-Z\\_{}^][^$\n]*?(?<!\\)\$",
        "",
        cleaned,
    )
    return cleaned


def run_git(args: list[str], cwd: Path | None = None) -> str:
    res = subprocess.run(
        ["git", *args],
        cwd=cwd or REPO_ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    return res.stdout


def list_all_active_mds() -> list[Path]:
    root = REPO_ROOT
    out = run_git(["ls-files", "*.md", "**/*.md"], cwd=root)
    untracked = run_git(
        ["ls-files", "--others", "--exclude-standard", "*.md", "**/*.md"],
        cwd=root,
    )
    rel_paths = {p.strip() for p in (out + "\n" + untracked).splitlines() if p.strip()}
    if not rel_paths:
        rel_paths = {str(p.relative_to(root)) for p in root.rglob("*.md")}
    return sorted(root / p for p in rel_paths if is_active_md(p) and (root / p).is_file())


def list_changed_active_mds() -> list[Path]:
    root = REPO_ROOT
    changed = run_git(["diff", "--name-only", "HEAD"], cwd=root)
    staged = run_git(["diff", "--name-only", "--cached"], cwd=root)
    untracked = run_git(["ls-files", "--others", "--exclude-standard"], cwd=root)
    rel_paths = {
        p.strip()
        for p in (changed + "\n" + staged + "\n" + untracked).splitlines()
        if p.strip()
    }
    return sorted(root / p for p in rel_paths if is_active_md(p) and (root / p).is_file())


def is_separator_row(line: str) -> bool:
    cells = [c.strip() for c in line.strip().strip("|").split("|")]
    return bool(cells) and all(re.fullmatch(r":?-{3,}:?", c) for c in cells if c)


def split_table_cells(line: str) -> list[str]:
    return [c.strip() for c in line.strip().strip("|").split("|")]


def load_yaml_file(path: Path) -> Any:
    key = path.resolve()
    if key in _YAML_CACHE:
        return _YAML_CACHE[key]

    try:
        import yaml  # type: ignore

        with path.open("r", encoding="utf-8") as fh:
            data = yaml.safe_load(fh)
        _YAML_CACHE[key] = data
        return data
    except ImportError:
        pass

    ruby = shutil.which("ruby")
    if ruby:
        proc = subprocess.run(
            [
                ruby,
                "-ryaml",
                "-rjson",
                "-e",
                "puts JSON.generate(YAML.load_file(ARGV[0]))",
                str(path),
            ],
            capture_output=True,
            text=True,
            check=False,
        )
        if proc.returncode != 0:
            raise ValueError(
                proc.stderr.strip() or f"Error de sintaxis YAML en {path.name}"
            )
        data = json.loads(proc.stdout)
        _YAML_CACHE[key] = data
        return data

    raise RuntimeError("NO_YAML_PARSER")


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
