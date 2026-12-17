---
name: remaster-sample
description: Remaster command — design three theme concepts for an app or a game (each type has its own design guide), checked by a separate reviewer, then the UI Kit and a representative Figma prototype (light, dark or both — asked first), then stop at Gate 1 for approval. Requires app-dossier.md. Use when the user wants the sample screens, a design concept, or runs /remaster-sample.
---

# /remaster-sample

Run **Phases 3–4 and Gate 1** of the `remaster` workflow.

0. Run the **Update check** in the `remaster` skill's `SKILL.md` (once per session).
0b. **Context first** (`remaster` skill's `SKILL.md` → Context first): read this chat from the start, then `status.md` and `decisions.md`; write any decision missing from the files into them; say back in 3–5 lines what's approved and what you'll do next. Only then start the steps below.
1. Read `redesign/<app-slug>/status.md` and `app-dossier.md`. If the dossier is missing, run `/remaster-research` first.
2. **App or game?** Take it from `status.md` or the dossier (ask only if neither says) and follow one path:
   - **App:** read the `remaster` skill's `SKILL.md`, `references/domain-immersion.md`, `references/signature-elements.md`, `references/slop-check.md`, `references/design.md`, `references/visual-quality.md` and `references/sample-gate.md`.
   - **Game:** read `SKILL.md`, `references/game-mode.md`, `references/game-design.md` and `references/sample-gate.md`, plus only the parts of `design.md` that `game-design.md` names. **Don't load the app design guides**; their rules make games look like apps.
3. Load only the Phase 3–4 skills from the skills-per-phase table.
4. Ask **"Light theme, dark theme, or both?"** (`design.md` → Theme mode) and record it. Never guess it. Read `samples-log.md` and `~/.remaster/design-history.md`, including its Lessons.
   - **App:** study the people and domain, write the user's job and the quality bar, then three directions that answer the job differently (`domain-immersion.md` §3), each with at least four real screens. Research navigation, typography and onboarding (`signature-elements.md`) and write the three boards. Run the distinctness, swap and slop checks.
   - **Game:** write the play answers, the fantasy and the genre quality bar, then three directions with four screens each: gameplay, the satisfying moment, win, lobby (`game-design.md` §1–§7). Check the weak-design signs (§10).
   - **Both:** pass the **sample gate** with a separate reviewer before the user sees anything, show the scores, log the samples, and wait for the user's pick.
   - **After the pick:** the complete UI Kit in that style (app: `ui-kit.md` §1b; game: `game-design.md` §8), then the representative screen set built only from it, in the chosen theme mode(s), with the self-review loop and the gate again.
5. Run the usability test (`design.md` → Usability test): give the user the test kit for 3–5 real people, or run a clearly labeled expert review; fix serious findings. Then present the Figma link, screenshots and findings and ask for Gate 1 approval. **No code.** Update `status.md`.
