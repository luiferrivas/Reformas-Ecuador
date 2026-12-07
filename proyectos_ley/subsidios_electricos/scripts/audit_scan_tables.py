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
