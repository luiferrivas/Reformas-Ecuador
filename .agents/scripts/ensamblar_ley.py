#!/usr/bin/env python3
"""Ensambla la Ley final insertando la Exposición de Motivos (0 tokens LLM).

Uso: python3 .agents/scripts/ensamblar_ley.py [carpeta_subproyecto]
Salida: <carpeta>/dist/Proyecto_Ley_Final.md (no versionado).
"""
import re
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[2]
base = root / (sys.argv[1] if len(sys.argv) > 1 else "proyectos_ley/subsidios_electricos")
ley = next(base.glob("Proyecto_Ley_*.md"))
expo = base / "Exposicion_de_Motivos_y_Considerandos.md"
m = re.search(r"<!-- INICIO_EXPOSICION -->\n(.*?)<!-- FIN_EXPOSICION -->", expo.read_text(encoding="utf-8"), re.S)
if not m:
    sys.exit("ERROR: marcadores INICIO/FIN_EXPOSICION no encontrados")
txt = ley.read_text(encoding="utf-8")
if "<!-- INSERTAR:EXPOSICION -->" not in txt:
    sys.exit("ERROR: marcador INSERTAR:EXPOSICION ausente en la ley")
out = base / "dist" / "Proyecto_Ley_Final.md"
out.parent.mkdir(exist_ok=True)
out.write_text(txt.replace("<!-- INSERTAR:EXPOSICION -->", m.group(1).strip("\n")), encoding="utf-8")
print(f"OK {out.relative_to(root)} {out.stat().st_size} B")
