# Self-audit with the 18 Guidelines for Human-AI Interaction

We audited our own design of the Plan de mejora against the 18 guidelines of Amershi et al. (2019), *Guidelines for Human-AI Interaction*, CHI 2019, following the six steps of the course guide.

Judgments follow an adaptation of the procedure in Amershi et al. (2019), which rated each example on a 5-point semantic differential. We use a categorical judgment per guideline (Meets, Partial, Does not meet, Not applicable), oriented to design decisions. Every Partial specifies what is met and what is not, and every Not applicable explains why the guideline is irrelevant to the audited feature.

## Step 1. What we audited

**Feature.** The Plan de mejora: after a result is published, Redo suggests up to three concrete actions for the next submission, built only from the rubric, the scores and the teacher's comment. It never changes the grade or writes to the teacher ([ai-feature.md](ai-feature.md)).

**Audited screens.** HD-06 v2 (result with the plan entry), HD-16 (the plan), HD-16a (why this suggestion), HD-16b (report a suggestion), HD-16c (suggestion removed), HD-16d (plan with little information), HD-16e (plan could not be generated), HD-16f (permission for reminders), HD-16g (plan updated), HD-13 v2 (teacher switch) and HD-04b (Novedades, where the feature is announced). The rest of the product is out of this audit; it is covered by the [heuristic evaluation](heuristic-evaluation.md) and the [accessibility review](accessibility-review.md).

## Step 2. Applicability

We went through the 18 guidelines before judging. All of them apply:

- **G3 applies** because the plan is offered at a specific moment of the journey (after a result), so its timing is a design decision.
- **G12 and G13 apply** because the plan persists between visits and receives feedback from the student.
- **G18 applies** because the plan is a new capability for students who already use Redo.

No guideline is marked Not applicable.

## Steps 3 and 4. Audit table (final design)

The column "Linked error" refers to the [error matrix](error-and-uncertainty.md). The last column shows the change made because of the audit and the judgment before and after it; "No change" means the first judgment stood.

| Guideline | Screen / flow | Judgment | Evidence | Linked error (matrix) | Design change and re-audit |
| :-- | :-- | :-: | :-- | :-- | :-- |
| G1 Make clear what the system can do | HD-06 v2, HD-16 | Meets | The entry card says what the plan is ("3 acciones concretas a partir de tu rúbrica y del comentario de la docente"). The note at the end of HD-16 says what the AI does not do ("La IA no cambia tu nota ni escribe a la docente por ti"). | E1 | No change. Meets. |
| G2 Make clear how well the system can do what it can do | HD-16 | Meets | The notice at the top says "Puede equivocarse: revisa cada acción". Action 3 carries the amber label "Confianza media · la docente no comentó este criterio". | E1, E2 | Confidence label per action added. Partial → Meets. |
| G3 Time services based on context | HD-06 v2 | Meets | The plan appears only as a card on a result screen, below the teacher's comment, and only when the course has a next assessment. It is never pushed as a notification, because stage 03 Receive is the most anxious moment of the journey. | — | No change. Meets. |
| G4 Show contextually relevant information | HD-16 | Meets | Each action names its criterion and score ("Justificación de decisiones · 15 de 30") and the subtitle shows the next submission and date ("se entrega el 28 oct"). | — | No change. Meets. |
| G5 Match relevant social norms | HD-16, HD-16b, HD-16c | Meets | Actions describe the work, not the student, and use "tú" like the rest of the app. HD-16b says the report is not sent to the teacher, and HD-16c thanks the student ("Gracias por avisar"). | — | No change. Meets. |
| G6 Mitigate social biases | HD-16 | Partial | **Met:** the plan uses only the rubric and the comment of this assessment; no name, gender, history or comparison with classmates. **Not met:** we have not verified that the wording is equally useful when the teacher writes short or harsh comments. | E1 | Kept as Partial. It is tested by Q5 and condition E of the [Wizard of Oz plan](wizard-of-oz-plan.md), with comments of different styles. |
| G7 Support efficient invocation | HD-06 v2, HD-16e | Meets | One tap on the card "Plan de mejora para la Entrega 2" opens the plan. "Reintentar" in HD-16e generates it again. | E3 | No change. Meets. |
| G8 Support efficient dismissal | HD-06 v2, HD-16 | Meets | The plan is opt-in: ignoring the card costs nothing and the teacher's feedback stays complete on HD-06 v2. Each action can be removed with "No es correcto". | E1 | No change. Meets. |
| G9 Support efficient correction | HD-16b, HD-16c | Partial | **Met:** a wrong action is removed in two taps and can be restored with "Deshacer". **Not met:** the student cannot edit the text of an action. | E1 | Kept as Partial by decision: an AI action edited by the student would look like the teacher's advice. Removal plus "Preguntar a la docente" is the correction path. |
| G10 Scope services when in doubt | HD-16, HD-16d | Meets | No action is written for criteria without data. With no teacher comment, HD-16d shows a warning, only one action and "Preguntar a la docente" as the main button. | E2 | Rule "no action without data" and HD-16d added. Partial → Meets. |
| G11 Make clear why the system did what it did | HD-16, HD-16a | Meets | Every action shows its source line ("Basado en: Alcance delimitado · 9 de 15 y comentario de la docente"). "¿Por qué?" opens HD-16a with the score and the exact sentence of the teacher's comment. | E1 | Source line moved from HD-16a to every action. Partial → Meets. |
| G12 Remember recent interactions | HD-16, HD-16g | Meets | Actions marked "Lo haré" stay marked when the plan is updated (HD-16g shows action 1 still selected). Removed actions stay removed. | E4 | No change. Meets. |
| G13 Learn from user behavior | HD-16b | Partial | **Met:** reports ("No calza con mi trabajo", "Contradice a la docente", "Es demasiado general") are stored to improve the instructions of the model. **Not met:** the plan does not adapt to each student over time. | E1 | Kept as Partial by decision: a plan that adapts to the student's taste could drift away from what the teacher asked. |
| G14 Update and adapt cautiously | HD-16g | Meets | The plan changes only when the teacher changes the score or the comment. HD-16g says why it changed ("Actualizamos tu plan porque la docente ajustó tu puntaje…") and keeps the actions the student had chosen. | E4 | Screen HD-16g added; before, the update was only described in the documentation. Partial → Meets. |
| G15 Encourage granular feedback | HD-16, HD-16b | Meets | Feedback is per action, not per plan: "Lo haré", "No es correcto" and the reason chosen in HD-16b. | E1 | No change. Meets. |
| G16 Convey the consequences of user actions | HD-16b, HD-16c, HD-16f | Meets | HD-16b says the report is not sent to the teacher. HD-16c confirms the removal. HD-16f lists each reminder and its date before adding them. | E1 | Reminders went straight to the calendar; HD-16f now asks first. Does not meet → Meets. |
| G17 Provide global controls | HD-13 v2 | Partial | **Met:** the teacher turns the plan on or off for each assessment with the switch "Plan de mejora con IA para estudiantes". **Not met:** the student has no global switch in her profile. | E1, E2 | Teacher switch added. Does not meet → Partial. The student switch (HD-11) has priority 3 and waits for the evaluation results. |
| G18 Notify users about changes | HD-04b | Meets | Novedades announces the new capability and what it does not do before the student meets it on a result. | E1 | Announcement added to Novedades. Does not meet → Meets. |

**Summary.** First audit: 8 Meets, 7 Partial, 3 Does not meet, 0 Not applicable. Final design: 14 Meets, 4 Partial, 0 Does not meet, 0 Not applicable. The four Partial judgments (G6, G9, G13, G17) are declared on purpose: two are design decisions (G9, G13) and two wait for the evaluation with users (G6, G17).

## Step 5. Priorities by cost of the error

We grouped the Partial and Does not meet judgments of the first audit by the error they enable. The priority comes from the cost for the student in the [error matrix](error-and-uncertainty.md), not from the number of guidelines.

| Priority | Error it enables (matrix) | Guidelines | Cost for the student | Decision |
| :-: | :-- | :-- | :-- | :-- |
| 1 | **E1** A wrong or invented suggestion looks as reliable as a correct one, and the student cannot see where it came from. | G2, G11 | Medium to high: she works on the wrong thing and can lose points again in the same criterion. | Fixed: confidence label and source line on every action. |
| 1 | **E1** A wrong suggestion becomes a reminder in her calendar without her deciding it. | G16 | Medium to high: the error is repeated by every reminder. | Fixed: HD-16f asks before adding reminders. |
| 1 | **E1** A wrong suggestion cannot be fixed, or the wording is worse for some comment styles. | G9, G6 | Medium to high. | G9 kept by decision (removal and "Deshacer" instead of editing). G6 moved to the evaluation plan. |
| 2 | **E2** With little data the plan still writes generic actions. | G10 | Medium: a false sense of having a plan. | Fixed: no action without data, and HD-16d. |
| 2 | **E4** The plan was built on a score the teacher already changed. | G14 | Medium: she fixes a criterion that was already reconsidered. | Fixed: HD-16g. |
| 3 | **E1, E2** Over time, students who do not trust the plan have no way to turn it off, are not told the feature exists, and the plan does not learn from them. | G17, G18, G13 | Low: lower trust and use of the plan; the teacher's feedback is never lost. | G18 fixed (Novedades). G17 fixed for the teacher only. G13 kept by decision. |

## Step 6. Changes in the final design

| Guideline | Change in the interface | Screen | Before → after |
| :-: | :-- | :-: | :-: |
| G2 | Label "Confianza media" in amber on actions not supported by a teacher comment. | HD-16 | Partial → Meets |
| G10 | No action is written for criteria without data; plan with little information. | HD-16, HD-16d | Partial → Meets |
| G11 | Source line on every action, and the exact sentence of the comment in "¿Por qué?". | HD-16, HD-16a | Partial → Meets |
| G14 | Notice of the update and actions already chosen kept. | HD-16g | Partial → Meets |
| G16 | Permission dialog that lists the reminders and their dates. | HD-16f | Does not meet → Meets |
| G17 | Teacher switch "Plan de mejora con IA para estudiantes". | HD-13 v2 | Does not meet → Partial |
| G18 | News item that presents the plan and its limits. | HD-04b | Does not meet → Meets |
| G6, G9, G13 | No change; reasons in the table above. | — | Partial → Partial |

## Reference

Amershi, S., Weld, D., Vorvoreanu, M., Fourney, A., Nushi, B., Collisson, P., Suh, J., Iqbal, S., Bennett, P. N., Inkpen, K., Teevan, J., Kikin-Gil, R., and Horvitz, E. (2019). Guidelines for Human-AI Interaction. *Proceedings of the 2019 CHI Conference on Human Factors in Computing Systems (CHI '19)*. ACM. https://doi.org/10.1145/3290605.3300233
