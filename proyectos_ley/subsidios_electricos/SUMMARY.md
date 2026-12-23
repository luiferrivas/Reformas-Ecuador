# SUMMARY — Reforma al Régimen Tarifario y Subsidios Eléctricos

> *L1 Cache Contractual, Técnico y Financiero (`<= 12 KB`, Cero Deriva). Bitácora (42 filas): [`BITACORA_DECISIONES.md`](./BITACORA_DECISIONES.md).*

---

## 1. Misión y Estado

- **ID:** `reforma_subsidios_electricos` | **Fase:** `Auditado Red Team` | **Actualización:** `2026-12-23`
- **Objetivo:** Reestructurar LOSPEE asignando hidro amortizada a hogares (`200/250 kWh/mes`) y soberanía alimentaria (`500/800 kWh/mes`), eliminando subsidios cruzados con paridad solar+BESS sin subsidio estatal.

---

## 2. Contrato de Interfaces

- **Entradas:** Hidro amortizada E1 (`0.0245–0.038 USD/kWh`: Paute-Molino, Daule-Peripa, Agoyán, San Francisco, Pucará, Mazar) vs. No Amortizada (`0.055–0.085`: CCS, Sopladora, Minas SF, Delsitanisagua) → `CELEC EP`; eólica/solar Galápagos+BESS (`0.080–0.140`) → `Baltra/San Cristóbal/Santa Cruz`; AMI 15 min → `CNEL, EEQ, Centrosur`.
- **Salidas:** `P1` **`841.5 GWh/mes`** (`10,098 GWh/año`) a `5.4M` hogares, `120k` comercios, agroind. (`~85`), riego (`~16`), CNMB (`~11`), `~840` hosp. RPIS y `~12,400` esc. fiscales; **`P2`** `193–241 GWh/m` (Transp. `35`, Agua `38`, otros); alivio `450 MW` pico → `SNI`; resiliencia → `FERRE`.

---

## 3. Parámetros Técnicos Críticos Congelados (27 Ejes)

*(Ref: `Ley`, `Mem`, `Comp`, `Gal`, `Dec4`, `Plan`, `Aud` — ver Sec. 6)*

| # / Eje | Regla y Valores Congelados | Ref |
| :--- | :--- | :--- |
| **1. Umbral Residencial** | `200 kWh/mes` base GLP; `250 kWh/mes` inducción (`+50 kWh`). Exc. costo real + `0.02 USD/kWh` estiaje. | `Ley` |
| **2. Soberanía Alimentaria** | N1 `<= 500 kWh/mes`; N2 `<= 800 kWh/mes`; N3 `~85 GWh/mes` (`0.080–0.085`, ref. `0.082` MT). Exp./min. `100%` real. | `Ley` |
| **3. Red Salud RPIS** | `~840` hospitales 24h (`~450 GWh/año`) a `0.082 MT / 0.102 BT` (`1C-Híbrida`). | `Mem` |
| **4. Educación Fiscal** | `~12,400` planteles (`240 GWh/año` = `20 GWh/mes`) diurno a `0.082 MT / 0.102 BT`. | `Mem` |
| **5. Riego y Fármacos (`P1`)** | Riego `~16` (`P1` sin pico `18–22h`, excl. exp.) y CNMB `~11` (`0.082 MT`). Agua → `P2-2` (#9). | `Ley` |
| **6a. 3ra Edad / Discap.** | `50%` desc. primeros `100 kWh/mes` (LOPAM 14 / LOD 79); `<= 2.5 SBU`, patr. `<= 500 SBU`, excl. `> 150k USD` o `> 350 kWh/mes` (salvo biomédico), 1 medidor/cédula. | `Ley` |
| **6b. Depuración sin Filas** | Renov. auto 1 med. (`180d` multi); DIGERCIC sin corte (`12m`, avisos M1/3/6/9/10/11, `2–5 USD/m` M13). Cobra `100%` `0.102` (BCE d5/SRI). | `Ley` |
| **7. `1C-Híbrida` y Piso** | `0%` comb.; **`5%/4%/3%`** (hidro/térm./redes)→**`8%`** `50/50`; `RAB 80%`. Piso BT **`0.102 USD/kWh`**; MT `0.0729`→**`0.082`**. Fin Dignidad `0.04` (MIES). | `Mem` |
| **8a. Galápagos Núcleo LOSPEE** | `v5.4 Salida 1` (Trans. 8.ª + Ref. 7.ª `LOREG`): `WTI+flete` (`0.380`), `200/250`, pesca `500 kWh` (`DPNG/CGREG`, `<= 1,200`), `180/270d`, `0.120` 3 Hitos+*Clawback* `15%`, `24m/30m/Floreana`, BESS, `CFN 8.5–9.5%`. | `Gal` |
| **8b. Galápagos Secundaria** | Fuera `LOSPEE` (`Arts. 136/258`): `CUTE-EPR` `MAATE/CGREG` (`COA 231`, `20 USD/panel`, `70 USD/kWh` LFP, `180d`), Visa `LOREG 42`, `ABG/PNG`, `PARMA`, `CTTEI`; Ref. 2.ª tributaria. | `Gal` |
| **9. 4 Escalones (Sin `P5/P6`)** | `P1` (`841.5`, `0.082/0.102`); `P2` (`193–241`: `P2-1` Transp→`P2-2` Agua→`P2-3` Salud/Seg/MIES→`P2-4` Educ`≥30%`/Talleres; `0.096–0.107 MT`); `P3` (`0.121–0.137 MT`); `Gral`: `AV2 0.122<AV1 0.132<MT 0.157<BT 0.190`. | `Ley` |
| **10. AMI Autofinanciado** | Voluntario `<= 200 kWh`. Recambio: `<= 120 USD`, `60m` (`0.514 USD/m` + pérdidas). Nuevos: dep. `55–65 USD` (`36m` = `1.53–1.81`). | `Dec4` |
| **11. Recaudación BCE SCI/SPI** | Débito directo `0.00 USD` comisión externa (`~0.40 USD/m` ahorro); prohibido desc. `2%` kWh. | `Ley` |
| **12. FERRE y CNEL (5 Cand.)** | `FERRE 0.01`; `70/30` (CAPEX/Colchón `600–750 M`, `0%` IR/util.). CNEL `18%->8.5%` (`36m`), *bench.* `EEQ/CS`, `1788-24-EP/25`, cong. adm., `ESCO +120–155 M/a`, estancas `EMCO/CGE`. | `Ley` |
| **13. Débito Granular BCE** | Portal AMI; débito por cuenta BCE; MET eSIGEF; *split* `25%/35%` (COPLAFIP 166.1/COOTAD 200, sin CETES); mora `> 60d` cruce Petroecuador+NC SRI+CUT N2; Piso `80%`, `180d`. | `Ley` |
| **14. 8 Optimizaciones** | Machala CC (`+150 MW`), `500 kV` Perú (`1,000 MW`), *Flare-to-Power* (`350–450 MW`), Reactiva CNEL (`+150 MW`), Camaroneras, IA CENACE, Cardenillo/PSH, Conductores `v5.2`. | `Comp` |
| **15. Antifraude (COA)** | Excl. 2das residencias, cruce DAE Grupo SRI+ATS (excl. camaronero), macro-medidores+PAS (`12–24m`) + recompensa `10%–15%`. | `Ley` |
| **16. Net Billing 70/30 y BESS** | Retención `30%` (`10/10/10%`); `100%` Peak solo renov. sitio (`20%` *standalone*); **sin NMC/NCA** (LFP/V/Fe/Na/SC, UL 9540A); `<= 10 kWp` silencio; PPA `18m` `10%`+*Clawback* `15%`. | `Comp` |
| **17. DERMS / Hosting** | *Grid-Forming* (`IEEE 1547-2018`, Volt-VAr/Watt); `> 80%` modula Autoconsumo → BESS → Inyección → *Curtailment* / *Zero Export*. | `Comp` |
| **18. Bonos Verdes FERRE** | Titularización hasta `50%` FERRE a 15a (`6.0%–6.5%` BID/CAF/IFC): `1,200–1,500 M USD` CAPEX Año 1. | `Comp` |
| **19. Obras por Impuestos** | Subestaciones `138/69 kV` precios techo ARCONEL/CELEC, subasta `>= 3` EPC no vinculados, cupo MEF y NC SRI 5a. | `Comp` |
| **20. Hoja de Ruta Hidro** | Sin filo de agua; prioridad **Cardenillo (`596 MW`, `3,350 GWh/año`, LCOE `< 0.038`)** + Bombeo Reversible (`300–500 MW`, `76%–80%`). | `Comp` |
| **21. Valle A–D / Pico `15:00`** | A (`0%` subs.): `N1/N2` `0.075–0.080`→Agua `0.060` (AMI/`18–24m` *Claw.*)→`N3` `0.062–0.068` (`-20%`). B: `P2-1`/BESS. C: VE `0.085–0.102`. D: *Day-Ahead*. Pico `15:00` `0.16–0.42` (excl. `RPIS`/vital/`<=350`). | `Ley` |
| **22. `P2-1` Transporte Eléct.** | `~35 GWh/m` AMI `<= 60d`: **Valle B (`0.048–0.055 AV1/0.060 MT`)**, Llano `P2`, **Pico Dinám. `15:00` (`0.16–0.42`)**; `24m` gar. M3+*Clawback* `100%`. | `Ley` |
| **23a. Conductores v5.2 Fiscal** | Sin `#8 AWG`. `0% IVA/arancel/ISD` perm. **C2732** (`Art. 66` *ring-fencing*, `15%` `#8–#14`); `0% IVA` univ. `>= #4 Al`/`>= #6 Cu`/`UL 4703`; **`5%` ISD imp.**; `70/30` 30d/`17025` 25d; LME `<= 99%`, carretes `0.00`. | `Comp` |
| **23b. Conductores OMC/CAN** | Riesgo LME (Dec. 571), Cert. Molino + gar. `100%` NMF Dec. 416 / `100%` IVA 1ra puesta, `ISO 17065/17025`, `IEC 60228` `20 °C`, **`ILAC-G8` (`U <= 0.5%`)**, sin `CCA` `#14–#8`. | `Comp` |
| **24. SAPG LED y AMI Telecom** | SAPG GIS (`0.00`), LED Heavy-Duty (100k h, SPD 10–20 kV, >275 V, 1:3); com. `1.414→1.00–1.15→~0.90 USD/m`; FAN `RF-Mesh/PLC+DCU 4G` (sin `LTE-M`). | `Plan` |
| **25. Fideicomiso (M1)** | `100%` sin CUT → COMYF (CFN/SCVS; BCE Art. 36); estancas; techo OPEX + **Colchón `600–750 M`** (3 gatillos); CCI/UNCITRAL; `-200–350 bps`. | `Comp` |
| **26. Permisología (M2)** | SUIA auto (`<= 10 MW` intervenido); EsIA `<= 90d` sin silencio (`COA 172`) + sorteo ciego; COGEP `10–15d` dep. `100%`; excl. SNAP/`57.7`. | `Comp` |
| **27. `REIEE v2` (M3)** | `Sub-RUC` (`Art. 136`): `0%` BOOT vs. BOO `0.25‰` (`<= 20 USD/MW-a`); `REIDI` `0%` IVA; `3%` trab. + **`IR Único 15%`** (`Art. 298` `82.5%/17.5%`, tope `75%`/a); OCDE `17.55–17.60%` (`7.13–7.39a`). | `Comp` |

---

## 4. Modelo Financiero, Fases y Rentabilidad

### CAPEX y OPEX
- **Fase 1 (Regulación/TOU, 3m):** `2.50 M USD` | **Fase 2 (1.2M AMI, 24m):** `72.00 M USD` | **Fase 3 (`250 MW / 1,000 MWh` BESS, 18m):** `180.00 M USD` | **TOTAL CAPEX (36m):** **`254.50 M USD`**.
- **OPEX AMI:** `4.20 M USD/año`. **Fondo Rotativo AMI:** `7.20 M USD` autosuficiente.
- **Ingresos / Ahorros (Sin Subsidios):** Déficit `+1,500–1,750 M` (`~0.190 BT` / `0.122–0.190` norm), Petroecuador `+700–1,150 M` (`100%` WTI), Emergencia `+150–350 M`, Antifraude `+210–280 M`, LOPAM/LOD `+45–75 M` → **Total `2,605.00–3,575.00 M USD/año`** (`2.7%–3.4%` PIB) + `192.50–280.00 M USD/año` FERRE.
- **Cobertura Déficit PGE:** 2023 `36.4%` (`1,982 M` de `5,450 M USD`), 2024 `78.5%` (`3,535 M` de `4,500 M USD`), 2025 `74.1%` (`2,925 M` de `3,950 M USD`).

### Doble Métrica de Payback (Solar + BESS Industrial vs. Red MT/BT `0.157–0.190 USD/kWh`)

$$T_{\text{payback}} = \frac{\text{CAPEX}}{\text{Flujo de Caja Neto Anual Después de Impuestos}}$$

1. **Payback Crudo (`36.25%` tasa = `15%` laboral + `25%` IR):** **`4.8 años`**.
2. **Payback Acelerado (`v5.2 + M0`: `0% IVA`, `0% arancel` COMEX, `0% ISD` perm. `C2732`/AMI `9028.30`/Carril B):** **`3.2 años`** (Hidro `150 MW REIEE v2`: **`7.13–7.39 años`**).

---

## 5. Bitácora de Decisiones y Descartes Clave (6 Recientes)

*(Historial completo de 42 decisiones en [`BITACORA_DECISIONES.md`](./BITACORA_DECISIONES.md))*

| Fecha | Alternativa Evaluada | Decisión | Pros | Contras | Justificación Técnica |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 2026-12-21 | **Descartar desc. `2%` pronto pago → BCE `SCI/SPI`** | **Aprobada (sust. `2%`)** | Cierra fuga `30–57 M/a`; ahorra `~0.40/m` banco | Sin rebaja en kWh | `Art. 60`: `0.00 USD` comisión externa; `~0.91/m` AMI. |
| 2026-12-21 | **Retorno `5%/4%` (`0%` comb.) + `50/50` + 5 cand. `CNEL`** | **Supersedida parc. 2026-12-23** | Sin lucro diésel; escala `8%` bajando tarifas | MT `0.082`; AMI `1.00–1.15` tr. | `INF-DTRET-2025-087`; `1788-24-EP/25`; `RF-Mesh/PLC`. |
| 2026-12-23 | **Hallazgo #1: `1C-Híbrida` + fin Dignidad + Colchón M1** | **Aprobada (sust. 2026-12-21)** | Sin doble conteo `VNR`; blinda caja (`555 M/a`) | `+1.35/m` `150 kWh`; Q1→MIES | `5/4/3%→8%`, `0.102 BT/0.082 MT`, Colchón `600–750 M`. |
| 2026-12-23 | **4 Escalones + H#2 (Camar. `0.157`) + H#3 (`AV2<BT`)** | **Supersedida parc. 2026-12-23** | `P1=841.5`; sin subsidio camar./CIADI | Alcaldes `30–50%` mora | `P1–P3`/Gral; `Agua→P2-2`, `Riego P1`, `P2-1` sin `P5/P6`. |
| 2026-12-23 | **`Valle A–D` (`0%` subs.) + Agua *Clawback* + `N3-B`** | **Aprobada (sust. 2026-12-20)** | Cables `100%`; `+187k/a` ahorro agua; sin ctrl. prec. | VE `40.80/m`; Los Ríos plano | A:`N1/N2`→Agua `0.060`→`N3-B`; B:`P2-1`; C:VE `0.090`; D:DA. |
| 2026-12-23 | **`Pico Dinámico Day-Ahead 15:00` no residencial** | **Aprobada (amplía TOU 2026-12-08)** | Señal real `0.16–0.42`; detona tanques/BESS | Exige AMI/`retrofit` `MT/AT` | Excl. `RPIS`, vital `N1/N2`, escuelas diurnas, res. `<=350`. |

---

## 6. Índice Profundo

- **Bitácora (42):** [`BITACORA_DECISIONES.md`](./BITACORA_DECISIONES.md) | **Histórico:** [`historico/`](./historico/)
- **Mem (Tarifas):** [`Memoria_Tecnica_Economica.md`](./Memoria_Tecnica_Economica.md) | **Comp (Optimización):** [`Memoria_Tecnica_Competitividad_y_Optimizacion.md`](./Memoria_Tecnica_Competitividad_y_Optimizacion.md)
- **Ley:** [`Proyecto_Ley_Subsidios_Electricos_Ecuador.md`](./Proyecto_Ley_Subsidios_Electricos_Ecuador.md) | **Gal:** [`Transitoria_Especial_Galapagos.md`](./Transitoria_Especial_Galapagos.md)
- **Dec4:** [`Decisiones_Correcciones_y_Retos_v4.md`](./Decisiones_Correcciones_y_Retos_v4.md) | **Plan:** [`Plan_Trabajo_Modernizacion_Electrica.md`](./Plan_Trabajo_Modernizacion_Electrica.md) | **Placa 220V:** [`Especificacion_Tecnica_Placa_Induccion_HeavyDuty_220V.md`](./Especificacion_Tecnica_Placa_Induccion_HeavyDuty_220V.md)
- **Expo (no normativa):** [`Exposicion_de_Motivos_y_Considerandos.md`](./Exposicion_de_Motivos_y_Considerandos.md); ensamblar: `python3 .agents/scripts/ensamblar_ley.py`
- **Aud:** [`Auditoria_Politica_y_Optimizacion_Electrica.md`](./Auditoria_Politica_y_Optimizacion_Electrica.md) | **YAML:** [`subsidios_electricos.yaml`](../../config/reformas/subsidios_electricos.yaml) | **Schema:** [`reforma_electrica.schema.json`](../../config/schemas/reforma_electrica.schema.json)
- **M3 (`REIEE v2`):** [`m3_tributacion_y_financiamiento/SUMMARY.md`](./m3_tributacion_y_financiamiento/SUMMARY.md)
