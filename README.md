# Reformas Ecuador 🇪🇨

Iniciativas legislativas, decretos ejecutivos y memorias técnico-económicas para la modernización fiscal y energética del Ecuador.

> **Inicio rápido para agentes:** Lee [`AGENTS.md`](./AGENTS.md) y consulta primero el `SUMMARY.md` (L1 Cache) de cada subproyecto antes de abrir documentos extensos.

---

## ⚡ 1. Subsidios Eléctricos (`LOSPEE`)

Reestructuración tarifaria sin subsidios cruzados: hidro amortizada a hogares (`200/250 kWh/mes`), soberanía alimentaria (`500/800 kWh/mes`, agroindustria interna `~85 GWh/mes`), salud RPIS, educación fiscal y riego sin pico/CNMB (`P1 = 841.5 GWh/mes`), `P2` (`193–241`: Transp. `P2-1`, Agua `P2-2` BCE+`#2 Valle A 0.060`+*Clawback*), `P3` y Régimen General monotónico (`AV2 0.122 < AV1 0.132 < MT 0.157 < BT 0.190`). Fija `1C-Híbrida` (`5/4/3%→8%` `50/50`, `0%` comb., piso BT `0.102` / MT `0.082`, fin Tarifa Dignidad `0.04`, Colchón M1 `600–750 M`), `100 kWh/mes` marginal 3ra edad/discapacidad (`<= 2.5 SBU`), débito BCE `SCI/SPI`, Net Billing `70/30` (sin NMC/NCA), Valle A–D (`0%` subs., VE `0.085–0.102 BT`) + Pico Dinámico *Day-Ahead* `15:00`, Galápagos `v5.4 Salida 1` (`0.120 USD/kWh`, EPR 25a), Blindaje `v5.2/M0`, Fideicomiso `M1`, permisología `M2`, `REIEE v2` (`M3`) y SAPG LED. **CAPEX:** `254.50 M USD` | **Liberación:** `2,605–3,575 M USD/año`.

- **L1 y Bitácora:** [`SUMMARY.md`](./proyectos_ley/subsidios_electricos/SUMMARY.md) | [`BITACORA_DECISIONES.md`](./proyectos_ley/subsidios_electricos/BITACORA_DECISIONES.md) | [`historico/`](./proyectos_ley/subsidios_electricos/historico/)
- **Documentos:** [Proyecto de Ley](./proyectos_ley/subsidios_electricos/Proyecto_Ley_Subsidios_Electricos_Ecuador.md) | [Memoria Técnica](./proyectos_ley/subsidios_electricos/Memoria_Tecnica_Economica.md) | [Memoria Competitividad](./proyectos_ley/subsidios_electricos/Memoria_Tecnica_Competitividad_y_Optimizacion.md) | [Auditoría Política](./proyectos_ley/subsidios_electricos/Auditoria_Politica_y_Optimizacion_Electrica.md) | [Decisiones v4/v5](./proyectos_ley/subsidios_electricos/Decisiones_Correcciones_y_Retos_v4.md) | [Plan Trabajo](./proyectos_ley/subsidios_electricos/Plan_Trabajo_Modernizacion_Electrica.md) | [Galápagos](./proyectos_ley/subsidios_electricos/Transitoria_Especial_Galapagos.md) | [Placa 220V](./proyectos_ley/subsidios_electricos/Especificacion_Tecnica_Placa_Induccion_HeavyDuty_220V.md) | [YAML](./config/reformas/subsidios_electricos.yaml)

---

## 🛢️ 2. Subsidios a Combustibles

Estrategia modular por Ley Tributaria (`Art. 66 LORTI` `+135 M USD/año`, GNL *Open Access* `0%` arancel/ISD 15a/IVA) y Decretos Ejecutivos: remoción `100%` diésel camaronero (`+75 M`), **GLP Variante A** (`+10%`/año limpio 15 kg sin CUEN nacional; paridad inmediata a granel/cadenas `>50 cil./mes` + franja 40 km + `>=1,000` micro-bodegas), D.308 5a, pesca artesanal AIS, CFEC (`+5%/-3%`; GLP `+10%/-3%`), diésel `C2–C3S3` (`BCE T+5`), buses con adhesión voluntaria GAD y fideicomiso por ley (`215 M/a` 5a) y cláusula escoba `100%` WTI. **CAPEX:** `116.20 M USD` | **Alivio Base:** `+401.51 → +623.00 M/a` (**Ampliado:** `+622.01 → +2,513.00 M/a`).

- **L1 y Bitácora:** [`SUMMARY.md`](./proyectos_ley/subsidios_combustibles/SUMMARY.md) | [`BITACORA_DECISIONES.md`](./proyectos_ley/subsidios_combustibles/BITACORA_DECISIONES.md) | [`historico/`](./proyectos_ley/subsidios_combustibles/historico/)
- **Normativa y Fórmulas:** [Proyecto de Ley](./proyectos_ley/subsidios_combustibles/Proyecto_Ley_Subsidios_Combustibles.md) | [Decretos Ejecutivos](./proyectos_ley/subsidios_combustibles/Decretos_Ejecutivos_Combustibles.md) | [Fórmulas CFEC](./proyectos_ley/subsidios_combustibles/Formulas_Estabilizacion_Por_Combustible_Sin_Subsidios_Cruzados.md)
- **Análisis y Modelos:** [Costos Buses](./proyectos_ley/subsidios_combustibles/Analisis_Buses_Costos_y_Tarifa_Sin_Subsidio.md) | [Modelo Bus `.py`](./proyectos_ley/subsidios_combustibles/Modelo_Costo_Bus_Urbano.py) | [Memoria Técnica](./proyectos_ley/subsidios_combustibles/Memoria_Tecnica_Economica_Combustibles.md) | [Balance Hoy](./proyectos_ley/subsidios_combustibles/Balance_Subsidios_Dinamicos_Hoy.md) | [YAML](./config/reformas/subsidios_combustibles.yaml)
- **Rural y Riesgos:** [Micro-Bodegas GLP](./proyectos_ley/subsidios_combustibles/Estrategia_Red_Microbodegas_GLP_y_Protocolo_2FA_CUEN.md) | [Cocina Dual](./proyectos_ley/subsidios_combustibles/Modelo_Cocina_Dual_Induccion_y_Red_Depositos_Rurales.md) | [Viabilidad 220V](./proyectos_ley/subsidios_combustibles/Auditoria_Viabilidad_Induccion_220V_y_Microbodegas.md) | [Matriz Riesgos](./proyectos_ley/subsidios_combustibles/Matriz_Riesgos_Integrales_y_Estrategias_Mitigacion.md) | [Hoja Ruta CONAIE](./proyectos_ley/subsidios_combustibles/Critica_Forense_Resistencia_CONAIE_y_Hoja_Ruta_Secuencial.md)

---

## 💼 3. Reforma Fiscal, Patrimonio e IVA/GLP

Retorno IVA `15% → 12%` (`1,230 M USD`), derogatoria Patente y `1.5` por mil sustituidos por **`SM-IR 2.0%`** (`512 M USD` a 221 municipios), exención `0%` IVA en caja a 3ra edad/discapacidad (`<= 2 SBU`, `275 M`), domicilio único (`65 M`) y CNT/FLOPEC S.A. **CAPEX:** `30.4 M USD` | **Balance Fiscal:** `-319.6 M` (A1) → `+855.0 M USD/año` (A3).

- **L1 y Docs:** [`SUMMARY.md`](./proyectos_ley/reforma_fiscal_tributaria/SUMMARY.md) | [Proyecto de Ley](./proyectos_ley/reforma_fiscal_tributaria/Proyecto_Ley_Reforma_Fiscal_Tributaria.md) | [Memoria Técnica](./proyectos_ley/reforma_fiscal_tributaria/Memoria_Tecnica_Economica.md) | [YAML](./config/reformas/reforma_fiscal_tributaria.yaml)

---

## 🏛️ Trámite Constitucional y Gobernanza IA

- **Trámite:** Constitución (Arts. 133, 135, 136, 285, 286, 301, 313–315) y LOFL ante CAL, Comisión de Desarrollo Económico y Pleno de la Asamblea Nacional, más Decretos Ejecutivos, COMEX y ARCH.
- **Doctrina Única (SSOT):** [`AGENTS.md`](./AGENTS.md) | **Auditoría:** [`kronos-auditor-documentos`](./.agents/skills/kronos-auditor-documentos/SKILL.md)
- **Linter y Hook:** [`lint_doctrina.py`](./.agents/scripts/lint_doctrina.py) | [`.agents/hooks.json`](./.agents/hooks.json)
- **Configuración:** [`config/general.yaml`](./config/general.yaml) | [`config/agentes/`](./config/agentes/)
