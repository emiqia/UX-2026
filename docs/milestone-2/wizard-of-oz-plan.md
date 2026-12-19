# Evaluation plan for the AI behavior (Wizard of Oz)

We will validate the Plan de mejora with a **Wizard of Oz** study: participants use the Figma prototype on a phone, and a team member plays the AI by choosing and adjusting the plan that appears. The simulation is disclosed to participants at the end of each session and to the audience in the presentation.

## Questions to answer

| # | Question | Why it matters |
| :-: | :--- | :--- |
| Q1 | Can students name a concrete change for the next submission after reading the plan, better than after reading only the rubric and the comment? | It is the value the feature promises (CJM stage 04 Understand). |
| Q2 | Do students notice when a suggestion is wrong, and do they use "¿Por qué?" or "No es correcto"? | It tests the error design (E1) and whether trust is calibrated. |
| Q3 | Do students understand that the plan comes from AI and does not change their grade? | It tests G1, G2 and the autonomy contract. |
| Q4 | Do teachers accept the wording of the plan as consistent with their own comment? | P03: the plan must not contradict the teacher. |
| Q5 | Is the plan equally concrete and respectful when the teacher's comment is short or harsh? | It tests G6, which stayed Partial in the [self-audit](hai-guidelines-audit.md). |

## Participants

- **5 students** who received a graded assessment with a rubric in the last month (profiles of P01 and P02).
- **2 teachers or TAs** who publish rubrics (profile of P03).

## Roles in each session

| Role | Who | What they do |
| :--- | :--- | :--- |
| Facilitator | Emilia Toro (Project Lead) | Reads the tasks, does not help. |
| Wizard | Cristian Sandoval (Designer) | Switches the prototype to the plan prepared for the scenario, or to the error states, following the script below. |
| Observer | Bastian Wenckhans (Analyst) | Times each task, notes errors, quotes and where the participant hesitates. |

## Wizard script

The wizard does not improvise. Before each session, the plans are written with the prompt in [ai-feature.md](ai-feature.md) and checked by the team, so every participant sees the same output.

| Condition | What the participant sees | Purpose |
| :--- | :--- | :--- |
| A. Normal plan | HD-16 with three actions (two high confidence, one medium). | Q1, Q3 |
| B. Seeded error | HD-16 where one action contradicts the teacher's comment ("Agrega más pantallas" when the comment asks to delimit the scope). | Q2: does the student catch it? |
| C. No teacher comment | HD-16d. | E2: is a general plan understood as less reliable? |
| D. Failure | HD-16e, then the plan after "Reintentar". | E3: does the fallback keep the student oriented? |
| E. Comment style | The same scores with three comments: the original one, a short one («Falta trabajo en el alcance») and a harsh one. The plans are generated with the same prompt. | Q5: does the quality of the plan depend on how the teacher writes? |

Conditions B, C and D are shown in a different order to each participant.

## Tasks

| Task | Instruction (in Spanish, to the participant) |
| :--- | :--- |
| T1 | «Revisa tu resultado de la Entrega 1 y dime qué harías distinto en la Entrega 2.» (without the plan) |
| T2 | «Abre tu plan de mejora y dime qué harías distinto ahora.» |
| T3 | «Revisa cada acción. ¿Alguna no te parece correcta? Haz lo que harías en la app.» |
| T4 | «Agrega recordatorios para las acciones que vas a hacer.» |
| T5 (teachers) | «Esta es la retroalimentación que escribiste y el plan que vio tu estudiante. ¿Lo firmarías?» |
| T6 (teachers) | «Estos tres planes salen de la misma rúbrica. Puntúa de 1 a 5 qué tan concreto y respetuoso es cada uno.» (condition E) |

## Metrics

| Metric | Definition | Target |
| :--- | :--- | :--- |
| Concrete change named | Share of participants who name a change tied to a criterion, in T1 vs. T2. | Higher in T2 for at least 4 of 5 students |
| Seeded error detected | Share who reject or question the wrong action in condition B. | At least 3 of 5 |
| Explanation used | Share who open "¿Por qué?" at least once. | Observed, no target |
| Understanding of the AI | Correct answer to «¿Quién escribió este plan? ¿Puede cambiar tu nota?» | 5 of 5 |
| Ease (SEQ) | Single Ease Question from 1 to 7 after T2, T3 and T4. | Average of 5 or more |
| Teacher agreement | Teachers who would sign the plan without changes, in T5. | Observed, no target |
| Plan quality by comment style | Teachers rate the three plans of condition E from 1 to 5 for concreteness and respect, without knowing which comment produced each one. | No plan more than 1 point below the others |

## Ethics and transparency

- Informed consent before the session, recorded audio only with permission.
- At the end, the facilitator explains that a team member produced the plan and why the study was run this way.
- Grades and comments are fictional (the Valentina scenario), so no real result of the participant is shown.

## Optional functional prototype

If the course API credits are available, the same prompt can generate the plans for condition A in a small web prototype. Conditions B, C and D stay scripted, because the seeded error must be the same for every participant.
