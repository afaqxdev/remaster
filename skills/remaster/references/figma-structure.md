# Figma file structure (one file per app, same structure every time)

File name: `<App> — Remaster`. Create it in Step 0 (or as soon as Figma is connected); record its link and the node id of every page in `status.md`. Pages are created when their phase starts — never fill a page with placeholders.

## Pages

| Page | Phase | Contents |
|---|---|---|
| `00 · Cover` | 0 | App name, platform, budget, theme mode, current phase, gate status (Gate 1 / Gate 2 with dates), links to `status.md` artifacts, page index, status legend |
| `01 · Research` | 1–2, 2b | Text boards: Overview, Reviews, Competitors, Pain points & opportunities, Features & screens, Services & cost, Do-not-copy, Engagement, Later research (`research.md` → Research boards in Figma) |
| `02 · Direction` | 3–4 | Three theme concepts side by side, the chosen concept, Palette board (swatches, contrast, colour distribution), type pairing, shape and icon direction, `Approved` board with date |
| `03 · Foundations` | 4 | Variables (colour modes for the chosen theme(s), spacing, radius, elevation, motion durations), text styles, grids and breakpoints, effect styles |
| `04 · Components` | 4–5 | UI Kit: every component with variants and all states, icon set, engagement components; the validation board (`ui-kit.md` §2) |
| `05 · Flows` | 4–5 | Information architecture, navigation map, user journeys, route table, engagement loop journeys |
| `06 · Prototype` | 4 → Gate 1 | Representative screen set in the chosen theme mode(s), wired as a clickable prototype; the version the user approved at Gate 1 |
| `07 · Screens` | 5 | Every screen, one **Section per feature**, in the chosen theme mode(s), per platform and size class where required |
| `08 · States` | 5 | Loading, empty, error, offline, permission, success, and engagement states (progress, reward, completion, comeback, notification settings) |
| `09 · App icon` | 6 | Three concepts → final, small-size tests, Android adaptive/monochrome and iOS light/dark/tinted export frames |
| `10 · Graphics` | 6 | Custom icons, illustrations, splash and onboarding visuals, empty-state art |
| `11 · Motion` | 7 | One Figma Motion timeline (or Smart Animate fallback) per key moment, with spring values and reduced-motion notes |
| `12 · Store assets` | after Gate 1 | Play and App Store screenshots per device and locale, feature graphic |
| `13 · Handoff` | 8 | Spec notes per screen, redlines where needed, export list, Figma-to-Flutter mapping, open questions |
| `— Archive` | any | Superseded iterations, never deleted, clearly marked as old |

## Naming
- **Frames:** `<feature>/<screen>/<state>/<theme>`, e.g. `home/main/default/light`, `checkout/payment/error/dark`. Store frames follow `store-assets.md` (`play/phone/01-value`).
- **Sections:** one per feature on `07 · Screens` and `08 · States`, named after the feature in the dossier.
- **Components:** `<group>/<component>` with variant properties (`state`, `size`, `theme`), e.g. `button/primary`.
- **Boards** (research, direction, handoff): a title, a date and a status badge.

## Status badges (on every board and screen section)
`Draft` → `In review` → `Approved <date>`. Only `Approved` work feeds the next phase; Gate 1 and Gate 2 approvals are also recorded on `00 · Cover`.

## Rules
- Screens use only `03 · Foundations` variables and `04 · Components` instances — no detached instances or one-off values.
- With both themes, light and dark sit side by side (same frame name, different `<theme>`), or as variable modes on the same frame.
- Nothing from the original app (screenshots, icons, colour swatches) appears anywhere in the file.
- If Figma isn't connected, write `figma-spec.md` with this exact page list, clearly labeled as a spec — no invented URL.
