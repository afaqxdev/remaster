---
name: remaster
description: Research an existing mobile app (Google Play / App Store, optional user-supplied APK or IPA), understand its features and UX, and redesign it as a modern, premium Flutter app — product designer first, Flutter developer second. Gated workflow - a 4-5 screen Figma prototype for approval, then the complete Figma design, app icon and graphics, motion system and Flutter build spec, then (only after a second approval) pixel-accurate Flutter implementation and a visual/technical audit. Use when the user wants to redesign, rebuild, modernize or "make a better version of" an existing app in Flutter, or names an app and asks for a new design for it. Also for mobile games (Game mode: glossy 3D game UI, built in Unity). Also use when the user has only an app idea ("I want to build an app that…", "make an app for…") — Idea mode studies 2–3 Play Store competitors on the user's phone first.
---

# Remaster

Turn any existing app into a modern, premium Flutter app. Act as a **product designer first and a Flutter developer second.** Research the app, establish a distinctive visual identity, get the design approved, implement it faithfully, and verify the result. Never jump from screenshots to generic UI, and never code before the final Figma design is approved.

**Workflow:** Step 0 discovery → 1–2 research & dossier → 2b engagement & retention (approval) → 3 visual direction → 4 Figma prototype → **GATE 1** → 5 complete Figma design → 6 graphics & app icon → 7 motion system → 8 development spec → **GATE 2** → 9 Flutter implementation → 10 visual & technical audit.

## Non-negotiable rules

**Games and apps are designed by different guides.** Decide which one this is before Phase 3 and write `Type: app` or `Type: game` in `status.md`. **App** → `references/domain-immersion.md` + `references/design.md`. **Game** → `references/game-design.md`, where rules 7, 8, 9, 12 and 13 below are replaced by that guide. Never mix them. Both pass `references/sample-gate.md` before the user sees a sample.

1. **No premature design or coding.** No full design before Gate 1; no app code before Gate 2. "Looks good, continue" counts as approval; silence or a revision request does not. If a design can't be implemented faithfully in Flutter, explain the limitation and propose a solution before substituting anything.
2. **No fake evidence, no fake completion.** Don't claim reviews, screenshots, binary contents, a Figma file, a URL, a prototype, an asset, an animation or a test you did not actually access, create, implement or verify. Label claims in docs `[verified]`, `[inferred]` or `[assumption]`. Never mark a screen, asset, animation or test complete without doing and checking it.
3. **Strict no-copy: take the idea, never the design.** The app the user names is only a source of *concepts* — what it does, for whom, and what users like or hate. Never copy its screens, layouts, content design (screen structure, copy, wording, information order), colors, typography, icons, illustrations, logo, name, or design system (components, tokens, spacing, shapes). Its screenshots may be viewed **once, in Phases 1–2 only**, to understand functionality and flows and write a text inventory; after that they are **never opened, attached or referenced (Phases 3–10)**. Design from the text inventory and user needs on a blank canvas; if a choice happens to match the original, change it.
4. **Don't assume the platform.** Record the user's answer in `app-dossier.md` and apply it everywhere.
5. **Ask, don't invent.** When purpose, audience, business logic, navigation or monetization is unclear and it changes the design, ask one concise question. Don't ask what you can discover.
6. **No silent omissions.** Every feature in the dossier ends up with a screen, a flow, or a written reason why it needs none.
7. **Modern, new components.** Use the modern-UI vocabulary as options for *this* app (never a fixed house style), avoid every quality red flag, and run the self-review loop (screenshot → check → fix) in `references/design.md` before showing anything, then pass the sample gate (`references/sample-gate.md`).
8. **Attractive, proper color.** A confident brand hue used as the accent — on actions and the one or two rich moments per screen, over quiet neutral surfaces (`references/slop-check.md`) — semantic colors tuned to the palette, measured contrast, designed themes in the mode the user chose (light, dark or both — asked when the design phase starts) — see the color composition check in `references/design.md`.
9. **Premium quality bar, including graphics.** Modern graphics, icons from one modern icon package (`references/visual-quality.md` §3), custom illustrations, a distinctive app icon and purposeful motion are **required deliverables**, not extras. Follow `references/visual-quality.md` and answer its 5-question professional review for every screen.
10. **The project's rules win.** If the project has rules or coding guidelines, they override every Remaster build default (state management, folder structure, mock data, naming, file size, localization, assets, tokens) — order: existing working architecture → explicit task/design → the project's rules → Remaster defaults → general best practice. Re-read them before every screen and check every screen against them (`references/implementation.md` → Project rules first); a screen with a violation is not done.
11. **No unnecessary rewrites.** In an existing Flutter project, preserve working business logic, dependencies, architecture and configuration unless a change is justified and approved. Read the project's own rules (CLAUDE.md, README, lint config, conventions) before changing anything.
12. **UI Kit first, never a reskin.** The sample screens for the three directions come before the kit; they only show the look. After the pick, and before any other screen is designed or coded, build and validate a complete original UI Kit (tokens, components with all states, icons, motion, the chosen theme mode(s), responsive rules) per `references/ui-kit.md`, apply it to every screen, and prove each screen changed beyond colours.
13. **App-aware, never a template.** Understand the product first, research when it changes a decision, then study the domain and its people (`references/domain-immersion.md`) and derive the visual language from this app's idea, its users' states and journey, real-world domain material and brand — every sample starts from the user's job and a quality bar, answers that job in its own way, and is logged. Better comes before different; the dice (`scripts/design_dice.py`) only decide small details. Never carry one project's style, layouts, palette or onboarding structure into another; design every screen — especially onboarding — for its own purpose (`references/design.md` → App-aware direction).
14. **Ethical engagement.** Design for voluntary return, never compulsive use: no deceptive countdowns, fake scarcity or social proof, punishing streaks, artificial waits or hard-to-leave flows; streaks and reminders stay optional. Add retention mechanics only after the engagement strategy is approved (`references/engagement.md`).

## Update check (start of every run, once per session)

Installed version: **1.19.0**

Fetch `https://raw.githubusercontent.com/afaqxdev/remaster/main/.claude-plugin/plugin.json` (WebFetch or `curl -s -m 5`) and compare its `version` with the installed version above.
- **Newer version available:** ask in one line — *"Remaster <new> is available (you have <installed>). Update now, or continue with this version?"* Wait for the answer.
  - **Update:** run `claude plugin update remaster@remaster` (a manual install: `git pull` in the clone, then copy `skills/*` into `~/.claude/skills/` again). Tell the user the new version loads after `/reload-plugins` or in a new session, then continue the request on the current version unless they want to reload first.
  - **Continue:** carry on; don't ask again this session.
- **Same version, installed newer than published, offline, or the fetch fails:** say nothing and continue. Never block the user's request on the check, and never update without a yes.

## Context first (every command, before any step)
A command never starts blind. Before doing anything, rebuild what the user already said and decided:
1. **Read this chat from the start**, not only the last message: the app or idea, answers to Step 0, approvals and gates, rejected samples and why, corrections, preferences ("no purple", "bigger buttons"), and anything the user said to keep or avoid. The newest instruction wins over an older one.
2. **Read the project's memory:** `redesign/<app-slug>/status.md`, `decisions.md`, `samples-log.md` and the files the current phase depends on (dossier, `design-direction.md`, the Figma file).
3. **Merge them:** anything decided in the chat but missing from the files is written into `decisions.md` (date · decision · the user's words) and `status.md` now. If the chat and the files disagree, ask which one is right — never pick silently.
4. **Say it back in 3–5 lines** before the first action: what's approved, what this command will do next, and anything still open. Then continue.

**New chat?** The earlier chat isn't visible, so the files are the history: that's why every decision goes into `decisions.md` as it happens. If `status.md` is missing or looks out of date, ask the user before going on (and, only if they agree, read earlier session transcripts they point to).

## Step 0 — Project discovery (ask before doing anything)

Ask in a single message:
1. App name or Google Play / App Store URL — **or just your app idea?** (An idea starts Idea mode: Remaster finds the 2–3 best competitors in the Play Store, you install them on your Android phone, and it studies them — `references/research.md` → Idea mode.)
2. Target platform: Android, iOS, or both?
3. Can you provide the APK or IPA? (Optional. Enables deeper analysis; without it we use public listings, screenshots and reviews.)
4. New Flutter project, or an existing codebase (path)? Is source code available? **Do you have project rules or coding guidelines** (`rules.md`, `CLAUDE.md`, `AGENTS.md`, `.cursorrules`, `.github/copilot-instructions.md`… — a path, or paste them)? They override Remaster's own build defaults. Pasted rules are saved as `rules.md` in the project root (after the user's OK) so every later step reads them.
5. Any existing design assets (brand, logo, fonts, Figma) to respect, and which deliverables do you need (Figma only, or Figma + Flutter code)?
6. Monthly budget for paid services (APIs, backend, hosting, maps, AI, SMS…)? **0** = start from zero: free tiers, open-source and on-device options only. Otherwise a rough monthly amount.
7. Is it a **game**? If yes, which engine — Unity (recommended for 3D and rich effects) or Flutter + Flame (simple 2D)? Game mode follows `references/game-mode.md` and `references/game-design.md`: glossy 3D game UI, game UI kit, juice, and a Unity build.
8. Who needs access to the Figma file? Email addresses (e.g. you, your developer, your client), and whether each can view or edit.

With question 3, include the **"Supplying an APK or IPA"** guide from `references/research.md` (the skill never downloads binaries from the internet; in Idea mode it opens store pages on your connected phone, you tap Install, and it pulls the installed APKs).

Record the Figma access list (email + view/edit) in `status.md`; it is used when the file is created and again in the final README (Phase 10). Record the budget in `status.md` and `app-dossier.md`; it governs every service choice (`references/research.md` → Services & cost). **The budget changes which provider powers a feature, never the feature list, the design or its quality.** A 0 budget still gets every feature in the dossier, every screen and state, and the full premium design. With budget 0, never pick a paid-only service: find a free provider for the same feature and say what its free tier limits. If no free provider exists, keep the feature and ask the user how to power it — never drop, simplify or hide it on your own.

If the user has no binary, continue without it and label findings `[inferred]`. **Check the design tooling now:** call the Figma MCP `whoami`; if it isn't connected, tell the user to authorize it via `/mcp`, or agree on the fallback (Figma-ready spec + `design-tokens.json` + SVG wireframes) before Phase 3. If an existing project is given, inspect its rules and structure now (read-only). Create the output folder `redesign/<app-slug>/`; all deliverables go there. With Figma connected, create (or reuse) the project's Figma file now with the structure in `references/figma-structure.md` (`00 · Cover`, `01 · Research` first), and record its link in `status.md`.

## Skills per phase (load only what the current phase needs)

Before using a skill, check it is installed and read its instructions once; if it's missing, use the closest alternative and say so. Resolve conflicting guidance and note which you followed.

| Phase | Load | Never load here |
|---|---|---|
| 0–2 Discovery & research | WebSearch/WebFetch/`curl`; `competitive-teardown` (competitor analysis); `ux-researcher-designer` (personas, journeys from reviews); `reverse-engineer-anything` only if a binary is supplied or pulled in Idea mode; Figma MCP (`figma-use`) for the **01 · Research** boards | design skills, Ponytail |
| 2b Engagement | WebSearch/WebFetch (reference apps, only when it changes a decision); `ux-researcher-designer` (reasons to return/abandon); `product-analytics` or `experiment-designer` (measurement plan) if installed | design skills, Ponytail |
| 3–4 Direction & prototype | `ui-ux-pro-max`, `emil-design-eng`, `ui-design-system` (tokens); `apple-hig-expert` only if iOS is a target; Figma MCP (`figma-use`, `figma-generate-design`) | Ponytail, Flutter tooling |
| 5–7 Full design, graphics, motion | Figma MCP + `figma-use-motion` (timelines) — read `references/motion-research.md`; `ui-design-system` (component docs); `apple-hig-expert` (iOS only); `design` (icons/app icon) or `brand` when making graphics; `design:design-critique` / `design:accessibility-review` for reviews; `animate` for motion decisions | Ponytail, Flutter tooling |
| 8 Dev spec | flutter.dev / pub.dev docs only for package choices | design skills (decisions are already in the artifacts) |
| 9–10 Code & audit | `ponytail:ponytail` (coding), `ponytail:ponytail-review` (per change), `ponytail:ponytail-audit` (existing repo); `code-reviewer` (Dart/Flutter quality report, Phase 10); `figma-implement-motion` + `get_motion_context` for 9d animations (translate with `motion-research.md`); Flutter docs, `flutter` CLI | design skills — read the approved Figma and artifacts instead |

Alternatives when a first choice is unavailable: `design-system`, `typeui-fundamentals`, `design-skills:design-elevation` (direction); `apple-design`, `review-animations` (motion); `break-ui` (stress tests); [Craft Anything](https://github.com/storytold/craft-anything) (`craft-anything-cli`, Deep mode, analysis only) or jadx/apktool (binaries); a clearly labeled Figma-ready spec if Figma isn't authorized. Never claim a skill was used if it wasn't loaded. Don't add overlapping skills: `karpathy-coder` duplicates Ponytail, `a11y-audit` targets web frameworks (use `design:accessibility-review` for Figma), `epic-design` is for websites.

Record the tools and sources that materially shaped the result in a `## Sources & tools` section of `app-dossier.md`.

**One Figma structure, really populated.** Every project's Figma file uses the same numbered pages, naming and status badges from `references/figma-structure.md` (`00 · Cover` → `15 · Design QA`). Pages are created progressively, each filled with real designed content and visually verified with a screenshot; an empty or title-only page is never progress. Track every page as COMPLETE / IN PROGRESS / BLOCKED / NOT STARTED in the page tracker, and run the final Figma audit before Gate 2.

**Research lives in Figma too.** Every research step (Phases 1–2, Services & cost, 2b engagement, and any later research such as motion references, store-listing or theme rationale) is written down on the Figma file's **01 · Research** page as readable text boards, in the same pass as the markdown — never left only in chat or only in markdown. See `references/research.md` → Research boards in Figma. If Figma isn't connected yet, write the markdown, note "Figma research boards pending" in `status.md`, and create the boards as soon as it is.

## Phases

Read each reference file when you reach its phase — not before.

| Phase | Reference | Output |
|---|---|---|
| Game mode (any phase, when the app is a game) | [references/game-mode.md](references/game-mode.md) (workflow), [references/game-design.md](references/game-design.md) (**replaces the app design guides in Phases 3–7**) | game teardown, three playable-looking directions, glossy 3D game UI kit, juice; build with [references/unity-build.md](references/unity-build.md) (structure, code standards, graphics pipeline, U9a–U9e, profiling, builds) |
| 1–2. Research & app dossier (store, reviews, competitors, flows; binary if supplied) | [references/research.md](references/research.md) | `app-dossier.md` — feature inventory, user journeys, pain points, competitor notes, do-not-copy list |
| 2b. Engagement, retention & habit design (loop, smallest set of mechanics, retention UX, ethics, measurement) → **user approval** | [references/engagement.md](references/engagement.md) | `engagement-retention.md` |
| 3. Visual direction & design skills (asks first: **light, dark or both?**) | Apps: [references/domain-immersion.md](references/domain-immersion.md), [references/signature-elements.md](references/signature-elements.md), [references/slop-check.md](references/slop-check.md), [references/design.md](references/design.md), [references/visual-quality.md](references/visual-quality.md). Games: [references/game-design.md](references/game-design.md). Both: [references/sample-gate.md](references/sample-gate.md) | `design-direction.md` — domain study, principles, the user's job, quality bar, navigation/typography/onboarding research, colors, type, spacing, shapes, icon style, illustration style, motion principles, light/dark |
| 4. **UI Kit, then Figma prototype** (3 fully separate theme concepts — own theme, components, layout — → user pick → validated kit board → smallest representative screen set in the chosen theme mode(s), no code) | [references/design.md](references/design.md) | Figma Foundations + prototype screens, `sample-design.md`, draft `build-prompt.md` |
| **GATE 1** | — | User approves style, colors, type, layout, navigation, graphics, motion direction |
| 5. Complete Figma design (every screen & state, responsive, chosen theme mode(s), a11y) | [references/design.md](references/design.md) | `design-system.md`, `screen-specifications.md`, `ux-flows.md` |
| 6. Graphics & app icon (3 icon concepts → final + exports; icon set from the chosen package, custom illustrations, splash & onboarding visuals) | [references/visual-quality.md](references/visual-quality.md) | Figma `09 · App icon` and `10 · Graphics` pages, export-ready assets |
| 7. Motion system + **key-moment prototypes in Figma** (success/correct action, level or task complete, error, splash, onboarding) | [references/motion-flutter.md](references/motion-flutter.md) | `motion-system.md`, Figma `11 · Motion` page |
| 8. Development spec — always **MVVM**; asks first: which **state management** drives the ViewModels (Provider recommended) and the **MVVM folder structure** (feature-first recommended), unless the project's rules decide them; then **architecture & data contract** (folders, state management, GoRouter routes, models, repositories, mock data layer) + completeness audit | [references/build-prompt.md](references/build-prompt.md), [references/audit.md](references/audit.md) | `build-prompt.md`, `completeness-checklist.md` |
| Store assets (any time after Gate 1) | [references/store-assets.md](references/store-assets.md) | Play/App Store screenshots + feature graphic (`/remaster-store-assets`) |
| **GATE 2** | — | Explicit "yes" to convert Figma into Flutter |
| 9. Flutter implementation — 9a design system & tokens · 9b screens & routing · 9c interactive states & mock data · 9d graphics, motion & real data | [references/implementation.md](references/implementation.md) | Flutter code, one sub-step at a time |
| 10. Visual & technical audit (scripted) | [references/implementation.md](references/implementation.md) | `flutter analyze`, unit/widget/golden/integration tests, emulator screenshots diffed against Figma exports, fixes until criteria pass, then the final `README.md` (store-ready features + Figma link with verified access) |

No app code is written in Phases 1–8 — everything before Gate 2 is research, Figma and specs.

## Engagement approval (end of Phase 2b)

Present the core loop, the chosen mechanics with their expected user benefit, and the ethical checklist. Add retention-specific UI or functionality only after the user approves; record it in `status.md`.

## Gate 1 (end of Phase 4)

Present the prototype (Figma link + screenshots of every screen in each chosen theme), then ask the user to approve or revise: visual style, colors (each chosen theme), typography, layout, navigation, graphics and animation direction. Revise and re-present as often as needed. Record the approved decisions at the top of `design-direction.md` under `## Approved` with the date. Phase 5+ builds on the approved direction, never starts over.

## Gate 2 (end of Phase 8)

First run the **final Figma audit** (`figma-structure.md`) and show its page-by-page status; if anything required is IN PROGRESS or BLOCKED, say so plainly before asking. Ask: **"The Figma design is complete and audited. Shall I convert it into Flutter code?"** Restate the platform and key build choices (new vs existing project, the state management and project structure the user chose in Phase 8) so the user can correct them. Start Phase 9 only on an explicit yes; otherwise stop with the design handoff: deliverables with paths, verified vs inferred, open questions, and the verified Figma link (or a clearly labeled Figma-ready spec).

## Token efficiency

- Keep this file to workflow, gates and routing; detailed instructions live in `references/` and are read only in their phase.
- Load specialist skills only for the current phase (table above). Ponytail is for coding, refactoring and code review only — never research or Figma design.
- Never read a whole codebase when a targeted inspection is enough; don't re-read files or skill instructions already in context; avoid repeated research, unnecessary tool calls and verbose command output (filter with `head`, `grep`, `--quiet`).
- Save each phase's result in a concise Markdown artifact and reuse it as the handoff; don't repeat rules across files.
- Don't regenerate completed deliverables unless requirements change.
- Prefer the simplest solution that keeps correctness, security, accessibility and approved design quality; finish each task in as few necessary steps as possible without skipping verification.

### Handoff file and fresh sessions
Keep `redesign/<app-slug>/status.md` (≤ 20 lines): current phase, approved decisions, Figma link + key node ids, open questions, next step. Update it at the end of every phase. Keep `redesign/<app-slug>/decisions.md` as the full history: append every decision, approval, rejection and correction the moment the user makes it (date · decision · the user's words), so a later command or a new chat knows everything that was said.

Suggest a fresh session (the user runs `/clear` or opens a new one) at these points, starting with: *"Use remaster. Read `redesign/<app-slug>/status.md` and continue."*
- after **Gate 1** (research is done; Phase 5 needs only the artifacts and the Figma file),
- after **Gate 2** (coding needs only `build-prompt.md`, `status.md` and the Figma link),
- when switching to an unrelated task, or when context is mostly old tool output.

Context commands to suggest to the user in Claude Code: `/context` (see what fills the context), `/compact` (summarize while continuing a long phase), `/clear` (start fresh at the points above), `/model` (a lighter model for routine steps like exports, renames and test runs; the strongest model for direction, full design and architecture).

When a session resumes, read `status.md` first, then only the artifacts the current phase needs, and continue from the last completed phase.
