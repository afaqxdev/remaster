---
name: remaster-build
description: Remaster command — implement the approved Figma design in Flutter (9a tokens and core widgets, 9b screens and routing, 9c states with injected mock data, 9d graphics, motion and real data). Only runs after Gate 2. Use when the user approves converting the final Figma design to Flutter code (or to a Unity game in Game mode), or runs /remaster-build.
---

# /remaster-build

Run **Phase 9** of the `remaster` workflow.

0. Run the **Update check** in the `remaster` skill's `SKILL.md` (once per session).
0b. **Context first** (`remaster` skill's `SKILL.md` → Context first): read this chat from the start, then `status.md` and `decisions.md`; write any decision missing from the files into them; say back in 3–5 lines what's approved and what you'll do next. Only then start the steps below.
**Game mode (Unity):** read `status.md`, then follow the `remaster` skill's `references/unity-build.md` instead of the Flutter steps below (ask first → U9a–U9e → tests and profiling).

1. Read `status.md` and `build-prompt.md`. If Gate 2 isn't recorded, ask: "The Figma design is complete and audited. Shall I convert it into Flutter code?" and wait for an explicit yes. If `status.md` has no state management or project structure, ask both first (`build-prompt.md` → Ask first) — never pick silently.
2. Read the `remaster` skill's `references/implementation.md` and `references/motion-research.md`; load `ponytail` and Figma's `figma-implement-motion`.
3. **Project rules first** (`references/implementation.md`): find and read every rules file, write `rules-checklist.md`, and follow the rules over Remaster's defaults. Before each screen, re-read them and look for what to reuse; after each screen, run `scripts/rules_check.py` and `flutter analyze` and fix every error. Work one sub-step at a time (9a → 9d), verifying each. UI depends only on injected interfaces; 9c → 9d changes DI bindings only.
4. Never simplify the design to write less code. Update `status.md`.
