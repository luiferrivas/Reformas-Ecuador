# SUMMARY — Reforma al Régimen Tarifario y Subsidios Eléctricos

> *L1 Cache Contractual, Técnico y Financiero (`<= 12 KB`, Cero Deriva). Bitácora (37 filas): [`BITACORA_DECISIONES.md`](./BITACORA_DECISIONES.md).*

---

## 1. Misión y Estado

- **ID:** `reforma_subsidios_electricos` | **Fase:** `Auditado Red Team` | **Actualización:** `2026-12-21`
- **Objetivo:** Reestructurar LOSPEE asignando hidro amortizada a hogares (`200/250 kWh/mes`) y soberanía alimentaria (`500/800 kWh/mes`), eliminando subsidios cruzados con paridad solar+BESS sin subsidio estatal.

---

## 2. Contrato de Interfaces

- **Entradas:** Hidro amortizada E1 (`0.030–0.038 USD/kWh`: Paute-Molino, Daule-Peripa, Agoyán, San Francisco, Pucará, Mazar) vs. No Amortizada (`0.055–0.085`: CCS, Sopladora, Minas SF, Delsitanisagua) → `CELEC EP`; eólica/solar Galápagos+BESS (`0.080–0.140`) → `Baltra/San Cristóbal/Santa Cruz`; AMI 15 min → `CNEL, EEQ, Centrosur`.
- **Salidas:** `879.5 GWh/mes` (`10,554 GWh/año`) a `5.4M` hogares, `120k` comercios, agroindustria (`~85`), agua (`~38`), riego (`~16`), CNMB (`~11`), `~840` hospitales RPIS y `~12,400` escuelas fiscales; alivio `450 MW` pico → `SNI`; resiliencia → `FERRE`.

---

## 3. Parámetros Técnicos Críticos Congelados (27 Ejes)

*(Ref: `Ley`, `Mem`, `Comp`, `Gal`, `Dec4`, `Plan`, `Aud` — ver Sec. 6)*

| # / Eje | Regla y Valores Congelados | Ref |
| :--- | :--- | :--- |
| **1. Umbral Residencial** | `200 kWh/mes` base GLP; `250 kWh/mes` inducción (`+50 kWh`). Exc. costo real + `0.02 USD/kWh` estiaje. | `Ley` |
| **2. Soberanía Alimentaria** | N1 `<= 500 kWh/mes` (tiendas); N2 `<= 800 kWh/mes` (panaderías); N3 `~85 GWh/mes` (`~0.075` MT). Exp./minería `100%` real (`T_real+TOU+FCC`). | `Ley` |
| **3. Red Salud RPIS** | `~840` hospitales 24h (`~450 GWh/año`) a `0.075–0.078 MT / 0.107 BT` (reposición + `10%`), sin subsidio cruzado. | `Mem` |
| **4. Educación Fiscal** | `~12,400` planteles (`240 GWh/año` = `20 GWh/mes`) diurno a `0.075–0.078 MT / 0.107 BT`, cero impacto punta. | `Mem` |
| **5. Agua, Riego, Fármacos** | Agua `~38 GWh/mes` (BCE), riego comunitario `~16 GWh/mes`, genéricos CNMB `~11 GWh/mes` en MT eficiente. | `Ley` |
| **6a. 3ra Edad / Discap.** | `50%` desc. primeros `100 kWh/mes` (LOPAM 14 / LOD 79); `<= 2.5 SBU`, patr. `<= 500 SBU`, excl. `> 150k USD` o `> 350 kWh/mes` (salvo biomédico), 1 medidor/cédula. | `Ley` |
| **6b. Depuración sin Filas** | Renovación auto 1 medidor (`180d` multi; `> 30 kWh`); defunción DIGERCIC sin corte (`12m`, avisos M1/3/6/9/10/11, `2–5 USD/mes` M13). Cobra `100%` `0.107` (BCE MIES d5/SRI). | `Ley` |
| **7. Cero Subsidios Cruzados** | Cost-of-Service + `10%`. Piso BT **`0.107 USD/kWh`** (1 cupo/catastro; `+50 kWh` AMI; `FCC=0` E1; ahorro tope `50%` FCC; `12m` `201–350 kWh`; Valle AMI). | `Mem` |
| **8a. Galápagos Núcleo LOSPEE** | `v5.4 Salida 1` (Trans. 8.ª + Ref. 7.ª `LOREG`): `WTI+flete` (`0.380`), `200/250 kWh`, pesca `500 kWh` (padrón `DPNG/CGREG`, `<= 1,200`), `180/270d`, `0.120` 3 Hitos+*Clawback* `15%`, `24m/30m/Floreana`, BESS `ELECGALÁPAGOS`, `CFN 8.5–9.5%`. | `Gal` |
| **8b. Galápagos Secundaria** | Fuera `LOSPEE` (`Arts. 136/258 CRE`): `CUTE-EPR` `MAATE/CGREG` (`Art. 231 COA`, 3 vías, `<= 40%` rend., `20 USD/panel`, `70 USD/kWh` LFP IMDG 9, `180d`), Visa `Art. 42 LOREG`, `ABG/PNG`, `PARMA`, `CTTEI`; Ref. 2.ª `100%` tributaria nacional. | `Gal` |
| **9. Orden Mérito P1–P4** | **P1** (`879.5 GWh/mes`, `0.075–0.078 MT/0.107 BT`); **P2** (`~0.105–0.120 MT/~0.130–0.145 BT`, `>= 30%` solar); **P3** (`~0.120–0.135 MT/~0.145–0.160 BT`); **P4** (#22). | `Ley` |
| **10. AMI Autofinanciado** | Voluntario `<= 200 kWh`. Recambio: techo `<= 120 USD` inst., `60m` (ahorro `0.514 USD/mes` + pérdidas o copago `~0.90`). Nuevos: depósito `55–65 USD` (`36m` = `1.53–1.81`). | `Dec4` |
| **11. Recaudación BCE SCI/SPI** | Débito directo `0.00 USD` comisión externa (ahorra `~0.40 USD/mes`); prohibido desc. `2%` kWh. | `Ley` |
| **12. FERRE y CNEL (C3)** | `FERRE 0.01 USD/kWh`; `70/30` margen `10%` (`0%` IR/util.). CNEL `18%->15%->12%->8.5%` (`36m`, Prel. 4; desvío `>= 2%` 2 sem. → EMCO/CGE). | `Ley` |
| **13. Débito Granular BCE** | Portal AMI; débito por cuenta BCE; MET eSIGEF; *split* `25%/35%` (COPLAFIP 166.1/COOTAD 200, sin CETES); mora `> 60d` cruce Petroecuador+NC SRI+CUT N2; Piso `80%` (COA 229), `180d`. | `Ley` |
| **14. 8 Optimizaciones** | Machala CC (`+150 MW`), `500 kV` Perú (`1,000 MW`), *Flare-to-Power* (`350–450 MW`), Reactiva CNEL (`+150 MW`), Camaroneras, IA CENACE, Cardenillo/PSH, Conductores `v5.2`. | `Comp` |
| **15. Antifraude (COA)** | Excl. 2das residencias, cruce DAE Grupo SRI+ATS (excl. camaronero), macro-medidores+PAS (`12–24m`) + recompensa `10%–15%`. | `Ley` |
| **16. Net Billing 70/30 y BESS** | Retención `30%` (`10/10/10%`); `100%` Peak solo renov. sitio (`20%` *standalone*); **prohibido NMC/NCA** (LFP/V/Fe/Na/SC, UL 9540A); `<= 10 kWp` silencio; PPA `18m` `10%`+*Clawback* `15%`. | `Comp` |
| **17. DERMS / Hosting** | *Grid-Forming* (`IEEE 1547-2018`, Volt-VAr/Watt); `> 80%` modula Autoconsumo → BESS → Inyección → *Curtailment* / *Zero Export*. | `Comp` |
| **18. Bonos Verdes FERRE** | Titularización hasta `50%` FERRE a 15a (`6.0%–6.5%` BID/CAF/IFC): `1,200–1,500 M USD` CAPEX Año 1. | `Comp` |
| **19. Obras por Impuestos** | Subestaciones `138/69 kV` precios techo ARCONEL/CELEC, subasta `>= 3` EPC no vinculados, cupo MEF y NC SRI 5a. | `Comp` |
| **20. Hoja de Ruta Hidro** | Sin filo de agua; prioridad **Cardenillo (`596 MW`, `3,350 GWh/año`, LCOE `< 0.038`)** + Bombeo Reversible (`300–500 MW`, `76%–80%`). | `Comp` |
| **21. Valle A/B/C Day-Ahead** | Valle `~0.065` (`23–06`, `10–14`): A (agua → alim. micro → `P4`), B (agroind. N3 → BESS → VE/clima), **C** (industria Marginal `15:00`); `> 80%` corta `C→B→A`. | `Ley` |
| **22. P4 Transporte Eléctrico** | `~35 GWh/mes` AMI `<= 60d`: **Valle A (`~0.085–0.095`)** y **Pico (`0.200–0.260+FCC+FERRE`)** `18–22h`; `24m` garantía M3+*Clawback* `100%`. | `Ley` |
| **23a. Conductores v5.2 Fiscal** | Sin `#8 AWG`. `0% IVA/arancel/ISD` perm. mat. primas/maq. **C2732** (`Art. 66` *ring-fencing*, `15%` `#8–#14`); `0% IVA` univ. `>= #4 Al`/`>= #6 Cu`/`UL 4703`; **`5%` ISD cable imp.**; `70/30` 30d/`ISO 17025` 25d; LME `<= 99%`, carretes `0.00`, SCE `24m`. | `Comp` |
| **23b. Conductores OMC/CAN** | Riesgo LME (Dec. 571), Cert. Molino + gar. `100%` NMF Dec. 416 / `100%` IVA 1ra puesta, `ISO 17065`/`17025`, `IEC 60228` `20 °C`, **`ILAC-G8` (`U <= 0.5%`)**, sin `CCA` `#14–#8`. | `Comp` |
| **24. SAPG LED y Dual AMI** | SAPG GIS (`0.00` sin postes), LED Heavy-Duty (100k h IP66/IK08, SPD 10–20 kV, >275 V, 1:3); com. `1.414` vs **`~0.90 USD/mes`** AMI; censo `90d`. | `Plan` |
| **25. Fideicomiso (M1)** | `100%` recaudo sin CUT → Fideicomiso COMYF (CFN/SCVS; BCE agente Art. 36); subcuentas estancas; 4 prelaciones; arbitraje CCI/UNCITRAL (`Art. 190 CRE`); `-200–350 bps` WACC. | `Comp` |
| **26. Permisología (M2)** | SUIA auto (`<= 10 MW` intervenido); EsIA `<= 90d` sin silencio positivo (`COA 172`) + sorteo ciego; COGEP `10–15d` depósito `100%`; excl. SNAP/comunas `57.7`. | `Comp` |
| **27. `REIEE v2` (M3)** | `Sub-RUC` (`Art. 136`): `0%` BOOT vs. BOO `0.25‰` (`<= 20 USD/MW-a`, *Hold-Harmless*); `REIDI` `0%` IVA obra/EPC; `3%` trab. + **`IR Único 15%`** (`Art. 298` `82.5%/17.5%`, tope `75%`/a); OCDE `17.55–17.60%` (`7.13–7.39a`). | `Comp` |

---

## 4. Modelo Financiero, Fases y Rentabilidad

### CAPEX y OPEX
- **Fase 1 (Regulación/TOU, 3m):** `2.50 M USD` | **Fase 2 (1.2M AMI, 24m):** `72.00 M USD` | **Fase 3 (`250 MW / 1,000 MWh` BESS, 18m):** `180.00 M USD` | **TOTAL CAPEX (36m):** **`254.50 M USD`**.
- **OPEX AMI:** `4.20 M USD/año`. **Fondo Rotativo AMI:** `7.20 M USD` autosuficiente.
- **Ingresos / Ahorros (Sin Subsidios):** Déficit `+1,500–1,750 M` (`~0.185 USD/kWh`), Petroecuador `+700–1,150 M` (`100%` WTI), Emergencia `+150–350 M`, Antifraude `+210–280 M`, LOPAM/LOD `+45–75 M` → **Total `2,605.00–3,575.00 M USD/año`** (`2.7%–3.4%` PIB) + `192.50–280.00 M USD/año` FERRE.
- **Cobertura Déficit PGE:** 2023 `36.4%` (`1,982 M` de `5,450 M USD`), 2024 `78.5%` (`3,535 M` de `4,500 M USD`), 2025 `74.1%` (`2,925 M` de `3,950 M USD`).

### Doble Métrica de Payback (Solar + BESS Industrial vs. Red `0.180 USD/kWh`)

$$T_{\text{payback}} = \frac{\text{CAPEX}}{\text{Flujo de Caja Neto Anual Después de Impuestos}}$$

1. **Payback Crudo (`36.25%` tasa = `15%` laboral + `25%` IR):** **`4.8 años`**.
2. **Payback Acelerado (`v5.2 + M0`: `0% IVA`, `0% arancel` COMEX, `0% ISD` perm. `C2732`/AMI `9028.30`/Carril B):** **`3.2 años`** (Hidro `150 MW REIEE v2`: **`7.13–7.39 años`**).

---

## 5. Bitácora de Decisiones y Descartes Clave (6 Recientes)

*(Historial completo de 37 decisiones en [`BITACORA_DECISIONES.md`](./BITACORA_DECISIONES.md))*

| Fecha | Alternativa Evaluada | Decisión | Pros | Contras | Justificación Técnica |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 2026-12-19 | **M3 (`REIEE v2`): `IR Único 15%`, `REIDI` y `0.25‰`** | **Aprobada (sust. `v1`)** | Carga OCDE `17.55–17.60%`; GADs `662–3,082x` | Reforma `Art. 135/136 CRE` | `Art. 298` `82.5%/17.5%`; `0%` BOOT/`0.25‰` BOO. |
| 2026-12-20 | **Separar Memoria Tarifas vs. Competitividad** | **Aprobada** | Aísla `~115 KB` vs. `~60 KB` | Sincronizar remisiones | Evita mezclar subsidios con ingeniería de costos. |
| 2026-12-20 | **Galápagos `v5.4 Salida 1` + Ref. 2.ª / 7.ª** | **Aprobada (sust. 2026-12-08)** | Blindaje `Arts. 136/258 CRE` | `EPR`/visa/`ABG`/`PARMA` secund. | Núcleo en LOSPEE; EPR `20/70 USD` sincr. |
| 2026-12-20 | **Reordenar `Valle A / B / C` (`Art. 7`)** | **Aprobada (sust. 2026-12-08)** | Alim. micro (`N1/N2`) antes que `P4`/VE | VE partic. baja a `Valle B` | A: agua→micro→`P4`; B: agro N3→BESS→VE; C: ind. |
| 2026-12-20 | **Termotanques solares `8419.12` `0% IVA` (Ref. 2.ª)** | **Aprobada** | Desplaza duchas `3.5–5.5 kW`; Payback `2–3.5a` | Excluye inquilinos sin losa | `Art. 301 CRE` exige ley; microcrédito sin regalos. |
| 2026-12-21 | **Descartar desc. `2%` pronto pago → BCE `SCI/SPI`** | **Aprobada (sust. `2%`)** | Cierra fuga `30–57 M/a`; ahorra `~0.40/m` banco | Sin rebaja en kWh | `Art. 60`: `0.00 USD` comisión externa; `~0.91/m` con AMI. |

---

## 6. Índice Profundo

- **Bitácora (37):** [`BITACORA_DECISIONES.md`](./BITACORA_DECISIONES.md) | **Histórico:** [`historico/`](./historico/)
- **Mem (Tarifas):** [`Memoria_Tecnica_Economica.md`](./Memoria_Tecnica_Economica.md) | **Comp (Optimización):** [`Memoria_Tecnica_Competitividad_y_Optimizacion.md`](./Memoria_Tecnica_Competitividad_y_Optimizacion.md)
- **Ley:** [`Proyecto_Ley_Subsidios_Electricos_Ecuador.md`](./Proyecto_Ley_Subsidios_Electricos_Ecuador.md) | **Gal:** [`Transitoria_Especial_Galapagos.md`](./Transitoria_Especial_Galapagos.md)
- **Dec4:** [`Decisiones_Correcciones_y_Retos_v4.md`](./Decisiones_Correcciones_y_Retos_v4.md) | **Plan:** [`Plan_Trabajo_Modernizacion_Electrica.md`](./Plan_Trabajo_Modernizacion_Electrica.md) | **Placa 220V:** [`Especificacion_Tecnica_Placa_Induccion_HeavyDuty_220V.md`](./Especificacion_Tecnica_Placa_Induccion_HeavyDuty_220V.md)
- **Expo (no normativa):** [`Exposicion_de_Motivos_y_Considerandos.md`](./Exposicion_de_Motivos_y_Considerandos.md); ensamblar: `python3 .agents/scripts/ensamblar_ley.py`
- **Aud:** [`Auditoria_Politica_y_Optimizacion_Electrica.md`](./Auditoria_Politica_y_Optimizacion_Electrica.md) | **YAML:** [`subsidios_electricos.yaml`](../../config/reformas/subsidios_electricos.yaml) | **Schema:** [`reforma_electrica.schema.json`](../../config/schemas/reforma_electrica.schema.json)
- **M3 (`REIEE v2`):** [`m3_tributacion_y_financiamiento/SUMMARY.md`](./m3_tributacion_y_financiamiento/SUMMARY.md)
