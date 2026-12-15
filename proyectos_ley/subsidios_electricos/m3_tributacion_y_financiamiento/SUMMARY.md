# SUMMARY — Módulo de Revisión M3: Tributación Municipal, Financiamiento Externo y Estrategia "Impuesto Cero"

> **L1 Cache Contractual, Técnico y Financiero — Sistema de Mesa de Mejoras a Largo Plazo (Olimpo)**  
> *Carpeta de trabajo y revisión técnica previa de la Medida M3 dentro de `reforma_subsidios_electricos`.*

---

## 1. Misión y Estado Operativo Actual

- **Identificador del Módulo:** `reforma_subsidios_electricos_m3`
- **Objetivo Concreto:** Eliminar las fricciones tributarias sobre la deuda externa de largo plazo (`25%` retención IR + `5%` ISD), los impuestos patrimoniales/municipales confiscatorios durante la construcción y operación (`1.5 por mil` sin techo, sobreavalúo predial y fuga de patente a ciudades administrativas lejanas), y evaluar mecanismos jurídicos óptimos para llevar a cero la carga fiscal sobre infraestructura eléctrica estratégica sin violar la Constitución ni regalar recaudación vía Pilar Dos de la OCDE.
- **Fase de Desarrollo:** `En revisión — Borrador técnico-legal para decisión del usuario antes de incorporar a Proyecto de Ley y YAML`
- **Última Actualización:** `2026-12-15`

---

## 2. Contrato de Interfaces (Simbiosis e Interconexión)

- **Insumos / Dependencias desde otros módulos:**
  - **Blindaje Tributario-Aduanero `v5.2` y `M0` (ya vigentes en Proyecto de Ley):** Cubren `0% IVA`, `0% Arancel` y `0% ISD` en CAPEX de generación, transmisión, BESS, mantenimiento mayor OEM, `CIIU C2732` y ecosistema AMI.
  - **Medida `M1` (Fideicomiso Mercantil Irrevocable ya vigente):** Reduce WACC en `200–350 bps` aislando caja de distribuidoras y habilitando arbitraje contractual (`Art. 190 CRE`).
  - **Medida `M2` (Permisología MAATE y Servidumbres COGEP ya vigente):** Comprime plazos de permisos ambientales y servidumbres; se articula con exención de alcabala/plusvalía en ocupación predial eléctrica.
- **Entregables / Salidas hacia la Reforma Eléctrica:**
  - Insumo normativo para incorporar **M3** (Pilar 1 deuda externa `>= 5a`, Pilar 2 `0%` o techo `1.5 por mil`, Pilar 3 justicia territorial Patente/Predial/Alcabala + salvaguarda expresa `Art. 56 LOSPEE`) y soporte tributario para futura concesión privada de transmisión **M4 (BOOT)**.
  - **Alerta crítica para sincronización Zero Drift:** Exige preservar expresamente los incisos de reparto territorial del **`12%` de utilidades privadas (`45%` provincia / `35%` cantón / `20%` parroquias rurales)** al sustituir el `Art. 56 LOSPEE` en el `Art. 6` del Proyecto de Ley.

---

## 3. Parámetros Técnicos y Tributarios Críticos Propuestos (Pendientes de Congelamiento)

1. **Financiamiento Externo de Largo Plazo (`Pilar 1` — `Art. 159 num. 3 LRET` + `Art. 13 num. 2 LORTI`):** `0% ISD` y `0% retención en la fuente de IR` (con `100%` deducibilidad) para créditos externos, fondos de deuda de infraestructura regulados y bonos verdes `>= 5 años` registrados en BCE (cero paraísos fiscales, cero partes relacionadas, tope tasa referencial BCE).
2. **Impuesto del `1.5 por mil` (`Pilar 2` — `COOTAD Arts. 553–554`):** Dos opciones en revisión: **Opción A (`0%` en `Art. 554 lit. g` equiparando nuevos activos eléctricos estratégicos/concesiones a CELEC EP)** vs. **Opción B (`0%` en 36m/60m de obra + deducción de deuda `>= 5a` y techo anual de `50,000–100,000 USD` en operación)**.
3. **Justicia Territorial Real (`Pilar 3` — `COOTAD Arts. 504, 509, 517, 520, 534, 548, 555, 558` + `LOSPEE Art. 56`):** Patente municipal (`techo 25,000 USD/año`) con `0%` en obra y asignación **`100%` por ubicación física** (`0%` a Quito/Guayaquil si solo hay oficinas); exclusión de presas, túneles, turbinas, paneles, BESS y torres del Impuesto Predial; `0%` en alcabala/plusvalía de servidumbres y reversión al Estado; y preservación del `12%` de utilidades reales en el área de influencia directa (`45%/35%/20%`).
4. **Renta Corporativa Anti-Pilar Dos (`En evaluación`):** Mantener depreciación real acelerada (5 años, 1x sin doble deducción fraudulenta) + arrastre íntegro de pérdidas y evaluar piso mínimo doméstico `15%` (`GloBE`) en vez de `0%` permanente para no regalar impuestos a tesoros extranjeros en multinacionales `>= 810 M USD (750 M EUR)`.

---

## 4. Modelo Financiero e Impacto Cuantitativo (Sin Subsidios)

- **Costo Fiscal Actual para Municipios (`GADs`):** **0 USD** de pérdida sobre presupuestos vigentes, al aplicarse a inversiones eléctricas nuevas, activos en construcción y concesiones reversibles al Estado (`Art. 38 LOSPEE`).
- **Ahorro Directo en Caja Muerta durante Construcción (`0 USD` de ingresos):** Elimina **`0.10 M USD`** (Solar+BESS 100 MW), **`0.39 M USD`** (Termo CCGN 200 MW), **`1.04 M USD`** (Hidro 150 MW) y **`3.90 M USD`** (Megahidro 500 MW) solo de `1.5 por mil` previo a operación comercial.
- **Reducción Nivelada de `LCOE` solo por `M3` (`1.5 por mil` + *Gross-Up* `25%` IR + Predial abusivo):** **`0.0023` a `0.0084 USD/kWh`** (`~0.0051 USD/kWh` en megahidroeléctrica; `~0.0084 USD/kWh` en solar+BESS).
- **Reducción Acumulada Combinada (`v5.2 + M0 + M1 + M3` + Renta Óptima):** **`0.021` a `0.046 USD/kWh`**, con cero subsidios del Presupuesto General del Estado.
- **Métrica de Payback (`Tesis Macro`):**
  - *Payback Crudo (sin M3):* Penetración bloqueada en proyectos de deuda no bancaria e hidroeléctricas por castigo de *gross-up* (`+250 bps`) y fuga de caja en obra.
  - *Payback Acelerado (con M3):* Libera flujos *DSCR* en años 1–10 para hacer bancables proyectos `>= 100 M USD` ante banca multilateral, fondos de infraestructura y bonos verdes sin aval soberano.

---

## 5. Bitácora de Decisiones y Descartes Clave

| Alternativa Evaluada | Fecha | Decisión | Pros Identificados | Contras y Trade-offs | Justificación Técnica Exacta del Descarte o Propuesta |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Carpeta aislada de revisión M3 previa a editar Proyecto de Ley y YAML** | 2026-12-15 | **Aprobada** | Permite auditar comparativa internacional, impacto matemático real y opciones de "impuesto cero" sin introducir cambios no consensuados en textos legales vigentes | Requiere decisión posterior del usuario para pasar a `Proyecto_Ley_Subsidios_Electricos_Ecuador.md` y YAML | Solicitud explícita del usuario de documentar y revisar en carpeta antes de codificar en ley. |
| **Exonerar por vía administrativa invocando `Art. 38 LOSPEE` y `Art. 35 CT` sin reformar leyes** | 2026-12-15 | **Descartada** | Evitaba trámite legislativo | Ilegal bajo reserva de ley (`Art. 301 CRE`, `Art. 4 CT`, `Sentencia 101-20-IN/23 CC`); glosas SRI/GADs seguras | Exige reforma orgánica expresa a LORTI, LRET y COOTAD con iniciativa Ejecutiva (`Art. 135 CRE`). |
| **IR `0%` permanente para grandes multinacionales eléctricas** | 2026-12-15 | **Descartada** | Bajada nominal aparente de IR | Detona impuesto mínimo global **Pilar Dos OCDE (`15%`)** en grupos `>= 810 M USD (750 M EUR)`, transfiriendo recaudación gratis a Europa/Asia sin bajar la tarifa | Sustituida por depreciación acelerada real (5 años, 1x), arrastre de pérdidas y piso óptimo de `15%`. |
| **Incorporar `M3` (Opciones A/B de `1.5‰` + Pilar 1 + Justicia Territorial + Alcabalas/Reversión + Piso IR/Depreciación + salvaguarda `Art. 56 LOSPEE`)** | 2026-12-15 | **En revisión del usuario** | Ahorra `0.0023–0.0084 USD/kWh` en M3 (`0.021–0.046 USD/kWh` integral); elimina quema de caja preoperativa y fuga a ciudades lejanas | Exige consenso político sobre Opción A (`0%`) vs. Opción B (techo anual) del `1.5 por mil` | Listo para revisión y selección de opciones por el usuario. |

---

## 6. Índice de Documentación de la Carpeta

- **Comparativa Internacional (Perú, Chile, Colombia, Brasil, Paraguay vs. Ecuador) y Propuesta M3:** [M3_Comparativa_Internacional_y_Propuesta_Tributaria.md](file:///home/antigravity/luiferrivas/Reformas-Ecuador/proyectos_ley/subsidios_electricos/m3_tributacion_y_financiamiento/M3_Comparativa_Internacional_y_Propuesta_Tributaria.md)
- **Análisis Legal y Fiscal de Vías para Impuesto Cero (Activos Estratégicos del Estado, Pilar Dos OCDE, OMC):** [Analisis_Impuesto_Cero_Activos_Estrategicos_Estado.md](file:///home/antigravity/luiferrivas/Reformas-Ecuador/proyectos_ley/subsidios_electricos/m3_tributacion_y_financiamiento/Analisis_Impuesto_Cero_Activos_Estrategicos_Estado.md)
