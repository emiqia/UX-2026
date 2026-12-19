# AI feature: Plan de mejora

Redo adds **one** AI feature in Milestone 2: the **Plan de mejora** (improvement plan). When a student opens a graded result that has a next assessment in the same course, Redo can turn the rubric scores and the teacher's final comment into **at most three concrete actions** for the next submission. Each action names the criterion and the evidence it comes from.

The feature does not grade, does not predict grades, does not contact the teacher and does not change any data. It only suggests. The student decides what to do with each suggestion.

## 1. Why this feature

### From the UX personas

| Persona | Need from Milestone 1 | How the plan answers it |
| :--- | :--- | :--- |
| **P01 Valentina Rojas** (primary) | Wants to see where she lost points and what to change, without having to ask. | The plan converts "15 de 30" and a long comment into a short list of things to do, each tied to the criterion that cost points. |
| **P02 Samon Baker** (primary) | Wants to prepare with the rubric and spot his costliest mistake. | Actions are ordered by points lost and linked to the next rubric, so he starts with the criterion that matters most. |
| **P03 Martina Soto** (secondary) | Wants to publish each rubric once and stop repeating the same explanation. | She keeps writing her own comment. The plan rephrases it into actions per criterion, so she does not write one action per student. She can turn the plan off for any assessment. |

### From the Customer Journey Map

The plan improves stage **04 Understand** and connects it to stage **02 Prepare** of the next cycle.

- In Milestone 1, the low point of the journey is **03 Receive** (anxiety when only a number appears) and the recovery happens in **04 Understand** (HD-06, HD-07).
- The recovery depends on the block "Para la Entrega 2", which the teacher writes by hand. Interview finding **F5** (teacher overload) shows that this block will often be short, generic or missing.
- The plan fills that gap: it gives every student concrete next steps even when the teacher had time for only one general comment, and it hands the student over to **02 Prepare** with the next rubric in view.

### Why AI is the right medium

- **The input is unstructured text.** Teacher comments are free text of different length and style. Turning them into actions per criterion requires reading and rephrasing language, which rules cannot do well.
- **The output must be personal.** Each student has a different mix of scores and comments. Writing a personal plan for 40 students is exactly the repeated work that F5 describes.
- **The cost of a wrong suggestion is bounded.** The plan is advice next to the real feedback, not a decision. The rubric, the score and the teacher's comment stay visible and remain the source of truth (see the [error matrix](error-and-uncertainty.md)).
- **A non-AI alternative was considered.** A fixed tip per criterion ("Revisa la rúbrica de este criterio") was rejected because it repeats the rubric and does not use the teacher's comment, which is the information students say they do not act on (F1).

## 2. Intelligent behavior

### Inputs

| Input | Source in Redo |
| :--- | :--- |
| Criteria, points obtained and maximum points | Corrected rubric (HD-06) |
| Teacher's final comment | "Comentario final de la docente" (HD-06) |
| Teacher's own actions, if any | "Para la Entrega 2" (HD-06) |
| Criteria and weights of the next assessment | Published rubric (HD-08) |

No other data is used: no grades from other courses, no data from other students, no personal information.

### Output

- **Up to three actions**, ordered by points lost weighted by the criterion's weight in the next rubric.
- Each action has a **title** (an imperative, at most 8 words), **one sentence of detail** and a **source line** ("Basado en: Justificación de decisiones · 15 de 30 y comentario de la docente").
- Each action has a **confidence level**:
  - **High:** the criterion lost points and the teacher's comment mentions it.
  - **Medium:** the criterion lost points, but the comment does not mention it. The action is labeled "Confianza media".
  - **No action:** the criterion has no data or full points. The plan does not invent advice for it.

### Rules the model must follow

1. Never contradict the teacher's comment or her own actions. If they exist, the plan starts from them.
2. Never mention a criterion that is not in the rubric.
3. Never predict a grade or promise an improvement.
4. Never judge the student ("Te faltó esfuerzo"). Describe the work, not the person.
5. Write in Spanish, in a respectful and direct tone, using "tú".

### When it appears

- The plan is offered only on a result screen (HD-06 v2) and only if the course has a next assessment. It is never pushed as a notification.
- It is generated when the student taps **"Ver mi plan"**, not before.
- It updates only when the teacher changes the score or the comment, and Redo says so (see the [autonomy contract](autonomy-contract.md)).

### Example (the scenario in the prototype)

Valentina got 4,2 in Entrega 1. Justificación de decisiones 15 de 30, Alcance delimitado 9 de 15, Presentación 6 de 10. The teacher wrote: *"El flujo es claro y la interfaz es consistente. Falta respaldar con evidencia las decisiones de navegación y delimitar mejor el alcance."*

| # | Action | Source | Confidence |
| :-: | :--- | :--- | :--- |
| 1 | **Respalda cada decisión con un hallazgo.** En cada decisión de navegación, cita el hallazgo de las entrevistas que la justifica y la página donde está. | Justificación de decisiones · 15 de 30 and the comment | High |
| 2 | **Escribe qué queda fuera del alcance.** Agrega una sección corta con lo que no incluye tu propuesta y por qué lo dejaste fuera. | Alcance delimitado · 9 de 15 and the comment | High |
| 3 | **Ensaya la presentación con tiempo.** Practica una vez completa y ajusta para no pasarte del tiempo asignado. | Presentación · 6 de 10, not in the comment | Medium |

### Prompt sketch (for the Wizard of Oz script and a later prototype)

```text
You help a university student use the feedback of one assessment.
Input: rubric criteria with points obtained and maximum, the teacher's final comment,
the teacher's own actions (may be empty) and the criteria of the next assessment.
Write at most 3 actions in Spanish, using "tú". For each action give: title (max 8 words),
one sentence of detail, the criterion it comes from and its points, and confidence:
"alta" if the teacher's comment mentions the criterion, "media" if it does not.
Do not write actions for criteria with full points or without data.
Never contradict the teacher, never predict grades, never judge the student.
If there is not enough information for any action, answer only: SIN_INFORMACION.
```

## 3. Screens

| ID | Screen (Figma name) | Purpose |
| :-: | :--- | :--- |
| HD-06 v2 | [14 Detalle con plan de mejora](https://www.figma.com/design/cwB8ZiCmUKTIgNYHercjWv?node-id=182-1021) | Result screen with the entry card "Plan de mejora para la Entrega 2 · Sugerido por IA". |
| HD-16 | [14b Plan de mejora (IA)](https://www.figma.com/design/cwB8ZiCmUKTIgNYHercjWv?node-id=182-1149) | The plan: transparency notice, three actions with source and confidence, "¿Por qué?", "No es correcto", "Lo haré", reminders and "Preguntar a la docente". |
| HD-16a | [14c ¿Por qué esta sugerencia?](https://www.figma.com/design/cwB8ZiCmUKTIgNYHercjWv?node-id=182-1342) | Explanation sheet: the criterion score and the sentence of the teacher's comment that the action comes from. |
| HD-16b | [14d Reportar una sugerencia](https://www.figma.com/design/cwB8ZiCmUKTIgNYHercjWv?node-id=182-1454) | The student says what is wrong (does not fit my work, contradicts the teacher, too general, other). |
| HD-16c | [14e Sugerencia quitada](https://www.figma.com/design/cwB8ZiCmUKTIgNYHercjWv?node-id=182-1565) | The plan without the reported action and a notice with "Deshacer". |
| HD-16d | [14f Plan con poca información](https://www.figma.com/design/cwB8ZiCmUKTIgNYHercjWv?node-id=182-1664) | Plan when the teacher left no comment: warning, fewer actions, invitation to ask the teacher. |
| HD-16e | [14g No pudimos generar el plan](https://www.figma.com/design/cwB8ZiCmUKTIgNYHercjWv?node-id=182-1765) | Generation failure: retry, and the teacher's own "Para la Entrega 2" shown as fallback. |
| HD-16f | [14h Permiso para recordatorios](https://www.figma.com/design/cwB8ZiCmUKTIgNYHercjWv?node-id=182-1884) | Dialog that asks before adding reminders to the calendar. |
| HD-16g | [14i Plan actualizado](https://www.figma.com/design/cwB8ZiCmUKTIgNYHercjWv?node-id=185-1483) | The plan after the teacher adjusted a score: notice of the update, the new score in the source line and the action already marked "Lo haré" kept. |
| HD-13 v2 | [10b Publicar evaluación con plan de mejora](https://www.figma.com/design/cwB8ZiCmUKTIgNYHercjWv?node-id=182-2035) | Teacher switch "Plan de mejora con IA para estudiantes", on by default. |

## 4. Out of scope for the AI layer

| Idea | Decision | Reason |
| :--- | :--- | :--- |
| Automated grading | Excluded | The grade is the teacher's decision. |
| Chat with an AI tutor | Excluded | It would compete with the teacher's feedback and break the anchored-query rule of Milestone 1. |
| AI that writes the query to the teacher | Excluded | The student's voice must reach the teacher. "Preguntar a la docente" only opens HD-09 with the criterion selected. |
| Predicting the next grade | Excluded | It cannot be validated and would increase the anxiety of stage 03 Receive. |
