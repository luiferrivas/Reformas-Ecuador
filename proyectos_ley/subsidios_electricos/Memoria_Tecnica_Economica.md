# MEMORIA TÉCNICA, ECONÓMICA Y TARIFARIA

## PROYECTO DE LEY REFORMATORIA A LA LOSPEE: ASIGNACIÓN PRIORITARIA DE ENERGÍA DE MENOR COSTO Y RÉGIMEN ANTE CONTINGENCIAS CLIMÁTICAS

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
  2. Para **panaderías artesanales con obrador electromecánico**, el umbral original de 500 kWh/mes resultaba **insuficiente**, cubriendo únicamente el 45% al 55% de su gasto eléctrico indispensable. Dejar el 50% de su energía a tarifa comercial plena (~18 ¢USD/kWh) generaría un sobrecosto mensual de \$50 a \$80 dólares por panadería, forzando un aumento inmediato en el precio del "pan popular de batalla" (de 15 a 20 centavos por unidad).

- **Estructuración en Dos Niveles de Soberanía Alimentaria:**
  En virtud de esta evidencia técnica, la ley adopta una diferenciación categórica:
  - **Nivel 1 (hasta 500 kWh/mes):** Comercio minorista de alimentos (tiendas de víveres, micromercados barriales, fruterías).
  - **Nivel 2 (hasta 800 kWh/mes):** Panaderías artesanales con obrador, carnicerías con cuarto frío y centros comunitarios de acopio lechero rural. Con 800 kWh/mes, una panadería artesanal típica cubre entre el **80% y el 90%** de su requerimiento total a costo de energía barata, blindando el precio de los alimentos básicos de la mesa ecuatoriana contra la inflación.

#### 2.3. Racionalización Constitucional del Subsidio a la Tercera Edad (LOPAM Art. 14) y Discapacidades (LOD Art. 79): Tope Vital de 100 kWh/mes y Filtro <= 2.5 SBU

- **Diagnóstico del Fraude Histórico y Fuga Fiscal:**
  La Ley Orgánica de las Personas Adultas Mayores (LOPAM, Art. 14) y la Ley Orgánica de Discapacidades (LOD, Art. 79) otorgaron históricamente una exoneración del 50% en las planillas eléctricas sin filtro de ingresos ni límite de medidores, generando fugas de **45.00 a 65.00 millones de USD anuales** por propiedades de alto consumo (800 a 2,500 kWh/mes) registradas a nombre de familiares mayores, múltiples medidores por cédula y beneficiarios fallecidos.

- **Estructura Constitucional y Socialmente Justa por Tramos (Blindaje v4.0/v4.1):**
  Para blindar la reforma contra demandas de regresividad (Art. 11.8 CRE) y proteger hogares multigeneracionales sin desfinanciar a las empresas eléctricas, rigen tres reglas estrictas: (a) **50% de descuento marginal sobre los primeros 100 kWh/mes** (sin guillotina ni *cliff* abrupto en 400 kWh); (b) **filtro socioeconómico automático** (`ingresos <= 2.5 SBU` y patrimonio `<= 500 SBU`, **1 solo medidor nacional por cédula**, cruce mensual SRI/IESS/Registro Civil/MSP-CONADIS); y (c) **cero pérdida para empresas eléctricas**, que cobran el 100% de `0.107 USD/kWh` vía **débito automático BCE sobre el presupuesto del MIES el día 5 de cada mes** (o crédito tributario automático SRI).

| Tramo de Consumo Mensual | Tratamiento Tarifario | Valor Estimado y Justificación |
| :--- | :--- | :--- |
| **Tramo 1: 0 a 100 kWh/mes** *(Vital, ingresos <= 2.5 SBU)* | 50% de Descuento Marginal sobre Piso Auditado | **5.35 USD/mes** (`0.0535 USD/kWh` usuario; el 50% restante lo compensa MIES/BCE día 5). |
| **Tramo 2: 101 a 200/250 kWh/mes** *(Bloque Familiar)* | Tarifa Preferencial Residencial Ordinaria | **0.107 USD/kWh** (piso auditado con reposición + 10% margen; FCC = 0.00 en mes normal). |
| **Tramo 3: Más de 200/250 kWh/mes** *(Excedente)* | Tarifa a Costo Real Pleno BT (con transición 12m en 201–350 kWh) | **0.140 a 0.180 USD/kWh** en normal (+ TOU y FCC en estiaje; acceso a Valle nocturna AMI `~0.065`). |

- **Mecánica Matemática de Liquidación:**
  Para un adulto mayor con un consumo real, la facturación mensual responde a:

  $$\text{Factura}_{\text{3ra Edad}} = (0.50 \times T_{\text{preferente}} \times \min(C, 50)) + (T_{\text{preferente}} \times \max(0, \min(C, 250) - 50)) + (T_{\text{real}} \times \max(0, C - 250))$$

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
   ├── [1. Hidroeléctrica Amortizada + Reposición] (Paute-Molino, Daule-Peripa, Agoyán, San Francisco, Mazar) ── 3.0 - 3.8 ¢/kWh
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
- **Centrales Amortizadas (`0.030 a 0.038 USD/kWh` con reposición de equipos):** Paute-Molino, Daule-Peripa (Marcel Laniado), Agoyán, San Francisco, Pucará y Mazar. Constituyen la base contable más económica para el bloque residencial vital (`200/250 kWh/mes`) y servicios esenciales.
- **Centrales No Amortizadas o de Alto Riesgo Geológico (`0.055 a 0.085 USD/kWh`):** **Coca Codo Sinclair** (deuda soberana vigente, >7,600 fisuras, sedimentos y riesgo de erosión regresiva del río Coca), Sopladora, Minas San Francisco y Delsitanisagua. Aunque en despacho físico se turbinan antes que el diésel (costo marginal de agua ~0), **contablemente NO pueden registrarse a 0.025 USD/kWh**: su amortización acelerada y reserva de reemplazo se asignan al costo ponderado real del sistema.

| Estrato (Orden de Mérito Real) | Potencia Instalada | Costo Contable (LCOE) | Oferta Mes Normal | Oferta Peor Estiaje |
| :--- | :--- | :--- | :--- | :--- |
| **1. Hidroeléctrica Amortizada** (Paute-Molino, Daule-Peripa, Agoyán, San Francisco, Pucará, Mazar) | ~1,924 MW | 0.030–0.038 USD/kWh | ~800 a 900 GWh/mes | ~480 a 550 GWh/mes |
| **2. Renovables No Convencionales** (Eólica, Solar, Biomasa actuales) | ~250 MW | 0.045–0.065 USD/kWh | ~80 a 100 GWh/mes | ~70 a 90 GWh/mes |
| **3. Hidroeléctrica No Amortizada / Riesgo** (Coca Codo Sinclair, Sopladora, Minas SF, Delsitanisagua + menores) | ~2,950 MW | 0.055–0.085 USD/kWh | ~1,050 a 1,150 GWh/mes | ~600 a 650 GWh/mes |
| **TOTAL HIDRO + RENOVABLE** | **~5,124 MW** | — | **~1,950–2,150 GWh/mes** | **~1,150–1,290 GWh/mes** |

- **Realismo de Orden de Mérito (Nadie Tiene Tarifa Plana Congelada en Sequía Extrema):**
  - En **meses hidrológicos normales**, la hidroelectricidad amortizada (`800–900 GWh/mes`) cubre el 100% del bloque residencial (`600 GWh/mes`) y prácticamente toda la demanda protegida (`879.5 GWh/mes`) al piso auditado de **`0.107 USD/kWh`**.
  - En el **peor mes de estiaje histórico**, la hidroeléctrica amortizada pura cae a **`480–550 GWh/mes`**, por lo que no alcanza por sí sola para los `879.5 GWh/mes` protegidos. Los `~350–400 GWh/mes` faltantes del bloque protegido se completan siguiendo el orden de mérito real con **Estrato 2 (renovables)** y **Estrato 3 (Sopladora / Coca Codo Sinclair a `~0.060–0.075 USD/kWh`)**, elevando temporalmente el costo ponderado del bloque residencial en **~1.0 a 1.5 ¢/kWh** (hacia **`~0.118–0.122 USD/kWh`**) hasta que retornan las lluvias, mientras el resto del país (`~1,720 GWh/mes` no protegidos) absorbe gas, búnker, diésel e importaciones.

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

- **Estructura Tarifaria Insular Sincera y Justa (v4.0 Blindada — Detalle en `Transitoria_Especial_Galapagos.md`):**
  1. **Bloque Vital Residencial Insular (200 kWh/mes marginal; 250 kWh/mes con inducción verificada):** Asignación prioritaria de energía renovable local con **1 solo medidor subsidiado por unidad habitacional verificada** (cruce CGREG + Registro Civil + Catastro Municipal, bloqueando Airbnb informales y fraccionamiento familiar). Excedentes de familias/inquilinos sin techo propio cubribles vía **Solar Comunitario de ELECGALÁPAGOS** (~0.160–0.180 USD/kWh, sin subsidio estatal).
  2. **Pesca Artesanal:** Hasta **500 kWh/mes** exclusivos para cadena de frío/congeladores con permiso **PARMA** activo y registro de desembarques de los **últimos 12 meses** (absorbiendo vedas estacionales). Además, hostales residentes `<= 5 habitaciones` acceden al cupo de Solar Comunitario.
  3. **Consumo Excedente y Sector Turístico Comercial:** Paga el **100% del Costo Marginal Térmico Paramétrico Real** (fórmula trimestral ARCONEL indexada a **WTI** + flete marítimo por isla; referencia base **0.380 USD/kWh**, rango 0.350 a 0.420 USD/kWh; referencia comparativa Brent +2.50 a +4.50 USD/bbl).

#### 3.2.1. Transición Diferenciada por Isla (v4.0 Blindada), Microrred Centralizada y Financiamiento de Mercado

1. **Transición Diferenciada por Isla y Régimen de 3 Hitos:**
   - **Santa Cruz y San Cristóbal (24 meses — 4 semestres del 25%):** Quienes **no firmen** compromiso solar pagan desde el Día 1 **0.170 USD/kWh** (S1) -> **0.240 USD/kWh** (S2) -> **0.310 USD/kWh** (S3) -> **Costo Marginal Térmico Paramétrico Real** (ref. 0.380 USD/kWh).
   - **Isabela (30 meses — 5 semestres del 20%):** Convergencia en 5 semestres del 20% (0.156 -> 0.212 -> 0.268 -> 0.324 -> Costo Marginal Térmico Paramétrico Real).
   - **Floreana:** Microrred comunitaria 85%–90% renovable sin prohibir paneles privados.
   - **Compromiso Verificable (Tarifa 0.120 USD/kWh):** Quienes **firmen** instalación solar propia o Solar Comunitario (>= 50% del consumo histórico promedio de 12 meses, o prorrateado a la fracción cubierta) pagan **0.120 USD/kWh** durante **9 meses** (12 meses en Isabela) bajo **3 Hitos** (Mes 3: anticipo >= 15% u orden firme; Mes 6: *Bill of Lading* con pre-inspección ABG; Mes 9: comisionamiento; tope duro de prórroga 90 días por atraso estatal/naviero).

2. **Ingeniería de Microrred Centralizada y Financiamiento Realista (Cero Subsidios de Tasa):**
   - **ELECGALÁPAGOS** recibe financiamiento directo de **BDE + multilaterales (BID/CAF/GEF/Galápagos Life Fund)** para instalar **BESS Grid-Forming centralizados + SCADA/EMS + Solar Comunitario**, evitando *blackouts* por nubes en *Zero-Export* y eliminando la obligación de BESS privados dispersos (~3,200 USD/kW).
   - **Privados** instalan fotovoltaica inteligente **IEEE 1547** (~**1,250 USD/kW CAPEX**) con **CFN segundo piso + garantía parcial FOGAPE** a **tasa verde de mercado (8.5%–9.5% anual a 7 años)**: costo total ~**20.50 USD/kW-mes** (cuota + O&M + seguro) frente a **34.50–43.70 USD/kW-mes** de ahorro (flujo neto positivo real desde el Mes 1). Arrendatarios y hostales residentes `<= 5 hab.` acceden a Solar Comunitario o *leasing* operativo con garantía mobiliaria (sin gravar inmuebles). Tarifa Binómica con Cargo Fijo de Red moderado (**5–8 USD/kW-mes**) y Mapa Digital de Capacidad de Alojamiento (aprobación automática 5d solo <= 5 kW en zonas verdes; verificación obligatoria de transformador > 5 kW).
   - **Blindaje Institucional, Bioseguridad, EPR (COA Ambiental) y CGREG:** Separación orgánica en 4 instrumentos (LORTI 0% IVA/ISD Art. 135 CRE, Decreto COMEX 0% arancel Art. 305 CRE, Resolución Pleno CGREG Art. 42 LOREG para Visa Técnica Verde 90–180d con excepción 1:1 tras 5 días sin oferta local; cero preasignaciones Art. 298 CRE; condición suspensiva desacoplada 180/270 días (v5.0)); **CTTEI coordinador** con asiento de los 3 alcaldes insulares (potestad tarifaria exclusiva en ARCONEL; ELECGALÁPAGOS sin voto; Turismo/Pesca en Consejo Consultivo); prohibido silencio positivo en ABG/PNG; embalaje NIMF-15 fumigado y pre-sellado ABG en Guayaquil; estándares abiertos (IEC 62619/UL 9540A, IEC 61701 Sev 5/6, IP65/NEMA 4X); **garantía ambiental privada EPR bajo Art. 231 COA Ambiental** (**18 USD/panel** y **35 USD/kWh LFP** exclusivamente mediante fideicomiso mercantil irrevocable de largo plazo (25a paneles / 12a LFP; prohibidas pólizas anuales)); y O&M anticorrosivo 7–10 años con 5% de stock local de inversores.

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
| 5. Agua Potable Pública y Saneamiento GADs  |                            |                            |
|    - Estaciones de bombeo y plantas de      |                            |                            |
|      potabilización cantonal (~221 cantones)| **456 GWh/año**            | **38.0 GWh/mes**           |
| 6. Juntas de Riego Comunitario Campesino    |                            |                            |
|    - Bombeo comunal para agricultura local  | **192 GWh/año**            | **16.0 GWh/mes**           |
| 7. Industria Farmacéutica Nacional Genéricos|                            |                            |
|    - Producción de medicamentos y sueros    | **132 GWh/año**            | **11.0 GWh/mes**           |
+---------------------------------------------+----------------------------+----------------------------+
| **DEMANDA PROTEGIDA TOTAL (A)**             | **10,554 GWh/año**         | **879.5 GWh/mes**          |
+---------------------------------------------+----------------------------+----------------------------+
| **OFERTA HIDROELÉCTRICA NACIONAL (B):**                                                               |
| • Año Hidrológico Normal (promedio histórico) | **22,000 a 25,500 GWh/año**| **~1,900 a 2,100 GWh/mes** |
|   - Cobertura de la Demanda Protegida       | **208% a 242%**            | **SOBRA > 1,020 GWh/mes**  |
| • Año de Sequía Severa / Estiaje Crítico    | **16,000 a 17,500 GWh/año**| **~1,350 a 1,450 GWh/mes** |
| • **Peor Mes de Estiaje Histórico** (Nov/Dic) | -                          | **1,150 a 1,300 GWh/mes**  |
|   - Cobertura en el peor mes de crisis      | -                          | **130.8% a 147.8%**        |
+---------------------------------------------+----------------------------+----------------------------+
| **MARGEN EXCEDENTE EN EL PEOR MES (B - A)** | -                          | **+270.5 a +420.5 GWh/mes**|
+---------------------------------------------+----------------------------+----------------------------+
```

- **Conclusión Contundente: ¡SÍ ALCANZA Y CON AMPLIA HOLGURA EN ENERGÍA!**
  1. Incluso en el mes más seco de la peor sequía registrada en la historia nacional (con Mazar en cota crítica y Coca Codo en estiaje amazónico generando solo 1,150 GWh/mes), **la oferta hidroeléctrica base cubre al 130.8% toda la demanda protegida combinada de familias, panaderías, tiendas, la agroindustria molinera de alimentos internos, agua potable cantonal, riego campesino, laboratorios de genéricos, hospitales y escuelas públicas**.
  2. Queda un excedente mensual mínimo comprobado de **+270.5 GWh/mes** de energía hidroeléctrica barata correspondiente al límite inferior histórico registrado, disponible para inyectar al resto de la economía productiva.

#### 3.4. La Distinción Física y Operativa Crucial: Energía (MWh Acumulados) vs. Potencia Pico (MW Instantáneos a las 19:00 horas)

Uno de los errores más comunes en la política energética ecuatoriana es confundir el volumen de agua/energía mensual con la potencia instantánea de la red:
* **El problema no es de Energía mensual:** Como demuestra la tabla anterior, el agua que entra a los embalses en el mes entero alcanza para generar 1,150 GWh, superando con creces los 879.5 GWh requeridos por todos los sectores protegidos (familias, red alimentaria y agroindustria básica, agua potable, riego campesino, fármacos, hospitales y escuelas).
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

Para todos los consumidores no amparados por los bloques preferentes (comercio de media y gran escala, industrias, bancos, telecomunicaciones, minería, sector público, grandes consumidores) y para los consumos residenciales y alimentarios en la porción que exceda los 250 kWh y 500/800 kWh respectivamente, se aplicará la **Tarifa a Costo Real Pleno ($T_{\text{real}}$)**:

$$T_{\text{real}} = C_{\text{gen,real}} + C_{\text{trans}} + C_{\text{dist}} + C_{\text{com}} + C_{\text{pérdidas}} + C_{\text{SAPG}}$$

Donde:
- $C_{\text{gen,real}}$: Costo medio ponderado real o costo marginal de generación eficiente del sistema, sin subsidio estatal de combustibles ni subvenciones al capital.
- $C_{\text{trans}}$: Peaje de transmisión del Sistema Nacional de Transmisión (SNT), auditado por ARCONEL.
- $C_{\text{dist}}$: Valor agregado de distribución (VAD) eficiente según nivel de tensión.
- $C_{\text{com}}$: Costo de medición, lectura, facturación y recaudación.
- $C_{\text{pérdidas}}$: Reconocimiento exclusivo de pérdidas técnicas eficientes (máximo 8-9%, castigando la ineficiencia empresarial).
- $C_{\text{SAPG}}$: Servicio de Alumbrado Público General proporcional.

**Resultado Económico:** Se eliminan las transferencias ciegas del Estado que antes subvencionaban a empresas altamente rentables o a viviendas de alto consumo, liberando cientos de millones de dólares anuales en el Presupuesto General del Estado y recapitalizando el flujo de caja del sector eléctrico.

#### 4.2. El Piso Tarifario Mínimo Legal: Blindaje Financiero de las Empresas Distribuidoras

- **Riesgo Financiero Identificado:**
  Si la tarifa preferente se calculara exclusivamente deduciendo el costo marginal o nivelado de la hidroelectricidad amortizada (1.5 a 3.0 ¢USD/kWh) más peajes de transmisión y distribución eficiente, la tarifa resultante en baja tensión podría situarse matemáticamente en torno a los 7.0 – 8.0 ¢USD/kWh.
  Si bien esto parecería atractivo para el consumidor, una caída por debajo de las tarifas reguladas actuales (que promedian ~9.2 ¢USD/kWh residencial) provocaría un **descalce financiero y desfinanciamiento inmediato de las 20 empresas distribuidoras del país** (CNEL EP, EEQ, Centrosur, etc.), imposibilitando el pago de nóminas operativas, mantenimiento de cuadrillas, reposición de transformadores y luminarias.

- **Fórmula con Piso Tarifario Legal:**
  La ley establece con claridad meridiana que la tarifa preferente final ($T_{\text{preferente}}$) tendrá como **límite inferior irreductible** el pliego tarifario regulado actual a la fecha de promulgación:

  $$T_{\text{preferente}} = \max\left(T_{\text{actual, regulada}}, \; C_{\text{gen,barato}} + C_{\text{trans}} + C_{\text{dist}} + C_{\text{com}} + C_{\text{SAPG}}\right)$$

- **Beneficio Sistémico:**
  1. **Para la ciudadanía:** Las familias y panaderías mantienen su tarifa base habitual sin aumentos en condiciones hidrológicas ordinarias.
  2. **Para las distribuidoras:** Se preserva el 100% de su flujo de caja y recaudación histórica, garantizando su solvencia.
  3. **En sequías:** Si el costo de abastecimiento sube por sustitución térmica, la tarifa se ajusta temporalmente con el Factor de Contingencia Climática ($FCC$) hasta pagar el déficit.
  4. **En abundancia hídrica:** Al cobrarse costo real a la industria y grandes consumidores, los excedentes recaudados fluyen directamente a nutrir el Fondo Especial de Reinversión y Resiliencia Eléctrica (FERRE).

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
  - **Bloque Residencial y Alimentario Protegido:** Se abastecen de la hidroelectricidad amortizada más barata del Estado (LCOE de 1.5 a 3.5 ¢USD/kWh).

- **Demostración Matemática Auditada: Costo Real Completo en Medidor Residencial (Sin Subsidios ni Márgenes Fantasma):**
  Separando el **Cargo Fijo Mensual de Comercialización** y el **Servicio de Alumbrado Público General (SAPG)** (que en Ecuador se facturan como rubros aparte en la planilla) e incluyendo pérdidas técnicas en cascada y servicios auxiliares del SNI:
  1. Generación hidroeléctrica con **depreciación económica de reposición** puesta en medidor (`0.0365 USD/kWh` en barra × `1.1209` por 2.5% pérdidas SNT + 8.5% tope técnico BT): **0.0409 USD/kWh**.
  2. Peaje de transmisión SNT puesto en medidor (`0.0080` × `1.0929` pérdidas BT): **0.0087 USD/kWh**.
  3. Servicios auxiliares del SNI (CENACE, ARCONEL, regulación de frecuencia y reserva rodante): **0.0025 USD/kWh**.
  4. Valor Agregado de Distribución (VAD) eficiente en baja tensión residencial (tope 8.5% pérdidas, incluye reposición de redes): **0.0450 USD/kWh**.
  - **Costo Real Auditado por kWh (sin Comercialización ni SAPG):** **0.0972 USD/kWh**.
  - **Aplicación del Piso Mínimo del 10% de Margen Operativo (`× 1.10`):** **`0.107 USD/kWh`** (o **`0.111 USD/kWh`** si absorbe `+0.004 USD/kWh` de respaldo de potencia firme BESS en pico en lugar de fondearlo vía FERRE).
  - **Prohibición de Tarifas Bajo Costo:** Ninguna categoría —incluyendo Hospitales RPIS y Escuelas Fiscales (`0.075–0.078 USD/kWh` MT / `0.107` BT)— puede facturarse por debajo de su costo real auditado + 10%. Solo mediante reducción estructural futura del VAD (estándar `#4 AWG` aluminio + compensación reactiva + AMI) el piso residencial podrá converger orgánicamente hacia `~0.100 USD/kWh`.
  - **Trazabilidad del Cambio en la Tarifa Mínima (`0.095` -> `0.107 USD/kWh`, `+1.2 ¢/kWh`):** El ajuste respecto a la tarifa histórica subsidiada (`0.092–0.095 USD/kWh`) responde estrictamente a cuatro correcciones de contabilidad real para eliminar márgenes fantasma: (1) incorporar **depreciación de reposición hidroeléctrica** (`0.025` -> `0.0365 USD/kWh` en barra) para no descapitalizar las centrales; (2) aplicar el **factor de pérdidas técnicas en cascada** (`×1.1209`, `+0.0051 USD/kWh`) porque para entregar 1 kWh en medidor BT se generan 1.121 kWh; (3) incluir **servicios auxiliares del SNI** (`+0.0025 USD/kWh` para CENACE/ARCONEL y reserva rodante); y (4) asegurar el **10% de margen operativo real** sobre el costo completo (`0.0972 × 1.10 = 0.107 USD/kWh`). El impacto en un hogar promedio de 150 kWh/mes es de apenas **+1.80 USD/mes**, parcialmente compensado al migrar a Comercialización Optimizada AMI (`-0.51 USD/mes`) y Pronto Pago (`2%`).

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
|    (Molinos trigo/harina, piladoras arroz,  | Eficiente (~0.072 a 0.078     | Básica Familiar (INEC). |
|    balanceado avícola/porcino, lácteos)     | USD/kWh) en MT. Cero subsidio.| Evita inflación en pan, |
|    Volumen: ~85.0 GWh/mes (1,020 GWh/año)   | Modulación horaria fuera pico.| arroz, pollo y huevos.  |
| 2. Agroexportación Intensiva                | Tarifa a Costo Real Pleno     | Facturan en USD en      |
|    (Camarón, banano, flores, cacao, pesca)  | (T_real + TOU +               | mercados mundiales.     |
|    Volumen: ~180.0 GWh/mes (2,160 GWh/año)  | FCC en estiaje). 14 a 22 ¢/kWh| Tienen alta capacidad de|
|                                             |                               | pago y cobertura de red.|
| 3. Gran Minería Metálica e Hidrocarburos    | Tarifa a Costo Real Pleno     | Actividades extractivas |
|    (Mirador, Fruta del Norte, bombeo crudo) | (T_real + TOU +               | de gran escala. Cero    |
|    Volumen: ~100.0 GWh/mes (1,200 GWh/año)  | FCC en estiaje). 13 a 20 ¢/kWh| subsidio del Estado.    |
+---------------------------------------------+-------------------------------+-------------------------+
```

##### A. Estructura de Costo Eficiente para la Agroindustria Interna (Sin Pérdida Estatal)
La tarifa para la molienda de trigo, maíz, arroz y procesamiento lácteo de consumo local no es un regalo del Presupuesto General del Estado:
1. Generación hidroeléctrica base amortizada asignada en cascada: **0.025 USD/kWh**.
2. Peaje de transmisión en alta tensión (TRANSELECTRIC): **0.009 USD/kWh**.
3. Valor Agregado de Distribución (VAD) en Media Tensión industrial (13.8 / 22 kV): **0.028 USD/kWh**.
4. Comercialización y margen regulado de rentabilidad (10%): **0.008 USD/kWh**.
- **Tarifa Base Eficiente Resultante en Media Tensión:** **0.070 a 0.078 USD/kWh**.

Esta tarifa es plenamente autosuficiente y rentable para CELEC EP y las distribuidoras, pero **aísla a la comida del pueblo ecuatoriano del sobrecosto térmico de 20 a 35 ¢USD/kWh durante los meses de estiaje**.

##### B. Criterio de Selección y Filtro Forense SRI / SENAE
Para impedir que exportadores camaroneros, bananeros o pesqueros simulen ser "productores de alimentos locales" para capturar la tarifa base:
- **Cruce Mensual Obligatorio SRI-SENAE:** Se confrontan los ingresos del Formulario 101/104 del SRI con las Declaraciones Aduaneras de Exportación (DAE).
- **Regla de Proporcionalidad Estricta:** Si una empresa agroindustrial comercializa el 60% de su producción en el mercado nacional y exporta el 40%, su factura eléctrica se desagrega automáticamente: el 60% se liquida a tarifa base hidroeléctrica y el 40% se liquida a costo real pleno ($T_{\text{real}}$ + FCC).
- **Exclusión de Alimentos y Bebidas Suntuarias:** Cerveceras, licores, bebidas azucaradas, gaseosas, confitería y tabaco quedan totalmente excluidos y pagan costo real pleno desde el kWh 0.

##### C. Condicionalidad de Modulación Horaria (Desplazamiento del Pico)
Para proteger la potencia instantánea del Sistema Nacional Interconectado entre las 18:00 y las 22:00 horas, las plantas molineras deben operar sus motores de inducción pesados (500 a 2,000 HP) en **Horas Valle y Llanas (23:00 a 17:00)**. La energía consumida en horas pico nocturnas pagará la tarifa marginal térmica de punta ($T_{\text{pico}}$), incentivando el trabajo nocturno y la acumulación de granos en silos.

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

   - *Mecanismo Autoejecutable:* Al existir un **tope residencial inviolable de 250 kWh/mes**, los 170 kWh excedentes (o el total del volumen automotriz) caen **automática y matemáticamente en el tramo de exceso facturado al 100% de la tarifa a costo real pleno ($T_{\text{real}}$ + FCC)**.
   - *Razón de Descarte de la Submedición Dedicada ("Vía 3"):* Imponer a cada dueño de un vehículo eléctrico la compra obligatoria de un submedidor homologado (\$66 a \$150 USD), trámites de doble contrato ante CNEL/EEQ e inspecciones domiciliarias es una traba burocrática inútil. El tope de 250 kWh diseñado por la propuesta original actúa como una barrera física natural: ningún vehículo eléctrico puede "tanquearse" con tarifa preferente porque su propia masa energética lo empuja de inmediato a la tarifa real.

##### Detalle de los Tres Mecanismos Quirúrgicos Activos:

1. **Exclusión de Segundas Residencias y Casas de Recreo:**
   - *Distorsión:* Cientos de miles de departamentos en la playa (Salinas, Tonsupa, Manta) y casas de campo permanecen desocupados 10 meses al año. Al registrar consumos de 20 a 60 kWh/mes, el sistema informático los categorizaba como "familias en pobreza extrema", otorgándoles la tarifa subsidiada más barata del país.
   - *Solución:* El cruce catastral con DINARP y SRI restringe el bloque preferente a la vivienda principal habitual. La segunda residencia paga tarifa a costo real pleno ($T_{\text{real}}$) desde el primer kWh facturado, recuperando **35.00 M USD/año**.

2. **Auditoría Forense Algorítmica y Termográfica a Macro-Fraude:**
   - *Distorsión:* El 80% de los 300 M USD de pérdidas no técnicas de CNEL EP no ocurre en asentamientos informales de barrios pobres, sino en piladoras de arroz con conexiones clandestinas directas a líneas de 13.8 kV, haciendas bananeras con bombeo nocturno ilegal y galpones clandestinos de minería de criptoactivos que trucan transformadores.
   - *Solución:* Detección satelital de anomalías de calor, balance algorítmico en transformadores de media tensión y cruce de datos de molienda y cosecha con los Ministerios de Agricultura y Producción. Cobro coactivo retroactivo de 5 años al 100% de recargo. Recuperación: **150.00 a 220.00 M USD/año**.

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
| Tarifa eléctrica de red pagada          | 8.5 a 10.0 ¢USD/kWh        | 16.0 a 22.0 ¢USD/kWh         |
| Costo nivelado solar (LCOE en cubierta) | 6.0 a 7.5 ¢USD/kWh         | 6.0 a 7.5 ¢USD/kWh           |
| Ahorro neto por kWh autogenerado        | 1.5 a 2.5 ¢USD/kWh         | 10.0 a 14.5 ¢USD/kWh         |
| Periodo de Recuperación (Payback)       | **9.5 a 12.0 años**        | **3.2 a 4.5 años**           |
| Tasa Interna de Retorno (TIR)           | 7.5% - 9.0%                | **24.0% - 31.5%**            |
| Viabilidad financiera para empresas     | Marginal / Desincentivada  | **Altamente Rentable**       |
+-----------------------------------------+----------------------------+------------------------------+
```

- **Por qué no despegaba la energía solar:** Cuando el Estado subsidiaba artificialmente la electricidad industrial y comercial a 9 ¢USD/kWh, un empresario que evaluaba invertir \$50.000 en paneles solares obtenía un retorno a más de 10 años, prefiriendo mantener el suministro convencional.
- **El detonante de la paridad:** Al eliminarse el subsidio y pagar la tarifa a costo real pleno (18 ¢USD/kWh en promedio), el ahorro mensual se cuadruplica. La inversión solar se amortiza en menos de 4 años, generando 20 años adicionales de electricidad prácticamente gratuita para la empresa.
- **Incentivo para el Consumidor Residencial de Alto Consumo:** Un hogar de clase media-alta que consume 600 kWh/mes pagará los primeros 250 kWh con la tarifa barata preferencial y los 350 kWh restantes a costo real pleno (~18 ¢USD/kWh). Esto incentiva inmediatamente la instalación de un microkit solar de 1.5 a 2.5 kWp (4 a 6 paneles), borrando el exceso y reduciendo la factura al mínimo.

#### 5.2. Régimen Fast-Track, Net Billing Asimétrico (Regla del 70/30) y Mandato de Inyección al SNI

Para que la paridad de red se traduzca de inmediato en cientos de megavatios limpios inyectados a la red pública, la ley derriba las barreras burocráticas históricas y sustituye el modelo tradicional de *Net Metering 1:1* por un esquema de **Net Billing Asimétrico Eficiente (Regla del 70/30)**:

1. **Plazo de 15 Días y Silencio Positivo Acotado (`<= 10 kWp` — v5.0):** *(Proyectos `> 10 kWp` solo conectan temporalmente en modo Zero Export sin estudio de flujo aprobado)*
   - Se amplía el límite de autogeneración distribuida para autoabastecimiento (SGDA) exenta de concesión o trámite ministerial de 1 MW hasta **2.0 MWp (ampliable a 5.0 MWp)** en plantas industriales, centros comerciales y minería.
   - Si la empresa distribuidora no emite respuesta técnica motivada en 15 días laborables, opera el silencio administrativo positivo, quedando obligada a conectar el medidor bidireccional en 5 días bajo sanción de destitución.

2. **La Regla del 70/30: Por qué el Net Metering 1:1 es un Subsidio Encubierto y Cómo Opera la Retención:**
   - En el modelo tradicional (*Net Metering 1:1*), una fábrica inyecta 1 kWh al mediodía y exige que la red pública le devuelva 1 kWh en la noche gratis. Esto constituye un **subsidio implícito injustificado**: la red eléctrica pública de transmisión y distribución no es una batería infinita de costo cero; transportar energía ocasiona pérdidas técnicas de calor en conductores y transformadores, y requiere peajes de mantenimiento y operación.
   - La reforma establece la **Regla del 70/30 para el sector comercial, industrial y grandes consumidores**:
     $$V_{\text{reconocido}} = 0.70 \times E_{\text{inyectada}} \times T_{\text{horaria}}$$
   - **Desglose del 30% retenido a favor del Sistema Nacional Interconectado (SNI):**
     * **10.0% para Cobertura de Pérdidas Técnicas:** Absorbe la disipación térmica por efecto Joule en líneas de transmisión y transformadores del sistema público.
     * **10.0% en Peaje de Red y Peaje de Acceso (SNT y VAD):** Remunera el uso de la infraestructura troncal del Sistema Nacional de Transmisión (CELEC Transelectric) y el Valor Agregado de Distribución de la empresa distribuidora local.
     * **10.0% de Margen de Resiliencia para el Fondo FERRE:** Ingreso líquido que se transfiere mensualmente al fideicomiso FERRE para financiar la compra de baterías BESS públicas y mantenimiento mayor de plantas.
   - Para microgeneración unifamiliar residencial humilde (hasta 10 kWp), se mantiene la compensación volumétrica 1:1 para facilitar el acceso social.

3. **Incentivo Económico Masivo para la Inyección Industrial:**
   - Lejos de desincentivar a las industrias, la Regla del 70/30 asegura un negocio sumamente rentable para el sector productivo:
     * El costo nivelado de generación solar en techo industrial (*LCOE*) oscila entre **0.045 y 0.055 USD/kWh**.
     * Por cada kWh que la industria genera y consume en sitio, **se ahorra entre 0.145 y 0.185 USD/kWh** de tarifa de red plena (ahorro neto directo de hasta 13 ¢USD/kWh).
     * Por los excedentes que inyecta a la red pública al mediodía, el 70% reconocido representa entre **0.105 y 0.130 USD/kWh**, lo que equivale a **más del doble de su costo de generación solar (margen bruto >100% sobre LCOE)**.
   - Las empresas tienen incentivo para cubrir al 100% sus techos de galpones y terrenos ociosos, inyectando miles de megavatios de sol al mediodía.

4. **Bonificación del 100% por Inyección en Horas Punta Nocturnas (Peak Injection):**
   - Cuando las industrias incorporan baterías BESS y descargan potencia a la red en el bloque crítico de 18:00 a 22:00 horas, la distribuidora **reconoce el 100% de la tarifa marginal horaria de pico (~0.26 USD/kWh)** exclusivamente para energía solar propia en sitio medida en DC/inversor dedicado (prohibido arbitraje red-a-red libre de peajes; y **prohibidas baterías NMC/NCA** en todo BESS estacionario, autorizando solo LFP, Flujo de Vanadio/Hierro, Híbrido Supercondensador+LFP y Sodio-Ion bajo UL 9540A / IEC 62619 / NFPA 855), desatando la inversión privada en almacenamiento y aplanando el pico nacional.

#### 5.2.1. Gestión Dinámica de Capacidad de Aceptación de Red (Dynamic Hosting Capacity) y Protocolo Anti-Saturación DERMS

La inyección simultánea de cientos de megavatios solares descentralizados impone un desafío de física de redes: **los alimentadores de distribución y las subestaciones transformadoras no pueden absorber una cantidad infinita de potencia sin riesgo de colapso por sobretensión o sobrecarga térmica**.

A fin de hacer técnicamente imposible inyectar más energía de la que la red local puede admitir con seguridad, se institucionaliza el **Sistema de Gestión Dinámica de Recursos Energéticos Distribuidos (DERMS)** operado coordinadamente entre el CENACE y las distribuidoras:

1. **La Restricción Física de los Circuitos de Media Tensión (13.8 kV / 22 kV):**
   - Cuando la generación solar fotovoltaica excedentaria en un circuito excede la demanda local de ese mismo ramal, la potencia invierte su sentido de flujo hacia la subestación transformadora (*reverse power flow*).
   - Este flujo inverso provoca elevaciones locales de voltaje que pueden violar los límites admisibles (+5% / -5%), dañar electrodomésticos vecinos y sobrecalentar los devanados del transformador de potencia 69/13.8 kV.

2. **Protocolo DERMS y Curvas de Control en Inversores Inteligentes (Smart Inverters):**
   - Es obligatorio que todo inversor comercial e industrial cumpla la norma **IEEE 1547-2018 y UL 1741 SB** (*Grid-Forming / Smart Inverters*).
   - Los inversores ajustan de forma autónoma su potencia reactiva mediante curvas **Volt-VAr** (absorbiendo reactivos inductivos para mitigar sobrevoltajes locales) y modulan potencia activa mediante curvas **Volt-Watt** cuando el voltaje de la barra se aproxima a los límites normativos.

3. **Algoritmo de Modulación y Jerarquía de Flujo en Tiempo Real:**
   - Mediante telemetría AMI y protocolos digitales estandarizados (IEEE 2030.5 / OpenADR / IEC 61850), las distribuidoras monitorean la carga en cabeza de circuito.
   - **Umbral de Alerta Temprana (80% de Capacidad Térmica):** Cuando la inyección solar agregada alcanza el 80% del límite térmico del alimentador o de la capacidad admisible del transformador, el sistema DERMS emite consignas dinámicas de modulación automática.
   - **Jerarquía Obligatoria de Despacho en Sitio:**
     * *Prioridad 1 (Autoconsumo):* Cobertura de la carga productiva interna de la fábrica u oficina;
     * *Prioridad 2 (Carga de Baterías BESS):* Desvío automático de excedentes para cargar el banco de baterías local;
     * *Prioridad 3 (Inyección Regulada al SNI):* Inyección a la red pública dentro de la cuota dinámica autorizada por la distribuidora bajo la Regla del 70/30;
     * *Prioridad 4 (Limitación Activa de Potencia / Curtailment):* Si el circuito alcanza el 100% de su capacidad admisible, el inversor reduce automáticamente su generación fotovoltaica (*Active Power Curtailment*) para preservar la estabilidad de la red barrial.

4. **Vía Rápida de Conexión con Inyección Cero Dinámica (*Zero Export*):**
   - En alimentadores provisionalmente congestionados, la distribuidora no podrá bloquear el trámite de conexión: se otorgará autorización inmediata bajo modalidad **Zero Export**. La empresa genera el 100% de la energía solar para sus propios motores y baterías, bloqueando electrónicamente la salida a la red pública mediante limitadores de inyección en borne de acometida, hasta que la distribuidora repotencie el circuito.

#### 5.3. Baterías de Almacenamiento (BESS) y Arbitraje Tarifario (Peak Shaving)

El sinceramiento tarifario y la variabilidad en estiaje detonan la rentabilidad no solo de los paneles solares, sino de la combinación **Solar + Sistemas de Almacenamiento con Baterías (BESS)** para empresas y comercios:
1. **La Problemática Tradicional:** La energía solar fotovoltaica genera exclusivamente durante el día (08:00 a 16:30). Sin embargo, el pico de máxima demanda y mayor estrés del sistema eléctrico ecuatoriano ocurre entre las 18:00 y las 22:00.
2. **El Arbitraje Tarifario (Time of Use):** Al cobrarse tarifa a costo real pleno (o tarifas horarias donde la energía en hora punta es sustancialmente más cara), una empresa industrial o comercial puede cargar sus baterías con excedentes solares al mediodía (costo marginal ~6.5 ¢/kWh) y descargar la energía almacenada durante el horario nocturno pico de 18:00 a 22:00 (evitando pagar de 20 a 25 ¢/kWh de la red).
3. **Respaldo Limpio vs. Generador a Diésel:** Sustituye a los generadores térmicos a diésel (que cuestan >30 ¢USD/kWh entre combustible y mantenimiento), garantizando continuidad operativa con cero emisiones y cero ruido.
4. **Viabilidad Financiera (Sin Doble Deducción de IR; `0% IVA / 0% arancel` Permanente y `0% ISD` Nacional a 15 Años):** Eliminando permanentemente la superdeducción adicional del 100% en Impuesto a la Renta y aplicando a **todo el Ecuador** por subpartida SENAE (sin verificaciones de destino) `0% IVA` y `0% arancel` COMEX permanentes + `0% ISD` con **cláusula *sunset* de 15 años** (cubre instalación inicial y primer recambio de inversores/BESS Años 8–12), el combo **Solar + BESS seguro** logra retornos autosostenibles de **4.5 a 5.8 años** (y **~3.0–3.5 años** para solar en cubierta), incentivando la autogeneración privada a largo plazo sin erosionar el IR.

#### 5.3.1. La Regla del 70/30 como Vector Catalizador de Baterías BESS: Horario de Oficina vs. Plantas Continuas 24/7

La decisión de reconocer únicamente el 70% de la energía inyectada al mediodía no es solo un mecanismo de recaudación de peajes, sino **la señal de precio más potente para forzar la adopción masiva de almacenamiento BESS en el sector privado**:

1. **Empresas Comerciales y Horarios de Oficina (08:00 a 17:00):**
   - *El Fenómeno:* Su curva de demanda productiva coincide en un 80% a 90% con la campana de generación solar matutina y diurna. Durante el horario laboral consumen prácticamente toda la energía solar generada en sitio.
   - *El Desafío de los Excedentes:* Los excedentes masivos se suscitan los fines de semana (sábados y domingos), feriados y horas de máxima irradiancia (11:30 a 14:00).
   - *El Incentivo de Baterías:* Si la empresa inyecta esos excedentes a la red el fin de semana, el Estado le retiene el 30%. En cambio, si la empresa instala un sistema de baterías BESS, almacena esa energía solar excedentaria a costo cero y:
     * La utiliza el lunes por la mañana antes de que salga el sol, o
     * La inyecta a la red pública durante las Horas Pico (18:00 a 22:00) recibiendo el **100% de la tarifa marginal nocturna sin retención alguna**.
   - La Regla del 70/30 convierte a la batería en el instrumento idóneo para no "desperdiciar" el 30% retenido.

2. **Plantas Industriales de Operación Continua (24 Horas / 3 Turnos):**
   - *El Fenómeno:* Industrias plásticas, papeleras, metalmecánicas, farmacéuticas y textileras operan con turnos nocturnos intensivos de 19:00 a 07:00 horas, donde la tarifa de red con TOU alcanza su nivel más elevado (18 a 26 ¢USD/kWh).
   - *El Desplazamiento de Demanda:* Al acumular su excedente solar diurno en BESS, la fábrica alimenta su segundo y tercer turno nocturno con energía limpia generada en su propio techo, abatiendo el costo de punta nocturna.

#### 5.3.2. La Paradoja Virtuosa a Largo Plazo: Por qué Forzar a la Industria Reduce sus Costos Estructurales

Existe una paradoja económica y de competitividad fundamental: **retirar el subsidio eléctrico y forzar a las empresas a autogenerar reduce drásticamente los costos de producción a largo plazo**.

1. **La Trampa de la Inercia del Subsidio Barato:**
   - Con tarifas subsidiadas a 9.5 ¢USD/kWh, los directorios corporativos consideraban que invertir en paneles solares era innecesario ("la luz ya es barata").
   - Sin embargo, esa tarifa subsidiada era una ilusión: el sistema colapsaba cada año por sequía, obligando a las industrias a pagar **más de 32 ¢USD/kWh operando generadores térmicos a diésel** o afrontando pérdidas catastróficas por interrupción de líneas de producción.
2. **La Ecuación Nivelada a 25 Años:**
   - Al sincerar la tarifa a 16 - 18.5 ¢USD/kWh, el Estado obliga a las fábricas a salir de la inercia e invertir en solar fotovoltaica con crédito verde CFN/FOGAPE a tasa verde de mercado (8.5%–9.5% anual, con gestión activa de fondos internacionales verdes a tasas concesionales <= 5% anual financiados por terceros).
   - En un plazo de **3.5 a 4.5 años**, el ahorro en planillas paga el 100% del capital e intereses del crédito bancario.
   - A partir del año 5, los paneles solares (cuya vida útil garantizada supera los 25 a 30 años) generan electricidad con un costo operativo marginal de solo **0.015 a 0.020 USD/kWh** (limpieza e inspección de inversores).
   - En el ciclo de vida completo del activo, el costo promedio nivelado (*LCOE*) de la energía de la empresa es de **~0.050 USD/kWh**, es decir, **¡la mitad de lo que pagaban bajo la tarifa subsidiada histórica de 9.5 centavos!**
3. **Veredicto:** Forzar a la industria a instalar energía solar mediante la eliminación del subsidio es la política de competitividad más transformadora del Ecuador: no solo salva al Estado del déficit fiscal, sino que dota a las empresas de energía más barata y limpia que la de sus competidores de la región.

#### 5.3.3. Sustento Fiscal y de Divisas para Legisladores y el MEF: Por Qué Exonerar IVA, Arancel e ISD (15 Años) Ahorra Mucho Más Dinero al Estado que Cobrarlos

En debates legislativos y análisis del Ministerio de Economía y Finanzas (MEF) suele surgir la objeción intuitiva de que exonerar **0% IVA**, **0% arancel** y **0% ISD** a paneles solares, inversores IEEE 1547, baterías BESS seguras y conductores eficientes (`>= #4 AWG` aluminio / `>= #6 AWG` cobre aislado INEN) "cuesta recaudación". **El balance matemático real demuestra exactamente lo contrario:** cobrar impuestos a bienes de capital energético que Ecuador no fabrica es fiscalmente ruinoso, porque obliga al Estado a gastar y perder en divisas varias veces más en diésel importado y deuda pública de generación.

| Concepto de Comparación Fiscal y Cambiaria | Por cada 1 MW Solar + BESS Privado | Escala Nacional (Ola 250–300 MW/año + Cables) | Horizonte / Naturaleza |
| :--- | :--- | :--- | :--- |
| **Impuestos dejados de cobrar (IVA + Arancel + ISD 15a)** | 180,000 a 250,000 USD (una sola vez) | 55 a 75 M USD/año (Años 1–5); baja a 20–32 M USD/año (Años 6–15) | Costo único por equipo instalado (gran parte del IVA empresarial ya era crédito tributario) |
| **Divisas evitadas en importación de diésel térmico (WTI)** | 300,000 a 360,000 USD/año (~105,000 gal/año desplazados) | 75 a 108 M USD/año el Año 1; acumulativo hasta >400 M USD/año al Año 5 | Ahorro recurrente durante 25 años (~7.5 a 9.0 M USD por MW en vida útil) |
| **CAPEX estatal evitado en generación/redes (CELEC/CNEL)** | 1.00 a 1.50 M USD de inversión pública evitada | 250 a 450 M USD/año que el Estado NO tiene que endeudarse para construir | Libera deuda soberana y evita apagones por crecimiento del PIB |
| **Ahorro en pérdidas Joule por cables eficientes (`>= #4 Al / >= #6 Cu INEN`)** | N/A (aplica a redes y plantas industriales) | 45 a 65 M USD/año permanentes frente a ~6–11 M USD/año de costo fiscal neto | Retorno permanente de 5x a 8x para distribuidoras y usuarios |
| **Relación Beneficio / Costo Fiscal para el Estado** | **> 30 a 1 en 25 años** (repago estatal en < 10 meses) | **Ahorro neto positivo desde el Año 1** | **Estrictamente superavitario en caja fiscal y balanza de pagos** |

**Principios de Diseño Fiscal para el Debate Parlamentario:**
1. **La electricidad es infraestructura de producción, no una fuente de alcabala:** Es mucho más rentable para el país producir bienes y servicios con electricidad abundante y competitiva que cobrar impuestos por generarla o por importar los equipos necesarios para generarla. Cuando una fábrica, finca, hospital, colegio o vivienda instala su propia generación solar + BESS, deja de ser una carga sobre el SNI y libera energía hidroeléctrica para el crecimiento productivo.
2. **Eliminación de la Trampa del Crédito Tributario de IVA con Blindaje Tributario-Aduanero v5.2 (Doble Carril Aduanero):** Como la venta de electricidad en Ecuador tiene tarifa **0% de IVA**, todo generador público (CELEC EP) o privado o transmisora/distribuidora que paga **15% de IVA en aduana** o en servicios de *overhaul* OEM absorbe un costo hundido del +15%. Para cerrarlo **sin abrir evasión** (10 exploits Red Team + M0 cerrados), la Ley codifica expresamente los **Arts. 55, 56 y 66 LORTI** y el **Art. 159 LRET** mediante **lista cerrada (*numerus clausus*)** con **`0% IVA` permanente neutro por origen** (GATT Art. III) y **Doble Carril**: (i) **Carril A automático (subpartidas a 10 dígitos, sin control de destino)** para equipos eléctricos inequívocos (turbinas, generadores integrados `>= 50 kVA`, solar, inversores `IEEE 1547 / IEC 62109`, BESS seguros `UL 9540A / IEC 62619 / IEC 62933`, transformadores `>= 10 kVA`, GIS/AIS y equipamiento AT/MT `> 1,000 V`, SPD industrial Tipo 1+2 `>= 20 kA`, capacitores trifásicos `>= 50 kVAR`, conectores bimetálicos, **medidores AMI `DLMS/COSEM` (`9028.30`, neutros por origen)** y conductores certificados —con `0% IVA` universal pero **manteniendo todo cable terminado importado su arancel vigente y `5% ISD`**—); y (ii) **Carril B digital en VUE (validación automática BoM/cupo ARCONEL en 48 horas hábiles sin silencio positivo tributario)** exclusivo para titulares ARCONEL, EPC/contratistas adjudicados y fabricantes `CIIU C2732` en **equipos complementarios AMI (`DCU`, *gateways*/antenas `RF-Mesh/PLC/NB-IoT`, módems *retrofit* `DLMS/COSEM` o `ANSI C12.19`, `TC/TP` `0.2S/0.5S`)** con registro de series/MAC/IMEI exclusivo para Empresas Distribuidoras, CELEC EP, CENACE y sus contratistas adjudicados (prohibido desvío a telecom), **repuestos mayores, torres `>= 69 kV`, cable OPGW IEEE 1138 (`0% IVA` únicamente), repuestos de centrales públicas existentes y maquinaria de fabricación de cables**, sancionando cesión, arrendamiento, comodato, autoconsumo ajeno o desvío telecom con multa del 100% + reliquidación (Art. 190 COPCI). Para **mantenimiento mayor (*overhaul*) OEM y software OT** (`SCADA IEC 61850/DNP3`, `EMS`, `DERMS`, `MDM DLMS/COSEM`; excluyendo ERP/CRM/nube con pérdida total por factura mixta) se exige pago directo a OEM, taller autorizado OEM o taller independiente `>= 10 años` adjudicado por concurso (`>= 3` oferentes), cero paraísos fiscales, control UBO (REBEFICS), aforo salida/retorno por serie en Régimen 51 COPCI y plena vigencia de la **retención en la fuente de IR (Art. 48 LORTI / CDI)**. *Quedan excluidos expresamente todo generador nuevo/usado a gasolina, diésel, GLP, gas natural o dual-fuel, vehículos, maquinaria amarilla, obra civil genérica, sistemas UPS TI (`IEC 62040`), baterías NMC/NCA/plomo-ácido, seguros patrimoniales (`0.025 ¢/kWh`) y GNL industrial (Art. 136 CRE).*
3. **Por qué `0% ISD` nacional (15 Años en Bienes de Capital y Permanente en `CIIU C2732` y Ecosistema AMI) con Conciliación DAI Obligatoria:** En una economía dolarizada, cobrar ISD a bienes de capital que evitan 3x–5x su valor en importación de diésel destruye la balanza de pagos. El plazo de **15 años** cubre la instalación inicial y el primer recambio de inversores/turbinas/BESS (Años 8–12), mientras que en **materias primas/maquinaria `CIIU C2732` y en el ecosistema AMI (`medidores 9028.30` Carril A + `DCU`/antenas/módems/`TC-TP` Carril B)** la exención es **permanente mientras rija el ISD** por tratarse de renovación continua y competitividad industrial. Para impedir giros bancarios fantasma sin importación real, el Art. 159 LRET impone **conciliación automática Banco–SRI–SENAE de DAI**: **180 días** (+90d fuerza mayor) para equipos de catálogo y **hasta 36 meses (1,080 días)** para equipos pesados bajo pedido OEM registrados en ARCONEL; incumplir activa cobro de oficio del **5% ISD + intereses + 50% de recargo**.
4. **Cero erosión del Impuesto a la Renta y Competitividad Pro-Industria Nacional (v5.2):** Se **deroga expresamente en el Art. 10 LORTI** la doble deducción adicional del 100% en IR (evitando doble beneficio). Para los **fabricantes nacionales de conductores (CIIU C2732 homologados INEN)**, sus materias primas eléctricas y maquinaria ingresan con **`0% IVA, 0% arancel y 0% ISD permanente (mientras rija el ISD)`** sin cupos burocráticos (el SRI sigue recaudando el 15% IVA íntegro sobre `#8–#14 AWG` domésticos), mientras **todo cable terminado importado (`BT`, `MT`, `PV Wire`, `>= 69 kV`, `OPGW`) mantiene su arancel vigente y `5% ISD`**, garantizando además **Paridad Financiera Obligatoria en CELEC/CNEL (Local = Extranjero, 10d aceptación tácita -> 30d BCE)** y **control técnico `IEC 60228` a `20 °C` sin demora portuaria**.

##### Balance Neto Específico para el SRI (Justificación Fiscal ante el MEF y la Asamblea Nacional)
Para sustentar la medida frente a objeciones de caja recaudatoria del Servicio de Rentas Internas (SRI), el paquete `v5.2` separa con rigor qué ingresos cede el SRI, cuáles conserva intactos y qué nuevas fuentes de recaudación y ahorro fiscal neto genera:

| Concepto Tributario (Ventanilla SRI) | Impacto Neto para el SRI | Sustento Técnico-Financiero para Debate Legislativo |
| :--- | :--- | :--- |
| **IVA 15% en cables domésticos (`#8, #10, #12, #14 AWG`)** | **Conservado 100%** (cero pérdida) | El segmento residencial/ferretero sin crédito tributario sigue pagando 15% IVA íntegro. |
| **IVA 0% en materias primas `CIIU C2732` (alambrón, XLPE)** | **Prácticamente neutro en caja anual** | Antes el fabricante adelantaba 15% IVA en aduana y lo descontaba como crédito tributario contra sus ventas; ahora no lo adelanta ni genera ese crédito tributario (solo se elimina la retención de liquidez previa). |
| **IVA 0% en `>= #4 Al`, `>= #6 Cu`, `PV Wire` y bienes de capital** | **Cesión real parcial** (`~6–11 M USD/año` en cables; parte del paquete global `55–75 M USD/año` Años 1–5) | En empresas con crédito tributario ya era compensable; el sacrificio real ocurre en consumidores finales y proyectos eléctricos (0% IVA venta energía), pero genera **45–65 M USD/año** menos en pérdidas Joule públicas (retorno `5x–8x`). |
| **ISD 5% en todo cable terminado importado (`BT/MT`, `PV Wire`, `>= 69 kV`, `OPGW`)** | **Conservado 100%** (`+0.15 a +0.43 M USD/año` recuperado vs. `v5.1`) | Cero perforaciones en subpartidas `8544.60/8544.70`; solo conectores bimetálicos e insumos/maquinaria `CIIU C2732` (`~4–6 M USD/año` ISD) gozan de `0% ISD`. |
| **Impuesto a la Renta (25% IR) — Derogatoria Art. 10 LORTI** | **Aumenta / protege base imponible IR** | Se deroga la doble deducción del 100% en depreciación de activos limpios; además, la sustitución de cables importados por producción local `CIIU C2732` genera empleo formal y mayor base de IR en Ecuador. |
| **Retenciones IR (Art. 48 LORTI) y sanciones `DAI / Art. 190 COPCI`** | **Intactas + recaudación punitiva por incumplimiento** | Los servicios OEM/OT mantienen retención en la fuente; giros sin DAI liquidada (180d/36m) activan cobro automático de **5% ISD + intereses + 50% de recargo**. |

* **Síntesis Ejecutiva para el MEF/SRI:** Aunque la ventanilla del SRI cede caja directa de corto plazo (`~55–75 M USD/año` en el arranque del paquete completo, incluyendo aranceles SENAE, bajando a `~20–32 M USD/año` en Años 6–15), la **caja consolidada del Estado** resulta netamente superavitaria desde el Año 1 al sustituir **75 a 108 M USD/año** de diésel térmico importado (`> 400 M USD/año` al Año 5), evitar **250 a 450 M USD/año** de endeudamiento público en generación/redes y cerrar el déficit tarifario subsidiado (`1,982 a 3,535 M USD/año` en 2023–2025).

#### 5.4. Regulación Horaria Condicionada al Superávit para Movilidad Eléctrica (Vehículos Eléctricos)
- **El Principio Físico Inviolable:**
  La electricidad de bajo costo para la recarga de vehículos eléctricos (VE) no puede ser un derecho irrestricto ni un subsidio ciego permanente aplicable a cualquier hora. Físicamente, un vehículo eléctrico es una batería móvil de gran capacidad (50 a 100 kWh).
  Si miles de usuarios conectan sus vehículos eléctricos simultáneamente entre las 18:00 y las 22:00 horas (al regresar del trabajo en plena hora pico nacional), o durante el día en época de estiaje, se fuerzan sobre el sistema dos efectos destructivos:
  1. Sobrecarga crítica de transformadores de distribución residenciales en zonas urbanas.
  2. Despacho forzado de termoeléctricas fósiles a diésel a costos marginales de 25 a 35 ¢USD/kWh, obligando al Estado a quemar combustible caro para mover autos particulares.
- **La Solución Económica por Bloques Horarios (Horas Valle vs. Horas Ordinarias y Pico):**
  1. *Horas Valle Nocturnas de Superávit (23:00 a 06:00 — Asignación por Prioridades Valle A / B / C Anti-Saturación):* La matriz eléctrica cuenta con energía hidroeléctrica base y eólica que de otro modo se vertería o tiene costo marginal casi cero. En este horario exclusivo, la recarga de vehículos eléctricos accede a la tarifa preferencial económica de Valle (~0.065 USD/kWh), incentivando al usuario a programar el cargador inteligente de su vehículo para activarse de madrugada.
  2. *Horas de Superávit Solar Diurno (10:00 a 14:00):* En centros de trabajo o parqueaderos con autogeneración solar o superávit del SNI, se habilitan recargas a tarifa valle solar.
  3. *Horas Llanas y Pico (06:00 a 22:00, especialmente 18:00 a 22:00):* Quien decida recargar su auto eléctrico en estos horarios de estrés de la red debe pagar la **tarifa ordinaria de red o la tarifa a costo real pleno (Time-of-Use en horas pico ~0.260 USD/kWh + Factor de Contingencia Climática)**.
- **Conclusión Técnica:** La movilidad eléctrica solo se abarata cuando ayuda a estabilizar la red nacional consumiendo los excedentes nocturnos o solares; si se recarga en horarios de pico, paga el costo marginal real que le cuesta al país.

---

### 6. MITIGACIÓN DEL IMPACTO INFLACIONARIO Y TRANSICIÓN PRODUCTIVA

#### 6.1. Diagnóstico del Riesgo Inflacionario de Segunda Ronda
Si bien la ley blinda a las familias (hasta 200 kWh/mes base; 250 kWh/mes con inducción acreditada) y a los comercios de alimentos básicos (hasta 500 kWh en tiendas y 800 kWh en panaderías), un encarecimiento intempestivo de la electricidad industrial podría trasladarse a los precios de bienes intermedios (envases, harinas procesadas, cadenas de frío logísticas).

#### 6.2. Estrategia Escalonada en 3 Trimestres (Curva de Adaptación)
Para evitar un shock inflacionario, el retiro del subsidio a industrias se dosifica en un año:
- **Trimestre 1:** Absorción de solo el 33% del diferencial real.
- **Trimestre 2:** Absorción del 66% del diferencial.
- **Trimestre 3:** 100% Costo Real Pleno.

**Ventana de Inversión:** Este plazo de 9 a 12 meses coincide exactamente con el tiempo necesario para que las empresas contraten e instalen plantas solares en techo y baterías BESS o firmen contratos bilaterales PPA con autogeneradores limpios, neutralizando el impacto del costo antes de que llegue al 100%.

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
| con Recargo Sequía (20.5 ¢USD/kWh) | 59.04 USD / mes             | 2.95 USD / mes                     |
| Costo dentro del Bloque Base       |                             |                                    |
| (piso tarifario auditado 0.107 USD/kWh)   | N/A (Excede umbral de 250k) | 1.37 USD / mes                     |
+------------------------------------+-----------------------------+------------------------------------+
| AHORRO ENERGÉTICO Y MONETARIO      | Reducción del 95% en consumo y 56.09 USD de ahorro mensual        |
+------------------------------------+------------------------------------------------------------------+
```

#### 7.3. Termodinámica Comparativa de la Sierra: Calefacción Resistiva y Duchas Eléctricas vs. Eficiencia Térmica
En los Andes ecuatorianos (Pichincha, Azuay, Tungurahua, Chimborazo, Imbabura, Loja), la creencia popular de que "en la Sierra no se consume energía térmica suntuaria" es físicamente falsa. El uso del "efecto Joule" (resistencia eléctrica pura para calentar aire o agua) representa el vector más ineficiente de la termodinámica:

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
| Sequía (20.5 ¢USD/kWh sobre exceso)| 91.02 USD / mes             | 3.20 USD / mes (1 cilindro GLP)    |
+------------------------------------+-----------------------------+------------------------------------+
| AHORRO ENERGÉTICO Y MONETARIO      | Reducción de 444 kWh de red eléctrica y ahorro de 87.82 USD/mes   |
+------------------------------------+------------------------------------------------------------------+
```

#### 7.4. Justificación del Techo Nacional Unificado en 250 kWh/mes (Sin Excepciones Geográficas)
La fijación estricta de **250 kWh/mes como umbral único nacional** (eliminando cualquier excepción de 300 kWh en la Costa) se fundamenta en tres verdades de física y equidad:
1. **Tratamiento Equitativo del Confort:** Tanto el enfriamiento por aire acondicionado en Guayaquil como el calentamiento por calefactores o duchas de alta resistencia en Quito constituyen consumos suntuarios de confort térmico que deben pagar su costo real si exceden el límite de subsistencia.
2. **Suficiencia Vital Demostrada:** 250 kWh/mes cubren holgadamente refrigeración eficiente, iluminación LED, televisión, conectividad y hasta tres ventiladores de 60 W encendidos 12 horas al día en la Costa (64.8 kWh/mes), o duchas moderadas y electrodomésticos en la Sierra.
3. **Señal Económica Universal en Estiaje:** Al unificar el techo en 250 kWh, se envía una señal idéntica a todo el país: durante la sequía, quien use la red para climatizar o calentar por encima de lo básico, asume el costo real pleno (0.185 USD/kWh) más el recargo estacional de 2 centavos ($FCC = 0.020 USD/kWh).

#### 7.5. El Recargo Estacional de Sequía (+0.02 USD/kWh) y la Bonificación por Ahorro del 10%
- Durante los meses de estiaje declarados por CENACE, todo kWh excedente (>250 kWh) paga **0.205 USD/kWh** en horas llanas y hasta **0.280 USD/kWh** en horas pico (18:00 a 22:00).
- **Gatillo de Exoneración Total (Premio al Ahorro):** Si el hogar reduce su consumo mensual en al menos un **10%** frente al mismo periodo del año previo, queda **100% exonerado del recargo de 2 centavos**, pagando únicamente la tarifa base sobre el volumen reducido.
- **Resultado en Planilla:** Un hogar que sustituye split por ventilador en la Costa, o apaga el calefactor y optimiza duchas en la Sierra, reduce su consumo de 440 kWh a 240 kWh/mes, quedando por debajo de los 250 kWh y viendo caer su factura mensual de **55 - 75 USD a solo 22.80 USD/mes (-58% a -69% de reducción en planilla)**.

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

**Impacto del Esquema Horario (Time-of-Use - TOU):**
- Al declarar una tarifa diferenciada por horas, se genera un fuerte incentivo para el **desplazamiento de carga (Load Shifting)**:
  - Panaderías artesanales desplazan parte de su proceso de amasado hacia las horas valle de la madrugada (02:00 a 06:00) o de mediodía, reduciendo sensiblemente su planilla mensual.
  - Industrias y comercios cargan sus baterías BESS en horas valle diurnas o nocturnas y las descargan de 18:00 a 22:00, ahorrando dinero y evitando apagones.
  - Hogares programan lavadoras, bombas de agua o recarga de autos eléctricos fuera del pico nocturno.

#### 9.2. Infraestructura de Medición Avanzada (AMI - Medidores Inteligentes)
Para que el usuario pueda facturar con tarifas horarias y aprovechar el net metering solar 1:1, es indispensable la transición tecnológica de los antiguos medidores electromecánicos a **medidores inteligentes bidireccionales con telemetría**:
- Registro por intervalos de 15 minutos de energía activa y reactiva.
- Corte y reconexión remota inmediata (reduciendo cuadrillas y costos operativos de campo).
- Comunicación bidireccional mediante radiofrecuencia o celular (GPRS/LTE/PLC).
- Detección instantánea de fraudes, manipulaciones y pérdidas no técnicas.

#### 9.3. Modelo Económico del Medidor Inteligente AMI (Blindaje v4.0: Voluntario <= 200 kWh y Depósito 100% Costo Reembolsable)
Históricamente, en el Ecuador la provisión de medidores ha sufrido escasez crónica de inventarios y demoras superiores a un año. En la arquitectura **v4.0/v4.1**, se elimina cualquier cobro compulsivo a familias de bajo consumo:
- **Voluntario para Hogares `<= 200 kWh/mes` con Medidor Funcional:** Ningún hogar con consumo básico está obligado a cambiar su medidor ni a pagar cuotas adicionales.
- **Recambios por Conveniencia de la Distribuidora (Sin Cuota Extra):** Cuando la distribuidora sustituye un medidor funcional por conveniencia operativa, lo amortiza manteniendo temporalmente el cargo de comercialización en `1.414 USD/mes` (usando los `0.51 USD/mes` de ahorro en lectura manual) sin cobrar cuotas extra ni derogar la Ley Orgánica de Defensa del Consumidor.
- **Nuevos Suministros o Solicitud Voluntaria (Tarifa Valle `~0.065 USD/kWh`):** Rige un **Depósito de Garantía Patrimonial Reembolsable** equivalente al **100% del costo de adquisición a escala** (`55.00 a 65.00 USD`, diferido a 36 meses sin intereses = `1.53 a 1.81 USD/mes`, **100% reembolsable** al cierre del contrato). Los costos operativos de telemetría/siniestralidad se reconocen en el VAD regulado, sin recargo sobre el depósito.

| Componente / Concepto | Valor Monetario Estimado | Propósito Técnico |
| :--- | :--- | :--- |
| Costo de compra consolidada a escala (AMI bidireccional) | 55.00 a 65.00 USD | Equipo de telemetría homologado |
| **Depósito de Garantía Reembolsable (100% Costo, solo nuevos/voluntarios)** | **55.00 a 65.00 USD** | Saldo patrimonial 100% reembolsable al usuario |
| **Financiamiento social diferido a 36 meses sin intereses** | **1.53 a 1.81 USD/mes** | Cuota opcional solo en nuevos suministros o solicitud voluntaria |

#### 9.4. Viabilidad Jurídica: Respeto a la Ley de Defensa del Consumidor
Al establecer el carácter voluntario para hogares `<= 200 kWh/mes`, la amortización interna en recambios por conveniencia de la distribuidora y la figura de depósito 100% reembolsable (no venta mercantil) para nuevos suministros, la reforma **respeta íntegramente la Ley Orgánica de Defensa del Consumidor (Art. 40)** y queda blindada ante la Corte Constitucional.

#### 9.5. Sostenibilidad Financiera: Prohibición de Servicio a Pérdida y Descuento del 2% por Pronto Pago
- **Finanzas Sanas para Invertir (0% Fuga IR/Utilidades):** La ley fija un **margen operativo de rentabilidad y reinversión del sector no inferior al diez por ciento (10%)** (70% Reserva Obligatoria de Reinversión en el patrimonio de cada empresa concesionaria — con 0% IR por Art. 9.2 LORTI / Art. 41 LOEP y 0% utilidades laborales por Art. 328 inciso final CRE en empresas con >50% participación estatal — y 30% liquidez/repuestos críticos).
- **Estrategia de Liquidez Acelerada (Descuento del 2% por Pronto Pago):** Descuento del 2% en la planilla por pago dentro de los primeros 5 días hábiles o débito bancario automático.

#### 9.6. Pago Automático Mensual Preventivo BCE para GADs y Régimen Coercitivo con Debido Proceso (v4.1)
Para erradicar la cartera incobrable municipal sin violar la autonomía de los GADs (Arts. 238/270 CRE), el debido proceso (Art. 76 CRE) ni confiscar fondos bomberiles, la reforma v4.1 implementa cinco mecanismos coordinados:
1. **Pago Automático Mensual Preventivo desde el BCE (Reforma COPLAFIP Art. 165 y COOTAD):** Todo GAD activa un **Convenio de Débito Automático Mensual de Servicios Básicos Estratégicos** sobre su cuenta en el BCE (precedente BDE) para cubrir su consumo propio (edificios, plantas de agua potable e instalaciones municipales), con **ventana de verificación/objeción de 15 días calendario** (Art. 76 CRE).
2. **Cláusula de Simetría Fiscal, Intangibilidad de Bomberos y Tope 30% en Tasa de Basura:** Si el MEF tiene atrasos en asignaciones MET con el GAD, **queda prohibido debitar liquidez propia del municipio o retener sus tasas**; el BCE ejecuta un **cruce contable neto automático** contra la deuda del MEF. **La contribución bomberil es 100% intangible** (0% retención). Solo por mora nueva corriente >60 días y con saldo en firme podrá retenerse hasta un **tope máximo del 30% de la tasa de basura** (con 90 días para convenios a 36–60 meses sobre mora histórica).
3. **Corte Remoto Quirúrgico con Garantía de Debido Proceso:** Prohibido cortar hospitales, agua potable, bomberos y seguridad ciudadana. El corte remoto a dependencias administrativas no esenciales requiere **aviso previo de 5 días hábiles** y se bloquea ante reclamo administrativo pendiente (previo pago del monto no controvertido). Las disputas tarifarias se sustancian en la **vía contencioso-administrativa (Art. 42 num. 4 LOGJCC)**, sin restringir medidas cautelares constitucionales.
4. **Conciliación BCE (30 días) y Responsabilidad Administrativa/Civil (LOCGE / COOTAD):** Para saldos controvertidos, agotada la conciliación de 30 días con resolución firme de ARCONEL (título ejecutivo), el BCE compensa saldos no comprometidos a gasto social. La mora culposa >60 días obliga a examen especial de la Contraloría (LOCGE) y remisión al órgano competente del COOTAD para autoridades de elección popular.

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
3. Para los bloques preferentes (250 kWh residencial y 500/800 kWh alimentario), se asigna contablemente la energía más barata que quede en el despacho en ese momento. Al agotarse la hidroelectricidad, la tarifa de dichos bloques absorberá únicamente el incremento real de la fuente sustituta más económica disponible.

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
| (Exonera los 250 kWh base y aplica a resto) | (19,250,000,000 kWh)        |                           |
+---------------------------------------------+-----------------------------+---------------------------+
```

* **Poder Adquisitivo del Fondo en el Mundo Real:**
  1. **Año 1:** Financiamiento e instalación de **250 MW / 1,000 MWh en sistemas de baterías BESS** en subestaciones críticas (Trinitaria, Pascuales, Dos Cerritos, Tisaleo). Esto inyecta 250 MW en la hora pico nocturna (18:00 a 22:00), eliminando de golpe los racionamientos por déficit de potencia.
  2. **Año 2:** Recuperación y modernización mayor de la central termoeléctrica a gas natural local Termogas Machala (incorporando ciclo combinado) y dragado/desarenado de sedimentos en Coca Codo Sinclair y Paute.
  3. **Año 3:** Blindaje de redes de distribución, subestaciones y telemetría de CNEL EP, reduciendo pérdidas del 20% al 12% (ahorrando otros 150 M USD/año recurrentes).
* **Impacto en el usuario:**
  - Para un usuario que consume 200 kWh (dentro del bloque protegido), el impacto es de \$0.00 en el Escenario B o de apenas **\$2.00 USD al mes** en el Escenario A.
  - El usuario prefiere pagar \$2.00 USD más al mes antes que sufrir apagones que le queman los electrodomésticos, le pudren la comida en la refrigeradora o lo obligan a gastar \$150 USD en gasolina para un generador ruidoso.

#### 11.4. Titularización de Flujos y Emisión de Bonos Verdes de Infraestructura: Apalancamiento Inmediato de 1,200 a 1,500 M USD
- **El Cuello de Botella del Flujo Corriente (Pay-as-you-go):**
  Aunque el FERRE recauda anualmente entre 240 y 345 M USD en efectivo, los megaproyectos de infraestructura eléctrica (como la hidroeléctrica en cascada Cardenillo de 596 MW que requiere un CAPEX de ~1,300 M USD o la repotenciación integral de alimentadores de CNEL que requiere ~400 M USD) sufrirían demoras de 6 a 8 años si se financian únicamente con los saldos corrientes anuales acumulados año tras año.
- **La Estructuración Financiera:**
  La ley autoriza la **titularización de hasta el 50% de los flujos futuros predecibles del FERRE** (respaldados por el rubro de resiliencia y los peajes del Net Billing) a través de un fideicomiso mercantil autónomo calificado por la Superintendencia de Compañías, Valores y Seguros y calificado con grado de inversión internacional:
  - Emisión de **Bonos de Infraestructura Eléctrica y Resiliencia Climática** a 15 años plazo, con cupón estructurado del 6.0% al 6.5% anual en mercados internacionales y multilaterales (BID Invest, CAF, IFC).
  - Permite monetizar y levantar de forma inmediata un **capital de inversión líquida de 1,200 a 1,500 millones de USD de CAPEX en el Año 1**.
  - Este capital permite licitar y construir de forma simultánea Cardenillo (596 MW), desplegar 500 MW en baterías BESS y modernizar el 100% de las subestaciones de CNEL en un plazo de 36 a 48 meses, cortando de raíz los apagones.

#### 11.5. Mecanismo de Obras por Impuestos para Redes de Distribución y Subestaciones (Blindaje Anti-Sobreprecio v5.0: Precios Techo ARCONEL, Subasta >= 3 EPC No Vinculados y Cupo Anual MEF)
- **El Problema de la Contratación Pública Tradicional (SERCOP):**
  Históricamente, los procesos de licitación pública en CNEL y CELEC sufren impugnaciones, litigios y demoras burocráticas que postergan el tendido de alimentadores y subestaciones entre 2 y 4 años.
- **La Solución Regulatoria:**
  La incorporación de la figura de **Obras por Impuestos Eléctricas** permite que consorcios privados (empresas mineras, cámaras camaroneras, parques industriales o consorcios de autogeneración):
  1. Diseñen, financien y construyan directamente subestaciones (138/69 kV) y alimentadores trifásicos de media tensión bajo normas de homologación de ARCONEL.
  2. Cumplida la fiscalización y entrega de la obra a la distribuidora pública, el SRI les entrega Notas de Crédito Tributarias para compensar el 100% de su Impuesto a la Renta corporativo a lo largo de 3 a 5 años.
  3. Resultado: Se salta la traba burocrática del SERCOP, el Estado no desembolsa caja directa y la red pública de distribución se expande y moderniza a costo eficiente auditado.

#### 11.6. Fideicomiso Mercantil Irrevocable con Subcuentas Estancas, Reserva de Liquidez y Arbitraje Contractual [M1 — Reducción de WACC]
- **Diagnóstico Dual (Caja Desviada y Sobrecosto por WACC Elevado):**
  Históricamente, las empresas eléctricas de distribución cobraban las planillas de los abonados y utilizaban dichos recursos con discrecionalidad como su "caja chica", priorizando gasto corriente y nómina mientras acumulaban cientos de millones en deudas con CELEC EP y Transelectric. A su vez, ante la falta de aislamiento fiduciario real y el riesgo de cambio unilateral de reglas contractuales, bancos multilaterales e inversionistas privados exigen en Ecuador un **WACC de 13% a 15%+** (vs. `8%–10%` en mercados con cobro bancable). Dado que cada `1%` adicional de WACC encarece el `LCOE` en `0.004–0.006 USD/kWh`, el riesgo institucional de cobro impone hoy un sobreprecio estructural de **`0.015` a `0.025 USD/kWh`** durante 20 años.
- **Por qué se descartó el esquema previo (BCE fiduciario, caja única mezclada y arbitraje vía tratados):**
  1. *BCE como fiduciario:* Jurídicamente inviable bajo el COMYF, ya que el Banco Central no administra fideicomisos mercantiles ni asume responsabilidad fiduciaria.
  2. *Caja única mezclada:* Mezclar todos los ingresos en una bolsa común obligaría a distribuidoras financieramente sanas (EEQ S.A., Centrosur S.A.) a subsidiar de facto la mora e ineficiencia de CNEL EP.
  3. *Arbitraje basado en tratados de inversión:* Choca con el **Art. 422 de la Constitución**, anulando la cláusula ante control constitucional.
- **La Solución Estructural M1 (Cero Subsidios Estatales):**
  1. **Fideicomiso Mercantil Irrevocable (Libro II COMYF — Ley de Mercado de Valores):** El **100% de la recaudación eléctrica** entra directamente desde los bancos recaudadores a las cuentas del fideicomiso —sin pasar por la CUT ni cuentas discrecionales de las distribuidoras— bajo administración exclusiva de **CFN Fiduciaria** o una **fiduciaria privada regulada por la SCVS** seleccionada por concurso competitivo. El **BCE** actúa exclusivamente como **banco depositario y agente pagador automático (Art. 36 COMYF)**.
  2. **Subcuentas Estancas por Distribuidora (*Ring-Fencing*):** Cada distribuidora tiene su propia subcuenta patrimonial estanca e incomunicada (desagregada por unidad de negocio en CNEL EP) y responde solo con su propio flujo, prohibiéndose cualquier subsidio cruzado entre operadoras.
  3. **Cascada Automática de Prelación Forzosa (4 Niveles por Subcuenta):**
     - *Prelación 1 (Generación y Transmisión):* Pago íntegro de facturas de PPAs privados/concesiones, CELEC EP, liquidaciones CENACE y peajes SNT (Transelectric/transmisores privados).
     - *Prelación 2 (Reserva de Liquidez Revolvente de 3 a 6 Meses):* Reposición automática del colchón de 3 a 6 meses por subcuenta, fondeado con los propios flujos del esquema tarifario/FERRE (**cero transferencias del PGE**) para absorber desfases temporales de cobro o estiajes sin mora técnica.
     - *Prelación 3 (FERRE y Reinversión 70%):* Transferencia intangible de excedentes y rubro `<= 0.01 USD/kWh` al FERRE + acreditación del 70% del margen del 10% a reinversión patrimonial.
     - *Prelación 4 (VAD y Liquidez Operativa):* Transferencia del saldo remanente a la distribuidora para cubrir su VAD, cuadrillas AMI/antifraude/LED y el 30% restante del margen como reserva operativa y de repuestos.
  4. **Arbitraje Internacional Estrictamente Contractual:** Se habilitan cláusulas arbitrales de sede neutra (CCI / UNCITRAL) en PPAs y concesiones al amparo exclusivo del **Art. 190 CRE**, **Art. 4 de la LAM** y **Art. 16.1 del COPCI**, previo **dictamen favorable obligatorio de la PGE**, sin tocar ni invocar el Art. 422 CRE.
- **Impacto Realista:** Aísla el riesgo de caja de CNEL/distribuidoras y permite reducir el WACC en **`200–350 puntos básicos` (`-0.010` a `-0.020 USD/kWh` en subastas)**; sin embargo, bajo estricto realismo económico, **no elimina el riesgo país macroeconómico soberano** del Ecuador, el cual depende de la disciplina fiscal general.

#### 11.7. Capping Regulatorio de Pérdidas de Distribución en el VAD (Eficiencia por Desempeño a 8.5%)
- **Diagnóstico del Traslado de Ineficiencias:**
  Diversas unidades de negocio de CNEL EP registran pérdidas totales de energía de entre el 16% y el 22% (explicadas primordialmente por hurto masivo, tomas clandestinas en zonas urbanomarginales e ineficiencia en cuadrillas de fiscalización). Históricamente, las empresas presionaban para que el pliego tarifario reconociera estas mermas como "costo del sistema", castigando a los usuarios honestos o generando déficit estatal.
- **La Regulación de Desempeño ARCONEL:**
  Se impone un **límite máximo legal de pérdidas técnicas reconocibles del ocho coma cinco por ciento (8.5%)** en la fijación del VAD.
- **Consecuencia Financiera y Patrimonial:**
  Cualquier pérdida energética que sobrepase el 8.5% no podrá bajo ningún concepto ser trasladada a la tarifa de los usuarios ni asumida por el Presupuesto General del Estado. Dicho quebranto debe ser absorbido directamente como **pérdida patrimonial en el balance contable de la distribuidora**, con causal expresa de remoción para sus directores y gerentes si no reducen las pérdidas al umbral normativo mediante telemetría AMI y blindaje de acometidas.

#### 11.8. Agilización Constitucional de Permisología MAATE y Ocupación Judicial Sumaria de Servidumbres [M2]
- **Diagnóstico de Tiempos Muertos:**
  Tramitar licencias ambientales en el MAATE y liberar servidumbres de paso para líneas de transmisión o centrales renovables tarda hoy entre **18 y 42 meses**, elevando los intereses intercalarios y bloqueando proyectos incluso en terrenos industriales ya intervenidos.
- **Descartes Constitucionales (Auditoría Legal):**
  Se descartaron expresamente el **silencio administrativo positivo en licencias ambientales** (inconstitucional bajo Arts. 395–397 CRE y Art. 172 COA Ambiental), la **ocupación administrativa directa sin juez** (viola Arts. 321 y 323 CRE) y cualquier vía rápida sobre SNAP o territorios comunales sin consulta previa (Art. 57 num. 7 CRE).
- **Arquitectura M2 Blindada:**
  1. **Registro Ambiental Automático SUIA (`<= 10 MW`):** Proyectos solares y BESS `<= 10 MW` en techos, parques industriales o suelo urbano/agroindustrial ya intervenido acceden a Registro Ambiental automático en línea sin EsIA completo.
  2. **Plazo Perentorio EsIA (`<= 90` Días Hábiles) + Sorteo Ciego de Peritos:** Informe consolidado único de observaciones (prohibido goteo); sin silencio positivo ambiental, pero con responsabilidad LOCGE y derivación automática en SUIA a **perito acreditado por sorteo ciego** remunerado con la tasa pre-asignada del promotor (cero subsidio estatal).
  3. **Ocupación Judicial Sumaria COGEP (`10–15` Días Hábiles):** Reformando el Art. 51 LOSPEE + COGEP, consignado el **100% del avalúo comercial pericial** en cuenta judicial, el juez ordena la ocupación inmediata en 10–15 días hábiles; cualquier disputa de avalúo prosigue solo por el justo precio adicional sin paralizar la obra.
  4. **Exclusión Expresa:** SNAP, ecosistemas frágiles (páramos, manglares, Galápagos) y territorios indígenas/comunales (consulta previa obligatoria Art. 57 num. 7 CRE).

---

### 12. PROPUESTAS DE INGENIERÍA ESTRUCTURAL Y OPTIMIZACIÓN DEL SISTEMA ELÉCTRICO NACIONAL

A fin de erradicar de forma definitiva los problemas de racionamiento, déficit de potencia en horas pico y obsolescencia operativa, el sinceramiento tarifario y la gobernanza del FERRE se articulan con siete optimizaciones de ingeniería de alto impacto:

#### 12.1. Cierre de Ciclo Combinado en Termogas Machala (+150 MW sin Consumo de Gas Adicional)
- **Diagnóstico Termodinámico:** La central termoeléctrica Termogas Machala (provincia de El Oro) opera actualmente con turbinas de gas en ciclo abierto simple (eficiencia térmica de solo 32% a 34%), arrojando gases de combustión a más de 500 °C por las chimeneas a la atmósfera.
- **La Solución de Ingeniería:** Instalación de calderas de recuperación de calor por vapor (HRSG - *Heat Recovery Steam Generators*) acopladas a una turbina de vapor de condensación, cerrando el ciclo termodinámico (Ciclo Combinado).
- **Impacto Energético y Económico:**
  - Añade entre **130 y 150 MW de potencia eléctrica firme y continua** al Sistema Nacional Interconectado sin requerir ni un solo pie cúbico adicional de gas natural del Golfo de Guayaquil (Campo Amistad).
  - Eleva la eficiencia térmica de la central al **54% - 56%**.
  - Reduce el costo medio de generación de la planta de 8.5 a **5.0 ¢USD/kWh**, aportando potencia de base firme a la Costa ecuatoriana para blindar el bombeo y la industria camaronera.

#### 12.2. Aceleración de la Interconexión Internacional a 500 kV Ecuador-Perú
- **Diagnóstico de Complementariedad Hidrológica:** Las cuencas hidrográficas de la vertiente amazónica del Ecuador y del Perú presentan regímenes pluviométricos desfasados y complementarios:
  - Cuando los ríos andinos orientales de Ecuador entran en estiaje severo (octubre a marzo), Perú dispone de caudales estables y un superávit estructural de generación térmica a gas natural de bajo costo proveniente de los yacimientos de Camisea.
  - Cuando Ecuador goza de abundancia hídrica (abril a septiembre), las hidroeléctricas ecuatorianas pueden exportar excedentes limpios a Perú.
- **La Obra Estratégica:** Línea de transmisión a 500 kV Chorrillos - Pasaje - Frontera (aproximadamente 550 km de circuito troncal binacional con capacidad de transporte de **1,000 MW**).
- **Beneficio Financiero:** Permite importar potencia firme peruana durante el estiaje a costos regulados de **7.0 a 9.0 ¢USD/kWh**, desplazando por completo la importación colombiana de emergencia a diésel que ha llegado a costar entre 28.0 y 45.0 ¢USD/kWh.

#### 12.3. Conversión de Gas de Mecheros Petroleros a Electricidad en Boca de Pozo ("Flare-to-Power" Modular Privado)
- **Diagnóstico Ambiental y Energético:** En los campos petroleros de la Amazonía (Orellana y Sucumbíos) se queman en mecheros aproximadamente **60 a 80 millones de pies cúbicos diarios (MMSCFD) de gas natural asociado**, liberando CO2 y calor mientras las operaciones de bombeo del SOTE y pozos queman diésel importado subsidiado.
- **La Solución Modular Olimpo:** Autorizar de inmediato contratos privados de autogeneración en sitio donde empresas especializadas instalan **motogeneradores y microturbinas modulares en contenedores (skids sobre ruedas)** directamente al pie de los pozos petroleros.
- **Impacto:**
  - Generación de **350 a 450 MW de potencia firme** en el Oriente ecuatoriano.
  - Autoabastecimiento del 100% de la carga electromecánica petrolera (bombeo electrosumergible y estaciones de bombeo de crudo), retirando más de 200 MW de demanda de la red nacional y apagando generadores diésel contaminantes.
  - Cero gasto del Fisco: inversión 100% privada con cobro eficiente por kWh entregado en borne de pozo.

#### 12.4. Compensación Reactiva Dinámica y Recuperación de Capacidad en Subestaciones de CNEL EP (+150 MW Útiles)
- **Diagnóstico de Red en la Costa:** En las áreas de concesión de CNEL EP (Guayas, Manabí, Los Ríos, El Oro), la proliferación de motores industriales sin corregir y equipos de climatización genera una demanda masiva de potencia reactiva inductiva, degradando el factor de potencia a niveles críticos de **0.80 a 0.84**.
- **Consecuencia Técnica:** La potencia reactiva satura las líneas de transmisión y sobrecalienta los transformadores, provocando caídas de voltaje severas y bloqueando el transporte de potencia activa real.
- **La Optimización:** Instalación de bancos automáticos de capacitores y compensadores estáticos de reactivos dinámicos (STATCOMs) en 24 subestaciones troncales de distribución.
- **Resultado:** Al corregir el factor de potencia a **0.98**, se liberan de golpe entre **120 y 180 MW de capacidad de transporte útil** en las mismas líneas existentes, estabilizando el voltaje en Guayaquil, Manta y Machala sin tender un solo kilómetro de cable nuevo.

#### 12.5. Electrificación Eficiente del Sector Camaronero (Sustitución de Bombeo Diésel por Motores Trifásicos a Costo Real)
- **Diagnóstico Productivo:** El sector camaronero ecuatoriano (más de 220,000 hectáreas de piscinas) consumía históricamente millones de galones de diésel subsidiado en motores de combustión interna estacionarios para aireación y bombeo de recambio de agua.
- **La Optimización:** Tendido de redes trifásicas dedicadas de media tensión (13.8 / 34.5 kV) para alimentar motores eléctricos y aireadores tipo *paddlewheel* con variadores de frecuencia.
- **Rentabilidad Mutua sin Subsidios:** A una tarifa industrial a costo real eficiente de **10.0 a 11.5 ¢USD/kWh**, el costo de operación del productor camaronero se reduce en un **38% a 45%** frente al costo de operar con diésel no subsidiado, amortizando la infraestructura eléctrica en menos de 3 años, reduciendo la huella de carbono de la exportación acuícola y erradicando el contrabando de combustible marino.

#### 12.6. Despacho Hidrotérmico Predictivo con Modelado Satelital y Redes Neuronales en CENACE
- **Diagnóstico Operativo:** El CENACE ha dependido históricamente de reglas hidrológicas deterministas con escasa anticipación sobre las crecidas y secas de la cuenca amazónica (Paute, Mazar y Coca Codo).
- **La Modernización:** Implementación de un gemelo digital con modelos hidrológicos predictivos basados en redes neuronales e inteligencia artificial, alimentados por telemetría satelital de radar y precipitación en tiempo real (misiones GPM de la NASA y Copernicus de la ESA).
- **Impacto en Confiabilidad:** Permite anticipar caudales con **72 a 96 horas de anticipación**, optimizando el llenado y vaciado estratégico de los embalses de Mazar y Amaluza, eliminando vertimientos no controlados de agua y reteniendo el recurso hídrico para cubrir con precisión matemática el pico nocturno de las 18:00 a las 22:00 horas.

#### 12.7. Hoja de Ruta Hidroeléctrica Estratégica: Priorización de Cardenillo (596 MW) y Bombeo Reversible (Pumped-Storage) vs. Descarte de Filo de Agua sin Embalse
- **Diagnóstico Forense de la Matriz Hidroeléctrica Ecuatoriana:**
  Ecuador cuenta con una potencia nominal instalada de más de 5,300 MW hidroeléctricos, pero durante el estiaje amazónico (octubre a marzo) la generación efectiva se desploma a menos de 2,100 MW. Este colapso obedece a un error doctrinario de planificación estatal: la construcción de macrocentrales a filo de agua sin embalse de regulación estacional (ej. Coca Codo Sinclair de 1,500 MW nominales).
- **Descarte Técnico Obligatorio de Macro-Proyectos a Filo de Agua sin Embalse:**
  1. *Vulnerabilidad Extrema al Estiaje:* Sin un vaso de almacenamiento de varios meses, cuando el caudal del río Coca cae de 290 m3/s a 60 m3/s, la potencia de Coca Codo se derrumba por debajo de 400 MW (<27% de factor de planta), coincidiendo exactamente con la sequía nacional.
  2. *Abrasión por Sedimentos Cuarzosos:* Durante crecidas de lluvia, el arrastre de sedimentos abrasivos (>10,000 ppm de cuarzo) obliga a cerrar compuertas desarenadoras para no destruir los rodetes de las turbinas, provocando apagones simultáneos paradójicamente en plena época de lluvias.
  3. *Riesgo Geológico Catastrófico:* La erosión regresiva del río Coca amenaza de forma permanente la captación de agua y obras civiles.
  *Decisión:* Queda formalmente descartada la priorización de nuevas centrales hidroeléctricas a filo de agua sin regulación estacional.
- **Priorización 1: Proyecto Hidroeléctrico Cardenillo (596 MW, 3,350 GWh/año):**
  - *Ubicación y Sinergia en Cascada:* Constituye el último escalón del Complejo Hidroeléctrico Paute Integral (río Paute), ubicado aguas abajo de la central Sopladora.
  - *Ventaja Física Innegable:* Cardenillo aprovecha exactamente el mismo caudal turbinado que **ya fue regulado y almacenado aguas arriba por los dos grandes embalses del país: Mazar (410 millones de m3) y Amaluza (120 millones de m3)**. No requiere inundar grandes valles agrícolas ni crear un nuevo embalse masivo.
  - *Costo Eficiente y Resiliencia:* Con un CAPEX estimado en aproximadamente 1,300 millones de USD y un LCOE inferior a 0.038 USD/kWh, aporta 596 MW de energía limpia de base ultra-barata, financiable mediante la titularización de flujos del FERRE y concesión privada a 30 años sin aval soberano.
- **Priorización 2: Centrales Hidroeléctricas de Bombeo Reversible (Pumped-Storage Hydro - PSH, 300 a 500 MW):**
  - *El Rol de Batería de Agua a Gran Escala:* Con la masiva inyección solar diurna impulsada por la presente reforma (Net Billing 70/30), el mediodía (10:00 a 14:00) registrará abundante energía eléctrica a costo marginal cero.
  - *Ciclo Termodinámico Cerrado:* Se acondiciona un circuito reversible de bombeo-turbinado entre dos vasos con desnivel hidráulico (ej. entre embalses de la cascada del Paute o Daule-Peripa):
    - Al mediodía, las turbinas reversibles operan como bombas de alta potencia consumiendo los excedentes solares diurnos para subir agua desde el reservorio inferior al superior.
    - Durante el pico nocturno (18:00 a 22:00), el agua se descarga por gravedad turbinando a máxima capacidad para inyectar entre **300 y 500 MW de potencia de punta 100% limpia a costo de combustible cero**.
  - *Eficiencia del Ciclo:* Presenta una eficiencia de ciclo completo (Round-Trip Efficiency) del **76% al 80%**, con una vida útil superior a 50 años (muy superior a las baterías químicas de litio que degradan en 10-12 años), resolviendo estructuralmente el pico nocturno de demanda sin quemar diésel fósil.

#### 12.8. Estandarización de Conductores Eléctricos Eficientes (Aluminio #4 AWG Bifásico / Cobre #6 AWG + Conectores Bimetálicos) y Exención Fiscal (0% IVA LORTI y 0% Arancel COMEX Art. 305 CRE)

- **Diagnóstico Termodinámico de las Pérdidas Técnicas en Redes de Distribución y Acometidas:**
  En las redes de distribución de baja tensión (120/240 V) y acometidas domiciliarias de las empresas distribuidoras (particularmente CNEL EP), una porción sustancial de las pérdidas técnicas de distribución (que representan del 8% al 10% de la energía inyectada) ocurre por disipación térmica irreversible por Efecto Joule en conductores de sección insuficiente.
  Históricamente, contratistas y usuarios instalaban cable de calibre #8 AWG debido a su menor costo inicial por metro lineal, ignorando el costo operativo acumulado durante 30 años de vida útil.

- **Fundamento Físico y Matemático de la Sección Transversal:**
  La resistencia eléctrica de un conductor cilíndrico uniforme responde a la ley física:

$$R = \frac{\rho \times L}{A}$$

  Donde $\rho$ es la resistividad volumétrica del material conductor ($\Omega\cdot\text{m}$), $L$ es la longitud del tramo (m) y $A$ es el área de sección transversal del conductor ($\text{mm}^2$).
  La potencia disipada en forma de calor por pérdidas Joule es proporcional al cuadrado de la corriente transportada:

$$P_{\text{pérdidas}} = I^2 \times R = I^2 \times \frac{\rho \times L}{A}$$

- **Comparativa Rigurosa: Calibre #8 AWG vs. Calibre #6 AWG:**
  1. *Calibre #8 AWG:* Diámetro nominal de 3.26 mm; área de sección transversal de **8.37 mm²**.
     - Resistencia en cobre a 20 °C: 2.06 ohm/km.
     - Resistencia en aluminio a 20 °C: 3.38 ohm/km.
  2. *Calibre #6 AWG:* Diámetro nominal de 4.11 mm; área de sección transversal de **13.30 mm²** (+58.9% de área de conducción).
     - Resistencia en cobre a 20 °C: 1.30 ohm/km.
     - Resistencia en aluminio a 20 °C: 2.13 ohm/km.

- **Reducción Cuantitativa de Pérdidas Térmicas:**
  Al sustituir un conductor #8 AWG por un conductor #6 AWG del mismo material, la reducción porcentual de pérdidas térmicas responde a la relación inversa de sus áreas:

$$\Delta P_{\text{pérdidas}} = 1 - \frac{R_{\text{\#6}}}{R_{\text{\#8}}} = 1 - \frac{A_{\text{\#8}}}{A_{\text{\#6}}} = 1 - \frac{8.37\text{ mm}^2}{13.30\text{ mm}^2} = \mathbf{37.1\%}$$

  **Resultado Físico:** Cada metro de acometida o línea secundaria estandarizada en calibre #6 AWG disipa **37.1% menos energía en forma de calor** que un conductor #8 AWG, reduciendo caídas de voltaje en colas de circuito ($\Delta V$) y aliviando la sobretemperatura en bornes y transformadores.

- **Física del Aluminio (#6 AWG) vs. Cobre (#8 AWG):**
  En redes aéreas de baja tensión (redes trenzadas preensambladas y acometidas multiplexadas), el conductor estándar predominante es el aluminio (AAC, AAAC o ACSR con neutro portante).
  - La resistividad del aluminio ($\rho_{\text{Al}} \approx 2.82 \times 10^{-8} \ \Omega\cdot\text{m}$) es 1.64 veces mayor que la del cobre ($\rho_{\text{Cu}} \approx 1.72 \times 10^{-8} \ \Omega\cdot\text{m}$).
  - Sin embargo, un conductor de **aluminio #6 AWG (13.30 mm²)** presenta una resistencia eléctrica de **2.13 ohm/km**, prácticamente idéntica a la de un conductor de **cobre #8 AWG (2.06 ohm/km)**.
  - Además, la densidad del aluminio (2,700 kg/m³) es un tercio de la del cobre (8,960 kg/m³), reduciendo drásticamente las cargas mecánicas sobre postes de hormigón y vanos aéreos, con un costo por metro lineal significativamente más bajo.

- **El Detonante Fiscal: Exención de IVA (0%) y Arancel (0%) para Calibre #6 AWG o Superior:**
  Para forzar que el mercado desplace completamente al conductor #8 AWG sin necesidad de inspecciones policiales:
  1. **Arquitectura Fiscal, Competitiva y de Paridad Financiera Pro-Industria Nacional (v5.2):**
     - **Materias Primas sin Castigo Fiscal (`0% IVA / 0% arancel / 0% ISD` permanente mientras rija el ISD):** Los fabricantes nacionales registrados (**CIIU C2732 homologados INEN**) importan y adquieren alambrón de aluminio (EC 1350/6201), alambrón de cobre ETP, **cobre estañado flexible** y **compuestos XLPE/HDPE reticulables UV (`1,500 V DC`)** con **`0% IVA, 0% arancel y 0% ISD` permanente** (condicionado a homologación INEN vigente, conciliación DAI y cero sanciones SCE), eliminando la trampa de liquidez de IVA y los retrasos de cupos anuales MPCEIP (más **Crédito Tributario Pleno 100% Art. 66 LORTI** para servicios locales y **Carril B VUE 48h** para trefiladoras, **estañadoras, extrusoras de doble capa** y laboratorios, habilitando la fabricación local de cable solar certificado **`UL 4703 / EN 50618`** real sin rebajar estándares de seguridad). El SRI **no pierde IVA neto en cable doméstico**, porque los calibres `#8–#14 AWG` siguen facturándose al **15% IVA íntegro**.
     - **Trato Nacional en IVA y Regla Uniforme `5% ISD` + Arancel Vigente en Todo Cable Terminado Importado:** Se aplica **`0% IVA` permanente universal** (trato nacional OMC/CAN) a cables de aluminio `>= #4 AWG` INEN + bimetálicos, cobre aislado `>= #6 AWG` INEN y cable solar `PV Wire` certificado **UL 4703 o EN 50618 / IEC 62930** (`1,500 V DC` XLPE). Sin embargo, **todos los cables terminados importados (`BT`, `MT`, `PV Wire`, `AT >= 69 kV` y `OPGW`) mantienen su arancel vigente y el `5% ISD`** (impacto `< 0.13%` en el CAPEX total de una planta solar, pues el cable DC es solo `2%–3%` del proyecto, mientras incentiva su fabricación local certificada y elimina todo coladero en subpartidas `8544.60/8544.70` y desdoblamientos COMEX; `0% arancel / 0% ISD` queda reservado únicamente a conectores bimetálicos y a materias primas/maquinaria `CIIU C2732`).
     - **Paridad Financiera Obligatoria CELEC/CNEL y Reforma LOSNCP Anti-Cartel (`<= 99%`, `-1%` bajo vecino):** Queda prohibido a CELEC EP, CNEL EP y distribuidoras otorgar plazos de pago, cartas de crédito o garantías más favorables a proveedores extranjeros que a fabricantes nacionales (**Aceptación Tácita Irrevocable a los 10 días hábiles** en bodega -> pago automático a 30 días desde su subcuenta estanca del Fideicomiso Mercantil Irrevocable, con el BCE como agente pagador). Las compras públicas operan bajo **Acuerdo de Abastecimiento Indexado a LME** (`P_LME + margen conversión subastado`, adjudicación multi-proveedor `70/30`, bonificación abierta `<= 0.06 USD/kg` por logística retornable sin exclusión CAN, **techo competitivo `<= 99%` [al menos `1%` por debajo del precio importado vecino puesto en puerto con ISD]** —trasladando ahorro real a los usuarios— y suspensión automática de `0% ISD` en insumos a empresas sancionadas por colusión por la SCE).
     - **Blindaje OMC/CAN, Anti-Triangulación Perú y Física `IEC 60228` (`20 °C`):** Perfil de Riesgo LME en Ecuapass (Art. 17 Decisión 571 CAN, respetando Métodos 1–6 OMC y *hedging*), **Certificado de Molino (*Mill Test*)** en importaciones CAN (Decisión 416) contra triangulación china vía Callao/Perú, certificado `ISO 17025 / ILAC-MRA` **por LOTE con QR** en VUE (cero demora portuaria) y muestreo ex-post en bodegas/ferreterías corregido obligatoriamente a **`20 °C` (`IEC 60228`)** con muestra triplicada (dirimente SAE) y sanción codificada en **Art. 190 COPCI** solo al importador/planta infractora (nunca a una marca global).

| Cable (Puesto en Bodega GYE — Modelo Python v5.2) | Ecuador (Red 0.16) | Perú + 5% ISD | Colombia + 5% ISD | China 10–15% + 5% ISD | China TLC + 5% ISD | Diagnóstico Realista |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Al Triplex `#4 AWG`** (233 kg/km) | 930.4 USD/km | 951.0 (+2.2%) | 943.2 (+1.4%) | 1,022.6 (+9.9%) | 935.6 (+0.6%) | **Ecuador gana a todos** (CAN y China) |
| **Cu THHN/XHHW `#6 AWG`** (149 kg/km) | 1,503.5 USD/km | 1,527.1 (+1.6%) | 1,553.8 (+3.3%) | 1,815.5 (+20.8%) | 1,661.2 (+10.5%) | **Ecuador gana a todos** (CAN y China) |
| **MT 15 kV XLPE Al `1/0`** (781 kg/km) | 5,256.6 USD/km | 5,017.8 (-4.5%) | 4,998.0 (-4.9%) | 5,177.8 (-1.5%) | 4,717.8 (-10.2%) | Importación competitiva (escala CCV regional) |
| **MT 15 kV XLPE Cu `1/0`** (1,118 kg/km) | 10,415.9 USD/km | 10,213.2 (-1.9%) | 10,316.9 (-1.0%) | 11,197.1 (+7.5%) | 10,202.9 (-2.0%) | Empate técnico con CAN (-1% a -2%) |
  2. Al eliminar el 15% de IVA en `#6 AWG` y liberar de IVA/arancel/ISD las materias primas nacionales (`CIIU C2732`), el precio de venta al público del cable `#6 AWG` disminuye entre un 14% y 18% (manteniendo el arancel vigente y `5% ISD` en todo cable terminado importado), haciendo que adquirir un cable `#6 AWG` sea económicamente competitivo frente a un `#8 AWG` (que sigue gravado con 15% IVA).
  3. Instaladores eléctricos, contratistas y distribuidoras adoptan el #6 AWG como estándar universal por pura conveniencia económica, eliminando de raíz las acometidas subdimensionadas.
  4. **Impacto Económico Agregado:** Ahorro proyectado de **45.00 a 65.00 M USD anuales** en reducción de pérdidas técnicas en baja tensión en CNEL EP y distribuidoras, con mayor estabilidad de voltaje para los electrodomésticos de los usuarios.

---

### 13. MODELO DE SIMULACIÓN TARIFARIA Y ESTUDIOS DE CASO REALES (ANTES VS. DESPUÉS)

A fin de comprobar el comportamiento microeconómico y el impacto financiero real en las planillas de los distintos usuarios de la economía ecuatoriana, se modelan doce (12) casos representativos comparando el régimen subsidiado histórico frente al régimen de la presente Ley:

```
+-------------------------------------------------------------------------------------------------------------------+
|               MATRIZ DE SIMULACIÓN TARIFARIA: IMPACTO EN PLANILLA ANTES VS. DESPUÉS (12 CASOS)                    |
+----------------------------------------+----------------+--------------+---------------+------------+-------------+
| CASO / CATEGORÍA DE USUARIO            | CONSUMO MENSUAL| ANTES (USD)  | DESPUÉS (USD) | VARIACIÓN  | IMPACTO     |
+----------------------------------------+----------------+--------------+---------------+------------+-------------+
| 1. Hogar Vulnerable / Clase Media      | 180 kWh/mes    | 17.10 USD    | 17.10 USD     | +0.0%      | BLINDADO    |
|    (Con pronto pago 2% / débito)       | 180 kWh/mes    | 17.10 USD    | 16.76 USD     | -2.0%      | AHORRO      |
| 2. Hogar Confort / Auto Eléctrico (VE) | 420 kWh/mes    | 44.10 USD    | 55.20 USD     | +25.2%     | REAL        |
|    (Modulando recarga a Horas Valle)   | 420 kWh/mes    | 44.10 USD    | 34.80 USD     | -21.1%     | EFICIENTE   |
| 3. Panadería Artesanal de Barrio       | 750 kWh/mes    | 75.00 USD    | 73.50 USD     | -2.0%      | PROTEGIDO   |
| 4. Molino Harina/Trigo (Consumo Local) | 1,500,000 kWh  | 117,000 USD  | 144,000 USD   | +23.1%     | SECTORIAL   |
|    (70% harina local / 30% exportación)| (1.5 GWh/mes)  | (Plana subv.)| (Desagregada) | (Solo exp.)| EXTERNO     |
| 5. Agroexportadora Camaronera (100%)   | 350,000 kWh    | 28,700 USD   | 39,200 USD    | +36.6%     | COSTO REAL  |
|    (120 hectáreas electrificadas MT)   | (350 MWh/mes)  | (Subvencion.)| (Costo real MT| (Ahorra vs.| EN DIVISAS  |
|                                        |                |              | diésel 23.8k)| diésel)    |             |
| 6. Gran Minería Metálica (Mirador)     | 45,000,000 kWh | 3,150,000 USD| 6,750,000 USD | +114.3%    | RENTA       |
|    (62 MW continuos en 230 kV)         | (45 GWh/mes)   | (7.0 ¢/kWh)  | (15.0 ¢ en AT)| (+43.2M/a)| EXTRACTIVA  |
| 7. Adulto Mayor Vulnerable (1 medidor) | 48 kWh/mes     | 2.28 USD     | 2.28 USD      | +0.0%      | VITAL       |
| 8. Mansión con Fraude 3ra Edad         | 450 kWh/mes    | 21.38 USD    | 58.38 USD     | +173.1%    | FIN AL      |
|    (Sauna, piscina, aire acondicionado)| (450 kWh/mes)  | (Fraude LOPAM| (Fin de trampa| (+37/mes) | FRAUDE      |
| 9. Agua Potable y Saneamiento (GAD)    | 450,000 kWh    | 36,900 USD   | 35,100 USD    | -4.9%      | PRIORITARIO |
|    (Bombeo cantonal y cloración MT)    | (450 MWh/mes)  | (8.2 ¢/kWh)  | (7.8 ¢ hidro) | (Débito)   | CERO MORA   |
| 10. Junta Riego Campesino Comunitario  | 25,000 kWh     | 1,950 USD    | 1,875 USD     | -3.8%      | SOBERANÍA   |
|    (Bombeo comunal hortalizas/papas)   | (25 MWh/mes)   | (7.8 ¢/kWh)  | (7.5 ¢ hidro) | (Campesino)| POPULAR     |
| 11. Farmacéutica Nacional de Genéricos | 120,000 kWh    | 9,600 USD     | 9,360 USD     | -2.5%      | SALUD       |
|    (Sueros parenterales y CNMB)        | (120 MWh/mes)  | (8.0 ¢/kWh)  | (7.8 ¢ hidro) | (Básico)   | PROTEGIDA   |
| 12. Cemento / Siderurgia No Protegida  | 8,000,000 kWh  | 600,000 USD   | 1,160,000 USD  | +93.3%     | TRANSICIÓN  |
|    (Planta cementera horno clinker MT) | (8 GWh/mes)    | (7.5 ¢/kWh)  | (14.5 ¢ en AT) | (12 meses) | COBERTURA   |
+----------------------------------------+----------------+--------------+---------------+------------+-------------+
```

#### Análisis Detallado de los Estudios de Caso:

1. **Caso 1: Hogar Familiar Típico (180 kWh/mes):**
   - *Comportamiento:* Permanece bajo el techo de 200 kWh/mes base (250 kWh con inducción). Se liquida al piso auditado (`0.107 USD/kWh` = `19.26 USD/mes`, incluyendo reposición + pérdidas en cascada + 10% operativo). Con Pronto Pago (2%) y Comercialización Optimizada AMI (`-0.51 USD/mes`), el impacto neto frente a la tarifa histórica es mínimo (`~18.37 USD/mes`).

2. **Caso 2: Hogar con Movilidad Eléctrica o Confort Intensivo (420 kWh/mes):**
   - *Física del Consumo:* 180 kWh base del hogar + 240 kWh por 4 recargas completas de un vehículo eléctrico con batería de 60 kWh.
   - *Liquidación sin Modulación:* Los primeros 250 kWh (con inducción) pagan `0.107 USD/kWh` (`26.75 USD`) y los 170 kWh excedentes pagan tarifa real plena a `0.185 USD/kWh` (`31.45 USD`), totalizando **`58.20 USD/mes`**. El usuario asume el costo real de su movilidad.
   - *Efecto Eficiente con TOU (con medidor AMI):* Si programa el cargador para operar de madrugada en Horas Valle (23:00 a 06:00 a `0.065 USD/kWh`, costo marginal de red ociosa), el excedente vehicular cuesta solo `11.05 USD`, logrando una planilla final de **`37.80 USD/mes`**, ahorrando `6.30 USD` frente a la tarifa histórica mientras ayuda a estabilizar la red nacional.

3. **Caso 3: Panadería Artesanal Popular (750 kWh/mes):**
   - *Comportamiento:* Amparada bajo el Bloque de Soberanía Alimentaria Nivel 2 (hasta 800 kWh/mes) para cubrir amasadoras industriales de 4 HP y cuartos de fermentación al piso auditado (`80.25 USD/mes`; `78.65 USD/mes` con pronto pago), blindando el pan popular.

4. **Caso 4: Gran Molino de Trigo y Harina Nacional (1.5 GWh/mes con Cruce SRI-SENAE):**
   - *Mecanismo:* La empresa destina el 70% a abastecer panaderías locales y exporta el 30% a mercados andinos.
   - *Desagregación:* 1,050,000 kWh se liquidan a tarifa base hidroeléctrica eficiente en media tensión (0.075 USD/kWh = 78,750 USD). La cuota exportada de 450,000 kWh (verificada con DAE del SENAE) se liquida a tarifa plena a costo real con TOU (0.145 USD/kWh = 65,250 USD).
   - *Resultado:* Factura total de 144,000 USD/mes (+23.1%). El incremento recae exclusivamente en la fracción exportada en dólares; el quintal de harina para el mercado interno mantiene su estructura de costo intacta.

5. **Caso 5: Gran Agroexportadora Camaronera (350 MWh/mes - 100% Exportación):**
   - *Comportamiento:* Finca de 120 ha con aireadores y bombeo trifásico continuo. Factura al 100% en costo real pleno de media tensión (0.112 USD/kWh = 39,200 USD/mes).
   - *Ventaja Competitiva:* Aunque la tarifa eléctrica sube frente a los 8.2 ¢USD/kWh subsidiados anteriores, el productor sigue ahorrando **23,800 USD/mes** frente a operar con motores diésel a precio internacional, mientras el Estado erradica el contrabando de combustible.

6. **Caso 6: Megaminería Metálica a Cielo Abierto (Mirador - 45 GWh/mes):**
   - *Comportamiento:* Demanda 62 MW continuos en 230 kV. Al facturarse al costo real pleno de alta tensión con recargo de estiaje (promedio 0.150 USD/kWh), su factura mensual pasa de 3.15 a 6.75 M USD/mes.
   - *Impacto Fiscal:* El Fisco recupera más de **43.2 M USD anuales** de una sola operación minera transnacional, incentivándola a construir sus propios parques solares y sistemas de baterías BESS en sitio.

7. **Caso 7: Adulto Mayor Vulnerable (48 kWh/mes):**
   - *Comportamiento:* Mantiene su 50% de descuento vital íntegro en su único medidor residencial registrado ante el Registro Civil, pagando 2.28 USD/mes.

8. **Caso 8: Residencia de Alto Consumo con Uso Indebido de 3era Edad (450 kWh/mes):**
   - *Comportamiento:* Residencia de alto estrato con sauna, piscina y climatización.
   - *Liquidación:* 0-50 kWh a descuento vital (2.38 USD); 51-250 kWh a tarifa ordinaria (19.00 USD); 251-450 kWh a costo real pleno (37.00 USD). Factura final: 58.38 USD/mes (+173.1% de incremento), eliminando el abuso histórico de la Ley del Anciano.

9. **Caso 9: Planta Cantonal de Agua Potable y Saneamiento Municipal (450 MWh/mes):**
   - *Comportamiento:* Sistema de captación y bombeo electromecánico de agua potable cantonal.
   - *Liquidación:* Despacho con hidroelectricidad base eficiente en media tensión a 0.078 USD/kWh (35,100 USD/mes frente a los 36,900 USD anteriores).
   - *Condición Sine Qua Non de Sostenibilidad:* Se prohíbe la acumulación de mora. Al vencerse 60 días sin pago, el Ministerio de Finanzas y el Banco Central del Ecuador ejecutan el **débito automático sobre las alícuotas constitucionales del GAD**, garantizando que la empresa eléctrica cobre el 100% sin deudas incobrables.
   - *Modulación de Carga:* El GAD llena sus reservorios en horas valle nocturnas (23:00 a 06:00), descongestionando el sistema en horas pico.

10. **Caso 10: Junta de Riego Comunitario Campesino (25 MWh/mes):**
    - *Comportamiento:* Estación de bombeo comunitario de 35 HP operada por una asociación de pequeños agricultores registrada en MAATE para irrigación de papas, hortalizas y legumbres.
    - *Liquidación:* Tarifa base hidroeléctrica eficiente a 0.075 USD/kWh (1,875 USD/mes frente a 1,950 USD anteriores).
    - *Impacto Social:* Cero shock inflacionario en la producción agrícola campesina de la canasta básica familiar, neutralizando focos de descontento rural e indígena.

11. **Caso 11: Industria Farmacéutica Nacional de Genéricos y Sueros Básicos (120 MWh/mes):**
    - *Comportamiento:* Laboratorio nacional con autoclave, reactores y sistemas de purificación de agua para medicamentos genéricos del Cuadro Nacional de Medicamentos Básicos (CNMB).
    - *Liquidación:* Tarifa base eficiente en media tensión a 0.078 USD/kWh (9,360 USD/mes frente a 9,600 USD previos).
    - *Impacto Social:* Protege el costo de fabricación de sueros parenterales y analgésicos genéricos para los hospitales públicos y farmacias comunitarias.

12. **Caso 12: Gran Industria Pesada No Protegida / Cemento y Siderurgia (8 GWh/mes):**
    - *Comportamiento:* Planta cementera con hornos de clinker y trituradoras de alto consumo en 138 kV.
    - *Liquidación:* Pasa de una tarifa artificialmente deprimida de 0.075 USD/kWh a la tarifa a costo real pleno en alta tensión de 0.145 USD/kWh (de 600,000 USD a 1,160,000 USD/mes).
    - *Mecanismo de Absorción Anti-Inflacionario:* Se le aplica el cronograma de transición de 12 meses (33% en trimestre 1, 66% en trimestre 2 y 100% a partir del mes 7), respaldado con créditos verdes CFN/FOGAPE a tasa verde de mercado (8.5%–9.5%, con gestión activa de fondos internacionales verdes <= 5% financiados por terceros) para montar parques solares en terrenos propios y almacenamiento BESS. Dado el carácter oligopólico de alto margen de las cementeras multinacionales, absorben el costo sin interrumpir operaciones.

---

### 14. CONCLUSIONES TÉCNICAS Y BENEFICIOS PARA EL ECUADOR

1. **Equidad Social Genuina y Ampliada:** Se garantiza a las familias ecuatorianas la energía más barata del país hasta 200 kWh/mes base (250 kWh/mes con inducción acreditada), a los alimentos populares (hasta 500 kWh en tiendas y 800 kWh en panaderías artesanales), a la agroindustria de alimentos internos (~85 GWh/mes a 0.075 USD/kWh), a los adultos mayores y personas con discapacidad (50% marginal hasta 100 kWh/mes con filtro `<= 2.5 SBU` en 1 solo medidor nacional), a los hospitales públicos de la RPIS y a las escuelas y colegios fiscales, con un piso tarifario legal que protege las finanzas de las distribuidoras bajo el **Principio de Cero Gratuidades**. Además, se ordenan los **Bloques Prioritarios 2, 3 y 4** (educación/universidades privadas con solar `>= 30%` en Prioridad 2 vs sin solar en Prioridad 3, salud complementaria, centros MIES, talleres `<= 1,000 kWh`, Bomberos/Policía y Transporte Público con BESS obligatorio en Prioridad 4).
2. **Responsabilidad Fiscal y Finanzas Sanas:** Al cobrar tarifa a costo real pleno a la gran industria, agroexportación, minería y consumos residenciales excedentes, erradicar los subsidios al combustible térmico en Petroecuador y activar los mecanismos anti-fraude, el Estado recupera entre **2,605 y 3,575 millones de USD anuales** (2.7% a 3.4% del PIB), saneando de raíz el déficit fiscal nacional sin recurrir a endeudamiento externo.
3. **Erradicación de Subsidios Cruzados y Justicia Productiva:** Se prohíben las sobretasas artificiales a la industria; cada segmento responde a su costo real de servicio (*Cost-of-Service*), demostrándose que los bloques protegidos se autofinancian con la hidroelectricidad amortizada del Estado sin gravar al sector productivo.
4. **Descarbonización Insular Acelerada en Galápagos (v4.0 Blindada):** Bajo el amparo de los Arts. 135, 258, 298 y 396 de la CRE y la LOREG, cobrar el Costo Marginal Térmico Paramétrico Real (referencia base 0.380 USD/kWh, indexado trimestralmente a WTI + flete marítimo) al turismo y consumos excedentes, mientras ELECGALÁPAGOS despliega BESS Grid-Forming centralizados y Solar Comunitario (vía BDE + multilaterales), permite que el sector privado instale fotovoltaica inteligente IEEE 1547 (~1,250 USD/kW) con flujo de caja neto positivo desde el Mes 1 bajo sinceramiento de préstamos a tasa verde de mercado (8.5%–9.5% CFN + FOGAPE; Payback Crudo ~5.5 años y Acelerado ~3.0–3.5 años; con gestión opcional de fondeo concesional externo de banca ecologista/multilateral hacia ~5% financiado por terceros), logrando la transición limpia sin subsidios estatales ecuatorianos de tasa ni combustibles fósiles.
5. **Modernización Tecnológica Universal y No Gratuita:** El esquema de medidores inteligentes voluntarios (`<= 200 kWh`), amortizados en recambios y con depósito 100% costo reembolsable en nuevos suministros (~1.80 USD/mes) asegura la universalización de la medición formal, erradica tomas clandestinas y permite tarifas horarias sin desfinanciar a las empresas distribuidoras.
6. **Ganancias Mínimas y Solución Estructural Continua:** La inclusión del margen regulado del 10% y el rubro de resiliencia de hasta 1 centavo/kWh (0.01 USD/kWh) canalizado al FERRE genera entre 190 y 280 millones anuales en liquidez para mantenimiento de plantas y baterías BESS, acabando definitivamente con los apagones.

---

### 15. AUDITORÍA FORENSE DE SUFICIENCIA: ¿EL PLAN ES LO SUFICIENTEMENTE BUENO PARA QUITAR COMPLETAMENTE LOS SUBSIDIOS ELÉCTRICOS?

En observancia estricta del **Mandamiento 1 (No Complacencia)** y **Mandamiento 2 (Cero Positivismo Naive)** de `AGENTS.md`, esta sección somete la reforma a una auditoría crítica de suficiencia: ¿Es este diseño regulatorio, cuantitativo y legislativo verdaderamente capaz de remover el 100% de los subsidios eléctricos del Ecuador sin dejar deudas en las empresas públicas ni colapsar el sistema?

#### 15.1. Factores de Solidez que Garantizan la Extinción Total de los Subsidios

El plan es técnica y financieramente suficiente para erradicar los subsidios al 100% debido a cinco pilares de física y contabilidad inalterables:
1. **Suficiencia Física Demostrada:** La demanda de los sectores protegidos (879.5 GWh/mes) está 100% respaldada por la oferta hidroeléctrica de bajo costo incluso en el peor mes histórico de estiaje (1,150 GWh/mes = 130.8% de cobertura). El Estado no requiere quemar un solo galón de combustible para suministrar energía a hogares vulnerables, red alimentaria, agua potable, riego campesino, escuelas y hospitales.
2. **Autosuficiencia Financiera sin Subsidios Cruzados ni Márgenes Fantasma:** Con un piso tarifario auditado de **`0.107 USD/kWh`** (`0.111 USD/kWh` si incluye respaldo pico BESS; con Comercialización fija y Alumbrado Público SAPG facturados aparte en planilla), el bloque protegido residencial cubre el 100% de su costo real en medidor (`$0.0972 USD/kWh`, incluyendo reposición hidroeléctrica, pérdidas en cascada y servicios auxiliares) y asegura un **margen operativo real mínimo del 10%**.
3. **Corte Total a la Transferencia Gratuita de Combustibles:** Petroecuador deja de entregar diésel, fuel oil y gas a precios deprimidos. Las generadoras térmicas pagan paridad internacional WTI, trasladando su costo al Factor de Contingencia ($FCC$) pagado por los consumidores no protegidos.
4. **Captura Asimétrica de Energía y Peajes (Regla del 70/30):** Al reconocer el 70% de la energía solar inyectada por industrias y retener el 30% para pérdidas técnicas, peaje del SNT y margen para el FERRE, el Estado convierte la autogeneración privada en un activo neto de liquidez y energía limpia para la red pública.
5. **Régimen Coercitivo Contra la Deuda Pública:** Se erradica la acumulación de deudas incobrables de municipios y ministerios mediante el esquema de 4 vías (retención de tasas de aseo en planilla, corte remoto a oficinas burocráticas y débito automático en MEF/BCE con destitución).

#### 15.2. Los Cuatro (4) Cuellos de Botella y Riesgos Críticos de Ejecución

Para que el plan no fracase en la práctica, deben neutralizarse con disciplina férrea los siguientes cuatro riesgos operacionales:

1. **Riesgo 1: Capacidad de Aceptación de la Red (*Hosting Capacity*) ante Inyección Solar Masiva:**
   - *El Problema:* Si 2,000 industrias y comercios instalan simultáneamente 1,500 MW solares e inyectan al mediodía en alimentadores de media tensión no repotenciados, se producirán flujos inversos de potencia, variaciones de frecuencia y disparos de protecciones por sobretensión.
   - *La Salvaguarda Obligatoria:* Exigir por norma técnica del CENACE que todo inversor industrial sea de tipo *Smart Inverter Grid-Forming* (con capacidad de control de potencia reactiva Volt-VAr y Volt-Watt) y telemetría AMI obligatoria con desconexión remota preventiva ante contingencias.
2. **Riesgo 2: Resistencia Política y Presión de Lobbies Industriales:**
   - *El Problema:* Durante los 12 meses de transición escalonada, las cámaras de la producción y conglomerados oligopólicos (cementeras, siderurgia) intentarán presionar a la Asamblea Nacional y al Ejecutivo para postergar la eliminación del subsidio o exigir tarifas preferenciales de excepción.
   - *La Salvaguarda Obligatoria:* Mantener la regla general universal sin excepciones corporativas. Dado que las empresas tienen acceso a créditos verdes CFN/FOGAPE a tasa verde de mercado (8.5%–9.5%, con búsqueda activa de fondos internacionales verdes <= 5% financiados por terceros) y que la autogeneración solar tiene una TIR superior al 25%, el Estado no cederá pliegos de privilegio.
3. **Riesgo 3: El Déficit de Potencia en Hora Pico Nocturna (18:00 a 22:00) si las Industrias Solo Montan Paneles sin Baterías:**
   - *El Problema:* Los paneles solares no generan de noche. Si las industrias generan energía diurna pero no instalan baterías BESS, a las 19:00 horas demandarán 5,000 MW de la red, obligando al sistema a encender termoeléctricas fósiles caras en época de sequía.
   - *La Salvaguarda Obligatoria:* Aplicar con rigor la tarifa horaria Time-of-Use en Horas Pico (0.26 USD/kWh) y premiar la descarga de baterías BESS en horas pico al **100% de la tarifa marginal nocturna (Peak Injection)**. Esto convierte el almacenamiento en una inversión de altísimo retorno económico para la industria privada.
4. **Riesgo 4: Judicialización Constitucional por parte de Gobiernos Locales (GADs):**
   - *El Problema:* Alcaldes que acumulan deudas de agua potable podrían presentar acciones de protección ante jueces cantonales contra los débitos automáticos del Banco Central del Ecuador.
   - *La Salvaguarda Obligatoria:* La retención forzosa de la **Tasa de Recolección de Basura / Aseo de Calles** en la propia planilla de luz es una compensación directa de caja que la distribuidora ejecuta de oficio antes de transferir saldos al municipio. Esto es jurídicamente inatacable y garantiza el cobro inmediato sin esperar sentencias judiciales.

#### 15.3. Veredicto Final de Viabilidad

El plan es **completamente suficiente, robusto y definitivo** para erradicar el 100% de los subsidios eléctricos directos e indirectos del Ecuador, garantizar que las empresas eléctricas distribuidoras y CELEC EP no acumulen deudas, recapitalizar el sistema con el fondo FERRE y transformar al país de una economía de apagones a un polo de inversión solar descentralizada con almacenamiento BESS.

---

### 16. RÉGIMEN TRIBUTARIO-FINANCIERO `M3 (REIEE v2)`: COMPARATIVA OCDE, DOBLE CARRIL Y DOBLE PAYBACK

Con base en la evidencia de las Cuentas Nacionales 2024 del BCE (**`1,916 M USD`** de pérdida directa por apagones, equivalente a `1.4%` del PIB = `158.3x` la caja muerta de una megahidro de `500 MW`), la Medida **M3** integra el **Régimen Especial de Infraestructura Eléctrica Estratégica (`REIEE v2`)** ([m3_tributacion_y_financiamiento/SUMMARY.md](./m3_tributacion_y_financiamiento/SUMMARY.md)), cerrado al **`Sub-RUC` eléctrico (`Art. 136 CRE`)** bajo **Doble Carril** (`Carril 1 BOOT` reversible gratuito al Estado vs. `Carril 2 BOO` privado perpetuo):

1. **Eliminación de Caja Muerta Preoperativa (`REIDI` + Parásitos):** Extiende `0% IVA` a materiales civiles y servicios EPC (`LORTI 55/56`), suprime `FODINFA (0.5%)`, `1.5 por mil` municipal, Patente, `SCVS 1‰` (`0 USD` BOOT / tope `5,000 USD/a` BOO), `MAATE 1‰` (`0 USD` BOOT / `<= 10 SBU` BOO) y permisos urbanísticos (`Art. 261.11 CRE`). Recorta **`3.12 M USD`** (Solar `100 MW`), **`6.88 M USD`** (CCGN `200 MW`), **`21.95 M USD`** (Hidro `150 MW`) y **`77.35 M USD`** (Megahidro `500 MW`) en caja muerta antes de operar, generando un ahorro integral adicional de **`0.0030–0.0104 USD/kWh`** (`0.025–0.050 USD/kWh` acumulado con `v5.2 + M0 + M1`).
2. **Consolidación OCDE (`IR Único 15.0%` + `Art. 298 CRE`):** Preserva el **`3%`** laboral (`Art. 328 CRE`) y consolida el aporte territorial y fiscal en un **`IR Único Eléctrico del 15.0%`** (`NIC 12`, *Covered Tax Art. 4.2.1(a)* GloBE, `0%` a dividendos y deuda `>= 5a`), preasignado **`82.5%` a GADs en 30 días** (`45%` prefectura, `35%` cantón, `20%` parroquias) y **`17.5%` al PGE** (exento en Carril 1 no-GloBE), con depreciación acelerada `1x` (`20%/a`, tope **`75%`/a** en Carril 2, `Art. 4.4.5(a)-(b)` GloBE). La carga total multinacional cae de **`50.07%` actual** (`54.24%` Colombia, `37.04%` Perú, `36.0%` Chile, `35.98%` Brasil) a **`17.55%` (Carril 1) / `17.60%` (Carril 2)** con `ETR GloBE = 15.00%` exacto (`0 USD` fuga extranjera).
3. **Piso Predial Más Barato de América (`0.25‰`) y Multiplicador Municipal:** En Carril 2, rige el piso `COOTAD` (`0.25‰ = 0.025%`) sobre suelo comparable + edificios administrativos (`0%` obra, techo `15–20 USD/MW-a`, *Hold-Harmless* `Art. 270 CRE`, catastro general `Art. 264.9 CRE` intacto, sin moratoria de 15–20 años). Las rentas locales suben **`662x–3,082x`** desde el Año 1 (`1.30 M USD/año` iniciales y `119.5 M USD` en 30 años en hidro `150 MW`, más `25.3 M USD` al PGE).
4. **Doble Métrica de Payback (Hidro `150 MW`, `300 M USD`, PPA `0.065 USD/kWh`):** *Payback Crudo actual (`345.2 M USD` por caja muerta + `43.90%` carga):* **`11.15–12.06 años`** (no bancable) -> *Payback Acelerado `REIEE v2`:* **`7.39 años` (`Carril 2 BOO`)** / **`7.13 años` (`Carril 1 BOOT`)**, sin subsidios estatales.
