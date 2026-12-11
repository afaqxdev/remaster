---
name: remaster-sample
description: Remaster command — design three app-specific theme concepts, the UI Kit and a representative Figma prototype (light, dark or both — asked first) for an app redesign, then stop at Gate 1 for approval. Requires app-dossier.md. Use when the user wants the sample screens, a design concept, or runs /remaster-sample.
---

# /remaster-sample

Run **Phases 3–4 and Gate 1** of the `remaster` workflow.

0. Run the **Update check** in the `remaster` skill's `SKILL.md` (once per session).
0b. **Context first** (`remaster` skill's `SKILL.md` → Context first): read this chat from the start, then `status.md` and `decisions.md`; write any decision missing from the files into them; say back in 3–5 lines what's approved and what you'll do next. Only then start the steps below.
1. Read `redesign/<app-slug>/status.md` and `app-dossier.md`. If the dossier is missing, run `/remaster-research` first.
2. Read the `remaster` skill's `SKILL.md`, `references/domain-immersion.md`, `references/signature-elements.md`, `references/slop-check.md`, `references/design.md` and `references/visual-quality.md`.
3. Load only the Phase 3–4 skills from the skills-per-phase table.
4. Ask **"Light theme, dark theme, or both?"** (`design.md` → Theme mode) and record it. Never guess the theme mode — wait for the answer. Do the domain immersion (`domain-immersion.md`: study the people and domain, principles, one seed per concept; read `samples-log.md` and `~/.remaster/design-history.md`; roll the design dice with the `remaster` skill's `scripts/design_dice.py` (add `--game` for a game, and follow `references/game-mode.md` for the game UI kit) and build each seed on its draw). Research navigation, typography and onboarding (`signature-elements.md`) and write the three research boards. Then present three theme concepts (`design.md` → Three theme concepts) — three separate samples built from scratch, each with its own theme, components, layout and navigation, passing the distinctness check against each other and every logged sample, the swap test and the slop check (`slop-check.md`, no open sign) — log them, and wait for the user's pick; then build and validate the complete UI Kit in the chosen sample's style — every component group in `references/ui-kit.md` §1b, nothing missing — and the smallest representative screen set (with reasons) built only from it, **each in the chosen theme mode(s)**, with the self-review loop.
5. Run the usability test (`design.md` → Usability test): give the user the test kit for 3–5 real people, or run a clearly labeled expert review; fix serious findings. Then present the Figma link, screenshots and findings and ask for Gate 1 approval. **No code.** Update `status.md`.
