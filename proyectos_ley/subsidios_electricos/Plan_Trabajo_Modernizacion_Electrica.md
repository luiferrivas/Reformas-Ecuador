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
| **1. Electromecánicos (disco giratorio)** | 0% compatible | Reemplazo obligatorio progresivo por AMI integrado | 55.00–65.00 USD (ref. 60.00 USD; 0% recargo, depósito 100% reembolsable 36m = 1.53–1.81 USD/mes en nuevos/voluntarios; recambio `<= 120 USD` amortizado `<= 60m` sin cuota extra) |
| **2. Electrónicos LCD básicos (BT residencial sin puerto de expansión)** | No transmite solo; módulo externo cuesta casi igual que medidor nuevo | Mantener hasta fin de vida útil o reemplazo prioritario si el usuario solicita migración voluntaria / excede 200 kWh | 55.00–65.00 USD (depósito 100% reembolsable nuevos/voluntarios; recambio `<= 120 USD` amortizado `<= 60m`) |
| **3. Electrónicos Trifásicos / Polifásicos (Comercio e Industria, 250–600 USD)** | Alta (puerto óptico IEC 62056 / RS-485 / slot modular) | **PROHIBIDO desechar el medidor:** instalar **módem retrofit celular/RF** compatible DLMS/COSEM | 45.00 a 85.00 USD (ahorro >70% vs. cambio total) |
| **4. Medidores AMI ya instalados en pilotos/urbanizaciones nuevas** | 100% compatible | Activación remota de protocolo **DLMS/COSEM** e integración al servidor MDM central | ~0.00 USD en hardware (solo software/comunicación) |

### 2.2. Paquete de Incentivos Reales (Sin Subsidio) para Migración Voluntaria a AMI
Para que los usuarios soliciten voluntariamente el cambio a AMI sin imposiciones conflictivas ni regalar equipos:

1. **Reducción Directa en Cargo de Comercialización (`1.414` -> `~0.90 USD/mes`):** Al migrar a AMI + factura electrónica + débito automático, el usuario ahorra **~0.51 USD/mes** (`~6.15 USD/año`), amortiguando casi un tercio de la cuota del Depósito de Garantía (`1.53–1.81 USD/mes`, ref. `1.67 USD/mes`).
2. **Débito Automático Directo sin Comisión Externa (BCE `SCI/SPI`):** Eliminación de la comisión bancaria/corresponsal externa (`~0.40 USD/mes`, `~4.80 USD/año`) pagada hoy fuera de planilla, con `0.00 USD` de recargo al usuario y sin descontar el precio del kWh.
3. **Acceso Exclusivo a Tarifa Horaria `Valle A–D` (`0.085–0.102 USD/kWh` BT en `Valle C` para `VE`/clima; `0.075–0.080` BT en excedentes micro alimentos `N1/N2` en `Valle A`):** Indispensable para propietarios de vehículos eléctricos y electrodomésticos programables (sin AMI no es posible medir franjas horarias y todo excedente >200/250 kWh se liquida a tarifa plena `0.190+ USD/kWh` BT normal; `0.244` estiaje).
4. **Acreditación Automática de Cocina de Inducción (250 kWh/mes):** Verificación de firma de carga 220V mediante telemetría AMI sin inspecciones burocráticas presenciales.
5. **Alertas Preventivas de Fugas y Consumo Anómalo:** Notificación en app/WhatsApp cuando el hogar supera el 80% de su bloque vital o presenta fugas eléctricas a tierra, evitando planillas sorpresa.

#### Jerarquía de Priorización del Despliegue AMI (Vinculada a Tarifa Dinámica TOU)
No es necesario ni eficiente reemplazar 5.4 millones de medidores el Día 1. El despliegue se ordena por retorno técnico y demanda real:
* **Prioridad 1 — Habilitación de Tarifa Dinámica (TOU) y Autogeneración:** Todo usuario (industrial, comercial o residencial) que requiera tarifa dinámica (recarga de `VE` en `Valle C` `0.085–0.102 BT`, `Pico Dinámico Day-Ahead 15:00`, paneles solares Net Billing 70/30 o `BESS`) activa su cambio voluntario a AMI (o módem *retrofit* en trifásicos) como condición técnica habilitante.
* **Prioridad 2 — Circuitos de Alto Hurto y Consumos Excedentes (`>250 kWh/mes`):** Despliegue dirigido junto a macro-medidores en transformadores para cerrar pérdidas no técnicas y facturar picos reales.
* **Prioridad 3 (Baja Prioridad) — Residencial Básico (`<= 200 kWh/mes`) y Rural sin Señal:** Al operar dentro del bloque base (`0.102 USD/kWh`) sin necesidad de tarifa dinámica, su migración es progresiva por fin de vida útil del medidor o cierre integral de circuito urbano para eliminar la lectura manual.

### 2.3. Control Antifraude por Transformador (Macro-Medidores + Denuncia 100% Anónima con Recompensa)
* **Balance Algorítmico en Transformadores:** Instalación de **macro-medidores totalizadores** en transformadores de distribución críticos para comparar en tiempo real la energía entregada contra la suma de los medidores AMI del circuito.
* **Inspección Quirúrgica en 72 Horas (Cero Castigo Colectivo):** Cuando un transformador supera el `8.5%` de pérdidas, queda prohibido trasladar el hurto a los vecinos honestos; se activa una inspección antifraude obligatoria en 72 horas (distribuidora + Policía Nacional) para aislar la acometida puenteada, aplicando al infractor real reliquidación verificable de **12 a 24 meses** + **recargo sancionatorio proporcional previo PAS (Arts. 248–260 COA)** + corte físico + denuncia penal (COIP).
* **Canal Cifrado de Denuncia 100% Anónima con Recompensa Autofinanciada:** Quien reporte de forma anónima hurtos comerciales, industriales o tomas clandestinas verificadas recibe una **recompensa del 10% al 15% de la multa efectivamente cobrada al infractor** (o crédito directo en planilla), financiada 100% con la sanción del infractor sin costo fiscal ni exposición de identidad.

---

## 3. Eje 2: Comercialización Dual (Actual vs. Futura Optimizada AMI)

* **Principio Económico:** La comercialización es un costo administrativo fijo por suministro/medidor (NO proporcional al kWh), bajo `1C-Híbrida` (`5.0%` hidro/renovables, `4.0%` térmicos, `3.0%` base redes `SNT/VAD`, `0.0%` combustible) y reparto `50/50` de ahorros hasta `8.0%`.
* **Esquema Dual de Transición:**
  * **Tarifa Comercialización Actual (Lectura manual en campo / factura física / pago en ventanilla):** **`1.414 USD/mes`** (residencial BT, Pliego ARCONEL 2025/2026) y cargos fijos vigentes en MT/AT.
  * **Transición AMI (3–5 años):** **`1.00 a 1.15 USD/mes`** mientras convive nómina rígida `LOEP` y se extingue la lectura manual.
  * **Régimen Consolidado (AMI activo + factura 100% digital + débito BCE `SCI/SPI`):** **`0.85 a 0.95 USD/mes`** (ref. **`0.90 USD/mes`**, `-35%` a `-40%`).
* **Arquitectura Real de Telecomunicaciones (Sin Dependencia de `LTE-M`):** Los medidores residenciales **no requieren `LTE-M` ni SIM individual por hogar**. Operan con red vecinal FAN **`RF-Mesh / Wi-SUN` (915 MHz libre)** o **`G3-PLC`** hacia **1 concentrador `DCU` por transformador (200–500 medidores)**, ya desplegada por CNEL y Centrosur (BID-RSND). Solo el `DCU` usa **1 enlace WAN `4G LTE` ordinario (Claro/Movistar/CNT) o fibra** (`~0.02–0.05 USD/medidor-mes`); en zonas rurales aisladas se usa **`4G LTE Cat-1 bis`**.
* **Salvaguarda Anti-Déficit (Trampa de Nómina):** La convergencia a `~0.90 USD/mes` se consolida conforme se extinguen contratos tercerizados de lectura manual y cortes en moto. Quienes paguen en efectivo en corresponsales no bancarios asumen la comisión externa (`~0.40 USD`) sin cargarla a usuarios digitales.

---

## 4. Eje 3: Reforma del Alumbrado Público (SAPG Desacoplado + 100% LED vía ESCO)

### 4.1. Desacople Obligatorio del kWh
* Se elimina el cobro del SAPG como porcentaje del consumo eléctrico (evitando que el sinceramiento tarifario duplique el alumbrado público sin postes nuevos y cerrando la fuga de usuarios con paneles solares que dejaban de aportar al alumbrado).
* Se reemplaza por una **Cuota Fija Territorial Transparente** por suministro/predio según catastro GIS:
  1. Zona Urbana Consolidada (con alumbrado LED).
  2. Zona Periurbana / Rural con alumbrado público verificado.
  3. **Zona Rural sin postes de alumbrado público: `0.00 USD/mes`** (fin al cobro injusto en fincas sin servicio).

### 4.2. Estrategia Híbrida 100% LED Heavy-Duty (Reposición por Falla + Corredores 250–400W)

#### Diagnóstico Empírico de Campo (Errores Históricos que se Corrigen)
Aunque varias distribuidoras ecuatorianas (EEQ, Centrosur y proyectos puntuales de CNEL) ya adoptaron LED en obras nuevas, en la operación real subsisten **dos fallas crónicas**:
1. **El hueco de los repuestos de sodio en mantenimiento:** Se siguen adquiriendo focos, balastros e ignitores/arrancadores de vapor de sodio (15–30 USD) para "parchar" luminarias viejas cuando se queman, prolongando indefinidamente el parque ineficiente.
2. **Luminarias LED de mala calidad compradas por "menor precio" en SERCOP:** Licitaciones previas adjudicaron luminarias económicas con **drivers subdimensionados**, **sin supresores SPD de 20 kV** (muriendo en la primera tormenta eléctrica en Costa/Amazonía) y con **fotocélulas baratas sin histéresis ni retardo**, generando fallas prematuras (12–24 meses) y el típico ciclado encendido/apagado a las 6:00 PM.

#### Reglas de Ejecución (Cero Deuda Fiscal)
En lugar de endeudarse en un cambio masivo apresurado de todo el parque a la vez, se adopta una **estrategia híbrida integrada al presupuesto ordinario del SAPG**:
* **Cierre Total del Hueco de Repuestos:** Queda terminantemente prohibida la compra de luminarias, focos, balastros o ignitores/arrancadores de vapor de sodio o mercurio. Toda luminaria de sodio que falle se reemplaza por cabeza LED *Heavy-Duty* completa.
* **Prohibición de Adjudicación por Menor Precio sin Norma *Heavy-Duty*:** Toda compra pública (SERCOP) queda sujeta a verificación de laboratorio de los parámetros mínimos de electrónica de potencia y protección.
* **Calles Residenciales y Rurales (70W–150W, ~70%–80% del parque):** **Reposición natural por falla** dentro del presupuesto ordinario de mantenimiento del SAPG (sin deuda ni contratos ESCO masivos).
* **Avenidas Principales de Alto Consumo (250W–400W, ~20%–30% del parque):** Reemplazo prioritario en 18–24 meses (autofinanciado con Payback < 2 años solo por ahorro eléctrico).
* **Especificación Técnica Obligatoria LED Vial *Heavy-Duty* (Vida Útil 10–15 Años / Mantenimiento Mínimo):**
  1. **Fotocélula Electrónica Digital con Histéresis y Retardo (ANSI C136.10 / C136.41):** Histéresis mínima **1:3** (enciende <= 10–15 lux; apaga solo >= 30–45 lux), **retardo anti-parpadeo de 3 a 5 segundos** y conmutación por cruce por cero (*zero-crossing*), erradicando definitivamente el ciclado encendido/apagado de las 6:00 PM y falsos disparos por faros.
  2. **Electrónica de Potencia Industrial (Driver):** Driver aislado clase industrial con vida útil **>= 100,000 horas (L70)**, factor de potencia >= 0.95, THD < 15%, protección térmica y carcasa de aluminio inyectado **IP66 / IK08**.
  3. **Protección contra Sobretensiones y Rayos (SPD Reemplazable):** Supresor de transientes de **>= 10 kV / 10 kA** en Sierra y **>= 20 kV / 10 kA** en Costa/Amazonía, más corte automático por sobrevoltaje sostenido (> 275 V AC).

---

## 5. Eje 4: Qué ES Automático vs. Qué NO ES Automático (Realismo Operativo)

| Proceso / Mejora | ¿Es Automático? | Requisito Real de Ejecución | Plazo Realista |
| :--- | :--- | :--- | :--- |
| **Cambio de fórmula SAPG (% kWh -> cuota fija)** | **Sí (Software)** | Actualización de pliego ARCONEL + reglas en ERP de facturación | 90 días |
| **Activación de medidores AMI ya instalados** | **Sí (Remoto)** | Integración DLMS/COSEM en servidores MDM | 90 días |
| **Factura digital, débito automático y corte remoto AMI** | **Sí (Software/Relé)** | Pasarela bancaria + plataforma MDM/ciberseguridad (CAPEX 8–15 M USD) | 6 a 12 meses |
| **Censo de postes SAPG (rural sin alumbrado = 0 USD)** | **No (Catastro GIS)** | Cruce de activos georreferenciados de distribuidoras con GADs | 6 meses |
| **Migración LED Heavy-Duty (reposición por falla + avenidas 250–400W)** | **No (Obra en altura)** | Cambio prioritario en avenidas (18–24m) y reposición ordinaria en barrios conforme fallan (3–5 años) | 18 a 60 meses |
| **Despliegue de 1.2M+ medidores AMI y zonas sin señal** | **No (Campo + Telecom)** | Cuadrillas de instalación + cobertura celular/RF (zonas sin señal mantienen lectura manual temporal) | 24 a 36 meses |
| **Reducción efectiva del costo de comercialización** | **No (Gestión laboral)** | Extinción real de contratos de lectores manuales/motos conforme entra AMI | 12 a 36 meses |

---

## 6. Cronograma Maestro Integrado (Fases 0 a 3 — 36 Meses)

1. **Fase 0 — Censo, Regulación y Blindaje (Meses 1 a 6):**
   - Promulgación LOSPEE + Reformatorias Orgánicas (LOREG, LORTI Art. 135 CRE, COMEX).
   - Censo nacional de medidores existentes (clasificación 4 categorías) y activación de AMI ya instalados.
   - Habilitación estatal Galápagos `v5.4 Salida 1` (condición suspensiva desacoplada 180/270d: certificación SuperBancos/ARCONEL de CFN/FOGAPE para grandes hoteles y Solar Comunitario para inquilinos/hostales <= 5 hab.).
   - Emisión de pliegos ARCONEL: piso `1C-Híbrida` `0.102 BT / 0.082 MT` (`ARCONEL-029/25`; `5%/4%/3%→8%` `50/50`, `0%` comb., fin Tarifa Dignidad `0.04`), SAPG cuota fija territorial, norma LED Heavy-Duty (sin compras de sodio/mercurio) y Comercialización dual (`1.414` / `~0.90 USD/mes`).
2. **Fase 1 — Infraestructura Crítica y Eficiencia Rápida (Meses 6 a 18):**
   - Arranque de reposición por falla con LED Heavy-Duty en barrios, cambio prioritario en avenidas 250–400W y estandarización obligatoria de conductores (`#4 AWG` aluminio aéreo bifásico 220V + conectores bimetálicos, cobre aislado `>= #6 AWG` INEN y `PV Wire UL 4703` con `0% IVA` universal; cables terminados importados mantienen arancel vigente y `5% ISD`; materias primas y maquinaria `CIIU C2732` con `0% IVA/arancel/ISD`, acuerdos LME y pago 30d BCE; `#8–#14 AWG` al 15% IVA).
   - Despliegue inicial de BESS Grid-Forming + SCADA/EMS + Solar Comunitario en ELECGALÁPAGOS (BDE + multilaterales).
   - Titularización del 50% de flujos FERRE (1,200–1,500 M USD Bonos Verdes) y arranque de Obras por Impuestos en subestaciones críticas de CNEL.
   - Retrofit de módems en medidores trifásicos industriales/comerciales y primer lote de migración voluntaria AMI.
3. **Fase 2 — Masificación AMI, Almacenamiento y Transición Productiva (Meses 12 a 24):**
   - Instalación masiva de 1.2M medidores AMI (autofinanciado con Depósito de Garantía 100% reembolsable `55–65 USD` a 36 meses en nuevos/voluntarios y recambio `<= 120 USD` amortizado `<= 60m` sin cuota extra).
   - Despliegue de 250–500 MW en BESS troncales (FERRE) y consolidación de 3 Hitos solares en Galápagos (Santa Cruz y San Cristóbal).
   - Rebaja individual automática de comercialización (`1.414 -> ~0.90 USD/mes`) al activar AMI + digital + débito, y extinción progresiva de contratos tercerizados de lectura manual.
4. **Fase 3 — Expansión Firme a Largo Plazo (Meses 24 a 36+):**
   - Cierre de transición Isabela (Mes 30) y consolidación de microrred 85–90% renovable en Floreana.
   - Ejecución de obras de generación firme regulada: **Proyecto Hidroeléctrico Cardenillo (596 MW)** y **Centrales de Bombeo Reversible (300–500 MW)**, además de ciclo combinado Termogas Machala (+150 MW) e Interconexión 500 kV Perú.

---

## 7. Bitácora Obligatoria de Decisiones y Descartes (Mandamiento 6 `AGENTS.md`)

| Fecha | Alternativa Evaluada | Decisión | Pros Identificados | Contras y Trade-offs | Justificación Técnica Exacta |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 2026-12-07 | **Comercialización Proporcional al Consumo (% del kWh)** | **Descartada** | Aparentaba progresividad | Crea subsidio cruzado oculto: facturar 500 kWh cuesta igual que 50 kWh | Descartada por violar Cost-of-Service. Se mantiene Cargo Fijo por categoría, reducido vía eficiencia real AMI (`1.414` -> `~0.90 USD/mes`). |
| 2026-12-07 | **SAPG como Porcentaje del Valor de Energía Consumida** | **Descartada** | Recaudación automática | Al sincerar tarifas duplica el cobro sin postes nuevos; usuarios solares dejan de pagar alumbrado (*free-riders*) | Descartada por distorsión fiscal. Reemplazada por Cuota Fija Territorial auditada (0 USD en rural sin postes). |
| 2026-12-07 | **Cambio Masivo Inmediato de 100% del Alumbrado en 1 Solo Mega-Contrato (120–160M USD)** | **Descartada** | Ahorro energético más rápido en papel | Endeudamiento/fricción contractual innecesaria; alto riesgo de comprar luminarias LED baratas que fallan en 18 meses | Descartada por riesgo de calidad y CAPEX. Reemplazada por estrategia híbrida: cambio prioritario solo en avenidas 250–400W (Payback < 2 años) y reposición natural por falla en barrios con especificación **LED Heavy-Duty** (Driver >=100k h, SPD 10–20 kV, fotocélula histéresis 1:3 + retardo 3–5s). |
| 2026-12-07 | **Reemplazo Masivo Indiscriminado de Todos los Medidores Actuales** | **Descartada** | Estandarización rápida | Desperdicio millonario al botar medidores trifásicos actualizables (250–600 USD) o AMI ya instalados | Descartada por ineficiencia de CAPEX. Se impone Censo previo de 90 días: activación remota de AMI existentes y módem retrofit en trifásicos. |
| 2026-12-07 | **Subsidiar con Caja Fiscal el Cambio a AMI o Luminarias LED** | **Descartada** | Adopción inicial más rápida | Insostenible para el PGE; viola Mandamiento 7 | Descartada. AMI se autofinancia con Depósito de Garantía (55–65 USD 100% reembolsable a 36m) + incentivos tarifarios reales; LED se financia con el presupuesto ordinario de mantenimiento del SAPG y ahorro energético propio. |
| 2026-12-07 | **Recargo del 2% en Tarifa a Hogares que No Cambien su Acometida Existente a `#4 AWG`** | **Descartada** | Buscaba acelerar recambio de cables viejos | Ahorro de 0.40 USD/mes vs. costo de cambio de 80–100 USD (Payback ~19 años); costo de auditar 5.4M techos supera el ahorro energético | Descartada por inviabilidad económica/operativa. El cambio a Aluminio `#4 AWG` (+ conectores bimetálicos) se aplica sin fricción en conexiones nuevas, paso a 220V/inducción, reposiciones por daño y cuadrillas de instalación AMI. |
| 2026-12-07 | **Cobro Colectivo del Hurto Eléctrico a Todos los Vecinos del Transformador** | **Descartada** | Buscaba presión social para delatar robos | Inconstitucional (Art. 76 CRE responsabilidad individual); contradice capping 8.5% VAD; grave riesgo de seguridad personal en zonas con crimen organizado | Descartada por inconstitucionalidad y riesgo vital. Reemplazada por macro-medidores totalizadores + inspección quirúrgica en 72h + recompensa del 10%–15% de la multa cobrada al infractor mediante denuncia 100% anónima. |
