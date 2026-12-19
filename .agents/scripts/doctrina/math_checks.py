"""Orquestador de verificación aritmética determinista con detección anti silent-skip."""

from __future__ import annotations

from . import common
from .math_tables import check_md_capex_and_summaries, check_memorias_tables
from .math_yaml import check_all_yaml_math

_REQUIRED_CHECK_FILES = {
    "electricos_capex": "proyectos_ley/subsidios_electricos/SUMMARY.md",
    "combustibles_capex": "proyectos_ley/subsidios_combustibles/SUMMARY.md",
    "fiscal_capex": "proyectos_ley/reforma_fiscal_tributaria/SUMMARY.md",
    "electricos_pge": "proyectos_ley/subsidios_electricos/SUMMARY.md",
    "electricos_ahorros": "proyectos_ley/subsidios_electricos/SUMMARY.md",
    "combustibles_payback_crudo": "proyectos_ley/subsidios_combustibles/SUMMARY.md",
    "combustibles_payback_acel": "proyectos_ley/subsidios_combustibles/SUMMARY.md",
    "fiscal_trayectoria": "proyectos_ley/reforma_fiscal_tributaria/SUMMARY.md",
    "fiscal_payback": "proyectos_ley/reforma_fiscal_tributaria/SUMMARY.md",
    "fiscal_memoria_tabla": "proyectos_ley/reforma_fiscal_tributaria/Memoria_Tecnica_Economica.md",
    "combustibles_balance_t1": "proyectos_ley/subsidios_combustibles/Balance_Subsidios_Dinamicos_Hoy.md",
    "combustibles_balance_t2": "proyectos_ley/subsidios_combustibles/Balance_Subsidios_Dinamicos_Hoy.md",
    "combustibles_memoria_7col": "proyectos_ley/subsidios_combustibles/Memoria_Tecnica_Economica_Combustibles.md",
    "placa_220v_bom": "proyectos_ley/subsidios_electricos/Especificacion_Tecnica_Placa_Induccion_HeavyDuty_220V.md",
}


def check_financial_math() -> tuple[list[str], list[str]]:
    root = common.REPO_ROOT
    errors: list[str] = []
    warnings: list[str] = []
    fired = {k: 0 for k in _REQUIRED_CHECK_FILES}

    f_yaml = check_all_yaml_math(errors, warnings)
    check_md_capex_and_summaries(root, f_yaml, errors, warnings, fired)
    check_memorias_tables(root, errors, fired)

    for key, rel in _REQUIRED_CHECK_FILES.items():
        if (root / rel).is_file() and fired[key] == 0:
            errors.append(
                f"ERROR [M2-Math-MissingCheck] {rel}: el verificador '{key}' no hizo match "
                "(posible cambio de formato o redacción que ocultaría errores)"
            )

    return errors, warnings
