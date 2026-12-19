# SUMMARY — Reforma al Régimen Tarifario y Subsidios Eléctricos

> *L1 Cache Contractual, Técnico y Financiero (`<= 14 KB`, Cero Deriva). Bitácora (32 filas): [`BITACORA_DECISIONES.md`](./BITACORA_DECISIONES.md).*

---

## 1. Misión y Estado

- **ID:** `reforma_subsidios_electricos` | **Fase:** `Auditado Red Team` | **Actualización:** `2026-12-19`
- **Objetivo:** Reestructurar LOSPEE asignando hidro amortizada a hogares (`200/250 kWh/mes`) y soberanía alimentaria (`500/800 kWh/mes`), eliminando subsidios cruzados con paridad solar+BESS sin subsidio estatal.

---

## 2. Contrato de Interfaces

- **Entradas:** Hidro amortizada Estrato 1 (`0.030–0.038 USD/kWh`: Paute-Molino, Daule-Peripa, Agoyán, San Francisco, Pucará, Mazar) vs. No Amortizada (`0.055–0.085`: Coca Codo Sinclair, Sopladora, Minas San Francisco, Delsitanisagua) → `CELEC EP`; eólica/solar Galápagos+BESS (`0.080–0.140`) → `Baltra/San Cristóbal/Santa Cruz`; AMI 15 min → `CNEL, EEQ, Centrosur`.
- **Salidas:** `879.5 GWh/mes` (`10,554 GWh/año`) a `5.4M` hogares, `120k` comercios, agroindustria interna (`~85 GWh/mes`), agua (`~38`), riego (`~16`), CNMB (`~11`), `~840` hospitales RPIS y `~12,400` escuelas fiscales; alivio `450 MW` pico → `SNI`; resiliencia → `FERRE / CELEC EP`.

---

## 3. Parámetros Técnicos Críticos Congelados (27 Ejes)

*(Ref: `Ley`, `Mem`, `Gal`, `Dec4`, `Plan`, `Aud` — ver Sec. 6)*

| # / Eje | Regla y Valores Congelados | Ref |
| :--- | :--- | :--- |
| **1. Umbral Residencial** | `200 kWh/mes` base GLP; `250 kWh/mes` con inducción (`+50 kWh`). Excedente a costo real + `0.02 USD/kWh` estiaje. | `Ley` |
| **2. Soberanía Alimentaria** | N1 `<= 500 kWh/mes` (tiendas); N2 `<= 800 kWh/mes` (panaderías/carnicerías); N3 agroindustria interna `~85 GWh/mes` (`~0.075 USD/kWh` MT). Exportación/gran minería `100%` real (`T_real+TOU+FCC`). | `Ley` |
| **3. Red Salud RPIS** | `~840` hospitales 24h (`~450 GWh/año`) a `0.075–0.078 MT / 0.107 BT` (reposición + `10%`), pago obligatorio sin subsidio cruzado. | `Mem` |
| **4. Educación Fiscal** | `~12,400` planteles (`240 GWh/año` = `20 GWh/mes`) diurno a `0.075–0.078 MT / 0.107 BT`, cero impacto punta. | `Mem` |
| **5. Agua, Riego, Fármacos** | Agua potable `~38 GWh/mes` (débito BCE), riego comunitario `~16 GWh/mes`, genéricos CNMB `~11 GWh/mes` en MT eficiente. | `Ley` |
| **6a. 3ra Edad / Discapacidad** | `50%` desc. marginal primeros `100 kWh/mes` (LOPAM Art. 14 / LOD Art. 79, v5.0); filtro `<= 2.5 SBU`, patrimonio `<= 500 SBU`, excl. predio `> 150,000 USD` o `> 350 kWh/mes` (salvo biomédico MSP), 1 medidor/cédula. | `Ley` |
| **6b. Depuración sin Filas** | Renovación automática 1 medidor (`180d` multi-medidores; supletoria `> 30 kWh/mes`); defunción DIGERCIC sin corte (`12m` sin multa, avisos M1/3/6/9/10/11, recargo `2.00–5.00 USD/mes` M13). Distribuidora cobra `100%` `0.107` (BCE MIES día 5 / SRI). | `Ley` |
| **7. Cero Subsidios Cruzados** | Cost-of-Service AT/MT/BT + `10%` margen. Piso BT **`0.107 USD/kWh`** (1 cupo/catastro; `+50 kWh` AMI+factura; `FCC=0.00` con hidro amortizada; ahorro estiaje tope `50%` FCC 3a CUEN; transición `12m` `201–350 kWh`; Valle AMI clima). | `Mem` |
| **8a. Galápagos Tarifas/Pesca** | Suspensiva desacoplada (`CFN/FOGAPE` + plazo `270d` si `> 5,000 kWh/mes`; Solar Com. 1 cupo/catastro `<= 5 hab.`); Vital `200/250 kWh`; Pesca `500 kWh` (**DPNG**+CGREG, `>= 500 kg/a` o `>= 150 kg` langosta/`>= 4 SBU`, ENSO, coop. o `<= 1,200 kWh`). | `Gal` |
| **8b. Galápagos BESS y EPR** | Transición `24m/30m/Floreana`; `0.120 USD/kWh` 3 Hitos (*escrow*+Clawback `15%`); BESS Grid-Forming ELECGALÁPAGOS; FV `IEEE 1547` (`~1,250 USD/kW`, `8.5%–9.5%`); CTTEI; **EPR 25a Introductor** (Art. 231 COA, 3 vías, `<= 40%` rend., `20 USD/panel`, `70 USD/kWh` LFP IMDG 9/Basilea, `CUTE-EPR` CGREG `180d`), `0%` COMEX, Visa Art. 42 LOREG. | `Gal` |
| **9. Orden Mérito P1–P4** | **P1** (`879.5 GWh/mes`, `0.075–0.078 MT/0.107 BT`): vitales y escuelas fiscales (sin mandato solar); **P2** (`~0.105–0.120 MT/~0.130–0.145 BT`, `>= 30%` solar): privadas, salud comp., MIES, MIPYMES `<= 1,000 kWh`, Bomberos/Policía/ECU-911; **P3** (`~0.120–0.135 MT/~0.145–0.160 BT`): privadas sin `>= 30%` solar; **P4** (#22). | `Ley` |
| **10. AMI Autofinanciado (C3)** | Cero gratuidades. Voluntario `<= 200 kWh/mes`. Recambio: techo ARCONEL `<= 120 USD` inst., tope `60m` (ahorro lectura `0.514 USD/mes` = `30.84` + pérdidas o copago `~0.90 USD/mes`). Nuevos: Depósito `55–65 USD` (`36m` = `1.53–1.81 USD/mes`). | `Dec4` |
| **11. Pronto Pago** | Descuento `2%` primeros 5 días hábiles o débito automático. | `Ley` |
| **12. FERRE y CNEL (C3)** | `FERRE 0.01 USD/kWh`; `70%` del margen `10%` a Reserva Reinversión (`0%` IR/util.) y `30%` liquidez. CNEL `18%->15%->12%->8.5%` (`36m`, cohorte kWh barra, Prelación 4); desvío `>= 2.0%` 2 sem. → ARCONEL, remoción EMCO Art. 10 LOEP y CGE. | `Ley` |
| **13. Débito Granular BCE (C2)** | Portal AMI GAD; débito cuenta por cuenta BCE; MET eSIGEF; COPLAFIP 74/134/166.1 y COOTAD 200 (sin CETES; *payment split* eSIGEF→BCE `25%/35%`); mora MEF `> 60d` cruce `1:1` Petroecuador + NC SRI Art. 51 CT + CUT N2; sin *Solve et Repete*, **Piso `80%`** (Art. 229 COA), Art. 326.15 CRE, `180d`, `100%` Bomberos, CGE. | `Ley` |
| **14. 6 Optimizaciones** | Termogas Machala CC (`+150 MW`), Interconexión `500 kV` Perú (`1,000 MW`), Flare to Power (`350–450 MW`), Reactiva CNEL (`+150 MW`), Camaroneras, IA CENACE. | `Aud` |
| **15. Antifraude (COA)** | Excl. 2das residencias, cruce DAE Grupo Económico SRI+ATS (excl. balanceado camaronero), macro-medidores+PAS (`12–24m`) + recompensa `10%–15%`. | `Ley` |
| **16. Net Billing 70/30 y BESS** | Retención `30%` (`10%` pérdidas, `10%` SNT/VAD, `10%` respaldo/rampa); `100%` Peak solo renovable sitio (`20%` BESS *standalone*); **prohibido NMC/NCA** (LFP/Vanadio/Hierro/Supercond.+LFP/Sodio-Ion; UL 9540/9540A/IEC 62619/NFPA 855); silencio `<= 10 kWp` (*Zero Export* arriba); PPA `18m` garantía `10%` + Clawback `+15%`. | `Ley` |
| **17. DERMS / Hosting** | Inversores *Grid-Forming* (`IEEE 1547-2018`, Volt-VAr/Watt); `> 80%` modula Autoconsumo → BESS → Inyección → *Curtailment* / *Zero Export*. | `Ley` |
| **18. Bonos Verdes FERRE** | Titularización hasta `50%` FERRE a 15a (`6.0%–6.5%` BID/CAF/IFC): `1,200–1,500 M USD` CAPEX Año 1. | `Mem` |
| **19. Obras por Impuestos** | Subestaciones `138/69 kV` bajo precios techo ARCONEL/CELEC, subasta `>= 3` EPC no vinculados, cupo MEF y NC SRI 5a. | `Ley` |
| **20. Hoja de Ruta Hidro** | Descarte filo de agua sin embalse; prioridad **Cardenillo (`596 MW`, `3,350 GWh/año`, LCOE `< 0.038`)** + Bombeo Reversible (`300–500 MW`, `76%–80%`). | `Aud` |
| **21. Valle A/B/C Day-Ahead** | Valle `~0.065 USD/kWh` (`23:00–06:00`, `10:00–14:00`): Valle A (agua, P4, VE/clima), Valle B (Bloques 1–3, educativas/clínicas BESS), **Valle C** (gran industria/minería/exportación a Marginal CENACE **15:00 *Day-Ahead***); `> 80%` desconecta `C->B->A`. | `Ley` |
| **22. P4 Transporte Eléctrico** | `~35 GWh/mes` AMI `<= 60d`: **Valle A (`~0.085–0.095 USD/kWh`)** autoconsumo flota y **Pico Plena (`0.200–0.260+FCC+FERRE`)** en `18:00–22:00`; transición `24m` garantía Mes 3 + Clawback `100%` + BCE. | `Ley` |
| **23a. Conductores v5.2 Fiscal/LME** | Prohibido `#8 AWG` acometidas. `0% IVA/arancel/ISD` perm. (mientras rija ISD) en mat. primas (alambrón, Cu estañado, XLPE UV `1,500 V DC`) + maq. **CIIU C2732** INEN (`PV Wire UL 4703/EN 50618`, Art. 66 LORTI *ring-fencing*, `15%` IVA `#8–#14`); `0% IVA` univ. `>= #4 Al`/`>= #6 Cu`/`UL 4703`; **`5%` ISD y arancel en cable terminado importado**; paridad pago `70/30` 30d/`ISO 17025` 25d; **LME LOSNCP 47** (`<= 99%`, `-1%` vecino sin ISD, carretes `0.00`, Art. 159 LRETE `24m` SCE). | `Ley` |
| **23b. Conductores OMC/CAN B4** | Perfil Riesgo LME (Dec. 571), Cert. Molino + garantía `100%` NMF Dec. 416 / `100%` IVA primera puesta, OCP `ISO 17065`/Lab `ISO 17025`, `IEC 60228` `20 °C`, **`ILAC-G8` (`U <= 0.5%`)**, prohibido `CCA` `#14–#8` MPCEIP/LSEC. | `Ley` |
| **24. SAPG LED y Dual AMI** | SAPG cuota GIS (`0.00 USD/mes` sin postes), sin sodio/mercurio, LED Heavy-Duty (100k h IP66/IK08, SPD 10–20 kV, >275 V, 1:3, 3–5 s); comercialización `1.414` vs **`~0.90 USD/mes`** AMI+débito; censo `90d` + retrofit. | `Plan` |
| **25. Fideicomiso Irrevocable (M1)** | `100%` recaudo directo sin CUT a Fideicomiso COMYF (CFN/fiduciaria SCVS concurso; BCE agente pagador Art. 36); subcuentas estancas; cascada 4 niveles (Gen+SNT → Liq. 3–6m sin PGE → FERRE+70% reinv. → VAD+30%); arbitraje CCI/UNCITRAL (Art. 190 CRE/4 LAM/16.1 COPCI, PGE); `-200–350 bps` WACC. | `Ley` |
| **26. Permisología MAATE/COGEP (M2)** | SUIA automático (`<= 10 MW` solar/BESS suelo intervenido); EsIA `<= 90d` hábiles informe único sin silencio positivo (Arts. 395–397 CRE / 172 COA) + sorteo ciego perito + LOCGE; ocupación sumaria COGEP `10–15d` (Art. 51 LOSPEE) tras depósito `100%`; excl. SNAP/frágiles/comunas Art. 57.7. | `Ley` |
| **27. Régimen Tributario `REIEE v2` (M3)** | `Sub-RUC` (`Art. 136 CRE`): `0%` BOOT vs. BOO Predial `0.25‰` (`<= 20 USD/MW-a`, *Hold-Harmless* `Art. 270`, catastro `264.9` intacto, sin moratoria); `REIDI` `0%` IVA obra/EPC; `0%` FODINFA/`1.5‰`/Patente/SCVS(`<=5k`)/div. `12%`/deuda `>=5a`; `3%` trab. + **`IR Único 15%`** (`Art. 298 CRE` `82.5%` GADs/`17.5%` PGE, tope `75%`/a); OCDE `17.55–17.60%` (`Payback 7.13–7.39a`). | `Ley` |

---

## 4. Modelo Financiero, Fases y Rentabilidad

### CAPEX y OPEX
- **Fase 1 (Regulación/TOU, 3m):** `2.50 M USD` | **Fase 2 (1.2M AMI, 24m):** `72.00 M USD` | **Fase 3 (`250 MW / 1,000 MWh` BESS, 18m):** `180.00 M USD` | **TOTAL CAPEX (36m):** **`254.50 M USD`**.
- **OPEX AMI:** `4.20 M USD/año` (cuello botella: semiconductores y DLMS/COSEM). **Fondo Rotativo AMI:** `7.20 M USD` autosuficiente.
- **Ingresos / Ahorros (Sin Subsidios):** Déficit tarifario `+1,500–1,750 M` (`~0.185 USD/kWh`), Petroecuador `+700–1,150 M` (`100%` WTI), Emergencia `+150–350 M`, Antifraude `+210–280 M`, LOPAM/LOD `+45–75 M` → **Total `2,605.00–3,575.00 M USD/año`** (`2.7%–3.4%` PIB) + `192.50–280.00 M USD/año` FERRE.
- **Cobertura Déficit PGE:** 2023 `36.4%` (`1,982 M` de `5,450 M USD`), 2024 `78.5%` (`3,535 M` de `4,500 M USD`), 2025 `74.1%` (`2,925 M` de `3,950 M USD`).

### Doble Métrica de Payback (Solar + BESS Industrial vs. Red `0.180 USD/kWh`)

$$T_{\text{payback}} = \frac{\text{CAPEX}}{\text{Flujo de Caja Neto Anual Después de Impuestos}}$$

1. **Payback Crudo (`36.25%` tasa = `15%` laboral + `25%` IR):** **`4.8 años`**.
2. **Payback Acelerado (`v5.2 + M0`: `0% IVA` GATT III, `0% arancel` COMEX 10d, `0% ISD` perm. `C2732`/AMI `9028.30`/Carril B 48h `DCU`/módems/`TC-TP`, derogada doble deducción IR Art. 10):** **`3.2 años`** (Hidro `150 MW REIEE v2`: **`7.13–7.39 años`**).

---

## 5. Bitácora de Decisiones y Descartes Clave (6 Recientes)

*(Historial completo de 32 decisiones verbatim en [`BITACORA_DECISIONES.md`](./BITACORA_DECISIONES.md))*

| Fecha | Alternativa Evaluada | Decisión | Pros | Contras | Justificación Técnica |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 2026-12-08 | **Galápagos v5.3/C4 (DPNG, EPR 25a, CUTE-EPR)** | **Aprobada** | Sin subsidio; `<= 40%` rend. | `270d` hoteles/cruceros | `70 USD/kWh` LFP IMDG 9 y `0.120 USD/kWh` 3 Hitos. |
| 2026-12-08 | **C2/C3 BCE + P4 + Valle C *Day-Ahead* `15:00`** | **Aprobada** | *Split* `25/35%`, cohorte CNEL | Reforma COPLAFIP/COOTAD | Piso `80%` sin *Solve et Repete*; `C->B->A`. |
| 2026-12-15 | **Blindaje Tributario v5.2 + M0 (AMI `9028.30`/Carril B)** | **Aprobada** | Sin IVA hundido; `C2732` + AMI `0% ISD` | Nandina 10d / trazabilidad MAC | `0% IVA` GATT III; `5%` ISD cable importado. |
| 2026-12-15 | **M1: Fideicomiso Irrevocable COMYF + Arbitraje Contractual** | **Aprobada (sustituye 2026-12-06)** | Subcuentas estancas; baja WACC `200–350 bps` | Dictamen PGE obligatorio | BCE solo agente pagador Art. 36; Art. 190 CRE. |
| 2026-12-15 | **M2: SUIA `<= 10 MW`, EsIA `<= 90d` y COGEP `10–15d`** | **Aprobada** | Destraba 18–42m sin silencio positivo | Excluye SNAP y comunas Art. 57.7 | Sorteo ciego perito + depósito `100%` avalúo. |
| 2026-12-19 | **M3 (`REIEE v2`): `IR Único 15%`, `REIDI` y `0.25‰`** | **Aprobada (sustituye `v1`)** | Carga OCDE `17.55%–17.60%`; GADs `662x–3,082x` | Reforma orgánica `Art. 135/136 CRE` | `Art. 298 CRE` `82.5%/17.5%`; `0%` BOOT / `0.25‰` BOO. |

---

## 6. Índice Profundo

- **Bitácora (32 Decisiones):** [`BITACORA_DECISIONES.md`](./BITACORA_DECISIONES.md) | **Histórico:** [`historico/`](./historico/)
- **Dec4:** [`Decisiones_Correcciones_y_Retos_v4.md`](./Decisiones_Correcciones_y_Retos_v4.md) | **Plan:** [`Plan_Trabajo_Modernizacion_Electrica.md`](./Plan_Trabajo_Modernizacion_Electrica.md)
- **Gal:** [`Transitoria_Especial_Galapagos.md`](./Transitoria_Especial_Galapagos.md) | **Placa 220V:** [`Especificacion_Tecnica_Placa_Induccion_HeavyDuty_220V.md`](./Especificacion_Tecnica_Placa_Induccion_HeavyDuty_220V.md)
- **Mem:** [`Memoria_Tecnica_Economica.md`](./Memoria_Tecnica_Economica.md) | **Ley:** [`Proyecto_Ley_Subsidios_Electricos_Ecuador.md`](./Proyecto_Ley_Subsidios_Electricos_Ecuador.md)
- **Exposición de Motivos (no normativa, 18.7 KB, NO leer en auditorías del articulado):** [`Exposicion_de_Motivos_y_Considerandos.md`](./Exposicion_de_Motivos_y_Considerandos.md); ensamblar ley final: `python3 .agents/scripts/ensamblar_ley.py` → `dist/Proyecto_Ley_Final.md`.
- **Aud:** [`Auditoria_Politica_y_Optimizacion_Electrica.md`](./Auditoria_Politica_y_Optimizacion_Electrica.md) | **YAML/Schema:** [`subsidios_electricos.yaml`](../../config/reformas/subsidios_electricos.yaml) | [`reforma_electrica.schema.json`](../../config/schemas/reforma_electrica.schema.json)
- **M3 (`Integrado — REIEE v2`):** [`m3_tributacion_y_financiamiento/SUMMARY.md`](./m3_tributacion_y_financiamiento/SUMMARY.md)
