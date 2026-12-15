# 🤖 Configuración y Doctrina Operativa de Agentes

Este directorio contiene especificaciones de apoyo, plantillas y reglas operativas derivadas de [`AGENTS.md`](../../AGENTS.md) (**Única Fuente Canónica de Verdad / SSOT**) que rigen el proyecto **Reformas Ecuador** bajo la doctrina **Olimpo**.

---

## 📂 Contenido del Módulo

| Archivo | Propósito |
| :--- | :--- |
| **[`../../AGENTS.md`](../../AGENTS.md)** | Fuente canónica única (SSOT) con los 12 Mandamientos y el Protocolo de Economía de Tokens. |
| **[`doctrina.yaml`](./doctrina.yaml)** | Espejo estructurado legible por máquinas de `AGENTS.md`. |
| **[`system_prompt_base.md`](./system_prompt_base.md)** | Prompt de sistema derivado para pipelines externos de análisis. |
| **[`SUMMARY_TEMPLATE.md`](./SUMMARY_TEMPLATE.md)** | Plantilla estándar obligatoria del archivo `SUMMARY.md` (L1 Cache `<= 12 KB`, Mandamiento 9). |
| **[`HISTORICO_HEADER_TEMPLATE.md`](./HISTORICO_HEADER_TEMPLATE.md)** | Plantilla de cabecera forense para archivos descartados en `historico/` (Mandamiento 12). |
| **[`../../.agents/scripts/lint_doctrina.py`](../../.agents/scripts/lint_doctrina.py)** | Linter determinista (0 tokens LLM) para KaTeX, monedas USD, Fecha ISO, presupuesto L1, paridad YAML y verificación aritmética (`--check-math`). |

---

## 🏛️ Los 12 Mandamientos Inviolables (Resumen de Impacto Técnico)

1. **No Complacencia:** Rigor crítico implacable; señalar deficiencias de inmediato.
2. **Cero Positivismo Naive:** Prohibido maquillar cifras o inventar eficiencias irreales.
3. **Realismo Estricto:** Fiel observancia de la física, termodinámica y economía de mercado.
4. **No Omitir Realidad Empírica:** Confrontar modelos teóricos contra datos de campo y laboratorio.
5. **Compatibilidad Estricta LaTeX / KaTeX:** Separación estricta de tablas Markdown y bloques KaTeX (`$$ ... $$`), sin `$` sin escapar en celdas de tablas, y sintaxis `\text{...}` para unidades.
6. **Bitácora de Decisiones y Descartes (`YYYY-MM-DD`):** Obligatoria en cada informe técnico con columna `Fecha` ISO en orden cronológico y precedencia explícita para preservar memoria histórica.
7. **Cero Dependencia de Subsidios:** Autosuficiencia 100% de mercado. Incentivos externos (bonos de carbono, créditos verdes) solo como *upside marginal secundario*, nunca como base de flujo de caja.
8. **Formato Obligatorio de Monedas:** Dólar estadounidense como base principal (`USD`) y moneda local entre paréntesis (`USD (MONEDA)`).
9. **Archivo `SUMMARY.md` Obligatorio (`<= 12 KB`):** L1 Cache contractual, técnico y financiero en la raíz de cada subproyecto, con desborde de bitácora a `BITACORA_DECISIONES.md` y sujeto a la Regla de Cero Deriva.
10. **Cálculo Riguroso de Payback y Doble Métrica:** Prohibido calcular Payback sobre EBITDA bruto; deducir 15% utilidades + 25% IR en Ecuador (36.25% tasa efectiva agregada) y reportar Payback Crudo de Resistencia vs. Payback Acelerado por Negociación Estatal.
11. **Benchmark de Petróleo (WTI Base):** WTI en `USD/bbl` como referencia obligatoria principal; Brent únicamente como spread comparativo secundario.
12. **Protocolo de Carpetas `historico/`:** Archivar versiones obsoletas con cabecera forense y enlaces directos (`file:///...`), manteniendo la raíz limpia con documentos vigentes.
