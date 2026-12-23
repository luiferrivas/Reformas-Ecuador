#!/usr/bin/env python3
"""
Simulador de Casos Tarifarios Reales - Reforma del Sector Eléctrico Ecuador
Sistema de Mesa de Mejoras a Largo Plazo (Olimpo) - Cumplimiento Mandatorio AGENTS.md

Calcula con exactitud matemática el impacto Antes vs. Después en 12 casos reales:
1. Hogar Vulnerable / Clase Media (180 kWh/mes)
2. Hogar con Confort / Carga Vehicular Eléctrica (420 kWh/mes)
3. Panadería Artesanal de Barrio con Amasadora (750 kWh/mes)
4. Molino de Harina y Trigo Nacional (1.5 GWh/mes, 70% local / 30% exportación)
5. Agroexportadora Camaronera Intensiva (350 MWh/mes, 100% exportación)
6. Gran Minería Metálica a Cielo Abierto (45 GWh/mes, alta tensión 230 kV)
7. Adulto Mayor Vulnerable (48 kWh/mes, 1 solo medidor)
8. Residencia de Alto Consumo con Uso Indebido de Tercera Edad (450 kWh/mes)
9. Planta Cantonal de Agua Potable y Saneamiento (450 MWh/mes, bombeo y cloración GAD)
10. Junta Comunitaria de Riego Campesino (25 MWh/mes, agricultura familiar)
11. Laboratorio Farmacéutico Nacional de Genéricos (120 MWh/mes, sueros y CNMB)
12. Fábrica de Cemento / Industria Pesada No Protegida (8 GWh/mes, 138 kV)
"""

def simular_casos():
    casos = [
        {
            "id": "1. Hogar Vulnerable / Clase Media",
            "kwh_mes": 180,
            "desc": "Consumo familiar básico (refrigerador, luces LED, TV, lavadora)",
            "factura_antes": 180 * 0.095,
            "factura_despues": 180 * 0.102,
            "ahorro_ami_sci_spi": 0.91,  # 0.51 USD AMI (régimen) + 0.40 USD comisión bancaria externa
            "notas": "+7.4% (+1.26 USD/mes por reposición+pérdidas+5%/3% real activos). Con AMI (-0.51 USD) y débito directo BCE SCI/SPI (-0.40 USD comisión banco) queda en ~17.45 USD netos comparables."
        },
        {
            "id": "2. Hogar Confort / Auto Eléctrico (VE)",
            "kwh_mes": 420,
            "desc": "180 kWh base hogar + 240 kWh (4 recargas VE o split continuo)",
            "factura_antes": 420 * 0.105,
            "factura_despues": (250 * 0.102) + (170 * 0.190), # Sin TOU (BT normal 1C-Híbrida + FERRE)
            "factura_despues_tou": (250 * 0.102) + (170 * 0.090), # Carga en Valle C 23:00-06:00 con AMI (0% subsidio cables BT)
            "notas": "+31.1% sin modulación (57.80 USD; BT 0.190 normal / 0.244 estiaje). En Valle C AMI (0.090 BT >= 0.0744 cables) cae a 40.80 USD (-7.5% vs hoy; -29.4% vs 57.80)."
        },
        {
            "id": "3. Panadería Artesanal con Amasadora",
            "kwh_mes": 750,
            "desc": "Amasadora espiral 4 HP + batidora + frío continuo (Soberanía Alimentaria)",
            "factura_antes": 750 * 0.100,
            "factura_despues": 750 * 0.102,
            "ahorro_ami_sci_spi": 0.91,
            "notas": "Protegida bajo el umbral de 800 kWh a tarifa base auditada (76.50 USD/mes; ahorro adicional -0.91 USD/mes con AMI + débito directo BCE SCI/SPI, sin descuento sobre el kWh)."
        },
        {
            "id": "4. Molino Harina/Trigo (Consumo Local)",
            "kwh_mes": 1500000,
            "desc": "3.5 MW en MT. 70% mercado local canasta básica, 30% exportación DAE",
            "factura_antes": 1500000 * 0.078,
            "factura_despues": (1050000 * 0.082) + (450000 * 0.157),
            "notas": "+34.0% total (156,750 USD/m); cuota exportada a MT pleno 0.157 (estiaje 0.208). Harina local a 0.082 P1."
        },
        {
            "id": "5. Agroexportadora Camaronera (100% Exp)",
            "kwh_mes": 350000,
            "desc": "120 hectáreas con bombeo trifásico. 100% ventas externas en USD",
            "factura_antes": 350000 * 0.082,
            "factura_despues": 350000 * 0.157,
            "costo_diesel_equivalente": 35000 * 3.00, # Paridad internacional WTI (~3.00 USD/gal)
            "notas": "+91.5% (Hallazgo #2: elimina subsidio oculto 0.112->0.157 MT normal; 0.208 estiaje). Ahorra 50,050 USD/mes vs diésel WTI 3.00/gal (105,000 USD) y 8,050 vs diésel viejo 1.80 (63,000)."
        },
        {
            "id": "6. Gran Minería Metálica (Mirador)",
            "kwh_mes": 45000000,
            "desc": "62 MW continuos en 230 kV (AV2). Molinos SAG de cobre/oro",
            "factura_antes": 45000000 * 0.070,
            "factura_despues": 45000000 * 0.122,
            "notas": "+74.3% normal (Hallazgo #3: AV2 0.122 < AV1 0.132 < MT 0.157 < BT 0.190; +28.08 M USD/a normal, +34.6 M USD/a prom. anual 9m/3m a 0.134 con estiaje 0.171)."
        },
        {
            "id": "7. Adulto Mayor Vulnerable (1 medidor)",
            "kwh_mes": 48,
            "desc": "Hogar único, consumo esencial bajo 100 kWh",
            "factura_antes": 48 * 0.0475,
            "factura_despues": 48 * 0.051,
            "notas": "50% de subsidio vital intacto hasta 100 kWh sobre piso 1C-Híbrida (2.45 USD/mes)."
        },
        {
            "id": "8. Mansión con Fraude de Tercera Edad",
            "kwh_mes": 450,
            "desc": "Residencia de lujo con piscina y sauna registrada a nombre de anciano",
            "factura_antes": 450 * 0.0475, # 50% de descuento fraudulento irrestricto previo
            "factura_despues": (100 * 0.051) + (100 * 0.102) + (250 * 0.190),
            "notas": "+193.8% (de 21.38 a 62.80 USD; +41.42 USD/m; 100 kWh LOPAM + 100 kWh base + 250 kWh BT 0.190). Erradica la evasión."
        },
        {
            "id": "9. Agua Potable y Saneamiento (GAD P2-2)",
            "kwh_mes": 450000,
            "desc": "Estaciones de captación y bombeo municipal a reservorios en MT (P2-2)",
            "factura_antes": 450000 * 0.082,
            "factura_despues": 450000 * 0.096,
            "notas": "P2-2 (+17.1% llano 0.096; semi-seco 0.107). Con 60% Valle A (0.060 MT, 0% subsidio) + 40% P2-2 = 33,480 USD (-9.3% lluvia; 40,815 prom/a, ahorrando 187,470 USD/año vs mal alcalde 24/7 c/Pico 56,438). Obra 18-24m a 0.082 con contrato + hitos + Clawback BCE."
        },
        {
            "id": "10. Junta Riego Campesino Comunitario",
            "kwh_mes": 25000,
            "desc": "Bombeo comunal para agricultura familiar en P1 (sin pico 18-22h)",
            "factura_antes": 25000 * 0.078,
            "factura_despues": 25000 * 0.082,
            "notas": "+5.1% P1 MT (0.082 USD/kWh; deja +0.0091). Pico Dinámico Day-Ahead 15:00 en 18-22h (0.16-0.21 lluvias / 0.28-0.42 estiaje) y exclusión agroexportadora."
        },
        {
            "id": "11. Farmacéutica Nacional de Genéricos",
            "kwh_mes": 120000,
            "desc": "Planta de sueros parenterales y genéricos esenciales del CNMB",
            "factura_antes": 120000 * 0.080,
            "factura_despues": 120000 * 0.082,
            "notas": "+2.5% protegido en MT eficiente (0.082 USD/kWh); autoclaves/lotes sujetos a Pico Dinámico Day-Ahead 15:00 en 18-22h."
        },
        {
            "id": "12. Cemento / Industria Pesada (AV1 138kV)",
            "kwh_mes": 8000000,
            "desc": "Planta cementera con hornos de clinker y molienda pesada en 138 kV (AV1)",
            "factura_antes": 8000000 * 0.075,
            "factura_despues": 8000000 * 0.132,
            "notas": "+76.0% normal en AV1 138 kV (0.132; estiaje 0.182 = 1,456,000; prom. anual 0.144 = 1,152,000). Transición 9-18m."
        }
    ]

    print("=" * 115)
    print("SIMULACIÓN DE IMPACTO TARIFARIO ANTES VS. DESPUÉS - REFORMA DEL SECTOR ELÉCTRICO ECUADOR (12 CASOS)")
    print("=" * 115)
    header = f"{'CASO / USUARIO':<40} | {'CONSUMO':<13} | {'ANTES (USD)':<13} | {'DESPUÉS (USD)':<15} | {'VARIACIÓN %':<12} | {'ESTADO'}"
    print(header)
    print("-" * 115)

    for c in casos:
        antes = c["factura_antes"]
        despues = c["factura_despues"]
        var_pct = ((despues - antes) / antes) * 100
        kwh_str = f"{c['kwh_mes']:,} kWh"
        antes_str = f"${antes:,.2f}"
        despues_str = f"${despues:,.2f}"
        var_str = f"{var_pct:+.1f}%"
        estado = "PROTEGIDO" if var_pct <= 0 else "AJUSTE REAL"
        print(f"{c['id']:<40} | {kwh_str:<13} | {antes_str:<13} | {despues_str:<15} | {var_str:<12} | {estado}")

    print("=" * 115)

if __name__ == "__main__":
    simular_casos()
