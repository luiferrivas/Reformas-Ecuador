# MEMORIA TÉCNICA DE COMPETITIVIDAD ELÉCTRICA Y OPTIMIZACIÓN ESTRUCTURAL

## Estrategia para Abaratar el Costo Real de la Electricidad y Alcanzar Competitividad Regional (Sin Subsidios Estatales)

> **Alcance y Contrato de Frontera (`SSOT` de Competitividad y Reducción de Costos):**
> Este documento consolida las palancas técnicas, regulatorias, fiduciarias, aduaneras y de ingeniería destinadas a **reducir el costo real del kilovatio-hora (`USD/kWh`), bajar el `WACC` y expandir la oferta firme del Sistema Nacional Interconectado (`SNI`) sin subsidios estatales**.
> - **Eliminación de subsidios, 4 escalones (`P1`, `P2-1..P2-4`, `P3`, Régimen General), balance fiscal, estiaje (`FCC`), `TOU`/`AMI`/`BCE` y `FERRE`:** [`Memoria_Tecnica_Economica.md`](./Memoria_Tecnica_Economica.md).
> - **Censo de medidores, comercialización dual y alumbrado `SAPG LED`:** [`Plan_Trabajo_Modernizacion_Electrica.md`](./Plan_Trabajo_Modernizacion_Electrica.md) *(referenciado, no duplicado)*.
> - **Auditoría de viabilidad política y límites institucionales:** [`Auditoria_Politica_y_Optimizacion_Electrica.md`](./Auditoria_Politica_y_Optimizacion_Electrica.md) *(referenciado, no duplicado)*.
> - **Modelo fiscal y comparativa regional `OCDE` de `REIEE v2` (`M3`):** [`m3_tributacion_y_financiamiento/SUMMARY.md`](./m3_tributacion_y_financiamiento/SUMMARY.md) *(puente ejecutivo, no duplicado)*.

---

### 1. ARQUITECTURA DE REDUCCIÓN DEL COSTO ELÉCTRICO Y FRONTERA DOCUMENTAL

Una vez eliminados los subsidios tarifarios en la reforma a la `LOSPEE`, la competitividad industrial y comercial del Ecuador no se recupera con transferencias públicas, sino **comprimiendo cada componente físico y financiero del costo real** (`LCOE` de generación, `WACC`, pérdidas técnicas y no técnicas, caja muerta tributaria y plazos de permisos):

| Pilar de Competitividad | Mecanismo Principal | Impacto Cuantitativo Esperado | Referencia SSOT |
| :--- | :--- | :--- | :--- |
| **1. Autogeneración, `BESS`, `DERMS` y `v5.2`** | *Net Billing* `70/30`, *Peak Injection* `100%`, `DERMS`, `0% IVA/arancel/ISD` en bienes de capital (`15a`) y ecosistema `AMI`/`C2732` (perm.) | `LCOE` solar `~0.050 USD/kWh`; `75–108 M USD/a` diésel evitado Año 1; `250–450 M USD/a` CAPEX estatal evitado | Sec. 2 (este doc.) y Ley (`Ref. 2.ª`) |
| **2. `WACC`, Fondeo `FERRE`, `M1`, `M2` y `Capping`** | Bonos verdes `FERRE`, Obras por Impuestos, Fideicomiso irrevocable `COMYF` + arbitraje (`M1`), tope CNEL `8.5%` y permisos `SUIA`/`COGEP` (`M2`) | `1,200–1,500 M USD` liquidez Año 1; `-200–350 bps` `WACC` (`-0.010` a `-0.020 USD/kWh`); permisos de `18–42m` a semanas/`6–9m` | Sec. 3 (este doc.) y Ley (`Ref. 5.ª`) |
| **3. Ingeniería Estructural (8 Optimizaciones)** | Machala CC, `500 kV` Perú, *Flare-to-Power*, reactiva CNEL, camaroneras, IA CENACE, Cardenillo + bombeo reversible y conductores `#4 Al / #6 Cu` | `+150 MW` Machala; `1,000 MW` Perú; `350–450 MW` *Flare*; `+150 MW` útiles CNEL; `596 MW` Cardenillo; `45–65 M USD/a` ahorro Joule | Sec. 4 (este doc.) y [`Auditoria_Politica_y_Optimizacion_Electrica.md`](./Auditoria_Politica_y_Optimizacion_Electrica.md) |
| **4. Régimen `M3 (REIEE v2)` `OCDE`** | `Sub-RUC`, Doble Carril (`0%` BOOT / `0.25‰` BOO), `REIDI` `0% IVA` obra/EPC e `IR Único 15.0%` (*Covered Tax* `Art. 4.2.1`) | Carga `50.07%` → `17.55%–17.60%`; `-0.0030` a `-0.0104 USD/kWh` adicional (`0.025–0.050` acum. con `v5.2+M0+M1`); Payback `7.13–7.39a` | Sec. 5 (este doc.) y [`m3_tributacion_y_financiamiento/SUMMARY.md`](./m3_tributacion_y_financiamiento/SUMMARY.md) |

---

### 2. AUTOGENERACIÓN DISTRIBUIDA, ALMACENAMIENTO BESS, DERMS Y BLINDAJE TRIBUTARIO-ADUANERO (v5.2)

*(La comparativa de ROI solar inicial con subsidio vs. tarifa real plena permanece en la Sección 5.1 de [`Memoria_Tecnica_Economica.md`](./Memoria_Tecnica_Economica.md) por su acoplamiento directo con el piso tarifario).*

#### 2.1. Régimen Fast-Track, Net Billing Asimétrico (Regla del 70/30) y Mandato de Inyección al SNI

Para que la paridad de red se traduzca de inmediato en cientos de megavatios limpios inyectados a la red pública, la ley derriba las barreras burocráticas históricas y sustituye el modelo tradicional de *Net Metering 1:1* por un esquema de **Net Billing Asimétrico Eficiente (Regla del 70/30)**:

1. **Plazo de 15 Días y Silencio Positivo Acotado (`<= 10 kWp` — v5.0):** *(Proyectos `> 10 kWp` solo conectan temporalmente en modo Zero Export sin estudio de flujo aprobado)*
   - Se amplía el límite de autogeneración distribuida para autoabastecimiento (SGDA) exenta de concesión o trámite ministerial de 1 MW hasta **2.0 MWp (ampliable a 5.0 MWp)** en plantas industriales, centros comerciales y minería.
   - Si la empresa distribuidora no emite respuesta técnica motivada en 15 días laborables, el **silencio administrativo positivo para inyección a red opera exclusivamente para sistemas `<= 10 kWp`**; para proyectos **`> 10 kWp`**, el incumplimiento acarrea multa administrativa a la gerencia y habilita únicamente conexión temporal en **modo *Zero Export* con relé certificado** (prohibida la inyección a red sin estudio de flujo de carga aprobado).

2. **La Regla del 70/30: Por qué el Net Metering 1:1 es un Subsidio Encubierto y Cómo Opera la Retención:**
   - En el modelo tradicional (*Net Metering 1:1*), una fábrica inyecta 1 kWh al mediodía y exige que la red pública le devuelva 1 kWh en la noche gratis. Esto constituye un **subsidio implícito injustificado**: la red eléctrica pública de transmisión y distribución no es una batería infinita de costo cero; transportar energía ocasiona pérdidas técnicas de calor en conductores y transformadores, y requiere peajes de mantenimiento y operación.
   - La reforma establece la **Regla del 70/30 para el sector comercial, industrial y grandes consumidores**:

$$V_{\text{reconocido}} = 0.70 \times E_{\text{inyectada}} \times T_{\text{horaria}}$$

   - **Desglose del 30% retenido a favor del Sistema Nacional Interconectado (SNI):**
     * **10.0% para Cobertura de Pérdidas Técnicas:** Absorbe la disipación térmica por efecto Joule en líneas de transmisión y transformadores del sistema público.
     * **10.0% en Peaje de Red y Peaje de Acceso (SNT y VAD):** Remunera el uso de la infraestructura troncal del Sistema Nacional de Transmisión (CELEC Transelectric) y el Valor Agregado de Distribución de la empresa distribuidora local.
     * **10.0% por Respaldo de Potencia Firme y Regulación de Rampa Solar:** Cubre el costo técnico auditable por ARCONEL derivado de la variabilidad solar intermitente (blindaje anti-CIADI, conforme al Art. 5 LOSPEE).
   - Para microgeneración unifamiliar residencial humilde (hasta 10 kWp), se mantiene la compensación volumétrica 1:1 para facilitar el acceso social.

3. **Incentivo Económico Masivo para la Inyección Industrial:**
   - Lejos de desincentivar a las industrias, la Regla del 70/30 asegura un negocio sumamente rentable para el sector productivo:
     * El costo nivelado de generación solar en techo industrial (*LCOE*) oscila entre **0.045 y 0.055 USD/kWh**.
     * Por cada kWh que la industria genera y consume en sitio, **se ahorra entre 0.132 y 0.190 USD/kWh** (`AV1–BT` normal; hasta `0.244` estiaje; ahorro neto directo de hasta ~13.5 ¢USD/kWh en normal).
     * Por los excedentes que inyecta a la red pública al mediodía, el 70% reconocido representa entre **0.110 y 0.133 USD/kWh** (`70%` de `0.157–0.190` normal), lo que equivale a **más del doble de su costo de generación solar (margen bruto >100% sobre LCOE)**.
   - Las empresas tienen incentivo para cubrir al 100% sus techos de galpones y terrenos ociosos, inyectando miles de megavatios de sol al mediodía.

4. **Bonificación del 100% por Inyección en Horas Punta Nocturnas (Peak Injection):**
   - Cuando las industrias incorporan baterías BESS y descargan potencia a la red en el bloque crítico de 18:00 a 22:00 horas, la distribuidora **reconoce el 100% de la tarifa marginal horaria de pico (~0.26 USD/kWh)** exclusivamente para energía solar propia en sitio medida en DC/inversor dedicado.
   - Se prohíbe el arbitraje red-a-red libre de peajes; todo BESS *standalone* paga 20% de peaje/pérdidas o compite en subastas CENACE.
   - En todo BESS estacionario quedan **prohibidas baterías NMC/NCA**; solo se autorizan LFP, Flujo de Vanadio/Hierro, Híbrido Supercondensador+LFP y Sodio-Ion bajo `UL 9540 / UL 9540A / IEC 62619 / NFPA 855`.

#### 2.1.1. Gestión Dinámica de Capacidad de Aceptación de Red (Dynamic Hosting Capacity) y Protocolo Anti-Saturación DERMS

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

#### 2.2. Baterías de Almacenamiento (BESS) y Arbitraje Tarifario (Peak Shaving)

El sinceramiento tarifario y la variabilidad en estiaje detonan la rentabilidad no solo de los paneles solares, sino de la combinación **Solar + Sistemas de Almacenamiento con Baterías (BESS)** para empresas y comercios:

1. **La Problemática Tradicional:** La energía solar fotovoltaica genera exclusivamente durante el día (08:00 a 16:30). Sin embargo, el pico de máxima demanda y mayor estrés del sistema eléctrico ecuatoriano ocurre entre las 18:00 y las 22:00.
2. **El Arbitraje Tarifario (Time of Use):** Al cobrarse tarifa a costo real pleno (o tarifas horarias donde la energía en hora punta es sustancialmente más cara), una empresa industrial o comercial puede cargar sus baterías con excedentes solares al mediodía (costo marginal ~6.5 ¢USD/kWh) y descargar la energía almacenada durante el horario nocturno pico de 18:00 a 22:00 (evitando pagar de 20 a 25 ¢USD/kWh de la red).
3. **Respaldo Limpio vs. Generador a Diésel:** Sustituye a los generadores térmicos a diésel (que cuestan >30 ¢USD/kWh entre combustible y mantenimiento), asegurando continuidad operativa con cero emisiones y cero ruido.
4. **Viabilidad Financiera (Sin Doble Deducción de IR; `0% IVA / 0% arancel` Permanente y `0% ISD` Nacional a 15 Años):** Eliminando permanentemente la superdeducción adicional del 100% en Impuesto a la Renta y aplicando a **todo el Ecuador** por subpartida SENAE (sin verificaciones de destino) `0% IVA` y `0% arancel` COMEX permanentes + `0% ISD` con **cláusula *sunset* de 15 años** (cubre instalación inicial y primer recambio de inversores/BESS Años 8–12), el combo **Solar + BESS seguro** logra retornos autosostenibles de **4.5 a 5.8 años** (y **~3.0–3.5 años** para solar en cubierta), incentivando la autogeneración privada a largo plazo sin erosionar el IR.

#### 2.2.1. La Regla del 70/30 como Vector Catalizador de Baterías BESS: Horario de Oficina vs. Plantas Continuas 24/7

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

#### 2.2.2. La Paradoja Virtuosa a Largo Plazo: Por qué Forzar a la Industria Reduce sus Costos Estructurales

Existe una paradoja económica y de competitividad fundamental: **retirar el subsidio eléctrico y forzar a las empresas a autogenerar reduce drásticamente los costos de producción a largo plazo**.

1. **La Trampa de la Inercia del Subsidio Barato:**
   - Con tarifas subsidiadas a 9.5 ¢USD/kWh, los directorios corporativos consideraban que invertir en paneles solares era innecesario ("la luz ya es barata").
   - Sin embargo, esa tarifa subsidiada era una ilusión: el sistema colapsaba cada año por sequía, obligando a las industrias a pagar **más de 32 ¢USD/kWh operando generadores térmicos a diésel** o afrontando pérdidas catastróficas por interrupción de líneas de producción.
2. **La Ecuación Nivelada a 25 Años:**
   - Al sincerar la tarifa a `0.157 a 0.190 USD/kWh` (`MT–BT` normal; hasta `0.208–0.244` estiaje), el Estado obliga a las fábricas a salir de la inercia e invertir en solar fotovoltaica con crédito verde CFN/FOGAPE a tasa verde de mercado (8.5%–9.5% anual, con gestión activa de fondos internacionales verdes <= 5% anual financiados por terceros).
   - En un plazo de **3.5 a 4.5 años**, el ahorro en planillas paga el 100% del capital e intereses del crédito bancario.
   - A partir del año 5, los paneles solares (cuya vida útil técnica estimada supera los 25 a 30 años) generan electricidad con un costo operativo de solo **0.015 a 0.020 USD/kWh** (limpieza e inspección de inversores).
   - En el ciclo de vida completo del activo, el costo promedio nivelado (*LCOE*) de la energía de la empresa es de **~0.050 USD/kWh**, es decir, **¡la mitad de lo que pagaban bajo la tarifa subsidiada histórica de 9.5 centavos!**
3. **Veredicto:** Forzar a la industria a instalar energía solar mediante la eliminación del subsidio es la política de competitividad más transformadora del Ecuador: no solo salva al Estado del déficit fiscal, sino que dota a las empresas de energía más barata y limpia que la de sus competidores de la región.

#### 2.2.3. Sustento Fiscal y de Divisas para Legisladores y el MEF: Por Qué Exonerar IVA, Arancel e ISD (15 Años) Ahorra Mucho Más Dinero al Estado que Cobrarlos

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
2. **Eliminación de la Trampa del Crédito Tributario de IVA — Blindaje Tributario-Aduanero v5.2 (`Doble Carril`):**
   - Como la venta de electricidad en Ecuador tiene tarifa **`0% IVA`**, todo generador público (`CELEC EP`), privado, transmisora o distribuidora que paga `15% IVA` en aduana o en *overhaul* OEM absorbe un costo hundido de `+15%`.
   - Para cerrarlo **sin abrir evasión** (10 exploits Red Team + `M0`), la Ley (Disposición Reformatoria Segunda) codifica expresamente los **Arts. 55, 56 y 66 LORTI** y el **Art. 159 LRET** con lista cerrada (*numerus clausus*), `0% IVA` permanente neutro por origen (`Art. III GATT`) y **Doble Carril**:
   - **Carril A automático (10 dígitos, sin control de destino):** turbinas, generadores integrados `>= 50 kVA` (excluidos alternadores `8501.6x` y motores `8408.90/8407.90` sueltos), paneles solares, inversores `IEEE 1547 / IEC 62109`, BESS seguros `UL 9540A / IEC 62619 / IEC 62933`, transformadores `>= 10 kVA`, GIS/AIS y equipos AT/MT `> 1,000 V`, SPD Tipo 1+2 `>= 20 kA`, capacitores `>= 50 kVAR`, conectores bimetálicos, **medidores AMI `DLMS/COSEM` (`9028.30`, neutros por origen)**, **calentadores solares térmicos de agua (`NANDINA 8419.12`, tubos al vacío o placa plana, resistencia auxiliar `<= 1,500 W`)** y conductores certificados (`0% IVA` universal, pero **todo cable terminado importado mantiene arancel vigente y `5% ISD`**).
   - **Carril B digital en VUE (validación automática BoM/cupo ARCONEL en `48h` hábiles, sin silencio positivo tributario, control posterior `12m`):** exclusivo para titulares ARCONEL, EPC/contratistas adjudicados y fabricantes `CIIU C2732`.
   - Incluye **equipos complementarios AMI** (`DCU`, *gateways*/antenas `RF-Mesh/PLC/NB-IoT`, módems *retrofit* `DLMS/COSEM` o `ANSI C12.19`, `TC/TP` `0.2S/0.5S`) con registro de series/MAC/IMEI exclusivo para Empresas Distribuidoras, CELEC EP, CENACE y contratistas adjudicados (prohibido desvío a telecom).
   - También cubre repuestos mayores (`8501.6x`/`8408.90` de reemplazo), torres `>= 69 kV`, cable `OPGW IEEE 1138` (`0% IVA` únicamente, mantiene arancel y `5% ISD`), repuestos de centrales públicas existentes y maquinaria de fabricación de cables.
   - **Sanción `Art. 190 COPCI`:** toda enajenación, cesión, arrendamiento, comodato, autoconsumo ajeno o desvío telecom con bienes de Carril B sufre multa del **`100%` + reliquidación íntegra** de IVA, arancel e ISD.
   - **Servicios *overhaul* OEM y software OT (`Art. 56 LORTI`):** `SCADA IEC 61850/DNP3/104`, `EMS`, `DERMS`, `MDM DLMS/COSEM` (excluye ERP/CRM/nube; factura mixta pierde `100%`); pago directo a OEM, taller autorizado o taller independiente `>= 10 años` por concurso (`>= 3` oferentes), cero paraísos fiscales, control UBO (`REBEFICS`), Régimen 51 COPCI con aforo por serie y plena vigencia de la **retención IR (`Art. 48 LORTI / CDI`)**.
   - **Exclusiones expresas:** generadores nuevos/usados a gasolina, diésel, GLP, gas natural o dual-fuel (salvo *Flare-to-Power* ARCONEL), sistemas UPS TI (`IEC 62040`), **calefones a gas y termotanques/duchas eléctricas resistivas puras**, vehículos, maquinaria amarilla, obra civil genérica, baterías NMC/NCA/plomo-ácido, seguros patrimoniales (`0.025 ¢/kWh`) y GNL industrial (`Art. 136 CRE`).
3. **Por qué `0% ISD` nacional (`15 años` en bienes de capital y permanente en `CIIU C2732` y ecosistema AMI) con Conciliación DAI:**
   - En una economía dolarizada, cobrar ISD a bienes de capital que evitan `3x–5x` su valor en diésel destruye la balanza de pagos. El plazo de **15 años** cubre la instalación inicial y el primer recambio de inversores/turbinas/BESS (Años 8–12).
   - En **materias primas/maquinaria `CIIU C2732`** y en el **ecosistema AMI (`9028.30` Carril A + `DCU`/antenas/módems/`TC-TP` Carril B)** la exención es **permanente mientras rija el ISD** por renovación continua y competitividad industrial.
   - Para impedir giros bancarios fantasma sin importación real, el `Art. 159 LRET` exige **conciliación automática Banco–SRI–SENAE de DAI**: **`180 días`** (`+90d` fuerza mayor) en equipos de catálogo y **hasta `36 meses` (`1,080 días`)** en equipos pesados bajo pedido OEM registrados en ARCONEL; incumplir activa cobro de oficio del **`5% ISD` + intereses + `50%` de recargo**.
4. **Cero erosión del Impuesto a la Renta y Competitividad Pro-Industria Nacional (`v5.2`):**
   - Se **deroga expresamente en el `Art. 10 LORTI`** la doble deducción adicional del `100%` en IR (cero doble beneficio).
   - Los **fabricantes nacionales de conductores (`CIIU C2732` homologados INEN)** ingresan materias primas eléctricas y maquinaria con **`0% IVA, 0% arancel y 0% ISD` permanente (mientras rija el ISD)** sin cupos burocráticos; el SRI recauda `15% IVA` íntegro en `#8–#14 AWG` domésticos.
   - **Todo cable terminado importado (`BT`, `MT`, `PV Wire`, `>= 69 kV`, `OPGW`) mantiene su arancel vigente y `5% ISD`**, con Paridad Financiera CELEC/CNEL (hitos `70/30` e `ISO 17025`) y control técnico `IEC 60228` a `20 °C` sin demora portuaria (ver Sec. 4.8).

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

- **Síntesis Ejecutiva para el MEF/SRI:** Aunque la ventanilla del SRI cede caja directa de corto plazo (`~55–75 M USD/año` en el arranque del paquete completo, incluyendo aranceles SENAE, bajando a `~20–32 M USD/año` en Años 6–15), la **caja consolidada del Estado** resulta netamente superavitaria desde el Año 1 al sustituir **75 a 108 M USD/año** de diésel térmico importado (`> 400 M USD/año` al Año 5), evitar **250 a 450 M USD/año** de endeudamiento público en generación/redes y cerrar el déficit tarifario subsidiado (`1,982 a 3,535 M USD/año` en 2023–2025).

#### 2.3. Regulación Horaria Condicionada al Superávit para Movilidad Eléctrica (Vehículos Eléctricos)

- **El Principio Físico Inviolable:**
  La electricidad de bajo costo para la recarga de vehículos eléctricos (VE) no puede ser un derecho irrestricto ni un subsidio ciego permanente aplicable a cualquier hora. Físicamente, un vehículo eléctrico es una batería móvil de gran capacidad (50 a 100 kWh).
  Si miles de usuarios conectan sus vehículos eléctricos simultáneamente entre las 18:00 y las 22:00 horas (al regresar del trabajo en plena hora pico nacional), o durante el día en época de estiaje, se fuerzan sobre el sistema dos efectos destructivos:
  1. Sobrecarga crítica de transformadores de distribución residenciales en zonas urbanas.
  2. Despacho forzado de termoeléctricas fósiles a diésel a costos marginales de 25 a 35 ¢USD/kWh, obligando al Estado a quemar combustible caro para mover autos particulares.
- **La Solución Económica por Bloques Horarios (Horas Valle vs. Horas Ordinarias y Pico):**
  1. *Horas Valle Nocturnas de Superávit (`23:00` a `06:00` — Prioridad Valle B dentro de `Valle A / B / C` Anti-Saturación):* La matriz eléctrica cuenta con energía hidroeléctrica base y eólica que de otro modo se vertería o tiene costo marginal casi cero. En este horario exclusivo, la recarga de vehículos eléctricos particulares accede a la tarifa económica de Valle (`~0.065 USD/kWh`) en **Prioridad Valle B** (detrás de agua potable `P2-2`, alimentación micro, transporte público `P2-1` y agroindustria de canasta básica), incentivando a programar el cargador inteligente de madrugada.
  2. *Horas de Superávit Solar Diurno (10:00 a 14:00):* En centros de trabajo o parqueaderos con autogeneración solar o superávit del SNI, se habilitan recargas a tarifa valle solar.
  3. *Horas Llanas y Pico (06:00 a 22:00, especialmente 18:00 a 22:00):* Quien decida recargar su auto eléctrico en estos horarios de estrés de la red debe pagar la **tarifa ordinaria de red o la tarifa a costo real pleno (Time-of-Use en horas pico ~0.260 USD/kWh + Factor de Contingencia Climática)**.
- **Conclusión Técnica:** La movilidad eléctrica solo se abarata cuando ayuda a estabilizar la red nacional consumiendo los excedentes nocturnos o solares; si se recarga en horarios de pico, paga el costo marginal real que le cuesta al país.

---

### 3. REDUCCIÓN DE WACC, FINANCIAMIENTO DE INFRAESTRUCTURA Y DESTRABE REGULATORIO (M1, M2, FERRE Y CAPPING CNEL)

*(La estructura de recaudación y blindaje del rubro `FERRE` de hasta `0.01 USD/kWh` permanece en las Secciones 11.1–11.3 de [`Memoria_Tecnica_Economica.md`](./Memoria_Tecnica_Economica.md)).*

#### 3.1. Titularización de Flujos y Emisión de Bonos Verdes de Infraestructura: Apalancamiento Inmediato de 1,200 a 1,500 M USD

- **El Cuello de Botella del Flujo Corriente (Pay-as-you-go):**
  Aunque el FERRE recauda anualmente entre 240 y 345 M USD en efectivo, los megaproyectos de infraestructura eléctrica (como la hidroeléctrica en cascada Cardenillo de 596 MW que requiere un CAPEX de ~1,300 M USD o la repotenciación integral de alimentadores de CNEL que requiere ~400 M USD) sufrirían demoras de 6 a 8 años si se financian únicamente con los saldos corrientes anuales acumulados año tras año.
- **La Estructuración Financiera:**
  La ley autoriza la **titularización de hasta el 50% de los flujos futuros predecibles del FERRE** (respaldados por el rubro de resiliencia y los peajes del Net Billing) a través de un fideicomiso mercantil autónomo calificado por la Superintendencia de Compañías, Valores y Seguros y calificado con grado de inversión internacional:
  - Emisión de **Bonos de Infraestructura Eléctrica y Resiliencia Climática** a 15 años plazo, con cupón estructurado del 6.0% al 6.5% anual en mercados internacionales y multilaterales (BID Invest, CAF, IFC).
  - Permite monetizar y levantar de forma inmediata un **capital de inversión líquida de 1,200 a 1,500 millones de USD de CAPEX en el Año 1**.
  - Este capital permite licitar y construir de forma simultánea Cardenillo (596 MW), desplegar 500 MW en baterías BESS y modernizar el 100% de las subestaciones de CNEL en un plazo de 36 a 48 meses, cortando de raíz los apagones.

#### 3.2. Mecanismo de Obras por Impuestos para Redes de Distribución y Subestaciones (Blindaje Anti-Sobreprecio v5.0: Precios Techo ARCONEL, Subasta >= 3 EPC No Vinculados y Cupo Anual MEF)

- **El Problema de la Contratación Pública Tradicional (SERCOP):**
  Históricamente, los procesos de licitación pública en CNEL y CELEC sufren impugnaciones, litigios y demoras burocráticas que postergan el tendido de alimentadores y subestaciones entre 2 y 4 años.
- **La Solución Regulatoria:**
  La incorporación de la figura de **Obras por Impuestos Eléctricas** permite que consorcios privados (empresas mineras, cámaras camaroneras, parques industriales o consorcios de autogeneración):
  1. Diseñen, financien y construyan directamente subestaciones (138/69 kV) y alimentadores trifásicos de media tensión bajo normas de homologación de ARCONEL.
  2. Cumplida la fiscalización y entrega de la obra a la distribuidora pública, el SRI les entrega Notas de Crédito Tributarias para compensar el 100% de su Impuesto a la Renta corporativo a lo largo de 3 a 5 años.
  3. Resultado: Se salta la traba burocrática del SERCOP, el Estado no desembolsa caja directa y la red pública de distribución se expande y moderniza a costo eficiente auditado.

#### 3.3. Fideicomiso Mercantil Irrevocable con Subcuentas Estancas, Reserva de Liquidez y Arbitraje Contractual [M1 — Reducción de WACC]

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
     - *Prelación 2 (Reserva de Liquidez Revolvente y Techo OPEX):* Reposición automática de liquidez operativa de 3 a 6 meses por subcuenta (**cero PGE**) y bloqueo fiduciario automático del **techo duro anual de OPEX** (sin liberar excesos salariales ni contratos colectivos).
     - *Prelación 3 (FERRE y Reinversión Patrimonial 70%):* Transferencia intangible de excedentes y rubro `<= 0.01 USD/kWh` al FERRE + **70%** del retorno regulado `1C-Híbrida` (`5.0%` hidro/renovables, `4.0%` térmicos, `3.0%` base redes `SNT/VAD`, escalable a `8.0%` vía `50/50`) exclusivamente contra avance físico de obra certificada (prohibido nómina/gasto corriente bajo peculado).
     - *Prelación 4 (VAD y Colchón Intocable 30%):* Transferencia del remanente a la distribuidora para su VAD eficiente (cuadrillas AMI/antifraude/LED) y **30%** del retorno regulado al **Colchón Intocable de Contingencia e Imprevistos** (meta **`600–750 M USD`** en liquidez AAA/BCE, llenado `~3.6–3.8a`, prohibido MEF/bonos/nómina; solo 3 gatillos técnicos objetivos: estiaje extremo CENACE, siniestro catastrófico o puente transitorio contra MIES/GAD moroso).
  4. **Arbitraje Internacional Estrictamente Contractual:** Se habilitan cláusulas arbitrales de sede neutra (CCI / UNCITRAL) en PPAs y concesiones al amparo exclusivo del **Art. 190 CRE**, **Art. 4 de la LAM** y **Art. 16.1 del COPCI**, previo **dictamen favorable obligatorio de la PGE**, sin tocar ni invocar el Art. 422 CRE.
- **Impacto Realista:** Aísla el riesgo de caja de CNEL/distribuidoras y permite reducir el WACC en **`200–350 puntos básicos` (`-0.010` a `-0.020 USD/kWh` en subastas)**; sin embargo, bajo estricto realismo económico, **no elimina el riesgo país macroeconómico soberano** del Ecuador, el cual depende de la disciplina fiscal general.

#### 3.4. Capping Regulatorio de Pérdidas de Distribución en el VAD (Eficiencia por Desempeño a 8.5%) y 5 Candados CNEL EP

- **Diagnóstico del Traslado de Ineficiencias:**
  Diversas unidades de negocio de CNEL EP registran pérdidas totales de energía de entre el 16% y el 22% (hurto masivo, tomas clandestinas y baja productividad de fiscalización; `~306 M USD/año` en pérdidas negras 2025). Históricamente, las empresas trasladaban estas mermas y burocracia al pliego tarifario o al déficit estatal.
- **La Regulación de Desempeño ARCONEL:**
  Se impone un **límite máximo legal de pérdidas técnicas reconocibles del ocho coma cinco por ciento (8.5%)** en el VAD (senda gradual de `36 meses` para CNEL EP: `18% → 15% → 12% → 8.5%`). Cualquier pérdida excedente se absorbe como **pérdida patrimonial** en el balance contable, prohibiendo cargarla a la tarifa o al PGE.
- **Cinco Candados Jurídico-Operativos para Reformar CNEL EP sin Privatizar:**
  1. **Techo de OPEX/Nómina (*Benchmarking* ARCONEL):** Referenciado por cliente y km de red a las empresas públicas eficientes (`EEQ`, `Centrosur`, `EEASA`), ajustado por dispersión rural; cero traslado de exceso al usuario o al PGE.
  2. **Blindaje de `Sentencia 1788-24-EP/25` (CC, feb. 2025):** Prohibido cargar a tarifa beneficios de contrato colectivo extendidos a servidores `LOEP` (`Art. 326.16 CRE`). Futuras renovaciones de obreros requieren dictamen vinculante `ARCONEL + MEF` y metas de pérdidas / `SAIDI-SAIFI`.
  3. **Ajuste Orgánico de Nómina (3–5 años):** Congelamiento (`0` reposición) de vacantes administrativas (solo técnicos de campo), reconversión de lecturadores a cuadrillas AMI/antifraude y centralización del *back-office* (ERP, compras, jurídico, MDM) de las 11 Unidades de Negocio.
  4. **Contratos por Éxito `ESCO/EPCm` (100% pública):** Bajar pérdidas de `~20%` a `8.5%` (`~1,650 GWh/año` = `+180–215 M USD/año` brutos) genera **`+120–155 M USD/año` netos** tras comisión de éxito `20%–30%`, financiando la brecha de transición (`~75 M USD/año`).
  5. **Subcuentas Estancas y Remoción (`M1`):** Estados financieros separados por Unidad de Negocio; desvío `>= 2%` en pérdidas o incumplimiento del techo OPEX por 2 semestres consecutivos activa intervención `ARCONEL`, remoción `EMCO (LOEP Art. 10)` y examen especial `CGE`.

#### 3.5. Agilización Constitucional de Permisología MAATE y Ocupación Judicial Sumaria de Servidumbres [M2]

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

### 4. INGENIERÍA ESTRUCTURAL DE OFERTA, TRANSMISIÓN Y REDUCCIÓN DE PÉRDIDAS TÉCNICAS (8 OPTIMIZACIONES)

A fin de erradicar de forma definitiva los problemas de racionamiento, déficit de potencia en horas pico y obsolescencia operativa, el sinceramiento tarifario y la gobernanza del FERRE se articulan con **ocho optimizaciones de ingeniería de alto impacto**:

#### 4.1. Cierre de Ciclo Combinado en Termogas Machala (+150 MW sin Consumo de Gas Adicional)

- **Diagnóstico Termodinámico:** La central termoeléctrica Termogas Machala (provincia de El Oro) opera actualmente con turbinas de gas en ciclo abierto simple (eficiencia térmica de solo 32% a 34%), arrojando gases de combustión a más de 500 °C por las chimeneas a la atmósfera.
- **La Solución de Ingeniería:** Instalación de calderas de recuperación de calor por vapor (HRSG - *Heat Recovery Steam Generators*) acopladas a una turbina de vapor de condensación, cerrando el ciclo termodinámico (Ciclo Combinado).
- **Impacto Energético y Económico:**
  - Añade entre **130 y 150 MW de potencia eléctrica firme y continua** al Sistema Nacional Interconectado sin requerir ni un solo pie cúbico adicional de gas natural del Golfo de Guayaquil (Campo Amistad).
  - Eleva la eficiencia térmica de la central al **54% - 56%**.
  - Reduce el costo medio de generación de la planta de 8.5 a **5.0 ¢USD/kWh**, aportando potencia de base firme a la Costa ecuatoriana para blindar el bombeo y la industria camaronera.

#### 4.2. Aceleración de la Interconexión Internacional a 500 kV Ecuador-Perú

- **Diagnóstico de Complementariedad Hidrológica:** Las cuencas hidrográficas de la vertiente amazónica del Ecuador y del Perú presentan regímenes pluviométricos desfasados y complementarios:
  - Cuando los ríos andinos orientales de Ecuador entran en estiaje severo (octubre a marzo), Perú dispone de caudales estables y un superávit estructural de generación térmica a gas natural de bajo costo proveniente de los yacimientos de Camisea.
  - Cuando Ecuador goza de abundancia hídrica (abril a septiembre), las hidroeléctricas ecuatorianas pueden exportar excedentes limpios a Perú.
- **La Obra Estratégica:** Línea de transmisión a 500 kV Chorrillos - Pasaje - Frontera (aproximadamente 550 km de circuito troncal binacional con capacidad de transporte de **1,000 MW**).
- **Beneficio Financiero:** Permite importar potencia firme peruana durante el estiaje a costos regulados de **7.0 a 9.0 ¢USD/kWh**, desplazando por completo la importación colombiana de emergencia a diésel que ha llegado a costar entre 28.0 y 45.0 ¢USD/kWh.

#### 4.3. Conversión de Gas de Mecheros Petroleros a Electricidad en Boca de Pozo ("Flare-to-Power" Modular Privado)

- **Diagnóstico Ambiental y Energético:** En los campos petroleros de la Amazonía (Orellana y Sucumbíos) se queman en mecheros aproximadamente **60 a 80 millones de pies cúbicos diarios (MMSCFD) de gas natural asociado**, liberando CO2 y calor mientras las operaciones de bombeo del SOTE y pozos queman diésel importado subsidiado.
- **La Solución Modular Olimpo:** Autorizar de inmediato contratos privados de autogeneración en sitio donde empresas especializadas instalan **motogeneradores y microturbinas modulares en contenedores (skids sobre ruedas)** directamente al pie de los pozos petroleros.
- **Impacto:**
  - Generación de **350 a 450 MW de potencia firme** en el Oriente ecuatoriano.
  - Autoabastecimiento del 100% de la carga electromecánica petrolera (bombeo electrosumergible y estaciones de bombeo de crudo), retirando más de 200 MW de demanda de la red nacional y apagando generadores diésel contaminantes.
  - Cero gasto del Fisco: inversión 100% privada con cobro eficiente por kWh entregado en borne de pozo.

#### 4.4. Compensación Reactiva Dinámica y Recuperación de Capacidad en Subestaciones de CNEL EP (+150 MW Útiles)

- **Diagnóstico de Red en la Costa:** En las áreas de concesión de CNEL EP (Guayas, Manabí, Los Ríos, El Oro), la proliferación de motores industriales sin corregir y equipos de climatización genera una demanda masiva de potencia reactiva inductiva, degradando el factor de potencia a niveles críticos de **0.80 a 0.84**.
- **Consecuencia Técnica:** La potencia reactiva satura las líneas de transmisión y sobrecalienta los transformadores, provocando caídas de voltaje severas y bloqueando el transporte de potencia activa real.
- **La Optimización:** Instalación de bancos automáticos de capacitores y compensadores estáticos de reactivos dinámicos (STATCOMs) en 24 subestaciones troncales de distribución.
- **Resultado:** Al corregir el factor de potencia a **0.98**, se liberan de golpe entre **120 y 180 MW de capacidad de transporte útil** en las mismas líneas existentes, estabilizando el voltaje en Guayaquil, Manta y Machala sin tender un solo kilómetro de cable nuevo.

#### 4.5. Electrificación Eficiente del Sector Camaronero (Sustitución de Bombeo Diésel por Motores Trifásicos a Costo Real)

- **Diagnóstico Productivo:** El sector camaronero ecuatoriano (más de 220,000 hectáreas de piscinas) consumía históricamente millones de galones de diésel subsidiado en motores de combustión interna estacionarios para aireación y bombeo de recambio de agua.
- **La Optimización:** Tendido de redes trifásicas dedicadas de media tensión (13.8 / 34.5 kV) para alimentar motores eléctricos y aireadores tipo *paddlewheel* con variadores de frecuencia.
- **Rentabilidad Mutua sin Subsidios:** A la tarifa plena **MT `1C-Híbrida` + `FERRE` de `0.157 USD/kWh` normal (`0.208 USD/kWh` en estiaje; Hallazgo #2)**, el costo de operación del productor camaronero se reduce en un **47.7% (~50,050 USD/mes en finca de 120 ha)** frente a operar con diésel a paridad internacional `WTI` (`3.00 USD/gal = ~0.30 USD/kWh`), amortizando la infraestructura eléctrica en menos de 3 años, reduciendo la huella de carbono de la exportación acuícola y erradicando el contrabando de combustible marino.

#### 4.6. Despacho Hidrotérmico Predictivo con Modelado Satelital y Redes Neuronales en CENACE

- **Diagnóstico Operativo:** El CENACE ha dependido históricamente de reglas hidrológicas deterministas con escasa anticipación sobre las crecidas y secas de la cuenca amazónica (Paute, Mazar y Coca Codo).
- **La Modernización:** Implementación de un gemelo digital con modelos hidrológicos predictivos basados en redes neuronales e inteligencia artificial, alimentados por telemetría satelital de radar y precipitación en tiempo real (misiones GPM de la NASA y Copernicus de la ESA).
- **Impacto en Confiabilidad:** Permite anticipar caudales con **72 a 96 horas de anticipación**, optimizando el llenado y vaciado estratégico de los embalses de Mazar y Amaluza, eliminando vertimientos no controlados de agua y reteniendo el recurso hídrico para cubrir con precisión matemática el pico nocturno de las 18:00 a las 22:00 horas.

#### 4.7. Hoja de Ruta Hidroeléctrica Estratégica: Priorización de Cardenillo (596 MW) y Bombeo Reversible (Pumped-Storage) vs. Descarte de Filo de Agua sin Embalse

- **Diagnóstico Forense de la Matriz Hidroeléctrica Ecuatoriana:**
  Ecuador cuenta con una potencia nominal instalada de más de 5,300 MW hidroeléctricos, pero durante el estiaje amazónico (octubre a marzo) la generación efectiva se desploma a menos de 2,100 MW. Este colapso obedece a un error doctrinario de planificación estatal: la construcción de macrocentrales a filo de agua sin embalse de regulación estacional (ej. Coca Codo Sinclair de 1,500 MW nominales).
- **Descarte Técnico Obligatorio de Macro-Proyectos a Filo de Agua sin Embalse:**
  1. *Vulnerabilidad Extrema al Estiaje:* Sin un vaso de almacenamiento de varios meses, cuando el caudal del río Coca cae de 290 m³/s a 60 m³/s, la potencia de Coca Codo se derrumba por debajo de 400 MW (<27% de factor de planta), coincidiendo exactamente con la sequía nacional.
  2. *Abrasión por Sedimentos Cuarzosos:* Durante crecidas de lluvia, el arrastre de sedimentos abrasivos (>10,000 ppm de cuarzo) obliga a cerrar compuertas desarenadoras para no destruir los rodetes de las turbinas, provocando apagones simultáneos paradójicamente en plena época de lluvias.
  3. *Riesgo Geológico Catastrófico:* La erosión regresiva del río Coca amenaza de forma permanente la captación de agua y obras civiles.
  *Decisión:* Queda formalmente descartada la priorización de nuevas centrales hidroeléctricas a filo de agua sin regulación estacional.
- **Priorización 1: Proyecto Hidroeléctrico Cardenillo (596 MW, 3,350 GWh/año):**
  - *Ubicación y Sinergia en Cascada:* Constituye el último escalón del Complejo Hidroeléctrico Paute Integral (río Paute), ubicado aguas abajo de la central Sopladora.
  - *Ventaja Física Innegable:* Cardenillo aprovecha exactamente el mismo caudal turbinado que **ya fue regulado y almacenado aguas arriba por los dos grandes embalses del país: Mazar (410 millones de m³) y Amaluza (120 millones de m³)**. No requiere inundar grandes valles agrícolas ni crear un nuevo embalse masivo.
  - *Costo Eficiente y Resiliencia:* Con un CAPEX estimado en aproximadamente 1,300 millones de USD y un LCOE inferior a 0.038 USD/kWh, aporta 596 MW de energía limpia de base ultra-barata, financiable mediante la titularización de flujos del FERRE y concesión privada a 30 años sin aval soberano.
- **Priorización 2: Centrales Hidroeléctricas de Bombeo Reversible (Pumped-Storage Hydro - PSH, 300 a 500 MW):**
  - *El Rol de Batería de Agua a Gran Escala:* Con la masiva inyección solar diurna impulsada por la presente reforma (Net Billing 70/30), el mediodía (10:00 a 14:00) registrará abundante energía eléctrica a costo marginal cero.
  - *Ciclo Termodinámico Cerrado:* Se acondiciona un circuito reversible de bombeo-turbinado entre dos vasos con desnivel hidráulico (ej. entre embalses de la cascada del Paute o Daule-Peripa):
    - Al mediodía, las turbinas reversibles operan como bombas de alta potencia consumiendo los excedentes solares diurnos para subir agua desde el reservorio inferior al superior.
    - Durante el pico nocturno (18:00 a 22:00), el agua se descarga por gravedad turbinando a máxima capacidad para inyectar entre **300 y 500 MW de potencia de punta 100% limpia a costo de combustible cero**.
  - *Eficiencia del Ciclo:* Presenta una eficiencia de ciclo completo (Round-Trip Efficiency) del **76% al 80%**, con una vida útil superior a 50 años (muy superior a las baterías químicas de litio que degradan en 10-12 años), resolviendo estructuralmente el pico nocturno de demanda sin quemar diésel fósil.

#### 4.8. Estandarización de Conductores Eléctricos Eficientes (Aluminio #4 AWG Bifásico / Cobre #6 AWG + Conectores Bimetálicos) y Blindaje Fiscal v5.2

- **Diagnóstico Termodinámico de las Pérdidas Técnicas en Redes de Distribución y Acometidas:**
  En las redes de distribución de baja tensión (120/240 V) y acometidas domiciliarias de las empresas distribuidoras (particularmente CNEL EP), una porción sustancial de las pérdidas técnicas de distribución (que representan del 8% al 10% de la energía inyectada) ocurre por disipación térmica irreversible por Efecto Joule en conductores de sección insuficiente.
  Históricamente, contratistas y usuarios instalaban cable de calibre #8 AWG debido a su menor costo inicial por metro lineal, ignorando el costo operativo acumulado durante 30 años de vida útil.

- **Fundamento Físico y Matemático de la Sección Transversal:**
  La resistencia eléctrica de un conductor cilíndrico uniforme responde a la ley física:

$$R = \frac{\rho \times L}{A}$$

  Donde ρ es la resistividad volumétrica del material conductor (Ω·m), L es la longitud del tramo (m) y A es el área de sección transversal del conductor (mm²).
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

  **Resultado Físico:** Cada metro de acometida o línea secundaria estandarizada en calibre #6 AWG disipa **37.1% menos energía en forma de calor** que un conductor #8 AWG, reduciendo caídas de voltaje en colas de circuito (ΔV) y aliviando la sobretemperatura en bornes y transformadores.

- **Física del Aluminio (#6 AWG) vs. Cobre (#8 AWG):**
  En redes aéreas de baja tensión (redes trenzadas preensambladas y acometidas multiplexadas), el conductor estándar predominante es el aluminio (AAC, AAAC o ACSR con neutro portante).
  - La resistividad del aluminio (ρ_Al ≈ 2.82 × 10⁻⁸ Ω·m) es 1.64 veces mayor que la del cobre (ρ_Cu ≈ 1.72 × 10⁻⁸ Ω·m).
  - Sin embargo, un conductor de **aluminio #6 AWG (13.30 mm²)** presenta una resistencia eléctrica de **2.13 ohm/km**, prácticamente idéntica a la de un conductor de **cobre #8 AWG (2.06 ohm/km)**.
  - Además, la densidad del aluminio (2,700 kg/m³) es un tercio de la del cobre (8,960 kg/m³), reduciendo drásticamente las cargas mecánicas sobre postes de hormigón y vanos aéreos, con un costo por metro lineal significativamente más bajo.

- **Arquitectura Fiscal, Competitiva y de Paridad Financiera Pro-Industria Nacional (v5.2 — Disposición Transitoria Novena y Reformatoria Tercera):**
  1. **Materias Primas `CIIU C2732` sin Castigo Fiscal y `Art. 66 LORTI` con *Ring-Fencing*:**
     - Los fabricantes nacionales (`CIIU C2732` homologados INEN) importan y adquieren alambrón de aluminio (`EC 1350/6201`), alambrón de cobre `ETP`, cobre estañado flexible y compuestos `XLPE/HDPE` reticulables UV (`1,500 V DC`) con **`0% IVA, 0% arancel y 0% ISD` permanente (mientras rija el ISD)**, sujeto a homologación INEN, conciliación DAI y cero sanciones SCE.
     - Se aplica aislamiento fiscal (*ring-fencing*) en **`Art. 66 LORTI`**: el IVA de insumos/servicios vinculados a conductores `0% IVA` se recupera solo en esa línea (prorrateo físico `t/kWh` en manufactura/energía y factor de ventas en gastos administrativos), prohibiendo absorber el **`15% IVA`** recaudado en `#8–#14 AWG`.
     - El **Carril B VUE (`48h`)** exonera (`0% IVA/arancel/ISD`) trefiladoras, estañadoras, extrusoras de doble capa y laboratorios para fabricar `PV Wire` certificado **`UL 4703 / EN 50618`** real sin rebajar estándares.
  2. **Trato Nacional en IVA y Regla Uniforme `5% ISD` + Arancel Vigente en Todo Cable Terminado Importado:**
     - Rige **`0% IVA` permanente universal** (trato nacional OMC/CAN) en cables de aluminio `>= #4 AWG` INEN + conectores bimetálicos, cobre aislado `>= #6 AWG` INEN y `PV Wire` certificado **`UL 4703 / EN 50618 / IEC 62930`**.
     - **Todos los cables terminados importados (`BT`, `MT`, `PV Wire`, `AT >= 69 kV` y `OPGW`) mantienen su arancel vigente y `5% ISD`** (cero coladeros en `8544.60/8544.70` y sin desdoblamientos COMEX innecesarios; `0% arancel/ISD` aplica únicamente a conectores bimetálicos y materias primas/maquinaria `CIIU C2732`).
  3. **Paridad Financiera CELEC/CNEL (Hitos `70/30` + `ISO 17025`) y Reforma `Art. 47 LOSNCP` Anti-Cartel:**
     - Prohibido a `CELEC EP`, `CNEL EP` y distribuidoras pactar plazos de pago, cartas de crédito o garantías más favorables con proveedores extranjeros que con fabricantes nacionales.
     - **Hitos de pago `70% / 30%`:** `70%` contra recepción provisional física (`30` días calendario) y `30%` contra recepción definitiva tras informe acreditado **`ISO/IEC 17025`** (suspensión de `10` días hábiles con **tope máximo improrrogable de `25` días hábiles** y dirimencia sobre 3.ª muestra sellada; descuento de reposición/multa solo sobre el saldo del `30%` del mismo contrato o garantía de fiel cumplimiento).
     - **Acuerdo Plurianual Indexado a `LME` (`Art. 47 LOSNCP`, subasta inversa):** `P_metal_LME_M-1 × Masa_nominal_IEC60228 + Margen_fijo`, adjudicación `70/30` (2.º lugar solo si quedó `<= +1.5%` e iguala o mejora precio ganador final), **techo `<= 99%` (`-1%` bajo CIF/FOB vecino puesto en puerto SIN ISD)** y **eliminación de bonificación por carretes retornables (`0.00 USD/kg`, DDP bodega)**.
     - **Suspensión `24m` de `0% ISD` (`Art. 159 LRETE`):** por infracción grave/muy grave ante la **SCE** que cause estado en vía administrativa (`Arts. 218 y 260 COA`, salvo cautelar `COGEP`), notificación al SRI en `3` días, intereses `Art. 22 CT` desde retención si TDCA revoca, extensión a control efectivo `> 50%` (`Art. 11 LORPM`) y reorganización fraudulenta (`Art. 17 CT`) sin dañar arrendatarios de buena fe.
  4. **Blindaje `OMC/CAN`, Anti-Triangulación Perú y Metrología `IEC 60228` (`20 °C`) sin Demora Portuaria:**
     - Perfil de riesgo `LME` en Ecuapass (`Art. 17 Decisión 571 CAN`, respetando Métodos `1–6 AVA-OMC` y *hedging*).
     - Anti-triangulación CAN (`Decisión 416`): **Certificado de Molino (*Mill Test*)** y Registro de Productores (`MINCETUR/MinCIT/SGCAN`) como disparador de riesgo para exigir **garantía previa del `100%` del arancel NMF (`Art. 16 Dec. 416`)**, sin bloquear levante.
     - Regla dual **`ILAC-G8 / ISO 17025` (`U <= 0.5%`, `k = 2`)** sobre `IEC 60228 / ASTM B3-B8 / UL 83` a `20 °C` (holgura `+0%`; `0% IVA` exige `R_20 <= R_max`; sanción exige `R_20 - U > R_max` con muestra triplicada).
     - **Garantía neutra de primera puesta en mercado (`100% IVA` exonerado, `12m`, liberable `<= 30d`):** solo a importador (`SENAE`) o fabricante/marca propia (`SRI`, excluye ferreteros con factura) que no acredite `>= 12m` CIIU y patrimonio Form. `101/102 >= 10%` (exento con Esquema 5 `ISO/IEC 17067`); directorio `SAE` de OCP `ISO 17065 (IAF-MLA)` y Lab `ISO 17025 (ILAC-MRA)` (`<= 5d` hábiles).
     - **Prohibición `CCA` en interiores `#14–#8 AWG` (`1.5–10 mm²`):** inmovilización preventiva en campo `MPCEIP` (`Arts. 180–181 COA`, `<= 10d`) y sanciones bifurcadas: espejo `Art. 190 COPCI / LORTI-CT` (`15% IVA` + `100%–200%` multa si defraudó `0% IVA`) y `LSEC MPCEIP` (`100%–200%` valor comercial + decomiso/chatarrización), protegiendo al minorista de buena fe con factura SRI.

| Cable (Puesto en Bodega GYE — Modelo Python v5.2) | Ecuador (Red 0.16) | Perú + 5% ISD | Colombia + 5% ISD | China 10–15% + 5% ISD | China TLC + 5% ISD | Diagnóstico Realista |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Al Triplex `#4 AWG`** (233 kg/km) | 930.4 USD/km | 951.0 (+2.2%) | 943.2 (+1.4%) | 1,022.6 (+9.9%) | 935.6 (+0.6%) | **Ecuador gana a todos** (CAN y China) |
| **Cu THHN/XHHW `#6 AWG`** (149 kg/km) | 1,503.5 USD/km | 1,527.1 (+1.6%) | 1,553.8 (+3.3%) | 1,815.5 (+20.8%) | 1,661.2 (+10.5%) | **Ecuador gana a todos** (CAN y China) |
| **MT 15 kV XLPE Al `1/0`** (781 kg/km) | 5,256.6 USD/km | 5,017.8 (-4.5%) | 4,998.0 (-4.9%) | 5,177.8 (-1.5%) | 4,717.8 (-10.2%) | Importación competitiva (escala CCV regional) |
| **MT 15 kV XLPE Cu `1/0`** (1,118 kg/km) | 10,415.9 USD/km | 10,213.2 (-1.9%) | 10,316.9 (-1.0%) | 11,197.1 (+7.5%) | 10,202.9 (-2.0%) | Empate técnico con CAN (-1% a -2%) |

- **Impacto Económico Agregado:** Al eliminar el 15% IVA en `#6 AWG` / `#4 AWG` Al y liberar de IVA/arancel/ISD las materias primas nacionales (`CIIU C2732`), el conductor calificado baja entre `14%` y `18%` frente al `#8 AWG` (gravado con `15% IVA`), generando un ahorro proyectado de **45.00 a 65.00 M USD anuales** en pérdidas técnicas en baja tensión en CNEL EP y distribuidoras.

---

### 5. RÉGIMEN TRIBUTARIO-FINANCIERO `M3 (REIEE v2)` Y COMPETITIVIDAD REGIONAL OCDE

Con base en la evidencia de las Cuentas Nacionales 2024 del BCE (**`1,916 M USD`** de pérdida directa por apagones, equivalente a `1.4%` del PIB = `158.3x` la caja muerta de una megahidro de `500 MW`), la Medida **M3** integra el **Régimen Especial de Infraestructura Eléctrica Estratégica (`REIEE v2`)** ([`m3_tributacion_y_financiamiento/SUMMARY.md`](./m3_tributacion_y_financiamiento/SUMMARY.md)), cerrado al **`Sub-RUC` eléctrico (`Art. 136 CRE`)** bajo **Doble Carril** (`Carril 1 BOOT` reversible gratuito al Estado vs. `Carril 2 BOO` privado perpetuo):

1. **Eliminación de Caja Muerta Preoperativa (`REIDI` + Parásitos):** Extiende `0% IVA` a materiales civiles y servicios EPC (`LORTI 55/56`), suprime `FODINFA (0.5%)`, `1.5 por mil` municipal, Patente, `SCVS 1‰` (`0 USD` BOOT / tope `5,000 USD/a` BOO), `MAATE 1‰` (`0 USD` BOOT / `<= 10 SBU` BOO) y permisos urbanísticos (`Art. 261.11 CRE`). Recorta **`3.12 M USD`** (Solar `100 MW`), **`6.88 M USD`** (CCGN `200 MW`), **`21.95 M USD`** (Hidro `150 MW`) y **`77.35 M USD`** (Megahidro `500 MW`) en caja muerta antes de operar, generando un ahorro integral adicional de **`0.0030–0.0104 USD/kWh`** (`0.025–0.050 USD/kWh` acumulado con `v5.2 + M0 + M1`).
2. **Consolidación OCDE (`IR Único 15.0%` + `Art. 298 CRE`):** Preserva el **`3%`** laboral (`Art. 328 CRE`) y consolida el aporte territorial y fiscal en un **`IR Único Eléctrico del 15.0%`** (`NIC 12`, *Covered Tax Art. 4.2.1(a)* GloBE, `0%` a dividendos y deuda `>= 5a`), preasignado **`82.5%` a GADs en 30 días** (`45%` prefectura, `35%` cantón, `20%` parroquias) y **`17.5%` al PGE** (exento en Carril 1 no-GloBE), con depreciación acelerada `1x` (`20%/a`, tope **`75%`/a** en Carril 2, `Art. 4.4.5(a)-(b)` GloBE). La carga total multinacional cae de **`50.07%` actual** (`54.24%` Colombia, `37.04%` Perú, `36.0%` Chile, `35.98%` Brasil) a **`17.55%` (Carril 1) / `17.60%` (Carril 2)** con `ETR GloBE = 15.00%` exacto (`0 USD` fuga extranjera).
3. **Piso Predial Más Barato de América (`0.25‰`) y Multiplicador Municipal:** En Carril 2, rige el piso `COOTAD` (`0.25‰ = 0.025%`) sobre suelo comparable + edificios administrativos (`0%` obra, techo `15–20 USD/MW-a`, *Hold-Harmless* `Art. 270 CRE`, catastro general `Art. 264.9 CRE` intacto, sin moratoria de 15–20 años). Las rentas locales suben **`662x–3,082x`** desde el Año 1 (`1.30 M USD/año` iniciales y `119.5 M USD` en 30 años en hidro `150 MW`, más `25.3 M USD` al PGE).
4. **Doble Métrica de Payback (Hidro `150 MW`, `300 M USD`, PPA `0.065 USD/kWh`):** *Payback Crudo actual (`345.2 M USD` por caja muerta + `43.90%` carga):* **`11.15–12.06 años`** (no bancable) → *Payback Acelerado `REIEE v2`:* **`7.39 años` (`Carril 2 BOO`)** / **`7.13 años` (`Carril 1 BOOT`)**, sin subsidios estatales.

---

### 6. BITÁCORA OBLIGATORIA DE DECISIONES Y DESCARTES (`YYYY-MM-DD`)

*(Historial completo de 40 decisiones en [`BITACORA_DECISIONES.md`](./BITACORA_DECISIONES.md)).*

| Fecha | Alternativa Evaluada | Decisión | Pros | Contras | Justificación Técnica |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 2026-12-06 | ***Net Metering 1:1* industrial y macrocentrales filo de agua sin embalse** | **Descartada** | Simplicidad nominal o menor CAPEX inicial | Subsidio implícito de red; caída `< 27%` en estiaje y sedimentos cuarzosos | Reemplazados por *Net Billing* `70/30` (+`100%` pico solar+BESS) y prioridad a Cardenillo (`596 MW`) + bombeo reversible (`300–500 MW`). |
| 2026-12-06 | **Financiamiento *pay-as-you-go* FERRE y licitación SERCOP para redes privadas** | **Descartada** | Cero deuda o control burocrático previo | Retrasa megaproyectos `6–8a` y subestaciones `2–4a` | Sustituidos por titularización `50%` FERRE (Bonos Verdes `1,200–1,500 M USD`) y Obras por Impuestos con candados anti-sobreprecio `v5.0`. |
| 2026-12-07 | **Conductores `#8 AWG` / IVA en alambrón / `-5%` bajo puerto / aceptación tácita `10d`** | **Descartada (sustituida por `v5.2`)** | Menor desembolso inicial aparente | Pérdidas Joule altas; quiebra cableras locales; choca con `Art. 301 CRE` y `COMYF` | `v5.2`: `0% IVA/arancel/ISD` insumos `C2732` (`Art. 66` *ring-fencing*), `5% ISD` cable terminado importado, hitos `70/30` + `ISO 17025 (25d)`, `LME <= 99%` sin ISD y `0.00 USD/kg` carretes. |
| 2026-12-15 | **Caja libre distribuidoras / BCE fiduciario / silencio positivo `EsIA` / ocupación sin juez** | **Descartada (sustituida por `M1`/`M2`)** | Agilidad aparente en papel | Desvío a nómina; viola `COMYF`, `Arts. 395–397`, `321–323` y `422 CRE` | `M1`: Fideicomiso irrevocable `COMYF` con subcuentas estancas + arbitraje contractual (`-200–350 bps WACC`); `M2`: `SUIA <= 10 MW`, `EsIA <= 90d` sorteo ciego y `COGEP 10–15d`. |
| 2026-12-15 | **Cobrar `15% IVA` a equipos/OEM o exonerar seguros/GNL** | **Descartada (`v5.2 + M0`)** | Recaudación aparente de aduana | `+15%` hundido en tarifa `0% IVA` o ruptura `Art. 136 CRE` | Codificadas `4` reformas (Ref. 2.ª): Doble Carril `A/B`, `AMI 9028.30` + `DCU`/módems/`TC-TP` `0% ISD` perm., `DAI 180d/36m` y derogatoria doble deducción `Art. 10 LORTI`. |
| 2026-12-19 | **`M3 (REIEE v2)` vs. `v1` (`IR 0%`, doble deducción `150%`, moratoria predial)** | **Aprobada (sustituye `v1`)** | Carga OCDE `50.07%` → `17.55%–17.60%`; GADs `662x–3,082x` | Requiere `Art. 135/136 CRE` y `Sub-RUC` cerrado | `IR Único 15.0%` (`Art. 4.2.1` OCDE, `Art. 298 CRE` `82.5%/17.5%`), `REIDI 0% IVA` obra/EPC, `0%` BOOT / `0.25‰` BOO *Hold-Harmless*. |
| 2026-12-20 | **Mantener memorias de tarifas y de optimización en un solo archivo (`174.3 KB`)** | **Descartada (separación aprobada)** | Archivo único histórico | Acopla temas distintos y encarece contexto al iterar competitividad | Separación limpia: [`Memoria_Tecnica_Economica.md`](./Memoria_Tecnica_Economica.md) (no subsidios/tarifas) y esta memoria (competitividad/optimización), sin duplicar `M3`, `Plan` ni `Auditoría`. |
