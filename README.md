# Redo

*Feedback on assessments that students actually use*

Documentation repository for the UX project of **Group 5** (HCI / UXD 2026-2, Initiative 03). **Redo** is a mobile app that gathers, in one place, the calendar of assessments, the rubrics and corrected tests, what to do differently in the next submission, and the student's progress, so that feedback is something students read, question and use to prepare their next assessment.

- **High-fidelity screens (Figma):** [Redo – HD screens](https://www.figma.com/design/cwB8ZiCmUKTIgNYHercjWv)
- **Clickable prototype (Figma):** [Redo – prototype](https://www.figma.com/proto/cwB8ZiCmUKTIgNYHercjWv/Redo?node-id=30-636&starting-point-node-id=30-636)

## Team

| Member | Role |
| --- | --- |
| Emilia Toro | Project Lead |
| Cristian Sandoval | Designer |
| Bastian Wenckhans | Analyst |

## Selected project

Feedback on assessments usually reaches students as a final grade, plus comments scattered across PDF files, spreadsheets and emails. Rubrics are published late or not at all, students cannot tell which criteria or questions cost them points, they do not know how their result compares with the course, and when they disagree with a correction they have no clear and respectful way to ask.

The challenge is to **close the feedback loop**: before an assessment, the student can see the rubric and prepare; after it, the student can see exactly where points were lost and why, knows what to do differently in the next submission, can place the result in context, and can send the teacher a precise query about a specific criterion or question. In the next rubric, the student sees the previous result per criterion, so improvement is visible.

### Main user story

> As a student who received a low grade, I need to see exactly which criterion or question cost me points, and why, so that I can prepare better for the next assessment and ask my teacher about any correction I do not understand.

### Design goal

Design an experience that connects **upcoming assessment → published rubric → corrected result → what to do differently → context (course average, highest, lowest) → progress over time → structured query to the teacher**, with a matching teacher side that publishes rubrics and tests, reviews them with correct answers and a final comment, and answers student queries.

The [project brief](docs/project-brief.md) develops the problem, the research findings, the scope and the questions to validate.

## Milestone 2: human-AI layer

In Milestone 2 we extend Redo with **one AI feature, the Plan de mejora**: on a graded result, Redo turns the rubric scores and the teacher's comment into at most three concrete actions for the next submission. Each action shows the criterion and the evidence it comes from, and the student can ask why, remove it or ignore the plan. The AI never grades, never writes to the teacher and never changes data.

| Deliverable | Document |
| :--- | :--- |
| AI feature, justified from the UX personas and the CJM | [ai-feature.md](docs/milestone-2/ai-feature.md) |
| Self-audit with the 18 Guidelines for Human-AI Interaction (Amershi et al.) | [hai-guidelines-audit.md](docs/milestone-2/hai-guidelines-audit.md) |
| Error and uncertainty matrix, with screens | [error-and-uncertainty.md](docs/milestone-2/error-and-uncertainty.md) |
| Autonomy contract | [autonomy-contract.md](docs/milestone-2/autonomy-contract.md) |
| Heuristic evaluation results and corrections | [heuristic-evaluation.md](docs/milestone-2/heuristic-evaluation.md) |
| Accessibility review (WCAG 2.1 AA) | [accessibility-review.md](docs/milestone-2/accessibility-review.md) |
| Evaluation plan for the AI behavior (Wizard of Oz) | [wizard-of-oz-plan.md](docs/milestone-2/wizard-of-oz-plan.md) |
| AI Usage Log, updated | [AI Usage Log](#ai-usage-log) |

### Changes after the Milestone 1 feedback

The feedback we received on Milestone 1 was the cross heuristic evaluation by Group 7. All 13 problems they found were corrected in Figma, and four screens were added to solve them (HD-09b, HD-11c, HD-12c, HD-15b). The full list, with the ratings and each correction, is in [heuristic-evaluation.md](docs/milestone-2/heuristic-evaluation.md).

| Area | Change |
| :--- | :--- |
| Teacher rubric (HD-13) | Weights that do not add up block publishing and say how much is missing. |
| Queries (HD-09b, HD-11b, HD-11c, HD-12b, HD-15b) | Confirmation after sending, answered queries can be opened, "Pendientes" shows only pending queries, and a score adjustment shows the old and new score. |
| Navigation (HD-11, HD-12, HD-12c) | Teacher profile with sign out, sign out on the student profile, one less way to reach queries from the teacher home. |
| Dates and labels (HD-05, HD-06, HD-12) | Month shown in every date, time left in the teacher agenda, "lograste 50 %" instead of "50 %". |
| Profile choice (HD-03) | Both profile options use the same border. |

## High-fidelity screens

The prototype has **33 screens** (390 px wide, mobile): the 15 screens of the three flows, 5 supporting screens added during the Milestone 1 review so that every visible control leads somewhere, 4 screens added in Milestone 2 to correct the heuristic evaluation, and 9 screens of the AI layer (plus a version of the teacher's rubric screen with the AI switch). It uses one design system (Plus Jakarta Sans; cobalt blue, warm off-white, ink, yellow and coral accents) and is fully clickable. The interface is in Spanish; the documentation is in English.

| ID | Screen (Figma name) | Actor | Purpose |
| :-: | :--- | :--- | :--- |
| HD-01 | [Bienvenida](https://www.figma.com/design/cwB8ZiCmUKTIgNYHercjWv?node-id=30-636) | All | Welcome and entry to the app. |
| HD-02 | [Iniciar sesión](https://www.figma.com/design/cwB8ZiCmUKTIgNYHercjWv?node-id=30-652) | All | Sign in with the institutional account. |
| HD-02b | [Recuperar contraseña](https://www.figma.com/design/cwB8ZiCmUKTIgNYHercjWv?node-id=72-637) | All | Request a reset link for the institutional account. |
| HD-03 | [Elegir perfil](https://www.figma.com/design/cwB8ZiCmUKTIgNYHercjWv?node-id=30-686) | All | Choose the student or the teacher profile. |
| HD-04 | [Inicio](https://www.figma.com/design/cwB8ZiCmUKTIgNYHercjWv?node-id=24-661) | Student | Next assessments and latest results. |
| HD-04b | [Novedades](https://www.figma.com/design/cwB8ZiCmUKTIgNYHercjWv?node-id=72-671) | Student | New feedback, corrected tests, published rubrics and answers (bell and "Ver todas"). |
| HD-04c | [Buscar](https://www.figma.com/design/cwB8ZiCmUKTIgNYHercjWv?node-id=72-830) | Student | Search assessments, criteria and teacher comments. |
| HD-05 | [Evaluaciones (calendario)](https://www.figma.com/design/cwB8ZiCmUKTIgNYHercjWv?node-id=24-787) | Student | Monthly calendar of assessments, with state per day. |
| HD-06 | [Detalle (rúbrica)](https://www.figma.com/design/cwB8ZiCmUKTIgNYHercjWv?node-id=24-1010) | Student | Grade, achievement, course average, points per criterion and **what to do differently in the next submission**. |
| HD-07 | [Detalle (prueba)](https://www.figma.com/design/cwB8ZiCmUKTIgNYHercjWv?node-id=25-292) | Student | Incorrect questions with the correct answer and the teacher's final comment. |
| HD-08 | [Próxima evaluación](https://www.figma.com/design/cwB8ZiCmUKTIgNYHercjWv?node-id=25-405) | Student | Published rubric of an upcoming assessment, with the previous result per criterion. |
| HD-09 | [Consultar una corrección](https://www.figma.com/design/cwB8ZiCmUKTIgNYHercjWv?node-id=25-542) | Student | Structured message to the teacher, anchored to a criterion or question. |
| HD-10 | [Mi avance](https://www.figma.com/design/cwB8ZiCmUKTIgNYHercjWv?node-id=26-414) | Student | Own grades vs. course average, highest and lowest; chart; biggest error. |
| HD-11 | [Perfil](https://www.figma.com/design/cwB8ZiCmUKTIgNYHercjWv?node-id=26-614) | Student | Student data, courses of the semester, switch to teacher profile. |
| HD-11b | [Mis consultas](https://www.figma.com/design/cwB8ZiCmUKTIgNYHercjWv?node-id=72-968) | Student | History of the student's queries, pending or answered ("Mensajes a docentes"). |
| HD-12 | [Docente: agenda](https://www.figma.com/design/cwB8ZiCmUKTIgNYHercjWv?node-id=27-498) | Teacher | Schedule of assessments and pending queries. |
| HD-12b | [Docente: mensajes](https://www.figma.com/design/cwB8ZiCmUKTIgNYHercjWv?node-id=72-1130) | Teacher | Inbox of student queries, pending and answered (tab "Mensajes"). |
| HD-13 | [Nueva evaluación y rúbrica](https://www.figma.com/design/cwB8ZiCmUKTIgNYHercjWv?node-id=27-618) | Teacher | Schedule an assessment; publish a rubric (criteria and weights, or file) or a test. |
| HD-14 | [Revisión de prueba](https://www.figma.com/design/cwB8ZiCmUKTIgNYHercjWv?node-id=27-705) | Teacher | Review a test with a correct-answers sheet and a final comment. |
| HD-15 | [Consulta de un estudiante](https://www.figma.com/design/cwB8ZiCmUKTIgNYHercjWv?node-id=27-838) | Teacher | Answer a student's query; the score can be adjusted once. |
| HD-09b | [Consulta enviada](https://www.figma.com/design/cwB8ZiCmUKTIgNYHercjWv?node-id=168-898) | Student | Confirmation after sending a query, with the query listed as pending. *(Milestone 2)* |
| HD-11c | [Consulta respondida](https://www.figma.com/design/cwB8ZiCmUKTIgNYHercjWv?node-id=168-992) | Student | The student's message, the teacher's answer, the date and the result of an answered query. *(Milestone 2)* |
| HD-12c | [Docente: perfil](https://www.figma.com/design/cwB8ZiCmUKTIgNYHercjWv?node-id=168-1166) | Teacher | Courses the teacher manages, switch to the student profile and sign out. *(Milestone 2)* |
| HD-15b | [Docente: puntaje ajustado](https://www.figma.com/design/cwB8ZiCmUKTIgNYHercjWv?node-id=168-1093) | Teacher | Confirmation of a score adjustment, with the old and new score. *(Milestone 2)* |

**AI layer (Milestone 2).** The screens of the Plan de mejora are described in [ai-feature.md](docs/milestone-2/ai-feature.md#3-screens): HD-06 v2 (result with the plan entry), HD-16 (the plan), HD-16a (why this suggestion), HD-16b (report a suggestion), HD-16c (suggestion removed), HD-16d (plan with little information), HD-16e (plan could not be generated), HD-16f (permission for reminders), HD-16g (plan updated after a score change) and HD-13 v2 (teacher switch for the plan).

The student navigates with a four-tab bar (Inicio, Evaluaciones, Progreso, Perfil) and the teacher with a three-tab bar (Agenda, Mensajes, Perfil). Since Milestone 2, the teacher "Perfil" tab opens the teacher profile (HD-12c).

### Gallery

<table>
<tr><td align="center" valign="top"><img src="images/hd/0a%20Bienvenida.png" width="170" alt="HD-01 Bienvenida"><br><sub>HD-01 Bienvenida</sub></td><td align="center" valign="top"><img src="images/hd/0b%20Iniciar%20sesi%C3%B3n.png" width="170" alt="HD-02 Iniciar sesión"><br><sub>HD-02 Iniciar sesión</sub></td><td align="center" valign="top"><img src="images/hd/0d%20Recuperar%20contrase%C3%B1a.png" width="170" alt="HD-02b Recuperar contraseña"><br><sub>HD-02b Recuperar contraseña</sub></td><td align="center" valign="top"><img src="images/hd/0c%20Elegir%20perfil.png" width="170" alt="HD-03 Elegir perfil"><br><sub>HD-03 Elegir perfil</sub></td><td align="center" valign="top"><img src="images/hd/1%20Inicio.png" width="170" alt="HD-04 Inicio"><br><sub>HD-04 Inicio</sub></td></tr>
<tr><td align="center" valign="top"><img src="images/hd/1b%20Novedades.png" width="170" alt="HD-04b Novedades"><br><sub>HD-04b Novedades</sub></td><td align="center" valign="top"><img src="images/hd/1c%20Buscar.png" width="170" alt="HD-04c Buscar"><br><sub>HD-04c Buscar</sub></td><td align="center" valign="top"><img src="images/hd/2%20Evaluaciones%20%28calendario%29.png" width="170" alt="HD-05 Evaluaciones"><br><sub>HD-05 Evaluaciones</sub></td><td align="center" valign="top"><img src="images/hd/3%20Detalle%20de%20evaluaci%C3%B3n%20%28r%C3%BAbrica%29.png" width="170" alt="HD-06 Detalle (rúbrica)"><br><sub>HD-06 Detalle (rúbrica)</sub></td><td align="center" valign="top"><img src="images/hd/4%20Detalle%20de%20evaluaci%C3%B3n%20%28prueba%29.png" width="170" alt="HD-07 Detalle (prueba)"><br><sub>HD-07 Detalle (prueba)</sub></td></tr>
<tr><td align="center" valign="top"><img src="images/hd/5%20Pr%C3%B3xima%20evaluaci%C3%B3n%20%28r%C3%BAbrica%20publicada%29.png" width="170" alt="HD-08 Próxima evaluación"><br><sub>HD-08 Próxima evaluación</sub></td><td align="center" valign="top"><img src="images/hd/6%20Consultar%20una%20correcci%C3%B3n.png" width="170" alt="HD-09 Consultar una corrección"><br><sub>HD-09 Consultar una corrección</sub></td><td align="center" valign="top"><img src="images/hd/7%20Mi%20avance.png" width="170" alt="HD-10 Mi avance"><br><sub>HD-10 Mi avance</sub></td><td align="center" valign="top"><img src="images/hd/8%20Perfil.png" width="170" alt="HD-11 Perfil"><br><sub>HD-11 Perfil</sub></td><td align="center" valign="top"><img src="images/hd/8b%20Mis%20consultas.png" width="170" alt="HD-11b Mis consultas"><br><sub>HD-11b Mis consultas</sub></td></tr>
<tr><td align="center" valign="top"><img src="images/hd/9%20Docente_%20agenda.png" width="170" alt="HD-12 Docente: agenda"><br><sub>HD-12 Docente: agenda</sub></td><td align="center" valign="top"><img src="images/hd/9b%20Docente_%20mensajes.png" width="170" alt="HD-12b Docente: mensajes"><br><sub>HD-12b Docente: mensajes</sub></td><td align="center" valign="top"><img src="images/hd/10%20Docente_%20nueva%20evaluaci%C3%B3n%20y%20r%C3%BAbrica.png" width="170" alt="HD-13 Nueva evaluación"><br><sub>HD-13 Nueva evaluación</sub></td><td align="center" valign="top"><img src="images/hd/11%20Docente_%20revisi%C3%B3n%20de%20prueba.png" width="170" alt="HD-14 Revisión de prueba"><br><sub>HD-14 Revisión de prueba</sub></td><td align="center" valign="top"><img src="images/hd/12%20Docente_%20consulta%20de%20un%20estudiante.png" width="170" alt="HD-15 Consulta de un estudiante"><br><sub>HD-15 Consulta de un estudiante</sub></td></tr>
</table>

**Milestone 2 screens** (heuristic corrections and AI layer):

<table>
<tr><td align="center" valign="top"><img src="images/hd/6b%20Consulta%20enviada.png" width="170" alt="HD-09b Consulta enviada"><br><sub>HD-09b Consulta enviada</sub></td><td align="center" valign="top"><img src="images/hd/8c%20Consulta%20respondida.png" width="170" alt="HD-11c Consulta respondida"><br><sub>HD-11c Consulta respondida</sub></td><td align="center" valign="top"><img src="images/hd/13%20Docente_%20perfil.png" width="170" alt="HD-12c Docente: perfil"><br><sub>HD-12c Docente: perfil</sub></td><td align="center" valign="top"><img src="images/hd/12b%20Docente_%20puntaje%20ajustado.png" width="170" alt="HD-15b Puntaje ajustado"><br><sub>HD-15b Puntaje ajustado</sub></td><td align="center" valign="top"><img src="images/hd/1b%20Novedades.png" width="170" alt="HD-04b Novedades (aviso IA)"><br><sub>HD-04b Novedades (aviso IA)</sub></td></tr>
<tr><td align="center" valign="top"><img src="images/hd/14%20Detalle%20con%20plan%20de%20mejora.png" width="170" alt="HD-06 v2 Detalle con plan"><br><sub>HD-06 v2 Detalle con plan</sub></td><td align="center" valign="top"><img src="images/hd/14b%20Plan%20de%20mejora%20%28IA%29.png" width="170" alt="HD-16 Plan de mejora"><br><sub>HD-16 Plan de mejora</sub></td><td align="center" valign="top"><img src="images/hd/14c%20Por%20qu%C3%A9%20esta%20sugerencia.png" width="170" alt="HD-16a ¿Por qué?"><br><sub>HD-16a ¿Por qué?</sub></td><td align="center" valign="top"><img src="images/hd/14d%20Reportar%20una%20sugerencia.png" width="170" alt="HD-16b Reportar"><br><sub>HD-16b Reportar</sub></td><td align="center" valign="top"><img src="images/hd/14e%20Sugerencia%20quitada.png" width="170" alt="HD-16c Sugerencia quitada"><br><sub>HD-16c Sugerencia quitada</sub></td></tr>
<tr><td align="center" valign="top"><img src="images/hd/14f%20Plan%20con%20poca%20informaci%C3%B3n.png" width="170" alt="HD-16d Poca información"><br><sub>HD-16d Poca información</sub></td><td align="center" valign="top"><img src="images/hd/14g%20No%20pudimos%20generar%20el%20plan.png" width="170" alt="HD-16e Error al generar"><br><sub>HD-16e Error al generar</sub></td><td align="center" valign="top"><img src="images/hd/14h%20Permiso%20para%20recordatorios.png" width="170" alt="HD-16f Permiso recordatorios"><br><sub>HD-16f Permiso recordatorios</sub></td><td align="center" valign="top"><img src="images/hd/14i%20Plan%20actualizado.png" width="170" alt="HD-16g Plan actualizado"><br><sub>HD-16g Plan actualizado</sub></td><td align="center" valign="top"><img src="images/hd/10b%20Publicar%20evaluaci%C3%B3n%20con%20plan%20de%20mejora.png" width="170" alt="HD-13 v2 Switch del plan"><br><sub>HD-13 v2 Switch del plan</sub></td></tr>
</table>

### Design system

All screens are built from one Figma library (page *Sistema de diseño*): color, spacing and radius variables, 13 text styles and reusable components. No screen uses a color or text size outside these tokens.

| Group | Tokens |
| :--- | :--- |
| **Brand** | `bg/brand` #2F52D6 · `bg/brand-tint` #DCE5FF · `bg/brand-soft` #EEF2FF · `text/brand` #2441AD |
| **Accents** | `accent/highlight` #F7D26B (title highlight, active tab) · `accent/highlight-soft` #FDF3D0 · `accent/coral` #C94A2C (incorrect answer, teacher identity; #FF7A59 before the accessibility review) · `accent/coral-soft` #FFE3D9 |
| **Neutrals** | `bg/app` #FAF8F3 · `bg/surface` #FFFFFF · `bg/subtle` #F3F0E8 · `text/primary` #161B2B · `text/secondary` #5F667B · `border/default` #E7E3D8 · `border/strong` #DADCE4 · `border/input` #7D8293 (input fields) |
| **Criterion states** | Achieved `success` #DDF3E7 / #1D7950 · Partial `warning` #FCEFD2 / #995F07 · Not achieved `danger` #FBE0DD / #B53A32 (text colors darkened in Milestone 2 to reach 4,5:1, see the [accessibility review](docs/milestone-2/accessibility-review.md)) |
| **Typography** | Plus Jakarta Sans. Title/Large Bold 32 · Title/Medium Bold 24 · Heading/Section Bold 18 · Card/Title Bold 16 · Body Regular/Medium 14 · Button/Label SemiBold 15 · Number/Large Bold 28 · Label/Small 12 · Label/XS 11 (minimum size in the app) |
| **Spacing and radius** | Spacing 4, 8, 12, 16, 20, 24, 32 px · Radius sm 8, md 12, lg 16, pill 999 · Screen margins 20 px |

**Components:** icon set (26 icons), `IconButton`, `Button` (Primary, Secondary, Soft), `StatusChip` (Logrado, Parcial, No logrado, Neutral), `FilterPill` (Selected, Default), `FormField`, `TabBar` (4 variants, one per active tab) and `TabBarDocente` (3 variants).

**States and patterns:** every criterion carries the same three-state icon and color (achieved, partial, not achieved) across HD-06, HD-08 and HD-13; correct and incorrect answers use blue and coral in HD-07 and HD-14; the title of each screen highlights its key word in yellow; the active tab is marked with a yellow pill; cards that lead to a detail end with a chevron.

| Style guide | Components |
| :-: | :-: |
| <img src="images/design-system/style-guide.png" width="420" alt="Redo style guide"> | <img src="images/design-system/components.png" width="300" alt="Redo components"> |

### Navigation flow

Every visible control leads to a screen. Dashed nodes are the supporting screens added in the Milestone 1 review. The diagram below also includes the screens added in Milestone 2. The image above shows the Milestone 1 flow.

![Navigation flow of the Redo screens](images/navigation-flow.png)

The same flow as an interactive diagram (rendered by GitHub):

```mermaid
flowchart TD
    A["HD-01 Bienvenida"] --> B["HD-02 Iniciar sesión"]
    B -->|"¿Olvidaste tu contraseña?"| B2["HD-02b Recuperar contraseña"]
    B --> C{"HD-03 Elegir perfil"}
    C -->|Student| D["HD-04 Inicio"]
    C -->|Teacher| M["HD-12 Docente: agenda"]
    D -->|"Bell / Ver todas"| D2["HD-04b Novedades"]
    D -->|Search| D3["HD-04c Buscar"]
    D --> E["HD-05 Evaluaciones (calendario)"]
    D --> F["HD-06 Detalle (rúbrica)"]
    D --> G["HD-07 Detalle (prueba)"]
    D --> J["HD-10 Mi avance"]
    D --> K["HD-11 Perfil"]
    D2 --> F
    D2 --> H
    D3 --> G
    E --> H["HD-08 Próxima evaluación"]
    F -->|"Para la Entrega 2"| H
    F --> I["HD-09 Consultar una corrección"]
    G --> I
    J --> F
    K -->|"Mensajes a docentes"| K2["HD-11b Mis consultas"]
    K2 --> I
    I --> K2
    K -->|"Cambiar a perfil docente"| M
    M --> N["HD-13 Nueva evaluación y rúbrica"]
    M --> O["HD-14 Revisión de prueba"]
    M -->|Mensajes| M2["HD-12b Docente: mensajes"]
    M2 --> P["HD-15 Consulta de un estudiante"]
    M --> P
    I -.->|query reaches the teacher| P
    N -.->|rubric becomes visible| H
    O -.->|corrected test becomes visible| G
    I -->|"Enviar mensaje"| I2["HD-09b Consulta enviada"]
    K2 -->|answered query| K3["HD-11c Consulta respondida"]
    P -->|"Ajustar puntaje"| P2["HD-15b Docente: puntaje ajustado"]
    M -->|"Perfil"| M3["HD-12c Docente: perfil"]
    M3 -->|"Cambiar a perfil estudiante"| D
    M3 -->|"Cerrar sesión"| B
    K -->|"Cerrar sesión"| B
    F -->|"Ver mi plan"| AI["HD-16 Plan de mejora (IA)"]
    AI -->|"¿Por qué?"| AI1["HD-16a ¿Por qué esta sugerencia?"]
    AI -->|"No es correcto"| AI2["HD-16b Reportar una sugerencia"]
    AI2 --> AI3["HD-16c Sugerencia quitada"]
    AI -->|"Agregar recordatorios"| AI6["HD-16f Permiso para recordatorios"]
    AI6 --> E
    AI -->|"Preguntar a la docente"| I
    F -.->|no teacher comment| AI4["HD-16d Plan con poca información"]
    F -.->|generation failed| AI5["HD-16e No pudimos generar el plan"]
    P2 -.->|score adjusted| AI7["HD-16g Plan actualizado"]
```

## UX Elements Architecture (Jesse James Garrett)

Each UX Research and design technique in the project is anchored to one of the five planes of Jesse James Garrett's *The Elements of User Experience*:

| Plane | Techniques | Deliverables | Objective |
| :--- | :--- | :--- | :--- |
| **1. Strategy** *(Estrategia)* | Semi-structured interviews (3 participants), thematic analysis, personas, Value Proposition Canvas. | [Research report](docs/user-research-interviews.pdf), [UX personas](docs/user-personas.pdf), [Value Proposition Canvas](docs/value-proposition-canvas-full.pdf), [Project brief](docs/project-brief.md) | Understand how feedback is received and used today, and define the value Redo offers. |
| **2. Scope** *(Alcance)* | Competitive and analogous benchmarking with annotated captures, ERIC matrix, definition of flows and boundaries. | [Benchmarking report](docs/benchmarking-report.pdf), [annotated captures](#annotated-captures), [Scope & UX elements](docs/scope-and-ux-elements.pdf) | Bound the solution to one core flow and two secondary flows, with a justification of what stays out. |
| **3. Structure** *(Estructura)* | Customer Journey Map, navigation flow, information architecture. | [Customer Journey Map](docs/Customer-Journey-Map.pdf), [navigation flow](#navigation-flow), journey-to-screen mapping | Organize how the student moves from knowing an assessment is coming to tracking progress. |
| **4. Skeleton** *(Esqueleto)* | Paper low-fi sketches, low-fi to HD evolution. | [Low-fi sketches and evolution](#5-low-fi-proposal-and-evolution-to-hd) | Define layout, hierarchy and controls of each screen. |
| **5. Surface** *(Superficie)* | HD prototype, design system, visual identity. | [Figma HD prototype](https://www.figma.com/design/cwB8ZiCmUKTIgNYHercjWv), [design system](#design-system) | Final look in Spanish: typography, color tokens, components and the Redo logo. |

*Detailed document:* [Scope delimitation, UX elements and journey-to-screen mapping](docs/scope-and-ux-elements.pdf).

## Completed activities

### 1. User research and UX personas

Three semi-structured interviews (two students and one teacher, 30–40 minutes each, with informed consent) were run in October 2026 and analysed thematically. The protocol, guide, participant summaries and findings are in the [User Research report](docs/user-research-interviews.pdf), and the findings are summarized in the [project brief](docs/project-brief.md). Each persona is built on one interview, and its goals, frustrations and needs come from what that participant reported:

| Persona | Based on | Field and role | Institution | Relation to Redo |
| --- | --- | --- | --- | --- |
| Valentina Rojas, 20 | P01-ENG | Computer engineering student, primary user. | Universidad de La Frontera | Sees where she lost points, places her grade in the course and asks about one criterion without sounding like a complaint. |
| Samon Baker, 21 | P02-DES | Graphic design student and intern, primary user. | INACAP | Knows what is coming, prepares with the published rubric and spots the mistake that costs him the most. |
| Martina Soto, 29 | P03-INS | University instructor in education, secondary user. | Universidad Católica de Temuco | Publishes each rubric once, answers queries that name the criterion and adjusts a score only deliberately. |

The three profiles are set in Temuco, Chile. The prototype is set in a single institutional environment (UFRO) to validate the interaction mechanics; the differences between personas inform needs, not institutional integration.

#### Valentina Rojas

![Valentina Rojas, computer engineering student at Universidad de La Frontera](ux-personas/1.png)

#### Samon Baker

![Samon Baker, graphic design student at INACAP and intern](ux-personas/2.png)

#### Martina Soto

![Martina Soto, instructor at Universidad Católica de Temuco](ux-personas/3.png)

- [View the PDF with the three UX personas](docs/user-personas.pdf).

### 2. Value Proposition Canvas

The canvas aligns the needs of the three personas with what Redo offers. Initial exploratory board: [original canvas](docs/value-proposition-canvas.pdf). Calibrated canvas: [Value Proposition Canvas and strategy brief](docs/value-proposition-canvas-full.pdf).

![Value Proposition Canvas of Redo](images/value_proposition.png)

| Persona | Customer jobs | Pains relieved | Gains created | Redo capability (screens) |
| :--- | :--- | :--- | :--- | :--- |
| **Valentina Rojas** *(primary)* | Understand where she lost points and ask about a correction she does not understand. | Receiving only a number; generic comments; not knowing how to ask without confrontation. | Seeing points per criterion, the correct answer and what to do next; asking with a message anchored to that criterion. | Rubric and test detail, query (HD-06, HD-07, HD-09, HD-11b) |
| **Samon Baker** *(primary)* | Prepare for upcoming assessments and see whether he is improving. | Learning the rubric after the assessment; no sense of where he stands. | Published rubric in advance with his previous result per criterion; comparison with course average, highest and lowest; biggest error. | Calendar, next assessment, progress (HD-04b, HD-05, HD-08, HD-10) |
| **Martina Soto** *(secondary)* | Publish rubrics and tests, give useful feedback and answer queries efficiently. | Repeated questions by email; rubrics scattered across files; unstructured queries. | One place to schedule, publish, review and answer, with the score adjustable once. | Teacher agenda, publish, review, answer (HD-12 to HD-15, HD-12b) |

### 3. Benchmarking

Exploratory and competitive benchmark of how educational and collaborative tools present assessments, rubrics and results. It includes an exploration protocol (five dimensions B1–B5 and five standard tasks T1–T5), annotated captures and teardowns of each tool, a comparison matrix, an ERIC matrix (Eliminate, Reduce, Raise, Create), an idea map that connects the patterns found to Redo's modules, and the clarifications and restrictions of the review.

* **Full report:** [Benchmarking report](docs/benchmarking-report.pdf).
* **Synthesis board:** [Benchmarking board](docs/Benchmarking.pdf).

![Benchmarking of feedback tools for students](images/benchmarking.png)

| Tool | Category | Key finding and contribution to the design |
| --- | --- | --- |
| Moodle (Campus Virtual UFRO) | Direct competitor | Rubric levels are highlighted, but comments sit in small cells and there is no course context. |
| Canvas LMS | Direct competitor | Criterion-level remarks and a grades view with course statistics; inspires the comparison in *Mi avance*. |
| Google Classroom | Direct competitor | Clear assessment list and due dates; feedback is separate from specific criteria. |
| Intranet UFRO | Baseline | Static grade display, no rubric and no way to ask about a grade. |
| Google Calendar | Analogous reference | Monthly grid with day markers; inspires the assessments calendar (HD-05). |
| Duolingo / Khan Academy | Analogous reference | Progress charts and review of wrong answers with the correct one; inspires HD-07 and HD-10. |

#### Annotated captures

Each capture shows the result view reviewed with the standard tasks. Green markers are strengths [+] and coral markers are gaps [−]; the number on the screenshot matches the note on the right. No third-party personal data appears in the captures.

| Moodle | Canvas LMS |
| :-: | :-: |
| ![Annotated capture of Moodle](images/benchmark/moodle.png) | ![Annotated capture of Canvas LMS](images/benchmark/canvas.png) |
| **Google Classroom** | **Intranet UFRO** |
| ![Annotated capture of Google Classroom](images/benchmark/classroom.png) | ![Annotated capture of Intranet UFRO](images/benchmark/intranet.png) |

The captures are generated from the raw screenshots in `images/benchmark/raw/` with `python tools/annotate_capture.py images/benchmark/annotations.json`, so the notes stay identical to the teardowns in the report.

#### Clarifications and restrictions

- **Not a usability test.** The review is an expert inspection by one analyst with the standard tasks T1–T5; it does not measure time, errors or satisfaction with users (planned for Milestone 2).
- **Single reviewer.** Observations reflect one walkthrough; the standard scenario and tasks reduce, but do not remove, that bias.
- **Configuration-dependent features.** Rubrics, statistics and comments in Moodle, Canvas and Classroom depend on how each teacher or institution configures them (◐ in the matrix). A gap may be a setting, not a missing feature.
- **Point in time.** Tools were reviewed in October 2026 and may change.
- **Analogous references.** Google Calendar, Duolingo and Khan Academy are reviewed only for the pattern adopted from them, not on all five dimensions.
- **Redo column.** "Redo (target)" in the matrix is the intended design, not an evaluated result.

### 4. Customer Journey Map

A single general journey in six stages, from knowing that an assessment is coming to tracking progress: **Know, Prepare, Receive, Understand, Ask, Track**. It includes scenario, expectations, actions, touchpoints, teacher actions, thoughts, emotional curve, pain points and opportunities.

![Customer Journey Map of the project](images/customer-journey-map.png)

* [Customer Journey Map PDF](docs/Customer-Journey-Map.pdf).

#### Journey-to-screen mapping

| Stage | What the student does | Emotional state | Screens | Teacher counterpart |
| :--- | :--- | :--- | :--- | :--- |
| **01 Know** | Checks which assessments are coming and when. | Uncertain | HD-04, HD-04b, HD-05 | Schedules the assessment (HD-12, HD-13). |
| **02 Prepare** | Reads the published rubric and the previous result per criterion. | Focused | HD-08 | Publishes criteria and weights, or a file (HD-13). |
| **03 Receive** | Opens the result and sees grade, achievement and course average. | Anxious | HD-04, HD-04b, HD-06, HD-07 | Reviews the test and writes a final comment (HD-14). |
| **04 Understand** | Sees points per criterion, or incorrect questions with the correct answer, and what to do differently next time. | Reassured | HD-06, HD-07 | — |
| **05 Ask** | Sends a structured message about a criterion or question and follows its state. | Hopeful | HD-09, HD-11b | Answers and may adjust the score once (HD-12b, HD-15). |
| **06 Track** | Compares own grades with the course and finds the biggest error. | Encouraged | HD-10, HD-11 | — |

### 5. Low-fi proposal and evolution to HD

The 15 screens of the three flows were first sketched on paper and digitized. The five supporting screens (HD-02b, HD-04b, HD-04c, HD-11b, HD-12b) were designed directly in HD during the review, reusing existing components.

<table>
<tr><td align="center" valign="top"><img src="images/low-fi/Bienvenida%200a.jpeg" width="170" alt="HD-01"><br><sub>HD-01</sub></td><td align="center" valign="top"><img src="images/low-fi/Iniciar%20Sesion%200b.jpeg" width="170" alt="HD-02"><br><sub>HD-02</sub></td><td align="center" valign="top"><img src="images/low-fi/Elegir%20Perfil%200c.jpeg" width="170" alt="HD-03"><br><sub>HD-03</sub></td><td align="center" valign="top"><img src="images/low-fi/Inicio%201.jpeg" width="170" alt="HD-04"><br><sub>HD-04</sub></td><td align="center" valign="top"><img src="images/low-fi/Evaluaciones%202%20%28Calendario%29.jpeg" width="170" alt="HD-05"><br><sub>HD-05</sub></td></tr>
<tr><td align="center" valign="top"><img src="images/low-fi/Detalle%20de%20Evaluacion%203%20%28Rubrica%29.jpeg" width="170" alt="HD-06"><br><sub>HD-06</sub></td><td align="center" valign="top"><img src="images/low-fi/Detalle%20de%20Evaluacion%204%20%28Prueba%29.jpeg" width="170" alt="HD-07"><br><sub>HD-07</sub></td><td align="center" valign="top"><img src="images/low-fi/Proxima%20Evaluacion%205.jpeg" width="170" alt="HD-08"><br><sub>HD-08</sub></td><td align="center" valign="top"><img src="images/low-fi/Consultar%20una%20Correccion%206.jpeg" width="170" alt="HD-09"><br><sub>HD-09</sub></td><td align="center" valign="top"><img src="images/low-fi/Mi%20Avance%207.jpeg" width="170" alt="HD-10"><br><sub>HD-10</sub></td></tr>
<tr><td align="center" valign="top"><img src="images/low-fi/Perfil%208.jpeg" width="170" alt="HD-11"><br><sub>HD-11</sub></td><td align="center" valign="top"><img src="images/low-fi/Docente%20Agenda%209.jpeg" width="170" alt="HD-12"><br><sub>HD-12</sub></td><td align="center" valign="top"><img src="images/low-fi/Docente%20Nueva%20Evaluacion%20y%20Rubrica%2010.jpeg" width="170" alt="HD-13"><br><sub>HD-13</sub></td><td align="center" valign="top"><img src="images/low-fi/Docente%20Revision%20de%20Prueba%2011.jpeg" width="170" alt="HD-14"><br><sub>HD-14</sub></td><td align="center" valign="top"><img src="images/low-fi/Docente%20Consulta%20de%20un%20Estudiante%2012.jpeg" width="170" alt="HD-15"><br><sub>HD-15</sub></td></tr>
</table>

#### Key elements of each low-fi screen

| Screen | What the sketch defined |
| :--- | :--- |
| HD-01 Bienvenida | Logo, name and tagline centered, one "Avanzar" button. |
| HD-02 Iniciar sesión | Email and password fields, "Ingresa" button and a password-recovery link. |
| HD-03 Elegir perfil | Two square cards, Estudiante and Docente, side by side. |
| HD-04 Inicio | Notification count, headline "Hace los comentarios mejoras", course chips and two recent-feedback cards with the grade; four-tab bar. |
| HD-05 Evaluaciones | Monthly calendar with marks per day and two boxes for upcoming assessments. |
| HD-06 Detalle (rúbrica) | Grade, achievement and course average in one row; criteria with a state mark, points and percentage; comments collapsed in a row. |
| HD-07 Detalle (prueba) | Grade, correct answers and course average; list of incorrect questions by number. |
| HD-08 Próxima evaluación | Date, modality and publication date; criteria with weight and a mark of the previous result; rubric file. |
| HD-09 Consultar una corrección | Assessment and criterion selectors, message box and "Enviar". |
| HD-10 Mi avance | Course selector, own and course averages, highest and lowest grade, comparison table and "Lo que más te costó". |
| HD-11 Perfil | Student data, courses with averages, "Mensajes a docentes" and "Cambiar a perfil docente". |
| HD-12 Docente: agenda | "Agendar evaluación", scheduled assessments and student queries; three-tab bar. |
| HD-13 Nueva evaluación | "Con rúbrica / Con prueba" switch, course, name, date, criteria with weights, file upload and "Publicar a estudiantes". |
| HD-14 Revisión de prueba | Uploaded test, answer sheet with correct and incorrect marks, question detail and "Publicar revisión". |
| HD-15 Consulta de un estudiante | Score, achievement and weight of the criterion, student message, reply box, "Mantener" and "Ajustar puntaje". |

#### Evolution: what changed from low-fi to HD and why

| Screen | Change from low-fi to HD | Reason (research finding or design principle) |
| :--- | :--- | :--- |
| HD-01 | "Avanzar" became "Comenzar"; the placeholder tagline became "Convierte cada comentario en una mejora" on the brand color. | "Avanzar" suggests a step inside a process; "Comenzar" fits a first screen. The tagline states the value proposition in one line. |
| HD-02 | Added "Usa tu cuenta institucional…" and a notice about accounts with more than one profile. | Students and TAs share one institutional account (P03); the notice prepares the profile choice in HD-03. |
| HD-03 | Two square icon cards became two list cards with a description of what each profile does, plus "Puedes cambiar de perfil cuando quieras desde Mi perfil". | An icon alone did not explain the difference between profiles; the description reduces the wrong choice. |
| HD-04 | Course chips with abbreviations (ISOFT, IOT) became full names with a state ("1 nueva", "Al día"); feedback cards now show a teacher comment excerpt and "Ver detalle"; added a progress summary card. | F1 (a number without a reason): the card shows *why* before the student opens it. F3 (no context): the summary card leads to Mi avance. |
| HD-05 | Legend "Revisado / Próxima / Hoy" became "Con feedback / Próxima / Hoy" with icons; upcoming boxes became a list with a countdown ("En 2 días"). | F6 (calendar by hand): the countdown answers "when" without reading the calendar. "Con feedback" names what the student will find. |
| HD-06 | Comments moved from a collapsed row to an open "Comentario final de la docente" card with "¿Algo no te cuadra? Escribe a la docente"; criteria show "15 de 30 puntos"; **added "Para la Entrega 2" with one concrete action per weak criterion**. | F1 and F4: a hidden comment is not read, and the query starts from the comment. The action block closes the loop asked by the initiative: which criterion failed and what to do differently. |
| HD-07 | Incorrect questions listed by number became question text, the student's answer and the correct answer. | F1 and the Duolingo pattern from the benchmark: a number of a question does not tell the student what was wrong. |
| HD-08 | The mark of the previous result became an explicit line "Tu Entrega 1: 50 %" under each criterion. | F2 and F3: the student prepares with the weak criteria in view, and can later see whether that criterion improved. |
| HD-09 | Added the subtitle "Tu mensaje le llega directo a la docente. Ella decide si ajusta el puntaje", a character counter and the list of previous queries. | F4: students hesitate to ask (P01). Stating who decides lowers the fear of sounding like a complaint. |
| HD-10 | Added a line chart of own grades vs. the course average above the comparison table. | F3: a trend is read faster than a table (Khan Academy pattern). |
| HD-11 | Data reorganized into avatar, data grid and course list with teacher names; "Cambiar a perfil docente" explains why it is available ("porque eres ayudante"). | Hierarchy: the sketch packed all data in one block. The explanation avoids confusion for students who are not TAs. |
| HD-12 | Brand header with the count of new queries; each scheduled assessment shows its state ("Rúbrica publicada", "Falta cargar la rúbrica", "Se carga después de aplicarla"). | F2 and F5: the teacher sees which rubric is still missing before students ask for it. |
| HD-13 | Weights became editable fields with a "Total 100 %" check and "Agregar criterio". | Prevents publishing a rubric whose weights do not add up, a common error the teacher would otherwise fix by email. |
| HD-14 | Answer marks became numbered circles colored by state, and the question detail became a "Correcta / Incorrecta" switch. | Faster review: the teacher sees the state of all answers at a glance and corrects one with a single tap. |
| HD-15 | Added "El estudiante recibe tu respuesta como notificación. Puedes cambiar el puntaje una sola vez." | P03: a score adjustment must be deliberate, not a negotiation. Making the rule visible supports that. |

**Milestone 1 review.** The five supporting screens were added because the HD screens showed controls without a destination (bell, search icon, "Ver todas", "¿Olvidaste tu contraseña?", "Mensajes a docentes" and the teacher tab "Mensajes"). They reuse existing components and add no feature outside the three flows.

## Delimitation of Scope

The scope is **everything built in the 20 HD screens**, organized in one core flow and two secondary flows, plus supporting screens.

### 1. Core flow: prepare, understand and improve a result
* **Actors:** student (Valentina, Samon) and teacher (Martina).
* **Steps:**
  1. The teacher schedules an assessment and publishes its rubric or test (HD-12, HD-13).
  2. The student sees it on the calendar and reads the rubric to prepare (HD-05, HD-08).
  3. After the assessment, the teacher reviews it with a correct-answers sheet and a final comment (HD-14).
  4. The student opens the result and sees points per criterion, or incorrect questions with the correct answer, the course average and what to do differently next time (HD-06, HD-07).
  5. In the next rubric, the student sees the previous result per criterion (HD-08), which shows whether that criterion improved.

Teacher screens are not an additional flow: they produce the content the student consumes in the same loop. Without a published rubric (HD-13) or a reviewed test (HD-14) there is nothing for the student to prepare with or understand.

### 2. Secondary flow 1: query a correction
* **Actors:** student and teacher.
* **Steps:** the student sends a message anchored to a criterion or question (HD-09) and follows its state (HD-11b); the teacher finds it in the inbox (HD-12b), answers and may adjust the score once (HD-15).

### 3. Secondary flow 2: follow progress
* **Actor:** student.
* **Steps:** the student reviews own grades against the course average, highest and lowest, a line chart and the biggest error (HD-10).

### 4. Supporting screens
Welcome, sign in, password recovery, profile choice, news, search and student profile (HD-01 to HD-03, HD-02b, HD-04b, HD-04c, HD-11), with the switch to the teacher profile. They are reached from controls already visible in the core screens and only list or reach content of the three flows.

### 5. Out of scope and why

| Feature | Decision | Justification |
| :--- | :---: | :--- |
| Evidence upload by the student | Excluded | The student side is view and ask: the research showed the need is understanding where points were lost and what to change, not submitting more work. Evidence that the feedback was used comes from the teacher instead: she publishes the rubric, writes one concrete action per weak criterion (HD-06, HD-13), and assesses the same criterion in the next submission, where the student sees the previous result next to it (HD-08). That assessment of the same criterion is the evidence. |
| Integration with the UFRO intranet or Moodle | Excluded | The prototype uses its own data to validate the interaction before tackling institutional APIs. |
| Free chat with the teacher | Excluded | Queries are structured and tied to a criterion or question, to avoid teacher overload and keep the context. |
| Final-grade calculator and full gradebook | Excluded | Institutional systems already compute averages; Redo compares results, it does not replace the gradebook. |
| AI features | One included in Milestone 2 | The Plan de mejora is designed, justified and audited in [docs/milestone-2](docs/milestone-2/ai-feature.md). Automated grading, an AI tutor chat and AI-written queries stay out: the grade is the teacher's decision and the query must be in the student's own words. |
| Teacher account settings | Excluded | Since Milestone 2 the teacher has a profile with her courses and sign out (HD-12c). Account settings do not affect the feedback loop. |
| Multi-institution synchronization | Excluded | The prototype assumes one institutional environment. |

## Traceability of design decisions

| Need or difficulty | Design response | Screens | Evidence to collect |
| --- | --- | :-: | --- |
| Not knowing what will be evaluated | Rubric published before the assessment. | HD-08 | The student can say what will be evaluated. |
| Receiving only a number | Points per criterion, or incorrect questions with the correct answer. | HD-06, HD-07 | The student identifies where points were lost. |
| Not knowing what to do differently | One concrete action per weak criterion, written by the teacher. | HD-06 | The student can name what to change in the next submission. |
| Not knowing whether a criterion improved | Previous result shown under each criterion of the next rubric. | HD-08 | The student compares the same criterion across submissions. |
| Not knowing where one stands | Course average, highest and lowest next to the result. | HD-06, HD-10 | The student places the result in the course. |
| Repeating the same mistakes | Biggest error highlighted in *Mi avance*. | HD-10 | The student names what to improve. |
| Not knowing how to question a correction | Structured message anchored to the criterion, with visible state. | HD-09, HD-11b | The student finds and uses the query. |
| Teacher overloaded with scattered queries | One place to schedule, publish, review and answer. | HD-12 to HD-15, HD-12b | The teacher answers a query without extra channels. |

## Proposed validation

The prototype is to be tested with students who have recently received graded feedback and with teachers who publish rubrics. A first test asks participants to find the next assessment, read its rubric, locate where they lost points, say what they would change in the next submission, send a query and read their progress.

| Dimension | Proposed indicator |
| --- | --- |
| Understanding | Share of participants who correctly identify where they lost points. |
| Use of feedback | Share who can name a concrete change for the next submission after reading HD-06. |
| Ease of use | Time, errors and help needed to complete each task. |
| Usefulness of preparation | Share who say the published rubric changes how they prepare. |
| Queries | Share who can send a structured query and teachers who can answer it without extra channels. |

Opening a comment does not show by itself that the feedback was used; in Redo, that evidence is the teacher's assessment of the same criterion in the next submission (HD-08). A better grade does not show by itself that the tool caused the improvement, which is what the tests above are meant to check. Numeric targets and sample sizes will be defined in Milestone 2.

## Status and next steps

| Activity | Status |
| --- | --- |
| Problem definition and user story | Completed. |
| User research and personas | Completed (personas revised to match the interviews). |
| Value Proposition Canvas, benchmarking, Customer Journey Map | Completed. |
| Benchmark annotated captures, clarifications and restrictions | Completed. |
| Scope and UX elements | Completed (revised in the Milestone 1 review). |
| Paper low-fi sketches and evolution to HD | Completed. |
| High-fidelity prototype in Figma (33 screens, clickable) | Completed (20 screens in Milestone 1, 13 added in Milestone 2). |
| AI Usage Log | Completed (see below). |
| Corrections from the heuristic evaluation (13 problems, 4 new screens) | Completed (Milestone 2). |
| AI feature, HAI self-audit, error matrix and autonomy contract | Completed (Milestone 2). |
| Accessibility review (WCAG 2.1 AA) and corrections | Completed (Milestone 2). |
| Evaluation of the AI behavior (Wizard of Oz) | Planned, see [wizard-of-oz-plan.md](docs/milestone-2/wizard-of-oz-plan.md). |

## AI Usage Log

**Tool:** Claude (Anthropic).
**Maintained by:** Cristian Sandoval (Designer)
**Scope of use:** This section covers the AI-assisted iteration of the HD interfaces, the use allowed in Milestone 1.

---

### 1. HD screens of the core flow (HD-04 to HD-08)
- **Who:** Cristian Sandoval (Designer) · **Tool:** Claude
- **Prompt:** "These are our HD screens and findings F1–F3. Suggest ways to show why a student lost points, without adding new screens."
- **Result:** Layout and wording options for 5 screens.
- **Decisions:**
  1. **Accepted** showing a comment excerpt on the home cards (HD-04), so the reason is visible before opening the result (F1).
  2. **Rejected** coloring the grade red or green in HD-06: P01 said a low grade already makes her anxious. The grade stays in brand blue; only criterion states use icons.
  3. **Corrected** the calendar legend: the AI proposed "Listo"; we used "Con feedback" (HD-05), because it tells the student what she will find.

### 2. HD screen of the query flow (HD-09)
- **Who:** Cristian Sandoval (Designer) · **Tool:** Claude
- **Prompt:** "Act as a student who is afraid of sounding rude to a teacher. Critique this query form."
- **Result:** 4 critique points.
- **Decisions:**
  1. **Accepted** adding "Ella decide si ajusta el puntaje" under the title, to lower the fear reported by P01.
  2. **Rejected** a free-text subject field: queries must stay tied to a criterion (F4).
  3. **Corrected** the suggested 1,000-character limit to 500, so messages stay short for the teacher (P03).

### 3. Teacher form validation (HD-13)
- **Who:** Cristian Sandoval (Designer) · **Tool:** Claude
- **Prompt:** "How can a teacher avoid publishing a rubric whose weights do not add up to 100 %?"
- **Result:** 2 validation patterns.
- **Decisions:**
  1. **Accepted** a live total next to the criteria ("Total 100 %").
  2. **Rejected** disabling the publish button without explanation: the teacher would not know what is wrong.
  3. **Corrected** the AI's generic validation message so it states how much is missing ("Faltan 25 %"), because a generic warning does not tell the teacher what to fix.

### 4. Visual review of all HD screens
- **Who:** Emilia Toro and Cristian Sandoval · **Tool:** Claude
- **Prompt:** "Check these screens against our design tokens: contrast, spacing and text that is cut."
- **Result:** A list of 6 issues.
- **Decisions:**
  1. **Accepted** two contrast fixes for text on the yellow highlight.
  2. **Rejected** replacing the yellow accent: it is part of the Redo identity.
  3. **Corrected** the spacing in HD-10 to 16 px instead of the suggested 12 px, to match our spacing scale.

### 5. Auto Layout in Figma (all HD screens)
- **Who:** Cristian Sandoval (Designer) · **Tool:** Claude, connected to our Figma file
- **General instruction:** Connect to our Figma file and apply Auto Layout to the cards and lists of the HD screens.
- **Result:** Claude applied Auto Layout directly in the Figma file (cards, lists and their spacing).
- **Decisions:**
  1. **Accepted** Auto Layout on cards and lists, so rows adapt to long criterion names instead of cutting the text.
  2. **Accepted** keeping every gap and padding on our spacing tokens (4–32 px) and the 20 px screen margins, so all 20 screens follow the design system.
  3. **Corrected** the resizing of some cards: Claude left them with a fixed width or "Hug contents", so they did not stretch to the 20 px screen margins. The designer set them to "Fill container" so every card keeps the same width across the 20 screens.

---

**Summary (HD interfaces):** 5 uses of AI, 14 decisions: 6 accepted, 4 rejected, 4 corrected. Changes to the screens were made by the team in Figma, except the Auto Layout setup (entry 5), which Claude applied through the Figma connection and the designer reviewed.

## Repository contents

```text
.
├── README.md
├── docs/
│   ├── project-brief.md
│   ├── user-research-interviews.pdf
│   ├── user-personas.pdf
│   ├── value-proposition-canvas-full.pdf
│   ├── value-proposition-canvas.pdf
│   ├── benchmarking-report.pdf
│   ├── Benchmarking.pdf
│   ├── Customer-Journey-Map.pdf
│   ├── scope-and-ux-elements.pdf
│   └── milestone-2/
│       ├── ai-feature.md
│       ├── hai-guidelines-audit.md
│       ├── error-and-uncertainty.md
│       ├── autonomy-contract.md
│       ├── accessibility-review.md
│       ├── heuristic-evaluation.md
│       └── wizard-of-oz-plan.md
├── ux-personas/                 # 1.png, 2.png, 3.png
├── images/
│   ├── hd/                      # 20 HD screens exported from Figma
│   ├── low-fi/                  # 15 digitized paper sketches
│   ├── benchmark/               # annotated captures, raw/ screenshots, annotations.json
│   ├── design-system/           # style guide and components
│   ├── navigation-flow.png      # rendered from navigation-flow.dot (Graphviz)
│   ├── value_proposition.png
│   ├── benchmarking.png
│   └── customer-journey-map.png
└── tools/
    └── annotate_capture.py      # builds the annotated benchmark captures
```

The documentation is in English; the app interface is in Spanish. This repository documents a UX proposal; it contains no runnable application, so there are no installation or run instructions.
