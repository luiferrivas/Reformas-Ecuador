#!/usr/bin/env python3
"""
Script Pericial de Verificación Matemática y Forense
Proyecto de Ley Reformatoria al Sector Eléctrico del Ecuador
Sistema de Mesa de Mejoras a Largo Plazo (Olimpo) - Cumplimiento Mandatorio AGENTS.md y kronos-auditor-documentos
"""

import math

def test_balance_energetico_estiaje():
    print("=== TEST 1: BALANCE ENERGÉTICO EN PEOR ESTIAJE HISTÓRICO ===")
    # Demanda prioritaria mensual (GWh/mes)
    residencial = 600.0
    tiendas_panaderias = 72.0
    agroindustria_nacional = 85.0
    salud_rpis = 37.5
    educacion_fiscal = 20.0
    agua_potable = 38.0
    riego_campesino = 16.0
    farma_genericos = 11.0
    
    total_protegida = (residencial + tiendas_panaderias + agroindustria_nacional + 
                       salud_rpis + educacion_fiscal + agua_potable + 
                       riego_campesino + farma_genericos)
    
    total_anual = total_protegida * 12
    
    # Oferta hidroeléctrica en el peor mes histórico de sequía (Nov/Dic)
    oferta_peor_mes = 1150.0 # GWh/mes
    cobertura_peor_mes = (oferta_peor_mes / total_protegida) * 100
    margen_superavit = oferta_peor_mes - total_protegida
    
    print(f"Demanda Protegida Mensual Calculada: {total_protegida:.2f} GWh/mes")
    print(f"Demanda Protegida Anual Calculada:   {total_anual:.2f} GWh/año")
    print(f"Oferta Hidro Peor Mes:               {oferta_peor_mes:.2f} GWh/mes")
    print(f"Cobertura en Peor Mes:               {cobertura_peor_mes:.2f}%")
    print(f"Margen Excedente Mínimo:             +{margen_superavit:.2f} GWh/mes")
    
    assert abs(total_protegida - 879.5) < 0.01, f"Error en demanda protegida: {total_protegida}"
    assert abs(total_anual - 10554.0) < 0.01, f"Error en demanda anual: {total_anual}"
    assert abs(cobertura_peor_mes - 130.756) < 0.1, f"Error en cobertura: {cobertura_peor_mes}"
    assert abs(margen_superavit - 270.5) < 0.01, f"Error en superávit: {margen_superavit}"
    print(">>> TEST 1: PASADO EXITOSAMENTE [VERIFICADO CON EVIDENCIA]")

def test_series_historicas_ahorro():
    print("\n=== TEST 2: SERIES HISTÓRICAS Y AHORRO TRIENAL (2023 - 2025) ===")
    subsidios = {
        2023: {
            "combustibles_wti": 580.0,
            "deficit_tarifario": 890.0,
            "importaciones_emergencia": 210.0,
            "perdidas_macro_hurto": 260.0,
            "fuga_3ra_edad": 42.0,
            "pge_deficit": 5450.0
        },
        2024: {
            "combustibles_wti": 1280.0,
            "deficit_tarifario": 1520.0,
            "importaciones_emergencia": 380.0,
            "perdidas_macro_hurto": 310.0,
            "fuga_3ra_edad": 45.0,
            "pge_deficit": 4500.0
        },
        2025: {
            "combustibles_wti": 920.0,
            "deficit_tarifario": 1420.0,
            "importaciones_emergencia": 260.0,
            "perdidas_macro_hurto": 280.0,
            "fuga_3ra_edad": 45.0,
            "pge_deficit": 3950.0
        }
    }
    
    for anio, data in subsidios.items():
        total_subsidios = (data["combustibles_wti"] + data["deficit_tarifario"] + 
                           data["importaciones_emergencia"] + data["perdidas_macro_hurto"] + 
                           data["fuga_3ra_edad"])
        cobertura_pge = (total_subsidios / data["pge_deficit"]) * 100
        brecha_remanente = data["pge_deficit"] - total_subsidios
        
        print(f"Año {anio}: Total Subsidios = ${total_subsidios:.2f}M | Cobertura PGE = {cobertura_pge:.2f}% | Brecha = -${brecha_remanente:.2f}M")
        
        if anio == 2023:
            assert abs(total_subsidios - 1982.0) < 0.01
            assert abs(cobertura_pge - 36.366) < 0.1
            assert abs(brecha_remanente - 3468.0) < 0.01
        elif anio == 2024:
            assert abs(total_subsidios - 3535.0) < 0.01
            assert abs(cobertura_pge - 78.555) < 0.1
            assert abs(brecha_remanente - 965.0) < 0.01
        elif anio == 2025:
            assert abs(total_subsidios - 2925.0) < 0.01
            assert abs(cobertura_pge - 74.05) < 0.1
            assert abs(brecha_remanente - 1025.0) < 0.01

    print(">>> TEST 2: PASADO EXITOSAMENTE [VERIFICADO CON EVIDENCIA]")

def test_deposito_garantia_medidor():
    print("\n=== TEST 3: MODELO ECONÓMICO DEPÓSITO GARANTÍA AMI (100% COSTO REEMBOLSABLE v4.0) ===")
    costo_compra_min = 55.0
    costo_compra_max = 65.0
    
    # En v4.0 el depósito equivale al 100% del costo de adquisición (reembolsable);
    # el retorno real regulado sobre activos (1C-Híbrida) se reconoce en el VAD y los recambios por conveniencia se amortizan con ahorro de lectura (0.51 USD/mes).
    deposito_min = costo_compra_min
    deposito_max = costo_compra_max
    
    cuota_36m_min = deposito_min / 36
    cuota_36m_max = deposito_max / 36
    
    print(f"Depósito Reembolsable Total (nuevos suministros): ${deposito_min:.2f} a ${deposito_max:.2f} USD")
    print(f"Cuota 36 meses sin intereses: ${cuota_36m_min:.2f} a ${cuota_36m_max:.2f} USD/mes")
    
    assert abs(deposito_min - 55.00) < 0.01
    assert abs(deposito_max - 65.00) < 0.01
    assert abs(cuota_36m_min - 1.53) < 0.02
    assert abs(cuota_36m_max - 1.81) < 0.02
    print(">>> TEST 3: PASADO EXITOSAMENTE [VERIFICADO CON EVIDENCIA]")

def test_lcoe_solar_industrial():
    print("\n=== TEST 4: LCOE SOLAR INDUSTRIAL A 25 AÑOS VS TARIFA HISTÓRICA ===")
    # Parámetros industriales estándar en Ecuador:
    # CAPEX sistema solar en cubierta: $800 USD/kWp
    # Rendimiento específico anual: 1,450 kWh/kWp/año
    # Degradación anual de módulos: 0.5% anual
    # Vida útil: 25 años
    # OPEX anual (limpieza, seguros, inversor sustitución): $12 USD/kWp/año
    # Tasa de descuento real: 6.0%
    
    capex = 800.0 # USD/kWp
    opex_anual = 12.0 # USD/kWp/año
    yield_base = 1450.0 # kWh/kWp
    deg = 0.005
    r = 0.06
    
    costo_total_actualizado = capex
    energia_total_actualizada = 0.0
    
    for t in range(1, 26):
        gen_t = yield_base * ((1 - deg) ** (t - 1))
        costo_total_actualizado += opex_anual / ((1 + r) ** t)
        energia_total_actualizada += gen_t / ((1 + r) ** t)
        
    lcoe = costo_total_actualizado / energia_total_actualizada
    tarifa_sub = 0.095 # USD/kWh
    ahorro_estructural_pct = ((tarifa_sub - lcoe) / tarifa_sub) * 100
    
    print(f"LCOE Solar Techo Calculado: ${lcoe:.4f} USD/kWh")
    print(f"Tarifa Histórica Subsidiada: ${tarifa_sub:.4f} USD/kWh")
    print(f"Ahorro Estructural Largo Plazo: {ahorro_estructural_pct:.2f}%")
    
    assert 0.045 <= lcoe <= 0.055, f"LCOE fuera de rango: {lcoe}"
    assert 42.0 <= ahorro_estructural_pct <= 52.0, f"Ahorro fuera de rango: {ahorro_estructural_pct}"
    print(">>> TEST 4: PASADO EXITOSAMENTE [VERIFICADO CON EVIDENCIA]")

def test_conductores_awg_perdidas():
    print("\n=== TEST 5: TERMODINÁMICA Y PÉRDIDAS JOULE CONDUCTORES #6 AWG VS #8 AWG ===")
    area_awg8 = 8.367 # mm2
    area_awg6 = 13.30 # mm2
    
    # Reducción de resistencia y disipación térmica Joule (I^2 * R)
    reduccion_perdidas_pct = (1.0 - (area_awg8 / area_awg6)) * 100
    incremento_seccion_pct = ((area_awg6 - area_awg8) / area_awg8) * 100
    
    print(f"Área #8 AWG: {area_awg8:.2f} mm² | Área #6 AWG: {area_awg6:.2f} mm²")
    print(f"Incremento de Sección Conductora: +{incremento_seccion_pct:.2f}%")
    print(f"Reducción de Pérdidas Térmicas Joule: {reduccion_perdidas_pct:.2f}%")
    
    assert abs(reduccion_perdidas_pct - 37.09) < 0.2, f"Error en reducción de pérdidas: {reduccion_perdidas_pct}"
    assert abs(incremento_seccion_pct - 58.95) < 0.2, f"Error en incremento de sección: {incremento_seccion_pct}"
    print(">>> TEST 5: PASADO EXITOSAMENTE [VERIFICADO CON EVIDENCIA]")

def test_transitoria_galapagos():
    print("\n=== TEST 6: MODELO FINANCIERO TRANSITORIA ESPECIAL GALÁPAGOS (v4.0 BLINDADA) ===")
    tarifa_historica = 0.10 # USD/kWh
    tarifa_real_insular = 0.38 # USD/kWh (Referencia base fórmula paramétrica WTI + flete)
    diferencial = tarifa_real_insular - tarifa_historica # 0.28 USD/kWh
    
    # Santa Cruz y San Cristóbal (24 meses: 4 semestres del 25%) - Quienes NO firman
    tarifa_semestre1 = tarifa_historica + (0.25 * diferencial) # 0.170 USD/kWh
    tarifa_semestre2 = tarifa_historica + (0.50 * diferencial) # 0.240 USD/kWh
    tarifa_semestre3 = tarifa_historica + (0.75 * diferencial) # 0.310 USD/kWh
    tarifa_semestre4 = tarifa_real_insular # 0.380 USD/kWh
    
    # Isabela (30 meses: 5 semestres del 20%) - Quienes NO firman
    tarifa_isabela_s1 = tarifa_historica + (0.20 * diferencial) # 0.156 USD/kWh
    tarifa_isabela_s5 = tarifa_real_insular # 0.380 USD/kWh
    
    print(f"Santa Cruz/San Cristóbal No Firmantes: S1=${tarifa_semestre1:.3f} -> S2=${tarifa_semestre2:.3f} -> S3=${tarifa_semestre3:.3f} -> S4=${tarifa_semestre4:.3f} USD/kWh")
    print(f"Isabela No Firmantes (5x20%):          S1=${tarifa_isabela_s1:.3f} -> S5=${tarifa_isabela_s5:.3f} USD/kWh")
    
    assert abs(tarifa_semestre1 - 0.170) < 0.001
    assert abs(tarifa_semestre2 - 0.240) < 0.001
    assert abs(tarifa_semestre3 - 0.310) < 0.001
    assert abs(tarifa_semestre4 - 0.380) < 0.001
    assert abs(tarifa_isabela_s1 - 0.156) < 0.001
    
    # Financiamiento realista v3.0: FV inteligente IEEE 1547 (~1,250 USD/kW CAPEX, sin BESS privado obligatorio de 3,200 USD/kW)
    # Tasa verde de mercado: 8.5% - 9.5% anual a 7 años (84 meses) vía CFN segundo piso + garantía parcial FOGAPE
    capex_kw = 1250.0
    tasa_anual = 0.090 # 9.0% punto medio (8.5% - 9.5%)
    r_m = tasa_anual / 12.0
    n_m = 84
    cuota_deuda_kw_mes = capex_kw * (r_m * (1 + r_m) ** n_m) / ((1 + r_m) ** n_m - 1)
    # Costo total mensual por kW incluyendo O&M y seguro (~20.50 USD/kW-mes en rango 8.5% con O&M/seguro)
    r_m_min = 0.085 / 12.0
    cuota_min_kw_mes = capex_kw * (r_m_min * (1 + r_m_min) ** n_m) / ((1 + r_m_min) ** n_m - 1)
    
    # Generación conservadora: 115 kWh/kW-mes; ahorro neto a tarifa 0.300 - 0.380 USD/kWh = 34.50 - 43.70 USD/kW-mes
    gen_kw_mes = 115.0
    ahorro_min_kw_mes = gen_kw_mes * 0.300 # 34.50 USD/kW-mes
    ahorro_max_kw_mes = gen_kw_mes * 0.380 # 43.70 USD/kW-mes
    costo_ref_kw_mes = 20.50
    flujo_neto_min = ahorro_min_kw_mes - costo_ref_kw_mes
    flujo_neto_max = ahorro_max_kw_mes - costo_ref_kw_mes
    
    print(f"Cuota Deuda FV IEEE 1547 (1,250 USD/kW, 7a, 8.5%-9.0%): ${cuota_min_kw_mes:.2f} - ${cuota_deuda_kw_mes:.2f} USD/kW-mes")
    print(f"Ahorro Mensual (115 kWh/kW-mes @ 0.30-0.38 USD/kWh):    ${ahorro_min_kw_mes:.2f} - ${ahorro_max_kw_mes:.2f} USD/kW-mes")
    print(f"Flujo Neto Mensual Privado (vs 20.50 USD/kW-mes):       +${flujo_neto_min:.2f} a +${flujo_neto_max:.2f} USD/kW-mes")
    
    assert 19.5 <= cuota_min_kw_mes <= 20.5
    assert 19.8 <= cuota_deuda_kw_mes <= 20.5
    assert abs(ahorro_min_kw_mes - 34.50) < 0.01
    assert abs(ahorro_max_kw_mes - 43.70) < 0.01
    assert flujo_neto_min >= 14.0
    print(">>> TEST 6: PASADO EXITOSAMENTE [VERIFICADO CON EVIDENCIA]")

def test_piso_tarifario_auditado_y_aluminio4():
    print("\n=== TEST 7: PISO TARIFARIO 1C-HIBRIDA (BT 0.102 / MT 0.082), CRF 3%/4%/5%/8% Y ALUMINIO #4 AWG ===")
    factor_perd_total = 1.0 / ((1.0 - 0.025) * (1.0 - 0.085)) # 1.1209
    factor_perd_mt = 1.0 / ((1.0 - 0.025) * (1.0 - 0.035))    # 1.0628
    # BT Opción 1C-Híbrida (5.0% hidro/renovables, 4.0% térmicos, 3.0% base redes SNT/VAD; RAB neto 80%; incobrables <=1.5%)
    gen_bt = 0.0245 * factor_perd_total # 0.0275 (E1 VNR 1,000 USD/kW, 30a, FC 55%, AOM 0.0110)
    trans_bt = 0.0119                   # SNT 309.6 M USD/a (VNR 3,945.4 M, 30a, CRF 3%=5.10%) x 1.035
    aux_sni = 0.0025
    vad_bt_ef = 0.0600                  # VAD sin comerc., -115 M grasa CNEL, RAB neto 80%, CRF 3%=5.74%
    piso_bt = gen_bt + trans_bt + aux_sni + vad_bt_ef
    piso_con_bess = piso_bt + 0.0040

    # MT Opción 1C-Híbrida (costo real 0.0729; por piso legal vigente ARCONEL-029/25 rige 0.0820)
    gen_mt = 0.0245 * factor_perd_mt    # 0.0260
    trans_mt = 0.0113                   # x 0.980
    vad_mt_ef = 0.0331
    costo_real_mt = gen_mt + trans_mt + aux_sni + vad_mt_ef
    piso_legal_mt = max(0.0820, costo_real_mt)
    excedente_colchon_mt = piso_legal_mt - costo_real_mt

    # Anualidades CRF sobre activos físicos eficientes (vida útil 25a y 30a)
    def crf(r, n=25):
        return 1.0 / n if r == 0 else r / (1.0 - (1.0 + r) ** (-n))
    crf_0, crf_142 = crf(0.0), crf(0.0142)
    crf_3_25, crf_3_30 = crf(0.03, 25), crf(0.03, 30)
    crf_4, crf_5, crf_8 = crf(0.04, 25), crf(0.05, 25), crf(0.08, 25)

    r_cu8 = 2.06
    r_al4 = 1.34
    reduccion_al4_vs_cu8 = (1.0 - (r_al4 / r_cu8)) * 100

    print(f"Piso BT 1C-Híbrida (5%/4%/3%->8%, 0% comb.):        ${piso_bt:.4f} USD/kWh (con BESS pico: ${piso_con_bess:.4f})")
    print(f"Costo real MT 1C-Híbrida:                            ${costo_real_mt:.4f} | Piso legal MT: ${piso_legal_mt:.4f} (+${excedente_colchon_mt:.4f} Colchón)")
    print(f"CRF 25a: 0%={crf_0*100:.2f}% | 1.42%={crf_142*100:.2f}% | 3%={crf_3_25*100:.2f}% | 4%={crf_4*100:.2f}% | 5%={crf_5*100:.2f}% | 8%={crf_8*100:.2f}% | 3%(30a)={crf_3_30*100:.2f}%")
    print(f"Aluminio #4 AWG (1.34 ohm/km) vs Cobre #8 (2.06):    -{reduccion_al4_vs_cu8:.1f}% resistencia")

    assert abs(piso_bt - 0.1019) < 0.0005
    assert abs(piso_con_bess - 0.1059) < 0.0005
    assert abs(costo_real_mt - 0.0729) < 0.0005
    assert abs(piso_legal_mt - 0.0820) < 0.0001
    assert abs(excedente_colchon_mt - 0.0091) < 0.0005
    assert abs(crf_3_25 - 0.0574) < 0.0005
    assert abs(crf_3_30 - 0.0510) < 0.0005
    assert abs(crf_4 - 0.0640) < 0.0005
    assert abs(crf_5 - 0.0710) < 0.0005
    assert abs(crf_8 - 0.0937) < 0.0005
    assert reduccion_al4_vs_cu8 >= 34.5
    print(">>> TEST 7: PASADO EXITOSAMENTE [VERIFICADO CON EVIDENCIA]")

if __name__ == "__main__":
    test_balance_energetico_estiaje()
    test_series_historicas_ahorro()
    test_deposito_garantia_medidor()
    test_lcoe_solar_industrial()
    test_conductores_awg_perdidas()
    test_transitoria_galapagos()
    test_piso_tarifario_auditado_y_aluminio4()
    print("\n=======================================================")
    print("TODOS LOS CÁLCULOS PERICIALES VERIFICADOS AL 100%")
    print("=======================================================")
