# FÓRMULAS DE ESTABILIZACIÓN POR COMBUSTIBLE (SIN SUBSIDIOS CRUZADOS)

> **Sistema de Mesa de Mejoras a Largo Plazo (Olimpo) — Proyecto Reformas Ecuador**  
> **Facultad Jurídica:** Potestad privativa del Presidente de la República vía Decreto Ejecutivo (Art. 147 CRE; Art. 72 Ley de Hidrocarburos — **sin trámite en la Asamblea Nacional**).  
> **Doctrina Rectora:** Cero subsidios directos, **cero subsidios cruzados entre combustibles**, ganancia mínima operativa (`+5%`) para autofinanciamiento de EP Petroecuador y suavizado de la volatilidad internacional WTI para proteger la estabilidad económica.  
> **Fecha de Versión Canónica:** `2026-12-07`

---

## 1. Propósito Económico y Principio de Cero Subsidios Cruzados

El objetivo de estas fórmulas **no es convertir a los combustibles en una fuente recaudatoria desproporcionada**, sino cumplir tres condiciones simultáneas:
1. **Estabilidad macroeconómica y predictibilidad:** Evitar que la volatilidad mensual del crudo WTI (`8.5%`–`9.5%` mensual en productos terminados) se traslade en sobresaltos bruscos al consumidor y al transporte.
2. **Rentabilidad mínima operativa (`+5%`) y subsidio fiscal cero (`0.00 USD`):** Garantizar que cada derivado cubra el 100% de su costo real de importación WTI / Costa del Golfo (referencia comparativa `Brent +3.50 a +4.50 USD/bbl`) más logística y un margen mínimo del `5%` para absorber desfases sin recurrir jamás al Presupuesto General del Estado (PGE).
3. **Separación estricta por combustible (Cero Subsidios Cruzados):** Gasolinas (Extra/Ecopaís), Diésel Automotriz y Gas Licuado de Petróleo (GLP — desde el Día 1 en granel/industrial y al alcanzar paridad en cilindro de 15 kg) se calculan y estabilizan **por separado**, cada uno con su **propia subcuenta fiduciaria** dentro de la Cuenta Fiduciaria de Estabilización de Combustibles (CFEC) en el Banco Central del Ecuador (BCE). Está prohibido usar excedentes de un combustible para subsidiar el déficit de otro.
   - **Regla específica del GLP (Estacionalidad Mont Belvieu):** Para el GLP (referencia Mont Belvieu / WTI), la rentabilidad objetivo para EP Petroecuador se fija entre **`+5%` y `+10%`** sobre paridad real, con **tope máximo de subida del `+10%` anual** y **bajada lenta del `-3%`** (con regla *clawback* en $\text{CFEC}_{\text{GLP}}$). Así, el excedente acumulado en el verano boreal (abril–agosto, cuando baja el propano) financia automáticamente el pico invernal (noviembre–febrero) sin volver a crear subsidios ni sobresaltos en los hogares.

---

## 2. Diagnóstico del Defecto Estructural del Esquema Actual (Decreto 308)

La banda asimétrica tradicional (`+5%` techo mensual al alza / `-10%` piso mensual a la baja) padece un **sesgo matemático perdedor**: cuando el petróleo cae, el precio en surtidor baja el doble de rápido de lo que puede subir cuando el petróleo rebota. Como resultado, incluso aplicando un margen objetivo del `+5%`, el esquema actual destruye más de la mitad de la ganancia en años normales y entra en déficit entre el **58% y el 61% de los años alcistas**.

---

## 3. Fórmula Mejorada por Combustible (Banda Suavizada Prudencial `+5% / -3%` + *Clawback*)

Para cada combustible independiente $i \in \{\text{Gasolinas Extra/Ecopaís},\ \text{Diésel Automotriz}\}$ (una vez alcanzada su convergencia a paridad internacional WTI):

### 3.1. Precio Objetivo con Ganancia Mínima (`+5%`)

$$P_{\text{obj}, i}(t) = P_{\text{paridad WTI}, i}(t-1) \times (1 + 0.05)$$

donde $P_{\text{paridad WTI}, i}(t-1)$ es el precio promedio real de paridad de importación WTI / Costa del Golfo del mes anterior más costos eficientes de flete, terminal y comercialización del combustible $i$.

### 3.2. Regla de Suavizado Prudencial (`+5%` Subida / `-3%` Bajada) y Arrastre de Saldo (*Clawback*)

Sea $B_i(t-1)$ el saldo acumulado en la **Subcuenta $\text{CFEC}_i$** del combustible $i$ al cierre del mes anterior. El piso de reducción mensual $\delta_i(t)$ se determina automáticamente según la salud de la subcuenta:

$$\delta_i(t) = \begin{cases} 0.03 & \text{si } B_i(t-1) \ge 0 \\ 0.00 & \text{si } B_i(t-1) < 0 \end{cases}$$

El precio de venta al público en surtidor del mes $t$ queda acotado suavemente por:

$$P_{\text{venta}, i}(t) = \min\!\Big( P_{\text{venta}, i}(t-1) \times (1 + 0.05),\ \max\!\big( P_{\text{venta}, i}(t-1) \times (1 - \delta_i(t)),\ P_{\text{obj}, i}(t) \big) \Big)$$

### 3.3. Regla de Cierre de Riesgo Extremo, Blindaje Fiduciario por Combustible y Excedentes (5 Años)
- **Subcuenta $\text{CFEC}_i$ Estanca y Bloqueada por Combustible:** Al final de cada mes, el diferencial positivo o negativo respecto al costo real de importación de ese combustible se acredita o debita exclusivamente en su propia subcuenta $B_i(t)$ en el BCE. Queda **terminantemente prohibido** transferir fondos entre combustibles (cero subsidios cruzados) o utilizar la subcuenta para financiar gasto corriente del Presupuesto General del Estado.
- **Cláusula de *Clawback* y Techo de Emergencia Acotado (`+8%` Mensual):** Si un choque petrolero empuja $B_i(t) < 0$ (incluyendo un choque violento en el Año 1 antes de acumular reservas), el precio en surtidor no se reduce ($\delta_i = 0\%$) cuando el WTI empiece a caer hasta que la subcuenta $B_i$ recupere el equilibrio (`0.00 USD`). Si el déficit acumulado supera el umbral prudencial de liquidez operativa (`2%` de la facturación anual del combustible $i$), el tope mensual al alza pasa temporalmente de `+5%` a un **techo de emergencia acotado del `+8%` mensual** (evitando la narrativa política de "alzas sin techo") hasta recuperar el equilibrio, garantizando que el Presupuesto General del Estado aporte estrictamente **0.00 USD**.
- **Regla de Retiro Exclusivo para Inversión (CAPEX) sobre Excedentes de 5 Años:**
  1. **Bloqueo Total en los Primeros 5 Años:** No se autoriza ningún retiro de la subcuenta durante los primeros cinco (5) años de operación, a fin de blindar la estabilidad de precios frente a ciclos petroleros completos.
  2. **Liberación Exclusiva para Inversión a partir del Año 6:** Únicamente podrá retirarse el **excedente que supere la reserva de seguridad acumulada de los últimos 5 años** (con un tope de reserva técnica prudencial equivalente al **`10%` de la facturación anual del combustible** —aprox. `~350 M USD` en gasolina y `~450 M USD` en diésel—, suficiente para absorber hasta dos choques consecutivos tipo 2026 sin inmovilizar capital ocioso excesivo).
  3. **Destino Intangible:** Todo excedente liberado solo podrá destinarse a **inversión de capital productivo o infraestructura energética/vial (CAPEX)**, prohibiéndose expresamente su uso en gasto corriente o subsidios.

### 3.4. Inversión de Alta Liquidez (2 Capas AAA), Blindaje Anti-Saqueo por Ley e Ingreso Fiscal por IVA
Para evitar capital ocioso y blindar el fideicomiso contra intentos de saqueo por gobiernos futuros (experiencia histórica del FEIREP), el **Artículo 8** de [`Proyecto_Ley_Subsidios_Combustibles.md`](file:///home/antigravity/luiferrivas/Reformas-Ecuador/proyectos_ley/subsidios_combustibles/Proyecto_Ley_Subsidios_Combustibles.md) eleva la intangibilidad de la CFEC a **rango de Ley Orgánica**:

| Tramo del Fideicomiso CFEC | Horizonte | Instrumento Financiero Permitido | Liquidez / Rendimiento |
| :--- | :--- | :--- | :--- |
| **Capa 1 — Liquidez Inmediata** (`0%` a `3%` facturación anual) | 0 a 12 meses | *U.S. T-Bills* (30–90 días) y depósitos *overnight* AAA | Disponible en 24–48 horas (~4.0%–4.5% anual en USD) |
| **Capa 2 — Reserva de Mediano Plazo** (`3%` a `10%` facturación anual / saldo > 2 años) | 1 a 5 años | *U.S. Treasuries* (6–24 meses) y bonos supranacionales líquidos AAA (BID / Banco Mundial) en custodia externa | Alta liquidez secundaria (T+2 días), cero dinero ocioso |

- **Prohibición Absoluta de Deuda Interna (Anti-Saqueo):** Prohibido invertir un solo centavo en bonos del Estado ecuatoriano, papeles del MEF o préstamos a banca pública (tipificado como peculado).
- **Transparencia Pública (Dashboard Diario BCE + Veeduría Universitaria):** Publicación diaria abierta de saldos por combustible, rendimiento financiero (~4% en USD) y cálculo del alza evitada en surtidor ante picos WTI, desarmando narrativas opositoras.
- **Ingreso Directo al Estado por IVA (Sin Tocar la CFEC):** Al prohibirse el crédito tributario de IVA en combustibles (Art. 2 de la Ley Urgente), el Tesoro Nacional recauda directamente el **15% de IVA** sobre las ventas a paridad WTI `+5%` (`~1,315 M USD/año` brutos al converger gasolinas + diésel), quedando 100% en Ecuador para salud, seguridad y vialidad.

---

## 4. Validación Empírica por Combustible (Simulación Monte Carlo — 2,000 Ciclos)

Modelado en Python con volatilidad mensual real observada en productos refinados Costa del Golfo (**Gasolina: `8.5%/mes`**; **Diésel: `9.5%/mes`** por mayor volatilidad del *crack spread* de destilados) y rezago real de 1 mes en surtidor, fijando ganancia objetivo de **`+5%`**:

### 4.1. Gasolinas Extra y Ecopaís (Subcuenta $\text{CFEC}_{\text{Gasolina}}$)

| Variante de Fórmula (+5% Ganancia Objetivo) | Año Normal — Margen Neto Medio | Año Normal — Prob. Déficit (1 año) | Rally Alcista (+30% WTI) — Año 1 | Ciclo 3 Años con Rally Año 1 (con *Clawback*) |
| :--- | :--- | :--- | :--- | :--- |
| **Fórmula Actual D.308 (`+5%` / `-10%`)** | +2.62% | 25.8% | -2.48% (57.7% déficit) | Pérdida estructural acumulada |
| **Suavizada Simétrica (`+5%` / `-5%`)** | +4.62% | 21.7% | -1.45% (52.5% déficit) | +3.15% (17.8% déficit) |
| **Media Móvil Exponencial (`α = 0.5`)** | +5.01% | 14.8% | +0.87% (44.5% déficit) | Sin tope rígido ante saltos |
| **Suavizada Prudencial (`+5%` / `-3%`) + *Clawback*** | **+6.88%** | **18.1%** | **-0.27%** *(recuperable)* | **+5.40%** *(subsidio estatal 0.00 USD)* |

### 4.2. Diésel Automotriz (Subcuenta $\text{CFEC}_{\text{Diésel}}$, Post-Convergencia WTI)

| Variante de Fórmula (+5% Ganancia Objetivo) | Año Normal — Margen Neto Medio | Año Normal — Prob. Déficit (1 año) | Rally Alcista (+30% WTI) — Año 1 | Ciclo 3 Años con Rally Año 1 (con *Clawback*) |
| :--- | :--- | :--- | :--- | :--- |
| **Fórmula Actual D.308 (`+5%` / `-10%`)** | +2.03% | 31.5% | -3.43% (60.8% déficit) | Pérdida estructural acumulada |
| **Suavizada Simétrica (`+5%` / `-5%`)** | +4.55% | 25.6% | -2.07% (55.1% déficit) | +2.87% (22.9% déficit) |
| **Media Móvil Exponencial (`α = 0.5`)** | +5.03% | 17.7% | +0.88% (45.2% déficit) | Sin tope rígido ante saltos |
| **Suavizada Prudencial (`+5%` / `-3%`) + *Clawback*** | **+7.12%** | **22.2%** | **-0.59%** *(recuperable)* | **+5.52%** *(subsidio estatal 0.00 USD)* |

*(Interpretación de realismo estricto: Ninguna banda con tope de `+5%/mes` puede garantizar 0% de riesgo dentro de un único año calendario si el petróleo salta `+30%` de golpe; sin embargo, al combinar **`+5% / -3%` + `+5%` margen + regla *clawback***, el desfase temporal se absorbe en su propia subcuenta y se recupera automáticamente en los meses siguientes, manteniendo la rentabilidad de ciclo en ~`+5.4%`–`+5.5%` y la volatilidad suavizada para la economía).*

---

## 5. Por Qué Debe Bajar Despacio (`-3%`) y Backtest Histórico Real EIA (2016–2026)

### 5.1. Fundamento Económico de la Bajada Lenta (`-3%` Mensual)
1. **Corrige la trampa asimétrica del choque petrolero:** El crudo WTI suele subir en saltos violentos (+30% a +65% en 60–90 días por guerras o recortes OPEP). Con techo de `+5%/mes`, Petroecuador absorbe temporalmente la brecha para evitar inflación brusca. Si al caer el crudo se baja a `-10%/mes`, la empresa **asume la pérdida en la subida pero devuelve el ahorro demasiado rápido en la bajada**. Bajar a `-3%/mes` permite recuperar exactamente el desfase del pico anterior.
2. **Elimina el "efecto serrucho" en fletes e inflación:** En la economía real, cuando el combustible baja por 2 meses los precios de alimentos y fletes rara vez bajan, pero sí suben cada vez que el combustible vuelve a rebotar. Bajar despacio (`-3%`) da estabilidad real a las cadenas productivas.
3. **Aporta `+2.3` puntos extra de solvencia sin tocar el tope de subida:** En los últimos 10 años reales, cambiar el piso de `-10%` a `-3%` elevó el margen neto real de `+4.17%` a **`+6.49%`** manteniendo exactamente el mismo tope de `+5%` al alza.

### 5.2. Simulación Histórica Año por Año (Precios Reales Mensuales EIA WTI 2016–2026)
Backtest en Python sobre la serie oficial mensual **EIA Cushing, OK WTI Spot FOB** (`2016–2025` completos + `2026*` Ene–Oct), convirtiendo a paridad puesta en terminal Ecuador (`WTI/42 + 0.95 USD/gal` de refinación, flete y distribución) con rezago real de 1 mes en surtidor:

| Año | WTI Promedio (USD/bbl) | Fórmula Actual D.308 (`+5% / -10%`, Gan. `5%`) | Propuesta (`+5% / -3%`, Gan. `5.0%`) | Propuesta (`+5% / -3%`, Gan. `7.5%`) | Propuesta (`+5% / -3%`, Gan. `10.0%`) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **2016** | 43.14 | +1.76% | +3.67% | +6.13% | +8.60% |
| **2017** | 50.88 | +4.19% | +4.49% | +6.98% | +9.47% |
| **2018** | 64.94 | +5.85% | +6.49% | +9.03% | +11.57% |
| **2019** | 56.98 | +4.01% | +6.77% | +9.31% | +11.85% |
| **2020 (COVID)** | 39.23 | +8.04% | +15.61% | +18.36% | +21.12% |
| **2021 (Rebote)** | 67.99 | +1.43% | +1.54% | +3.96% | +6.38% |
| **2022 (Ucrania)** | 94.79 | +1.33% | +7.00% | +9.55% | +12.09% |
| **2023** | 77.64 | +5.13% | +8.11% | +10.68% | +13.26% |
| **2024** | 76.55 | +5.13% | +6.20% | +8.73% | +11.26% |
| **2025** | 65.46 | +5.92% | +6.25% | +8.78% | +11.30% |
| **Promedio 10 Años (2016–2025)** | **63.76** | **+4.17%** | **+6.49%** | **+9.02%** | **+11.56%** |
| **2026* (Ene–Oct, salto +67% WTI)** | **86.69** | **-4.89%** | **-4.84%** *(cubierto por CFEC)* | **-2.57%** *(cubierto por CFEC)* | **-0.31%** *(casi equilibrio puro)* |

**Lectura Comparativa de Ganancia (`5.0%` vs. `7.5%` vs. `10.0%`):**
- **`5.0%` (`+5% / -3%`):** Logró **10 de 10 años positivos** en `2016–2025` (`+6.49%` real promedio; incluso en el choque de Ucrania 2022 cerró en `+7.00%` frente al `+1.33%` del D.308). Ante el salto extremo de 2026 (`$60 → $102`), la subcuenta CFEC acumulada cubre el `-4.84%` con holgura sin aportes del Estado. Es el punto óptimo si la prioridad es **ganar el mínimo y mantener el precio más bajo posible**.
- **`7.5%` (`+5% / -3%`):** Rinde `+9.02%` promedio en 10 años y reduce a la mitad el impacto de un choque extremo como 2026 (`-2.57%`), ideal si la subcuenta CFEC arranca desde `0.00 USD` en el Año 1.
- **`10.0%` (`+5% / -3%`):** Rinde `+11.56%` promedio y resiste incluso un salto del `+67%` en 3 meses prácticamente sin pérdidas (`-0.31%`), pero encarece más el surtidor (`+0.28 a +0.33 USD/gal` sobre WTI).

---

## 6. Bitácora de Decisiones y Descartes (Mandamiento 6)

| Fecha | Alternativa Evaluada | Decisión | Pros Identificados | Contras y Trade-offs | Justificación Técnica Exacta |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 2026-12-07 | **Subsidiar GLP o Buses con un Margen del 10% en Gasolinas y Diésel (Subsidio Cruzado)** | **Descartada** | Permitiría balance fiscal consolidado en superávit más rápido | Distorsiona precios relativos, viola la regla de sinceramiento por combustible y encarece artificialmente la logística para tapar otros rubros | Descartada por doctrina de cero subsidios cruzados: cada combustible debe cubrir su propio costo WTI sin cargar ineficiencias ajenas. |
| 2026-12-07 | **Mantener Banda Asimétrica D.308 (`+5%` subida / `-10%` bajada) con 5% de Margen** | **Descartada** | Simplicidad por ser la fórmula heredada | Baja el doble de rápido de lo que sube; erosiona el margen a `+2.0%`–`+2.6%` en años normales y falla en `58%`–`61%` de rallies alcistas | Descartada por sesgo matemático estructural perdedor demostrado en simulación Monte Carlo. |
| 2026-12-07 | **Banda Suavizada Prudencial por Combustible (`+5%` subida / `-3%` bajada) + Ganancia Mínima `+5%` + Subcuentas CFEC Separadas con *Clawback*** | **Aprobada** | Suaviza volatilidad WTI para estabilidad económica; logra `+5.4%`–`+5.5%` neto en ciclos de 3 años incluso con rallies de `+30%`; cero subsidio cruzado y cero aporte del PGE | En un año aislado de rally violento puede presentar saldo negativo transitorio en su subcuenta CFEC antes de recuperarse por *clawback* | Aprobada como estándar técnico presidencial por combustible (Art. 72 Ley de Hidrocarburos), equilibrando estabilidad económica y autosuficiencia financiera. |
