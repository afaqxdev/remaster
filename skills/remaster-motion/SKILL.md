---
name: remaster-motion
description: Remaster command — design the key-moment animations (success, level/task complete, errors, splash, onboarding) as Figma Motion timelines with springs that map 1:1 to Flutter, plus motion-system.md. Use when the user wants animations or motion designed in Figma, or runs /remaster-motion.
---

# /remaster-motion

Run **Phase 7** of the `remaster` workflow.

0. Run the **Update check** in the `remaster` skill's `SKILL.md` (once per session).
0b. **Context first** (`remaster` skill's `SKILL.md` → Context first): read this chat from the start, then `status.md` and `decisions.md`; write any decision missing from the files into them; say back in 3–5 lines what's approved and what you'll do next. Only then start the steps below.
1. Read `status.md`; Gate 1 must be approved.
2. Read the `remaster` skill's `references/motion-research.md` and `references/motion-flutter.md`; for a game also `references/game-design.md` §6, which decides what moves and how much; load Figma's `figma-use` + `figma-use-motion` skills.
3. Build one Figma Motion timeline per key moment (fallback: Smart Animate keyframes), modern vocabulary, `CUSTOM_SPRING` bounce values, reduced-motion notes.
4. Verify with `get_motion_context`; write `motion-system.md` with the Flutter mapping per beat. Update `status.md`.
