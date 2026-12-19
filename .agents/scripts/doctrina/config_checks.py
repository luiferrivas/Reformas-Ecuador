"""Validación de configs YAML/JSON, paridad contextual YAML <-> SUMMARY.md y sincronía de doctrina."""

from __future__ import annotations

import json
import re
from typing import Any

from . import common
from .common import load_yaml_file


def check_configs() -> tuple[list[str], list[str]]:
    root = common.REPO_ROOT
    errors: list[str] = []
    warnings: list[str] = []

    json_targets = []
    hooks_json = root / ".agents/hooks.json"
    if hooks_json.is_file():
        json_targets.append(hooks_json)
    schemas_dir = root / "config/schemas"
    if schemas_dir.is_dir():
        json_targets.extend(sorted(schemas_dir.glob("*.json")))

    for jp in json_targets:
        try:
            json.loads(jp.read_text(encoding="utf-8"))
        except Exception as exc:
            errors.append(f"ERROR [Config-JSON] {jp.relative_to(root)}: {exc}")

    yaml_targets = (
        sorted((root / "config").rglob("*.yaml")) if (root / "config").is_dir() else []
    )
    warned_no_parser = False
    for yp in yaml_targets:
        try:
            load_yaml_file(yp)
        except RuntimeError as exc:
            if str(exc) == "NO_YAML_PARSER" and not warned_no_parser:
                warnings.append(
                    "WARN [Config-YAML] sin parser pyyaml ni ruby disponible; sintaxis YAML omitida"
                )
                warned_no_parser = True
        except Exception as exc:
            errors.append(f"ERROR [Config-YAML] {yp.relative_to(root)}: {exc}")

    return errors, warnings


def _num_variants(val: Any) -> list[str]:
    if isinstance(val, bool) or val is None:
        return []
    if isinstance(val, int):
        variants = [str(val), f"{val:,}"]
        if abs(val) >= 1_000_000 and val % 100_000 == 0:
            m_val = val / 1_000_000.0
            variants.extend(
                [
                    f"{m_val:.2f}",
                    f"{m_val:.1f}",
                    f"{m_val:g}",
                    f"{m_val:,.2f}",
                    f"{m_val:,.1f}",
                ]
            )
        return list(dict.fromkeys(variants))
    if isinstance(val, float):
        variants = [f"{val:g}", f"{val:.2f}", f"{val:.1f}", f"{val:,.2f}", f"{val:,.1f}"]
        if val.is_integer():
            iv = int(val)
            variants.extend([str(iv), f"{iv:,}", f"{iv}.0"])
        return list(dict.fromkeys(variants))
    return [str(val)]


def _parity_specs() -> list[tuple[str, str, list[tuple[str, tuple[str, ...], str]]]]:
    return [
        (
            "config/reformas/subsidios_electricos.yaml",
            "proyectos_ley/subsidios_electricos/SUMMARY.md",
            [
                (
                    "umbrales_consumo.residencial.limite_preferente_base_kwh_mes",
                    ("umbrales_consumo", "residencial", "limite_preferente_base_kwh_mes"),
                    r"Umbral Residencial[^\n]*?(?<!\d){V}(?:/\d+)?\s*kWh",
                ),
                (
                    "umbrales_consumo.residencial.limite_preferente_induccion_kwh_mes",
                    ("umbrales_consumo", "residencial", "limite_preferente_induccion_kwh_mes"),
                    r"Umbral Residencial[^\n]*?(?<!\d){V}\s*kWh",
                ),
                (
                    "umbrales_consumo.soberania_alimentaria.nivel_1",
                    ("umbrales_consumo", "soberania_alimentaria", "nivel_1_comercio_minorista", "limite_preferente_kwh_mes"),
                    r"Soberanía Alimentaria[^\n]*?N1[^\n]*?(?<!\d){V}\s*kWh",
                ),
                (
                    "umbrales_consumo.soberania_alimentaria.nivel_2",
                    ("umbrales_consumo", "soberania_alimentaria", "nivel_2_procesamiento_artesanal", "limite_preferente_kwh_mes"),
                    r"Soberanía Alimentaria[^\n]*?N2[^\n]*?(?<!\d){V}\s*kWh",
                ),
                (
                    "modelo_tarifario.piso_residencial_usd_kwh",
                    ("modelo_tarifario", "piso_tarifario_minimo_legal", "tarifa_residencial_piso_usd_kwh"),
                    r"Piso BT[^\n]*?(?<!\d){V}\s*USD/kWh",
                ),
                (
                    "capping_vad.tope_perdidas_pct",
                    ("capping_perdidas_distribucion_vad", "limite_maximo_perdidas_reconocidas_pct"),
                    r"CNEL[^\n]*?(?<!\d){V}%",
                ),
            ],
        ),
        (
            "config/reformas/subsidios_combustibles.yaml",
            "proyectos_ley/subsidios_combustibles/SUMMARY.md",
            [
                (
                    "paquete_base.ano_1_m_usd",
                    ("balance_consolidado_5_anos", "paquete_base_modular", "ano_1_alivio_fiscal_caja_garantizado_m_usd"),
                    r"Paquete Base[^\n]*?\+?{V}\s*M\b",
                ),
                (
                    "paquete_ampliado.ano_6_5_m_usd",
                    ("balance_consolidado_5_anos", "paquete_ampliado_con_transporte_pesado", "ano_6_5_alivio_fiscal_permanente_m_usd"),
                    r"A6\.5\+[^\n]*?\+?{V}\s*M\s*USD",
                ),
                (
                    "buses.monto_extinguido_usd_anio",
                    ("fletes_especiales_y_derivados_menores", "buses_pasajeros", "monto_extinguido_usd_anio"),
                    r"Buses[^\n]*?(?<!\d){V}\s*M\s*USD",
                ),
                (
                    "buses.umbral_ev_usd",
                    ("fletes_especiales_y_derivados_menores", "buses_pasajeros", "umbral_capex_bus_electrico_competitivo_usd"),
                    r"EV competitivo[^\n]*?(?<!\d){V}\s*USD",
                ),
                (
                    "galapagos_amazonia.monto_usd_anio",
                    ("fletes_especiales_y_derivados_menores", "galapagos_amazonia", "monto_extinguido_usd_anio"),
                    r"Galápagos/Amazonía[^\n]*?(?<!\d){V}\s*M",
                ),
            ],
        ),
        (
            "config/reformas/reforma_fiscal_tributaria.yaml",
            "proyectos_ley/reforma_fiscal_tributaria/SUMMARY.md",
            [
                (
                    "iva.tarifa_objetivo_pct",
                    ("iva", "tarifa_objetivo_pct"),
                    r"Tarifa General IVA\s*\*{0,2}\s*\|\s*`?{V}%",
                ),
                (
                    "sm_ir.alicuota_pct",
                    ("impuestos_municipales_patrimonio", "mecanismo_sustitucion_aprobado", "alicuota_regulada_pct"),
                    r"Sobretasa Municipal[^\n]*?(?<!\d){V}%",
                ),
                (
                    "sm_ir.recaudacion_gads_usd",
                    ("impuestos_municipales_patrimonio", "mecanismo_sustitucion_aprobado", "recaudacion_total_reforma_gads_usd"),
                    r"Sobretasa Municipal[^\n]*?(?<!\d){V}\s*M\s*USD",
                ),
                (
                    "devolucion_iva.tercera_edad_sbu",
                    ("devolucion_iva", "segmentacion", "tercera_edad", "limite_ingresos_mensuales_sbu"),
                    r"Exención IVA Caja[^\n]*?(?<!\d){V}(?:\.0)?\s*SBU\b",
                ),
                (
                    "balance.ano_1_neto_usd",
                    ("balance_consolidado", "ano_1", "balance_neto_usd"),
                    r"(?:Balance.*Y1|Trayectoria Fiscal)[^\n]*?(?<![\d.]){V}\s*M\s*USD",
                ),
                (
                    "balance.ano_3_neto_usd",
                    ("balance_consolidado", "ano_3_regimen_permanente", "balance_neto_usd"),
                    r"(?:Balance.*Y3|superávit[^\n]*)[^\n]*?\+?{V}\s*M\s*USD",
                ),
            ],
        ),
    ]


def check_yaml_summary_parity() -> tuple[list[str], list[str]]:
    root = common.REPO_ROOT
    errors: list[str] = []
    warnings: list[str] = []

    for yaml_rel, sum_rel, checks in _parity_specs():
        yp = root / yaml_rel
        sp = root / sum_rel
        if not yp.is_file() or not sp.is_file():
            continue
        try:
            data = load_yaml_file(yp)
        except RuntimeError as exc:
            if str(exc) == "NO_YAML_PARSER":
                warnings.append(
                    "WARN [M9-Paridad-YAML] sin parser pyyaml ni ruby disponible; paridad omitida"
                )
                return errors, warnings
            continue
        except Exception as exc:
            errors.append(f"ERROR [M9-Paridad-YAML] {yaml_rel}: {exc}")
            continue

        sum_txt = sp.read_text(encoding="utf-8")
        for label, key_path, anchor_tpl in checks:
            cur = data
            missing = False
            for k in key_path:
                if isinstance(cur, dict) and k in cur:
                    cur = cur[k]
                else:
                    missing = True
                    break
            if missing or cur is None:
                continue
            variants = _num_variants(cur)
            matched = any(
                re.search(anchor_tpl.replace("{V}", re.escape(v)), sum_txt, re.IGNORECASE)
                for v in variants
            )
            if not matched:
                errors.append(
                    f"ERROR [M9-Paridad-YAML] {sum_rel}: falta valor contextual '{cur}' de {yaml_rel} ({label})"
                )

    return errors, warnings


def check_doctrina_sync() -> tuple[list[str], list[str]]:
    root = common.REPO_ROOT
    errors: list[str] = []
    warnings: list[str] = []
    required = [
        root / "AGENTS.md",
        root / "config/agentes/doctrina.yaml",
        root / "config/agentes/system_prompt_base.md",
        root / "config/agentes/SUMMARY_TEMPLATE.md",
    ]
    model_sync_files = {"AGENTS.md", "doctrina.yaml", "system_prompt_base.md"}
    for path in required:
        if not path.is_file():
            errors.append(
                f"ERROR [ZeroDrift-Doctrina] Falta archivo requerido: {path.relative_to(root)}"
            )
            continue
        rel = path.relative_to(root)
        txt = path.read_text(encoding="utf-8")
        if "YYYY-MM-DD" not in txt or not re.search(r"\bfecha\b", txt, re.IGNORECASE):
            errors.append(
                f"ERROR [ZeroDrift-Doctrina] {rel}: falta regla de Fecha ISO YYYY-MM-DD"
            )
        if path.name in model_sync_files:
            low = txt.lower()
            if "flash" not in low or "inherit" not in low:
                errors.append(
                    f"ERROR [ZeroDrift-Doctrina] {rel}: falta regla sincronizada flash/inherit (#2.1)"
                )
        if path.name == "AGENTS.md":
            size_b = len(path.read_bytes())
            if size_b > 7500:
                errors.append(
                    f"ERROR [ZeroDrift-Doctrina] {rel}: {size_b:,} B > 7,500 B (supera límite máximo de sistema)"
                )
            elif size_b > 6800:
                warnings.append(
                    f"WARN [ZeroDrift-Doctrina] {rel}: {size_b:,} B > 6,800 B (supera presupuesto objetivo)"
                )
    return errors, warnings
