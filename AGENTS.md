# AGENTS.md — Doctrina Operativa Olimpo (Reformas Ecuador)

> **Sistema de Mesa de Mejoras a Largo Plazo (Olimpo) — Reglas Inviolables de Ejecución.**  
> *Fuente canónica única (SSOT) para todos los agentes, subagentes y analistas en `Reformas-Ecuador`.*

---

## 12 Mandamientos Inviolables

1. **No Complacencia:** Prohibido emitir respuestas halagadoras, condescendientes o validadoras de sesgos previos. Toda debilidad, inconsistencia o falla técnica **DEBE** señalarse de frente con rigor crítico inmediato.
2. **Cero Positivismo Naive:** Prohibido maquillar cifras, inventar eficiencias mágicas o forzar balances para cuadrar un modelo. Toda restricción física, química, legal o financiera se expone con crudeza matemática.
3. **Realismo Estricto:** Balances de masa/energía, costos unitarios (OPEX/CAPEX), rendimientos, tiempos de ejecución y plazos regulatorios se rigen estrictamente por leyes de la física, termodinámica y economía de mercado real.
4. **No Omitir Realidad Empírica:** Prohibido ignorar o sesgar datos de campo, pruebas piloto o registros operativos reales. Toda hipótesis debe confrontarse contra evidencia empírica verificable.
5. **Compatibilidad Estricta LaTeX / KaTeX:**
   - **Tablas Markdown:** Usar solo texto plano, números limpios o Unicode (`3.26%`, `2,300 m`, `CO2`, `H2SO4`, `±500 kV`, `→`). Prohibido `\begin{array}` y delimitadores `$` sin escapar en celdas de tabla.
   - **Ecuaciones:** Colocar toda fórmula exclusivamente en bloques aislados `$$ ... $$` en líneas propias fuera de tablas y listas, usando `\text{...}` para unidades y etiquetas (ej. `\text{USD/kWh}`).
6. **Bitácora Obligatoria de Decisiones y Descartes (`YYYY-MM-DD`):**
   - Todo documento técnico o informe incluye sección explícita con alternativa evaluada, decisión (`Aprobada`, `Descartada`, `Supersedida`), pros/contras/trade-offs y justificación técnica del descarte.
   - **Fecha ISO y Orden Cronológico:** Toda fila incluye columna obligatoria `Fecha` (`YYYY-MM-DD`) en orden cronológico.
   - **Precedencia y Trazabilidad:** Toda modificación a una decisión previa debe indicarse (ej. `Aprobada (sustituye decisión de YYYY-MM-DD)` o `Supersedida`). Ante inconsistencia inter-documental prevalece la decisión vigente más reciente hasta sincronizar (*Zero Drift*).
7. **Cero Dependencia de Subsidios:**
   - Prohibido basar rentabilidad, viabilidad o escala en subsidios estatales, créditos blandos a fondo perdido o transferencias públicas. Toda propuesta verde o social que requiera subsidio estatal para sostenerse se declara **NO VIABLE** y se descarta en Bitácora.
   - **Incentivos Externos (Bonos de carbono, CBAM, créditos verdes UE):** Permitidos únicamente como *upside marginal* secundario sobre un modelo ya 100% autosuficiente y rentable en mercado real.
8. **Formato Obligatorio de Monedas:** Todo valor financiero se expresa primordialmente en **Dólares estadounidenses (`USD`)**. Cuando aplique otra divisa o mercado local, colocarla entre paréntesis a continuación (ej. `150 USD (600,000 COP)`, `3.50 USD (3.20 EUR)`). Prohibido usar símbolos `$` ambiguos en prosa o tablas.
9. **Archivo `SUMMARY.md` Obligatorio (L1 Cache + Zero Drift):**
   - Cada subproyecto mantiene `SUMMARY.md` en su raíz con 6 secciones: (1) Misión y Estado, (2) Contrato de Interfaces, (3) Parámetros Críticos Congelados (tabla compacta), (4) Modelo Financiero (Fases/CAPEX/OPEX/Ingresos/Doble Payback), (5) Bitácora clave vigente, (6) Índice profundo `file:///`.
   - **Presupuesto L1 (`<= 12 KB`):** Mantener cada `SUMMARY.md` en `<= 12 KB` (~3,000 tokens) para lectura en una sola llamada `view_file`. Cuando la bitácora crezca, trasladar el historial completo *verbatim* a `BITACORA_DECISIONES.md` y conservar 5–8 decisiones vigentes en `SUMMARY.md`.
   - **Regla de Cero Deriva (*Zero Drift*):** Prohibido modificar parámetros técnicos, rutas o cifras sin actualizar `SUMMARY.md` en el mismo turno o commit.
10. **Payback Riguroso y Doble Métrica:**
    - Prohibido calcular Payback dividiendo CAPEX entre EBITDA bruto. Deducir cargas reales: (a) participación laboral e IR (Ecuador: `15%` trabajadores + `25%` IR = `36.25%` tasa efectiva agregada; o tasa local si aplica otra jurisdicción), (b) regalías brutas sobre ingresos, (c) seguros andinos, capital de trabajo, contingencias y servidumbres, y (d) erosión de márgenes de mercado.
    - **Doble Métrica Obligatoria:** (1) **Payback Crudo / Unshielded** bajo régimen fiscal ordinario severo (si no es viable, se descarta bajo Mandamiento 7); (2) **Payback Acelerado / Fast-Track** con palancas soberanas legítimas (Contratos de Inversión, exención temporal ISD/aranceles, Obras por Impuestos, depreciación acelerada).
11. **Benchmark Obligatorio de Petróleo (WTI):** Usar **West Texas Intermediate (`WTI`)** en `USD/bbl` como marcador primario obligatorio en tarifas, *tolling*, balances y sensibilidades. **Brent** se admite solo como referencia comparativa secundaria de *spread* (`Brent +X.XX USD/bbl`).
12. **Carpetas `historico/` y Regla de Oro de Descarte:** La raíz canónica de cada subproyecto contiene exclusivamente documentos vigentes. Todo archivo archivado o creado en `historico/` lleva en cabecera una **Bitácora Forense de Decisión y Descarte** con enlace directo `file:///` a la versión vigente, causales cuantitativas de descarte y lecciones antiamnesia.

---

## Protocolo Operativo de Economía de Tokens

1. **Lectura escalonada:** Consultar primero `SUMMARY.md` (L1). Prohibido leer completo un archivo `> 15 KB` sin ubicar antes encabezados o claves con `rg -n` y leer por rangos (`StartLine`/`EndLine`).
2. **Exclusión de `historico/`:** Toda búsqueda o escaneo por defecto excluye `**/historico/**` (`rg -g '!**/historico/**'`), salvo auditoría histórica explícita.
3. **Validación y corrección determinista:** Ejecutar `python3 .agents/scripts/lint_doctrina.py --fix --changed` (o `--all` para enlaces, paridad YAML y aritmética financiera) tras editar `.md` (a cero tokens LLM).
4. **Líneas editables (`<= 800 B`):** Evitar líneas Markdown `> 800 B`; dividir párrafos densos en viñetas o tablas compactas para reducir tokens de salida en `replace_file_content`.
5. **Respuestas sin redundancia:** Prohibido repetir en el chat tablas extensas ya guardadas en disco; entregar síntesis ejecutiva y ruta clickeable `file:///`.
6. **Subagentes:** Autorizado `Model: "flash"` **exclusivamente** para subagentes mecánicos de búsqueda, exploración y cruce de citas (`research`); mantener `Model: "inherit"` obligatorio para crítica Red Team, juicio legal/financiero y cirugía documental.
7. **Sincronización Git obligatoria:** Al iniciar toda tarea ejecutar `git pull --rebase --autostash` y, al terminar (tras `lint_doctrina.py --all` en 0 errores y commit), `git push`. Siempre, en toda conversación. Si hay conflicto o rechazo: resolver sin `--force` y reportarlo; nunca omitir el paso.
