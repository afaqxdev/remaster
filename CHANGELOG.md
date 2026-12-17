# Changelog

## 1.19.0
- **Store pictures start from an idea, not from a phone with a caption.** New `references/store-recipes.md`: a one-line idea test for every picture, nine recipes (poster first, pop-out card, bridge between two pictures, problem to result without a phone, object in front, focus stack, guide figure, window, close-up crop), how to get a real-world object that looks real and not pasted, and rules for words and for the whole set.
- **Competitors are always studied first:** 8–10 listings, including what they all do the same, because that is what the new set must not do.
- **The feature graphic is one full-width scene** that shows what the app does. Icon + name + banner is no longer accepted; the icon is optional and small.
- **Three checks before the user sees anything:** idea lines, a shelf test beside competitors, and a separate reviewer who sees only the pictures. Anything under 4 out of 5 is redone.
- Headlines are 2–5 words, each direction comes with its own feature graphic, and promises of an app that is not built yet are listed to be tested before upload.

## 1.18.0
- **Games and apps now have separate design guides.** Games used to be designed with the app guides, which ask for quiet screens, few colours and vector icons and call gloss dated, so game samples looked like calm utilities. `references/game-design.md` replaces those guides for games: the play and the player's fantasy first, the genre's top games as the quality bar, pieces that stand out even in greyscale, a real scene behind the board, rendered boosters and rewards, big win moments, a playable first minute, and four real screens per direction.
- **Apps start from the user's job, not a style** (`domain-immersion.md` §3): what the person wants done, what leads the home screen, how the main task flows, then the look. Metaphors are optional and never rename common actions. Plain is treated as a failure too: every main screen needs one strong visual moment. At least four screens per direction.
- **Sample gate** (`references/sample-gate.md`): a separate reviewer scores every sample from its screenshots against the category's top products. Every row needs 4 out of 5; weak samples are fixed or replaced, and the user sees the scores. Corrections from the user are saved as lessons for the next project.
- **Design dice only decide small details** (shape, type genre, icon package, motion, a starting hue; for games frame, button shape, type genre, light, motion). They used to choose the layout, navigation, world and material, and samples had to follow. Better now comes before different.
- **Fixes from two full test runs:** the same reviewer stays for all rounds; a clear path when no sample passes (shown as "Not passed", the user decides); three directions must differ in structure, not only in colours or world; game sections for the dossier and the design history; what to do without gameplay footage; light pieces may get their contrast from a rim; the marketplace version matches the plugin again.

## 1.17.0
- **The project's rules win.** Builds ignored a project's `rules.md` because only `CLAUDE.md`/README were read, and only in existing projects, while Remaster's own defaults (Riverpod, clean architecture, mock data) took over. Now Step 0 asks for rules or coding guidelines (path or paste, saved as `rules.md`); Phase 8–9 find every rules file (`rules.md`, `CLAUDE.md`, `AGENTS.md`, `.cursorrules`, copilot instructions…), write a `rules-checklist.md`, and follow them over every Remaster default. State management and structure are only asked when nothing decides them. Mock data stays in tests when the rules forbid fake data.
- **MVVM by default:** every Flutter build is MVVM — View (layout only) → ViewModel (state, actions, no widgets or `BuildContext`) → Repository → Service → Model, with the smallest rebuilds. State management only decides what powers the ViewModels: Provider + ChangeNotifier is now recommended (Riverpod, Bloc/Cubit, GetX still offered), and the recommended structure is feature-first MVVM (`core/constants`, `core/theme`, `l10n`, `data/`, `features/<f>/{models,viewmodels,widgets,screens}`, `shared/components`).
- **Rules check after every screen** (`skills/remaster/scripts/rules_check.py`): flags hardcoded colours, fonts and asset paths, hardcoded text when localization is on, SDK imports in UI, manual dark-mode branches, screens over the line limit, `// ignore:` without a reason, non-snake_case files, and warns on magic spacing numbers and `.map()` lists. Checks the size of every file, not only `*_screen.dart` (screens, pages, views and shells 200 lines, other files 300, blank lines counted), so a 1,500-line file can't pass. Before writing, the file split is planned so no file is written past the limit and split later. Runs with `flutter analyze` after every screen and in the audit; a screen with a violation is not done.

## 1.16.0
- **Idea mode:** give Remaster an app idea instead of an app. It writes the idea as a brief and keywords, searches Google Play, and shortlists the 2–3 best competitors with reasons for your OK. It then opens their store pages on your connected Android phone (`adb`); you tap Install, and it pulls the APKs into the project (git-ignored, never shared). It studies each one with the evidence-first method (screens, features, onboarding, permissions, monetization SDKs) and, with your OK, a hands-on walkthrough with screenshots kept for analysis only. The result is a feature table — must-have, do better, differentiator, skip — plus gaps, the feature inventory and a do-not-copy list for every studied app. It never taps Install, buys, signs in with your accounts or bypasses protections, and offers to delete the APKs and uninstall at the end. iOS competitors are studied from the listing only.
- Fixed two contradicting rules: icons always come from one modern icon package (custom art is only for illustrations and the app icon), and the brand hue is used as the accent on actions and one or two rich moments over quiet neutral surfaces, matching the slop check.
- **Design dice — unique samples for every user** (`skills/remaster/scripts/design_dice.py`): models repeat the same "random" picks, so samples looked alike across apps and across users. Before writing seeds, a script draws from real randomness one option per axis (layout, navigation, shape, surface, type genre, colour strategy, primary hue, density, imagery, icon package, motion, onboarding). The three samples differ on every axis and avoid earlier draws on this machine (`~/.remaster/dice-history.jsonl`). Each seed is built on its draw and shaped to the domain; an axis is re-rolled only for a written domain reason.
- **Game mode** (`references/game-mode.md`, `references/unity-build.md`): Step 0 asks whether it's a game and which engine (Unity recommended; Flutter + Flame for simple 2D). Research adds the core loop, meta loop, economy, FTUE, HUD and monetization of the game and 2–3 genre competitors. The visual language is glossy, juicy 3D — layered gloss buttons with bevel, outline, ledge and tinted shadow, one light direction, a material per sample (jelly candy, oily liquid chrome, glazed ceramic…), rendered 3D currencies and icons — with a full game UI kit, juice motion and a game-specific slop check. The Unity track has its own ask-first decisions, project structure, C# code standards, graphics pipeline (URP Clear Coat or MatCap gloss, reflection probes, rendered icon scene, TMP presets, quality levels), build phases U9a–U9e, tests, low-end profiling and batch builds. The design dice get game axes (`--game`).
- **Context first:** every command (`/remaster-build`, `/remaster-sample`, `/remaster-audit`…) now starts by reading the whole chat, then `status.md` and a new `decisions.md`, writes any decision from the chat that's missing from the files, asks when they disagree, and says back in 3–5 lines what's approved and what it will do next. `decisions.md` records every decision, approval, rejection and correction with the user's words, so a new chat has the full history.
- The skill descriptions now mention app ideas, so "I want to build an app that…" starts Remaster and Idea mode.

## 1.15.0
- **Slop check** (`references/slop-check.md`), adapted for mobile, Figma and Flutter from unslop by Damir Sokolovsky (@heydamir), CC BY 4.0: direction lines per concept (Character — no "clean, modern, sleek, minimal, premium"; World; Moments; Signature), quiet chrome with richness in one or two content moments, and an audit table of AI-looking signs (gradients, glows, emoji icons, uppercase tracked labels, off-grid spacing, greeting/hype copy, glowing pills, glossy blobs, looping motion, RTL mistakes) with their fixes. Runs before both gates (logged on `15 · Design QA`) and in the audit; no screen with an open sign goes to a gate.

## 1.14.1
- Evidence-first method for analysing a supplied APK/IPA, adapted from Craft Anything's skill (credited): a `binary-notes.md` with brief, plan, hypotheses, findings with evidence, unknowns and a session handoff; observed / derived / inferred labels; absence isn't proof; predict then verify; static only without the user's OK.
- Craft Anything listed as an optional binary-analysis tool for a user-supplied APK/IPA (Phases 1–2), for analysis only — its build step is never used to recreate the original design.

## 1.14.0
- **Idea-driven design** (`references/domain-immersion.md`): before any concept, study the domain and its people — who and in what state, journey and stress points, real-world material, trust and rules, language, clichés to avoid — then write 3–5 "Because …, the design …" principles and one **concept seed** per sample (insight · real-world metaphor · emotion · signature moment). Every choice has a Why that names its insight; each concept gets a domain mood board.
- **No repeated samples:** every sample shown is logged in `samples-log.md` (per app) and `~/.remaster/design-history.md` (across projects). New samples — including "design another sample" — need a new seed and must differ from every logged sample; a new project can't reuse another project's metaphor, fonts, layout + navigation or primary hue without a domain reason. A default watchlist (Inter/Poppins, blue/purple primary, 4-tab bar, white cards on grey…) needs a written reason.
- **Swap test:** a concept that would still fit another app if you swapped the name is redone.
- **Modern icon packages only:** every icon in samples, screens and the kit comes from one real icon package that also exists for Flutter (Iconsax, Phosphor, Lucide, Hugeicons, Material Symbols…), using its real SVGs at one size and stroke; each sample uses a different package or style; the same package is named in the dev spec. No hand-drawn, AI, emoji or mixed icons.
- **Navigation is designed, not defaulted:** the plain bottom bar is no longer the default. Each sample uses a different navigation pattern (floating pill, centre action, hub cards, top tabs, single stack, metaphor-led…), and a bottom bar, when used, has its shape, item count, active indicator and labels designed for the concept and never repeats a logged sample.
- **Research before navigation, fonts and landing screens** (`references/signature-elements.md`): each gets a research board in Figma (users, current patterns, usability evidence, Flutter feasibility) before it's designed. Navigation is built as a Figma component with every state and a named Flutter approach; fonts get a written **Type rationale** (why, candidates rejected, languages, licence) and a specimen test; splash and onboarding are always designed, animated with purpose, and shown with every sample's core screens.
- **Complete UI kit after the sample is picked:** the chosen sample becomes a full design system — actions, every input type (fields, OTP, dropdowns, date/time pickers, sliders…), selection controls (checkbox, radio, switch, chips, segmented), feedback (alert dialogs, snackbars, toasts, banners, tooltips, skeletons, progress), containers (cards, list tiles, bottom sheets, menus), navigation, content and system screens (permissions, no internet, errors) — all variants, states and themes, with a coverage table mapping each to its Flutter widget. Only components the app truly can't use are left out, with a reason.
- **From a senior design review:** usability test before Gate 1 (a ready test kit for 3–5 real users, or a clearly labeled expert review — never passed off as user testing), findings fixed and shown at Gate 1; competitor teardown widened to 5–10 apps (onboarding, journeys, navigation, pricing, visual weaknesses, opportunities); every kit component defines accessibility, interaction (states, transitions, gestures, keyboard) and responsive rules when it's created; a device test matrix; a recognition test (logo hidden — distinct product or generic template?); preferences that would hurt usability are flagged with an alternative.
- **Store screenshots cover the whole app:** frame 1 shows the main feature, the rest follow the next features in order, checked with a coverage table; every frame shows a complete real screen, never a lone component. The feature graphic must be the most attractive asset, always includes the app icon and name, and is designed in 2–3 versions.
- **App icon shows the app's idea:** research the store search results for the main keywords first (symbols, colours, styles, clichés, the visual gap); then design an illustrated icon of the idea (object + action or result, e.g. a phone being swept clean), three concepts each showing it a different way, and a search-grid test at real store size — someone must tell what the app does in under 2 seconds, and it must stand out from its neighbours.
- New Figma pages `14 · Validation` (usability and accessibility results) and `15 · Design QA` (Flutter vs Figma side by side).
- Never guess the theme mode: nothing is designed until the user answers light, dark or both.
- The round-1 question no longer offers a fixed menu of styles, and the HTML fast path never reuses component code across concepts or projects.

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
