# Análisis de Costos y Tarifa de Buses Urbanos sin Subsidio de Combustible

> Modelo reproducible: [Modelo_Costo_Bus_Urbano.py](file:///home/antigravity/luiferrivas/Reformas-Ecuador/proyectos_ley/subsidios_combustibles/Modelo_Costo_Bus_Urbano.py). Base: modelo tarifario oficial de Quito (Informe SM-DMPPM-168-2020, anexo de estructura de costos). Los salarios, el factor prestacional (1.45), el mantenimiento por km y la vida de batería son **supuestos propios no verificados**. Precios de bus de 2020, sin reemplazo de batería.

## 1. Datos oficiales de Quito usados (bus urbano tipo)

| Parámetro | Valor |
| --- | --- |
| Recorrido | 194 km/día; 63,826 km/año |
| Demanda | 966 pasajeros/día; 306,241 pasajeros/año (~4.8 pasajeros por km) |
| Personal | 2.4 choferes + 2.4 ayudantes por bus |
| Precio bus (USD) | Euro III 122,000; Euro V 143,100; Euro VI 171,720; híbrido 260,182; eléctrico 200,000; gas 155,000 |
| Rendimiento | Euro III 8.1 km/gal; Euro V y VI 9.3; híbrido 12.1 |
| Financiamiento | 60% deuda al 14% anual a 5 años; WACC 13%; vida útil 10 años; salvamento 50% |

## 2. Resultado: el combustible es la parte menor del costo

| Escenario Euro V | Costo anual por bus (USD) | USD por pasajero |
| --- | --- | --- |
| Diésel 1.75 USD/gal (hoy) | 96,228 | 0.314 |
| Diésel 2.60 USD/gal (Año 4) | 102,062 | 0.333 |
| Diésel 3.25 USD/gal (paridad WTI) | 106,523 | 0.348 |

Pasar de 1.75 a 3.25 USD/gal suma solo **~10,300 USD/año por bus (+0.034 USD/pasajero)**. La mano de obra (47,272 USD/año) pesa más del doble que el combustible a paridad (22,305 USD/año).

## 3. Palancas sin subsidio (sobre Euro V a paridad, 106,523 USD/año)

| Palanca | Ahorro anual por bus (USD) | USD por pasajero resultante |
| --- | --- | --- |
| Cobro electrónico: eliminar ayudantes (2.4 a 0) | 20,128 | 0.282 |
| Transición: ayudantes a 1.2 | 10,064 | 0.315 |
| Choferes 2.4 a 2.0 por bus (turnos de 8 h optimizados) | 4,524 | 0.333 |
| Financiamiento leasing/multilateral, WACC 13% a 9% | 4,899 | 0.332 |
| Eco-conducción y telemetría (-7% combustible) | 1,561 | 0.343 |
| **Combinado: sin ayudantes + choferes 2.0 + eco + WACC 9%** | **31,113** | **0.246** |

**Conclusión cruda:** el paquete combinado deja la tarifa técnica (0.246 USD/pasajero) por debajo de la actual de 0.35 USD aun con diésel a paridad WTI. La palanca dominante es laboral (cobradores), no tecnológica.

## 4. Tecnologías alternativas (a paridad diésel)

| Tecnología | Costo anual (USD) | USD por pasajero | Veredicto |
| --- | --- | --- | --- |
| Euro V diésel (base) | 106,523 | 0.348 | Referencia |
| Híbrido (260,182 USD) | 122,634 | 0.400 | Pierde: el capex no se paga |
| Gas (155,000 USD, 1.00 USD/m3) | 107,720 | 0.352 | Empata, pero sin red de gas |
| Eléctrico 200,000 USD | 97,547 | 0.319 | Gana |
| Eléctrico 300,000 USD | 116,262 | 0.380 | Pierde |
| Eléctrico 400,000 USD | 134,976 | 0.441 | Pierde |

El **precio de equilibrio del bus eléctrico es ~248,000 USD** (con 1.0 kWh/km a 0.082 USD/kWh, mantenimiento 0.08 USD/km y sin reemplazo de batería). Por encima de ese precio pierde frente al Euro V diésel. El precio de 200,000 USD del modelo de Quito es de 2020 y debe verificarse. Esto confirma la neutralidad tecnológica: el eléctrico gana solo si el precio real puesto en Ecuador es menor a ~248,000 USD y la batería aguanta la vida útil.

## 5. Recomendaciones (cero subsidios de combustible)

1. **Cobro 100% electrónico y fin del ayudante-cobrador** (palanca de ~20,000 USD/año por bus). Transición en 3 años por atrición y recapacitación a chofer, con indemnización a valor legal pagada por la operadora desde el ahorro (no por el Estado). Es la medida con mayor impacto y mayor riesgo de huelga.
2. **Turnos de 8 h y flota optimizada por contrato por km**: menos choferes por bus y menos buses ociosos.
3. **Carriles preferenciales y prioridad semafórica** (inversión municipal, no combustible): suben velocidad comercial, bajan consumo y reducen buses necesarios.
4. **Arancel 0% e IVA 0% en importación de buses y repuestos de cualquier tecnología** (neutral; ya cubierto para llantas en el Mes 1).
5. **Financiamiento a costo real vía leasing y multilaterales** (WACC 13% a 9%): requiere SPV con flujo de tarifa garantizado en fideicomiso.
6. **Telemetría y eco-conducción obligatorias** en contrato, con bono por consumo.
7. **Estándar mínimo Euro V/VI** en compras nuevas (9.3 km/gal frente a 8.1 de Euro III, -13% de consumo). Requiere diésel de bajo azufre; verificar disponibilidad.
8. **Eléctrico solo con licitación abierta** a precio puesto menor al equilibrio (~248,000 USD) y garantía de batería de 8 años; sin mandato.

## 6. Límites y riesgos del modelo

- Los 4.8 pasajeros por km provienen de Quito; buses de otras ciudades tendrán otra demanda. Hay que recalibrar por ciudad.
- Eliminar ayudantes puede generar desempleo de ~2.4 trabajadores por bus; es el principal foco de huelga y exige plan de transición pactado con sindicatos.
- Los costos laborales y de mantenimiento son supuestos; deben validarse con datos de ANT y de las operadoras.
- No se modeló evasión ni elasticidad de demanda; una alza de tarifa pierde pasajeros.

## 7. Bitácora de Decisiones y Descartes

| Fecha | Decisión | Estado | Justificación |
| --- | --- | --- | --- |
| 2026-12-09 | Prioridad a cobro electrónico, turnos y financiamiento sobre cambio de tecnología | Aprobada | La mano de obra pesa 2.1 veces el combustible a paridad; el ahorro laboral (20,128 USD/año/bus) supera el alza del diésel (10,300 USD/año/bus) |
| 2026-12-09 | Descartar híbrido como política | Descartada | 0.400 USD/pasajero frente a 0.348: el capex no se amortiza |
| 2026-12-09 | Descartar mandato eléctrico; permitir eléctrico solo bajo ~248,000 USD | Aprobada | Equilibrio de precio; coherente con neutralidad tecnológica del Decreto 4 Art. 4.6 |
| 2026-12-09 | Descartar GNC como vía principal | Descartada | Empata en costo pero no existe red de gas |
