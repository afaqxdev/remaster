---
name: remaster-audit
description: Remaster command — run the scripted visual and technical audit of a Flutter redesign: flutter analyze, unit/widget/golden/integration tests, emulator screenshots compared with Figma exports, performance, accessibility and reduced motion. Use when the user wants to verify or QA the built app, or runs /remaster-audit.
---

# /remaster-audit

Run **Phase 10** of the `remaster` workflow.

0. Run the **Update check** in the `remaster` skill's `SKILL.md` (once per session).
0b. **Context first** (`remaster` skill's `SKILL.md` → Context first): read this chat from the start, then `status.md` and `decisions.md`; write any decision missing from the files into them; say back in 3–5 lines what's approved and what you'll do next. Only then start the steps below.
1. Read the `remaster` skill's `references/implementation.md` → "Phase 10" (Game mode with Unity: `references/unity-build.md` §6 and `game-mode.md` §5 instead — EditMode/PlayMode tests, low-end device profiling, device screenshots vs Figma, batch builds).
2. Run every step (project rules: `scripts/rules_check.py` with the thresholds from `rules-checklist.md` plus its manual items — every violation is a finding; static analysis, tests, goldens, emulator screenshots vs Figma via `get_screenshot`, diff, performance, accessibility, reduced motion).
3. Fix what fails and repeat until the acceptance criteria in `build-prompt.md` pass.
4. Report honestly: passed, fixed, not verified.
5. Write the final `README.md` (`implementation.md` → Phase 10 step 7): verified main features for the store description, the store description draft, and the Figma link with each access email verified in the Share dialog.
