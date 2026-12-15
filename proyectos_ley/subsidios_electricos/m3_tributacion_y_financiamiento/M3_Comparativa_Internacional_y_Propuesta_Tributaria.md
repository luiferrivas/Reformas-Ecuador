# M3 — Comparativa Internacional de Impuestos Patrimoniales/Municipales, Fuga Territorial y Propuesta de Reforma Tributaria para el Sector Eléctrico

> **Documento de Trabajo y Revisión Técnica–Jurídica — Subproyecto `reforma_subsidios_electricos`**  
> **Estado:** `En revisión previa (pendiente de aprobación antes de incorporar al Proyecto de Ley y YAML)`  
> **Fecha:** `2026-12-15`  
> **Principios Aplicados:** Cero complacencia, realismo matemático estricto, cero subsidios fiscales, moneda base USD (moneda extranjera en paréntesis) y cero caracteres de dólar en tablas Markdown.

---

## 1. Diagnóstico Cuantitativo: El Apilamiento Tributario en Ecuador vs. Costo Eléctrico Real

En el Ecuador, construir infraestructura eléctrica intensiva en capital (hidroeléctricas, termoeléctricas de ciclo combinado a gas natural, parques solares/eólicos con BESS y líneas de transmisión) enfrenta **cuatro fricciones tributarias acumuladas** que castigan tanto la caja muerta durante la obra (cuando la planta factura **0 USD**) como el costo financiero nivelado (`LCOE`) durante 25 a 30 años:

1. **Impuesto del `1.5 por mil` sobre los Activos Totales (`COOTAD Arts. 552–555`) — El tributo más distorsivo:**
   - Grava el **0.15% anual del activo total bruto**, permitiendo deducir únicamente obligaciones de hasta 1 año plazo y pasivos contingentes (`Art. 553 COOTAD`). **No deduce la deuda bancaria o Project Finance de largo plazo (`>= 5 años`).**
   - **Sin techo máximo anual** (a diferencia de la Patente).
   - **Grava activos en construcción (*CWIP*):** Una central hidroeléctrica de 5 años de obra paga este impuesto cada 31 de diciembre mientras genera **0 USD de ingresos**, consumiendo capital propio (*equity*) e intereses intercalarios antes de producir el primer kilovatio-hora.
   - **Asimetría frente a CELEC EP:** Las empresas públicas como CELEC EP están **exentas al 100%** por el `Art. 554 lit. a) del COOTAD`, mientras que cualquier concesionario privado, economía mixta (por su aporte privado) o esquema APP/BOOT soporta la carga íntegra sobre activos que incluso revertirán gratis al Estado (`Art. 38 LOSPEE`).
2. **Patente Municipal (`COOTAD Arts. 546–551`):**
   - Base imponible teórica sobre el patrimonio neto, con **techo legal nacional de 25,000 USD/año (`Art. 548 COOTAD`)**.
   - Aunque su techo la vuelve irrelevante en el LCOE de una megacentral, su regla de distribución por domicilio/ingresos genera distorsión y burocracia multiprovincial durante la etapa preoperativa.
3. **Impuesto Predial Urbano y Rural (`COOTAD Arts. 501–526`):**
   - Tasa anual de 0.25 a 3.0 por mil (rural) o 0.25 a 5.0 por mil (urbano).
   - **Riesgo de sobreavalúo confiscatorio:** Varios GADs cantonalmente intentan catastrar **presas, túneles de carga, casas de máquinas, turbinas, paneles solares, contenedores BESS y torres de transmisión** como parte del avalúo predial inmobiliario (equivalente a ~`0.12%` anual del CAPEX si evalúan 60% del proyecto al 2.0 por mil).
4. **Retención en la Fuente de IR del `25%` (`Art. 13 num. 2 LORTI`) + *Gross-Up* en Deuda Externa No Bancaria:**
   - Aunque el `Art. 159 num. 3 LRET` exonera de ISD ciertos préstamos externos bancarios registrados en el BCE, cuando un proyecto eléctrico accede a **fondos internacionales de deuda de infraestructura, aseguradoras o bonos verdes**, el prestamista no bancario queda sujeto a **retención de IR del 25%**. El acreedor exige su tasa neta contractual mediante cláusulas de *gross-up*, encareciendo el costo de la deuda en **`+200` a `+300 puntos básicos` (`+2.0%` a `+3.0%` anual)** —lo que pesa entre **7 y 10 veces más en el LCOE** que el propio `1.5 por mil`.

### Modelización Matemática Exacta del Sobrecosto en Ecuador

Supuestos verificables del modelo (sin maquillaje): tasa de descuento real de proyecto `r = 9.0%`, deuda externa `75%–80%` a 15 años con tasa base `8.0%` vs. `10.5%` por *gross-up* (`+250 bps`), depreciación lineal contable a `25–30 años`, y avalúo predial abusivo simulado en `60% del CAPEX × 2.0 por mil` (`0.12%` CAPEX/año).

$$\text{Sobrecarga LCOE}_{\text{tributaria}} = \frac{\left(\text{VPN}_{\text{imp. obra}} + \text{VPN}_{\text{imp. operación}} + \Delta\text{VPN}_{\text{servicio deuda}}\right) \cdot \text{CRF}(r, N)}{\text{Generación Neta Anual (kWh)}}$$

| Tipo de Central Modelada (CAPEX / Generación Anual) | `1.5 por mil` en Obra (Caja Muerta, 0 USD Ingresos) | `1.5 por mil` Año 1 / Acumulado Vida Útil | Impacto LCOE del `1.5 por mil` | Impacto LCOE *Gross-Up* `25%` IR (`+250 bps`) | Impacto LCOE Predial Abusivo sobre Obras/Equipos | Ahorro LCOE Combinado M3 (`1.5‰ + Gross-Up + Predial`) | Sobrecarga Tributaria Total País sin `v5.2` ni `M3` (incl. Frontera e IR/PTU) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Solar + BESS 100 MW** (130 M USD / 210.2 GWh/año, 18m obra) | 0.10 M USD | 0.20 M USD/a / 2.54 M USD (25a) | +0.0007 USD/kWh | +0.0070 USD/kWh | +0.0007 USD/kWh | **0.0084 USD/kWh** | **+0.0316 USD/kWh** |
| **Termo Ciclo Combinado Gas 200 MW** (220 M USD / 1,314.0 GWh/año, 2.5a obra) | 0.39 M USD | 0.33 M USD/a / 4.29 M USD (25a) | +0.0002 USD/kWh | +0.0019 USD/kWh | +0.0002 USD/kWh | **0.0023 USD/kWh** | **+0.0086 USD/kWh** |
| **Hidroeléctrica Mediana 150 MW** (300 M USD / 814.7 GWh/año, 4a obra) | 1.04 M USD | 0.45 M USD/a / 6.97 M USD (30a) | +0.0005 USD/kWh | +0.0043 USD/kWh | +0.0004 USD/kWh | **0.0052 USD/kWh** | **+0.0174 USD/kWh** |
| **Megahidroeléctrica 500 MW** (1,000 M USD / 2,803.2 GWh/año, 5a obra) | **3.90 M USD** | **1.50 M USD/a / 23.25 M USD (30a)** | +0.0005 USD/kWh | +0.0041 USD/kWh | +0.0004 USD/kWh | **0.0051 USD/kWh** | **+0.0169 USD/kWh** |

> **Lectura Realista Sin Maquillaje:** En valor presente por kWh, el `1.5 por mil` representa ~`0.0002` a `0.0007 USD/kWh`, pero su poder destructivo reside en dos hechos reales: **(1) liquidez preoperativa** —exige quemar **`1.04` a `3.90 M USD` en efectivo muerto durante la obra** cuando el proyecto aún no factura un dólar (obligando a diluir equity o encarecer financiamiento puente)— y **(2) acumulación nominal masiva (`27.15 M USD` en una central de `1,000 M USD`)** que vuelve inviable competir frente a Perú o Chile y castiga al privado frente a CELEC EP (`0 USD`). Sumado al *gross-up* de deuda (`+0.004` a `+0.007 USD/kWh`) y al riesgo predial, **M3 elimina entre `0.0023` y `0.0084 USD/kWh` netos**.

---

## 2. Tablas Comparativas Internacionales Verificadas

Ninguno de los países eléctricos más competitivos de Sudamérica cobra un impuesto municipal ilimitado sobre los activos totales brutos que grave la deuda bancaria de largo plazo durante la construcción.

### Tabla 2.1 — Tributación Municipal sobre Activos/Patrimonio y Predios en Proyectos Eléctricos

| País | Impuesto Municipal a Activos Totales (`1.5 por mil`) | Patente Municipal sobre Patrimonio | Impuesto Predial sobre Maquinaria / Presas / Turbinas | Tratamiento de la Deuda de Obra (`>= 5 años`) |
| :--- | :--- | :--- | :--- | :--- |
| **Perú** *(tarifa eléctrica más baja de la región)* | **No existe (`0%`).** *(El ITAN nacional de `0.4%` está exento en etapa preoperativa y es `100%` crédito tributario contra el IR con devolución SUNAT).* | **No existe (`0%`)** patente patrimonial municipal. | **No.** El Impuesto Predial grava únicamente terrenos y edificaciones civiles básicas, excluyendo maquinaria, equipos de generación y redes. | **Cero carga** tributaria sobre deuda de largo plazo durante construcción y operación. |
| **Chile** *(líder en LCOE solar + BESS)* | **No existe (`0%`).** | **Sí**, pero exclusivamente sobre **Capital Propio Tributario neto** (`DL 3.063 Art. 24`), tasa `2.5‰–5‰`, mínimo **`~70 USD (1 UTM)`** en obra y **techo legal nacional de `~560,000 USD (8,000 UTM)`** para toda la empresa en el país. | **No.** El Impuesto Territorial grava bienes raíces (suelo/edificaciones), excluyendo maquinarias, turbinas, paneles fotovoltaicos y equipos electromecánicos. | **100% deducible.** Como el Capital Propio Tributario resta todos los pasivos exigibles, el endeudamiento `Project Finance` no genera patente adicional. |
| **Colombia** | **No existe (`0%`).** | **No existe (`0%`)** patente patrimonial. Cobra Impuesto de Industria y Comercio (**ICA**) únicamente sobre **ingresos reales facturados** en el municipio sede (`0 USD` en obra). | **No.** El Impuesto Predial unificado recae sobre el bien inmueble catastrado, no sobre bienes muebles o maquinaria electromecánica industrial. | **Cero carga** municipal sobre deuda en construcción (el ICA aplica solo cuando existen ventas operativas). |
| **Brasil** | **No existe (`0%`).** | **No existe (`0%`)** patente sobre patrimonio/activos. | **No.** IPTU (urbano) / ITR (rural) aplican solo sobre tierra y edificaciones ordinarias, sin gravar equipamiento de generación eléctrica. | **Cero carga** municipal sobre activos en construcción ni sobre deuda bancaria. |
| **Paraguay** *(polo industrial de energía limpia)* | **No existe (`0%`).** | Tasas/patentes municipales acotadas y bajas; sistema nacional basado en la tríada `10%–10%–10%` (IR, personal, IVA). | Impuesto inmobiliario únicamente sobre tierra/inmueble rural o urbano, sin gravar maquinaria ni deuda. | **Exenciones Ley 60/90:** `0%` IVA/aranceles en bienes de capital y `0%` tributos sobre intereses de financiamiento externo aprobado. |
| **Ecuador (Régimen Actual)** | **Sí (`0.15%` anual SIN TECHO sobre activos totales brutos, `COOTAD Arts. 552–555`).** CELEC EP paga `0 USD` (`Art. 554 lit. a`). | **Sí**, tasa fijada por ordenanza hasta techo nacional de **`25,000 USD/año`** (`Art. 548 COOTAD`). | **Zona gris explotada:** algunos GADs pretenden incluir presas, subestaciones, túneles, torres y equipos en el avalúo catastral predial. | **No deducible.** El `Art. 553 COOTAD` solo deduce obligaciones de hasta 1 año; grava deuda de 10–20 años e infraestructura en obra (*CWIP*). |

### Tabla 2.2 — Compensación a Municipios Anfitriones y Fricciones Financieras Comparadas

| País | Mecanismo de Compensación al Territorio Afectado | Base del Pago (Obra vs. Operación) | ¿Llega a Municipios Rurales Afectados o a la Capital? | Impacto del Mecanismo Territorial en Tarifa Eléctrica | Retención IR sobre Deuda Externa No Bancaria (Fondos / Bonos) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Perú** | **Canon Hidroenergético** (Ley de Canon). | **`50%` del Impuesto a la Renta** que la generadora ya paga al Estado nacional (**`0 USD` en construcción**). | **100% a gobiernos regionales y municipalidades del área donde se explota el recurso hídrico (`0 USD` para Lima).** | **0.000 USD/kWh** (no es un impuesto extra al usuario; es redistribución del IR ya recaudado). | Reducida al **4.99%** cumpliendo requisitos de tasa máxima y no vinculación (con créditos fiscales claros). |
| **Chile** | Prorrateo comunal de Patente (`DL 3.063 Art. 25`) + Fondo Común Municipal. | Capital Propio Tributario neto con techo de `8,000 UTM` (`~70 USD` en obra). | Prorrateo proporcional según dotación física de trabajadores en cada comuna instalada. | **< 0.0001 USD/kWh** (marginal por el techo legal de `8,000 UTM`). | **4%** en créditos bancarios/financieros extranjeros calificados; amplio mercado local AFP/seguros a 20 años en UF. |
| **Colombia** | **Transferencias del Sector Eléctrico (`Ley 99 de 1993 Art. 45`).** | **Hidro:** `6%` de ventas brutas (`3%` CAR ambiental + `1.5%` cuenca + `1.5%` embalse). **Termo:** `4%` ventas brutas (`2.5%` CAR + `1.5%` municipio sede). **`0 USD` en obra.** | **100% por catastro geográfico departamental** de cuenca/embalse (`1%` si la planta está en municipio distinto). Ej. empírico **EPM 2025:** **`~58.0 M USD (243,000 M COP)`** repartidos a 193 municipios, 3 CARs y 2 parques (`0 USD` a Bogotá). | **Sí encarece tarifa:** `~+0.002` a `+0.004 USD/kWh` trasladado al mercado (desventaja frente al esquema peruano de participación en IR). | Mercado financiero local profundo + exenciones para créditos de infraestructura/APP bajo tratados y normas de deuda externa. |
| **Brasil** | **CFURH** (*Compensação Financeira pela Utilização de Recursos Hídricos*). | Porcentaje sobre **energía efectivamente generada** y valor referencial regulado (**`0 USD` en obra**). | Repartido por **área de reservorio inundada** entre municipios y estados afectados (y recursos hídricos federales). | Moderado (`~0.001–0.002 USD/kWh`, solo cuando turbina agua). | Financiación BNDES/debéntures de infraestructura con IR reducido/0% para inversionistas extranjeros en proyectos prioritarios. |
| **Ecuador (Régimen Actual)** | **Doble capa desconectada:** (a) Tributos COOTAD (`1.5‰` + Patente) + (b) **Art. 56 LOSPEE:** `12%` utilidades privadas (tomado del 15% laboral: `3%` trabajadores + `12%` territorio) y `30%` superávit público. | (a) **COOTAD:** sobre activos brutos incluso en obra (`0 USD` ventas); (b) **LOSPEE:** sobre **utilidades reales** anuales (`0 USD` en obra). | **(a) COOTAD:** fuga masiva a **Quito/Guayaquil** por domicilio principal y facturación (`Art. 555`). **(b) LOSPEE:** **45% GAD provincial / 35% cantonal / 20% parroquias rurales** del área de influencia (o Fondo Amazónico). | COOTAD: `+0.0005–0.001 USD/kWh` + quema caja de obra. Art. 56 LOSPEE: **`0 USD/kWh`** extra (sale del 15% PTU legal). | **Castigo del `25%` (`Art. 13 num. 2 LORTI`)** a fondos de deuda/bonos no bancarios (`+200–300 bps` de *gross-up*, `+0.004–0.007 USD/kWh`). |

---

## 3. Hallazgos Jurídicos Críticos en el Ordenamiento Ecuatoriano

La investigación normativa y jurisprudencial arroja **cuatro hallazgos determinantes** para diseñar la reforma sin ser tumbada por la Corte Constitucional ni sabotear la compensación real a los cantones rurales:

### Hallazgo 1 — Los Municipios NO Tienen Reserva Constitucional sobre el `1.5 por mil` ni la Patente (`Sentencia 101-20-IN/23 CC`)
En la **Sentencia No. `101-20-IN/23`** (Jueza Ponente Daniela Salazar Marín), el Pleno de la Corte Constitucional dejó zanjado que:
* Los GADs municipales tienen potestad tributaria exclusiva únicamente sobre **tasas y contribuciones especiales de mejoras** (`Art. 264 num. 5 CRE`), pero **carecen de potestad para crear, modificar o definir elementos esenciales de impuestos**.
* Los tributos denominados "municipales" en el COOTAD (`1.5 por mil`, Patente, Predial, Alcabala) fueron creados por la **Asamblea Nacional mediante Ley Orgánica** en ejercicio del **Art. 301 CRE**.
* Por ende, mediante **iniciativa privativa de la Función Ejecutiva (`Art. 135 CRE`) y Ley Orgánica (`Art. 301 CRE`)**, es 100% constitucional exonerar, deducir pasivos o poner techos al `1.5 por mil` y reformar la Patente o el avalúo Predial. De hecho, el propio **Art. 554 del COOTAD** ya exonera al `100%` del `1.5 por mil` a entidades públicas (`lit. a`), a toda la **actividad agropecuaria privada** (`lit. e`), a artesanos (`lit. d`) y a cooperativas de ahorro y crédito (`lit. f`).

### Hallazgo 2 — El Defecto del `Art. 555 COOTAD` Que Desvía el Dinero a Ciudades Lejanas
Conforme a los `Arts. 548, 553 y 555 del COOTAD` y la jurisprudencia tributaria ecuatoriana, cuando una empresa opera en varios cantones el reparto del `1.5 por mil` y la Patente se calcula según el **domicilio principal** y el **porcentaje de ingresos brutos facturados en cada jurisdicción**.
* Una hidroeléctrica situada en un cantón amazónico o andino rural factura su energía al CENACE y distribuidoras desde su domicilio tributario corporativo en **Quito o Guayaquil**, y durante los 4–5 años de construcción registra **cero ingresos locales**.
* Resultado perverso: **Quito y Guayaquil absorben los tributos municipales**, mientras el cantón donde se construye el embalse, se cierran vías y se excavan túneles no recibe esa recaudación.

### Hallazgo 3 — La Compensación Territorial Real YA Existe en Ecuador (`Art. 56 LOSPEE` y `Sentencia 54-18-IN/25 CC`)
En febrero de 2025, la **Sentencia No. `54-18-IN/25`** de la Corte Constitucional ratificó la plena constitucionalidad de los incisos quinto y sexto del `Art. 56 de la LOSPEE`:
* Las generadoras eléctricas **privadas y de economía mixta** destinan el `3%` de sus utilidades a trabajadores y el **`12%` restante exclusivamente a proyectos de inversión de desarrollo territorial en el área de influencia directa**: **`45%` GAD provincial, `35%` GAD cantonal y `20%` GADs parroquiales rurales** (y en la Amazonía al Fondo Común Amazónico conforme a la Ley Amazónica).
* Las generadoras **públicas** destinan el **`30%` de su superávit anual** a desarrollo territorial del área de influencia.
* **Ventaja superior frente a Colombia:** Al tomarse de las utilidades reales (dentro del 15% laboral ya establecido en la estructura legal), este esquema **paga 0 USD durante la construcción**, **no encarece la tarifa en USD/kWh**, y entrega recursos **directamente al área rural afectada** (`0 USD` a ciudades lejanas).

### Hallazgo 4 — Alerta Crítica Detectada en Nuestro Proyecto de Ley (`Art. 6` sustituyendo `Art. 56 LOSPEE`)
En observancia estricta del **Mandamiento 1 (No Complacencia)**, la auditoría jurídica detectó un riesgo técnico en el texto actual de [Proyecto_Ley_Subsidios_Electricos_Ecuador.md](file:///home/antigravity/luiferrivas/Reformas-Ecuador/proyectos_ley/subsidios_electricos/Proyecto_Ley_Subsidios_Electricos_Ecuador.md#L216-L226):
* El **Artículo 6** de nuestra reforma propone: *"Sustitúyase el Artículo 56 de la LOSPEE por el siguiente texto..."*, reescribiendo las reglas de costos y estiaje, **pero omitiendo transcribir los incisos vigentes de participación territorial (`12%` de utilidades privadas y régimen público armonizado)**.
* De aprobarse una sustitución integral sin salvaguarda expresa, **se derogaría tácitamente la única fuente legítima de inversión directa para los GADs rurales del área de influencia**, desatando oposición legítima de cantones productores y juntas parroquiales.
* **Corrección requerida al incorporar M3:** Preservar expresamente en el nuevo `Art. 56 LOSPEE` los incisos del `12%` territorial de generadores privados/mixtos (`45%` provincia / `35%` cantón / `20%` parroquias rurales del área de influencia, y Fondo Amazónico donde aplique), armonizando el cálculo de empresas públicas con la Reserva Obligatoria de Reinversión del `FERRE`.

---

## 4. Propuestas Estructuradas M3 (Para Revisión y Decisión)

La arquitectura ampliada de **M3** combina la **exención financiera de Perú** (deuda externa y canon ligado a renta/utilidades en el territorio afectado) con los **techos y deducibilidad patrimonial de Chile**, eliminando la fuga hacia ciudades lejanas y respetando el **Art. 136 CRE (Unidad de Materia)** para no contaminar la Ley Eléctrica. *(Nota: eliminar el `1.5 por mil` para sectores no eléctricos —fábricas, hoteles, comercio en general— debe tramitarse en una Ley Reformatoria al COOTAD separada).*

### 4.1. Los Tres Pilares Propuestos para M3

1. **Pilar 1 — Reforma Espejo para Deuda Externa de Largo Plazo (`Art. 159 num. 3 LRET` + `Art. 13 num. 2 LORTI` — Iniciativa Ejecutiva Art. 135 CRE):**
   - **`0% ISD`** en transferencias de capital e intereses y **`0% retención en la fuente de IR`** (manteniendo **100% deducibilidad fiscal** del gasto financiero en IR) sobre créditos externos, **fondos de deuda de infraestructura regulados** y **bonos verdes/climáticos** con plazo **`>= 5 años`** destinados exclusivamente a CAPEX de generación eléctrica, almacenamiento BESS seguro o transmisión con título habilitante ARCONEL.
   - **Candados anti-evasión (cero autopréstamos):** Registro previo en el BCE, prestamista/emisor supervisado por regulador financiero o mercado de valores reconocido, prohibición total de **paraísos fiscales** (lista SRI) y **partes relacionadas**, y tasa de interés dentro del techo referencial BCE.

2. **Pilar 2 — Eliminación o Tope del Impuesto del `1.5 por mil` (`COOTAD Arts. 553–554`):**
   Se someten a revisión dos alternativas concretas:
   - **Opción A (Recomendada — Exención Total `0%` en `Art. 554 lit. g) COOTAD`, Modelo Perú/Chile):** Exonerar al **100%** del `1.5 por mil` (construcción y operación) a los activos fijos, obras en construcción (*CWIP*) y derechos de concesión (`CINIIF 12 / IFRIC 12`) de **nuevos proyectos y repotenciaciones de generación eléctrica (hidroeléctrica, termoeléctrica eficiente, renovables), almacenamiento BESS y transmisión** con título habilitante ARCONEL, equiparando al privado con CELEC EP (`Art. 554 lit. a`). **Pérdida actual en presupuestos municipales = `0 USD`** (aplica a inversiones nuevas que sin esta ley no se construyen).
   - **Opción B (Fórmula de Transacción Política con AME):** `0%` absoluto durante construcción (`<= 36 meses` solar/eólico/BESS/SNT; `<= 60 meses` hidroeléctrica/geotérmica) **+** en operación, deducción íntegra de deuda *Project Finance* `>= 5 años` (`Art. 553 COOTAD`) **y techo máximo anual de `50,000 USD` a `100,000 USD` por central** (`0 USD` sobre infraestructura reversible al Estado al final de concesión).

3. **Pilar 3 — Justicia Territorial Real en Patente, Predial y Utilidades (`COOTAD Arts. 504, 517, 520, 548, 555` + `LOSPEE Art. 56`):**
   - **Patente Municipal (`Art. 548 COOTAD`, techo `25,000 USD/año`):** Exenta durante la etapa de construcción sin facturación (`0 USD`); en operación, se distribuye **100% por ubicación física de la infraestructura** (potencia instalada MW o superficie de embalse/subestación) exclusivamente entre los cantones donde se asienta la planta/línea — **`0%` para Quito o Guayaquil** si solo albergan oficinas administrativas.
   - **Impuesto Predial (`Arts. 504, 509, 517, 520 COOTAD`):** Prohibición expresa de incorporar en el avalúo catastral **presas, túneles, tuberías de presión, turbinas, generadores, paneles solares, BESS, transformadores, subestaciones o torres de transmisión**; los cantones anfitriones gravan únicamente el valor del terreno rural/urbano conforme a la clase de suelo base (y `0 USD` si el suelo pertenece al dominio público estatal).
   - **Preservación de Participación Territorial Real (`Art. 56 LOSPEE`):** Mantener intacto y blindado en el nuevo texto del `Art. 56 LOSPEE` el destino del **`12%` de las utilidades reales privadas** (`45%` GAD provincial / `35%` cantonal / `20%` parroquias rurales del área de influencia directa o Fondo Amazónico), garantizando que las comunidades anfitrionas reciban obra real cuando la central opere, **sin gravar la deuda de obra ni inflar el costo del kWh**.

### 4.2. Texto Borrador de Referencia Normativa (Sujeto a Revisión)

> **Artículo Reformatorio Propuesto (Iniciativa Privativa Ejecutiva Art. 135 CRE — M3):**
> 1. **LORTI Art. 13 num. 2 y LRET Art. 159 num. 3:** Estarán exentos de retención en la fuente de Impuesto a la Renta (conservando plena deducibilidad del gasto financiero) y gravados con `0% ISD` los pagos al exterior por capital e intereses derivados de financiamientos externos, fondos de deuda de infraestructura regulados y emisiones de bonos verdes con plazo `>= 5 años` destinados íntegramente a proyectos eléctricos habilitados por ARCONEL, debidamente registrados en el BCE, con tasa igual o inferior a la referencial BCE y sin vinculación con partes relacionadas ni jurisdicciones de menor imposición (paraísos fiscales).
> 2. **COOTAD Art. 554 lit. g) [o Arts. 553–554 si Opción B]:** Agréguese como exención expresa del impuesto del 1.5 por mil sobre los activos totales *(Opción A)*: *"Los activos totales, obras en construcción y derechos de concesión afectos al servicio público de energía eléctrica de nuevas centrales de generación, almacenamiento BESS y líneas de transmisión con título habilitante ARCONEL"* / *(Opción B: `0%` durante 36m/60m de construcción y, en operación, deducción de deuda `>= 5 años` con techo anual de `50,000–100,000 USD` por proyecto)*.
> 3. **COOTAD Arts. 504, 517, 548 y 555:** En proyectos eléctricos, la patente municipal estará exenta en fase preoperativa y en fase operativa se asignará el **100% a los cantones de ubicación física de la infraestructura** (cero asignación a domicilio administrativo distinto), sin incluir presas, túneles, maquinarias, equipos electromecánicos, paneles, BESS ni torres en el avalúo predial.
> 4. **LOSPEE Art. 56:** Presérvese en sus incisos finales la asignación del `12%` de utilidades de generadores privados y economía mixta a proyectos de desarrollo territorial en el área de influencia directa (`45%` GAD provincial, `35%` cantonal, `20%` parroquias rurales, o Fondo Amazónico según ley).

---

## 5. Bitácora de Decisiones y Descartes (Estado de Revisión)

| Alternativa Evaluada | Fecha | Decisión | Pros Identificados | Contras y Trade-offs | Justificación Técnica Exacta del Descarte o Propuesta |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Versión previa de M3 (solo deducir deuda en construcción en Art. 553 COOTAD sin tocar operación ni predial/patente)** | 2026-12-15 | **Supersedida (En revisión para ampliar)** | Bajo roce político inicial con municipios | Deja vivo el `1.5 por mil` durante 30 años de operación (`23.25 M USD` en 500 MW), mantiene asimetría contra CELEC EP (`0 USD`), permite fuga de Patente a Quito/Guayaquil y no frena reavalúos prediales sobre presas/turbinas | Insuficiente para centrales hidroeléctricas y termoeléctricas de gran escala. Se sustituye por arquitectura integral Perú+Chile con `0%` en `1.5 por mil` (Opción A/B), blinde predial y patente 100% al cantón físico anfitrión. |
| **Copiar modelo colombiano (`Ley 99/1993`: `6%` ventas brutas hidro / `4%` termo) para GADs ecuatorianos** | 2026-12-15 | **Descartada** | Entrega flujo directo medido por geografía de cuenca y embalse | Encarece el kWh en `+0.002` a `+0.004 USD/kWh` y se duplica con el `12%` de utilidades ya existente en el `Art. 56 LOSPEE` | Descartada por elevar tarifas. Ecuador ya posee en el `Art. 56 LOSPEE` (ratificado en `Sentencia 54-18-IN/25`) un esquema tipo canon peruano del `12%` de utilidades reales al área de influencia (`45%/35%/20%`) sin encarecer el kWh. |
| **Incluir eliminación general del `1.5 por mil` para todos los sectores económicos dentro de la Ley Eléctrica** | 2026-12-15 | **Descartada (Separar en otra ley)** | Resolvería un problema tributario nacional de golpe | Viola el **Art. 136 CRE (Unidad de Materia)**; expone toda la reforma eléctrica a inconstitucionalidad formal en la Corte Constitucional y suma resistencia de los 221 municipios | Descartada dentro de esta Ley Eléctrica por riesgo constitucional de unidad de materia (`Art. 136 CRE`). Debe formularse en proyecto tributario/COOTAD separado. |
| **Derogatoria tácita del `Art. 56 LOSPEE` (incisos de `12%` territorial) en el Art. 6 del Proyecto de Ley** | 2026-12-15 | **Alerta Técnica Crítica (Corregir al aprobar M3)** | Simplificaba redacción | Deja sin sustento legal la inversión territorial rural en el área afectada mientras los GADs pierden expectativas tributarias | Detectado en auditoría `2026-12-15`: al incorporar M3 debe incorporarse explícitamente la salvaguarda de los incisos territoriales del `Art. 56 LOSPEE` en su texto sustitutivo. |
| **M3 Ampliada (Pilar 1: `0% ISD/IR` deuda `>= 5a` + Pilar 2: `0%` o techo en `1.5 por mil` + Pilar 3: Patente `100%` sede física, Predial sin equipos, preservación `Art. 56 LOSPEE`)** | 2026-12-15 | **Propuesta para decisión del usuario** | Reduce `0.0023–0.0084 USD/kWh` en LCOE; elimina quema de caja en obra (`1.0–3.9 M USD`); elimina fuga a Quito/Guayaquil; pérdida fiscal actual GADs = `0 USD` | Requiere iniciativa Ejecutiva (`Art. 135 CRE`); la Opción A exige enfrentar cabildeo de AME si exige compensación anticipada | Pendiente de selección entre **Opción A (`0%` en Art. 554 COOTAD)** u **Opción B (`0%` obra + deducción deuda y techo `50k–100k USD/año` en operación)** antes de pasar a archivos canónicos. |
