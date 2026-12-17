<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/logo-dark.svg">
  <img src="assets/logo.svg" alt="Remaster" width="360">
</picture>

### Turn any app into a premium Flutter app — and any game into a polished Unity game.

*Researched. Designed in Figma. Approved by you. Then built and audited.*

[![License: MIT](https://img.shields.io/badge/license-MIT-0E7C74?style=flat-square)](LICENSE)
[![Version](https://img.shields.io/badge/version-1.19.0-0E7C74?style=flat-square)](CHANGELOG.md)
[![Claude Code plugin](https://img.shields.io/badge/Claude_Code-plugin-0D2422?style=flat-square)](#install)
[![Agent Skills](https://img.shields.io/badge/Agent_Skills-compatible-0D2422?style=flat-square)](AGENTS.md)
[![Flutter](https://img.shields.io/badge/Flutter-3.x-2F8F4E?style=flat-square&logo=flutter&logoColor=white)](https://flutter.dev)
[![Unity](https://img.shields.io/badge/Unity-Game_mode-222C37?style=flat-square&logo=unity&logoColor=white)](#game-mode--unity)
[![Figma MCP](https://img.shields.io/badge/Figma-MCP_%2B_Motion-E9A23B?style=flat-square&logo=figma&logoColor=white)](#works-best-with)
[![Stars](https://img.shields.io/github/stars/afaqxdev/remaster?style=flat-square&color=0E7C74)](https://github.com/afaqxdev/remaster/stargazers)

<img src="assets/hero.svg" alt="Remaster turns an idea from any app into a new, original Flutter design: research, Figma design, Gate 1, motion, Gate 2, Flutter, audit" width="100%">

</div>

---

**Remaster** is an agent skill for Claude Code. Name any app on Google Play or the App Store — or just describe your idea — and it works like a **product designer first and a Flutter developer second**:

- **Researches** the app, its reviews and its competitors (from an idea: it studies 2–3 competitors on your own phone).
- **Designs** a modern, original redesign in **Figma**: light, dark or both (you choose), every screen and state, app icon, and animated key moments.
- **Stops for your approval** at two gates.
- **Builds** the approved design in **Flutter** (MVVM, following your project's rules) and audits it against Figma.
- **Games too:** a glossy 3D game UI, built in **Unity** with its own track.

It takes the *idea* from the original app, never its design.

## New in 1.18

- **Apps and games are designed by separate guides.** App rules such as quiet screens and few colours no longer apply to games.
- **A separate reviewer checks every sample before you see it.** It scores the screens against the best products in the category, every row needs 4 out of 5, and you see the scores. If nothing passes, you are told plainly and you decide.
- **Apps start from the user's job, games from the play.** At least four real screens for each of the three directions, and they differ in structure, not only in colour.
- **Your corrections are remembered.** What you reject becomes a lesson for the next project, stored only on your computer.

See the [changelog](CHANGELOG.md) for everything.

## Why Remaster

| Without Remaster | With Remaster |
|---|---|
| "Make an app like X" → a generic template or a near-copy | Research → a written list of needs → an **original** design on a blank canvas |
| Screens invented from screenshots | Feature list from store data, reviews, competitors and (optionally) your APK — every claim labeled *verified / inferred / assumption* |
| Code starts before anyone agreed on the look | **Gate 1**: you approve a Figma prototype in the theme mode you chose. **Gate 2**: you say yes before any code. |
| One template look for every app | An **app-aware** design system derived from each product's purpose, audience and brand — plus a colour-composition check and a design review on every screen |
| Samples look generic or don't fit the user | Every sample starts from the **user's job** (apps) or the **play** (games) and a quality bar from the category's best; a **separate reviewer** scores it before you see it; a swap test, slop check and design dice for small details keep it from looking like AI |
| Code that ignores your team's rules | Your `rules.md` / `CLAUDE.md` / `AGENTS.md` **override Remaster's defaults**, and a rules checker runs after every screen |
| "Add some animation" | Key moments built as **Figma Motion timelines** whose springs map 1:1 to Flutter |
| "Looks done" | Scripted audit: analysis, golden tests, emulator screenshots compared with Figma |

## How it works

<img src="assets/workflow.svg" alt="Remaster workflow: discovery, research, direction, prototype, Gate 1, full design, icon and graphics, motion, dev spec, Gate 2, Flutter build, audit" width="100%">

| Phase | What happens | You get |
|---|---|---|
| **0 · Discovery** | App **or just an idea** (Idea mode: study 2–3 competitors on your phone), platform, optional APK/IPA (with a safe "supply it yourself" guide), project, assets, **budget**, Figma access emails (0 = free providers only; features and design stay the same) | `status.md` |
| **1–2 · Research** | Store listing, review themes, a 5–10 competitor teardown (Idea mode: 2–3 studied hands-on on your phone), missing features, services & cost (free alternatives on a 0 budget) | `app-dossier.md` + do-not-copy list, also written on the Figma **01 · Research** page |
| **2b · Engagement** | Reasons users return or leave, core loop, chosen mechanics (progress, rewards, discovery, optional streaks, notifications), ethics checklist, measurement plan — **you approve before any retention UI** | `engagement-retention.md` |
| **3 · Direction** | Studies the domain and its people (e.g. patients' anxiety, journey, real-world clinic material), writes the user's job, a quality bar and design principles; three directions answer that job differently and pass a separate **sample gate** before you see them (games follow their own guide, below); then brand colour, palette check, type, shapes, icon & illustration style | `design-direction.md` |
| **4 · Prototype** | 3 app-specific theme concepts, each its own design (theme, components, layout, navigation), checked for AI-looking slop → your pick → the complete UI Kit (every component and state) → a small representative screen set in the theme you chose: light, dark or both | Figma file |
| **⛔ Gate 1** | You approve style, colours, type, layout, navigation, motion | — |
| **5 · Full design** | Every screen and state (loading, empty, error, offline…), responsive, accessible | `design-system.md`, `screen-specifications.md`, `ux-flows.md`, `design-tokens.json` |
| **6 · Icon & graphics** | Store-search research → 3 app-icon concepts that show the app's idea → final + Android/iOS exports; icon set from one modern icon package; custom illustrations | Figma `09 · App icon` & `10 · Graphics` pages |
| **7 · Motion** | Success, level-complete, errors, splash, onboarding as Figma Motion timelines | `motion-system.md` |
| **8 · Dev spec** | Always **MVVM** (View → ViewModel → Repository → Service); you pick what powers the ViewModels (Provider recommended, or Riverpod, Bloc, GetX…) and the MVVM folder structure — or it follows your project's rules; then architecture, DI, routes, data contract, mock data, acceptance criteria | `build-prompt.md`, completeness checklist |
| **⛔ Gate 2** | "The Figma design is complete and audited. Shall I convert it into Flutter code?" | — |
| **9 · Flutter** | Your project's rules first → 9a tokens & widgets → 9b screens & routes → 9c states (mocks only if your rules allow) → 9d graphics, motion, real data; `rules_check.py` + `flutter analyze` after every screen (file-size limits, no hardcoded colours/text/assets, no SDK calls in UI) | Flutter code |
| **10 · Audit** | Project-rules check, `flutter analyze`, unit/widget/golden/integration tests, emulator vs Figma diff, perf, a11y | Pass/fix report + final `README.md`: chosen state management and folder structure, store-ready main features and the Figma link, shared and verified for everyone on your access list |

## Game mode — Unity

A game is a different project from an app, so Remaster gives it its own track ([game-mode.md](skills/remaster/references/game-mode.md), [game-design.md](skills/remaster/references/game-design.md), [unity-build.md](skills/remaster/references/unity-build.md)). Step 0 asks whether it's a game and which engine: **Unity** (recommended for 3D and rich effects) or Flutter + Flame for simple 2D games.

| Phase | In Game mode |
|---|---|
| **Research** | Core loop, meta loop, economy, first-time experience, HUD, session length and monetization of the game and 2–3 genre competitors (Idea mode works for games too) |
| **Direction** | Starts from the play and the player's fantasy, with the genre's top games as the quality bar. Three directions, four real screens each: gameplay at real difficulty, the satisfying moment, the win, the lobby. A separate reviewer scores them before you see them |
| **Look** | Glossy, "oily" 3D game UI: layered buttons (gloss highlight, one-hue gradient, bevel, outline, ledge, tinted shadow), one light direction, one material per sample (jelly candy, liquid chrome, glazed ceramic, frosted ice…), rendered 3D coins, gems, chests and icons |
| **Game UI kit** | Buttons, frames and ribbons, HUD (currency, health, score, timer), rewards (stars, chests, coin fly-to-counter), and every screen: loading, lobby, level map, pause, win/lose, shop, daily reward, inventory, settings, tutorial |
| **Juice** | Squash-and-overshoot presses, bouncy popups, reward bursts and counters, gloss sweeps — with a reduced-effects setting |
| **Unity build** | You choose Unity version, URP, uGUI or UI Toolkit, architecture, async and tweening; then a set `Assets/_Project/` structure, C# code standards (ScriptableObject data, services behind interfaces, pooling, no per-frame allocations), a graphics pipeline (URP Clear Coat or MatCap gloss, reflection probes, rendered-icon scene, TextMeshPro presets, quality levels) and five build phases U9a–U9e |
| **Audit** | EditMode/PlayMode tests in batch mode, 60 fps profiling on a low-end Android phone, device screenshots vs Figma, scripted Android AAB / iOS builds |

Ethics still apply: no fake timers, pushy offers or hidden loot-box odds.

## Figma file structure

Every project gets the same Figma file layout ([details](skills/remaster/references/figma-structure.md)):

```
00 · Cover        01 · Research     02 · Direction    03 · Foundations
04 · Components   05 · Flows        06 · Prototype    07 · Screens
08 · States       09 · App icon     10 · Graphics     11 · Motion
12 · Store assets 13 · Handoff      14 · Validation   15 · Design QA
— Archive
```

Frames are named `<feature>/<screen>/<state>/<theme>` and every board carries a `Draft → In review → Approved` badge. Pages are created phase by phase, filled with real designs, checked by screenshot and tracked as COMPLETE / IN PROGRESS / BLOCKED / NOT STARTED — an empty page never counts as progress.

## Commands

| Command | What it does |
|---|---|
| `/remaster` | The whole workflow, with both approval gates |
| `/remaster-research` | Discovery + research → `app-dossier.md` |
| `/remaster-engagement` | Why users return or leave → core loop → the smallest set of ethical retention mechanics + measurement plan → `engagement-retention.md` |
| `/remaster-sample` | 3 theme concepts for an app or a game → sample gate by a separate reviewer → your pick → UI Kit → representative Figma screens (asks: light, dark or both) → Gate 1 |
| `/remaster-motion` | Key moments as Figma Motion timelines → `motion-system.md` |
| `/remaster-build` | Flutter build 9a → 9d, or the Unity build U9a → U9e in Game mode (only after Gate 2) |
| `/remaster-audit` | Scripted visual + technical audit |
| `/remaster-store-assets` | Google Play & App Store screenshots + feature graphic: studies 8–10 competitors first, gives every picture its own idea (not just a phone with a caption), a separate reviewer checks them, exact store sizes |
| `/remaster-status` | Where your project stands and the next command |
| `/remaster-help` | Quick reference |

Or just ask: *"Remaster the app at https://play.google.com/store/apps/details?id=… for Android."* or *"I want to build an app that helps patients book doctors."* or *"Remaster this puzzle game in Unity."*

Every command starts by reading the whole chat and the project's `status.md` and `decisions.md`, then tells you in a few lines what's approved and what it will do next — so nothing you said earlier gets lost.

## Install

**Claude Code (plugin marketplace)**

```
/plugin marketplace add afaqxdev/remaster
```

```
/plugin install remaster@remaster
```

Remaster also checks for a newer version each time you use it and asks whether to update. **Get updates automatically:** `/plugin` → **Marketplaces** → **remaster** → **Enable auto-update**. Third-party marketplaces don't auto-update by default; without it, update with `claude plugin update remaster@remaster`.

**Claude Code (manual)**

```bash
git clone https://github.com/afaqxdev/remaster.git
```

```bash
cp -R remaster/skills/* ~/.claude/skills/
```

**Other agents** (Codex, Cursor, Gemini CLI, …): see [AGENTS.md](AGENTS.md). Skills follow the open Agent Skills `SKILL.md` format.

## Works best with

Remaster routes to existing specialist skills instead of re-implementing them, and loads each one **only in its phase**. Anything missing falls back gracefully — it never pretends a skill ran.

| Skill / tool | Used in | Needed? |
|---|---|---|
| Figma MCP server (official; Figma Motion for timelines) | 3–7, 9d, 10 | **Required for Figma output** — otherwise a labeled Figma-ready spec + tokens + SVG wireframes |
| [Flutter SDK](https://flutter.dev) | 9–10 | **Required for code** |
| [ui-ux-pro-max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | 3–5 | Recommended |
| [emil-design-eng](https://github.com/emilkowalski/skills) | 3–7 | Recommended |
| [ponytail](https://github.com/DietrichGebert/ponytail) | 9–10 | Recommended |
| [claude-skills](https://github.com/alirezarezvani/claude-skills): `competitive-teardown`, `ux-researcher-designer`, `ui-design-system`, `apple-hig-expert`, `code-reviewer` | 1–5, 10 | Optional |
| Anthropic `design` plugin: `design-critique`, `accessibility-review` | 5 | Optional |
| A binary-analysis skill (e.g. `reverse-engineer-anything`), [Craft Anything](https://github.com/storytold/craft-anything) (analysis only) or jadx/apktool | 1–2, only with your APK or Idea mode | Optional |
| `adb` + an Android phone with USB debugging | 1–2, Idea mode | Optional |
| Python 3 (design dice, rules checker) | 3–4, 9–10 | Recommended — without it the draws are written by hand and marked `[no dice]` |
| [Unity](https://unity.com) (LTS, URP) | 8–10, Game mode | **Required for Unity games** |

## Rules it never breaks

1. **Ideas, not copies.** The original app's screens, layouts, wording, colours, fonts, icons and design system are never reused; screenshots are read once for a text inventory and never opened again.
2. **No fake evidence, no fake completion.** Nothing is claimed that wasn't accessed, created or verified.
3. **No design before Gate 1, no code before Gate 2.**
4. **Never downloads apps from the internet or bypasses DRM.** You supply your own APK/IPA, or in Idea mode you install 2–3 competitors on your own phone and Remaster pulls and studies them — features only, never their design.
5. **Modern, premium, accessible** — enforced checklists, measured contrast, reduced-motion fallbacks.
6. **Your project's rules win** — your rules files and existing architecture, state management and logic override Remaster's defaults; every screen is checked against them.
7. **Nothing you said gets lost** — every decision goes into `decisions.md`, and every command reads the chat and that file first.

## Token-friendly by design

`SKILL.md` holds only the workflow and routing; detailed guides live in `skills/remaster/references/` and load per phase. Progress is kept in a ≤ 20-line `status.md` (with the full history of decisions in `decisions.md`), so you can `/clear` after each gate and continue with *"Use remaster. Read `redesign/<app>/status.md` and continue."*

## FAQ

**Will it clone the app I name?** No. It extracts *what the app does* and *what users want*, then designs something new. Choices that match the original get changed.

**Does it download the APK from the store?** Not from the internet — APK mirrors are unsafe and App Store IPAs are encrypted. It shows you how to pull an APK from your own phone with `adb`, or works from public store data.

**If 100 people use Remaster, will they get the same designs?** No. Each sample is built from that app's own users, content and main task, or that game's own play and fantasy. Small details such as corner shape, type genre and motion come from real dice (`skills/remaster/scripts/design_dice.py`), and samples already shown on your machine are logged so the same look isn't repeated.

**Does it do games?** Yes — Game mode. For a game it researches the core loop, economy and first-time experience of 2–3 genre competitors, designs a glossy, "oily" 3D game UI (layered gloss buttons, bevels, outlines, one light direction, rendered 3D currencies and icons) with a full game UI kit (HUD, popups, rewards, shop, level map, results) and juicy motion, then builds it in **Unity** with its own track: you choose the Unity version, URP, uGUI or UI Toolkit and the architecture; it sets up the folder structure, code standards, a graphics pipeline (Clear Coat or MatCap gloss, reflection probes, TextMeshPro presets, quality levels), five build phases, tests, low-end profiling and batch builds. Simple 2D games can use Flutter + Flame instead.

**I only have an idea, not an app. What happens?** Idea mode: Remaster searches the Play Store, shortlists the 2–3 best competitors with reasons, and after your OK opens their store pages on your connected Android phone. You tap Install; it pulls the APKs, studies them (screens, features, onboarding, monetization) and walks through them with you, then turns that into a feature table — must-have, do better, differentiator, skip — before designing something original.

**Do I need a paid Figma plan?** The Figma MCP server must be connected. Figma Motion timelines depend on your plan's access to Motion; without it Remaster falls back to Smart Animate prototypes.

**Can I stop after the design?** Yes. Gate 2 is a real question; answering "no" ends with a complete design handoff.

**iOS?** Yes — Android, iOS or both. Apple HIG checks load only when iOS is a target.

**Existing Flutter project?** Remaster audits it first and keeps its architecture, state management and business logic.

**My team has coding rules. Will it follow them?** Yes. Give it your `rules.md` (or `CLAUDE.md`, `AGENTS.md`, `.cursorrules`…) at Step 0, or paste them. They override Remaster's defaults, it plans the file split before writing, and after every screen `rules_check.py` + `flutter analyze` check file sizes, hardcoded colours, text and asset paths, SDK calls in UI and more — a screen with a violation isn't done.

## Repository layout

```
.claude-plugin/        plugin + marketplace manifests
skills/remaster/       the orchestrator skill + references/ (phase guides)
                       + scripts/ (design_dice.py, rules_check.py)
skills/remaster-*/     command skills (research, engagement, sample, motion, store-assets, build, audit, status, help)
assets/                logo, hero and workflow artwork
evals/                 test prompts with expected behaviour
scripts/validate.py    structure + frontmatter + link checks (run in CI)
```

## Contributing

Ideas, bug reports and new reference guides are welcome — see [CONTRIBUTING.md](.github/CONTRIBUTING.md). Run `python3 scripts/validate.py` before opening a PR.

## License

[MIT](LICENSE) © afaqxdev

`skills/remaster/references/slop-check.md` is adapted from [unslop](https://github.com/heydamir/unslop) by Damir Sokolovsky ([@heydamir](https://x.com/heydamir)), licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

<div align="center"><sub>Remaster takes the idea, never the design.</sub></div>
