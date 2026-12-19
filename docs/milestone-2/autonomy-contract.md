# Autonomy contract

The Plan de mejora suggests. It can also take a few small actions inside Redo. This contract says, for each action, whether the system **does it alone**, **does it and notifies**, **asks for permission** or **never does it**. The level depends on two questions: how much a mistake costs the student, and whether it can be undone.

| Action | Level | Cost of an error | Reversible | Justification | Screen |
| :--- | :--- | :--- | :-: | :--- | :-: |
| Generate the plan when the student taps "Ver mi plan" | **Does it alone** | Low: it is advice next to the real feedback. | Yes | The student asked for it. Asking again would add a step with no benefit. | HD-06 v2 → HD-16 |
| Order the actions by points lost | **Does it alone** | Low | Yes | Ordering changes no data. The source line lets the student check it. | HD-16 |
| Remove an action after "No es correcto" | **Does it and notifies** | Low | Yes, "Deshacer" | The student started it. The notice confirms what happened and allows undoing it. | HD-16b → HD-16c |
| Regenerate the plan after the teacher changes the score or comment | **Does it and notifies** | Medium: an old plan would be misleading. | Yes | Keeping a stale plan costs more than updating it. The notice explains why it changed. | HD-16g |
| Add reminders for the actions to the calendar | **Asks for permission** | Medium: unwanted reminders become noise. | Yes, but it affects the calendar | The calendar belongs to the student. HD-16f lists each reminder and date before adding them. | HD-16f |
| Open a query with the criterion already selected | **Asks for permission** (the student taps "Preguntar a la docente") | Low | Yes | It only opens HD-09. The student still writes and sends the message herself. | HD-16 → HD-09 |
| Mark an action as done ("Lo haré") | **Never does it** | Medium: the student would think she covered something she did not. | — | Only the student knows what she did. | HD-16 |
| Send a message to the teacher | **Never does it** | High: it speaks for the student. | No | Interview finding F4: students fear sounding like a complaint. Their own words must reach the teacher. | — |
| Change a score, a grade or a rubric | **Never does it** | High | No | Grades are the teacher's decision (Milestone 1 scope). | — |
| Show the plan to the teacher or to classmates | **Never does it** | High: privacy and pressure. | No | The plan is personal advice. It is not part of the record of the course. | — |

## Who controls what

| Actor | Control |
| :--- | :--- |
| **Student** | Opens the plan or ignores it. Removes actions, undoes the removal, marks "Lo haré", accepts or declines reminders. |
| **Teacher** | Turns the plan on or off for each assessment (HD-13 v2). Her comment and her own actions are the source the plan must follow. |
| **Redo (AI)** | Writes at most three actions and orders them. Never acts on grades, messages or other people. |
