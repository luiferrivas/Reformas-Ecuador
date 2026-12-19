#!/usr/bin/env python3
"""Hook PreToolUse seguro: valida staged diff o working tree antes de ejecutar git commit."""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
LINTER = Path(__file__).resolve().with_name("lint_doctrina.py")

_COMMIT_RE = re.compile(r"\bgit\b(?:\s+-\S+(?:\s+\S+)?)*\s+commit\b")
_COMBINED_ADD_RE = re.compile(r"\bgit\b[^\n]*\badd\b")
_COMMIT_ALL_RE = re.compile(
    r"\bgit\b(?:\s+-\S+(?:\s+\S+)?)*\s+commit\b[^\n]*(?:\s-[a-zA-Z]*a[a-zA-Z]*\b|\s--all\b)"
)
_CRITICAL_RE = re.compile(r"(?:^config/.*\.yaml$|SUMMARY\.md$|^AGENTS\.md$)")


def _resolve_repo_root(args: dict, payload: dict) -> Path | None:
    cwd_str = args.get("Cwd") or payload.get("cwd") or ""
    cmd = args.get("CommandLine") or ""
    if cwd_str:
        cwd_path = Path(cwd_str).resolve()
        try:
            cwd_path.relative_to(REPO_ROOT.resolve())
            return REPO_ROOT
        except ValueError:
            pass
    if REPO_ROOT.name in cmd:
        return REPO_ROOT
    return None


def _touched_files(repo_root: Path, use_changed: bool) -> list[str]:
    if use_changed:
        proc = subprocess.run(
            ["git", "status", "--porcelain"],
            cwd=repo_root,
            capture_output=True,
            text=True,
            timeout=4,
            check=False,
        )
        files = []
        for line in proc.stdout.splitlines():
            if len(line) > 3:
                entry = line[3:].strip()
                if " -> " in entry:
                    entry = entry.split(" -> ", 1)[1].strip()
                files.append(entry)
        return files

    proc = subprocess.run(
        ["git", "diff", "--cached", "--name-only", "--diff-filter=ACMR"],
        cwd=repo_root,
        capture_output=True,
        text=True,
        timeout=4,
        check=False,
    )
    return [l.strip() for l in proc.stdout.splitlines() if l.strip()]


def main() -> int:
    try:
        payload = json.load(sys.stdin)
    except Exception:
        print("{}")
        return 0

    tool_call = payload.get("toolCall") or {}
    if tool_call.get("name") != "run_command":
        print("{}")
        return 0

    args = tool_call.get("args") or {}
    cmd = args.get("CommandLine") or ""
    if not _COMMIT_RE.search(cmd):
        print("{}")
        return 0

    repo_root = _resolve_repo_root(args, payload)
    if repo_root is None:
        print("{}")
        return 0

    use_changed = bool(_COMBINED_ADD_RE.search(cmd) or _COMMIT_ALL_RE.search(cmd))
    lint_args = [sys.executable, str(LINTER), "--changed" if use_changed else "--staged-diff"]

    try:
        touched = _touched_files(repo_root, use_changed=use_changed)
        if any(_CRITICAL_RE.search(f.replace("\\", "/")) for f in touched):
            lint_args.extend(
                ["--check-configs", "--check-parity", "--check-math", "--check-doctrina"]
            )
        proc = subprocess.run(
            lint_args,
            cwd=repo_root,
            capture_output=True,
            text=True,
            timeout=9,
            check=False,
        )
    except Exception:
        print("{}")
        return 0

    if proc.returncode != 0:
        err_lines = [l.strip() for l in proc.stdout.splitlines() if l.strip().startswith("ERROR ")]
        summary = " | ".join(err_lines[:5]) if err_lines else proc.stdout.strip()[:400]
        mode = "working tree (--changed)" if use_changed else "staged diff"
        print(
            json.dumps(
                {
                    "decision": "deny",
                    "reason": f"Violaciones doctrinales en {mode} ({len(err_lines)} errores): {summary}",
                },
                ensure_ascii=False,
            )
        )
        return 0

    print("{}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
