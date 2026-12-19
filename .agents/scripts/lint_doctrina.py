#!/usr/bin/env python3
"""Linter determinista y auto-corrector de doctrina Olimpo (0 tokens LLM) para Reformas-Ecuador."""

from __future__ import annotations

import argparse
import difflib
import sys
from pathlib import Path

_SCRIPTS_DIR = Path(__file__).resolve().parent
if str(_SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS_DIR))

from doctrina import common  # noqa: E402
from doctrina.common import (  # noqa: E402
    _chk_close,
    is_active_md,
    list_all_active_mds,
    list_changed_active_mds,
    load_yaml_file,
    set_repo_root,
)
from doctrina.config_checks import (  # noqa: E402
    check_configs as _check_configs,
    check_doctrina_sync as _check_doctrina_sync,
    check_yaml_summary_parity as _check_yaml_summary_parity,
)
from doctrina.fixers import fix_file_content as _fix_file_content  # noqa: E402
from doctrina.math_checks import check_financial_math as _check_financial_math  # noqa: E402
from doctrina.md_checks import (  # noqa: E402
    check_full_file as _check_full_file,
    check_historico_headers as _check_historico_headers,
    check_links_in_file as _check_links_in_file,
    check_staged_diff as _check_staged_diff,
)

REPO_ROOT = common.REPO_ROOT


def _sync_root() -> Path:
    if REPO_ROOT != common.REPO_ROOT:
        set_repo_root(REPO_ROOT)
    return common.REPO_ROOT


def check_configs():
    _sync_root()
    return _check_configs()


def check_doctrina_sync():
    _sync_root()
    return _check_doctrina_sync()


def check_yaml_summary_parity():
    _sync_root()
    return _check_yaml_summary_parity()


def check_financial_math():
    _sync_root()
    return _check_financial_math()


def check_full_file(path: Path, check_traps: bool = False, check_links: bool = False):
    _sync_root()
    return _check_full_file(path, check_traps=check_traps, check_links=check_links)


def check_links_in_file(path: Path):
    _sync_root()
    return _check_links_in_file(path)


def check_staged_diff():
    _sync_root()
    return _check_staged_diff()


def check_historico_headers():
    _sync_root()
    return _check_historico_headers()


def fix_file_content(path: Path):
    _sync_root()
    return _fix_file_content(path)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Linter determinista y auto-corrector de doctrina Olimpo"
    )
    parser.add_argument("files", nargs="*", help="Rutas específicas de archivos .md")
    parser.add_argument(
        "--all",
        action="store_true",
        help="Auditar todos los .md activos + enlaces, configs, paridad YAML, aritmética e histórico",
    )
    parser.add_argument(
        "--changed", action="store_true", help="Auditar .md modificados o sin rastrear"
    )
    parser.add_argument(
        "--staged-diff", action="store_true", help="Auditar solo líneas añadidas en staging"
    )
    parser.add_argument(
        "--check-doctrina", action="store_true", help="Verificar sincronía de doctrina"
    )
    parser.add_argument(
        "--check-links", action="store_true", help="Verificar enlaces rotos en .md objetivos"
    )
    parser.add_argument(
        "--check-configs", action="store_true", help="Verificar sintaxis YAML/JSON"
    )
    parser.add_argument(
        "--check-parity",
        action="store_true",
        help="Verificar paridad contextual YAML <-> SUMMARY.md",
    )
    parser.add_argument(
        "--check-math",
        action="store_true",
        help="Verificar aritmética financiera en YAML, SUMMARY.md y tablas consolidadas",
    )
    parser.add_argument(
        "--check-historico",
        action="store_true",
        help="Verificar cabeceras file:/// en archivos de historico/ (Mandamiento 12)",
    )
    parser.add_argument(
        "--traps", action="store_true", help="Reportar palabras trampa léxica (Fase 0)"
    )
    parser.add_argument(
        "--outline",
        action="store_true",
        help="Mapa de secciones (rango de líneas, bytes, !N líneas >800 B) de los archivos dados",
    )
    parser.add_argument(
        "--outline-depth", type=int, default=3, help="Nivel máximo de encabezado (def. 3)"
    )
    parser.add_argument(
        "--fix",
        action="store_true",
        help="Autocorregir monedas USD, símbolos KaTeX y Fecha ISO en Bitácoras",
    )
    parser.add_argument(
        "--dry-run", action="store_true", help="Con --fix, mostrar diff sin escribir cambios"
    )
    args = parser.parse_args()

    if args.outline:
        from doctrina.outline import build_outline

        for f in args.files:
            print("\n".join(build_outline(Path(f), args.outline_depth)))
        return 0

    root = _sync_root()
    all_errors: list[str] = []
    all_warnings: list[str] = []
    all_traps: list[str] = []

    only_checks = (
        args.check_math
        or args.check_configs
        or args.check_parity
        or args.check_doctrina
        or args.check_historico
    )
    has_md_mode = (
        args.all
        or args.changed
        or args.staged_diff
        or bool(args.files)
        or args.fix
        or args.check_links
        or args.traps
    )
    run_md_scan = not (only_checks and not has_md_mode)

    if args.staged_diff:
        errs, warns = check_staged_diff()
        all_errors.extend(errs)
        all_warnings.extend(warns)
    elif run_md_scan:
        targets: list[Path] = []
        if args.files:
            for f in args.files:
                p = Path(f) if Path(f).is_absolute() else (root / f)
                if p.is_file() and is_active_md(str(p.relative_to(root))):
                    targets.append(p)
        elif args.all:
            targets = list_all_active_mds()
        else:
            targets = list_changed_active_mds()

        if args.fix:
            modified_count = 0
            for path in targets:
                orig, updated = fix_file_content(path)
                if updated != orig:
                    modified_count += 1
                    rel = path.relative_to(root).as_posix()
                    if args.dry_run:
                        diff = difflib.unified_diff(
                            orig.splitlines(),
                            updated.splitlines(),
                            fromfile=f"a/{rel}",
                            tofile=f"b/{rel}",
                            lineterm="",
                        )
                        print("\n".join(diff))
                    else:
                        path.write_text(updated, encoding="utf-8")
                        print(f"FIXED: {rel}")
            if args.dry_run:
                print(
                    f"DRY-RUN: {modified_count} archivo(s) tendrían correcciones automáticas."
                )
                return 0
            print(f"FIX aplicado en {modified_count} archivo(s).")

        do_links = args.check_links or args.all
        for path in targets:
            errs, warns, traps = check_full_file(
                path, check_traps=args.traps, check_links=do_links
            )
            all_errors.extend(errs)
            all_warnings.extend(warns)
            all_traps.extend(traps)

    if args.check_configs or args.all:
        cerrs, cwarns = check_configs()
        all_errors.extend(cerrs)
        all_warnings.extend(cwarns)

    if args.check_parity or args.all:
        perrs, pwarns = check_yaml_summary_parity()
        all_errors.extend(perrs)
        all_warnings.extend(pwarns)

    if args.check_math or args.all:
        merrs, mwarns = check_financial_math()
        all_errors.extend(merrs)
        all_warnings.extend(mwarns)

    if args.check_doctrina or args.all:
        derrs, dwarns = check_doctrina_sync()
        all_errors.extend(derrs)
        all_warnings.extend(dwarns)

    if args.check_historico or args.all:
        all_warnings.extend(check_historico_headers())

    for msg in all_errors + all_warnings + all_traps:
        print(msg)

    if not all_errors and not all_warnings and not all_traps:
        print("OK: sin violaciones doctrinales.")
    elif not all_errors:
        print(
            f"OK (0 errores; {len(all_warnings)} warnings, {len(all_traps)} traps)."
        )

    return 1 if all_errors else 0


__all__ = [
    "REPO_ROOT",
    "_chk_close",
    "check_configs",
    "check_doctrina_sync",
    "check_financial_math",
    "check_full_file",
    "check_historico_headers",
    "check_links_in_file",
    "check_staged_diff",
    "check_yaml_summary_parity",
    "fix_file_content",
    "load_yaml_file",
    "main",
]

if __name__ == "__main__":
    sys.exit(main())
