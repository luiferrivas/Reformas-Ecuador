# SUMMARY — Reforma Fiscal, Sustitución de Impuestos al Patrimonio y Racionalización del IVA/GLP

> **L1 Cache Contractual, Técnico y Financiero — Sistema de Mesa de Mejoras a Largo Plazo (Olimpo)**  
> *Fuente primaria L1 (`<= 12 KB`). Sujeta a Regla de Cero Deriva.*

---

## 1. Misión y Estado Operativo Actual

- **Identificador:** `reforma_fiscal_tributaria` | **Fase:** `Auditado Red Team` | **Actualización:** `2026-11-15`
- **Objetivo:** Retorno del IVA general del `15%` al `12%`, derogatoria de impuestos municipales al capital (Patente y `1.5` por mil) sustituidos por sobretasa a utilidades netas (`SM-IR 2.0%`), exención directa de IVA en caja a tercera edad/discapacidad, escalamiento del GLP al `10%` anual con control biométrico fronterizo y transformación de CNT EP y FLOPEC en S.A. mercantiles (modelo Banco del Pacífico).

---

## 2. Contrato de Interfaces (Simbiosis Industrial)

### Insumos Requeridos (Entradas)
- **Recaudación y Catastros:** Base tributaria y facturación electrónica → `SRI`; catastros cantonales → `GADs / AME`.
- **Ahorro Térmico/Eléctrico:** Desmantelamiento de contratos térmicos y subsidios (`+2,925 M USD`) → [`subsidios_electricos/SUMMARY.md`](../subsidios_electricos/SUMMARY.md).

### Entregables y Salidas
- **Liquidez Productiva y GADs:** Alivio por `-3 pp` IVA y fin de impuestos en pérdidas → `Hogares y Sector Productivo`; recaudación cantonal SM-IR (`512 M USD`) → `221 Municipios`.
- **Consolidación Fiscal:** Excedentes netos para extinguir el déficit → `CUT / MEF`.

---

## 3. Parámetros Técnicos Críticos Congelados (8 Ejes)

| # / Eje | Regla y Valores Congelados | Fuente |
| :--- | :--- | :--- |
| **1. Tarifa General IVA** | `12.0%` (`-3 pp` desde `15%`), liberando `1,230 M USD/año` al consumo y comercio. | [`Proyecto_Ley`](./Proyecto_Ley_Reforma_Fiscal_Tributaria.md) |
| **2. Sobretasa Municipal (SM-IR)** | `2.0%` sobre Base Imponible IR (base `24,800 M USD` → `496 M USD` + `16 M USD` RIMPE = `512 M USD`, paridad sobre `490 M USD` previos); tasa `0%` si utilidad `<= 0`. | [`Proyecto_Ley`](./Proyecto_Ley_Reforma_Fiscal_Tributaria.md) |
| **3. Escalamiento GLP** | `10.0%` anual compuesto desde `1.60 USD` hasta paridad `13.50 USD` (22 años), más `10.0%` post-paridad para infraestructura. | [`Memoria`](./Memoria_Tecnica_Economica.md) |
| **4. Cupo Antifraude GLP** | `1 cilindro/mes` por adulto (`1` cada `35–40 días` por hogar) con biometría fronteriza (ahorro `95.2 M USD` por 8M cilindros de contrabando) y captura comercial gradual. | [`Memoria`](./Memoria_Tecnica_Economica.md) |
| **5. Exención IVA Caja (3ra Edad/Disc.)** | Techo `2 SBU` (`920 USD/mes`) y `100 RBU` patrimonio; exención automática `0%` en POS vía WebService SRI solo alimentos/salud; ahorro **`275.0 M USD/año`** (`240 M` 3ra edad + `35 M` discapacidad). | [`Proyecto_Ley`](./Proyecto_Ley_Reforma_Fiscal_Tributaria.md) |
| **6. CNT S.A. y FLOPEC S.A.** | `100%` Sociedades Anónimas bajo Ley de Compañías y Código del Trabajo (modelo Banco del Pacífico), fuera de SERCOP (`100 M USD/año` FLOPEC; `60 M Y1 → 140 M Y3` CNT). | [`Proyecto_Ley`](./Proyecto_Ley_Reforma_Fiscal_Tributaria.md) |
| **7. Racionalización Drenajes** | Fin subsidio en bloque transporte (`+60 M USD`), venta/cese INMOBILIAR (`+20 M` OPEX + `350 M` capital), fin urea MAG (`+25 M USD`), "Medicina Cerca" MSP/IESS (`+120 M Y1 / +180 M Y3`) y peajes MTOP TAG (`+80 M Y1 / +180 M Y3`). | [`Memoria`](./Memoria_Tecnica_Economica.md) |
| **8. Domicilio Único Servicios** | `1` suministro preferencial por cédula (agua, saneamiento, residuos, luz) anclado al domicilio CNE/Registro Civil; ahorro **`65.0 M USD/año`**. | [`Proyecto_Ley`](./Proyecto_Ley_Reforma_Fiscal_Tributaria.md) |

---

## 4. Modelo Financiero, Fases y Rentabilidad

### Fases de Ejecución y CAPEX
*(Valores en USD)*

| Fase | Alcance Físico / Entregable | Duración | CAPEX (USD) |
| :--- | :--- | :--- | :--- |
| **Fase 1** | Interoperabilidad SRI-GADs para Sobretasa IR | 6 meses | 8.5 M USD |
| **Fase 2** | Sistema biométrico y control digital GLP en frontera | 6 meses | 6.3 M USD |
| **Fase 3** | Cupos nacionales GLP, receta digital, WebService `IVA 0%` y CNT/FLOPEC S.A. | 12 meses | 15.6 M USD |
| **TOTAL CAPEX** | Inversión tecnológica y operativa (incluye fricción `+30%`) | 24 meses | **30.4 M USD** |

### OPEX y Balance Fiscal Plurianual

$$
\Delta \text{Balance}_{Y1} = -4,500\text{ (Déficit Base)} - 1,230\text{ (IVA 12\%)} + 5,410.4\text{ (Medidas Y1)} = -319.6\text{ M USD}
$$

$$
\Delta \text{Balance}_{Y3} = -4,500\text{ (Déficit Base)} - 1,230\text{ (IVA 12\%)} + 6,585.0\text{ (Medidas Y3)} = +855.0\text{ M USD}
$$

- **OPEX Recurrente:** `4.5 M USD/año` (enlaces SRI-GADs, terminales biométricas y auditoría). *Cuello de botella:* contrabando fronterizo y nómina sindical CNT/FLOPEC.
- **Trayectoria Fiscal:** Año 1 reduce el déficit en **`92.9%`** (`-4,500` → **`-319.6 M USD`**); Año 3 logra superávit neto permanente de **`+855.0 M USD/año`**.

### Doble Métrica Obligatoria de Payback

$$T_{\text{payback}} = \frac{\text{CAPEX}}{\text{Flujo de Caja Neto Anual Después de Impuestos}}$$

1. **Payback Crudo (*Unshielded*):** Flujo neto Año 1 de `4,180.4 M USD` frente a `30.4 M USD` CAPEX → **`0.007 años (< 3 días)`**.
2. **Payback Acelerado (*Fast-Track*):** Sustitución 1:1 en COOTAD sin pasivos MEF vía Ley Económico-Urgente → **`Inmediato`**.

---

## 5. Bitácora de Decisiones y Descartes Clave

| Fecha | Alternativa Evaluada | Decisión | Pros | Contras / Trade-offs | Justificación Técnica |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 2026-11-15 | **Sobretasa Municipal al IR en `2.0%`** | **Aprobada** | Iguala recaudación previa (`496 M` vs `490 M`) | Mayor al `1.5%` inicial | El `1.5%` causaba déficit municipal de `177 M USD` (viola Art. 271 CRE). |
| 2026-11-15 | **Modelado Plurianual (`Y1: -319.6M / Y3: +855M`)** | **Aprobada** | Incorpora curva de aprendizaje y desfases | Sin superávit Día 1 | Evita positivismo naïve (Mandamiento 2). |
| 2026-11-15 | **Filtro `2.0 SBU` (`920 USD`) con Exención en Caja** | **Aprobada** | Corta `275 M` de abuso y protege al `92.8%` | Exige enlace POS | Supera proporcionalidad Art. 300 CRE y protege al `92.8%` vulnerable. |
| 2026-11-15 | **Fijar Umbral en `1.5 SBU` (`690 USD`) en lugar de `2.0 SBU`** | **Descartada** | Ahorro adicional `20 M USD` | Cae bajo Canasta Básica (`795 USD`) | Corte Constitucional lo declararía regresivo arriesgando toda la ley. |
| 2026-11-15 | **Exención Automática en Caja (`Tarifa 0%` POS)** | **Aprobada** | Evita que el anciano financie IVA | Exige WebService SRI | Elimina tramitación manual y pasivos acumulados. |
| 2026-11-15 | **Domicilio Único No Repetible en Servicios** | **Aprobada** | Corta subsidio en segundas viviendas | Cruce CNE/Reg. Civil | Ahorro de `65 M USD/año` contra fraudes de arriendo/jubilados. |
| 2026-11-15 | **Eliminar Devolución IVA a Discapacidad** | **Descartada** | Ahorro aparente `70 M` | Viola Arts. 47 y 11.8 CRE | Inconstitucionalidad absoluta sobre sector vulnerable. |
| 2026-11-15 | **FLOPEC S.A. bajo Modelo Privado (Banco Pacífico)** | **Aprobada** | Corta arbitrajes opacos en fletamentos | Resistencia sindical | Genera `100 M USD/año` limpios manteniendo propiedad pública. |
| 2026-11-15 | **Subsidio Transporte a Demanda vs. Bloque** | **Aprobada** | Elimina `60 M` fugas a cúpulas | Exige validadores | Evita paro nacional; tarjeta protege directo al usuario. |
| 2026-11-15 | **CNT S.A. con `140 M USD` en Año 1** | **Descartada** | Cifra optimista en papel | Costos transición laboral | En Año 1 aporta `60 M USD` reales; dividendos plenos en Año 3. |

---

## 6. Índice de Documentación Profunda

- **Memoria Técnica y Económica Auditada:** [`Memoria_Tecnica_Economica.md`](./Memoria_Tecnica_Economica.md)
- **Proyecto Legal Oficial:** [`Proyecto_Ley_Reforma_Fiscal_Tributaria.md`](./Proyecto_Ley_Reforma_Fiscal_Tributaria.md)
- **Parámetros YAML Calibrados:** [`reforma_fiscal_tributaria.yaml`](../../config/reformas/reforma_fiscal_tributaria.yaml)
- **Carpeta Histórico de Versiones:** [`historico/`](./historico/)
