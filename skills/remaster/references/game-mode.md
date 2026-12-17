# Game mode — how the workflow changes for a game

Use when the app is a **game** (store category Games, or the user says so). The workflow and gates stay the same. Games get their own research focus, **their own design guide (`game-design.md`)** and their own build target (Unity instead of Flutter).

## 1. Step 0 additions (ask in the same message)
- **Engine:** Unity (recommended for 3D, rich effects and most mobile games) · Flutter + Flame (simple 2D casual games) · other. Never pick silently.
- Unity version (LTS) and render pipeline (URP recommended for mobile) · orientation (portrait / landscape) · target devices (low-end Android matters for effects) · monetization (rewarded ads, IAP, none) · existing Unity project path (inspect read-only).

## 2. Research (Phases 1–2, on top of `research.md`)
For the game and 2–3 genre competitors (Idea mode works the same, `research.md`), record as text: **core loop** (what the player does every 30 s), **meta loop** (progression, collection, upgrades), **economy** (soft and hard currency, sinks, sources), **FTUE** (first-time user experience: first 3 minutes, tutorial style, time to first win), **HUD** (what's on screen while playing and where), **session length**, **monetization placements** (where ads and offers appear), what players praise and hate in reviews (controls, difficulty spikes, ads, pay-to-win). Write a **Game teardown** board on `01 · Research`.

`app-dossier.md` keeps its layout (`research.md`) with these game sections in place of the user-journey ones: `## Core loop` · `## Meta loop` · `## Economy` · `## First 3 minutes` · `## Difficulty curve` · `## HUD` · `## Monetization placements` · `## Praise and complaints`.

## 3. Design (Phases 3–7)
Follow **`game-design.md`**, the only design guide for games: understanding the play, quality references, three directions with four real screens each, the gameplay screen, glossy finish, juice, first minute, UI kit, icon. Then pass **`sample-gate.md`** before showing anything. The app design guides don't apply, except the parts `game-design.md` names.

## 4. Build in Unity (Phases 8–10, after Gate 2)
Follow `references/unity-build.md`: the ask-first decisions (Unity version, URP, uGUI or UI Toolkit, architecture, async, tweening, services), the project structure and code standards, the graphics pipeline for the glossy 3D look (Clear Coat / MatCap materials, reflection probes, rendered icons, TMP presets, quality levels), the U9a–U9e implementation phases, and tests, profiling and builds.

## 5. Audit and store assets
- **Audit:** Unity screenshots on real devices or simulators compared with Figma; 60 fps on a low-end target with the profiler (draw calls, UI overdraw, GC allocations); test every popup in both orientations if supported, the safe area, reduced effects and colour-blind tiers.
- **Store assets** (`store-assets.md`): the first screenshot shows real gameplay with the core loop; the feature graphic shows the key art, the app icon and the name.
