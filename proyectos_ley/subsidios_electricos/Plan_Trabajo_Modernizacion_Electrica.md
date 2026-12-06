# PLAN DE TRABAJO: MODERNIZACIÓN OPERATIVA Y HOJA DE RUTA DEL SISTEMA ELÉCTRICO ECUATORIANO

> **Documento Operativo y de Ejecución a Largo Plazo (Más allá del Texto Legal)**  
> *Sistema de Mesa de Mejoras a Largo Plazo (Olimpo) — Subproyecto `reforma_subsidios_electricos`*  
> *Cumplimiento estricto de `AGENTS.md` (Doctrina Kronos): Realismo Estricto, Cero Subsidios Ocultos, Separación de lo Automático vs. Obra Física y Bitácora de Decisiones.*

---

## 1. Propósito del Plan de Trabajo

Una reforma legal tarifaria fracasa si no cuenta con una **hoja de ruta operativa de campo** que ejecute la modernización física, informática y administrativa del sector eléctrico. Este documento separa claramente **qué cambia por ley/software (automático)** de **qué requiere obra civil, licitación ESCO, catastro GIS y gestión laboral (no automático)**, con presupuestos autofinanciados y sin aportes del Presupuesto General del Estado.

---

## 2. Eje 1: Auditoría del Parque de Medidores Existentes e Incentivos de Migración a AMI

### 2.1. Diagnóstico Real del Parque Actual (~5.4 Millones de Suministros)
Antes de comprar un solo medidor nuevo, es obligatorio ejecutar un **Censo y Auditoría Técnica de 90 días** por distribuidora (CNEL, EEQ, Centrosur, Emelnorte, etc.) para evitar desperdicio de capital:

| Tipo de Medidor Existente | Compatibilidad AMI | Acción Operativa Obligatoria | Costo Unitario Estimado (USD) |
| :--- | :--- | :--- | :--- |
| **1. Electromecánicos (disco giratorio)** | 0% compatible | Reemplazo obligatorio progresivo por AMI integrado | 60.00 USD + 10% garantía (66.00 USD diferido 36m) |
| **2. Electrónicos LCD básicos (BT residencial sin puerto de expansión)** | No transmite solo; módulo externo cuesta casi igual que medidor nuevo | Mantener hasta fin de vida útil o reemplazo prioritario si el usuario solicita migración voluntaria / excede 200 kWh | 66.00 USD (reemplazo integrado) |
| **3. Electrónicos Trifásicos / Polifásicos (Comercio e Industria, 250–600 USD)** | Alta (puerto óptico IEC 62056 / RS-485 / slot modular) | **PROHIBIDO desechar el medidor:** instalar **módem retrofit celular/RF** compatible DLMS/COSEM | 45.00 a 85.00 USD (ahorro >70% vs. cambio total) |
| **4. Medidores AMI ya instalados en pilotos/urbanizaciones nuevas** | 100% compatible | Activación remota de protocolo **DLMS/COSEM** e integración al servidor MDM central | ~0.00 USD en hardware (solo software/comunicación) |

### 2.2. Paquete de Incentivos Reales (Sin Subsidio) para Migración Voluntaria a AMI
Para que los usuarios soliciten voluntariamente el cambio a AMI sin imposiciones conflictivas ni regalar equipos:

1. **Reducción Directa en Cargo de Comercialización (`1.414` -> `~0.90 USD/mes`):** Al migrar a AMI + factura electrónica + débito automático, el usuario ahorra **~0.51 USD/mes** (`~6.15 USD/año`), amortiguando casi un tercio de la cuota del Depósito de Garantía (`1.83 USD/mes`).
2. **Descuento de Pronto Pago (2%) Automatizado:** Aplicado de oficio mediante débito automático bancario.
3. **Acceso Exclusivo a Tarifa Horaria Valle de Superávit (`~0.065 USD/kWh`):** Indispensable para propietarios de vehículos eléctricos y electrodomésticos programables (sin AMI no es posible medir franjas horarias y todo excedente >200/250 kWh se liquida a tarifa plena `0.185+ USD/kWh`).
4. **Acreditación Automática de Cocina de Inducción (250 kWh/mes):** Verificación de firma de carga 220V mediante telemetría AMI sin inspecciones burocráticas presenciales.
5. **Alertas Preventivas de Fugas y Consumo Anómalo:** Notificación en app/WhatsApp cuando el hogar supera el 80% de su bloque vital o presenta fugas eléctricas a tierra, evitando planillas sorpresa.

---

## 3. Eje 2: Comercialización Dual (Actual vs. Futura Optimizada AMI)

* **Principio Económico:** La comercialización es un costo administrativo fijo por suministro/medidor (NO proporcional al kWh), manteniendo el margen mínimo neto del 10%.
* **Esquema Dual de Transición:**
  * **Tarifa Comercialización Actual (Lectura manual en campo / factura física / pago en ventanilla):** **`1.414 USD/mes`** (residencial BT) y cargos fijos vigentes en MT/AT.
  * **Tarifa Comercialización Futura Optimizada (AMI activo + factura 100% digital + débito automático):** **`0.85 a 0.95 USD/mes`** (referencia **`0.90 USD/mes`**, reducción de 35%–40%).
* **Salvaguarda Anti-Déficit (Trampa de Nómina):** La rebaja a `~0.90 USD/mes` se activa **exclusivamente** en las zonas y circuitos donde la distribuidora haya extinguido efectivamente los contratos tercerizados de lectura manual y cortes en moto. Quienes paguen en efectivo en corresponsales no bancarios asumen el costo real de la comisión de recaudación (`~0.30–0.50 USD`) sin cargarlo a los usuarios digitales.

---

## 4. Eje 3: Reforma del Alumbrado Público (SAPG Desacoplado + 100% LED vía ESCO)

### 4.1. Desacople Obligatorio del kWh
* Se elimina el cobro del SAPG como porcentaje del consumo eléctrico (evitando que el sinceramiento tarifario duplique el alumbrado público sin postes nuevos y cerrando la fuga de usuarios con paneles solares que dejaban de aportar al alumbrado).
* Se reemplaza por una **Cuota Fija Territorial Transparente** por suministro/predio según catastro GIS:
  1. Zona Urbana Consolidada (con alumbrado LED).
  2. Zona Periurbana / Rural con alumbrado público verificado.
  3. **Zona Rural sin postes de alumbrado público: `0.00 USD/mes`** (fin al cobro injusto en fincas sin servicio).

### 4.2. Programa Nacional 100% LED + Telegestión (24 a 36 Meses)
* **Alcance Físico:** Sustitución de **~900,000 a 1,000,000 luminarias** de vapor de sodio/mercurio por luminarias **LED IP66** (con atenuación nocturna *dimming* al 50% entre 00:00 y 05:00 en avenidas principales).
* **CAPEX Estimado:** **120.00 a 160.00 M USD** (`120–160 USD/luminaria` instalada).
* **Modelo de Financiamiento (Cero Presupuesto Estatal):** **Contratos ESCO por desempeño energético** o titularización del propio flujo SAPG. El ahorro de **~438 GWh/año** + reducción del 60% en mantenimiento genera **50.00 a 65.00 M USD/año**, logrando un **Payback Crudo de 2.5 a 3.2 años**.

---

## 5. Eje 4: Qué ES Automático vs. Qué NO ES Automático (Realismo Operativo)

| Proceso / Mejora | ¿Es Automático? | Requisito Real de Ejecución | Plazo Realista |
| :--- | :--- | :--- | :--- |
| **Cambio de fórmula SAPG (% kWh -> cuota fija)** | **Sí (Software)** | Actualización de pliego ARCONEL + reglas en ERP de facturación | 90 días |
| **Activación de medidores AMI ya instalados** | **Sí (Remoto)** | Integración DLMS/COSEM en servidores MDM | 90 días |
| **Factura digital, débito automático y corte remoto AMI** | **Sí (Software/Relé)** | Pasarela bancaria + plataforma MDM/ciberseguridad (CAPEX 8–15 M USD) | 6 a 12 meses |
| **Censo de postes SAPG (rural sin alumbrado = 0 USD)** | **No (Catastro GIS)** | Cruce de activos georreferenciados de distribuidoras con GADs | 6 meses |
| **Sustitución física de ~1 millón de luminarias LED** | **No (Obra en altura)** | Contratos ESCO, carros canasta, cambio de brazos/cableado corroído | 24 a 36 meses |
| **Despliegue de 1.2M+ medidores AMI y zonas sin señal** | **No (Campo + Telecom)** | Cuadrillas de instalación + cobertura celular/RF (zonas sin señal mantienen lectura manual temporal) | 24 a 36 meses |
| **Reducción efectiva del costo de comercialización** | **No (Gestión laboral)** | Extinción real de contratos de lectores manuales/motos conforme entra AMI | 12 a 36 meses |

---

## 6. Cronograma Maestro Integrado (Fases 0 a 3 — 36 Meses)

1. **Fase 0 — Censo, Regulación y Blindaje (Meses 1 a 6):**
   - Promulgación LOSPEE + Reformatorias Orgánicas (LOREG, LORTI Art. 135 CRE, COMEX).
   - Censo nacional de medidores existentes (clasificación 4 categorías) y activación de AMI ya instalados.
   - Habilitación estatal Galápagos v3.0 (plazo perentorio 180 días: cruce CGREG/Registro Civil/Catastro, Mapa Digital, CTTEI).
   - Emisión de pliegos ARCONEL: piso residencial `0.098 USD/kWh` (reposición + 10% neto), SAPG cuota fija territorial y Comercialización dual (`1.414` / `~0.90 USD/mes`).
2. **Fase 1 — Infraestructura Crítica y Eficiencia Rápida (Meses 6 a 18):**
   - Arranque de licitaciones ESCO 100% LED para SAPG y estandarización obligatoria de conductores `#6 AWG` (0% IVA/arancel).
   - Despliegue inicial de BESS Grid-Forming + SCADA/EMS + Solar Comunitario en ELECGALÁPAGOS (BDE + multilaterales).
   - Titularización del 50% de flujos FERRE (1,200–1,500 M USD Bonos Verdes) y arranque de Obras por Impuestos en subestaciones críticas de CNEL.
   - Retrofit de módems en medidores trifásicos industriales/comerciales y primer lote de migración voluntaria AMI.
3. **Fase 2 — Masificación AMI, Almacenamiento y Transición Productiva (Meses 12 a 24):**
   - Instalación masiva de 1.2M medidores AMI (autofinanciado con Depósito de Garantía 66 USD a 36 meses).
   - Despliegue de 250–500 MW en BESS troncales (FERRE) y consolidación de 3 Hitos solares en Galápagos (Santa Cruz y San Cristóbal).
   - Extinción progresiva de contratos tercerizados de lectura manual en circuitos 100% AMI.
4. **Fase 3 — Expansión Firme a Largo Plazo (Meses 24 a 36+):**
   - Cierre de transición Isabela (Mes 30) y consolidación de microrred 85–90% renovable en Floreana.
   - Ejecución de obras de generación firme regulada: **Proyecto Hidroeléctrico Cardenillo (596 MW)** y **Centrales de Bombeo Reversible (300–500 MW)**, además de ciclo combinado Termogas Machala (+150 MW) e Interconexión 500 kV Perú.

---

## 7. Bitácora Obligatoria de Decisiones y Descartes (Mandamiento 6 `AGENTS.md`)

| Alternativa Evaluada | Decisión | Pros Identificados | Contras y Trade-offs | Justificación Técnica Exacta |
| :--- | :--- | :--- | :--- | :--- |
| **Comercialización Proporcional al Consumo (% del kWh)** | **Descartada** | Aparentaba progresividad | Crea subsidio cruzado oculto: facturar 500 kWh cuesta igual que 50 kWh | Descartada por violar Cost-of-Service. Se mantiene Cargo Fijo por categoría, reducido vía eficiencia real AMI (`1.414` -> `~0.90 USD/mes`). |
| **SAPG como Porcentaje del Valor de Energía Consumida** | **Descartada** | Recaudación automática | Al sincerar tarifas duplica el cobro sin postes nuevos; usuarios solares dejan de pagar alumbrado (*free-riders*) | Descartada por distorsión fiscal. Reemplazada por Cuota Fija Territorial auditada (0 USD en rural sin postes) + programa 100% LED vía ESCO. |
| **Reemplazo Masivo Indiscriminado de Todos los Medidores Actuales** | **Descartada** | Estandarización rápida | Desperdicio millonario al botar medidores trifásicos actualizables (250–600 USD) o AMI ya instalados | Descartada por ineficiencia de CAPEX. Se impone Censo previo de 90 días: activación remota de AMI existentes y módem retrofit en trifásicos. |
| **Subsidiar con Caja Fiscal el Cambio a AMI o Luminarias LED** | **Descartada** | Adopción inicial más rápida | Insostenible para el PGE; viola Mandamiento 7 | Descartada. AMI se autofinancia con Depósito de Garantía (66 USD a 36m) + incentivos tarifarios reales (ahorro comercialización + Tarifa Valle); LED se autofinancia vía ESCO (Payback 2.5–3.2 años). |
