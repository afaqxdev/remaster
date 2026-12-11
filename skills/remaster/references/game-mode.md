# Game mode — glossy 3D game UI, built in Unity

Use when the app is a **game** (store category Games, or the user says so). The workflow, gates and rules stay the same; this guide changes the research focus, the visual language, the UI kit and the build target (Unity instead of Flutter). Anything not covered here follows the normal guides.

## 1. Step 0 additions (ask in the same message)
- **Engine:** Unity (recommended for 3D, rich effects and most mobile games) · Flutter + Flame (simple 2D casual games) · other. Never pick silently.
- Unity version (LTS) and render pipeline (URP recommended for mobile) · orientation (portrait / landscape) · target devices (low-end Android matters for effects) · monetization (rewarded ads, IAP, none) · existing Unity project path (inspect read-only).

## 2. Research (Phases 1–2, on top of `research.md`)
For the game and 2–3 genre competitors (Idea mode works the same, `research.md`), record as text: **core loop** (what the player does every 30 s), **meta loop** (progression, collection, upgrades), **economy** (soft and hard currency, sinks, sources), **FTUE** (first-time user experience: first 3 minutes, tutorial style, time to first win), **HUD** (what's on screen while playing and where), **session length**, **monetization placements** (where ads and offers appear), what players praise and hate in reviews (controls, difficulty spikes, ads, pay-to-win). Write a **Game teardown** board on `01 · Research`.

## 3. Visual language — glossy, juicy, 3D
Game UI speaks its own genre language. Here **gradients, gloss, bevels, outlines, drop shadows and reward glows are allowed** — they make buttons feel pressable and rewards feel valuable. The slop check (`slop-check.md`) still applies to spacing, copy, hierarchy, emoji and generic AI art, with the exceptions in §7.

**The material decides the look.** Each sample is built around one material from its design-dice draw (`design_dice.py <slug> --game`: world, material, frame style, button shape, type genre, palette, light, HUD layout, icon style, motion, onboarding, hue — the three samples differ on every axis). The game's own setting always wins: when the game already has a world (a kitchen, a space war), the drawn world only flavours the UI frames. Materials such as e.g. glossy jelly candy, oily liquid chrome, glazed ceramic, carved wood with brass, frosted ice, toy plastic. Define it once and apply it everywhere:

| Layer of a glossy button or panel (top to bottom) | Rule |
|---|---|
| Gloss highlight | a soft white strip or ellipse on the top third, 30–60% opacity, following one light direction |
| Body | a vertical gradient in one hue: lighter top → deeper bottom (no hue jumps, e.g. no purple→blue) |
| Inner stroke / bevel | a 2–4 px lighter edge on top, darker on the bottom, so it reads as raised |
| Outer stroke | a dark outline in a deep shade of the body hue, 3–6 px, keeps it readable on busy scenes |
| Ledge | a darker "base" under the button, 6–10 px, that the button presses into |
| Drop shadow | soft, offset down, tinted toward the scene — never pure black |

- **One light source** for the whole game (e.g. top-left); every highlight, bevel and shadow follows it.
- **Hierarchy through material, not only colour:** the primary action (Play, Claim) is the brightest, glossiest element on the screen; secondary buttons are flatter or muted; destructive actions are clearly different.
- **Type:** a chunky display face for titles, numbers and buttons — with an outline and a drop shadow or underlay, often a vertical gradient fill — plus a plain, very readable face for body text. Researched and justified like any font (`signature-elements.md` §2); licence checked for games.
- **3D assets:** currencies (coins, gems, energy), chests, power-ups, characters and icons are **rendered 3D objects** in the chosen material — from Blender or an image generation tool with consistent lighting and camera angle — exported as transparent PNGs. Never generic blobs, never one object in a different style.
- **Colour:** every colour gets its written reason (`design.md`); semantic game colours (reward gold, danger red, rare/epic/legendary tiers) are a designed set, colour-blind safe (pair every tier colour with a shape or label).
- **Readability:** text over gameplay always has an outline or a backing panel; touch targets 48 dp minimum, 64+ for main actions; key controls in thumb reach for the chosen orientation; safe areas and notches respected.

## 4. Game UI kit (after the sample is picked, replaces the app kit list)
Every component in every state (normal, pressed, disabled, locked, notification badge, both orientations if used):
- **Buttons:** primary (Play), secondary, icon buttons, close, back, currency button (price + icon), rewarded-ad button, toggle.
- **Panels and frames:** popup frame, ribbon / banner title, tabs, cards (level, item, character, offer), tooltips, toasts.
- **HUD:** currency bars with + buttons, health / energy / progress bars, score and combo counters, timer, pause button, objective tracker, joystick or tap zones if used.
- **Rewards:** stars (empty, filling, full), chests (closed, shaking, opening, open), currency fly-to-counter, level-up burst, rarity frames.
- **Screens:** loading/splash, main menu or lobby, level map / select, in-game HUD, pause, win and lose results, shop / IAP, daily reward, inventory / characters, settings, leaderboard, tutorial overlays and hand pointer, rewarded-ad offer popup, no-internet and error popups.
- A coverage table: component · states · where used · Unity prefab name.

## 5. Juice — motion that makes it feel alive
Designed on `11 · Motion`, built in Unity with DOTween (free) or Animator:
- Button press: squash 0.92 → overshoot 1.05 → 1.0 in ~200 ms, with a haptic tick.
- Popups: scale in with a slight overshoot and a backdrop fade; close faster than open.
- Rewards: burst particles, coins fly in an arc to the counter, the counter ticks up and pulses.
- An idle gloss sweep across the primary button every few seconds; stars land one by one with a punch.
- Screen shake and flashes only for big moments, with a **reduced-effects** setting (turns off shake, flashes and heavy particles).

## 6. Build in Unity (Phases 8–10, after Gate 2)
Follow `references/unity-build.md`: the ask-first decisions (Unity version, URP, uGUI or UI Toolkit, architecture, async, tweening, services), the project structure and code standards, the graphics pipeline for the glossy 3D look (Clear Coat / MatCap materials, reflection probes, rendered icons, TMP presets, quality levels), the U9a–U9e implementation phases, and tests, profiling and builds.

## 7. Game-mode slop check
Allowed in games: gradients inside one hue, gloss, bevels, outlines, tinted drop shadows, reward glows, particles, bouncy motion on buttons and rewards. Still slop: hue-jumping gradients with no reason (purple→blue everywhere), several light directions, mixed materials or render styles, glows on everything so nothing leads, emoji icons, generic AI 3D blobs, unreadable text over gameplay, fake timers and pushy offers (`engagement.md`: no deceptive countdowns, fake scarcity, hidden loot-box odds — show odds where the store or law requires).

## 8. Audit and store assets
- **Audit:** Unity screenshots on real devices or simulators compared with Figma; 60 fps on a low-end target with the profiler (draw calls, UI overdraw, GC allocations); test every popup in both orientations if supported, the safe area, reduced effects and colour-blind tiers.
- **Store assets** (`store-assets.md`): the first screenshot shows real gameplay with the core loop; the feature graphic shows the key art, the app icon and the name.
