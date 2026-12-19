# Error and uncertainty design

The Plan de mejora can be wrong. We designed how each error looks to the student, how much it costs her and what Redo does about it. The general rule: **the rubric, the score and the teacher's comment are always visible and always win over the plan.**

## Error matrix

| # | Error of the AI system | Type | Cost for the student | Designed response | Screens |
| :-: | :--- | :--- | :--- | :--- | :-: |
| E1 | **Wrong or invented suggestion.** The plan suggests something that does not match the work or contradicts the teacher (for example, it asks for more screens when the teacher asked for less). | Incorrect output (false positive, hallucination) | **Medium to high.** The student spends time on the wrong thing and may lose points again in the same criterion. | Every action shows its source. "¿Por qué?" shows the exact sentence of the teacher's comment, so the student can check it. "No es correcto" removes the action, asks for the reason and offers "Deshacer". The teacher's own actions are never replaced. | HD-16, HD-16a, HD-16b, HD-16c |
| E2 | **Not enough information.** The teacher left no comment, or a criterion lost points but is not mentioned. The plan can only guess from the score. | Uncertainty (low confidence) | **Medium.** A generic action ("Revisa este criterio") gives a false sense of having a plan. | The plan writes actions only for criteria that lost points, labels them "Confianza media" and, when there is no comment at all, shows a warning, fewer actions and "Preguntar a la docente", which opens HD-09 with the criterion selected. | HD-16 (action 3), HD-16d |
| E3 | **The plan cannot be generated.** No connection, a timeout or the model answers SIN_INFORMACION. | System failure | **Low.** The student loses the plan, but not the feedback. | A clear message ("No pudimos generar tu plan"), "Reintentar", and the teacher's own "Para la Entrega 2" shown below as fallback, so the screen is never empty. | HD-16e |
| E4 | **Outdated plan.** The teacher adjusts the score after a query (HD-15), and the plan was built on the old score. | Stale output | **Medium.** The plan may push the student to fix a criterion that the teacher already reconsidered. | Redo regenerates the plan when the score or comment changes and notifies it at the top of the plan ("Actualizamos tu plan porque la docente ajustó tu puntaje en Justificación de decisiones. Mantuvimos las acciones que marcaste con «Lo haré»."). Actions already marked "Lo haré" are kept if they still apply. | HD-16g |

## How the student can tell an AI suggestion from the teacher's feedback

| Element | Teacher's feedback | AI suggestion |
| :--- | :--- | :--- |
| Label | "Comentario final de la docente", "Indicado por la docente" | Chip "Sugerido por IA" with a sparkle icon |
| Color | Neutral cards, criterion state colors | Light blue (`bg/brand-tint`) |
| Can be removed | No | Yes ("No es correcto") |
| Changes the grade | Only through a query (HD-15) | Never |

## Uncertainty language

| Situation | Text in the interface |
| :--- | :--- |
| Always, at the top of the plan | "Redo armó este plan con IA a partir de tu rúbrica y del comentario de la docente. Puede equivocarse: revisa cada acción." |
| Action based only on the score | "Confianza media · basado en: Presentación · 6 de 10 · la docente no comentó este criterio" |
| No teacher comment | "La docente aún no deja un comentario. Este plan se basa solo en tus puntajes y puede ser general." |
| Failure | "No pudimos generar tu plan. Mientras tanto, esto es lo que indicó la docente." |
