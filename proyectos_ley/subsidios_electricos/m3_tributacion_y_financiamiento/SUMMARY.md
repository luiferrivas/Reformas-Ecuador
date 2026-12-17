# SUMMARY — Módulo de Revisión M3: Tributación Municipal, Financiamiento Externo y Estrategia "Impuesto Cero"

> **L1 Cache Contractual, Técnico y Financiero — Sistema de Mesa de Mejoras a Largo Plazo (Olimpo)**  
> *Carpeta de trabajo y revisión técnica previa de la Medida M3 dentro de `reforma_subsidios_electricos`.*

---

## 1. Misión y Estado Operativo Actual

- **Identificador del Módulo:** `reforma_subsidios_electricos_m3`
- **Objetivo Concreto:** Llevar cerca de `0%` los impuestos directos e indirectos y costos de trámites sobre generación y transmisión eléctrica en Ecuador (`REIEE`: **Carril 1 Reversible `0%` total** vs. **Carril 2 Privado BOO solo Predial auditado**), eliminando los 6 tributos parásitos 2025–2026 (`SCVS 1‰`, `MAATE 1‰`, `FODINFA 0.5%`, `Dividendos 12%`, `Anticipo Utilidades No Distribuidas` y permisos municipales de obra) más `IVA obra civil/EPC (REIDI)`, sin subsidios PGE ni fuga Pilar Dos OCDE.
- **Fase de Desarrollo:** `En revisión — Borrador REIEE listo para aprobación antes de integrar a Ley y YAML`
- **Última Actualización:** `2026-12-16`

---

## 2. Contrato de Interfaces (Simbiosis e Interconexión)

- **Insumos / Dependencias desde otros módulos:**
  - **Blindaje Tributario-Aduanero `v5.2` y `M0` (ya vigentes):** Cubren `0% IVA`, `0% Arancel` y `0% ISD` en equipos CAPEX, BESS, mantenimiento OEM, `CIIU C2732` y ecosistema AMI.
  - **Medida `M1` (Fideicomiso Mercantil Irrevocable ya vigente):** Reduce WACC en `200–350 bps` con subcuentas estancas y arbitraje contractual (`Art. 190 CRE`).
  - **Medida `M2` (Permisología MAATE y Servidumbres COGEP ya vigente):** Comprime plazos de EsIA (`<= 90d`) y servidumbres sumarias (`10–15d`).
- **Entregables / Salidas hacia la Reforma Eléctrica:**
  - Borrador orgánico de 10 artículos (`REIEE`), soporte tributario para futura concesión privada de transmisión **M4 (BOOT)** y salvaguarda expresa del **`12%` territorial (`45%` provincia / `35%` cantón / `20%` parroquias rurales)** al sustituir el `Art. 56 LOSPEE` en el `Art. 6` del Proyecto de Ley.

---

## 3. Parámetros Técnicos y Tributarios Críticos Propuestos (Pendientes de Congelamiento)

1. **Doble Carril `REIEE` (`Sub-RUC` exclusivo):** **Carril 1 (`BOOT / APP Art. 38 LOSPEE`)** paga `0%` tributos, tasas y trámites hasta reversión al Estado; **Carril 2 (`BOO`)** paga únicamente **Predial auditado** (solo terreno colindante + edificios admin; excluye presas, túneles, turbinas, paneles, BESS y torres; `0%` en obra; tasa `<= 1.0‰`; tope `<= 300–500 USD/MW-año`).
2. **`REIDI` Ecuatoriano (`LORTI 55/56`) y Frontera (`COPCI 125`, `LRET 159`):** `0% IVA` en materiales de obra civil y contratos EPC (co-habilitación + BoM ARCONEL–SRI), `0% FODINFA (0.5%)` y `0%` tasas SENAE (Carril 1), manteniendo blindaje `C2732`.
3. **Financiamiento, Bonos y Dividendos (`LORTI 9.15.1, 13.2, 39.2, 39.2.1`):** `0% ISD` y `0% retención IR` en deuda externa `>= 5a`, **Bonos de Infraestructura Eléctrica `0%` IR** locales/externos (`Lei 12.431/14.801`), `0%` impuesto único `12%` a dividendos y exclusión total del Anticipo sobre Utilidades No Distribuidas (`2025`).
4. **Renta Anti-Pilar Dos y Trámites Cero (`Art. 261.11 CRE`, `COOTAD 550/554/566`, `SCVS 449`, `AM 083-B`):** `0%` en `1.5‰`, Patente, Alcabala/Plusvalía y reversión; `SCVS 0 USD` (Carril 1) o tope `5,000 USD/a` op. (Carril 2); `MAATE 0 USD` (Carril 1) o `<= 10 SBU (4,700 USD)` (Carril 2); supresión licencia urbanística local; instrumento adm. `0 USD` o tarifa notarial plana `<= 1 SBU (470 USD)`; y **`0%` IR (Carril 1) / Depreciación 5a (`1x`, `20%/a`) + pérdidas ilimitadas + exenc. 10a / `15%` (Carril 2)** con **Cláusula `QDMTT` Condicional** anti-fuga OCDE (`>= 810 M USD (750 M EUR)`).

---

## 4. Modelo Financiero e Impacto Cuantitativo (Sin Subsidios)

- **Evidencia Empírica BCE (Cuentas Nacionales 2024):** Apagones causaron **`1,916 M USD` de pérdida directa** (`1.4%` PIB) = **`158.3x`** la caja muerta preoperativa (`12.10 M USD`) de una megahidro `500 MW` y **`566.9x`** la de una hidro `150 MW` (`3.38 M USD`).
- **Carga Efectiva sobre Capital (*Equity*):** Baja del **`43.90%` actual** (`15% PTU + 25% IR + 12% div.`) al **`15.00%` efectivo** (`3%` laboral + `12%` rural `Art. 56 LOSPEE`) sin Pilar Dos, o techo máximo **`27.75%`** bajo `QDMTT 15%`.
- **Caja Muerta Preoperativa Eliminada (`1.5‰` + Parásitos + `REIDI` IVA civil/EPC):** **`3.12 M USD`** (Solar+BESS 100 MW), **`6.88 M USD`** (CCGN 200 MW), **`21.95 M USD`** (Hidro 150 MW) y **`77.35 M USD`** (Megahidro 500 MW), más **`1.69–15.50 M USD`** ahorrados de SCVS en operación.
- **Reducción de `LCOE` (`M3 Ampliado REIEE`):** **`0.0030` a `0.0104 USD/kWh`** adicional (`0.025` a `0.050 USD/kWh` integral con `v5.2 + M0 + M1`).
- **Doble Métrica de Payback Riguroso (Hidro 150 MW, `300 M USD`, PPA `0.065 USD/kWh`, OPEX+Seg.+WC `0.012 USD/kWh`):**
  - *Payback Crudo (Ecuador 2026 actual, CAPEX inflado `345.2 M USD`):* **`11.15–12.06` años operativos** (`15.1–16.1` años desde inicio de obra) -> **NO BANCABLE**.
  - *Payback Acelerado (REIEE Carril 2 / Carril 1):* **`7.88` años** (Carril 2 BOO) y **`7.85` años** (Carril 1 BOOT) desde COD (`11.85–11.88` años desde inicio de obra) -> **ALTAMENTE BANCABLE**.

---

## 5. Bitácora de Decisiones y Descartes Clave

| Alternativa Evaluada | Fecha | Decisión | Pros Identificados | Contras y Trade-offs | Justificación Técnica Exacta del Descarte o Propuesta |
| :--- | :---: | :--- | :--- | :--- | :--- |
| **Exonerar por vía administrativa invocando `Art. 38 LOSPEE` sin reformar leyes** | 2026-12-15 | **Descartada** | Evitaba trámite legislativo | Ilegal bajo reserva de ley (`Art. 301 CRE`, `Art. 4 CT`, `CC 101-20-IN/23`); glosas seguras | Exige reforma orgánica expresa (`Art. 135 CRE`) en LORTI, LRET, COOTAD, COPCI y Ley de Compañías. |
| **IR `0%` permanente incondicional para grandes multinacionales** | 2026-12-15 | **Descartada** | Baja nominal aparente | Detona *Top-Up Tax* **Pilar Dos (`15%`)** en grupos `>= 810 M USD (750 M EUR)`, regalando tributos al extranjero | Sustituida por `0%` IR / dep. acelerada 5a con **Cláusula `QDMTT` Condicional Anti-Fuga**. |
| **Suprimir tasas municipales directamente o copiar doble deducción `150%` / *Direct Pay*** | 2026-12-16 | **Descartada** | Aparentaba mayor exención directa | Tasas violan `Art. 264.5 CRE`; deducción `150%` abre elusión; *Direct Pay* viola `Mandamiento 7` | Sustituida por supresión de licencia urbanística (`Art. 261.11 CRE`), `Art. 566 COOTAD`, `REIDI` y dep. `1x` (5a). |
| **Borrador Integral `REIEE` Doble Carril (Comparativa Regional + 10 Artículos Orgánicos)** | 2026-12-16 | **En revisión del usuario** | Elimina hasta `77.35 M USD` de caja muerta; integra `REIDI`, Bonos `0%`, `D.L. 1058`, `Ley 60/90` y Predial auditado | Exige aprobación del usuario e iniciativa Ejecutiva (`Art. 135 CRE`) antes de integrar a Ley/YAML | Listo en `Borrador_Regimen_Tributario_Cero_Electrico.md` para revisión y decisión final. |

---

## 6. Índice de Documentación de la Carpeta

- **Borrador Integral `REIEE` (`0%` Tributos, Comparativa Regional y 10 Artículos):** [Borrador_Regimen_Tributario_Cero_Electrico.md](file:///home/antigravity/luiferrivas/Reformas-Ecuador/proyectos_ley/subsidios_electricos/m3_tributacion_y_financiamiento/Borrador_Regimen_Tributario_Cero_Electrico.md)
- **Comparativa Internacional (`1.5‰`, Canon Perú, Colombia, Chile, Brasil, Paraguay) y Pilares M3:** [M3_Comparativa_Internacional_y_Propuesta_Tributaria.md](file:///home/antigravity/luiferrivas/Reformas-Ecuador/proyectos_ley/subsidios_electricos/m3_tributacion_y_financiamiento/M3_Comparativa_Internacional_y_Propuesta_Tributaria.md)
- **Auditoría Legal "Activos Estratégicos del Estado", Pilar Dos OCDE y OMC:** [Analisis_Impuesto_Cero_Activos_Estrategicos_Estado.md](file:///home/antigravity/luiferrivas/Reformas-Ecuador/proyectos_ley/subsidios_electricos/m3_tributacion_y_financiamiento/Analisis_Impuesto_Cero_Activos_Estrategicos_Estado.md)
