---
name: remaster-store-assets
description: Remaster command — design Google Play and App Store screenshots and the Play feature graphic from the approved Figma design and UI Kit: a narrative, screenshot count and 1–3 visual directions derived from the app, length-checked captions, light/dark sets, exact store sizes, policy-safe copy, and flattened exports. Use when the user wants store screenshots, app store images, a feature graphic or store listing graphics, or runs /remaster-store-assets.
---

# /remaster-store-assets

Design the store listing graphics. Read the `remaster` skill's `references/store-assets.md` and `references/store-recipes.md` and follow them. Pictures that only put a phone and a caption on a background are not accepted.

0. Run the **Update check** in the `remaster` skill's `SKILL.md` (once per session).
0b. **Context first** (`remaster` skill's `SKILL.md` → Context first): read this chat from the start, then `status.md` and `decisions.md`; write any decision missing from the files into them; say back in 3–5 lines what's approved and what you'll do next. Only then start the steps below.
1. Read `redesign/<app-slug>/status.md`. Gate 1 must be approved and the Figma design must exist; if not, say what's missing and stop.
2. Ask the brief in one message (stores, devices, count, locales, audience, style + tone, brand constraints, photos vs. graphics, promo video) — skip anything the dossier, direction or UI Kit already answers.
3. Study 8–10 competitor listings and the user's reference links, then derive the narrative and count, one idea line and recipe per picture; present 1–3 suitable directions (pictures 1–2 and a feature graphic each, with why they fit), run all three checks of `store-recipes.md` on them, then show them on a Figma page "Store assets"; the user picks.
4. Build the full set + feature graphic in the chosen direction, in each theme mode the app has, from the UI Kit and real screens only. Self-review (thumbnail test, contrast, policy list).
5. Export flattened PNG/JPEG at exact sizes to `redesign/<app-slug>/store-assets/`, write `store-assets.md`, update `status.md`.
Never show features the app doesn't have, other brands' marks, rankings, prices or fake reviews.
