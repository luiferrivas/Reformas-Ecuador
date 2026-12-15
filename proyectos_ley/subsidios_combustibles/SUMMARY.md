# SUMMARY — Reforma Modular y Tributaria al Régimen de Subsidios a Combustibles

> **L1 Cache Contractual, Técnico y Financiero — Sistema de Mesa de Mejoras a Largo Plazo (Olimpo)**  
> *Fuente L1 (`<= 12 KB`, Cero Deriva). Bitácora completa (31 filas): [`BITACORA_DECISIONES.md`](./BITACORA_DECISIONES.md).*

---

## 1. Misión y Estado Operativo Actual

- **ID:** `reforma_subsidios_combustibles` | **Fase:** `Auditado Red Team (97% Confianza)` | **Actualización:** `2026-12-09`
- **Objetivo:** Estrategia modular ("divide y conquista") vía Ley Económica Urgente Tributaria + Decretos Ejecutivos para erradicar distorsiones fiscales y narco-desvíos (`0.00 USD` subsidio estatal neto permanente), cubriendo diésel camaronero, GLP Variante A, Art. 66 LORTI, D.308, pesca artesanal, industria, CFEC, diésel automotriz, GNL *Open Access*, buses y derivados menores.

---

## 2. Contrato de Interfaces (Simbiosis Industrial)

- **Entradas:** `~220,000 ha` camaroneras (`~45,000 ha` queman `~40M gal/año` diésel) → `CNA/MPCEIP`; red MT `13.8/34.5 kV` (`~0.075–0.085 USD/kWh`) → [`subsidios_electricos/SUMMARY.md`](../subsidios_electricos/SUMMARY.md); `~36.5M bbl/sem.` WTI/Mont Belvieu → `Petroecuador`; Form. 104 → `SRI`; zarpes/AIS → `DIRNEA`.
- **Salidas:** Alivio Base Año 1 **`+401.51 M USD/año`** netos (`+75.00 M` camaronero + `+191.51 M` GLP [`180 M` comercial + `11.51 M` res.; `195.35 M` nom.] + `+135.00 M` IVA Art. 66 LORTI; `405.35 M` bruto) → `MEF`, escalando a **`+584.22 M`** (A5), **`+623.00 M`** (A6) y **`+648.00 M`** (A11); cero diésel subsidiado en muelles marinos; libre importación GNL (`0%` arancel/ISD/IVA) para estiaje CENACE (`~0.08–0.11 USD/kWh` vs. `0.28–0.35` diésel) → [`subsidios_electricos/SUMMARY.md`](../subsidios_electricos/SUMMARY.md).

---

## 3. Parámetros Técnicos Críticos Congelados (13 Ejes)

*(Ref: `Ley` Proyecto de Ley, `Dec` Decretos Ejecutivos, `CFEC` Fórmulas CFEC, `Mem` Memoria Técnica, `Buses` Análisis Buses — enlaces en Sec. 6)*

| # / Eje | Regla y Valores Congelados | Ref |
| :--- | :--- | :--- |
| **1. Diésel Camaronero** | Remoción `100%` WTI; deroga excepción `<30 ha` (D.675); cruce DAE SENAE (`+75.00 M USD/año`). | `Ley` |
| **2. Paridad Camaronera** | Diésel real `~3.20 USD/gal` (`2.56 USD/h` bomba `0.8 gal/h`) vs. electricidad `0.085 USD/kWh` (`1.28 USD/h` `15 kW`): **`50.2%`** ahorro. | `Mem` |
| **3. Sendero GLP Doméstico** | Base `1.65 USD/15 kg`, factor compuesto `1.10` (`+10%`/año cada 1 ene.) hasta paridad `13.50 USD` en `22.05 años`. | `Dec` |
| **4. GLP Variante A (Sin CUEN)** | Todo cilindro `15 kg` (incl. huecas RIMPE) sube `+10%`/año (`1.65 → 1.815 USD`, `+16.5¢/cil.`); elimina CUEN nacional y filtro `<15 kWh/mes`. Paridad inmediata `13.50 USD` solo a granel/tanques/cadenas `>50 cil./mes` (`~110.00 M USD/año`). Franja **40 km** (cupos cantonales, GPS mayoristas, comiso penal). Valle (`0.055–0.065 USD/kWh`), `0%` arancel placas 220V Mes 1 y `>=1,000` micro-bodegas (`4.50–5.50 → 2.26 USD`). | `Dec` |
| **5. IVA Combustibles (Art. 66)** | Prohibido crédito fiscal IVA en combustibles fósiles (solo gasto IR); `0.00 USD` alza surtidor; `+135.00 M USD/año`. | `Ley` |
| **6. Decreto 308 (Taxis/Mixto)** | Capping `5 años` (`-20%`/año lineal, `80.00 M USD/año` extinguidos) + crédito CFN costo real para GNV/biometano. | `Dec` |
| **7. Pesca Artesanal y AIS** | Paridad `100%` muelle (*Go/No-Go* `>=90%` tarjetas BanEcuador por puerto), subsidio por zarpe DIRNEA, `1 año` gracia + `-10%`/año (extinción A11), `0%` arancel 4T EFI Mes 1, puente QR/biométrico `180d` y AIS contra GDOs. | `Dec` |
| **8. Sendero Industrial** | Ajuste gradual `1.5%` mensual por `36 meses` hasta paridad plena WTI (`+40.00 M USD/año`). | `Dec` |
| **9. Electromovilidad Masiva** | Tarifa Cost-of-Service `~0.075–0.088 USD/kWh` (Metro Quito, Tranvía Cuenca, electro-corredores). | `Dec` |
| **10. Estabilización y CFEC (Art. 8)** | Subcuentas separadas por combustible en Fideicomiso CFEC con rango de Ley Orgánica. Gasolina/Diésel: margen `+5%`, banda `+5%/-3%` mensual; **GLP**: margen `+5% a +10%`, `+10%`/año / `-3%` bajada (Mont Belvieu). Inversión **2 capas AAA externas** (T-Bills/Treasuries, prohibido deuda interna MEF) + Dashboard BCE. Saldo negativo: *clawback* y techo `+8%`/mes; candado 5a sobre reserva `10%`; Tesoro cobra IVA directo (`~1,315 M USD/año` a paridad). | `CFEC` |
| **11. Diésel Carga (`C2–C3S3`)** | Precio único en bomba (`+10%`/año a `3.25 USD/gal`). Pago directo `T+5` días desde **cuenta escindida BCE fuera de MEF** (NC automática IESS/SRI/peajes si mora `>5d`) a `C2` rurales (`1/36`/mes, padrón GAD sin persecución SRI) y buses. *Go/No-Go* `>=90%` `C2`, `0%` arancel llantas/filtros Mes 1, índice MTOP-ARCH. | `Dec` |
| **12. Libre Importación GNL** | Libre importación (incl. Perú) + *Open Access* ARCH `90d`. `0%` arancel perm., `0%` ISD `15 años` (A16+ déficit certificado ARCH), `0%` IVA universal. Búnker/diésel eléctrico `100%` WTI Día 1; VOLL **`15x–25x`** (`1.50–4.50 USD/kWh` PIB vs. `0.08–0.12` GNL). | `Ley` |
| **13. Buses, Galápagos/Amaz. y Escoba** | Buses: neutralidad tecnológica, contrato por km, tarifa indexada, **`215.00 M USD/año`** (`-20%`/año en `5 años`), **adhesión voluntaria GAD (Art. 264 CRE)**, canal único, **fideicomiso por ley**, fuente propia GAD, concesión en Ley Transporte Público y reforma Art. 14 LEE (EV competitivo bajo **`248,000 USD`**; mano obra `47,272` vs. diésel `22,305`; cobro electrónico ahorra `20,128 USD/año/bus`). Galápagos/Amazonía (`20.60 M/a` a `0`) y Cláusula Escoba (`Jet A-1`, `Avgas`, cabotaje, asfaltos, solventes) al `100%` WTI. | `Dec` / `Buses` |

---

## 4. Modelo Financiero, Fases y Rentabilidad

### CAPEX y OPEX
- **F1 Camaronero (1m):** `0.80 M` | **F2 Red 1,200 km MT (24m):** `85.00 M` | **F3 GLP (3m):** `2.50 M` | **F4 SRI Form. 104 (1m):** `0.40 M` | **F5 Kits GNV (60m):** `15.00 M` | **F6 Zarpe/AIS 25k (12m):** `12.50 M` | **TOTAL CAPEX (60m):** **`116.20 M USD`**.
- **OPEX Fiscalización/AIS:** `2.20 M USD/año` (ARCH-SENAE-SRI-Policía/Guardacostas; cuello botella: instalación AIS y kits GNV).
- **Paquete Base:** A1 **`+401.51 M`** (`12.75%` déficit PGE `-3,150 M`) → A2 `+447.13 M` → A3 `+495.08 M` → A4 `+541.43 M` → A5 `+584.22 M` (`18.55%`) → A6 **`+623.00 M`** (`+648 M` A11).
- **Paquete Ampliado (incl. `C2–C3S3`; Base `3,049.60 M` + `135 M` IVA):** A1 **`+622.01 M`** (`19.75%`) → A2 `+910.18 M` → A3 `+1,224.94 M` → A4 `+1,564.77 M` → A5 `+1,930.39 M` (`61.28%`) → A6 `+2,324.29 M` (`3.10 USD/gal`, `73.79%`) → A6.5+ **`+2,513.00 M USD/año`** (`3.25 USD/gal`, `2,378 M` + `135 M` IVA = `79.78%` déficit PGE).

### Doble Métrica de Payback (Electrificación Camaronera 25 ha)

$$T_{\text{payback}} = \frac{\text{CAPEX}}{\text{Flujo de Caja Neto Anual Después de Impuestos}}$$

1. **Payback Crudo (`65,000 USD` CAPEX, `25,700 USD/año` ahorro bruto, `36.25%` fiscal = `16,383.75 USD/año`):** **`3.97 años`**.
2. **Payback Acelerado (Art. 10 LORTI `+100%` + `0%` arancel COMEX = `23,500 USD/año`):** **`2.77 años`**.

---

## 5. Bitácora de Decisiones y Descartes Clave (7 Vigentes Recientes)

*(Las 31 decisiones históricas completas constan verbatim en [`BITACORA_DECISIONES.md`](./BITACORA_DECISIONES.md))*

| Fecha | Alternativa Evaluada | Decisión | Pros | Contras / Trade-offs | Justificación Técnica |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 2026-12-07 | **Libre Importación GNL (`0%` arancel/ISD 15a/IVA)** | **Aprobada** | Rompe monopolio; VOLL `15x–25x` | Open Access ARCH `90d` | Sede Art. 136 CRE en combustibles; cero subsidios. |
| 2026-12-07 | **Precio Único `C2–C3S3` + `C2` Rural `1/36` + IR Fletes** | **Aprobada (sustituye 2026-11-16)** | Cero arbitraje; cubre placa blanca | Padrón GAD + control SRI | Subsidio cero en `36m` con *Go/No-Go* `>=90%`. |
| 2026-12-07 | **Separación Ley Tributaria vs. Decretos Ejecutivos** | **Aprobada** | Evita veto Asamblea sobre precios | 4 Decretos + COMEX/ARCH | Ley solo regula IVA/ISD/IR/CFEC Art. 8. |
| 2026-12-07 | **Estabilización `+5%/-3%` (GLP `+10%/-3%`) + CFEC AAA** | **Aprobada** | `10/10` años EIA (`+6.49%`) | Techo emergencia `+8%` | Sin deuda interna MEF; inversión externa AAA. |
| 2026-12-07 | **GLP Variante A (sin CUEN) + `BCE T+5`** | **Aprobada (sustituye 2026-11-15)** | Evita paro en 5.3M medidores/huecas | Cede `~65–75 M` A1 | Captura `~110 M` granel/cadenas + franja `40 km`. |
| 2026-12-08 | **Buses: neutralidad + tarifa + km (`215 M`, 5a)** | **Aprobada (sustituye mandato EV)** | Sin capex impagable cooperativas | Fórmulas GAD y SPV | EV compite por TCO tras piloto `>=24m`. |
| 2026-12-09 | **Buses Red Team + Costos (`<248k` EV; Art. 14 LEE)** | **Aprobada (acota 2026-12-08)** | Adhesión GAD Art. 264, fideicomiso, fuente propia | Reformar Art. 14 LEE; ayudante | Cobro electrónico ahorra `20,128 USD/año/bus`. |

---

## 6. Índice de Documentación Profunda

- **Bitácora Completa (31 Decisiones):** [`BITACORA_DECISIONES.md`](./BITACORA_DECISIONES.md) | **Histórico:** [`historico/`](./historico/)
- **Ley (`Ley`):** [`Proyecto_Ley_Subsidios_Combustibles.md`](./Proyecto_Ley_Subsidios_Combustibles.md) | **Decretos (`Dec`):** [`Decretos_Ejecutivos_Combustibles.md`](./Decretos_Ejecutivos_Combustibles.md)
- **Fórmulas (`CFEC`):** [`Formulas_Estabilizacion_Por_Combustible_Sin_Subsidios_Cruzados.md`](./Formulas_Estabilizacion_Por_Combustible_Sin_Subsidios_Cruzados.md) | **Buses (`Buses`):** [`Analisis_Buses_Costos_y_Tarifa_Sin_Subsidio.md`](./Analisis_Buses_Costos_y_Tarifa_Sin_Subsidio.md) | [`Modelo_Costo_Bus_Urbano.py`](./Modelo_Costo_Bus_Urbano.py)
- **Memoria (`Mem`) y Balance:** [`Memoria_Tecnica_Economica_Combustibles.md`](./Memoria_Tecnica_Economica_Combustibles.md) | [`Balance_Subsidios_Dinamicos_Hoy.md`](./Balance_Subsidios_Dinamicos_Hoy.md)
- **Micro-Bodegas, Dual, Riesgos y CONAIE:** [`Estrategia_Red_Microbodegas_GLP_y_Protocolo_2FA_CUEN.md`](./Estrategia_Red_Microbodegas_GLP_y_Protocolo_2FA_CUEN.md) | [`Modelo_Cocina_Dual_Induccion_y_Red_Depositos_Rurales.md`](./Modelo_Cocina_Dual_Induccion_y_Red_Depositos_Rurales.md) | [`Auditoria_Viabilidad_Induccion_220V_y_Microbodegas.md`](./Auditoria_Viabilidad_Induccion_220V_y_Microbodegas.md) | [`Matriz_Riesgos_Integrales_y_Estrategias_Mitigacion.md`](./Matriz_Riesgos_Integrales_y_Estrategias_Mitigacion.md) | [`Critica_Forense_Resistencia_CONAIE_y_Hoja_Ruta_Secuencial.md`](./Critica_Forense_Resistencia_CONAIE_y_Hoja_Ruta_Secuencial.md)
- **YAML e Interfaz Eléctrica:** [`subsidios_combustibles.yaml`](../../config/reformas/subsidios_combustibles.yaml) | [`subsidios_electricos/SUMMARY.md`](../subsidios_electricos/SUMMARY.md)
