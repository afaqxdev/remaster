# Phases 9–10: Figma → Flutter, then visual & technical audit (only after Gate 2)

Follow `build-prompt.md` as the source of truth; read the approved Figma frames (`get_design_context` / `get_screenshot` / `get_variable_defs`) for exact values.

## Phase 9 — Implementation

### Before writing code
### Project rules first (new and existing projects)
1. **Find every rules file** before Phase 8 and again before Phase 9: `rules.md`, `RULES.md`, `CLAUDE.md`, `AGENTS.md`, `.cursorrules`, `.cursor/rules/*`, `.github/copilot-instructions.md`, `docs/*rules*`, `CONTRIBUTING.md`, `analysis_options.yaml`, plus any rules the user pasted or pointed to. Read each one completely. None found → ask once whether the user has any.
2. **Write `redesign/<app-slug>/rules-checklist.md`:** one line per rule — the rule, its source file and section, and how it's checked (`rules_check.py` id, `flutter analyze`, or manual). Put the rules' thresholds into the check command (e.g. a 200-line screen limit → `--max-screen-lines 200`; localization on → `--l10n on`).
3. **The rules override Remaster's defaults.** Their state management, folder structure, naming, file-size limits, token files (`app_colors.dart`, `app_dimens.dart`…), asset constants, localization, layering (screen → viewmodel → repository → service) and data rules replace the matching defaults in `build-prompt.md` and this file. Priority: existing working architecture → explicit task/design → the project's rules → Remaster defaults → general best practice. If a rule can't be followed in one place, say so and why — never break it silently.
4. **Before every screen,** follow the project's own workflow; at minimum: re-read the rules; look in the token files, shared components, the feature's widgets, the `.arb` files and the existing viewmodel/repository for what to reuse; plan the file breakdown so the screen stays under the size limit — **never write a file past the limit and split it later**: list the files first (screen, one widget file per section, viewmodel, models), then write each one; with no limit in the rules, a screen stays under 200 lines and any other file under 300; note what's reused and what's new (and add new values to the token files, new strings to every `.arb`, new shared widgets to the shared folder).
5. **After every screen and at the end of every sub-step:** run
   ```bash
   python3 <remaster skill folder>/scripts/rules_check.py <project> --max-screen-lines <N> --max-file-lines <N> --l10n <auto|on|off>
   flutter analyze
   ```
   then the manual items in `rules-checklist.md` (and the project's own "done" checklist). Fix every error before moving on; warnings get fixed or a written reason. A screen with an open violation is not done, and the result goes into `status.md`.
6. **Mock data:** if the rules forbid fake or placeholder data, mock implementations live only in tests (and in a prototype the user explicitly asked for); the app talks to the real repository contracts, and any backend that doesn't exist yet is reported as a missing dependency — never shown as working.

- **Existing project:** read its rules (CLAUDE.md, README, `analysis_options.yaml`, folder conventions, state management, routing, DI) and follow them. Preserve working business logic, dependencies, architecture and configuration; any change to them needs a reason and the user's approval.
- **Faithfulness:** if any part of the design can't be built faithfully in Flutter (performance, platform limits, package gaps), stop and explain the limitation with a proposed solution before substituting a different design.

### Ponytail (code simplicity — used alongside the Flutter and design skills, not instead of them)
Before coding, check that the `ponytail:ponytail` skill is installed and load it; if it isn't, tell the user and don't claim to follow it. Apply it like this:
1. **Inspect before changing:** read the project structure, rules, related files and existing implementations first.
2. **Reuse:** existing widgets, utilities, theme tokens, dependencies and architectural patterns before new ones.
3. **YAGNI:** no unnecessary abstractions, files, packages, layers or clever solutions.
4. **Preserve project rules:** existing architecture, state management, localization, responsive patterns and conventions.
5. **Focused changes:** the smallest complete solution that satisfies the approved Figma design and the functional requirements.
6. **Keep quality:** never drop validation, error handling, accessibility, security or tests to write less code.
7. **Verify:** run tests, static analysis and visual comparison; review affected and dependent code (`ponytail:ponytail-review`) before calling anything done.

**Ponytail simplifies the implementation, never the design.** Custom graphics, approved animations, responsive layouts and every UI detail in the Figma design are requirements, not code to skip.

### Build order — one sub-step at a time, verify before moving on
- **9a · Design system & tokens:** generate `ThemeData` / `ColorScheme` / `ThemeExtension` (every mode), text styles, spacing/radius constants and `AppMotion` from `design-tokens.json`; build the core primitives (Button, IconButton, Tile, Key, TextField, Toggle, Banner, SettingsRow, Floating Nav, Sheet) with all states; a widget-gallery screen + golden tests for each primitive.
- **9b · Screens & routing:** scaffold every screen from `screen-specifications.md` with the GoRouter table from the spec; static layouts at all breakpoints; navigation, back behavior and deep links working.
- **9c · Interactive states & mock data — via dependency injection** (unless the project's rules forbid fake data — then see Project rules first, step 6): UI widgets depend only on **repository/service interfaces** provided through the DI that fits the chosen state management (Provider above the screen, Riverpod providers, `get_it`, or constructor injection) and consumed by the ViewModels — Views never see repositories — never on concrete classes, HTTP clients or fixtures. Register **mock implementations** of those interfaces for 9c and implement every state (loading, empty, error, offline, success, validation) and interaction against them. Rule: switching 9c → 9d must change only the DI registration (provider overrides / bindings), with **zero edits to UI widgets** — verify by diffing the `screens/`, `widgets/` and `viewmodels/` folders before and after 9d.
- **9d · Graphics, motion & real data:** app icon (`flutter_launcher_icons`), native splash (`flutter_native_splash`), SVG graphics (`flutter_svg`, theme-colored), animations from the Figma Motion timelines (`get_motion_context` → Flutter via the mapping table in `motion-research.md`: one `AnimationController` per moment, `Interval` per track, `SpringDescription.withDurationAndBounce` for springs) and `motion-system.md`, then swap mocks for real repositories behind the same interfaces.

### Quality while building
- `flutter analyze` clean; unit tests for logic, widget tests for components, integration tests for critical journeys.
- Security (OWASP Mobile Top 10): validate all external/deep-link input, no hard-coded secrets, sensitive data in secure storage, HTTPS only, minimal permissions.
- Version control: small logical commits per feature; PR with a review checklist (lint, tests, screenshots). Commit/push only when the user asks.

## Phase 10 — Visual & technical audit (scripted; repeat until acceptance criteria pass)
Claude Code can view images (Read a PNG) and the Figma MCP exports frames, so the visual check is real — but script it so it's repeatable:
1. **Static:** `flutter analyze` (zero issues) and `dart format --set-exit-if-changed .`.
2. **Tests:** `flutter test` (unit + widget) and golden tests (`matchesGoldenFile`) for primitives and key screens in each chosen theme and small/large sizes; `flutter test integration_test` (or Patrol / Maestro flows) for critical journeys.
3. **Screenshots:** drive each screen/state on an emulator per target platform (integration test or Maestro flow) and capture (`adb exec-out screencap -p > shots/<screen>.png`, or the iOS simulator tool); export the matching Figma frames with `get_screenshot` into `figma/<screen>.png`.
4. **Diff:** compare each pair with a small script (ImageMagick `compare -metric AE -fuzz 5%` or a pixel-diff script) and also open both images to judge spacing, type, color and graphics; list every discrepancy, fix, re-run. Put each Flutter screenshot beside its Figma frame on Figma `15 · Design QA` with its differences and fix status.
5. **Performance & accessibility:** profile mode (no jank on key transitions), startup time, asset size; TalkBack/VoiceOver labels, contrast, touch targets, text scaling, reduced motion; platform behavior (back gesture, system bars, haptics).
   **Engagement:** every measurement-plan event fires once with the right properties; streaks, reminders and notifications can be turned off; no dark pattern from the ethical checklist slipped in.
6. **Report honestly:** what passed, what was fixed, what wasn't verified. Add a `code-reviewer` report and `ponytail:ponytail-review` on the changes.
7. **Final `README.md` (last step, after the audit passes)** — in the app project's root (update the existing README instead of replacing it):
   - **App:** name, one-line pitch, platforms, how to run it.
   - **Architecture:** the state management and project structure the user chose (and why, in one line each), with the real folder tree of `lib/`.
   - **Main features (must appear in the Play Store / App Store description):** only features that are built and verified in the audit, each as one benefit-first line, most important first. Mark which ones the store description must include.
   - **Store description draft:** Play short description (≤ 80 characters) and full description (≤ 4,000 characters) built from those features — no claims the app can't back up (same copy rules as `store-assets.md` §4).
   - **Design:** the Figma file link (the file URL, never a session or prototype-only link) and the access table below.
   - **Figma access:** share the file with every email in the access list from Step 0 (view or edit as recorded). The Figma MCP can't share files: share it through Figma's **Share** dialog — the user does it, or Claude does it in the browser only after the user confirms the exact emails. Then **verify** each email appears in the file's Share dialog with the right role. Write a table `Email | Role | Verified (date)`; any email not verified is marked **NOT SHARED** with the reason. Never write "shared" for an email you didn't see in the Share dialog.
