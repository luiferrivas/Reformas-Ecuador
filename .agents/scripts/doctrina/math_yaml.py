"""Identidades aritméticas deterministas en config/reformas/*.yaml."""

from __future__ import annotations

import math
from typing import Any

from . import common
from .common import _chk_close, load_yaml_file


def _safe_yaml(rel: str, errors: list[str], warnings: list[str]) -> dict[str, Any] | None:
    yp = common.REPO_ROOT / rel
    if not yp.is_file():
        return None
    try:
        data = load_yaml_file(yp)
        return data if isinstance(data, dict) else None
    except RuntimeError as exc:
        if str(exc) == "NO_YAML_PARSER":
            warnings.append(f"WARN [M2-Math-YAML] {rel}: sin parser pyyaml ni ruby disponible")
            return None
        errors.append(f"ERROR [M2-Math-YAML] {rel}: {exc}")
        return None
    except Exception as exc:
        errors.append(f"ERROR [M2-Math-YAML] {rel}: {exc}")
        return None


def _check_electricos_yaml(errors: list[str], warnings: list[str]) -> None:
    rel = "config/reformas/subsidios_electricos.yaml"
    y = _safe_yaml(rel, errors, warnings)
    if not y:
        return
    tag = "ERROR [M2-Math-YAML]"
    ben = y.get("balance_energetico_nacional", {})
    dp = ben.get("demanda_protegida", {})
    if dp:
        dp_sum = sum(
            dp[k]
            for k in (
                "residencial_demanda_gwh_mes",
                "alimentaria_demanda_gwh_mes",
                "agroindustria_consumo_nacional_gwh_mes",
                "salud_publica_rpis_gwh_mes",
                "educacion_publica_fiscal_gwh_mes",
                "juntas_riego_campesino_comunitario_gwh_mes",
                "industria_farmaceutica_genericos_gwh_mes",
            )
        )
        _chk_close(errors, tag, rel, "demanda_protegida GWh/mes", dp_sum, dp["demanda_protegida_total_gwh_mes"], 0.05)
        _chk_close(errors, tag, rel, "demanda_protegida GWh/año", dp_sum * 12.0, dp["demanda_protegida_total_gwh_ano"], 0.5)

    p2 = ben.get("demanda_prioritaria_p2", {})
    oh = ben.get("oferta_hidroelectrica_nacional", {})
    if p2 and dp:
        p2_min = p2["transporte_publico_masivo_gwh_mes"] + p2["agua_potable_y_saneamiento_gads_gwh_mes"] + p2["otros_p2_min_gwh_mes"]
        p2_max = p2["transporte_publico_masivo_gwh_mes"] + p2["agua_potable_y_saneamiento_gads_gwh_mes"] + p2["otros_p2_max_gwh_mes"]
        _chk_close(errors, tag, rel, "demanda_prioritaria_p2 min", p2_min, p2["total_p2_min_gwh_mes"], 0.05)
        _chk_close(errors, tag, rel, "demanda_prioritaria_p2 max", p2_max, p2["total_p2_max_gwh_mes"], 0.05)
        _chk_close(errors, tag, rel, "P1 + P2 max GWh/mes", dp["demanda_protegida_total_gwh_mes"] + p2_max, p2["total_p1_mas_p2_max_gwh_mes"], 0.05)
        if oh and p2["total_p1_mas_p2_max_gwh_mes"] > oh["peor_mes_estiaje_historico_gwh_mes"]:
            errors.append(f"{tag} {rel}: P1+P2 max ({p2['total_p1_mas_p2_max_gwh_mes']}) excede peor estiaje ({oh['peor_mes_estiaje_historico_gwh_mes']})")

    if oh and dp:
        tot = dp["demanda_protegida_total_gwh_mes"]
        _chk_close(errors, tag, rel, "cobertura_normal_pct", oh["promedio_mensual_normal_gwh_mes"] / tot * 100.0, oh["cobertura_normal_pct"], 0.15)
        _chk_close(errors, tag, rel, "cobertura_peor_mes_pct", oh["peor_mes_estiaje_historico_gwh_mes"] / tot * 100.0, oh["cobertura_peor_mes_pct"], 0.15)
        _chk_close(errors, tag, rel, "margen_excedente_peor_mes", oh["peor_mes_estiaje_historico_gwh_mes"] - tot, oh["margen_excedente_peor_mes_gwh_mes"], 0.05)

    sh = ben.get("serie_historica_subsidios_2023_2025", {})
    for yr in ("ejercicio_2023", "ejercicio_2024", "proyeccion_2025_sin_reforma"):
        sec = sh.get(yr, {})
        if sec:
            s = sum(v for k, v in sec.items() if k.endswith("_usd") and k != "total_subsidios_directos_indirectos_usd")
            _chk_close(errors, tag, rel, f"{yr}.total_subsidios", s, sec["total_subsidios_directos_indirectos_usd"], 1.0)
    ah = sh.get("ahorro_fiscal_anual_recurrente_reforma", {})
    if ah:
        _chk_close(errors, tag, rel, "ahorro_fiscal promedio", (ah["rango_min_usd"] + ah["rango_max_usd"]) / 2.0, ah["promedio_anual_usd"], 1.0)

    pt = y.get("modelo_tarifario", {}).get("piso_tarifario_minimo_legal", {})
    if pt:
        d = pt["desglose_auditado_bt_residencial_usd_kwh"]
        sub = d["generacion_hidro_reposicion_en_medidor"] + d["transmision_snt_en_medidor"] + d["servicios_auxiliares_cenace_arconel"] + d["distribucion_vad_bt_eficiente"]
        _chk_close(errors, tag, rel, "piso subtotal BT", sub, d["subtotal_costo_real_auditado"], 0.0002)
        _chk_close(errors, tag, rel, "piso residencial eficiente BT", d["subtotal_costo_real_auditado"], pt["tarifa_residencial_piso_usd_kwh"], 0.0005)
        _chk_close(errors, tag, rel, "margen_sobre_combustible_passthrough_pct", pt["margen_sobre_combustible_passthrough_pct"], 0.0, 0.001)
        _chk_close(errors, tag, rel, "retorno_real_activos_hidro_renovables_pct", pt["retorno_real_activos_hidro_renovables_pct"], 5.0, 0.001)
        _chk_close(errors, tag, rel, "retorno_real_activos_redes_snt_vad_pct", pt["retorno_real_activos_redes_snt_vad_pct"], 3.0, 0.001)
        _chk_close(errors, tag, rel, "retorno_real_activos_termicos_publicos_pct", pt["retorno_real_activos_termicos_publicos_pct"], 4.0, 0.001)

    mtz = y.get("modelo_tarifario", {}).get("tarifa_costo_real_pleno", {}).get("matriz_cost_of_service_tension_usd_kwh", {})
    if mtz:
        ferre = mtz["ferre_usd_kwh"]
        gn = mtz["normal_gen_barra"]
        ge = mtz["estiaje_gen_barra"]
        order_keys = ("av2_230kv", "av1_138_69kv", "mt_13_8_22kv", "bt_menor_0_6kv")
        norm_vals, est_vals = [], []
        for ok in order_keys:
            row = mtz[ok]
            calc_n = gn * row["factor_perdidas"] + row["snt"] + row["aux"] + row["vad"] + ferre
            calc_e = ge * row["factor_perdidas"] + row["snt"] + row["aux"] + row["vad"] + ferre
            _chk_close(errors, tag, rel, f"matriz.{ok}.tarifa_normal", calc_n, row["tarifa_normal"], 0.0006)
            _chk_close(errors, tag, rel, f"matriz.{ok}.tarifa_estiaje", calc_e, row["tarifa_estiaje"], 0.0006)
            _chk_close(errors, tag, rel, f"matriz.{ok}.promedio_anual_9m_3m", 0.75 * calc_n + 0.25 * calc_e, row["promedio_anual_9m_3m"], 0.0006)
            norm_vals.append(row["tarifa_normal"])
            est_vals.append(row["tarifa_estiaje"])
        if not (norm_vals[0] < norm_vals[1] < norm_vals[2] < norm_vals[3]):
            errors.append(f"{tag} {rel}: inversión de tensiones normal AV2<AV1<MT<BT violada: {norm_vals}")
        if not (est_vals[0] < est_vals[1] < est_vals[2] < est_vals[3]):
            errors.append(f"{tag} {rel}: inversión de tensiones estiaje AV2<AV1<MT<BT violada: {est_vals}")

    ami = y.get("medicion_inteligente_ami", {})
    if ami:
        _chk_close(errors, tag, rel, "cuota AMI 36m", ami["modelo_costo_garantia"]["deposito_garantia_total_usd"] / ami["amortizacion_usuario"]["plazo_cuotas_meses"], ami["amortizacion_usuario"]["cuota_mensual_planilla_usd"], 0.01)

    ag = y.get("autogeneracion_solar", {})
    if ag:
        _chk_close(errors, tag, rel, "desglose_retencion_30pct", sum(ag["desglose_retencion_30pct"].values()), (1.0 - ag["factor_reconocimiento_inyeccion_industrial"]) * 100.0, 0.05)
        rl = ag["incentivo_bess_via_70_30"]["rentabilidad_largo_plazo"]
        _chk_close(errors, tag, rel, "reduccion_costo_estructural_pct", (rl["tarifa_historica_subsidiada_usd_kwh"] - rl["lcoe_solar_25_anos_usd_kwh"]) / rl["tarifa_historica_subsidiada_usd_kwh"] * 100.0, rl["reduccion_costo_estructural_industria_pct"], 0.1)
        br = ag["brecha_remanente_deficit_estado"]
        _chk_close(errors, tag, rel, "brecha_remanente_deficit_estado", br["subsidio_diesel_transporte_pesado_usd"] + br["subsidio_glp_domestico_15kg_usd"] + br["deficit_pensiones_salud_iess_usd"], br["total_brecha_remanente_deficit_cero_usd"], 1.0)


def _check_combustibles_yaml(errors: list[str], warnings: list[str]) -> None:
    rel = "config/reformas/subsidios_combustibles.yaml"
    y = _safe_yaml(rel, errors, warnings)
    if not y:
        return
    tag = "ERROR [M2-Math-YAML]"
    mc = y.get("macroeconomia_deficit_pge", {})
    if mc:
        _chk_close(errors, tag, rel, "ano_2026_subsidio_bruto_total", mc["ano_2026_subsidio_combustibles_no_elec_sin_carga_pesada_m_usd"] + mc["ano_2026_subsidio_diesel_carga_pesada_paridad_wti_m_usd"], mc["ano_2026_subsidio_combustibles_bruto_total_m_usd"], 0.05)
    cam = y.get("etapa_1_diesel_camaronero", {})
    if cam:
        dc = cam["precio_paridad_internacional_wti_usd_galon"] - cam["precio_subsidiado_historico_usd_galon"]
        _chk_close(errors, tag, rel, "camaronero subsidio_unitario", dc, cam["subsidio_unitario_eliminado_usd_galon"], 0.002)
        _chk_close(errors, tag, rel, "camaronero ahorro_fiscal_anual", cam["volumen_anual_afectado_galones"] * dc / 1e6, cam["ahorro_fiscal_anual_m_usd"], 0.05)
    glp = y.get("etapa_2_glp_domestico_residencial", {})
    if glp:
        bg, tg = glp["precio_base_inicial_usd_cilindro_15kg"], glp["tasa_incremento_anual_compuesta"]
        for k in range(1, 6):
            _chk_close(errors, tag, rel, f"glp precio_ano_{k}", bg * ((1.0 + tg) ** k), glp[f"precio_ano_{k}_usd"], 0.002)
        _chk_close(errors, tag, rel, "glp plazo_convergencia_anos", math.log(glp["precio_objetivo_paridad_internacional_usd"] / bg) / math.log(1.0 + tg), glp["plazo_convergencia_anos"], 0.05)
    d308 = y.get("capping_compensacion_decreto_308_5_anos", {})
    if d308:
        _chk_close(errors, tag, rel, "d308 unidades_beneficiarias_total", d308["taxis_unidades"] + d308["camionetas_mixtas_rurales_unidades"] + d308["tricimotos_unidades"], d308["unidades_beneficiarias_total"], 0.5)
        a6 = d308["ahorro_ano_6_extincion_total_m_usd"]
        for k in range(1, 7):
            f = "ahorro_ano_6_extincion_total_m_usd" if k == 6 else f"ahorro_ano_{k}_m_usd"
            _chk_close(errors, tag, rel, f"d308 {f}", a6 * (k - 1) / 5.0, d308[f], 0.05)
    pesca = y.get("pesca_artesanal_subsidio_directo", {})
    if pesca:
        a11 = pesca["ahorro_ano_11_extincion_total_m_usd"]
        for k in range(1, 6):
            _chk_close(errors, tag, rel, f"pesca ahorro_ano_{k}", a11 * (k - 1) / 10.0, pesca[f"ahorro_ano_{k}_m_usd"], 0.05)
    tp = y.get("transporte_pesado_carga_diesel_10_pct", {})
    if tp:
        vol = tp["parque_automotor_unidades"] * tp["consumo_promedio_mensual_galones_unidad"] * 12
        _chk_close(errors, tag, rel, "transporte_pesado volumen_anual", vol, tp["volumen_anual_nacional_galones"], 1.0)
        bd, td = tp["precio_base_inicial_usd_galon"], tp["tasa_ajuste_anual_compuesta"]
        for k in range(1, 6):
            _chk_close(errors, tag, rel, f"diesel precio_ano_{k}", bd * ((1.0 + td) ** k), tp[f"precio_ano_{k}_usd"], 0.002)
        _chk_close(errors, tag, rel, "transporte_pesado paridad_plena", vol * (tp["precio_paridad_internacional_wti_usd"] - bd) / 1e6, tp["ahorro_fiscal_ano_6_5_paridad_plena_m_usd"], 0.05)
    bc = y.get("balance_consolidado_5_anos", {})
    if bc and tp and mc:
        pb, pa, pge = bc["paquete_base_modular"], bc["paquete_ampliado_con_transporte_pesado"], abs(mc["ano_2026_deficit_pge_m_usd"])
        for yr, kb, ktp, ka in (
            ("A1", "ano_1_alivio_fiscal_caja_garantizado_m_usd", "ahorro_fiscal_ano_1_m_usd", "ano_1_alivio_fiscal_consolidado_m_usd"),
            ("A2", "ano_2_alivio_fiscal_m_usd", "ahorro_fiscal_ano_2_m_usd", "ano_2_alivio_fiscal_consolidado_m_usd"),
            ("A3", "ano_3_alivio_fiscal_m_usd", "ahorro_fiscal_ano_3_m_usd", "ano_3_alivio_fiscal_consolidado_m_usd"),
            ("A4", "ano_4_alivio_fiscal_m_usd", "ahorro_fiscal_ano_4_m_usd", "ano_4_alivio_fiscal_consolidado_m_usd"),
            ("A5", "ano_5_alivio_fiscal_m_usd", "ahorro_fiscal_ano_5_m_usd", "ano_5_alivio_fiscal_consolidado_m_usd"),
            ("A6", "ano_6_alivio_fiscal_permanente_m_usd", "ahorro_fiscal_ano_6_m_usd", "ano_6_alivio_fiscal_consolidado_m_usd"),
            ("A6.5", "ano_6_alivio_fiscal_permanente_m_usd", "ahorro_fiscal_ano_6_5_paridad_plena_m_usd", "ano_6_5_alivio_fiscal_permanente_m_usd"),
        ):
            _chk_close(errors, tag, rel, f"paquete_ampliado {yr}", pb[kb] + tp[ktp], pa[ka], 0.05)
        for lbl, vm, pd in (
            ("pb.A1%", pb["ano_1_alivio_fiscal_caja_garantizado_m_usd"], pb["alivio_al_deficit_pge_ano_1_pct"]),
            ("pb.A5%", pb["ano_5_alivio_fiscal_m_usd"], pb["alivio_al_deficit_pge_ano_5_pct"]),
            ("pb.A6%", pb["ano_6_alivio_fiscal_permanente_m_usd"], pb["alivio_al_deficit_pge_ano_6_pct"]),
            ("pa.A1%", pa["ano_1_alivio_fiscal_consolidado_m_usd"], pa["alivio_al_deficit_pge_ano_1_pct"]),
            ("pa.A5%", pa["ano_5_alivio_fiscal_consolidado_m_usd"], pa["alivio_al_deficit_pge_ano_5_pct"]),
            ("pa.A6%", pa["ano_6_alivio_fiscal_consolidado_m_usd"], pa["alivio_al_deficit_pge_ano_6_pct"]),
            ("pa.A6.5%", pa["ano_6_5_alivio_fiscal_permanente_m_usd"], pa["alivio_al_deficit_pge_ano_6_5_pct"]),
        ):
            _chk_close(errors, tag, rel, f"{lbl} sobre PGE 2026", vm / pge * 100.0, pd, 0.05)
        va = y.get("etapa_2_glp_comercial_industrial", {}).get("ahorro_fiscal_inmediato_variante_a_m_usd")
        iva = y.get("reforma_tributaria_iva_combustibles", {}).get("recaudacion_fiscal_recuperada_m_usd_ano")
        if cam and glp and va is not None and iva is not None:
            sum_va = cam["ahorro_fiscal_anual_m_usd"] + va + glp["ahorro_fiscal_ano_1_neto_garantizado_m_usd"] + iva
            pb_a1 = pb["ano_1_alivio_fiscal_caja_garantizado_m_usd"]
            if abs(sum_va - pb_a1) > 0.1:
                warnings.append(
                    f"WARN [M2-Math-VarianteA-Drift] {rel}: suma A1 con GLP comercial Variante A ({sum_va:.2f} M USD) difiere en {sum_va - pb_a1:+.2f} M USD de paquete_base.ano_1 ({pb_a1:.2f} M USD, tabla consolidada aún conserva 180.00 M pre-Variante A)"
                )


def _check_fiscal_yaml(errors: list[str], warnings: list[str]) -> dict[str, Any] | None:
    rel = "config/reformas/reforma_fiscal_tributaria.yaml"
    y = _safe_yaml(rel, errors, warnings)
    if not y:
        return None
    tag = "ERROR [M2-Math-YAML]"
    iva = y.get("iva", {})
    if iva:
        _chk_close(errors, tag, rel, "iva perdida_bruta_anual", (iva["tarifa_vigente_pct"] - iva["tarifa_objetivo_pct"]) * iva["recaudacion_por_punto_usd"], iva["perdida_bruta_anual_usd"], 1.0)
    im = y.get("impuestos_municipales_patrimonio", {})
    if im:
        lb, sm = im["recaudacion_historica_linea_base"], im["mecanismo_sustitucion_aprobado"]
        _chk_close(errors, tag, rel, "total_gad_actual", lb["patente_municipal_actual_usd"] + lb["impuesto_1_5_por_mil_actual_usd"], lb["total_gad_actual_usd"], 1.0)
        _chk_close(errors, tag, rel, "recaudacion_estimada_sm_ir", sm["base_imponible_total_usd"] * sm["alicuota_regulada_pct"] / 100.0, sm["recaudacion_estimada_sm_ir_usd"], 1.0)
        _chk_close(errors, tag, rel, "recaudacion_total_reforma_gads", sm["recaudacion_estimada_sm_ir_usd"] + sm["tasa_habilitacion_rimpe_usd"], sm["recaudacion_total_reforma_gads_usd"], 1.0)
    glp = y.get("gas_glp", {})
    if glp:
        _chk_close(errors, tag, rel, "subsidio_unitario_actual", glp["costo_real_importacion_logistica_usd"] - glp["precio_cilindro_base_usd"], glp["subsidio_unitario_actual_usd"], 0.01)
        sc = glp["sistema_cupos_antifrontera_y_nacional"]
        _chk_close(errors, tag, rel, "ahorro_total_glp_ano_1", sc["fase_1_piloto_frontera"]["ahorro_contrabando_fronterizo_usd"] + sc["fase_2_nacional"]["ahorro_nacional_ano_1_usd"] + sc["ahorro_ajuste_precio_10pct_ano_1_usd"], sc["ahorro_total_glp_ano_1_usd"], 1.0)
    di = y.get("devolucion_iva", {})
    if di:
        disc, te = di["segmentacion"]["discapacidad"], di["segmentacion"]["tercera_edad"]
        _chk_close(errors, tag, rel, "devolucion_iva gasto_actual", disc["costo_anual_anterior_usd"] + te["costo_anual_anterior_usd"], di["gasto_actual_anual_usd"], 1.0)
        _chk_close(errors, tag, rel, "discapacidad ahorro", disc["costo_anual_anterior_usd"] - disc["costo_anual_reducido_usd"], disc["ahorro_fiscal_neto_usd"], 1.0)
        _chk_close(errors, tag, rel, "tercera_edad ahorro", te["costo_anual_anterior_usd"] - te["costo_anual_reducido_usd"], te["ahorro_fiscal_neto_usd"], 1.0)
        _chk_close(errors, tag, rel, "ahorro_total_devolucion_iva", disc["ahorro_fiscal_neto_usd"] + te["ahorro_fiscal_neto_usd"], di["ahorro_total_devolucion_iva_usd"], 1.0)
    bf = y.get("balance_consolidado", {})
    if bf:
        _chk_close(errors, tag, rel, "balance_neto Y1", bf["deficit_base_pge_usd"] + bf["perdida_iva_12pct_usd"] + bf["ano_1"]["total_medidas_compensatorias_usd"], bf["ano_1"]["balance_neto_usd"], 1.0)
        _chk_close(errors, tag, rel, "balance_neto Y3", bf["deficit_base_pge_usd"] + bf["perdida_iva_12pct_usd"] + bf["ano_3_regimen_permanente"]["total_medidas_compensatorias_usd"], bf["ano_3_regimen_permanente"]["balance_neto_usd"], 1.0)
    return y


def check_all_yaml_math(errors: list[str], warnings: list[str]) -> dict[str, Any] | None:
    _chk_close(
        errors,
        "ERROR [M2-Math-M10]",
        "AGENTS.md",
        "tasa efectiva Ecuador 15%+25%",
        (1.0 - (1.0 - 0.15) * (1.0 - 0.25)) * 100.0,
        36.25,
        0.001,
    )
    _check_electricos_yaml(errors, warnings)
    _check_combustibles_yaml(errors, warnings)
    return _check_fiscal_yaml(errors, warnings)
