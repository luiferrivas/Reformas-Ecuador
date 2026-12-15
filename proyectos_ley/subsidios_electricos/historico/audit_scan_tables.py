"""
ARCHIVO HISTORICO SUPERSEDIDO (Mandamiento 12 - Doctrina Olimpo)
================================================================================
Bitacora Forense de Decision y Descarte:
- Fecha de Archivo / Descarte: 2026-12-15
- Estado: Supersedido / Archivado en historico/ (0 referencias activas en el repo)
- Version Canonica Vigente Sustituta:
  file:///home/antigravity/luiferrivas/Reformas-Ecuador/.agents/scripts/lint_doctrina.py
- Causales Cuantitativas y Tecnicas de Descarte:
  1) Escaner uniproposito limitado a detectar literal '$' crudo en tablas de
     proyectos_ley/subsidios_electricos/*.md + README.md sin ignorar code spans
     ni bloques $$...$$, ni cubrir los demas subproyectos o hooks pre-commit.
  2) Funcionalidad integramente absorbida y ampliada por lint_doctrina.py
     (--all / --changed / --staged-diff / --fix / --check-math).
- Lecciones Antiamnesia:
  Evitar proliferacion de scripts desechables por subproyecto; usar siempre
  .agents/scripts/lint_doctrina.py para prevenir regresiones KaTeX y derivas.
================================================================================
"""

import glob
import os
import sys

files_to_check = sorted(glob.glob("proyectos_ley/subsidios_electricos/*.md")) + ["README.md"]

print("=== 1. SCANNING FOR ACTUAL MARKDOWN TABLES WITH '$' ===")
table_violations = []
for file_path in files_to_check:
    if not os.path.exists(file_path):
        continue
    with open(file_path, "r", encoding="utf-8") as f:
        lines = f.readlines()
    for idx, line in enumerate(lines, 1):
        stripped = line.strip()
        if stripped.startswith("|") and stripped.endswith("|") and "$" in stripped:
            table_violations.append((file_path, idx, stripped))

print(f"Total markdown table lines containing '$': {len(table_violations)}")
for tv in table_violations:
    print(f"  {tv[0]}:{tv[1]} -> {tv[2][:100]}")

if table_violations:
    sys.exit(1)
