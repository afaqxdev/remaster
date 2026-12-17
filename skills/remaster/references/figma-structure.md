# Figma file structure (one file per app, same structure every time)

File name: `<App> — Remaster`. Create it in Step 0 (or as soon as Figma is connected); record its link and the node id of every page in `status.md`. Pages are created when their phase starts — never fill a page with placeholders.

## Pages

| Page | Phase | Contents |
|---|---|---|
| `00 · Cover` | 0 | App name, description, platform, budget, theme mode, team, version, current phase, gate status (Gate 1 / Gate 2 with dates), links to `status.md` artifacts, page index, status legend |
| `01 · Research` | 1–2, 2b | Text boards: Overview, Personas, Navigation research, Typography research, Onboarding research (each with Flutter feasibility), Quality bar (what 3–5 top products do well, as text), Domain (people's states, journey and stress points, real-world material, trust and rules, clichés to avoid), Reviews, Competitors, Pain points & opportunities, Features & screens, Services & cost, Do-not-copy, Engagement, UX decisions (each linked to its evidence), Later research (`research.md` → Research boards in Figma) |
| `02 · Direction` | 3–4 | Design principles; three theme concepts side by side, each with its insight, domain mood board and Why column, one Section each with its own components, layout and sample screen (nothing shared) plus the distinctness table, the chosen concept, Palette board (swatches, contrast, colour distribution, and a written reason for every colour — why this hue, the research it answers, alternatives rejected), Type rationale (why each font, candidates rejected, languages, licence) and specimen, shape and icon direction, `Approved` board with date |
| `03 · Foundations` | 4 | Variables (colour modes for the chosen theme(s), spacing, radius, elevation, motion durations), text styles, grids and breakpoints, effect styles |
| `04 · Components` | 4–5 | UI Kit: every component with variants and all states, icon set, engagement components; the validation board (`ui-kit.md` §2) |
| `05 · Flows` | 4–5 | Information architecture, navigation map, task flows and screen relationships, user journeys, route table, engagement loop journeys; low-fidelity wireframes for any non-obvious layout, validated before visual polish |
| `06 · Prototype` | 4 → Gate 1 | Representative screen set in the chosen theme mode(s), wired as a clickable prototype; the version the user approved at Gate 1 |
| `07 · Screens` | 5 | Every screen, one **Section per feature**, in the chosen theme mode(s), per platform and size class where required |
| `08 · States` | 5 | Edge cases: loading, empty, error, offline, permission, success, and engagement states (progress, reward, completion, comeback, notification settings). Accessibility: contrast annotations, focus order, screen-reader labels, large-text (200%) and small/large-screen variants |
| `09 · App icon` | 6 | Icon research summary (search results, clichés, visual gap), three illustrated concepts each showing the app's idea, the search-grid test boards → final, small-size tests, Android adaptive/monochrome and iOS light/dark/tinted export frames |
| `10 · Graphics` | 6 | Icon set (from the chosen icon package), custom illustrations, splash and onboarding visuals, empty-state art |
| `11 · Motion` | 7 | One Figma Motion timeline (or Smart Animate fallback) per key moment, with spring values and reduced-motion notes |
| `12 · Store assets` | after Gate 1 | Play and App Store screenshots per device and locale, feature graphic |
| `13 · Handoff` | 8 | Spec notes per screen, redlines where needed, export list, Figma-to-Flutter mapping, open questions |
| `14 · Validation` | before Gate 1, 5 | Usability test plan, tasks, test kit, findings with severity and fixes (or the labeled expert review); accessibility audit results; device-matrix screenshots |
| `15 · Design QA` | 10 | Flutter screenshots beside the Figma frames per screen and state, every difference listed with fix status, final sign-off |
| `— Archive` | any | Superseded iterations, never deleted, clearly marked as old |

## Population rules (mandatory)
**Creating a page is not completing it.** A page counts only when it holds real, visually designed, organized content for its purpose. A page with only a title, a text description, empty frames, placeholder components or a pasted image is **not** done.

For every page, in its phase:
1. Create the page.
2. Build its content boards.
3. Design and organize the content with Figma-native elements (Auto Layout, components, variables, text styles).
4. Apply the established design system (`03 · Foundations`, `04 · Components`).
5. **Verify visually** (below).
6. Record its status in the page tracker.

What each kind of page must contain:
- **Research** boards: readable, evidence-based, every claim labeled and sourced.
- **Design** boards: actual visual designs, not descriptions of them.
- **Component** boards: actual reusable components with variants and states.
- **Prototype** boards: actual app screens with working, tested connections.
- **Handoff** boards: actionable developer specs (tokens, measurements, behaviour, assets).

Every board: clear hierarchy and section headings, consistent spacing and alignment, readable type, no wasted empty space, Auto Layout and components where they fit, meaningful frame and layer names, easy to navigate.

**Order — progressive, never all at once.** Don't create all 16 pages up front. Research: `00`, `01` · Direction: `02` · UI Kit: `03`, `04` · Design: `05`–`08` as applicable · Graphics: `09`, `10` · Motion: `11` · Store assets: `12` · Handoff: `13` · Validation: `14` · Design QA: `15` · Archive: previous approved versions. A page that doesn't exist yet is fine; an empty page presented as progress is not.

**Never fake completion.** If a deliverable can't be produced, mark it **BLOCKED** with the reason (e.g. no Figma edit access, no Motion on the plan) — never skip it silently and never mark it done.

### Visual verification
After populating a page: take a Figma screenshot (`get_screenshot`) of the page and its boards and look at it. Check that content is visible, nothing overlaps or is clipped, spacing and alignment hold, component instances and variants are right, and prototype connections work (open the prototype or check every reaction). Fix what you find before asking for approval. **Inspecting the file structure or metadata is not visual verification** — never claim it was.

### Page tracker (board on `00 · Cover`, mirrored in `redesign/<app-slug>/figma-audit.md`)
| Page | Status | Required deliverables | Done | Remaining | Visually verified | Updated | % |
|---|---|---|---|---|---|---|---|

Status is one of **COMPLETE · IN PROGRESS · BLOCKED · NOT STARTED**. The % comes from deliverables done ÷ required — never from the page existing.

### Final Figma audit (before Gate 2, and whenever the user asks "is it done?")
Update the tracker page by page, then report separately: pages created · pages populated · components created · screens designed · prototypes connected · assets exported · content visually verified. The project is **not COMPLETE** while any required deliverable is unfinished or blocked. Honest status beats a finished-looking report.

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
