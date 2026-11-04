# Changelog

## 1.13.0
- Theme concepts are shown on **three core screens** (home, main task, stats) instead of one.
- Before round 1, ask mood, a reference app style and a colour preference; "same layout, new colours" counts as a failed round.
- Rules for "more samples" (up to 3 new styles per round, keep earlier ones) and for mixing concepts (borrowed component keeps its exact shape; restate what comes from where); inspect any Figma node the user links before acting.
- Dropping a theme mode (e.g. dark) removes it everywhere, including the in-app toggle.
- Documented the `html_to_figma` fast path (HTML + Python token builder + contrast check) and its conversion pitfalls.

## 1.12.0
- Phase 8 starts by asking which **state management** (Riverpod, Bloc/Cubit, Provider, GetX, or other) and which **project structure** (feature-first clean, feature-first simple, layer-first, MVVM) to use — with trade-offs and a recommendation, never picked silently. Existing projects are asked "Keep this?".
- The final `README.md` documents both choices with the real `lib/` folder tree.

## 1.11.0
- Step 0 asks who needs Figma access (emails, view or edit).
- Phase 10 ends with a final `README.md`: the built and verified main features that must go in the Play Store / App Store description, a store description draft (short ≤ 80 chars, full ≤ 4,000), and the Figma link with an access table — every email shared through Figma's Share dialog and verified there, or marked NOT SHARED with the reason.

## 1.10.0
- No random colours: every colour in the palette (brand, secondary, accent, semantic, neutrals) gets a written reason on the Figma Palette board — why this hue for this app, the research finding it answers, alternatives rejected, measured contrast, and how it differs from the original and competitors. Each of the three samples carries a "Why these colours" note.

## 1.9.0
- The three theme samples are three separate designs built from scratch: each has its own theme, its own mini UI Kit (buttons, cards, inputs, nav), its own layout and navigation, and its own Section on `02 · Direction` — never a duplicate, recolour or reskin of another. A distinctness table (palette, type, icons, components, shapes, layout, navigation, imagery, motion) must differ in every row before they are shown. A rejected sample is rebuilt from scratch.

## 1.8.0
- Figma population rules: a page counts only when it holds real designed content — never titles, empty frames, placeholders or pasted images. Pages are built progressively per phase, visually verified with screenshots (metadata is not verification), and tracked as COMPLETE / IN PROGRESS / BLOCKED / NOT STARTED with deliverable-based percentages on `00 · Cover` and in `figma-audit.md`. A final page-by-page Figma audit runs before Gate 2.
- Page contents extended: team and version on the cover, personas and evidence-linked UX decisions in research, low-fidelity wireframes in flows, accessibility and responsive variants in states.

## 1.7.0
- The design phase starts by asking **"Light theme, dark theme, or both?"** (with a recommendation for the app). The answer is saved in `status.md`, `design-direction.md` and on `00 · Cover`, and every later step (palette, kit, prototype, screens, store screenshots, tokens, golden tests) is built only for the chosen mode(s). OS-required icon variants are still produced.

## 1.6.0
- One Figma file structure for every project (`references/figma-structure.md`): `00 · Cover`, `01 · Research`, `02 · Direction`, `03 · Foundations`, `04 · Components`, `05 · Flows`, `06 · Prototype`, `07 · Screens`, `08 · States`, `09 · App icon`, `10 · Graphics`, `11 · Motion`, `12 · Store assets`, `13 · Handoff`, `— Archive`; frame naming `<feature>/<screen>/<state>/<theme>`; Draft → In review → Approved badges. All guides use these page names.

## 1.5.0
- All research is written down in Figma too: a **00 Research** page with text boards (overview, reviews, competitors, pain points, features & screens, services & cost, do-not-copy, engagement, later research), labeled and sourced, kept in sync with the markdown. Never screenshots of the original app.

## 1.4.0
- Update check at the start of every run (once per session): compares the installed version with the latest on GitHub and, when newer, asks *update now or continue?* Updates only on a yes; silent when up to date or offline. Every command runs it.

## 1.3.0
- New **Phase 2b — Engagement, retention & habit design** (`/remaster-engagement`): reasons users return or leave, one core loop (trigger → action → reward → progress → reason to return), the smallest set of mechanics with justification and priority, retention UX (first value, return after 1 day/week/month, notification timing and controls), an ethical checklist and a measurement plan → `engagement-retention.md`, approved by the user before any retention UI.
- Rule 13 *Ethical engagement*: no deceptive countdowns, fake scarcity or social proof, punishing streaks, artificial waits or hard-to-leave flows.
- Approved mechanics flow into the UI Kit, the prototype screen set, Phase 5 states, motion key moments, the dev spec (logic, notifications, analytics events) and both audits.

## 1.2.0
- Step 0 asks for a monthly budget for paid services; **0** means free tiers, open-source and on-device options only.
- The budget only changes which provider powers a feature — never the feature list, screens, states or design quality. When nothing free works, the feature stays and the user chooses how to power it.
- Research lists every external service the app or its competitors use (backend, maps, AI, SMS, payments…), with current pricing, free-tier limits and a budget-fitting alternative. Recorded in `app-dossier.md` → Services & cost and carried into the dev spec.

## 1.1.0
- No semi-fixed defaults: motion timings from each app's motion character (old values are fallbacks), screenshot count/narrative/style derived per app, smallest representative prototype set, colour distribution derived per app.
- Three app-specific theme concepts (palette, type, icons, components, layout, assets, motion) presented side by side before the UI Kit.
- App-aware design: no default house style; visual language, onboarding story and compositions derived per app; modern-UI patterns are options, not defaults; adaptive design review.
- New `/remaster-store-assets`: Play & App Store screenshots and the Play feature graphic — app-derived narrative, count and 1–3 directions, copy rules, brief questions, exact store sizes, policy rules, flattened exports.
- UI Kit-first rule: complete validated kit before any screen; no reskins.

## 1.0.0 — first public release
- Orchestrator skill `remaster` with 10 phases and two approval gates.
- Commands: `/remaster-research`, `/remaster-sample`, `/remaster-motion`, `/remaster-build`, `/remaster-audit`, `/remaster-status`, `/remaster-help`.
- Strict no-copy rules, do-not-copy list, honest evidence labels.
- Modern UI vocabulary, old-school red flags, colour-composition check, 5-question design review.
- Light + dark prototype, full design with every state, responsive and accessible.
- App icon as its own deliverable (3 concepts, Android adaptive + iOS exports).
- Figma Motion timelines for key moments, with a Figma → Flutter motion mapping (springs 1:1 via `SpringDescription.withDurationAndBounce`).
- Architecture & data contract, dependency-injected mock layer (9c → 9d with zero UI changes), reduced-motion fallbacks.
- Scripted Phase 10 audit: analysis, golden/integration tests, emulator vs Figma comparison.
- Token-efficient: per-phase skill loading, `status.md` handoffs, fresh-session points.
