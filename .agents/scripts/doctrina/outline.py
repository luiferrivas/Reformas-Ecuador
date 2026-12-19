"""Mapa de secciones (outline) con rangos de línea y bytes, a cero tokens LLM."""

from __future__ import annotations

import re
from pathlib import Path

HEADING_RE = re.compile(r"^(#{1,6})\s+(.*\S)\s*$")
FENCE_RE = re.compile(r"^\s*(```|~~~)")
LONG_LINE_BYTES = 800


def build_outline(path: Path, max_level: int = 3) -> list[str]:
    """Devuelve líneas `L<ini>-<fin> <bytes>B [!N] <#..> título` por sección."""
    lines = path.read_text(encoding="utf-8").splitlines()
    heads: list[tuple[int, int, str]] = []  # (idx0, level, title)
    in_fence = False
    in_math = False
    for i, line in enumerate(lines):
        if FENCE_RE.match(line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if line.strip() == "$$":
            in_math = not in_math
            continue
        if in_math:
            continue
        m = HEADING_RE.match(line)
        if m and len(m.group(1)) <= max_level:
            heads.append((i, len(m.group(1)), m.group(2)))
    total = len(lines)
    out = [f"# {path} — {total} líneas, {path.stat().st_size} B"]
    if not heads:
        return out + ["(sin encabezados)"]
    for k, (idx, lvl, title) in enumerate(heads):
        end = heads[k + 1][0] if k + 1 < len(heads) else total
        chunk = lines[idx:end]
        size = sum(len(x.encode("utf-8")) + 1 for x in chunk)
        long_n = sum(1 for x in chunk if len(x.encode("utf-8")) > LONG_LINE_BYTES)
        flag = f" !{long_n}" if long_n else ""
        title = title if len(title) <= 70 else title[:67] + "..."
        out.append(f"L{idx + 1}-{end} {size}B{flag} {'#' * lvl} {title}")
    return out
