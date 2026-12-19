# Heuristic evaluation results and corrections

In the course workshop on heuristic evaluation, **Group 7** evaluated the complete Redo prototype (student and teacher sides) with Nielsen's 10 heuristics. Three evaluators listed problems individually, consolidated them into 13 problems, linked each one to a heuristic and rated severity and frequency from 0 to 4. Criticality is severity plus frequency.

The table shows the average of the three evaluators and what we changed in Figma.

| # | Problem found | Heuristic | Sev. | Freq. | Crit. | Correction in Figma | Screens |
| :-: | :--- | :--- | :-: | :-: | :-: | :--- | :-: |
| 2 | The publish button stays active with weights below 100 % and shows no warning. | Visibility of system status | 3,7 | 3,0 | **6,7** | The button is disabled until the weights add up to 100 %, and a warning says how much is missing ("Faltan 25 % para llegar al 100 %"). | HD-13 |
| 9 | An answered query cannot be opened to read the answer. | Consistency and standards | 3,3 | 3,0 | **6,3** | New screen with the student's message, the teacher's answer, the date and the result. Answered rows in Mis consultas open it. | HD-11c (new), HD-11b |
| 1 | "Total 100 %" does not match the sum of the weights (75 %) and does not say what is missing. | Visibility of system status | 2,7 | 3,0 | **5,7** | The indicator now reads "Suman 75 % de 100 %" in the warning color. | HD-13 |
| 6 | "Perfil" in the teacher tab bar goes to the profile choice instead of a teacher profile. | Consistency and standards | 3,7 | 2,0 | **5,7** | New teacher profile with the courses she manages, "Cambiar a perfil estudiante" and "Cerrar sesión". The tab now leads there. | HD-12c (new) |
| 8 | Sending a query shows no confirmation. | Visibility of system status | 2,7 | 3,0 | **5,7** | After "Enviar mensaje", Mis consultas opens with the notice "Tu consulta fue enviada a la Prof. Marcela Fuentes. Te avisaremos cuando responda." and the query as pending. | HD-09b (new) |
| 10 | There is no visible way to sign out. | User control and freedom | 3,7 | 2,0 | **5,7** | "Cerrar sesión" added to the student and teacher profiles. | HD-11, HD-12c |
| 12 | There are three ways to reach student queries from the teacher home. | Consistency and standards | 1,7 | 4,0 | **5,7** | Removed the "2 consultas nuevas" pill from the header. The section on the home and the "Mensajes" tab remain. | HD-12 |
| 7 | "Para la Entrega 2 · 50 %" does not say what the 50 % means. | Recognition rather than recall | 2,0 | 3,3 | **5,3** | The rows now read "Justificación · lograste 50 %" and "Alcance · lograste 60 %". | HD-06 |
| 13 | The teacher cannot tell whether a scheduled assessment has already happened. | Visibility of system status | 2,0 | 3,3 | **5,3** | The section is now "Próximas evaluaciones" and each row says how much time is left ("En 2 días · se carga al aplicarla"). | HD-12 |
| 3 | Scheduled assessments show the weekday and day but not the month. | Recognition rather than recall | 1,7 | 3,3 | **5,0** | The month is shown under the day (OCT, NOV) in the teacher agenda and in the student's upcoming assessments. | HD-05, HD-12 |
| 11 | Adjusting a score returns to the list without showing the change. | Consistency and standards | 2,7 | 2,3 | **5,0** | New confirmation screen: "Puntaje ajustado de 15 a 18 de 30. Valentina recibió tu respuesta." with the new score and "Antes 15 de 30". | HD-15b (new) |
| 4 | With "Pendientes" selected, answered queries are also listed. | Consistency and standards | 1,7 | 3,0 | **4,7** | With "Pendientes" selected, the "Respondidas" section is hidden. | HD-12b |
| 5 | The "Estudiante" option has a dark border and "Docente" a light one, although both do the same. | Aesthetic and minimalist design | 1,0 | 2,0 | **3,0** | Both options now have the same light border. | HD-03 |

**All 13 problems were corrected.** Group 7's top 5 (problems 9, 2, 11, 8 and 1) are covered by the first rows of the table and by HD-15b.

Four screens were added to solve these problems: **HD-09b** Consulta enviada, **HD-11c** Consulta respondida, **HD-12c** Docente: perfil and **HD-15b** Docente: puntaje ajustado.
