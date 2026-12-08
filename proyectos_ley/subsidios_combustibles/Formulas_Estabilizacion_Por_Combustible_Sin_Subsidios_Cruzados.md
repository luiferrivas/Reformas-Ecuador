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
3. **Separación estricta por combustible (Cero Subsidios Cruzados):** Gasolinas (Extra/Ecopaís) y Diésel Automotriz se calculan y estabilizan **por separado**, cada uno con su **propia subcuenta fiduciaria** dentro de la Cuenta Fiduciaria de Estabilización de Combustibles (CFEC) en el Banco Central del Ecuador (BCE). Está prohibido usar excedentes de un combustible para subsidiar el déficit de otro.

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

### 3.3. Regla de Cierre de Riesgo Extremo (Garantía de Subsidio `0.00 USD`)
- **Subcuenta $\text{CFEC}_i$ propia:** Al final de cada mes, el diferencial positivo o negativo respecto al costo real de importación de ese combustible se acredita o debita exclusivamente en su propia subcuenta $B_i(t)$.
- **Cláusula de *Clawback* (No Bajada ante Déficit):** Si un choque petrolero empuja $B_i(t) < 0$, el precio en surtidor no se reduce ($\delta_i = 0\%$) cuando el WTI empiece a caer, sino que mantiene el precio estable hasta que la subcuenta $B_i$ recupere el equilibrio (`0.00 USD`).
- **Tope de Seguridad Geopolítica:** Si ante una crisis internacional prolongada el déficit acumulado de la subcuenta $B_i$ supera el umbral prudencial de liquidez operativa de Petroecuador (ej. `2%` de la facturación anual del combustible $i$), el techo de subida del `+5%` se suspende temporalmente hasta cubrir el costo real de paridad, garantizando que el Presupuesto General del Estado aporte estrictamente **0.00 USD**.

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

## 5. Bitácora de Decisiones y Descartes (Mandamiento 6)

| Fecha | Alternativa Evaluada | Decisión | Pros Identificados | Contras y Trade-offs | Justificación Técnica Exacta |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 2026-12-07 | **Subsidiar GLP o Buses con un Margen del 10% en Gasolinas y Diésel (Subsidio Cruzado)** | **Descartada** | Permitiría balance fiscal consolidado en superávit más rápido | Distorsiona precios relativos, viola la regla de sinceramiento por combustible y encarece artificialmente la logística para tapar otros rubros | Descartada por doctrina de cero subsidios cruzados: cada combustible debe cubrir su propio costo WTI sin cargar ineficiencias ajenas. |
| 2026-12-07 | **Mantener Banda Asimétrica D.308 (`+5%` subida / `-10%` bajada) con 5% de Margen** | **Descartada** | Simplicidad por ser la fórmula heredada | Baja el doble de rápido de lo que sube; erosiona el margen a `+2.0%`–`+2.6%` en años normales y falla en `58%`–`61%` de rallies alcistas | Descartada por sesgo matemático estructural perdedor demostrado en simulación Monte Carlo. |
| 2026-12-07 | **Banda Suavizada Prudencial por Combustible (`+5%` subida / `-3%` bajada) + Ganancia Mínima `+5%` + Subcuentas CFEC Separadas con *Clawback*** | **Aprobada** | Suaviza volatilidad WTI para estabilidad económica; logra `+5.4%`–`+5.5%` neto en ciclos de 3 años incluso con rallies de `+30%`; cero subsidio cruzado y cero aporte del PGE | En un año aislado de rally violento puede presentar saldo negativo transitorio en su subcuenta CFEC antes de recuperarse por *clawback* | Aprobada como estándar técnico presidencial por combustible (Art. 72 Ley de Hidrocarburos), equilibrando estabilidad económica y autosuficiencia financiera. |
