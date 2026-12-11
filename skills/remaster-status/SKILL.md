---
name: remaster-status
description: Remaster command — show where a redesign project stands (current phase, approvals, Figma link, open questions, next command) from redesign/<app-slug>/status.md. Use when the user asks for progress or status of a redesign, or runs /remaster-status.
---

# /remaster-status

0. Run the **Update check** in the `remaster` skill's `SKILL.md` (once per session).
0b. **Context first** (`remaster` skill's `SKILL.md` → Context first): read this chat from the start, then `status.md` and `decisions.md`; write any decision missing from the files into them; say back in 3–5 lines what's approved and what you'll do next. Only then start the steps below.
1. Find `redesign/*/status.md` in the working directory (ask which one if there are several).
2. Summarize in at most 8 lines: phase, gates passed, Figma link, artifacts present, open questions.
3. End with the single next command to run (`/remaster-engagement`, `/remaster-sample`, `/remaster-motion`, `/remaster-build`, …).
Read nothing else.
