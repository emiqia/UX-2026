# Accessibility review (WCAG 2.1, level AA)

We reviewed the complete Redo prototype, including the AI layer, against the WCAG 2.1 success criteria that apply to a mobile interface at the design stage. Contrast ratios were calculated from the color tokens of the design system, so every screen that uses a token shares its result. The review found two failures and two partial results; all of them were corrected in Figma (section 3), and the table shows the result before and after the corrections.

**Scale:** ✅ Pass · ◐ Partial · ✗ Fail · — Cannot be checked in a Figma prototype.

## 1. Results by criterion

| Criterion | Before → after | Evidence |
| :--- | :-: | :--- |
| 1.1.1 Non-text content | ◐ → ✅ | Icons always come with a visible label in the tab bars and in the lists. Icon-only buttons (back, share, more, search) had no accessible name; their layers are now named ("IconButton · Volver", "IconButton · Compartir", "IconButton · Más opciones", "IconButton · Buscar"). |
| 1.3.1 Info and relationships | ✅ | Each screen has one title, section headings and labels above every field ("CURSO", "NOMBRE", "FECHA"). |
| 1.3.4 Orientation | ✅ | Screens are built with Auto Layout and do not depend on a fixed orientation. |
| 1.4.1 Use of color | ✅ | Criterion states always combine color with an icon (check, minus, x). Correct and incorrect answers combine color with a mark. Confidence in the AI plan is written in words ("Confianza media"), not only in amber. |
| 1.4.3 Contrast (text) | ✗ → ✅ | Body text passed from the start (section 2). The text of the three state chips was just below 4,5:1 on its own background; the status text tokens were darkened. |
| 1.4.4 Resize text | — | It depends on the implementation. The minimum text size in the design is 11 px (Label/XS). |
| 1.4.11 Non-text contrast | ✗ → ✅ | The coral marks of incorrect answers and the borders of input fields were below 3:1; both now use darker tokens. |
| 1.4.12 Text spacing | ✅ | Text styles use a line height of at least 1,3 times the size, and Auto Layout lets text grow without cutting it. |
| 2.4.2 Page titled | ✅ | Every screen has a visible title with its key word highlighted. |
| 2.4.6 Headings and labels | ✅ | Headings describe their content ("Rúbrica", "Próximas evaluaciones", "Tu plan de mejora"). |
| 2.5.5 Target size (AAA, used as reference) / 2.5.8 in WCAG 2.2 | ◐ → ✅ | Buttons, list rows and tabs are at least 44 px high. Text links inside cards ("¿Por qué?", "No es correcto", "Deshacer", "Ver mi plan") were about 20 px high; they now sit in a 44 px touch area. "¿Algo no te cuadra? Escribe a la docente" in HD-06 v2 has 10 px of padding above and below. |
| 3.2.3 Consistent navigation | ✅ | The same tab bar is used on every student screen and on every teacher screen. |
| 3.2.4 Consistent identification | ✅ | Since the heuristic corrections, the same control looks the same everywhere (profile options in HD-03, "Perfil" tab in the teacher bar). |
| 3.3.1 Error identification | ✅ | Errors say what is wrong: "Faltan 25 % para llegar al 100 %" (HD-13), "No pudimos generar tu plan" (HD-16e). |
| 3.3.2 Labels or instructions | ✅ | Fields have labels and the query form explains who decides ("Ella decide si ajusta el puntaje", HD-09). |
| 3.3.4 Error prevention | ✅ | Publishing is blocked until weights add up to 100 % (HD-13). Adding reminders asks first (HD-16f). Removing an AI suggestion can be undone (HD-16c). |
| 4.1.2 Name, role, value | — | It depends on the implementation. The design names every control in the layer names, which can be used as accessible names. |

## 2. Contrast of the design tokens

| Pair (text on background) | Ratio | Required | Result |
| :--- | :-: | :-: | :-: |
| `text/primary` #161B2B on `bg/app` #FAF8F3 | 16,1 : 1 | 4,5 : 1 | ✅ |
| `text/secondary` #5F667B on `bg/surface` #FFFFFF | 5,7 : 1 | 4,5 : 1 | ✅ |
| `text/secondary` #5F667B on `bg/subtle` #F3F0E8 | 5,0 : 1 | 4,5 : 1 | ✅ |
| `text/brand` #2441AD on `bg/surface` #FFFFFF | 8,6 : 1 | 4,5 : 1 | ✅ |
| `text/brand` #2441AD on `bg/brand-tint` #DCE5FF (AI notice and chip) | 6,9 : 1 | 4,5 : 1 | ✅ |
| White on `bg/brand` #2F52D6 (primary button) | 6,4 : 1 | 4,5 : 1 | ✅ |
| `text/primary` on `accent/highlight` #F7D26B (title highlight) | 11,7 : 1 | 4,5 : 1 | ✅ |
| Warning text #A06308 on warning background #FCEFD2 (before) | 4,3 : 1 | 4,5 : 1 | ✗ |
| Warning text #995F07 on warning background (after) | 4,6 : 1 | 4,5 : 1 | ✅ |
| Success text #1F7F54 on success background #DDF3E7 (before) | 4,3 : 1 | 4,5 : 1 | ✗ |
| Success text #1D7950 on success background (after) | 4,6 : 1 | 4,5 : 1 | ✅ |
| Danger text #B93C34 on danger background #FBE0DD (before) | 4,47 : 1 | 4,5 : 1 | ✗ |
| Danger text #B53A32 on danger background (after) | 4,7 : 1 | 4,5 : 1 | ✅ |
| `accent/coral` #FF7A59 on white, incorrect answer mark (before) | 2,6 : 1 | 3 : 1 | ✗ |
| `accent/coral` #C94A2C on white (after) | 4,7 : 1 | 3 : 1 | ✅ |
| `border/strong` #DADCE4 on `bg/app`, input borders (before) | 1,3 : 1 | 3 : 1 | ✗ |
| `border/input` #7D8293 on `bg/app` (after) | 3,6 : 1 | 3 : 1 | ✅ |

## 3. Corrections made in Figma

| Problem | Correction | Screens |
| :--- | :--- | :--- |
| State chips below 4,5 : 1 | New primitives `amber/700`, `green/700` and `red/700`; the tokens `status/warning-text`, `status/success-text` and `status/danger-text` now point to them. The change was made once in the variables and reached every chip. | All screens with `StatusChip` or criterion states |
| Coral marks below 3 : 1 | New primitive `coral/700` #C94A2C; `accent/coral` points to it. `accent/coral-soft` stays for surfaces. | HD-07, HD-14 |
| Input borders below 3 : 1 | New token `border/input` (primitive `ink/400` #7D8293) applied to the 26 input fields of the prototype. Card borders keep the light token, because cards are not controls. | HD-02, HD-09, HD-13, `FormField` |
| Small text links | 44 px touch area around the text links of the AI layer, without changing their look; the prototype links moved to that area. | HD-06, HD-16 |
| Icon-only buttons without a name | The 23 icon-only buttons are named in the layers ("IconButton · Volver", etc.) so development can use those names as accessible labels. | All screens with `IconButton` |
