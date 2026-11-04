---
name: remaster-sample
description: Remaster command — design three app-specific theme concepts, the UI Kit and a representative Figma prototype (light, dark or both — asked first) for an app redesign, then stop at Gate 1 for approval. Requires app-dossier.md. Use when the user wants the sample screens, a design concept, or runs /remaster-sample.
---

# /remaster-sample

Run **Phases 3–4 and Gate 1** of the `remaster` workflow.

0. Run the **Update check** in the `remaster` skill's `SKILL.md` (once per session).
1. Read `redesign/<app-slug>/status.md` and `app-dossier.md`. If the dossier is missing, run `/remaster-research` first.
2. Read the `remaster` skill's `SKILL.md`, `references/design.md` and `references/visual-quality.md`.
3. Load only the Phase 3–4 skills from the skills-per-phase table.
4. Ask **"Light theme, dark theme, or both?"** (`design.md` → Theme mode) and record it. Then present three theme concepts (`design.md` → Three theme concepts) — three separate samples built from scratch, each with its own theme, components, layout and navigation, passing the distinctness check and wait for the user's pick; then build and validate the UI Kit (`references/ui-kit.md`) and the smallest representative screen set (with reasons) built only from it, **each in the chosen theme mode(s)**, with the self-review loop.
5. Present the Figma link and screenshots and ask for Gate 1 approval. **No code.** Update `status.md`.
