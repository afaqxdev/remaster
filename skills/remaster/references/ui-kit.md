# UI Kit first (mandatory)

> **Apps only.** For a game, use `game-design.md` instead.

No screen is designed or coded until a complete, original UI Kit exists and has been checked. A redesign that only changes colours or backgrounds is a failure — redo it.

## 1. Build the kit (Figma `03 · Foundations` + `04 · Components` pages, exported to `design-tokens.json`)
| Area | Must define |
|---|---|
| Colours | primary, secondary, accent, background, surface levels, text (primary/secondary), border, success, warning, error, disabled, scrim — for each chosen theme mode |
| Typography | families, sizes, weights, line heights, letter spacing; styles for display, heading, subtitle, body, label, caption, button |
| Spacing & layout | spacing scale, screen padding, gaps, grid, safe areas, breakpoints (phone / tablet) |
| Shape & elevation | radii, borders, shadows, surface hierarchy |
| Components | the **complete system set** in §1b (nothing missing), plus product-specific ones and the components the approved engagement mechanics need (`engagement-retention.md`: progress, reward, milestone, recap, recommendation, notification settings) |
| States | default, hover (where applicable), focused, pressed, selected, disabled, loading, error, success — for every interactive component |
| Icons & illustration | one modern icon package (name, style, size, stroke — `visual-quality.md` §3) + a few custom signature icons in its style; illustration direction (see `visual-quality.md`) |
| Motion | durations, easing/springs, transitions, reusable patterns (see `motion-research.md`) |
| Responsive | how components and layouts adapt across phone and tablet widths |

Everything is a token or a component; screens never carry one-off values.

## 1b. The complete system set (built as soon as the user picks a sample)
When the user chooses a sample, turn it into a **full design system** in that sample's style — not just the parts the sample screens showed. Every group below is designed with all variants and states, in each chosen theme mode, on `04 · Components`:

| Group | Components |
|---|---|
| Actions | primary, secondary, tertiary/text, destructive and icon buttons (sizes, with/without icon, loading); floating action button; links; button groups |
| Inputs | text fields (default, with icon, prefix/suffix, multiline, password with show/hide, search, error with message, helper text, character counter); OTP/PIN field; dropdown / select; multi-select; autocomplete; date picker; time picker; date-range picker; slider and range slider; stepper (+/–); file and image upload; rating |
| Selection | checkbox (incl. indeterminate); radio buttons and radio cards; switch / toggle; chips (filter, choice, input, assist); segmented control |
| Feedback | alert dialog (info, confirm, destructive); full-screen dialog; snackbar (with action, with undo); toast; banner (info, success, warning, error, offline); inline validation; tooltip; badge and counter; progress bar and circular progress; skeleton loaders; pull-to-refresh; success / error / empty / offline / permission states |
| Containers | cards (each type the app uses); list tiles (one, two, three lines, with avatar, with trailing action, swipe actions); expansion panel / accordion; bottom sheet (modal, persistent, with handle); menu / popup menu; context menu; dividers |
| Navigation | app bar / top bar (default, large, with search, with actions); the approved navigation pattern with every state (`signature-elements.md` §1); tabs; breadcrumbs or back patterns; pagination / load more |
| Content | avatars (image, initials, group); images with placeholder, loading and error; tags and labels; empty-state illustrations; data display (stat tiles, charts, tables) where the app needs them |
| System moments | splash, onboarding, permission prompts (before the system dialog), update / maintenance screen, no-internet screen, 404 / something-went-wrong |

**Every component also defines, at the moment it's created:**
- **Accessibility:** screen-reader label and role, focus order and visible focus state, touch target ≥ 48 dp, measured contrast for every state, status never shown by colour alone (icon or text too), behaviour at 200% text, reduced-motion version, RTL mirroring where the app supports RTL languages.
- **Interaction:** every state (e.g. button: default, pressed, disabled, loading · input: empty, focused, filled, error, disabled · card: default, pressed, selected · dialog: opening, open, confirming, closing), its transition and timing, gestures (tap, long-press, swipe, drag) and what they do, keyboard behaviour (input type, next/done action, field focus order, the layout when the keyboard opens), and haptics.
- **Responsive behaviour:** how it sizes (fill, hug, fixed; min/max width) and what changes per breakpoint — written as layout rules Flutter can follow (`LayoutBuilder` breakpoints, `Expanded`/`Flexible`, constraints), not only pixel sizes.

Patterns too: **network** (loading, offline, retry, success) and **forms** (inline validation, submitting, success, failure with recovery), plus navigation history (what back does from each place).

Components the app truly can't use (e.g. a date picker in an app with no dates) may be left out only with a one-line reason in the kit's coverage table. **Coverage table** on `04 · Components`: component · variants · states · themes · accessibility checked · responsive rule · used on which screens · Flutter widget it maps to. Before Phase 5, check that every component used on any screen exists in the kit — no one-off widgets.

## 2. Validate the kit before any screen
- Build a **kit board** (all components × all states, in each chosen theme mode) and screenshot it.
- Check: contrast measured, every state present, components look like one family, nothing on the do-not-copy list, modern-UI rules and colour check pass.
- For an **existing app**: list its UI weaknesses first (hierarchy, typography, components, spacing, navigation, iconography) and show how the kit fixes each.

## 3. Apply it everywhere
Every screen in the inventory uses only kit tokens and components — splash, onboarding, home/dashboard, history, data entry/forms, reports/analytics, export/preview (e.g. PDF), settings, dialogs, sheets, navigation, and every state. Never redesign only the home screen.

## 4. Prove it's a real redesign
Before Gate 1 and again in Phase 10:
- Compare original vs redesigned **per screen** — side by side when the user supplied the original (their own app or project), otherwise against the text inventory and do-not-copy list (never by opening store screenshots).
- For each screen confirm changes beyond colour: layout & hierarchy, components, typography, spacing, navigation/IA, icons & graphics.
- Any screen that reads as "same layout, new colours" is redesigned again.

## 5. In code (Phase 9)
Kit → `ThemeData`/`ThemeExtension` + shared widgets first (9a), with a widget gallery and golden tests per component/state. Screens consume only those. Existing projects keep their architecture, business logic, navigation, data, integrations and localization.
