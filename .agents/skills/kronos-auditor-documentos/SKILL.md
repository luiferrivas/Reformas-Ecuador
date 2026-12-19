---
name: kronos-auditor-documentos
description: >-
  Auditoría forense Red Team por niveles (express, estandar, redteam_cierre) con
  Fase 0 en Python, 6 Principios Anticomplacencia, 10 Trampas Industriales y
  sincronización inter-documental (umbral configurable, 97% def.).
---

# Sistema Forense Multi-Agente (`kronos-auditor-documentos`)

Orquesta auditorías técnicas, legales y financieras con rigor hostil y economía de tokens, aplicando [`references/rubrica_forense.md`](./references/rubrica_forense.md) y los 12 Mandamientos de [`AGENTS.md`](../../../AGENTS.md).

---

## ⚙️ Parámetros y Niveles de Auditoría

- **Umbral:** `UMBRAL_OBJETIVO = 97%` por defecto (o `X%` solicitado: `80%` exploratorio, `90%` anteproyecto, `98%+` cierre).
- **Límite de Ciclos:** `max_rounds = 2` (Fiscal ↔ Cirujano). Si no converge tras 2 rondas, detener y reportar bloqueantes al usuario.

| Nivel | Cuándo Usarlo | Flujo Ejecutado | Modelo |
| :--- | :--- | :--- | :--- |
| **`express`** | Ediciones puntuales o ajustes acotados | Fase 0 Python + revisión dirigida de secciones editadas + contraste `SUMMARY.md` y YAML | `inherit` roles críticos (`flash` opcional solo cruce citas) |
| **`estandar`** *(def.)* | Auditoría técnica/financiera normal | Fase 0 Python + `kronos_fiscal_hostil` + `kronos_cirujano_documental` (máx. 2 rondas) + cruce inter-doc | `inherit` obligatorio críticos (`flash` solo `research`) |
| **`redteam_cierre`** | Hito mayor o cierre pre-legislativo | Igual a `estandar` + `kronos_auditor_ciego` en contexto limpio (sin diff) + barrido completo inter-doc | `inherit` obligatorio críticos (`flash` solo `research`) |

---

## 🔍 Fase 0 Obligatoria: Preflight Determinista (0 Tokens LLM)

Ejecutar antes de invocar subagentes o leer documentos extensos completos:

```bash
python3 .agents/scripts/lint_doctrina.py --traps --check-math <archivo1.md> <archivo2.md>
python3 .agents/scripts/lint_doctrina.py --outline [--outline-depth 2] <archivo_grande.md>   # mapa L<ini>-<fin> bytes !N(>800 B); luego view_file por rango
```

- Detecta mecánicamente violaciones de **Mandamiento 5** (`$` / `\begin{array}` en tablas), **Mandamiento 6** (`Fecha` `YYYY-MM-DD`), **Mandamiento 8** (`$` monetario en prosa), **Mandamiento 9** (`SUMMARY.md` > 12–14 KB), aritmética financiera/CAPEX/balances (`--check-math`) y trampas léxicas (*fácilmente, óptimo, se asume, aprovechando la sinergia, garantizado, marginal*).
- Ejecutar también scripts periciales propios del subproyecto si existen (`verificacion_pericial.py`, `Modelo_Costo_Bus_Urbano.py`).

---

## 🏛️ Subagentes Dinámicos (`define_subagent` / `invoke_subagent`)

| Rol | Permisos | Misión y Disciplina de Tokens |
| :--- | :--- | :--- |
| **Orquestador** *(sesión)* | Lectura/Escritura + Subagentes | Corre Fase 0, fija nivel/umbral, entrega rutas y rangos (`rg -n`) y consolida el cierre. |
| **`research`** *(apoyo mecánico opcional, `Model: "flash"`)* | Solo Lectura | **Exclusivo** para rastreo de archivos, conteos y cruce mecánico de citas/cifras en Fase Final. **Prohibido** emitir veredicto Red Team, juicio legal/financiero o editar documentos. |
| **`kronos_fiscal_hostil`** *(`Model: "inherit"` oblig.)* | Lectura + Python | Lee [`references/rubrica_forense.md`](./references/rubrica_forense.md). Audita **proposiciones sustantivas** (cuantitativas, técnicas, legales, financieras; omite prosa conectora), verifica en Python, formula 3 vectores letales y calcula Score Anillos O + Confianza. |
| **`kronos_cirujano_documental`** *(`Model: "inherit"` oblig.)* | Lectura/Escritura + Python | Opera solo sobre hallazgos reprobados y rangos `StartLine`/`EndLine`. Recalcula con fricción entrópica (`+30%` a `+50%`) y edita cumpliendo Mandamientos 5, 6 y 9. |
| **`kronos_auditor_ciego`** *(`redteam_cierre`, `Model: "inherit"` oblig.)* | Lectura + Python | Contexto limpio (sin historial del Fiscal). Ataca el documento completo bajo peor escenario (sin diff), validando triangulación multimodal y coherencia vertical. |

---

## 🔄 Fase Final: Consistencia Inter-Documental (Zero Drift)

1. **Contraste Canónico (excluir `**/historico/**`):** Comparar métricas contra `SUMMARY.md` y `BITACORA_DECISIONES.md` del subproyecto (**Mandamiento 9**), `config/reformas/<subproyecto>.yaml` (claves vía `rg -n`), los `SUMMARY.md` vinculados por interfaz (y `Kronos_Master_Plan.md` solo si existe).
2. **Matriz Cruzada:** `| Variable / Parámetro | Valor Doc Auditado | Valor Doc Relacionado | Archivo en Conflicto | Veredicto y Fuente Canónica |` *(persistir matrices extensas en `.md` del repo)*.
3. **Sincronización:** Alinear documentos divergentes, YAML y `SUMMARY.md` (`<= 12 KB`, desbordando bitácora a `BITACORA_DECISIONES.md`) y correr `python3 .agents/scripts/lint_doctrina.py --changed --check-doctrina`.

---

## 🔄 Flujo Resumido

```mermaid
flowchart TD
    A["Solicitud (express | estandar | redteam_cierre; Umbral 97% def.)"] --> B["Fase 0: lint_doctrina.py --traps + Scripts Python"]
    B --> C{"¿Nivel == express?"}
    C -- "Sí" --> D["Revisión dirigida + Contraste SUMMARY.md / YAML"]
    C -- "No" --> E["Fase 1: kronos_fiscal_hostil (rubrica_forense.md)"]
    E --> F{"¿Score >= UMBRAL y Confianza >= UMBRAL?"}
    F -- "No (máx 2 rondas)" --> G["Fase 2: kronos_cirujano_documental"]
    G --> E
    F -- "Sí" --> H{"¿redteam_cierre?"}
    H -- "Sí" --> I["Fase 3: kronos_auditor_ciego (Contexto Limpio)"]
    I -- "Falla" --> G
    I -- "Pasa" --> J["Fase 4: Consistencia Inter-Doc + Zero Drift SUMMARY.md"]
    H -- "No" --> J
    D --> J
```
