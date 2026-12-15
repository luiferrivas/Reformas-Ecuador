#!/usr/bin/env python3
"""Hook PreToolUse seguro: valida staged diff solo cuando se ejecuta git commit en Reformas-Ecuador."""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
LINTER = Path(__file__).resolve().with_name("lint_doctrina.py")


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
    if not re.search(r"\bgit\b(?:\s+-\S+(?:\s+\S+)?)*\s+commit\b", cmd):
        print("{}")
        return 0

    # Evitar interferir si el comando corre git commit en otro repositorio distinto
    cwd_str = payload.get("cwd") or ""
    in_repo = False
    if cwd_str:
        try:
            Path(cwd_str).resolve().relative_to(REPO_ROOT.resolve())
            in_repo = True
        except ValueError:
            in_repo = False

    if not in_repo and REPO_ROOT.name not in cmd:
        print("{}")
        return 0

    try:
        proc = subprocess.run(
            [sys.executable, str(LINTER), "--staged-diff"],
            cwd=REPO_ROOT,
            capture_output=True,
            text=True,
            timeout=8,
            check=False,
        )
    except Exception:
        print("{}")
        return 0

    if proc.returncode != 0:
        lines = [l.strip() for l in proc.stdout.splitlines() if l.strip().startswith("ERROR ")]
        summary = " | ".join(lines[:5]) if lines else proc.stdout.strip()[:400]
        print(
            json.dumps(
                {
                    "decision": "deny",
                    "reason": f"Violaciones doctrinales en staged diff ({len(lines)} errores): {summary}",
                },
                ensure_ascii=False,
            )
        )
        return 0

    print("{}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
