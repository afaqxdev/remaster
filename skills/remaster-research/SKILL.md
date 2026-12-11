---
name: remaster-research
description: Remaster command — run only the research phases (Step 0 discovery + Phases 1–2) for an app redesign: store listing, reviews, competitor teardown, feature and screen inventory, do-not-copy list. Produces app-dossier.md and status.md. Use when the user wants to research or analyze an existing app before redesigning it, or to study competitors for a new app idea (Idea mode), or runs /remaster-research.
---

# /remaster-research

Run **Step 0 and Phases 1–2 only** of the `remaster` workflow.

0. Run the **Update check** in the `remaster` skill's `SKILL.md` (once per session).
0b. **Context first** (`remaster` skill's `SKILL.md` → Context first): read this chat from the start, then `status.md` and `decisions.md`; write any decision missing from the files into them; say back in 3–5 lines what's approved and what you'll do next. Only then start the steps below.
1. Read the `remaster` skill's `SKILL.md` (rules, Step 0, skills-per-phase table) and `references/research.md`.
2. Ask the Step 0 questions in one message (app/link or an app idea, platform, APK/IPA with the supply guide, project, assets, deliverables, monthly budget — 0 means free options only).
3. If the user gave an idea, run **Idea mode** first (`research.md`: shortlist 2–3 competitors → user's OK → the user installs them on their phone → pull, teardown, walkthrough → our feature list). Then do the research exactly as `research.md` describes; label every claim `[verified]`, `[inferred]` or `[assumption]`.
4. Write `redesign/<app-slug>/app-dossier.md` and `status.md`, and the same research as text boards on the Figma file's **01 · Research** page (`research.md` → Research boards in Figma); put the Figma link in `status.md`.
5. Stop. Tell the user the next command is `/remaster-sample` (or `/remaster` to continue the whole flow).

Never open the original's screenshots again after writing the inventory.
