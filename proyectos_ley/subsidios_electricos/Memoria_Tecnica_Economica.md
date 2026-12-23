# MEMORIA TÉCNICA, ECONÓMICA Y TARIFARIA

## PROYECTO DE LEY REFORMATORIA A LA LOSPEE: ASIGNACIÓN PRIORITARIA DE ENERGÍA DE MENOR COSTO Y RÉGIMEN ANTE CONTINGENCIAS CLIMÁTICAS

> **Alcance (`SSOT` de No Subsidios y Reforma Tarifaria):** Este documento cubre la eliminación de subsidios, 4 escalones cerrados (`P1`, `P2-1..P2-4`, `P3` y Régimen General `AV2 < AV1 < MT < BT`), balance fiscal/Petroecuador, estiaje (`FCC`), `TOU`/`AMI`/`BCE`, recaudación `FERRE`, simulaciones de 12 casos y auditoría de suficiencia.
> - **Reducción de costos, competitividad regional, `DERMS`/`BESS`, `v5.2`, `M1`, `M2`, 8 optimizaciones y `M3 (REIEE v2)`:** [`Memoria_Tecnica_Competitividad_y_Optimizacion.md`](./Memoria_Tecnica_Competitividad_y_Optimizacion.md).
> - **Galápagos `v5.4 Salida 1` (núcleo eléctrico + normativa secundaria coordinada):** [`Transitoria_Especial_Galapagos.md`](./Transitoria_Especial_Galapagos.md).

---

### 1. INTRODUCCIÓN Y DIAGNÓSTICO ESTRUCTURAL

El sistema eléctrico ecuatoriano ha operado históricamente bajo una paradoja: cuenta con una capacidad hidroeléctrica instalada capaz de abastecer más del 80% de la demanda en épocas de pluviosidad normal a costos marginales sumamente reducidos (1.5 a 3.5 ¢USD/kWh en operación y mantenimiento), pero sucumbe cíclicamente ante los periodos de estiaje (octubre a marzo) debido a la falta de diversificación firme, la obsolescencia del parque térmico de respaldo y un modelo tarifario que acumuló un déficit financiero multimillonario.

El esquema tradicional de subsidios eléctricos en el Ecuador adolecía de tres fallas críticas de diseño:
1. **Regresividad distributiva:** Las tarifas planas o subvencionadas sin topes técnicos reales beneficiaban desproporcionadamente a usuarios de ingresos medios-altos y altos con alto consumo de energía (aires acondicionados intensivos, piscinas temperadas, grandes residencias), desviando recursos del fisco que debían proteger a los quintiles más vulnerables.
2. **Ausencia de incentivos para el ahorro en periodos de crisis:** Al no existir una señal de precio real para los consumos no esenciales, la demanda residencial y comercial no se moderaba durante los estiajes, agravando el déficit de potencia.
3. **Déficit tarifario y degradación de activos:** Al congelarse las tarifas por razones políticas durante las sequías, las empresas públicas (CELEC EP y Distribuidoras) debían asumir los altos costos de importar electricidad (hasta 30-50 ¢USD/kWh desde Colombia) y de quemar diésel/fuel oil, generando una asfixia de liquidez que impedía dar mantenimiento al parque existente.

Esta propuesta legislativa resuelve estructuralmente estos tres problemas mediante una arquitectura técnica basada en:
- Bloques de subsistencia preferenciales con asignación contable de la energía más barata;
- Tarifa a costo real pleno para consumos no preferentes y excedentes;
- Orden de mérito en cascada y factor de ajuste temporal por estiaje con garantía de no déficit;
- Creación de un fondo intangible para reinversión eléctrica con los excedentes recaudados.

---

### 2. DETERMINACIÓN Y MODELADO DE LOS UMBRALES DE CONSUMO

```
+---------------------------------------------------------------------------------------------------+
|                                  ARQUITECTURA DE CONSUMO Y TARIFAS                                |
+------------------------------------+--------------------------------------------------------------+
| CATEGORÍA                          | TRATAMIENTO TARIFARIO                                        |
+------------------------------------+--------------------------------------------------------------+
| Residencial Base (0 a 200 kWh/mes) | Tarifa Más Barata Posible (Asignación prioritaria hidroeléctrica/|
| (Hogares con cocción a gas GLP)    | renovable base a costo eficiente)                            |
+------------------------------------+--------------------------------------------------------------+
| Residencial con Cocina de Inducción| Tarifa Más Barata Posible hasta 250 kWh/mes (Cupón de +50 kWh|
| (0 a 250 kWh/mes acreditado 220V)  | preferente para cocción eléctrica limpia sustituyendo GLP)   |
+------------------------------------+--------------------------------------------------------------+
| Residencial Excedente              | Tarifa a Costo Real Pleno sobre el exceso consumido          |
| (> 200 kWh sin inducción o > 250k) | (+ Recargo Estacional de Sequía de 2 ¢/kWh en estiaje)       |
+------------------------------------+--------------------------------------------------------------+
| Alimentación Popular y Tiendas     | Tarifa Más Barata Posible (Asignación prioritaria)           |
| (0 a 500 kWh/mes)                  |                                                              |
+------------------------------------+--------------------------------------------------------------+
| Alimentación Popular y Tiendas     | Tarifa a Costo Real Pleno sobre el excedente consumido       |
| (> 500 kWh/mes)                    |                                                              |
+------------------------------------+--------------------------------------------------------------+
| Comercial General, Gran Industria, | 100% Tarifa a Costo Real Pleno (Sin subsidio público)        |
| Sector Público, Grandes Usuarios   |                                                              |
+------------------------------------+--------------------------------------------------------------+
```

#### 2.1. Bloque Residencial Familiar: Umbral de 200 kWh/mes Base y 250 kWh/mes con Cocina a Inducción
- **Fundamento Demográfico, Estadístico y Energético:**
  - El consumo promedio real de un hogar ecuatoriano de 4 habitantes que cocina con cilindro de gas GLP se ubica entre **120 y 160 kWh/mes** a nivel nacional, cubriendo iluminación LED, refrigeradora eficiente de 10-12 pies cúbicos (30 a 40 kWh/mes), lavadora, conectividad, TV y hasta 3 ventiladores continuos de 60 W en la Costa o electrodomésticos en la Sierra.
  - Por lo tanto, el umbral base de **200 kWh/mes** protege con holgura absoluta las necesidades vitales del **72% al 75% de las familias ecuatorianas**.
- **El Cupo Estratégico de Cocción Limpia (+50 kWh/mes para Inducción hasta 250 kWh/mes):**
  - Preparar el almuerzo y la cena diaria para 4 personas en una cocina de inducción de alta eficiencia magnética consume entre **40 y 60 kWh/mes** (promedio: ~50 kWh/mes).
  - Al otorgar un umbral ampliado a **250 kWh/mes** exclusivamente a los hogares con cocina de inducción acreditada (circuito bifásico de 220V o telemetría AMI):
    1. Se elimina la penalización eléctrica a quienes apoyan la transición energética.
    2. Se crea un incentivo potente para abandonar el Gas Licuado de Petróleo (GLP) importado subsidiado, ahorrándole a Petroecuador más de **15 a 20 millones de USD anuales por cada 100,000 familias** que migran de gas a inducción.
    3. Se recaudan más de **64.8 millones de USD anuales adicionales** en el sector eléctrico de los hogares que consumen entre 200 y 250 kWh sin tener inducción (pagando costo real pleno sobre ese exceso).
- **Mecánica del Cobro Excedente:**
  - La liquidación se efectúa por tramos marginales, donde el límite $U$ es 200 kWh (o 250 kWh con inducción):
    $$\text{Factura Residencial} = (C_{\text{preferente}} \times \min(\text{Consumo}, U)) + (C_{\text{real}} \times \max(0, \text{Consumo} - U)) + \text{Cargos de Red y Alumbrado}$$

#### 2.2. Bloque de Soberanía Alimentaria y Cadena Popular de Frío: Análisis Técnico (500 kWh vs. 800 kWh)

- **¿Es suficiente 500 kWh/mes para panaderías? Diagnóstico de Carga Electromecánica:**
  A fin de responder con rigor técnico a los requerimientos energéticos reales de la cadena popular de alimentos, se levantó el inventario de consumo de potencia y factor de uso en dos tipologías clave de establecimientos de la economía popular ecuatoriana:

  ```
  +-------------------------------------------------------------------------------------------------------+
  |              CURVA DE CARGA TÍPICA: COMERCIO MINORISTA vs. PANADERÍA CON OBRADOR                     |
  +-------------------------------------------+---------------------+---------------+---------------------+
  | EQUIPO ELECTROMECÁNICO                    | POTENCIA NOMINAL    | USO DIARIO    | CONSUMO ESTIMADO    |
  |                                           | (kW / HP)           | ESTIMADO      | MENSUAL (kWh/mes)   |
  +-------------------------------------------+---------------------+---------------+---------------------+
  | **A. TIENDA DE BARRIO / MICROMERCADO:**                                                               |
  | 1-2 Vitrinas refrigeradas (bebidas/lácteos)| 0.25 kW c/u         | 24 h (ciclos) | 160 - 220 kWh/mes   |
  | Congelador horizontal (helados/carnes)    | 0.20 kW             | 18 h (ciclos) | 90 - 120 kWh/mes    |
  | Iluminación LED, punto de venta y router  | 0.15 kW             | 14 h          | 60 - 80 kWh/mes     |
  | Balanza digital y rebanadora básica       | 0.10 kW             | 4 h           | 12 - 18 kWh/mes     |
  | **TOTAL TIENDA DE ABARROTES / FRUTERÍA**  |                     |               | **322 - 438 kWh/mes**|
  +-------------------------------------------+---------------------+---------------+---------------------+
  | **B. PANADERÍA ARTESANAL CON OBRADOR:**                                                               |
  | Amasadora espiral industrial (1-2 quint.) | 3.0 kW (4 HP)       | 4 h           | 320 - 360 kWh/mes   |
  | Batidora planetaria (pasteles y masas)    | 1.5 kW (2 HP)       | 2.5 h         | 100 - 120 kWh/mes   |
  | Cámara de fermentación controlada / frío  | 1.2 kW              | 8 h           | 240 - 280 kWh/mes   |
  | Vitrina pastelera refrigerada (local)     | 0.35 kW             | 24 h (ciclos) | 180 - 220 kWh/mes   |
  | Rebanadora, iluminación, extracción aire  | 0.40 kW             | 10 h          | 90 - 120 kWh/mes    |
  | *Nota: Horno de cocción opera a GLP ind.* | (Combustible gas)   | -             | -                   |
  | **TOTAL PANADERÍA CON OBRADOR ACTIVO**    |                     |               | **930 - 1,100 kWh** |
  +-------------------------------------------+---------------------+---------------+---------------------+
  ```

- **Veredicto Técnico:**
  1. Para **tiendas de barrio, micromercados y fruterías**, el umbral de **500 kWh/mes es plenamente suficiente**, cubriendo entre el 110% y el 150% de sus requerimientos normales.
  2. Para **panaderías artesanales con obrador electromecánico**, el umbral original de 500 kWh/mes resultaba **insuficiente**, cubriendo únicamente el 45% al 55% de su gasto eléctrico indispensable. Dejar el 50% de su energía a tarifa comercial plena (`0.190 USD/kWh` BT normal; `0.244` estiaje) generaría un sobrecosto mensual de 50 a 80 USD por panadería, forzando un aumento inmediato en el precio del "pan popular de batalla" (de 15 a 20 centavos por unidad).

- **Estructuración en Dos Niveles de Soberanía Alimentaria:**
  En virtud de esta evidencia técnica, la ley adopta una diferenciación categórica:
  - **Nivel 1 (hasta 500 kWh/mes):** Comercio minorista de alimentos (tiendas de víveres, micromercados barriales, fruterías).
  - **Nivel 2 (hasta 800 kWh/mes):** Panaderías artesanales con obrador, carnicerías con cuarto frío y centros comunitarios de acopio lechero rural. Con 800 kWh/mes, una panadería artesanal típica cubre entre el **80% y el 90%** de su requerimiento total a costo de energía barata, blindando el precio de los alimentos básicos de la mesa ecuatoriana contra la inflación.

#### 2.3. Racionalización Constitucional del Subsidio a la Tercera Edad (LOPAM Art. 14) y Discapacidades (LOD Art. 79): Tope Vital de 100 kWh/mes y Filtro <= 2.5 SBU

- **Diagnóstico del Fraude Histórico y Fuga Fiscal:**
  La Ley Orgánica de las Personas Adultas Mayores (LOPAM, Art. 14) y la Ley Orgánica de Discapacidades (LOD, Art. 79) otorgaron históricamente una exoneración del 50% en las planillas eléctricas sin filtro de ingresos ni límite de medidores, generando fugas de **45.00 a 65.00 millones de USD anuales** por propiedades de alto consumo (800 a 2,500 kWh/mes) registradas a nombre de familiares mayores, múltiples medidores por cédula y beneficiarios fallecidos.

- **Estructura Constitucional y Socialmente Justa por Tramos (Blindaje v4.0/v4.1):**
  Para blindar la reforma contra demandas de regresividad (Art. 11.8 CRE) y proteger hogares multigeneracionales sin desfinanciar a las empresas eléctricas, rigen tres reglas estrictas: (a) **50% de descuento marginal sobre los primeros 100 kWh/mes** (sin guillotina ni *cliff* abrupto en 400 kWh); (b) **filtro socioeconómico automático** (`ingresos <= 2.5 SBU` y patrimonio `<= 500 SBU`, **1 solo medidor nacional por cédula**, cruce mensual SRI/IESS/Registro Civil/MSP-CONADIS); y (c) **cero pérdida para empresas eléctricas**, que cobran el 100% de `0.102 USD/kWh` vía **débito automático BCE sobre el presupuesto del MIES el día 5 de cada mes** (o crédito tributario automático SRI).

| Tramo de Consumo Mensual | Tratamiento Tarifario | Valor Estimado y Justificación |
| :--- | :--- | :--- |
| **Tramo 1: 0 a 100 kWh/mes** *(Vital, ingresos <= 2.5 SBU)* | 50% de Descuento Marginal sobre Piso Auditado | **5.10 USD/mes** (`0.051 USD/kWh` usuario; el 50% restante lo compensa MIES/BCE día 5). |
| **Tramo 2: 101 a 200/250 kWh/mes** *(Bloque Familiar)* | Tarifa Preferencial Residencial Ordinaria | **0.102 USD/kWh** (piso 1C-Híbrida: `5%` hidro/renov., `3%` base redes; `0%` combustible; FCC = 0.00 en mes normal). |
| **Tramo 3: Más de 200/250 kWh/mes** *(Excedente)* | Tarifa a Costo Real Pleno BT (con transición 12m en 201–350 kWh) | **0.190 USD/kWh** en normal / **0.244 USD/kWh** en estiaje (+ TOU y FCC; acceso a `Valle C` AMI `0.085–0.102 USD/kWh`). |

- **Mecánica Matemática de Liquidación:**
  Para un adulto mayor con un consumo real, la facturación mensual responde a:

  $$\text{Factura}_{\text{3ra Edad}} = (0.50 \times T_{\text{preferente}} \times \min(C, 100)) + (T_{\text{preferente}} \times \max(0, \min(C, 250) - 100)) + (T_{\text{real}} \times \max(0, C - 250))$$

- **Candados Antifraude Estrictos:**
  1. **Un solo medidor residencial por cédula:** El beneficio aplica de forma exclusiva al predio donde efectivamente resida el adulto mayor.
  2. **Interconexión en tiempo real con Registro Civil:** Depuración mensual automática del padrón para dar de baja de oficio el subsidio ante defunciones.
  3. **Ahorro Fiscal Neto:** Esta medida recupera aproximadamente **45.00 millones de USD anuales**, preservando íntegra la protección al adulto mayor humilde.

---

### 3. ORDEN DE MÉRITO Y DIFERENCIACIÓN REGIONAL DE LA ENERGÍA MÁS BARATA

El despacho eléctrico y la asignación contable-regulatoria en el marco de la presente ley obedecen al principio de menor costo variable de generación (Order of Merit):

```
                        ORDEN DE MÉRITO CONTINENTAL (Costo Nivelado Contable Real LCOE)
Menor Costo                                                                              Mayor Costo
   │                                                                                         │
   ├── [1. Hidroeléctrica Amortizada + Reposición] (Paute-Molino, Daule-Peripa, Agoyán, San Francisco, Mazar) ── 2.45 - 3.8 ¢/kWh (0.0245 barra 1C-Híbrida; hasta 3.8 con reposición mayor)
   │
   ├── [2. Renovables No Convencionales Continentales] (Solar PV, Eólica, Biomasa) ── 4.5 - 6.5 ¢/kWh
   │
   ├── [3. Hidroeléctrica No Amortizada / Riesgo Geológico] (Coca Codo Sinclair, Sopladora, Minas SF, Delsitanisagua) ── 5.5 - 8.5 ¢/kWh
   │
   ├── [4. Térmica a Gas Natural Local] (Termogas Machala, Amistad) ── 7.0 - 9.0 ¢/kWh
   │
   ├── [5. Térmica a Búnker / Fuel Oil No. 6] (Trinitaria, Esmeraldas) ── 11.0 - 15.0 ¢/kWh
   │
   └── [6. Térmica a Diésel e Importación Internacional] (Colombia/Perú en crisis) ── 18.0 - 35.0+ ¢/kWh
```

#### 3.1. Territorio Continental Ecuatoriano: Separación entre Hidroelectricidad Amortizada y Centrales en Amortización (Caso Coca Codo Sinclair)
- **Centrales Amortizadas (`0.0245 a 0.038 USD/kWh`: `0.0245` barra bajo `1C-Híbrida` al `5.0%` real sobre `VNR 1,000 USD/kW` y `AOM 0.0110`; hasta `0.038` con reposición mayor/overhaul):** Paute-Molino, Daule-Peripa (Marcel Laniado), Agoyán, San Francisco, Pucará y Mazar. Constituyen la base contable más económica para el bloque residencial vital (`200/250 kWh/mes`) y servicios esenciales.
- **Centrales No Amortizadas o de Alto Riesgo Geológico (`0.055 a 0.085 USD/kWh`):** **Coca Codo Sinclair** (deuda soberana vigente, >7,600 fisuras, sedimentos y riesgo de erosión regresiva del río Coca), Sopladora, Minas San Francisco y Delsitanisagua. Aunque en despacho físico se turbinan antes que el diésel (costo marginal de agua ~0), **contablemente NO pueden registrarse a 0.025 USD/kWh**: su amortización acelerada y reserva de reemplazo se asignan al costo ponderado real del sistema.

| Estrato (Orden de Mérito Real) | Potencia Instalada | Costo Contable (LCOE) | Oferta Mes Normal | Oferta Peor Estiaje |
| :--- | :--- | :--- | :--- | :--- |
| **1. Hidroeléctrica Amortizada** (Paute-Molino, Daule-Peripa, Agoyán, San Francisco, Pucará, Mazar) | ~1,924 MW | 0.0245–0.038 USD/kWh | ~800 a 900 GWh/mes | ~480 a 550 GWh/mes |
| **2. Renovables No Convencionales** (Eólica, Solar, Biomasa actuales) | ~250 MW | 0.045–0.065 USD/kWh | ~80 a 100 GWh/mes | ~70 a 90 GWh/mes |
| **3. Hidroeléctrica No Amortizada / Riesgo** (Coca Codo Sinclair, Sopladora, Minas SF, Delsitanisagua + menores) | ~2,950 MW | 0.055–0.085 USD/kWh | ~1,050 a 1,150 GWh/mes | ~600 a 650 GWh/mes |
| **TOTAL HIDRO + RENOVABLE** | **~5,124 MW** | — | **~1,950–2,150 GWh/mes** | **~1,150–1,290 GWh/mes** |

- **Realismo de Orden de Mérito (Nadie Tiene Tarifa Plana Congelada en Sequía Extrema):**
  - En **meses hidrológicos normales**, la hidroelectricidad amortizada (`800–900 GWh/mes`) cubre el 100% del bloque residencial (`600 GWh/mes`) y prácticamente toda la demanda `P1` (`841.5 GWh/mes`, ya sin Agua Potable en `P2-2`) al piso auditado de **`0.102 USD/kWh`**.
  - En el **peor mes de estiaje histórico**, la hidroeléctrica amortizada pura cae a **`480–550 GWh/mes`**, por lo que los `~290–360 GWh/mes` faltantes de `P1` se completan siguiendo el orden de mérito real con **Estrato 2 (renovables)** y **Estrato 3 (Sopladora / Coca Codo Sinclair a `~0.060–0.075 USD/kWh`)**, elevando temporalmente el costo ponderado del bloque residencial en **~1.2 a 2.0 ¢/kWh** sobre el piso `0.102` (hacia **`~0.114–0.122 USD/kWh`**) hasta que retornan las lluvias, mientras el resto del país (`~1,758 GWh/mes`) absorbe `P2/P3`, gas, búnker, diésel e importaciones.

#### 3.2. Régimen Especial de la Provincia de Galápagos: Constitucionalidad, Principio Contaminador-Pagador y Descarbonización por Fuerzas de Mercado

- **¿Es legal y constitucional cobrar la tarifa real en Galápagos? (Análisis Jurídico Forense):**
  Frente a la inquietud sobre si la figura legal es constitucionalmente válida en Galápagos, la auditoría jurídica concluye que **no solo es 100% legal y constitucional, sino que la práctica actual de subsidiar el diésel fósil en el archipiélago vulnera abiertamente la Constitución**:
  1. **Artículo 258 de la Constitución (CRE) — Régimen Especial de Galápagos:** Consagra que el desarrollo y planificación de la provincia de Galápagos se regirá de forma prioritaria por el principio de conservación estricta de sus ecosistemas frágiles y su patrimonio natural de la humanidad.
  2. **Artículos 395 y 396 de la CRE — Principio Contaminador-Pagador (*Polluter-Pays Principle*) y de Precaución:**
     - El Art. 396 CRE ordena taxativamente que: *"Cada uno de los actores de los procesos de producción, distribución, comercialización y uso de bienes o servicios asumirá la responsabilidad directa de prevenir cualquier impacto ambiental, de mitigar y reparar los daños que cause, y de mantener un sistema de control ambiental permanente"*.
     - Subsidiar con fondos públicos el diésel importado en barcazas de alto riesgo de naufragio o derrame en la Reserva Marina de Galápagos (como la catástrofe del petrolero *Jessica* en 2001) para que hoteles de lujo, cruceros internacionales y discotecas consuman energía barata artificialmente subvencionada constituye una aberración ecológica y una violación constitucional flagrante.
  3. **Ley Orgánica de Régimen Especial de Galápagos (LOREG):** Exige la transición acelerada hacia el objetivo de "Cero Combustibles Fósiles en Galápagos" y promueve la autosuficiencia energética con fuentes renovables locales.

- **La Realidad Económica y Termodinámica Insular:**
  Galápagos es un sistema aislado no interconectado al continente:
  - **Costo Real de la Generación Térmica a Diésel:** El costo nivelado de generar electricidad con diésel importado asciende a **35.0 a 42.0 centavos de dólar por kilovatio-hora (0.35 a 0.42 USD/kWh)**. Este costo incluye: precio del combustible a paridad de importación internacional (marcador WTI), flete marítimo especializado en barcazas de doble casco desde Guayaquil, trasvase seguro en puerto, almacenamiento insular y mantenimiento electromecánico de grupos electrógenos.
  - **Costo de las Renovables Locales (Eólica y Solar + BESS):** Los parques eólicos de San Cristóbal y Baltra, junto con las centrales solares fotovoltaicas y sistemas de baterías BESS en Santa Cruz e Isabela, generan energía limpia a un costo de **8.0 a 14.0 ¢USD/kWh**.

- **Estructura Tarifaria Insular Sincera y Justa (`v5.4 Salida 1` — Detalle en [`Transitoria_Especial_Galapagos.md`](./Transitoria_Especial_Galapagos.md)):**
  1. **Bloque Vital Residencial Insular (200 kWh/mes marginal; 250 kWh/mes con inducción verificada):** Asignación prioritaria de energía renovable local con **1 solo medidor subsidiado por unidad habitacional verificada** (cruce operativo `ARCONEL–CGREG` contra Airbnb informales y fraccionamiento familiar). Excedentes de familias/inquilinos sin techo propio cubribles vía **Solar Comunitario de `ELECGALÁPAGOS`** (`~0.160–0.180 USD/kWh`, sin subsidio estatal).
  2. **Pesca Artesanal:** Hasta **500 kWh/mes** exclusivos para cadena de frío/congeladores, remitido en la `LOSPEE` al padrón oficial vigente de la **`DPNG` y el `CGREG`** (modalidad excluyente cooperativa o medidor domiciliario único `<= 1,200 kWh/mes`; criterios `PARMA` de desembarque y vedas/ENSO se regulan en normativa secundaria). Además, hostales residentes `<= 5 habitaciones` acceden al cupo de Solar Comunitario.
  3. **Consumo Excedente y Sector Turístico Comercial:** Paga el **100% del Costo Marginal Térmico Paramétrico Real** (fórmula trimestral ARCONEL indexada a **WTI** + flete marítimo por isla; referencia base **0.380 USD/kWh**, rango 0.350 a 0.420 USD/kWh; referencia comparativa Brent +2.50 a +4.50 USD/bbl).

#### 3.2.1. Transición Diferenciada por Isla (`v5.4 Salida 1`), Microrred Centralizada y Separación Orgánica

1. **Transición Diferenciada por Isla y Régimen de 3 Hitos:**
   - **Santa Cruz y San Cristóbal (24 meses — 4 semestres del 25%):** Quienes **no firmen** compromiso solar pagan desde el Día 1 **0.170 USD/kWh** (S1) → **0.240 USD/kWh** (S2) → **0.310 USD/kWh** (S3) → **Costo Marginal Térmico Paramétrico Real** (ref. 0.380 USD/kWh).
   - **Isabela (30 meses — 5 semestres del 20%):** Convergencia en 5 semestres del 20% (0.156 → 0.212 → 0.268 → 0.324 → Costo Marginal Térmico Paramétrico Real).
   - **Floreana:** Microrred comunitaria 85%–90% renovable sin prohibir paneles privados.
   - **Compromiso Verificable (Tarifa 0.120 USD/kWh):** Quienes **firmen** instalación solar propia o Solar Comunitario (`>= 50%` del consumo histórico promedio de 12 meses, o prorrateado) pagan **0.120 USD/kWh** durante **9 meses** (12 meses en Isabela) bajo **3 Hitos** (Mes 3: anticipo `>= 15%` en *escrow* / carta de crédito; Mes 6: *Bill of Lading* con autorizaciones vigentes; Mes 9: comisionamiento `IEEE 1547`; prórroga `<= 90d` y *Clawback* `100% + 15%`).

2. **Ingeniería de Microrred Centralizada y Financiamiento Realista (Cero Subsidios de Tasa):**
   - **ELECGALÁPAGOS** recibe financiamiento directo de **BDE + multilaterales (BID/CAF/GEF/Galápagos Life Fund)** para instalar **BESS Grid-Forming centralizados + SCADA/EMS + Solar Comunitario**, evitando *blackouts* por nubes en *Zero-Export* y eliminando la obligación de BESS privados dispersos (`~3,200 USD/kW`).
   - **Privados** instalan fotovoltaica inteligente **IEEE 1547** (`~1,250 USD/kW CAPEX`) con **CFN segundo piso + garantía parcial FOGAPE** a **tasa verde de mercado (`8.5%–9.5%` anual a 7 años)**: costo total `~20.50 USD/kW-mes` (cuota + O&M + seguro) frente a `34.50–43.70 USD/kW-mes` de ahorro (flujo neto positivo desde el Mes 1).
   - Arrendatarios y hostales residentes `<= 5 hab.` acceden a Solar Comunitario o *leasing* operativo con garantía mobiliaria. Rigen Tarifa Binómica (**`5–8 USD/kW-mes`**) y Mapa Digital de *Hosting Capacity* (`5d` solo `<= 5 kW` en zonas verdes; verificación de transformador `> 5 kW`).

3. **Separación Orgánica Salida 1 (`Arts. 136 y 258 CRE`):**
   - **Núcleo eléctrico en `LOSPEE` (`Art. 5.3`, Transitoria Octava y Reformatoria Séptima `LOREG`):** tarifas `WTI + flete`, bloques `200/250` y `500 kWh` (padrón `DPNG/CGREG`), condición suspensiva desacoplada `180/270d`, `0.120 USD/kWh` + *escrow*/*Clawback* `15%`, microrred `BESS`, `CFN/FOGAPE` y estándares eléctricos abiertos (`IEC 62619/UL 9540A`, `IEC 61701 Sev 5/6`, `IP65/NEMA 4X`, prohibidas `NMC/NCA`).
   - **Normativa secundaria coordinada fuera de la `LOSPEE`:** `0%` IVA/ISD nacional (`Reformatoria Segunda`, `Art. 135 CRE`), `0%` arancel `COMEX` (`Art. 305 CRE`), Visa Técnica Verde (`Resolución CGREG Art. 42 LOREG`, `90–180d`, `1:1`, excepción `5d`), bioseguridad (`ABG/PNG`, sin silencio positivo, `NIMF-15`), `CTTEI` coordinador (sin potestad tarifaria), criterios `PARMA/DPNG` y **`CUTE-EPR` (`MAATE/CGREG`, `Art. 231 COA`: Introductor, 3 vías privadas, `% AUM <= 40%` rend., `20 USD/panel`, `70 USD/kWh` LFP IMDG 9/Basilea, `180d`)**.

#### 3.3. Balance Energético Nacional: ¿Alcanza la energía hidroeléctrica barata para hogares, comida, hospitales y escuelas públicas? ("¿Nos alcanza acaso la energía?")

Una interrogante técnica fundamental es si la matriz de generación de menor costo (principalmente hidroeléctrica en el continente) tiene la capacidad física y volumétrica para satisfacer íntegramente la demanda de los bloques protegidos: hogares, cadena popular de alimentos, hospitales de la Red Pública Integral de Salud (RPIS) y planteles educativos fiscales.

Para verificarlo con total rigor, se confronta la **Demanda Protegida Total** contra la **Oferta Hidroeléctrica Disponible**, tanto en condiciones hidrológicas medias como durante el periodo de estiaje más crítico registrado en el Ecuador (fuentes: estadísticas oficiales CENACE y balances anuales ARCONEL):

```
+-------------------------------------------------------------------------------------------------------+
|                       BALANCE ENERGÉTICO ANUAL Y MENSUAL DE LA DEMANDA PROTEGIDA                      |
+---------------------------------------------+----------------------------+----------------------------+
| CONCEPTO / SECTOR                           | VOLUMEN ANUAL ESTIMADO     | PROMEDIO MENSUAL           |
+---------------------------------------------+----------------------------+----------------------------+
| 1. Clientes Residenciales (~5.4 millones)   |                            |                            |
|    - Consumo medio bloque subsistencia      | ~111 kWh/mes por abonado   | -                          |
|    - Demanda Residencial Protegida          | **7,200 GWh/año**          | **600 GWh/mes**            |
| 2. Soberanía Alimentaria (~120.000 locales + Agroindustria Nacional) |                            |                            |
|    - Tiendas y micromercados (500 kWh)      | ~550 GWh/año               | ~46 GWh/mes                |
|    - Panaderías artesanales (800 kWh)       | ~314 GWh/año               | ~26 GWh/mes                |
|    - Agroindustria de Consumo Nacional      |                            |                            |
|      (Molinos harina/trigo, piladoras arroz, |                            |                            |
|      balanceado avícola/porcino, lácteos)   | **1,020 GWh/año**          | **85 GWh/mes**             |
|    - Demanda Alimentaria Total Protegida     | **1,884 GWh/año**          | **157 GWh/mes**            |
| 3. Red Pública Integral de Salud (RPIS)     |                            |                            |
|    - Hospitales de especialidades, generales|                            |                            |
|      y centros de salud 24h (~840 unidades) | **450 GWh/año**            | **37.5 GWh/mes**           |
| 4. Educación Pública Fiscal                 |                            |                            |
|    - Escuelas básicas, colegios fiscales y  |                            |                            |
|      Unidades del Milenio (~12,400 centros) | **240 GWh/año**            | **20.0 GWh/mes**           |
| 5. Juntas de Riego Comunitario (`P1`)*        |                            |                            |
|    - Bombeo comunal agrícola (sin pico 18–22h)| **192 GWh/año**            | **16.0 GWh/mes**           |
| 6. Industria Farmacéutica Nacional Genéricos  |                            |                            |
|    - Producción de medicamentos y sueros      | **132 GWh/año**            | **11.0 GWh/mes**           |
+---------------------------------------------+----------------------------+----------------------------+
| **DEMANDA PRIORIDAD 1 TOTAL (A)**           | **10,098 GWh/año**         | **841.5 GWh/mes**          |
+---------------------------------------------+----------------------------+----------------------------+
| *(Nota: Agua Potable GAD `38.0 GWh/mes` / `456 GWh/año` pasa a `P2-2` con BCE + #2 Valle A `0.060`, 0% subs.)*|
+---------------------------------------------+----------------------------+----------------------------+
| **OFERTA HIDROELÉCTRICA NACIONAL (B):**                                                               |
| • Año Hidrológico Normal (promedio histórico) | **22,000 a 25,500 GWh/año**| **~1,900 a 2,100 GWh/mes** |
|   - Cobertura de la Demanda P1 (base 1,950) | **218% a 252% (231.7%)**   | **SOBRA > 1,058 GWh/mes**  |
| • Año de Sequía Severa / Estiaje Crítico    | **16,000 a 17,500 GWh/año**| **~1,350 a 1,450 GWh/mes** |
| • **Peor Mes de Estiaje Histórico** (Nov/Dic) | -                          | **1,150 a 1,300 GWh/mes**  |
|   - Cobertura P1 en el peor mes de crisis   | -                          | **136.7% a 154.5%**        |
+---------------------------------------------+----------------------------+----------------------------+
| **MARGEN EXCEDENTE EN EL PEOR MES (B - A)** | -                          | **+308.5 a +458.5 GWh/mes**|
+---------------------------------------------+----------------------------+----------------------------+
```

- **Conclusión Contundente: ¡SÍ ALCANZA Y CON AMPLIA HOLGURA EN ENERGÍA!**
  1. Incluso en el peor mes de estiaje histórico (`1,150 GWh/mes`), **la oferta hidroeléctrica cubre al `136.7%` todo `P1` (`841.5 GWh/mes`, ya sin Agua Potable en `P2-2`)**, dejando **`+308.5 GWh/mes`** de holgura.
  2. Sumando todo **`P2` (`193.0 a 241.0 GWh/mes`: `P2-1` Transporte `35` + `P2-2` Agua `38` + `P2-3/P2-4` otros `120–168`)**, el total **`P1 + P2 máx = 1,082.5 GWh/mes <= 1,150–1,240 GWh/mes`**, cubierto sin quemar diésel.

#### 3.4. La Distinción Física y Operativa Crucial: Energía (MWh Acumulados) vs. Potencia Pico (MW Instantáneos a las 19:00 horas)

Uno de los errores más comunes en la política energética ecuatoriana es confundir el volumen de agua/energía mensual con la potencia instantánea de la red:
* **El problema no es de Energía mensual:** Como demuestra la tabla anterior, el agua que entra a los embalses en el mes entero alcanza para generar `1,150 GWh`, superando los `841.5 GWh` de `P1` (y los `1,082.5 GWh` de `P1 + P2 máx`).
* **El problema real es de Potencia Pico (MW):** Entre las 18:00 y las 22:00 horas, la demanda nacional trepa a **4,800 - 5,000 MW**.
  - Durante el estiaje, al bajar la cota de agua, las hidroeléctricas no pueden operar todas sus turbinas al mismo tiempo sin vaciar el embalse en pocas horas. La potencia hidroeléctrica disponible en punta se reduce a **~2,200 MW**.
  - El sistema requiere **~2,700 MW de potencia térmica e importaciones** para no colapsar.
  - Si las plantas térmicas están averiadas por falta de mantenimiento histórico o si Colombia corta las exportaciones, el sistema sufre un **déficit de potencia instantánea**, obligando a desconectar circuitos (apagones).
* **Por qué las Escuelas y Colegios encajan a la perfección:**  
  La red escolar consume energía entre las 07:00 y 17:30 horas (horario diurno), cuando la irradiancia solar es máxima y la demanda nacional es moderada. A las 18:00 horas las escuelas apagan sus luces y computadoras, **demandando cero potencia en la hora pico nocturna**.
* **La Solución Estructural al Pico:** Para solucionar el cuello de botella de potencia sin subsidios, el proyecto introduce tres herramientas sinérgicas:
  1. Tarifas horarias dinámicas (TOU) que castigan el consumo prescindible de 18:00 a 22:00;
  2. Baterías BESS industriales cargadas con sol diurno; y,
  3. El Fondo FERRE financiado con tarifas a costo real y el rubro de resiliencia de hasta 0.01 USD/kWh para instalar baterías BESS a gran escala en subestaciones del Estado.

---

### 4. TARIFAS A COSTO REAL PARA EL RESTO DE SECTORES Y EXCEDENTES

#### 4.1. Estructura de Tarifa a Costo Real Pleno ($T_{\text{real}}$)

Para todos los consumidores no amparados por los bloques preferentes (comercio de media y gran escala, industrias, bancos, telecomunicaciones, minería, sector público, grandes consumidores) y para los consumos residenciales y alimentarios en la porción que exceda los 200 kWh/mes base (250 kWh/mes con inducción acreditada) y 500/800 kWh respectivamente, se aplicará la **Tarifa a Costo Real Pleno ($T_{\text{real}}$)** estrictamente monotónica por tensión (`AV2 0.122 < AV1 0.132 < MT 0.157 < BT 0.190 USD/kWh` normal; `0.171–0.244` estiaje):

$$T_{\text{real}} = (C_{\text{gen,real}} \times f_{\text{pérd}}) + C_{\text{trans}} + C_{\text{aux}} + C_{\text{dist}} + C_{\text{FERRE}}$$

Donde:
- $C_{\text{gen,real}}$: Costo medio ponderado real o costo marginal de generación eficiente del sistema (`0.0%` margen sobre combustibles *pass-through*, sin subsidio estatal).
- $f_{\text{pérd}}$: Factor de pérdidas técnicas eficientes reconocidas por tensión (`AV2 1.0256 | AV1 1.0413 | MT 1.0628 | BT 1.1209`, tope distribución `8.5%`).
- $C_{\text{trans}}$: Peaje de transmisión del Sistema Nacional de Transmisión (`SNT`, `CRF 3%`).
- $C_{\text{aux}}$: Servicios auxiliares (`CENACE/ARCONEL` y reserva rodante, `0.0025 USD/kWh`).
- $C_{\text{dist}}$: Valor Agregado de Distribución (`VAD`) eficiente según nivel de tensión (`RAB neto 80%`, `CRF 3%`, incobrables `<= 1.5%`).
- $C_{\text{FERRE}}$: Componente de expansión y confiabilidad `FERRE` (`<= 0.0100 USD/kWh`).
- *Cargos fijos desacoplados del kWh (`Art. 60`):* **Comercialización** (cargo fijo mensual `1.414 → 1.00–1.15 → ~0.90 USD/mes`) y **SAPG** (cuota fija territorial GIS; `0.00 USD/mes` en rural sin postes) se facturan por separado.

**Resultado Económico:** Se eliminan las transferencias ciegas del Estado que antes subvencionaban a empresas altamente rentables o a viviendas de alto consumo, liberando cientos de millones de dólares anuales en el Presupuesto General del Estado y recapitalizando el flujo de caja del sector eléctrico.

#### 4.2. El Piso Tarifario Mínimo Legal: Blindaje Financiero de las Empresas Distribuidoras

- **Riesgo Financiero Identificado:**
  En Baja Tensión, el costo real eficiente `1C-Híbrida` desacoplado de Comercialización fija y `SAPG` es **`0.1019 ≈ 0.102 USD/kWh`** (`ARCONEL-029/25`). En Media Tensión, el costo real eficiente `1C-Híbrida` (`0.0729 USD/kWh`) cae por debajo del pliego base ordinario vigente (`0.0820 USD/kWh`), por lo que reducir la tarifa MT o mantener la **Tarifa de la Dignidad (`0.04 USD/kWh`)** provocaría un descalce financiero inmediato en las distribuidoras.

- **Fórmula con Piso Tarifario Legal (Desacoplada de Comercialización y SAPG):**
  La ley establece como límite inferior irreductible el pliego base ordinario `ARCONEL-029/25` (`0.102 BT / 0.082 MT`, excluyendo recargos temporales de emergencia como `ARCONEL-009/26` y eliminando la Tarifa de la Dignidad `0.04 USD/kWh` del pliego):

$$T_{\text{preferente}} = \max\left(T_{\text{piso, ARCONEL-029/25}}, \; (C_{\text{gen,E1}} \times f_{\text{pérd}}) + C_{\text{trans}} + C_{\text{aux}} + C_{\text{dist,VAD}}\right)$$

- **Beneficio Sistémico:**
  1. **Para la ciudadanía:** En un hogar promedio (`150 kWh/mes`), el ajuste a `0.102 USD/kWh` frente a `13.95 USD` real 2026 es `+1.35 USD/mes` (`+0.44 USD/mes` neto con AMI en régimen `-0.51` y débito BCE `SCI/SPI` `-0.40`). La pobreza extrema (Quintil 1) se protege vía transferencia focalizada del **MIES** con débito BCE día 5.
  2. **Para las distribuidoras:** Preserva el 100% de su flujo eficiente y el excedente del piso MT (`+0.0091 USD/kWh` sobre `0.0729`) nutre el **Colchón Intocable M1 (`600–750 M USD`)**.
  3. **En sequías:** Si el costo de abastecimiento sube por sustitución térmica, la tarifa se ajusta temporalmente con el Factor de Contingencia Climática (`FCC`) hasta pagar el déficit.
  4. **En abundancia hídrica:** Los excedentes del Régimen General (`FERRE 0.01 USD/kWh`) financian baterías BESS y mantenimiento mayor.

#### 4.3. Auditoría Forense del Subsidio Real Total: Combustibles de Petroecuador y Ahorro Fiscal Consolidado

Una auditoría macroeconómica rigurosa exige transparentar los subsidios indirectos que históricamente se han ocultado en los balances de EP Petroecuador y en el Presupuesto General del Estado (PGE).

```
+-------------------------------------------------------------------------------------------------------+
|                 AUDITORÍA FORENSE DEL SUBSIDIO REAL TOTAL DEL SECTOR ELÉCTRICO ECUATORIANO            |
+---------------------------------------------+-----------------------------+---------------------------+
| COMPONENTE DEL SUBSIDIO                     | CONDICIÓN HIDROLÓGICA NORMAL| CRISIS DE ESTIAJE SEVERO  |
+---------------------------------------------+-----------------------------+---------------------------+
| 1. Déficit Tarifario Directo Reconocido     | 550.00 M USD / año         | 700.00 M USD / año       |
|    (Brecha tarifa media 9.5¢ vs costo 14.5¢)|                             |                           |
| 2. Subsidio Oculto en Combustibles Térmicos | 450.00 M USD / año         | 1,150.00 M USD / año     |
|    (Absorbido en pérdidas de Petroecuador)  |                             |                           |
| 3. Subsidio en Importaciones de Emergencia  | 50.00 M USD / año          | 350.00 M USD / año       |
|    (Comprada a Colombia a 28¢, vendida a 9¢)|                             |                           |
| 4. Pérdidas No Técnicas (Hurto de Energía)  | 200.00 M USD / año         | 350.00 M USD / año       |
|    (Energía inyectada no facturada en CNEL) |                             |                           |
+---------------------------------------------+-----------------------------+---------------------------+
| **GRAN TOTAL SUBSIDIO REAL INTEGRAL**       | **1,250.00 M USD / año**   | **2,550.00 M USD / año** |
+---------------------------------------------+-----------------------------+---------------------------+
```

##### A. Subsidio en Combustibles Térmicos a Precios Internacionales (WTI Base)
Las generadoras térmicas han operado con precios artificialmente deprimidos fijados por decretos ejecutivos:
1. **Diésel Eléctrico No. 2:** Transferido a CELEC a 0.92 - 1.10 USD/galón, cuando el precio de paridad de importación internacional (marcador WTI + flete CIF) es de **2.90 a 3.20 USD/galón**. En estiaje severo (quema de 180 a 250 millones de galones), Petroecuador pierde entre **360 y 525 millones de USD anuales** solo en este rubro.
2. **Fuel Oil No. 4 y No. 6 (Búnker):** Transferido a 0.45 - 0.60 USD/galón (19 a 25 USD/barril), frente a una paridad internacional WTI de **1.35 a 1.55 USD/galón** (57 a 65 USD/barril). En 150 a 190 millones de galones quemados, el subsidio absorbido es de **135 a 180 millones de USD anuales**.
3. **Gas Natural Local (Campo Amistad):** Transferido a 1.50 - 2.00 USD/MMBTU frente a un costo de oportunidad de **8.00 a 11.00 USD/MMBTU**, representando un subsidio implícito de **80 a 120 millones de USD anuales**.

##### B. Ahorro Fiscal y Liberación de Recursos al Eliminar el 100% de Subsidios Directos e Indirectos
Al obligar a que las generadoras térmicas paguen el 100% del combustible a precio real de mercado (marcador WTI), facturar a costo real los 18,600 GWh/año de demanda no protegida y activar los controles anti-fraude:

```
+-------------------------------------------------------------------------------------------------------+
|                    BALANCE FISCAL Y FINANCIERO CON ELIMINACIÓN TOTAL DE SUBSIDIOS                     |
+-----------------------------------------------------------------------+-------------------------------+
| CONCEPTO / FLUJO FINANCIERO                                           | IMPACTO FISCAL ANUAL (USD)    |
+-----------------------------------------------------------------------+-------------------------------+
| Ahorro por venta de combustibles a precio real WTI (Petroecuador)     | +700.00 a +1,150.00 M USD   |
| Ahorro por traslado de importaciones internacionales al FCC           | +150.00 a +350.00 M USD     |
| Recaudación adicional neta por tarifa a costo real pleno              | +1,500.00 a +1,750.00 M USD |
| Racionalización de Subsidio a Tercera Edad (Focalización 100 kWh <=2.5 SBU) | +45.00 M USD                 |
| Mecanismos Quirúrgicos Anti-Fraude (Playa, Macro-Hurto, Redes Lujo)   | +210.00 a +280.00 M USD     |
+-----------------------------------------------------------------------+-------------------------------+
| **LIBERACIÓN TOTAL DE RECURSOS PARA EL ESTADO (AHORRO + RECAUDACIÓN)**| **+2,605.00 a +3,575.00 M** |
+-----------------------------------------------------------------------+-------------------------------+
```

El Estado ecuatoriano se ahorra y recupera anualmente entre **2,605 y 3,575 millones de USD**, equivalentes al 2.7% - 3.4% del Producto Interno Bruto (PIB), saneando de forma estructural el déficit fiscal de la República sin endeudamiento.

##### C. Evaluación Empírica del Subsidio Real y Ahorro Fiscal Trianual (Series 2023, 2024 y Proyección 2025)

Para contrastar el modelo teórico con la realidad económica de los últimos tres ejercicios fiscales, se reconstruye el costo total de los subsidios eléctricos directos e indirectos asumidos por el Estado ecuatoriano en **2023**, **2024** y la proyección **2025**:

```
+-------------------------------------------------------------------------------------------------------+
|               SERIE HISTÓRICA EMPÍRICA DE SUBSIDIOS ELÉCTRICOS EN ECUADOR (2023 - 2025)               |
+---------------------------------------------+-------------------+-------------------+-----------------+
| COMPONENTE DEL SUBSIDIO O DÉFICIT           | EJERCICIO 2023    | EJERCICIO 2024    | PROYECCIÓN 2025 |
|                                             | (Valores en USD)  | (Crisis Estiaje)  | (Presupuestado) |
+---------------------------------------------+-------------------+-------------------+-----------------+
| 1. Subsidio Combustibles Térmicos WTI       | 580.00 M USD     | 1,280.00 M USD   | 920.00 M USD   |
|    (Diésel No. 2, Fuel Oil y Gas Natural)   | (130M gal diésel) | (240M gal diésel) | (Estiaje medio) |
| 2. Déficit Tarifario Operativo              | 890.00 M USD     | 1,520.00 M USD   | 1,420.00 M USD |
|    (Brecha costo real vs. tarifa cobrada)   | (CELEC y Dist.)   | (Térmica 30¢/kWh) | (Sin reforma)   |
| 3. Importaciones Colombia / Generación Barcaza| 210.00 M USD   | 380.00 M USD     | 260.00 M USD   |
|    (Karpowership, Soenergy y contratos emer)| (Tarifas 30-40¢)  | (Punta crítica)   | (Contratos)     |
| 4. Pérdidas No Técnicas (Macro-Hurto Redes) | 260.00 M USD     | 310.00 M USD     | 280.00 M USD   |
| 5. Fuga Subsidio Tercera Edad (Fraude LOPAM)| 42.00 M USD      | 45.00 M USD      | 45.00 M USD    |
+---------------------------------------------+-------------------+-------------------+-----------------+
| **TOTAL SUBSIDIOS DIRECTOS E INDIRECTOS**   | **1,982.00 M**   | **3,535.00 M**   | **2,925.00 M** |
| Impacto sobre el PIB Nacional (%)           | **1.9% del PIB**  | **3.4% del PIB**  | **2.8% del PIB**|
+---------------------------------------------+-------------------+-------------------+-----------------+
```

- **Lección del Año 2024 (El Colapso del Modelo Subsidiado):**
  1. Durante 2024, el Estado ecuatoriano quemó más de **3,535 millones de USD** en mantener el sistema eléctrico a flote a punta de subsidios de combustibles importados, contratos térmicos de emergencia y déficit tarifario, al tiempo que sometía al país a apagones de hasta 14 horas diarias.
  2. Ese monto (3,535 millones de USD) representó el **78.5% de todo el déficit fiscal del Presupuesto General del Estado de 2024** (~4,500 millones de USD).
  3. **Conclusión Forense:** Si la presente reforma de sinceramiento tarifario y eliminación total de subsidios hubiese estado vigente en 2024, **el Ecuador habría eliminado prácticamente el 80% de su déficit fiscal anual**, evitando la contratación caótica de barcazas y apagones mediante el incentivo oportuno a la inversión privada en baterías BESS y techos solares.

##### C.1. Comparativa Macroeconómica: Déficit Total del Estado (PGE / SPNF) vs. Alivio por Subsidios Eléctricos (2023 - 2025)

A fin de responder con exactitud cuánto falta para extinguir la totalidad del déficit fiscal del Estado ecuatoriano y cuál es el peso específico del sector eléctrico, se contrasta la brecha presupuestaria oficial del Sector Público No Financiero (SPNF) reportada por el Ministerio de Economía y Finanzas (MEF) y el Banco Central del Ecuador (BCE) frente a los recursos liberados por la presente reforma:

```
+-------------------------------------------------------------------------------------------------------------------+
|               BALANCE MACROECONÓMICO: DÉFICIT DEL ESTADO VS. ALIVIO FISCAL ELÉCTRICO (2023 - 2025)               |
+---------------------------------------------+-------------------+-------------------+-----------------------------+
| VARIABLE FISCAL / MACROECONÓMICA            | EJERCICIO 2023    | EJERCICIO 2024    | PROYECCIÓN 2025             |
|                                             | (Cifras Reales)   | (Crisis Estiaje)  | (Presupuesto sin Reforma)   |
+---------------------------------------------+-------------------+-------------------+-----------------------------+
| 1. Déficit Global Presupuesto Estado (PGE)  | -5,450.00 M USD  | -4,500.00 M USD  | -3,950.00 M USD            |
|    (% del PIB Nacional)                     | (-4.8% del PIB)   | (-3.9% del PIB)   | (-3.3% del PIB)             |
| 2. Subsidios y Déficit Sector Eléctrico     | +1,982.00 M USD  | +3,535.00 M USD  | +2,925.00 M USD            |
|    (Combustibles, déficit tarifas, barcaza) | (Liberable 100%)  | (Liberable 100%)  | (Liberable 100%)            |
+---------------------------------------------+-------------------+-------------------+-----------------------------+
| **COBERTURA DEL DÉFICIT POR REFORMA (%)**   | **36.4% CUBIERTO**| **78.5% CUBIERTO**| **74.1% CUBIERTO**          |
+---------------------------------------------+-------------------+-------------------+-----------------------------+
| **BRECHA FISCAL REMANENTE PARA DÉFICIT CERO**| **-3,468.00 M** | **-965.00 M USD**| **-1,025.00 M USD**        |
| (% del PIB Remanente)                       | (-3.1% del PIB)   | (-0.8% del PIB)   | (-0.8% del PIB)             |
+---------------------------------------------+-------------------+-------------------+-----------------------------+
```

###### Desglose Forense: ¿Qué componentes explican la brecha remanente para llegar al Déficit Cero del Estado?

Al eliminar el 100% de los subsidios eléctricos directos e indirectos, la economía fiscal del Ecuador experimenta un alivio colosal (eliminando entre el 36% y el 78% del déficit nacional). Para que el Estado ecuatoriano alcance un **Superávit Fiscal Absoluto (Déficit Cero)**, la política pública debe abordar los siguientes tres factores remanentes que explican la brecha restante de ~1,000 M USD:

1. **Subsidio a los Combustibles del Transporte Terrestre Automotriz (~950 a 1,400 M USD en 2024/2025):**
   - Aunque en 2024 se sinceraron los precios de las gasolinas Extra y Ecopaís (ahorro de ~500 M USD), persiste el subsidio al **diésel del transporte pesado y transporte público urbano/interprovincial**, así como el subsidio al **Gas Licuado de Petróleo (GLP en cilindro doméstico de 15 kg)** que se vende a 1.65 USD frente a un costo internacional de 14.50 USD.
2. **Déficit Estructural y Aportes a la Seguridad Social (IESS) (~1,200 a 1,500 M USD anuales):**
   - La obligación constitucional del Estado de transferir el 40% del financiamiento a las pensiones jubilares del IESS acumula retrasos crónicos y representa una presión recurrente de caja sobre el Tesoro Nacional.
3. **Servicio e Intereses de la Deuda Pública Externa e Interna (~3,000 a 3,500 M USD anuales):**
   - Amortizaciones de capital e intereses de bonos soberanos globales, préstamos multilaterales (FMI, Banco Mundial, BID) y deuda bilateral.
4. **Veredicto:** El sector eléctrico era el principal responsable del descalabro fiscal del Ecuador durante las sequías. La presente reforma deja al país a las puertas del equilibrio fiscal, reduciendo el déficit soberano a niveles marginales y manejables (<1.0% del PIB).

#### 4.4. Erradicación de Subsidios Cruzados Intersectoriales y Regulación por Costo de Servicio (Cost-of-Service)

- **La Distorsión Histórica de los Subsidios Cruzados:**
  En la regulación eléctrica tradicional, se recurrió a la práctica distorsiva de cargar sobrecostos a las industrias y comercios formales para financiar tarifas residenciales artificialmente bajas o compensar la incapacidad de las distribuidoras (particularmente CNEL EP) para cobrar y reducir sus pérdidas no técnicas (robo de energía de hasta 26%).
  Esta arquitectura viciada generaba tres efectos letales:
  1. **Pérdida de Competitividad Industrial:** Los costos de producción de las empresas nacionales se encarecían artificialmente frente a competidores de Colombia, Perú o Chile, destruyendo empleo industrial formal.
  2. **Opacidad Contable y Cero Incentivo de Eficiencia:** Al licuar las pérdidas comerciales dentro de tarifas cruzadas, las distribuidoras no tenían presión gerencial para erradicar las conexiones clandestinas.
  3. **Incapacidad de Sinceramiento:** Resultaba imposible saber con exactitud matemática cuánto costaba servir a cada clase de usuario.

- **La Separación Estricta Basada en Costo de Servicio (*Cost-of-Service Regulation*):**
  La ley consagra la prohibición absoluta de subsidios cruzados intersectoriales. Cada categoría tarifaria se liquida estrictamente con base en los costos eficientes requeridos para su abastecimiento:
  - **Industria y Alta Tensión:** Pagan costos de generación real eficiente, peaje de transmisión troncal y una fracción mínima de distribución (ya que no utilizan la red de baja tensión de los barrios residenciales). No pagan ni un solo centavo de sobretasa para cubrir a los hogares ni a los comercios.
  - **Comercio y Media Tensión:** Pagan sus costos nivelados auditados correspondientes.
  - **Bloque Residencial y Alimentario Protegido:** Se abastecen de la hidroelectricidad amortizada más barata del Estado (costo eficiente en barra de 2.45 ¢USD/kWh bajo `1C-Híbrida`; rango 2.45–3.8 ¢ con reposición mayor).

- **Demostración Matemática Auditada: Costo Real Completo en Medidor Residencial (Opción 1C-Híbrida — Pliego Base `ARCONEL-029/25`):**
  Separando **Cargo Fijo de Comercialización** y **SAPG**, sobre **RAB neto `80%`** (excl. `20%` redes donadas/FERUM) y `-115 M USD` de grasa `CNEL`:
  1. Generación `E1` hidro amortizada (`VNR 1,000 USD/kW`, 30a, FC `55%`, AOM `0.0110`, retorno **`5.0%` real** → `0.0245 USD/kWh` barra × `1.1209`): **0.0275 USD/kWh**.
  2. Peaje SNT `Transelectric` (`VNR 3,945.4 M`, 30a, `CRF 3% = 5.10%`, `309.6 M USD/a`, × `1.035`): **0.0119 USD/kWh**.
  3. Servicios auxiliares del SNI (CENACE, ARCONEL, frecuencia y reserva rodante): **0.0025 USD/kWh**.
  4. `VAD` BT eficiente (`1,184.7 M USD/a` sin comerc. `99.3 M`, `VNR 9,906.8 M`, 25a, `CRF 3% = 5.74%`, RAB neto `80%`, incobrables `<= 1.5%` / `55.0 M`): **0.0600 USD/kWh**.
  - **Piso Residencial BT Auditado:** **`0.1019 ≈ 0.102 USD/kWh`** (**`0.1059 ≈ 0.106`** con `+0.0040` respaldo pico BESS).
  - **Rentabilidad `1C-Híbrida` y Colchón Intocable M1:** **`0.0%`** sobre combustible *pass-through*; **`5.0%`** hidro/renovables, **`4.0%`** activos térmicos públicos (`CRF 25a = 6.40%`), **`3.0%`** base redes `SNT/VAD` → escalable a **`8.0%` real** vía *Price Cap* **`50/50`** (techo `EEQ/Centrosur/EEASA`). Genera **`532.8 M USD/año`** (`~555 M/a` con excedente piso MT): **`70%`** CAPEX obra certificada y **`30%` (`~160–167 M/a`) Colchón Intocable M1** (meta **`600–750 M USD`** AAA/BCE en `~3.6–3.8a`; 3 gatillos técnicos objetivos, prohibido nómina/MEF).
  - **Derogatoria Tarifa Dignidad (`0.04 USD/kWh`):** Eliminada del pliego eléctrico (bajo costo de cables `6.00 ¢`, subsidia predios sin filtro y crea *cliff* `+134%`). Distribuidora cobra `100%` de `0.102`; pobreza extrema (Quintil 1) pasa a **MIES** con débito BCE día 5.
  - **Impacto en Hogar Promedio (`150 kWh/mes`):** `15.30 USD` vs `13.95 USD` real 2026 (`ARCONEL-029/25`) = **`+1.35 USD/mes`**; neto con AMI (`-0.51` en régimen) + BCE `SCI/SPI` (`-0.40`): **`+0.44 USD/mes`**.

#### 4.4.0. Matriz Canónica *Cost-of-Service* por Tensión (`AV2 < AV1 < MT < BT`), 4 Escalones y Registro de los "Por Qué"

*Componentes `1C-Híbrida` (`USD/kWh`): `SNT` (`AV2 0.0109 | AV1 0.0111 | MT 0.0113 | BT 0.0119`), `Aux 0.0025`, `VAD` (`AV2 0.0023` conexión/medición sin red dist. `| AV1 0.0103 | MT 0.0331 | BT 0.0600`), pérdidas (`1.0256 | 1.0413 | 1.0628 | 1.1209`), más `FERRE 0.0100` en Régimen General (`NO PROT`).*

| Escalón / Régimen (`Gen` barra) | `AV2 (230 kV)` | `AV1 (138/69 kV)` | `MT (13.8/22 kV)` | `BT (< 0.6 kV)` |
| :--- | :--- | :--- | :--- | :--- |
| **`P1` (`E1 0.0245`)** — *costo real / piso legal* | `0.0408` | `0.0494` | `0.0729` (piso `0.0820`) | `0.1019` (piso `0.1020`) |
| **`P2` (`E2+E3: 0.0460 / 0.0565`)** — *norm / semi* | `0.0629 / 0.0736` | `0.0718 (piso 0.082) / 0.0827` | **`0.096 / 0.107`** | **`0.126 / 0.138`** |
| **`P3` (`E3+E4: 0.0700 / 0.0850`)** — *norm / semi* | `0.0875 / 0.1029` | `0.0968 / 0.1124` | **`0.121 / 0.137`** | **`0.153 / 0.170`** |
| **`NO PROT` Normal (`0.0940 + FERRE 0.01`)** | **`0.122`** (`0.1221`) | **`0.132`** (`0.1318`) | **`0.157`** (`0.1568`) | **`0.190`** (`0.1898`) |
| **`NO PROT` Estiaje (`0.1420 + FERRE 0.01`)** | **`0.171`** (`0.1713`) | **`0.182`** (`0.1818`) | **`0.208`** (`0.2078`) | **`0.244`** (`0.2436`) |
| **`NO PROT` Prom. Anual (`9m norm / 3m est.`)** | `0.134` | `0.144` | `0.170` | `0.203` |
| **`Valle A–C` (`23–06h` lluvia / `10–14h` solar, `0%` subs.)** | — | `0.048–0.055` (`Valle B P2-1`) | `0.059–0.062` (Agua `0.060`) / `0.062–0.068` (`N3`) | `0.075–0.080` (`N1/N2` exc.) / `0.085–0.102` (`VE Valle C`) |
| **`Pico Dinámico Day-Ahead 15:00` (`18–22h`)** | `~0.16–0.42` + peajes | `~0.16–0.42` + peajes | `~0.16–0.42` + peajes | Solo `> 800 kWh` / `> 350` res. AMI |

**Registro Explícito de Cambios y Sus "Por Qué" (Decisión 2026-12-23):**
1. **Agua Potable GAD (`38 GWh/mes`): `P1 → P2-2`.** *Por qué:* en `P1` (`0.082`) ya no tenía subsidio (`+0.0091` sobre `0.0729` real). Salir a `P2-2` libera `38 GWh/mes` de hidro amortizada `E1` y recauda `+6.2–11.4 M USD/año` si bombean en llano para repagar CCS/Sopladora. Por riesgo de alcaldes morosos (`30%–50%` agua no contabilizada), rigen **2 candados inviolables**: (i) débito granular BCE + Escudo MET + Piso `80%`, y (ii) **`#2` en `Valle A` (`0.059–0.062 MT`, ref. `0.060`, `0%` subsidio: cubre cables MT `0.0469` + AOM `0.0117`)**, bajando **`-9.3%` en lluvias (`33,480 USD/m`) y ahorrando `187,470 USD/año`** vs. bombeo 24/7 con Pico Dinámico (`56,438 USD/m`); transición opcional `18–24m` a `0.082 MT` solo con contrato adjudicado + fondos BDE + hitos + *Clawback* BCE.
2. **Riego Comunitario (`16 GWh/mes`): permanece en `P1` sin pico `18–22h`.** *Por qué:* las motobombas a gasolina/diésel de campo (`~0.45–0.55 USD/kWh` mecánico, 4×–5× más caro) se usan por falta de red/portabilidad; estos `16 GWh/mes` (`1.8%` de `P1`) son Juntas fijas electrificadas que a `0.082` ya dejan `+0.0091`. Moverlas solo sumaría `~2.6–4.8 M USD/año` detonando paro rural y contrabando diésel. Candados: exclusión agroexportadora y **Pico Dinámico *Day-Ahead* `15:00`** en `18–22h` (`~0.16–0.21` lluvias / `~0.28–0.42` estiaje).
3. **Transporte Público Masivo (`35 GWh/mes`): `P4 → P2-1` (fuera de punta).** *Por qué:* cabe físicamente en estiaje (`P1 841.5 + P2 máx 241.0 = 1,082.5 <= 1,150–1,240`). Metro/Tranvía/Trole tienen su pico en `18–21h` (diésel `0.276` / Colombia `0.28+`), así que dar tarifa plana en punta ocultaría `~0.15–0.18 USD/kWh` de subsidio y mataría el BESS. Por eso rige `P2-1` en `Valle B` (`0.048–0.055 AV1 / 0.060 MT`) + Llano `P2` y **Pico Dinámico *Day-Ahead* `15:00`** (`0.16–0.21` lluvias / `0.28–0.42` estiaje; 24m + *Clawback* `100%` solo con BESS). VE particulares en `Valle C` (`0.085–0.102 BT`).
4. **Cierre a 4 Escalones (sin `P5/P6`).** *Por qué:* crear `P5/P6` abre lobby parlamentario, arbitraje político y amparos sectoriales. Solo existen 4 escalones físicos (`P1`, `P2-1..P2-4`, `P3`, Régimen General).
5. **Hallazgo #2 — Camaronera: `0.112 → 0.157 USD/kWh` MT normal (`0.208` estiaje).** *Por qué:* `0.112` inventaba un subsidio oculto frente a `0.1568` real MT (y frente a `0.145` del Molino exportador). A `0.157`, ahorra **`50,050 USD/mes`** vs diésel WTI (`3.00/gal = 105,000`) y `8,050` vs diésel viejo (`1.80/gal = 63,000`).
6. **Hallazgo #3 — Monotonicidad Física `AV2 < AV1 < MT < BT`.** *Por qué:* por física de redes (`P = I^2 R`) y *Cost-of-Service*, a mayor tensión menores pérdidas y menor red utilizada (`AV2 230 kV` no usa `69 kV/MT/BT`). Cobrar `0.150` en `230 kV` (Mirador) sobre `0.145` en `MT` violaba el Art. 55 y exponía al Estado a arbitraje CIADI.

#### 4.4.1. Priorización de la Cadena Agroalimentaria de Consumo Interno vs. Tarifa Plena a Agroexportación y Minería

A fin de blindar la soberanía alimentaria nacional y evitar que el sinceramiento tarifario se traduzca en una espiral inflacionaria en los alimentos de primera necesidad, el modelo amplía el bloque preferente a la **cadena industrial agroalimentaria de consumo interno**:

```
+-------------------------------------------------------------------------------------------------------+
|              SEGMENTACIÓN DE LA CADENA ALIMENTARIA: CONSUMO INTERNO VS. AGROEXPORTACIÓN               |
+---------------------------------------------+-------------------------------+-------------------------+
| SECTOR / CADENA PRODUCTIVA                  | TRATAMIENTO TARIFARIO         | JUSTIFICACIÓN TÉCNICA   |
|                                             |                               | Y FISCAL                |
+---------------------------------------------+-------------------------------+-------------------------+
| 1. Agroindustria de Consumo Interno         | Tarifa Base Hidroeléctrica    | Alimentos de la Canasta |
|    (Molinos trigo/harina, piladoras arroz,  | Eficiente (~0.080 a 0.085     | Básica Familiar (INEC). |
|    balanceado avícola/porcino, lácteos)     | USD/kWh, ref. 0.082) en MT.   | Evita inflación en pan, |
|    Volumen: ~85.0 GWh/mes (1,020 GWh/año)   | Modulación horaria fuera pico.| arroz, pollo y huevos.  |
| 2. Agroexportación Intensiva                | Tarifa a Costo Real Pleno     | Facturan en USD en      |
|    (Camarón, banano, flores, cacao, pesca)  | (T_real + TOU +               | mercados mundiales.     |
|    Volumen: ~180.0 GWh/mes (2,160 GWh/año)  | FCC en estiaje). 15.7–20.8 ¢ MT | Tienen alta capacidad de|
|                                             |                               | pago y cobertura de red.|
| 3. Gran Minería Metálica e Hidrocarburos    | Tarifa a Costo Real Pleno     | Actividades extractivas |
|    (Mirador, Fruta del Norte, bombeo crudo) | (T_real + TOU +               | de gran escala. Cero    |
|    Volumen: ~100.0 GWh/mes (1,200 GWh/año)  | FCC en estiaje). 12.2–17.1 ¢ AV2| subsidio del Estado.    |
+---------------------------------------------+-------------------------------+-------------------------+
```

##### A. Estructura de Costo Eficiente para la Agroindustria Interna (`1C-Híbrida` + Piso Legal `ARCONEL-029/25`)
La tarifa para molienda de trigo, maíz, arroz y procesamiento lácteo local cubre el `100%` del costo real `1C-Híbrida` y conserva el piso legal vigente:
1. Generación `E1` hidro amortizada en MT (`0.0245 × 1.0628`, pérdidas `2.5%` SNT + `3.5%` MT, retorno `5.0%` real): **0.0260 USD/kWh**.
2. Peaje SNT `Transelectric` puesto en MT (`CRF 3% = 5.10%`, × `0.980`): **0.0113 USD/kWh**.
3. Servicios auxiliares del SNI (CENACE, ARCONEL, reserva rodante): **0.0025 USD/kWh**.
4. `VAD` eficiente en Media Tensión (`13.8 / 22 kV`, `CRF 3% = 5.74%`, RAB neto `80%`, incobrables `<= 1.5%`): **0.0331 USD/kWh**.
- **Costo Real `1C-Híbrida` MT:** **`0.0729 USD/kWh`** → por candado legal *"nunca inferior a la actual"* rige **piso `0.0820 USD/kWh`** (`0.080–0.085`), destinando **`+0.0091 USD/kWh` (`~22 M USD/año`) al Colchón Intocable M1**.

Esta tarifa es plenamente autosuficiente y rentable para CELEC EP y las distribuidoras, pero **aísla a la comida del pueblo ecuatoriano del sobrecosto térmico de 20 a 35 ¢USD/kWh durante los meses de estiaje**.

##### B. Criterio de Selección y Filtro Forense SRI / SENAE
Para impedir que exportadores camaroneros, bananeros o pesqueros simulen ser "productores de alimentos locales" para capturar la tarifa base:
- **Cruce Mensual Obligatorio SRI-SENAE:** Se confrontan los ingresos del Formulario 101/104 del SRI con las Declaraciones Aduaneras de Exportación (DAE).
- **Regla de Proporcionalidad Estricta:** Si una empresa agroindustrial comercializa el 60% de su producción en el mercado nacional y exporta el 40%, su factura eléctrica se desagrega automáticamente: el 60% se liquida a tarifa base hidroeléctrica y el 40% se liquida a costo real pleno ($T_{\text{real}}$ + FCC).
- **Exclusión de Alimentos y Bebidas Suntuarias:** Cerveceras, licores, bebidas azucaradas, gaseosas, confitería y tabaco quedan totalmente excluidos y pagan costo real pleno desde el kWh 0.

##### C. Condicionalidad de Modulación Horaria (Desplazamiento del Pico)
Para proteger la potencia instantánea del Sistema Nacional Interconectado entre las 18:00 y las 22:00 horas, las plantas molineras deben operar sus motores de inducción pesados (500 a 2,000 HP) en **Horas Valle y Llanas (23:00 a 17:00)**. La energía consumida en `18:00–22:00` pagará la **Tarifa Pico Dinámica *Day-Ahead* `15:00`** (`~0.16–0.21` lluvias / `~0.28–0.42` estiaje + `SNT/VAD` + `FERRE`). En superávit limpio (`Valle A` 3.º, `0.062–0.068 MT`, `0%` subsidio), el acceso exige recorte AMI **`>= 20%` en Hora Pico** (sin control de precios: `~2.5 ¢/qq` de harina = `0.06%`, inauditable).

#### 4.5. Mecanismos Específicos de Fiscalización y Control de Subsidios Regresivos (Protección al 100% de Vulnerables)

A fin de profundizar el saneamiento del sector sin tocar el bolsillo de los hogares de ingresos bajos ni de los pequeños negocios, se establecen tres mecanismos específicos de fiscalización anti-fraude y retiro de subsidios regresivos ocultos:

```
+-------------------------------------------------------------------------------------------------------+
|                 MECANISMOS QUIRÚRGICOS DE FISCALIZACIÓN Y RECUPERACIÓN FISCAL REGRESIVA                |
+---------------------------------------------+-------------------------------+-------------------------+
| MECANISMO / SECTOR AUDITADO                 | IMPACTO FISCAL ANUAL (USD)    | IMPACTO EN HOGARES      |
|                                             |                               | VULNERABLES             |
+---------------------------------------------+-------------------------------+-------------------------+
| 1. Exclusión de Segundas Residencias        | +35.00 M USD / año           | CERO (Solo grava        |
|    (Departamentos de playa y veraneo)       |                               | segundas propiedades)   |
| 2. Auditoría Forense a Macro-Hurto          | +150.00 a +220.00 M USD/año | CERO (Detecta           |
|    (Piladoras, haciendas y granjas cripto)  |                               | fraude agroindustrial)  |
| 3. Costeo de Red en Urbanizaciones de Lujo  | +25.00 M USD / año           | CERO (Financiado por    |
|    (Samborondón, Cumbayá, Vía a la Costa)   |                               | promotores privados)    |
+---------------------------------------------+-------------------------------+-------------------------+
| TOTAL RECURSOS QUIRÚRGICOS RECUPERADOS      | +210.00 a +280.00 M USD     | 100% PROTEGIDOS         |
+---------------------------------------------+-------------------------------+-------------------------+
```

##### Justificación Técnica de la Eliminación de Regímenes Especiales para Gran Minería y Vehículos Eléctricos

En el marco de la simplificación regulatoria y la aplicación estricta de la *Navaja de Ockham*, se descarta la creación de categorías especiales o submediciones burocráticas para la Gran Minería y los Vehículos Eléctricos:

1. **Gran Minería e Industrias Extractivas (Cobertura Universal sin Bloque Especial):**
   - *Análisis:* En el diseño general de esta ley, **toda la gran industria, comercio y minería paga el 100% de la tarifa a costo real pleno ($T_{\text{real}}$ + TOU + Factor de Contingencia Climática)**. Mirador y Fruta del Norte son consumidores industriales en alta tensión (138/230 kV).
   - *Razón de Descarte de una "Vía Especial de Minería":* Crear una categoría jurídica aislada ("Vía 2") con sobrecargas discriminatorias o mandatos rígidos de Take-or-Pay ajenos al resto de la industria genera vulnerabilidad ante litigios en tribunales internacionales de arbitraje (CIADI) por trato discriminatorio bajo Tratados Bilaterales de Inversión (TBI). La regla general universal es invulnerable: *ninguna empresa no vital recibe subsidio*. La recaudación de la gran minería (~120 M USD/año) ya está plenamente contabilizada dentro del sinceramiento industrial general (1,500 a 1,750 M USD/año).

2. **Recarga Residencial de Vehículos Eléctricos (Absorción Matemática Automática en el Tope de 250 kWh):**
   - *Análisis Energético:* La batería de un vehículo eléctrico típico oscila entre 50 kWh (BYD Dolphin, Nissan Leaf) y 80–100 kWh (Tesla Model Y, Audi e-tron, BYD Tang). Cargar el auto tan solo dos veces al mes consume entre 100 y 160 kWh. Cargar una vez por semana (4 veces al mes) demanda entre 200 y 320 kWh mensuales.
   - *Absorción Natural:* Un hogar de clase media-alta con refrigerador, televisores, iluminación y electrodomésticos tiene un consumo base de 150 a 220 kWh/mes. Al sumar la carga del vehículo eléctrico:

$$Consumo_{\text{total}} = 180\text{ kWh (base hogar)} + 240\text{ kWh (4 cargas VE)} = 420\text{ kWh/mes}$$

   - *Mecanismo Autoejecutable:* Al existir un **tope residencial inviolable de 200 kWh/mes base (250 kWh/mes con inducción acreditada)**, los 170 kWh excedentes (o el total del volumen automotriz) caen **automática y matemáticamente en el tramo de exceso facturado al 100% de la tarifa a costo real pleno ($T_{\text{real}}$ + FCC)**.
   - *Razón de Descarte de la Submedición Dedicada ("Vía 3"):* Imponer a cada dueño de un vehículo eléctrico la compra obligatoria de un submedidor homologado (55 a 150 USD), trámites de doble contrato ante CNEL/EEQ e inspecciones domiciliarias es una traba burocrática inútil. El tope de 250 kWh diseñado por la propuesta original actúa como una barrera física natural: ningún vehículo eléctrico puede "tanquearse" con tarifa preferente porque su propia masa energética lo empuja de inmediato a la tarifa real.

##### Detalle de los Tres Mecanismos Quirúrgicos Activos:

1. **Exclusión de Segundas Residencias y Casas de Recreo:**
   - *Distorsión:* Cientos de miles de departamentos en la playa (Salinas, Tonsupa, Manta) y casas de campo permanecen desocupados 10 meses al año. Al registrar consumos de 20 a 60 kWh/mes, el sistema informático los categorizaba como "familias en pobreza extrema", otorgándoles la tarifa subsidiada más barata del país.
   - *Solución:* El cruce catastral con DINARP y SRI restringe el bloque preferente a la vivienda principal habitual. La segunda residencia paga tarifa a costo real pleno ($T_{\text{real}}$) desde el primer kWh facturado, recuperando **35.00 M USD/año**.

2. **Auditoría Forense Algorítmica y Termográfica a Macro-Fraude:**
   - *Distorsión:* El 80% de los 300 M USD de pérdidas no técnicas de CNEL EP no ocurre en asentamientos informales de barrios pobres, sino en piladoras de arroz con conexiones clandestinas directas a líneas de 13.8 kV, haciendas bananeras con bombeo nocturno ilegal y galpones clandestinos de minería de criptoactivos que trucan transformadores.
   - *Solución:* Detección satelital de anomalías de calor, balance algorítmico en transformadores de media tensión y cruce de datos de molienda y cosecha con los Ministerios de Agricultura y Producción. Reliquidación verificable de 12 a 24 meses más recargo sancionatorio proporcional previo Procedimiento Administrativo Sancionador (Arts. 248–260 COA). Recuperación: **150.00 a 220.00 M USD/año**.

3. **Infraestructura Eléctrica al 100% a Cargo de Promotores de Urbanizaciones de Lujo:**
   - *Distorsión:* Históricamente, las empresas distribuidoras invertían fondos públicos en tender alimentadores, subestaciones y cables subterráneos para proyectos inmobiliarios privados de alta plusvalía (Samborondón, Cumbayá, Vía a la Costa).
   - *Solución:* El promotor privado asume el 100% del CAPEX de red interna y subestaciones, transfiriendo los activos a la distribuidora sin costo para el erario público. Ahorro: **25.00 M USD/año**.

---

### 5. PARIDAD DE RED Y DETONANTE DE LA ENERGÍA SOLAR DISTRIBUIDA

Uno de los efectos económicos y transformadores más potentes de esta reforma es el alcance inmediato de la **Paridad de Red (Grid Parity)** para la autogeneración solar fotovoltaica en empresas y hogares de alto consumo.

#### 5.1. Comparativa del Retorno de Inversión (ROI) Solar: Con Subsidio vs. Tarifa Real Plena

```
+-----------------------------------------------------------------------------------------------------+
|                              MODELO ECONÓMICO DE PANELES SOLARES EN TECHO                           |
+-----------------------------------------+----------------------------+------------------------------+
| PARÁMETRO / INDICADOR                   | CON ESQUEMA SUBSIDIADO     | CON TARIFA A COSTO REAL      |
|                                         | (ANTERIOR)                 | (NUEVA LEY)                  |
+-----------------------------------------+----------------------------+------------------------------+
| Tarifa eléctrica de red pagada          | 8.5 a 10.0 ¢USD/kWh        | 15.7 a 24.4 ¢USD/kWh (MT–BT) |
| Costo nivelado solar (LCOE en cubierta) | 6.0 a 7.5 ¢USD/kWh         | 6.0 a 7.5 ¢USD/kWh           |
| Ahorro neto por kWh autogenerado        | 1.5 a 2.5 ¢USD/kWh         | 9.7 a 16.9 ¢USD/kWh          |
| Periodo de Recuperación (Payback)       | **9.5 a 12.0 años**        | **3.2 a 4.5 años**           |
| Tasa Interna de Retorno (TIR)           | 7.5% - 9.0%                | **24.0% - 31.5%**            |
| Viabilidad financiera para empresas     | Desincentivada             | **Altamente Rentable**       |
+-----------------------------------------+----------------------------+------------------------------+
```

- **Por qué no despegaba la energía solar:** Cuando el Estado subsidiaba artificialmente la electricidad industrial y comercial a 9 ¢USD/kWh, un empresario que evaluaba invertir 50,000 USD en paneles solares obtenía un retorno a más de 10 años, prefiriendo mantener el suministro convencional.
- **El detonante de la paridad:** Al eliminarse el subsidio y pagar la tarifa a costo real pleno (`0.157` MT / `0.190` BT normal; `0.208–0.244` estiaje), el ahorro mensual se cuadruplica. La inversión solar se amortiza en menos de 4 años, generando 20 años adicionales de electricidad prácticamente gratuita para la empresa.
- **Incentivo para el Consumidor Residencial de Alto Consumo:** Un hogar de clase media-alta que consume 600 kWh/mes pagará los primeros 200 kWh base (250 kWh con inducción acreditada) al piso preferencial (`0.102 USD/kWh`) y el excedente a costo real pleno BT (`0.190 USD/kWh` normal; `0.244` estiaje). Esto incentiva inmediatamente la instalación de un microkit solar de 1.5 a 2.5 kWp (4 a 6 paneles), borrando el exceso y reduciendo la factura al mínimo.

#### 5.2. Remisión a la Memoria de Competitividad y Optimización

El diseño operativo de *Net Billing* `70/30` (+`100%` *Peak Injection*), gestión dinámica `DERMS` / *Zero Export*, almacenamiento `BESS` (`LFP`, flujo redox, sodio-ion), el **sustento fiscal y de divisas `v5.2 + M0`** (Doble Carril `A/B`, `AMI 9028.30`, `Art. 190 COPCI`, `DAI` y balance específico del SRI) y la regulación horaria de movilidad eléctrica (`VE`) residen en [`Memoria_Tecnica_Competitividad_y_Optimizacion.md`](./Memoria_Tecnica_Competitividad_y_Optimizacion.md) (Sección 2).

---

### 6. MITIGACIÓN DEL IMPACTO INFLACIONARIO Y TRANSICIÓN PRODUCTIVA

#### 6.1. Diagnóstico del Riesgo Inflacionario de Segunda Ronda
Si bien la ley blinda a las familias (hasta 200 kWh/mes base; 250 kWh/mes con inducción acreditada) y a los comercios de alimentos básicos (hasta 500 kWh en tiendas y 800 kWh en panaderías), un encarecimiento intempestivo de la electricidad industrial podría trasladarse a los precios de bienes intermedios (envases, harinas procesadas, cadenas de frío logísticas).

#### 6.2. Estrategia Escalonada en 3 Trimestres (9 Meses General / Hasta 18 Meses con Garantía)
Para evitar un shock inflacionario, el retiro del subsidio a industrias se dosifica en **9 meses (3 trimestres)** como regla general, ampliable hasta **18 meses escalonados** exclusivamente con garantía bancaria del **10% del CAPEX** e hitos solares/PPA (`+ Clawback 15%`):
- **Trimestre 1 (Meses 1–3):** Absorción de solo el 33% del diferencial real.
- **Trimestre 2 (Meses 4–6):** Absorción del 66% del diferencial.
- **Trimestre 3 (Meses 7–9):** 100% Costo Real Pleno.

**Ventana de Inversión:** Esta ventana de 9 meses (o hasta 18 meses con compromiso auditable) coincide con el tiempo necesario para contratar e instalar plantas solares en techo y baterías BESS o firmar contratos bilaterales PPA con autogeneradores limpios.

#### 6.3. Financiamiento Verde "Techo Solar y Baterías Productivas"
La CFN (segundo piso + garantía parcial FOGAPE) y BanEcuador dispondrán de líneas de crédito verde sinceradas a tasa verde de mercado (8.5%–9.5% anual a 7 años plazo, sin subsidio fiscal ecuatoriano), gestionando activamente fondos internacionales de banca ecologista y multilateral (BID, CAF, GEF, GCF, KfW) con tasas preferenciales <= 5.0% anual (o incluso menores) asumidas por terceros internacionales. Dado que la cuota mensual del crédito solar/BESS es inferior al ahorro generado en la factura eléctrica, la inversión genera flujo de caja positivo inmediato para la empresa desde el primer mes.

---

### 7. MODELADO DE ELASTICIDAD PRECIO, CONFORT TÉRMICO Y EFECTO SUSTITUCIÓN (COSTA Y SIERRA)

#### 7.1. Elasticidad Precio y Consumo Excedente de Confort Térmico: Aire Acondicionado (Costa) vs. Calefacción y Duchas Resistivas (Sierra)
La respuesta del consumo residencial ante un sinceramiento tarifario o ante el incremento estacional por sequía (Factor de Contingencia Climática, $FCC = +0.02\text{ USD/kWh}$) no es homogénea, pero activa una potente elasticidad de sustitución tanto en la Costa cálida como en la Sierra fría:

```
+-------------------------------------------------------------------------------------------------------+
|                    COMPORTAMIENTO DE ELASTICIDAD Y EFECTO SUSTITUCIÓN EN COSTA Y SIERRA               |
+------------------------+-------------------+----------------------------+-----------------------------+
| REGIÓN / ESTRATO       | EQUIPO INTENSIVO  | REACCIÓN ANTE SEÑAL DE     | IMPACTO EN EL SISTEMA       |
|                        | DE ALTO CONSUMO   | PRECIO EN SEQUÍA (+2 ¢/kWh)| ELÉCTRICO NACIONAL          |
+------------------------+-------------------+----------------------------+-----------------------------+
| **Costa (Clima Cálido)**| Aire Acondicionado| **Sustitución Eficiente:** | Descongestiona el pico      |
| Quintiles 1, 2 y 3     | Split convencional| Apagan split; encienden    | nocturno en 350 a 400 MW.   |
| (Sensibles al precio)  | (1,200 W a 19 °C) | ventilador de 60 W y       | Reduce importación térmica  |
|                        |                   | regulan termostato a 24 °C.| a diésel en estiaje.        |
+------------------------+-------------------+----------------------------+-----------------------------+
| **Sierra (Clima Frío)**| Calefactor mica   | **Sustitución Eficiente:** | Descongestiona picos de red |
| Quintiles 1, 2 y 3     | (1,500 a 2,000 W);| Apagan calefactor; usan    | matutino (06:30) y nocturno |
| (Sensibles al precio)  | Ducha eléctrica   | frazadas/ropa térmica;     | (19:30). Ahorra agua en     |
|                        | (4,500 a 5,500 W) | migran a gas GLP o solar.  | embalses de Paute y Mazar.  |
+------------------------+-------------------+----------------------------+-----------------------------+
| **Quintiles 4 y 5**    | Confort pleno     | **Inelástica:** Mantienen  | **Financiamiento Pleno:**   |
| (Altos Ingresos en     | ininterrumpido en | climatización y calefacción| Pagan 100% costo real más   |
| ambas regiones)        | ambas regiones    | pagando el costo real + FCC| recargo 2¢, fondeando el FCC|
+------------------------+-------------------+----------------------------+-----------------------------+
```

#### 7.2. Termodinámica Comparativa de la Costa: Aire Acondicionado vs. Ventilador Eficiente
En las provincias del Litoral (Guayas, Manabí, El Oro, Los Ríos, Santa Elena), los meses de estiaje amazónico (noviembre a abril) coinciden con la época de mayor temperatura y humedad ambiental (32 °C a 36 °C). El uso irracional del aire acondicionado split a 18 °C o 19 °C dispara la demanda a niveles insostenibles:

```
+-------------------------------------------------------------------------------------------------------+
|                 ANÁLISIS COMPARATIVO DE CONSUMO EN LA COSTA: AIRE ACONDICIONADO vs. VENTILADOR         |
+------------------------------------+-----------------------------+------------------------------------+
| PARÁMETRO / INDICADOR              | AIRE ACONDICIONADO SPLIT    | VENTILADOR DE TECHO / PEDESTAL     |
|                                    | (12,000 BTU convencional)   | (Eficiencia energética motor DC)   |
+------------------------------------+-----------------------------+------------------------------------+
| Potencia eléctrica de operación    | 1,200 Watts (1.20 kW)       | 60 Watts (0.06 kW)                 |
| Uso nocturno estimado (8 horas)    | 9.60 kWh / noche            | 0.48 kWh / noche                   |
| Consumo mensual acumulado          | 288 kWh / mes               | 14.4 kWh / mes                     |
| Costo mensual a Tarifa Real Plena  |                             |                                    |
| con Recargo Sequía (21.0 ¢USD/kWh) | 60.48 USD / mes             | 3.02 USD / mes                     |
| Costo dentro del Bloque Base       |                             |                                    |
| (piso tarifario auditado 0.102 USD/kWh)   | N/A (Excede umbral de 250k) | 1.47 USD / mes                     |
+------------------------------------+-----------------------------+------------------------------------+
| AHORRO ENERGÉTICO Y MONETARIO      | Reducción del 95% en consumo y 57.46 USD de ahorro (59.01 vs base)|
+------------------------------------+------------------------------------------------------------------+
```

#### 7.3. Termodinámica Comparativa de la Sierra: Calefacción Resistiva y Duchas Eléctricas vs. Eficiencia Térmica
En los Andes ecuatorianos (Pichincha, Azuay, Tungurahua, Chimborazo, Imbabura, Loja), la creencia popular de que "en la Sierra no existe consumo intensivo de confort térmico" es físicamente falsa. El uso del "efecto Joule" (resistencia eléctrica pura para calentar aire o agua) representa el vector más ineficiente de la termodinámica:

1. **Duchas Eléctricas Tipo Lorenzetti / Corona (4,500 a 5,500 W):**
   - Una ducha eléctrica demanda **la misma potencia instantánea que cuatro aires acondicionados split operando simultáneamente** (5.0 kW vs. 4 x 1.2 kW).
   - En una familia de cuatro personas con duchas de 12 minutos diarios:
     $$4 \times (5.0\text{ kW} \times 0.20\text{ h}) \times 30\text{ días} = \mathbf{120\text{ kWh/mes}}$$
   - Estas cargas se concentran de forma destructiva en el pico matutino (06:00 a 07:30) y en el pico nocturno (18:30 a 20:30), sobrecargando las subestaciones de Quito y Cuenca.
2. **Calefactores Eléctricos Portátiles (1,500 a 2,000 W):**
   - Un calefactor de resistencia o mica de 1.8 kW encendido 6 horas en noches frías consume:
     $$1.8\text{ kW} \times 6\text{ h/noche} \times 30\text{ días} = \mathbf{324\text{ kWh/mes}}$$
   - Solo este equipo supera por sí solo todo el umbral básico residencial de 250 kWh.

```
+-------------------------------------------------------------------------------------------------------+
|            ANÁLISIS COMPARATIVO EN LA SIERRA: RESISTENCIA ELÉCTRICA vs. ALTERNATIVAS EFICIENTES       |
+------------------------------------+-----------------------------+------------------------------------+
| PARÁMETRO / INDICADOR              | CALEFACCIÓN Y DUCHA RESISTIVA| AISLAMIENTO PASIVO Y SOLAR/GAS GLP|
|                                    | (Resistencias eléctricas)   | (Termotanque solar / Calefón gas)  |
+------------------------------------+-----------------------------+------------------------------------+
| Potencia eléctrica demandada       | 1,800 W (calefactor) +      | 0 W (Calefón GLP / Termotanque     |
|                                    | 5,000 W (ducha eléctrica)   | solar térmico al vacío en techo)   |
| Consumo mensual acumulado          | 324 kWh (calefactor) +      | 0 kWh eléctricos                   |
|                                    | 120 kWh (duchas) = 444 kWh  |                                    |
| Costo a Tarifa Real + Recargo      |                             |                                    |
| Sequía (21.0 ¢USD/kWh sobre exceso)| 93.24 USD / mes             | 3.20 USD / mes (1 cilindro GLP)    |
+------------------------------------+-----------------------------+------------------------------------+
| AHORRO ENERGÉTICO Y MONETARIO      | Reducción de 444 kWh de red eléctrica y ahorro de 90.04 USD/mes   |
+------------------------------------+------------------------------------------------------------------+
```

#### 7.3.1. Calentadores Solares Térmicos (`0% IVA` `Art. 55 LORTI` + `0% arancel` COMEX): Por Qué Se Hace y Acceso Popular sin Subsidios

Para convertir el calentamiento de agua en una palanca real de ahorro familiar en la Sierra y de alivio del pico eléctrico (`06:00–08:00` y `18:30–20:30`), la **Disposición Reformatoria Segunda** incorpora al **Carril A (`0% IVA`, `Art. 55 LORTI`)** los **calentadores solares térmicos de agua por colector de tubos al vacío o placa plana (`NANDINA 8419.12` a 10 dígitos)**, neutros por origen (`Art. III GATT`) y excluyendo calefones a gas y termotanques/duchas eléctricas resistivas puras (admitiendo solo resistencia auxiliar `<= 1,500 W` integrada):

1. **Por qué exige Ley y no basta SRI ni Reglamento (`Arts. 135, 136 y 301 CRE`):** Por reserva absoluta de ley tributaria (`Art. 301 CRE`), ni el SRI ni un reglamento ejecutivo pueden crear tarifa `0% IVA` (el Ejecutivo solo baja el arancel vía `COMEX`, `Art. 305 CRE`). Su inclusión en esta ley guarda unidad de materia directa (`Art. 136 CRE`) al desplazar duchas eléctricas resistivas de `3.5–5.5 kW` en hora pico.
2. **Economía real del hogar en la Sierra (y hoteles/salud a nivel nacional):** Con agua fría (`10–14 °C`) e irradiancia andina (`4.5–5.5 kWh/m²/día`), un termosifón de tubos al vacío de `150–200 L` (`~580–650 USD` instalado con `0% IVA`) cubre el `85%–90%` del año y ahorra **`14 a 27 USD/mes`** (`170–320 USD/año`) frente a ducha o termotanque eléctrico en el tramo excedente (`0.18–0.20 USD/kWh`), logrando un **Payback de `2.0–3.5 años`** y **`2,500–4,500 USD`** de ahorro neto en `15 años` (`1.5–2.5 años` en hoteles, hostales y hospitales de Sierra, Costa y Galápagos). El sacrificio fiscal para el SRI es mínimo (`~0.5–2.0 M USD/año`).
3. **Realismo sobre hogares de menores ingresos (Mandamientos 1, 2 y 7 — Cero Regalos Estatales):**
   - **Límites físicos reales:** No es una solución universal para el `100%` de los más pobres. Quien vive en arriendo o departamento sin losa (`230–250 kg` lleno), quien carece de tubería de agua caliente (`+100–200 USD` en CPVC/termofusión) o quien usa GLP subsidiado (`1.65 USD`/cilindro) no tiene retorno inmediato ni liquidez de contado. Se **descarta regalar equipos con fondos estatales** (riesgo de sobreprecio, reventa y abandono sin mantenimiento ante sarro/agua dura).
   - **Cómo SÍ se convierte en máquina de ahorro popular sin subsidios:** Para familias populares con vivienda propia en la Sierra que hoy pagan ducha eléctrica excedente, el `0% IVA` + `0% arancel` permite financiar el equipo con **microcrédito de mercado** (cooperativas de ahorro y crédito / BanEcuador / banca privada a `12%–15%`, `36 meses` = **`~19–22 USD/mes`**), cuota que se cubre casi íntegra con el ahorro mensual de planilla (`14–27 USD/mes`), dejando agua caliente prácticamente gratuita los siguientes `12+` años. Para inquilinos sin losa, la respuesta inmediata de bajo CAPEX (`10–15 USD`) son cabezales ahorradores (`<= 6 L/min`) y regulación eficiente de ducha.

#### 7.4. Justificación del Techo Nacional Unificado (200 kWh Base / 250 kWh con Inducción, Sin Excepciones Geográficas)
La fijación estricta de **200 kWh/mes base (250 kWh/mes con cocina de inducción acreditada) como umbral único nacional** (eliminando cualquier excepción geográfica de 300 kWh en la Costa) se fundamenta en tres verdades de física y equidad:
1. **Tratamiento Equitativo del Confort:** Tanto el enfriamiento por aire acondicionado en Guayaquil como el calentamiento por calefactores o duchas de alta resistencia en Quito constituyen consumos excedentes de confort térmico que deben pagar su costo real si superan el límite de subsistencia.
2. **Suficiencia Vital Demostrada:** 200 kWh/mes base (y +50 kWh para cocción por inducción) cubren holgadamente refrigeración eficiente, iluminación LED, televisión, conectividad y hasta tres ventiladores de 60 W encendidos 12 horas al día en la Costa (64.8 kWh/mes), o electrodomésticos básicos en la Sierra.
3. **Señal Económica Universal en Estiaje:** Al unificar el techo en 200/250 kWh, se envía una señal idéntica a todo el país: durante la sequía, quien use la red para climatizar o calentar por encima de lo básico asume el costo real pleno BT (`0.190 USD/kWh` normal / `0.244` estiaje) más el recargo estacional de 2 centavos ($FCC = 0.020\text{ USD/kWh}$).

#### 7.5. El Recargo Estacional de Sequía (+0.02 USD/kWh) y la Bonificación por Ahorro del 10%
- Durante los meses de estiaje declarados por CENACE, todo kWh excedente (`>200/250 kWh`) paga **0.210 USD/kWh** en llano de transición (`0.190 + 0.020` FCC; `0.264` en estiaje pleno) y hasta **0.280 USD/kWh** en horas pico (18:00 a 22:00).
- **Gatillo de Bonificación por Ahorro en Estiaje (Anti-Inflado — Art. 5):** Si el hogar reduce su consumo mensual en al menos un **10%** frente al **promedio móvil de los últimos 3 años del mismo mes atado al código CUEN** (excluyendo nueva instalación solar), accede a una **rebaja máxima del 50% del FCC**.
- **Resultado en Planilla:** Un hogar con inducción que sustituye split por ventilador en la Costa, o apaga el calefactor y optimiza duchas en la Sierra, reduce su consumo de 440 kWh a 240 kWh/mes, quedando por debajo de los 250 kWh y viendo caer su factura mensual de **58 - 80 USD a solo 24.48 USD/mes (-58% a -69% de reducción en planilla)**.

---

### 8. COMPLEMENTARIEDAD HIDRO-SOLAR EN TEMPORADAS DE ESTIAJE

Existe una sinergia meteorológica crucial en el Ecuador:
- Durante la temporada seca o de estiaje en los Andes orientales (que alimenta a las cuencas de Paute, Mazar y Coca Codo), la nubosidad disminuye drásticamente, registrándose los niveles más altos del año de irradiancia solar global horizontal (GHI) en la Sierra y Costa ecuatoriana (5.2 a 6.0 kWh/m²/día).
- Al masificarse la autogeneración solar en empresas y techos residenciales:
  1. Durante las horas diurnas (08:00 a 16:30), la red se alimenta de energía solar descentralizada;
  2. Las compuertas de los embalses hidroeléctricos pueden cerrarse durante el día, **ahorrando agua para turbinarla en las horas de máxima demanda nocturna (18:00 a 22:00)**;
  3. Se minimiza el encendido de plantas térmicas a diésel y la importación de energía cara desde Colombia, reduciendo el monto del Factor de Contingencia Climática ($FCC$) que paga la sociedad.

---

### 9. TARIFAS HORARIAS DINÁMICAS (TIME-OF-USE), MEDICIÓN INTELIGENTE (AMI) Y RÉGIMEN DE GARANTÍA REEMBOLSABLE (v4.0)

#### 9.1. La Curva de Carga Horaria y el Aplanamiento del Pico Nacional
La demanda eléctrica en el Ecuador experimenta tres fases horarias claramente diferenciadas durante el ciclo diario de 24 horas:
1. **Horas Valle y Supervalle (23:00 a 06:00 y horas de sol pico 10:00 a 14:00):** La demanda cae a mínimos de 1,700 a 2,000 MW. Sobra agua en las hidroeléctricas de pasada o radiación solar en los techos. El costo marginal es mínimo (~2.5 a 4.5 ¢USD/kWh).
2. **Horas Llanas (06:00 a 18:00 y 22:00 a 23:00):** Demanda moderada comercial e industrial continua (~2,200 a 2,400 MW).
3. **Horas Pico o de Máxima Demanda (18:00 a 22:00):** Coincide el retorno de las familias a los hogares con el comercio activo. La demanda trepa bruscamente hasta **4,800 a 5,000 MW**. Al no haber sol y descender los embalses, el sistema debe encender termoeléctricas caras a diésel e importar desde Colombia a costos de 25 a 35 ¢USD/kWh.

**Impacto del Esquema Horario Integral: `Valle A / B / C / D` (`0%` Subsidio) y `Pico Dinámico Day-Ahead 15:00` (`Art. 7`):**
- La tarifa de superávit (`23:00–06:00` en lluvias `~250–650 MW` y `10:00–14:00` solar; **`0 MW` en estiaje**) **nunca baja de los cables+O&M** (`MT >= 0.0586`, `BT >= 0.0744`). Se asigna en cuatro niveles (seis segmentos), con **corte inverso `D → C → B → A` (`6 → 1`)** al superar el `80%` del superávit limpio:

| Nivel | Orden de Prioridad | Piso (`0%` Subsidio) | Candado Anti-Canibalización y Técnico |
| :--- | :--- | :--- | :--- |
| **Valle A** *(Vital)* | 1.º **Micro alimentos (`N1/N2`)**<br>2.º **Agua potable (`P2-2`)**<br>3.º **Alimentos `N3` local** | BT `0.075–0.080`<br>MT `0.059–0.062` (ref. `0.060`)<br>MT `0.062–0.068` | `N1/N2`: bloque vital `0.102 BT` intacto; Valle solo excedente `> 500/800 kWh` o recorte pico.<br>`P2-2`: AMI `<= 30%` en Pico `18–22h`.<br>`N3-B`: AMI `>= 20%` recorte en Pico (sin control de precios). |
| **Valle B** *(Colectivo)* | 4.º **Transporte Masivo (`P2-1`)** + Salud/Educ. `BESS` | AV1 `0.048–0.055` / MT `0.060` | Solo autoconsumo tracción/cochera; bloqueada reventa. |
| **Valle C** *(Confort/Lujo)* | 5.º **Autos eléctricos (`VE`)** y clima AMI | BT `0.085–0.102` (ref. `0.090`) | Sube desde `0.065`: cubre `100%` cables BT (`0.0744`) + margen al Colchón M1. |
| **Valle D** *(Day-Ahead `15:00`)* | 6.º **Industria general, minería, export., `BESS` com.** | Marginal CENACE + `100%` SNT/VAD + margen | Jamás tarifa fija barata; solo vertimiento real no embalsable. |

- **Pico Dinámico *Day-Ahead* `15:00` (`18:00–22:00`):** Curva vinculante publicada diariamente por CENACE a las **`15:00`** (`~0.16–0.21 USD/kWh` en lluvias hasta `~0.28–0.42 USD/kWh` en estiaje + `SNT/VAD` + `FERRE`; sin sorpresas intradiarias). **Obligatorio** en no residenciales `MT/AT` y `BT > 800 kWh/mes` (incluye `N3`, agua `P2-2`, transporte `P2-1`, riego `P1`, lotes/autoclaves `CNMB` y excedentes `> 500/800 kWh` de `N1/N2`). **Excepciones físicas expresas:** Hospitales `RPIS`/emergencias (`UCI`, quirófanos, diálisis; voluntario solo con `BESS`), bloque vital `N1/N2 <= 500/800 kWh`, escuelas fiscales diurnas y residenciales `<= 350 kWh/mes` (`0–200/250` siempre exentos; punta solo en `> 350 kWh` con AMI).
- **Física, Transición *Clawback* y Realidad Geográfica del Bombeo de Agua (`P2-2`):** Bombear de madrugada no reduce `kWh` físicos (`E = m · g · h / η`), pero evita el Pico `18–22h` los **365 días** (`~80–120 MW` liberados) y usa **`Valle A` (`0.060 MT`, `0%` subsidio)** en lluvias. **Neutralidad tecnológica regional:** en **Guayas** (Chongón–Colonche: Tres Cerritos/Cerro Azul), **Manabí** (colinas costeras), **El Oro** (pie de monte Casacay/La Esperanza/El Vergel) y **Los Ríos oriente** (Montalvo, Ventanas, Buena Fe) convienen reservorios en lomas/estribaciones; en la **llanura aluvial de Los Ríos centro/oeste** (Babahoyo —solo Cerro Cacharí aislado—, Vinces, Baba, Palenque) o cantones planos, tanques elevados o cisterna+`VFD`/solar/`BESS`. **Transición opcional de obra (`18–24m` a `0.082 MT` Llano; Pico pleno):** prohibida por mero proceso SERCOP; exige **Mes 3** contrato adjudicado + fondos BDE bloqueados + anticipo, **Mes 12** `>= 50%` avance físico, **Mes 18–24** verificación AMI (`<= 30%` Pico) y ***Clawback* BCE `100%` + interés moratorio**.
- **Desplazamiento de Carga (*Load Shifting*):** Panaderías artesanales amasan de madrugada (`02:00–06:00`), industrias flexibles programan turnos según la curva *Day-Ahead* `15:00` y los hogares AMI programan recarga de VE o climatización fuera del pico nocturno.

#### 9.2. Infraestructura de Medición Avanzada (AMI - Medidores Inteligentes)
Para que el usuario pueda facturar con tarifas horarias y aprovechar el Net Billing 70/30 industrial (y 1:1 en microgeneración residencial `<= 10 kWp`), es indispensable la transición tecnológica de los antiguos medidores electromecánicos a **medidores inteligentes bidireccionales con telemetría**:
- Registro por intervalos de 15 minutos de energía activa y reactiva.
- Corte y reconexión remota inmediata (reduciendo cuadrillas y costos operativos de campo).
- **Arquitectura de comunicación real en Ecuador (sin depender de `LTE-M` ni SIM por casa):** red vecinal FAN **`RF-Mesh / Wi-SUN` (915 MHz libre)** o **`G3-PLC`** hacia **1 concentrador `DCU` por transformador (200–500 viviendas)** —estándar ya desplegado por CNEL y Centrosur (BID-RSND)—; solo el `DCU` usa **1 enlace WAN `4G LTE` ordinario (Claro/Movistar/CNT) o fibra** (`~0.02–0.05 USD/medidor-mes`), y **`4G LTE Cat-1 bis`** aplica únicamente a medidores rurales aislados.
- Detección instantánea de fraudes, manipulaciones y pérdidas no técnicas.

#### 9.3. Modelo Económico del Medidor Inteligente AMI (Blindaje v4.0: Voluntario <= 200 kWh y Depósito 100% Costo Reembolsable)
Históricamente, en el Ecuador la provisión de medidores ha sufrido escasez crónica de inventarios y demoras superiores a un año. En la arquitectura **v4.0/v4.1**, se elimina cualquier cobro compulsivo a familias de bajo consumo:
- **Voluntario para Hogares `<= 200 kWh/mes` con Medidor Funcional:** Ningún hogar con consumo básico está obligado a cambiar su medidor ni a pagar cuotas adicionales.
- **Recambios por Conveniencia de la Distribuidora (Sin Cuota Extra):** Cuando la distribuidora sustituye un medidor funcional por conveniencia operativa, lo amortiza manteniendo temporalmente el cargo de comercialización en `1.414 USD/mes` (`1.00–1.15 USD/mes` en transición 3–5 años mientras convive nómina `LOEP`, convergiendo a **`~0.85–0.95 USD/mes`** en régimen) sin cobrar cuotas extra ni derogar la Ley Orgánica de Defensa del Consumidor.
- **Nuevos Suministros o Solicitud Voluntaria (Tarifa `Valle C` `0.085–0.102 USD/kWh` BT):** Rige un **Depósito de Garantía Patrimonial Reembolsable** equivalente al **100% del costo de adquisición a escala** (`55.00 a 65.00 USD`, diferido a 36 meses sin intereses = `1.53 a 1.81 USD/mes`, **100% reembolsable** al cierre del contrato). Los costos operativos de telemetría/siniestralidad se reconocen en el VAD regulado, sin recargo sobre el depósito.

| Componente / Concepto | Valor Monetario Estimado | Propósito Técnico |
| :--- | :--- | :--- |
| Costo de compra consolidada a escala (AMI bidireccional) | 55.00 a 65.00 USD | Equipo de telemetría homologado |
| **Depósito de Garantía Reembolsable (100% Costo, solo nuevos/voluntarios)** | **55.00 a 65.00 USD** | Saldo patrimonial 100% reembolsable al usuario |
| **Financiamiento social diferido a 36 meses sin intereses** | **1.53 a 1.81 USD/mes** | Cuota opcional solo en nuevos suministros o solicitud voluntaria |

#### 9.4. Viabilidad Jurídica: Respeto a la Ley de Defensa del Consumidor
Al establecer el carácter voluntario para hogares `<= 200 kWh/mes`, la amortización interna en recambios por conveniencia de la distribuidora y la figura de depósito 100% reembolsable (no venta mercantil) para nuevos suministros, la reforma **respeta íntegramente la Ley Orgánica de Defensa del Consumidor (Art. 40)** y queda blindada ante la Corte Constitucional.

#### 9.5. Sostenibilidad Financiera: Prohibición de Servicio a Pérdida y Recaudación Directa sin Comisión (BCE SCI/SPI)
- **Retorno `1C-Híbrida`, *Price Cap* `50/50` y Colchón Intocable M1 (0% Fuga IR/Utilidades):** La ley fija **`0.0%`** sobre combustible *pass-through*, incobrables **`<= 1.5%`**, **`5.0%`** hidro/renovables, **`4.0%`** térmicos públicos y **`3.0%`** base redes `SNT/VAD` (escalable a **`8.0%` real** vía **`50/50`** bajo techo `ARCONEL`): **`70%`** CAPEX obra certificada (`0%` IR Art. 9.2 LORTI / Art. 41 LOEP y `0%` utilidades Art. 328 CRE en empresas `>50%` estatales) y **`30%` Colchón Intocable M1** (`600–750 M USD` AAA/BCE, 3 gatillos técnicos objetivos).
- **Descarte del Descuento del `2%` por Pronto Pago (Cero Fugas ni Efecto "Black Friday"):** Un descuento del `2%` sobre la facturación nacional (`~2,450–2,849 M USD/año`) genera una fuga de **`30 a 57 M USD/año`** (concentrada en grandes usuarios ya automatizados) o fuerza a inflar la tarifa base para compensarlo. Por rigor financiero (Mandamientos 2 y 7) queda prohibido todo descuento sobre el kWh.
- **Incentivo Real sin Subsidio (Débito Directo BCE `SCI/SPI` a `0.00 USD`):** Al habilitar domiciliación directa sin comisión externa trasladada al usuario, cada hogar ahorra **`~0.40 USD/mes` (`~4.80 USD/año`)** frente a corresponsales/ventanillas bancarias hoy mismo (superior al antiguo `2%` en planillas básicas) y **`~0.91 USD/mes`** sumado a la rebaja AMI en comercialización (`-0.51 USD/mes` en régimen), con `0 USD` de merma tarifaria.

#### 9.6. Telemetría AMI, Débito Granular BCE, Escudo MET y Subrogación Líquida (Art. 60 LOSPEE)
Para erradicar la cartera incobrable municipal sin violar la autonomía de los GADs (Arts. 238/264 CRE), el debido proceso (Art. 76 CRE) ni confiscar fondos bomberiles, el Art. 60 implementa cuatro mecanismos coordinados:
1. **Telemetría AMI Hora a Hora, Débito Granular BCE, Escudo MET eSIGEF y *Payment Split* (`COPLAFIP Art. 166.1 / COOTAD Art. 200`):** Cada distribuidora habilita un portal AMI abierto al GAD. El débito BCE opera **suministro por suministro y cuenta por cuenta** (un reclamo en un medidor no congela a los demás). Ningún débito excede la deuda neta descontado el atraso MET (`> 30d`) certificado por eSIGEF. Por mora `> 60d` sin escudo MET ni convenio, opera *payment split* eSIGEF→BCE con techo de inembargabilidad **`25%`** (**`35%`** si caducó convenio por retiro unilateral).
2. **Prohibición de CETES Forzosos, Subrogación Líquida (`> 60d`) e Intangibilidad de Bomberos (`Art. 51 CT`):** Prohíbense CETES o bonos sin flujo. Atrasos MET `> 60d` se subrogan al PGE con dólares reales vía: (i) cruce 1:1 contra combustible térmico de CELEC EP con Petroecuador; (ii) Notas de Crédito SRI endosables (`97%–99%`); y (iii) prelación Nivel 2 en la CUT. **Bomberos es 100% intangible**; retención máx. **`30%`** en tasa de basura solo por mora nueva `> 60d` bajo convenio vigente (90d históricos).
3. **Cero *Solve et Repete*, Piso Histórico (`80%`), Separación `180d` y Corte Exclusivo en Lo Desconectable:** Impugnar cuesta `0 USD` (`Arts. 75/173 CRE`); suspender cautelarmente exige afianzar `min[Factura, 80% prom. 6m]` (`Art. 229 COA`). Prohibido cortar servicios esenciales (`Art. 326.15 CRE`); se independizan medidores en **180 días** y solo se corta lo desconectable con aviso de 5 días hábiles.
4. **Responsabilidad Administrativa (`LOCGE / COOTAD`):** Mora culposa `> 60d` activa examen especial CGE y remisión al órgano competente del COOTAD (sin destitución automática Art. 212 CRE); controversias en vía contencioso-administrativa (`Art. 42.4 LOGJCC`).

---

### 10. RÉGIMEN DE ESTIAJE, SEQUÍAS Y CONTINGENCIA HIDROLÓGICA

#### 10.1. Mecánica del Despacho en Cascada ante Sequía
Cuando la cota de los embalses hidroeléctricos desciende por debajo de los niveles de seguridad operativa (Mazar a menos de 2.115 msnm, Paute a menos de 1.975 msnm):
1. La disponibilidad de energía hidroeléctrica barata disminuye.
2. El sistema despacha obligatoriamente la siguiente energía más económica disponible:
   - Solar fotovoltaica y eólica diurna;
   - Generación a biomasa de ingenios azucareros;
   - Centrales térmicas a gas natural local (Termogas Machala);
   - Centrales a búnker y fuel oil;
   - Como último recurso: turbinas térmicas a diésel e importaciones internacionales.
3. Para los bloques preferentes (200 kWh residencial base / 250 kWh con inducción y 500/800 kWh alimentario), se asigna contablemente la energía más barata que quede en el despacho en ese momento. Al agotarse la hidroelectricidad, la tarifa de dichos bloques absorberá únicamente el incremento real de la fuente sustituta más económica disponible.

#### 10.2. El Factor de Contingencia Climática por Estiaje ($FCC$)
El incremento del costo de despacho se refleja en un rubro temporal denominado **Factor de Contingencia Climática ($FCC$)**:

$$FCC_m = \frac{\sum_{i} (C_{\text{fuente }, i} - C_{\text{base}}) \times E_i + C_{\text{importaciones}}}{E_{\text{total facturada}}}$$

#### 10.3. Publicidad Previa Obligatoria y Transparencia
- El Ministerio de Energía y la ARCONEL tienen la obligación legal de anunciar el inicio de la temporada de ajuste con al menos **15 días de anticipación**.
- Se prohíben aumentos retroactivos o sorpresivos.
- En la planilla mensual del usuario se imprime un gráfico didáctico y el valor exacto del $FCC$, detallando cuántos centavos por kWh corresponden al estiaje y la fecha proyectada de cese.

#### 10.4. Regla de Mantenimiento Temporal y Cero Déficit
- La tarifa ajustada con el $FCC$ se mantendrá en vigencia **de manera continua hasta que se liquide y cancele el 100% de los pasivos generados durante la sequía** (pagos pendientes de combustibles a Petroecuador, liquidaciones comerciales con Colombia y Perú, contratos de generación de emergencia).
- Una vez que los embalses recuperen sus niveles normales y la cuenta de costos de contingencia llegue a saldo cero, el $FCC$ se desactiva de forma automática por resolución de ARCONEL, retornando las tarifas a sus valores base.

---

### 11. FONDO ESPECIAL DE REINVERSIÓN Y RESILIENCIA ELÉCTRICA (FERRE)

Uno de los aportes cardinales del proyecto es la gestión del excedente económico ("si sobra algo").

```
                                  FLUJO DE RECURSOS DEL SISTEMA
                                 ┌──────────────────────────────┐
                                 │ Recaudación Total Tarifaria  │
                                 └──────────────┬───────────────┘
                                                │
                                                ▼
                                 ┌──────────────────────────────┐
                                 │  Costos Operativos Reales,   │
                                 │  Combustibles e Importación  │
                                 └──────────────┬───────────────┘
                                                │
                                      ¿Existe Remanente?
                                                │
                                ┌───────────────┴───────────────┐
                                │                               │
                                ▼                               ▼
                         [SÍ: Superávit]                  [NO: Equilibrio]
                                │                               │
                                ▼                               ▼
               ┌──────────────────────────────────┐      [Cero Déficit]
               │ Fondo de Reinversión (FERRE)     │
               │ (Fideicomiso Intangible)         │
               └────────────────┬─────────────────┘
                                │
       ┌────────────────────────┼────────────────────────┬──────────────────────┐
       ▼                        ▼                        ▼                      ▼
 [Mantenimiento           [Baterías BESS           [Transmisión y         [Transición y
 Mayor de Centrales]      y Renovables]            Subestaciones SNT]     Resiliencia Galápagos]
```

#### 11.1. Blindaje Jurídico contra la Discrecionalidad Fiscal
- En el pasado, los excedentes de las empresas públicas del sector energético eran absorbidos por el Ministerio de Finanzas para financiar gasto corriente, salarios de la burocracia o subsidios políticos.
- La ley declara a los excedentes del sector eléctrico como **patrimonio autónomo, intangible e intransferible**.
- Queda prohibida su reversión a la Cuenta Única del Tesoro Nacional.

#### 11.2. Asignación Estratégica del FERRE:
1. **Mantenimiento Preventivo y Mayor:** Garantizar que turbinas, rodetes, transformadores y generadores térmicos tengan repuestos y mantenimiento a tiempo, evitando que salgan de servicio durante los estiajes.
2. **Almacenamiento Energético (BESS):** Financiar la instalación de bancos de baterías de ion-litio a gran escala que acumulen los excedentes de energía solar diurna e hidroeléctrica nocturna para inyectarla en horas pico (18:00 a 22:00).
3. **Reforzamiento del Sistema Nacional de Transmisión (SNT):** Eliminar cuellos de botella en líneas de 230 kV y 500 kV para evacuar energía renovable desde las zonas de generación hacia los grandes centros de consumo.
4. **Resiliencia en Galápagos:** Incrementar la penetración eólica y solar en el archipiélago para reducir al mínimo el consumo de combustibles fósiles.

#### 11.3. Modelación Cuantitativa del Rubro de Resiliencia de 1 Centavo (0.01 USD/kWh): Solución de Fondo y Ganancias de Reinversión

Para transformar el sector eléctrico de un sistema crónicamente quebrado a uno solvente con capacidad de inversión continua, la incorporación de un rubro de resiliencia de **un centavo de dólar por kilovatio-hora (0.01 USD/kWh)** representa una palanca financiera de enorme potencia:

```
+-------------------------------------------------------------------------------------------------------+
|                    RECAUDACIÓN Y CAPACIDAD DE INVERSIÓN DEL RUBRO DE 1 CENTAVO (FERRE)                |
+---------------------------------------------+-----------------------------+---------------------------+
| ESCENARIO DE APLICACIÓN                     | ENERGÍA FACTURABLE ANUAL    | RECAUDACIÓN NETA ANUAL    |
+---------------------------------------------+-----------------------------+---------------------------+
| **Escenario A: Tarifa General Universal**   | 28,000 GWh / año            | **280.00 M USD / año**   |
| (Aplica a toda la energía facturada)        | (28,000,000,000 kWh)        |                           |
| **Escenario B: Modulado y Progresivo**      | 19,250 GWh / año            | **192.50 M USD / año**   |
| (Exonera 200/250 kWh base; aplica a resto) | (19,250,000,000 kWh)        |                           |
+---------------------------------------------+-----------------------------+---------------------------+
```

* **Poder Adquisitivo del Fondo en el Mundo Real:**
  1. **Año 1:** Financiamiento e instalación de **250 MW / 1,000 MWh en sistemas de baterías BESS** en subestaciones críticas (Trinitaria, Pascuales, Dos Cerritos, Tisaleo). Esto inyecta 250 MW en la hora pico nocturna (18:00 a 22:00), eliminando de golpe los racionamientos por déficit de potencia.
  2. **Año 2:** Recuperación y modernización mayor de la central termoeléctrica a gas natural local Termogas Machala (incorporando ciclo combinado) y dragado/desarenado de sedimentos en Coca Codo Sinclair y Paute.
  3. **Año 3:** Blindaje de redes de distribución, subestaciones y telemetría de CNEL EP, reduciendo pérdidas del 20% al 12% (ahorrando otros 150 M USD/año recurrentes).
* **Impacto en el usuario:**
  - Para un usuario que consume 200 kWh (dentro del bloque protegido), el impacto es de 0.00 USD en el Escenario B o de apenas **2.00 USD al mes** en el Escenario A.
  - El usuario prefiere pagar 2.00 USD más al mes antes que sufrir apagones que le queman los electrodomésticos, le pudren la comida en la refrigeradora o lo obligan a gastar 150 USD en gasolina para un generador ruidoso.

#### 11.4. Palancas de Financiamiento, Reducción de WACC y Destrabe Regulatorio

Las secciones de titularización `FERRE` (Bonos Verdes `1,200–1,500 M USD`), Obras por Impuestos (`v5.0`), Fideicomiso Mercantil Irrevocable y Arbitraje Contractual (`M1` — `-200–350 bps WACC`), *capping* de pérdidas `CNEL EP` (`8.5%`), permisología `MAATE/COGEP` (`M2`) y las **ocho (8) optimizaciones de ingeniería estructural** (incluyendo conductores `#4 Al / #6 Cu` `v5.2`) fueron trasladadas a [`Memoria_Tecnica_Competitividad_y_Optimizacion.md`](./Memoria_Tecnica_Competitividad_y_Optimizacion.md) (Secciones 3 y 4) para aislar el análisis de costos y competitividad regional del núcleo tarifario.

---

### 12. MODELO DE SIMULACIÓN TARIFARIA Y ESTUDIOS DE CASO REALES (ANTES VS. DESPUÉS)

A fin de comprobar el comportamiento microeconómico y el impacto financiero real en las planillas de los distintos usuarios de la economía ecuatoriana, se modelan doce (12) casos representativos comparando el régimen subsidiado histórico frente al régimen de la presente Ley:

```
+-------------------------------------------------------------------------------------------------------------------+
|               MATRIZ DE SIMULACIÓN TARIFARIA: IMPACTO EN PLANILLA ANTES VS. DESPUÉS (12 CASOS)                    |
+----------------------------------------+----------------+--------------+---------------+------------+-------------+
| CASO / CATEGORÍA DE USUARIO            | CONSUMO MENSUAL| ANTES (USD)  | DESPUÉS (USD) | VARIACIÓN  | IMPACTO     |
+----------------------------------------+----------------+--------------+---------------+------------+-------------+
| 1. Hogar Vulnerable / Clase Media      | 180 kWh/mes    | 17.10 USD    | 18.36 USD     | +7.4%      | AUDITADO    |
|    (Con AMI + Débito BCE SCI/SPI)      | 180 kWh/mes    | 17.10 USD    | 17.45 USD*    | +2.0%      | AHORRO -0.91|
| 2. Hogar Confort / Auto Eléctrico (VE) | 420 kWh/mes    | 44.10 USD    | 57.80 USD     | +31.1%     | REAL        |
|    (Modulando recarga a Valle C 0.090) | 420 kWh/mes    | 44.10 USD    | 40.80 USD     | -7.5%      | CERO SUBS.  |
| 3. Panadería Artesanal de Barrio       | 750 kWh/mes    | 75.00 USD    | 76.50 USD     | +2.0%      | PROTEGIDO   |
| 4. Molino Harina/Trigo (Consumo Local) | 1,500,000 kWh  | 117,000 USD  | 156,750 USD   | +34.0%     | SECTORIAL   |
|    (70% harina local / 30% exportación)| (1.5 GWh/mes)  | (Plana subv.)| (Desagregada) | (Solo exp.)| EXTERNO     |
| 5. Agroexportadora Camaronera (100%)   | 350,000 kWh    | 28,700 USD   | 54,950 USD    | +91.5%     | COSTO REAL  |
|    (120 ha electrificadas MT 0.157)    | (350 MWh/mes)  | (Subvencion.)| (Ahorra 50.1k | (vs diésel | EN DIVISAS  |
|                                        |                |              | vs diésel WTI)| 3.00/gal)  |             |
| 6. Gran Minería Metálica (Mirador)     | 45,000,000 kWh | 3,150,000 USD| 5,490,000 USD | +74.3%     | RENTA       |
|    (62 MW continuos en AV2 230 kV)     | (45 GWh/mes)   | (7.0 ¢/kWh)  | (12.2 ¢ AV2)  | (+28.1M/a) | EXTRACTIVA  |
| 7. Adulto Mayor Vulnerable (1 medidor) | 48 kWh/mes     | 2.28 USD     | 2.45 USD      | +7.4%      | VITAL       |
| 8. Mansión con Fraude 3ra Edad         | 450 kWh/mes    | 21.38 USD    | 62.80 USD     | +193.8%    | FIN AL      |
|    (Sauna, piscina, aire acondicionado)| (450 kWh/mes)  | (Fraude LOPAM| (Fin de trampa| (+41.42)   | FRAUDE      |
| 9. Agua Potable y Saneamiento (P2-2)   | 450,000 kWh    | 36,900 USD   | 43,200 USD    | +17.1%     | P2-2 LLANO  |
|    (60% Valle A 0.060 + 40% P2-2 0.096)| (450 MWh/mes)  | (8.2 ¢/kWh)  | (33,480 USD)  | (-9.3% ll.)| VALLE A 0%  |
| 10. Junta Riego Campesino (P1)         | 25,000 kWh     | 1,950 USD    | 2,050 USD     | +5.1%      | SOBERANÍA   |
|    (Sin tarifa plana Pico 18–22h)      | (25 MWh/mes)   | (7.8 ¢/kWh)  | (8.2 ¢ hidro) | (Campesino)| POPULAR     |
| 11. Farmacéutica Nacional de Genéricos | 120,000 kWh    | 9,600 USD     | 9,840 USD     | +2.5%      | SALUD       |
|    (Sueros parenterales y CNMB)        | (120 MWh/mes)  | (8.0 ¢/kWh)  | (8.2 ¢ hidro) | (Básico)   | PROTEGIDA   |
| 12. Cemento / Siderurgia (AV1 138 kV)  | 8,000,000 kWh  | 600,000 USD   | 1,056,000 USD | +76.0%     | TRANSICIÓN  |
|    (Planta cementera horno clinker AV1)| (8 GWh/mes)    | (7.5 ¢/kWh)  | (13.2 ¢ AV1)  | (9-18 m)   | COBERTURA   |
+----------------------------------------+----------------+--------------+---------------+------------+-------------+
```

*(Nota Caso 1: `18.36 USD` de energía a `0.102 USD/kWh` menos `0.91 USD/mes` de ahorro real en comercialización AMI `-0.51` en régimen y eliminación de comisión bancaria externa `-0.40` vía BCE `SCI/SPI` = `17.45 USD` netos comparables).*

#### Análisis Detallado de los Estudios de Caso:

1. **Caso 1: Hogar Familiar Típico (180 kWh/mes):**
   - *Comportamiento:* Permanece bajo el techo de 200 kWh/mes base (250 kWh con inducción). Se liquida al piso `1C-Híbrida` (`0.102 USD/kWh` = `18.36 USD/mes`, incluyendo reposición + pérdidas en cascada + `5.0%` hidro/renovables y `3.0%` base redes, `0.0%` combustible). Con Comercialización Optimizada AMI (`-0.51 USD/mes` en régimen; `-0.26` a `-0.36` en transición) y Débito Automático Directo BCE `SCI/SPI` (`-0.40 USD/mes` comisión de corresponsal bancario), ahorra hasta `0.91 USD/mes` reales (equivalente comparable `~17.45 USD/mes`).

2. **Caso 2: Hogar con Movilidad Eléctrica o Confort Intensivo (420 kWh/mes):**
   - *Física del Consumo:* 180 kWh base del hogar + 240 kWh por 4 recargas completas de un vehículo eléctrico con batería de 60 kWh.
   - *Liquidación sin Modulación:* Los primeros 250 kWh (con inducción) pagan `0.102 USD/kWh` (`25.50 USD`) y los 170 kWh excedentes pagan tarifa real plena BT normal `0.190 USD/kWh` (`32.30 USD`; `0.244` en estiaje), totalizando **`57.80 USD/mes` (`+31.1%`)**. El usuario asume el costo real de su movilidad.
   - *Efecto Eficiente con TOU (con medidor AMI):* Si programa el cargador en **`Valle C` (`23:00–06:00` lluvias / `10:00–14:00` solar a `0.090 USD/kWh` BT, rango `0.085–0.102`, cubriendo `100%` de cables BT `0.0744` sin subsidio a vehículos particulares)**, el excedente vehicular cuesta `15.30 USD`, logrando una planilla de **`40.80 USD/mes` (`-7.5%` vs `44.10 USD` actual y `-29.4%` vs `57.80 USD` sin modular)**.

3. **Caso 3: Panadería Artesanal Popular (750 kWh/mes):**
   - *Comportamiento:* Amparada bajo el Bloque de Soberanía Alimentaria Nivel 2 (hasta 800 kWh/mes) para cubrir amasadoras industriales de 4 HP y cuartos de fermentación al piso auditado (`76.50 USD/mes`, con ahorro adicional de `0.91 USD/mes` al activar AMI + débito directo BCE `SCI/SPI`, sin subsidiar el kWh), blindando el pan popular.

4. **Caso 4: Gran Molino de Trigo y Harina Nacional (1.5 GWh/mes con Cruce SRI-SENAE):**
   - *Mecanismo:* La empresa destina el 70% a abastecer panaderías locales y exporta el 30% a mercados andinos.
   - *Desagregación:* 1,050,000 kWh se liquidan a tarifa base hidroeléctrica eficiente en media tensión (`0.082 USD/kWh` = `86,100 USD`). La cuota exportada de 450,000 kWh (verificada con DAE del SENAE) se liquida a tarifa plena MT `1C-Híbrida` + `FERRE` (`0.157 USD/kWh` = `70,650 USD`; `0.208` en estiaje).
   - *Resultado:* Factura total de **`156,750 USD/mes` (`+34.0%`)**. El grueso del incremento recae en la fracción exportada en dólares; el quintal de harina para el mercado interno conserva una tarifa eficiente `P1` sin subsidio.

5. **Caso 5: Gran Agroexportadora Camaronera (350 MWh/mes — 100% Exportación, Hallazgo #2):**
   - *Comportamiento:* Finca de 120 ha con aireadores y bombeo trifásico continuo. Corrige el subsidio oculto previo (`0.112` inventado) y factura al 100% en costo real pleno MT (`0.157 USD/kWh` = **`54,950 USD/mes`, `+91.5%`**; `0.208` = `72,800 USD/mes` en estiaje).
   - *Por Qué es Competitivo y Sin Subsidio:* Aun pagando `0.157` pleno, ahorra **`50,050 USD/mes`** (`32,200` en estiaje) frente a operar con diésel a paridad internacional WTI (`~3.00 USD/gal = 105,000 USD/mes`, más O&M) e incluso `8,050 USD/mes` frente al antiguo diésel subvencionado (`1.80 USD/gal = 63,000 USD/mes`).

6. **Caso 6: Megaminería Metálica a Cielo Abierto (Mirador — 45 GWh/mes, `AV2 230 kV`, Hallazgo #3):**
   - *Comportamiento:* Demanda 62 MW continuos en `230 kV` (`AV2`). Corrige la inversión de tensiones previa (`0.150 > 0.145 MT`) aplicando **`0.122 USD/kWh` normal (`5,490,000 USD/mes`, `+74.3%`)**, `0.171` en estiaje y **`0.134` promedio anual 9m/3m**.
   - *Por Qué Protege al Estado:* Evita reclamos CIADI por discriminación minera y subsidio cruzado ilegal contra Art. 55, recuperando **`+28.08 M USD/año` en mes normal** (**`+34.6 M USD/año`** promedio anual con estiaje) de una sola mina.

7. **Caso 7: Adulto Mayor Vulnerable (48 kWh/mes):**
   - *Comportamiento:* Mantiene su 50% de descuento vital íntegro en su único medidor residencial registrado ante el Registro Civil, pagando `2.45 USD/mes` (`48 × 0.051 USD/kWh`; `+7.4%` frente a `2.28 USD`).

8. **Caso 8: Residencia de Alto Consumo con Uso Indebido de 3era Edad (450 kWh/mes):**
   - *Comportamiento:* Residencia de alto estrato con sauna, piscina y climatización.
   - *Liquidación:* 0–100 kWh a descuento vital LOPAM (`5.10 USD`); 101–200 kWh a tarifa ordinaria (`10.20 USD`); 201–450 kWh (250 kWh) a costo real pleno BT (`0.190 USD/kWh` = `47.50 USD`). Factura final: **`62.80 USD/mes` (`+193.8%` frente a `21.38 USD`, `+41.42 USD/mes`)**.

9. **Caso 9: Planta Cantonal de Agua Potable y Saneamiento Municipal (450 MWh/mes — `P2-2`):**
   - *Comportamiento y Por Qué Sale de `P1`:* En `P1` (`0.082`) ya no tenía subsidio (`+0.0091`). Pasar a **`P2-2`** libera `38 GWh/mes` de hidro amortizada `E1` y factura **`0.096 USD/kWh` normal (`43,200 USD/mes`, `+17.1%`; `0.107` semi-seco)** si bombea en llano.
   - *Candado de Premio al Buen Alcalde (`#2 Valle A` `0%` subsidio + Transición `18–24m` *Clawback*):* Si la telemetría AMI verifica recorte de Pico `<= 30%` (`60%` en `Valle A` **`0.060 MT`** + `40%` `P2-2` `0.096`), baja a **`33,480 USD/mes` (`-9.3%` en lluvias)**; promediando 6m lluvia + 6m estiaje sin Pico (`48,150`), paga **`40,815 USD/mes`**, ahorrando **`15,622 USD/mes` (`187,470 USD/año`)** frente al mal alcalde que bombea 24/7 con Pico Dinámico (`56,438 USD/mes`). Transición opcional `18–24m` a `0.082 MT` Llano solo con contrato adjudicado + fondos BDE + hitos + *Clawback* BCE.
   - *Candado Contra Mora Municipal:* Rige **débito automático granular cuenta por cuenta BCE + Escudo MET + Piso `80%`** (Art. 60), impidiendo que alcaldes con `30%–50%` de cartera morosa descarguen el impago sobre CNEL/CELEC.

10. **Caso 10: Junta de Riego Comunitario Campesino (25 MWh/mes — Permanece en `P1`):**
    - *Comportamiento y Por Qué Permanece en `P1`:* Estación fija ya electrificada de 35 HP para cultivos locales. Permanece a `0.082 USD/kWh` MT (`2,050 USD/mes`, `+5.1%`, ya sin subsidio). Sacarla solo sumaría `~2.6–4.8 M USD/año` detonando conflicto rural y contrabando diésel (`0.45–0.55 USD/kWh` en motobomba).
    - *Candados:* Exclusión absoluta de haciendas agroexportadoras y **Pico Dinámico *Day-Ahead* `15:00` en `18:00–22:00` (`~0.16–0.21` lluvias / `~0.28–0.42` estiaje + `SNT/VAD` + `FERRE`)**.

11. **Caso 11: Industria Farmacéutica Nacional de Genéricos y Sueros Básicos (120 MWh/mes):**
    - *Comportamiento:* Laboratorio nacional con autoclave, reactores y sistemas de purificación de agua para medicamentos genéricos del Cuadro Nacional de Medicamentos Básicos (CNMB).
    - *Liquidación:* Tarifa base eficiente en media tensión a `0.082 USD/kWh` (`9,840 USD/mes`, `+2.5%` frente a `9,600 USD` previos); procesos por lotes y autoclaves sujetos a **Pico Dinámico *Day-Ahead* `15:00`** en `18:00–22:00`.
    - *Impacto Social:* Protege el costo de fabricación de sueros parenterales y analgésicos genéricos para los hospitales públicos y farmacias comunitarias.

12. **Caso 12: Gran Industria Pesada No Protegida / Cemento y Siderurgia (8 GWh/mes — `AV1 138 kV`):**
    - *Comportamiento:* Planta cementera con hornos de clinker y trituradoras en **`138 kV` (`AV1`)** (corrige typo previo `MT` en tabla).
    - *Liquidación:* Pasa de `0.075 USD/kWh` (`600,000 USD/mes`) a **`0.132 USD/kWh` normal (`1,056,000 USD/mes`, `+76.0%`)**, **`0.182` en estiaje (`1,456,000 USD/mes`)** y **`0.144` promedio anual 9m/3m (`1,152,000 USD/mes`)**.
    - *Mecanismo de Absorción:* Transición de 9 meses (ampliable a 18 meses con garantía bancaria `10%` CAPEX y hitos solares/PPA + *Clawback* `15%`), respaldada con créditos verdes CFN/FOGAPE a tasa verde de mercado (`8.5%–9.5%`).

---

### 13. CONCLUSIONES TÉCNICAS Y BENEFICIOS PARA EL ECUADOR

1. **Equidad Social Genuina y Ampliada:** Se garantiza la energía más barata a hogares (`200/250 kWh/mes`), alimentos populares (`500/800 kWh`), agroindustria interna (`~85 GWh/mes` a `0.082`), adultos mayores/discapacidad (`50%` hasta `100 kWh`, `<= 2.5 SBU`), hospitales RPIS, escuelas fiscales, riego comunitario (sin pico `18–22h`) y CNMB (`P1 = 841.5 GWh/mes`), bajo **Cero Gratuidades**. Los **4 escalones cerrados** (sin `P5/P6`) ordenan `P2` (`P2-1` Transporte → `P2-2` Agua BCE/`#2 Valle A 0.060`+*Clawback* → `P2-3` Salud/Seg/MIES → `P2-4` Educ. solar `>= 30%` y Talleres), `P3` (Educ. priv. sin solar) y Régimen General (`AV2 < AV1 < MT < BT`), más `Valle A–D` (`0%` subs.) y **Pico Dinámico *Day-Ahead* `15:00`** no residencial.
2. **Responsabilidad Fiscal y Finanzas Sanas:** Al cobrar tarifa a costo real pleno a la gran industria, agroexportación, minería y consumos residenciales excedentes, erradicar los subsidios al combustible térmico en Petroecuador y activar los mecanismos anti-fraude, el Estado recupera entre **2,605 y 3,575 millones de USD anuales** (2.7% a 3.4% del PIB), saneando de raíz el déficit fiscal nacional sin recurrir a endeudamiento externo.
3. **Erradicación de Subsidios Cruzados y Justicia Productiva:** Se prohíben las sobretasas artificiales a la industria; cada segmento responde a su costo real de servicio (*Cost-of-Service*), demostrándose que los bloques protegidos se autofinancian con la hidroelectricidad amortizada del Estado sin gravar al sector productivo.
4. **Descarbonización Insular Acelerada en Galápagos (`v5.4 Salida 1`):** En la `LOSPEE` (`Art. 5.3`, Transitoria Octava y Reformatoria Séptima `LOREG`) permanece el núcleo eléctrico (`WTI + flete`, ref. `0.380 USD/kWh`, bloques `200/250` y `500 kWh`, `BESS Grid-Forming` + Solar Comunitario en `ELECGALÁPAGOS` y FV `IEEE 1547` con `CFN/FOGAPE` `8.5%–9.5%`, Payback Crudo `~5.5a` / Acelerado `~3.0–3.5a`), mientras `CUTE-EPR`, bioseguridad `ABG/PNG`, Visa `Art. 42 LOREG`, criterios `PARMA` y `CTTEI` pasan a normativa secundaria coordinada ([`Transitoria_Especial_Galapagos.md`](./Transitoria_Especial_Galapagos.md)).
5. **Modernización Tecnológica Universal y No Gratuita:** El esquema de medidores inteligentes voluntarios (`<= 200 kWh`), amortizados en recambios y con depósito 100% costo reembolsable en nuevos suministros (1.53–1.81 USD/mes, ref. 1.67 USD/mes) asegura la universalización de la medición formal, erradica tomas clandestinas y permite tarifas horarias sin desfinanciar a las empresas distribuidoras.
6. **Retorno `1C-Híbrida` y Solución Estructural Continua:** El retorno regulado (`5.0%` hidro/renovables, `4.0%` térmicos públicos, `3.0%` base redes `SNT/VAD`, `0.0%` comb., `50/50` hasta `8.0%`, `70%` CAPEX / `30%` Colchón Intocable M1 `600–750 M USD`) y el rubro de resiliencia de hasta `0.01 USD/kWh` al FERRE generan liquidez continua (`190–280 M USD/año` FERRE) para mantenimiento y baterías BESS.

---

### 14. AUDITORÍA FORENSE DE SUFICIENCIA: ¿EL PLAN ES LO SUFICIENTEMENTE BUENO PARA QUITAR COMPLETAMENTE LOS SUBSIDIOS ELÉCTRICOS?

En observancia estricta del **Mandamiento 1 (No Complacencia)** y **Mandamiento 2 (Cero Positivismo Naive)** de `AGENTS.md`, esta sección somete la reforma a una auditoría crítica de suficiencia: ¿Es este diseño regulatorio, cuantitativo y legislativo verdaderamente capaz de remover el 100% de los subsidios eléctricos del Ecuador sin dejar deudas en las empresas públicas ni colapsar el sistema?

#### 14.1. Factores de Solidez que Garantizan la Extinción Total de los Subsidios

El plan es técnica y financieramente suficiente para erradicar los subsidios al 100% debido a cinco pilares de física y contabilidad inalterables:
1. **Suficiencia Física Demostrada:** La demanda de `P1` (`841.5 GWh/mes`, ya sin Agua Potable en `P2-2`) está 100% respaldada por la oferta hidroeléctrica incluso en el peor mes histórico de estiaje (`1,150 GWh/mes = 136.7%`, margen `+308.5 GWh/mes`). Incluso sumando todo `P2` máx (`241.0 GWh/mes`), `P1 + P2 = 1,082.5 <= 1,150–1,240 GWh/mes` sin quemar diésel.
2. **Autosuficiencia Financiera sin Subsidios Cruzados ni Márgenes Fantasma:** Con un piso `1C-Híbrida` de **`0.1019 ≈ 0.102 USD/kWh`** (`0.1059 ≈ 0.106` con respaldo pico BESS; Comercialización fija `1.414 → 1.00–1.15 → ~0.90 USD/mes` y SAPG aparte), el bloque protegido residencial cubre el `100%` de su costo eficiente (SNT `0.0119`, VAD `0.0600` sobre RAB neto `80%`, incobrables `<= 1.5%`, **`5.0%`** hidro/renovables y **`3.0%`** base redes; **`0.0%`** combustible *pass-through*) y elimina la Tarifa Dignidad `0.04`.
3. **Corte Total a la Transferencia Gratuita de Combustibles:** Petroecuador deja de entregar diésel, fuel oil y gas a precios deprimidos. Las generadoras térmicas pagan paridad internacional WTI, trasladando su costo al Factor de Contingencia (FCC) pagado por los consumidores no protegidos.
4. **Captura Asimétrica de Energía y Peajes (Regla del 70/30):** Al reconocer el 70% de la energía solar inyectada por industrias y retener el 30% para pérdidas técnicas, peaje del SNT y margen para el FERRE, el Estado convierte la autogeneración privada en un activo neto de liquidez y energía limpia para la red pública.
5. **Régimen Coercitivo Contra la Deuda Pública (`Art. 60`):** Se erradica la acumulación de deudas incobrables mediante telemetría AMI hora a hora, débito granular cuenta por cuenta BCE, Escudo MET eSIGEF, *Payment Split* `25%/35%`, prohibición de CETES (subrogación `> 60d` Petroecuador + NC SRI endosables + CUT N2), Piso Histórico `80%`, separación `180d` de medidores, corte remoto solo en dependencias desconectables y examen especial CGE/COOTAD.

#### 14.2. Los Cuatro (4) Cuellos de Botella y Riesgos Críticos de Ejecución

Para que el plan no fracase en la práctica, deben neutralizarse con disciplina férrea los siguientes cuatro riesgos operacionales:

1. **Riesgo 1: Capacidad de Aceptación de la Red (*Hosting Capacity*) ante Inyección Solar Masiva:**
   - *El Problema:* Si 2,000 industrias y comercios instalan simultáneamente 1,500 MW solares e inyectan al mediodía en alimentadores de media tensión no repotenciados, se producirán flujos inversos de potencia, variaciones de frecuencia y disparos de protecciones por sobretensión.
   - *La Salvaguarda Obligatoria:* Exigir por norma técnica del CENACE que todo inversor industrial sea de tipo *Smart Inverter Grid-Forming* (con capacidad de control de potencia reactiva Volt-VAr y Volt-Watt) y telemetría AMI obligatoria con desconexión remota preventiva ante contingencias.
2. **Riesgo 2: Resistencia Política y Presión de Lobbies Industriales:**
   - *El Problema:* Durante los 9 meses de transición escalonada (hasta 18 meses con garantía bancaria 10% CAPEX), las cámaras de la producción y conglomerados oligopólicos (cementeras, siderurgia) intentarán presionar a la Asamblea Nacional y al Ejecutivo para postergar la eliminación del subsidio o exigir tarifas preferenciales de excepción.
   - *La Salvaguarda Obligatoria:* Mantener la regla general universal sin excepciones corporativas. Dado que las empresas tienen acceso a créditos verdes CFN/FOGAPE a tasa verde de mercado (8.5%–9.5%, con búsqueda activa de fondos internacionales verdes <= 5% financiados por terceros) y que la autogeneración solar tiene una TIR superior al 25%, el Estado no cederá pliegos de privilegio.
3. **Riesgo 3: El Déficit de Potencia en Hora Pico Nocturna (18:00 a 22:00) si las Industrias Solo Montan Paneles sin Baterías:**
   - *El Problema:* Los paneles solares no generan de noche. Si las industrias generan energía diurna pero no instalan baterías BESS, a las 19:00 horas demandarán 5,000 MW de la red, obligando al sistema a encender termoeléctricas fósiles caras en época de sequía.
   - *La Salvaguarda Obligatoria:* Aplicar con rigor la tarifa horaria Time-of-Use en Horas Pico (0.26 USD/kWh) y premiar la descarga de baterías BESS en horas pico al **100% de la tarifa marginal nocturna (Peak Injection)**. Esto convierte el almacenamiento en una inversión de altísimo retorno económico para la industria privada.
4. **Riesgo 4: Judicialización Constitucional por parte de Gobiernos Locales (GADs):**
   - *El Problema:* Alcaldes que acumulan deudas de agua potable podrían presentar acciones de protección ante jueces cantonales contra los débitos automáticos del Banco Central del Ecuador.
   - *La Salvaguarda Obligatoria:* El **débito granular cuenta por cuenta BCE**, el **Escudo MET certificado por eSIGEF**, el *Payment Split* `25%/35%` (`COPLAFIP Art. 166.1 / COOTAD Art. 200`), el **Piso Histórico `80%`** (cero *Solve et Repete*) y el tope **`30%`** en tasa de basura solo sobre mora nueva `> 60d` (con Bomberos 100% intangible y vía contencioso-administrativa `Art. 42.4 LOGJCC`) blinda el cobro respetando autonomía local y debido proceso.

#### 14.3. Veredicto Final de Viabilidad

El plan es **completamente suficiente, robusto y definitivo** para erradicar el 100% de los subsidios eléctricos directos e indirectos del Ecuador, garantizar que las empresas eléctricas distribuidoras y CELEC EP no acumulen deudas, recapitalizar el sistema con el fondo FERRE y transformar al país de una economía de apagones a un polo de inversión solar descentralizada con almacenamiento BESS.

---

### 15. BITÁCORA DE DECISIONES Y REMISIÓN A OPTIMIZACIÓN ESTRUCTURAL

*(Historial completo de 42 decisiones en [`BITACORA_DECISIONES.md`](./BITACORA_DECISIONES.md). El desarrollo técnico de reducción de costos, `WACC`, `M1`, `M2`, 8 optimizaciones y `M3 (REIEE v2)` reside en [`Memoria_Tecnica_Competitividad_y_Optimizacion.md`](./Memoria_Tecnica_Competitividad_y_Optimizacion.md)).*

| Fecha | Alternativa Evaluada | Decisión | Pros | Contras | Justificación Técnica |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 2026-12-20 | **Separar memoria de tarifas/subsidios y memoria de competitividad/optimización** | **Aprobada** | Aísla contexto (`~115 KB` vs. `~60 KB`) y evita mezclar agenda fiscal con ingeniería de costos | Requiere sincronizar remisiones y `SUMMARY.md` | Traslada ex-Sec. `5.2–5.4`, `11.4–11.8`, `12` y `16` a [`Memoria_Tecnica_Competitividad_y_Optimizacion.md`](./Memoria_Tecnica_Competitividad_y_Optimizacion.md). |
| 2026-12-20 | **Galápagos `v5.4 Salida 1` (núcleo eléctrico en `LOSPEE` + normativa secundaria fuera)** | **Aprobada (sustituye redacción unificada de 2026-12-08)** | Blindaje `Arts. 136 y 258 CRE` sin engavetar reforma tarifaria insular | `CUTE-EPR`, `ABG/PNG`, visa y `PARMA` quedan en rango secundario | Mantiene tarifas/bloques/`BESS` en `LOSPEE` y remite materias no eléctricas a [`Transitoria_Especial_Galapagos.md`](./Transitoria_Especial_Galapagos.md). |

