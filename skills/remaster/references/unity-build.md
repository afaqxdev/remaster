# Unity build — Game mode, Phases 8–10 (replaces `build-prompt.md` and `implementation.md` for Unity games)

A Unity game is a different project from a Flutter app: different language (C#), editor-driven scenes and prefabs, a render pipeline, 3D assets, a frame budget and store builds. Nothing from the Flutter guides carries over except the gates, the no-copy rules and the audit discipline.

## 1. Ask first (Phase 8, before the spec) — never pick silently
Ask in one message, with a recommendation and trade-offs; for an existing project ask "Keep this?" and inspect it read-only first.

| Decision | Options (recommended first) |
|---|---|
| Unity version | latest LTS (Unity 6 LTS) · the project's version |
| Render pipeline | URP (mobile) · Built-in (legacy project only) |
| UI system | uGUI (art-heavy game UI, 9-slice, effects) · UI Toolkit (menu-heavy, data-driven) |
| Architecture | screen state machine + ScriptableObject configs + C# events · MVP per screen · the project's own pattern |
| Dependency style | plain composition root (a bootstrap scene wires services) · VContainer / Zenject |
| Async | Unity `Awaitable` (Unity 6) · UniTask · coroutines (simple projects) |
| Tweening | DOTween (free) · PrimeTween · Animator only |
| Input | new Input System · legacy Input Manager |
| Content loading | Addressables (large or live-updated content) · Resources-free direct references (small games) |
| Services (budget from Step 0) | ads (LevelPlay, AdMob), IAP (Unity IAP), analytics, remote config, cloud save — free tiers first |

Record the answers in `status.md` and the final README (Architecture section).

## 2. Project structure
```
Assets/_Project/
  Art/            Models/ Materials/ Textures/ Shaders/ VFX/ Sprites/UI/ Fonts/
  Audio/          Music/ SFX/
  Prefabs/        UI/Kit/ UI/Screens/ Gameplay/ VFX/
  Scenes/         Bootstrap.unity  Menu.unity  Game.unity
  ScriptableObjects/  Config/ Levels/ Items/ Economy/
  Scripts/
    Core/         (Remaster.Core.asmdef)  services, events, save, state machine
    UI/           (Remaster.UI.asmdef)    kit components, screens, popups
    Gameplay/     (Remaster.Gameplay.asmdef)
    Meta/         economy, progression, rewards, shop
    Services/     ads, IAP, analytics adapters behind interfaces
  Tests/          EditMode/ PlayMode/   (their own asmdefs)
```
Namespaces match folders; one class per file; third-party code stays outside `_Project`.

## 3. Code standards
- **Data in ScriptableObjects**, not in code: levels, prices, rewards, texts, tuning values. Designers change numbers without touching C#.
- **Services behind interfaces** (`IAdsService`, `IStoreService`, `ISaveService`, `IAnalytics`) with a mock implementation, so the game runs offline and in tests; real SDKs are swapped in at the end (like Flutter 9c → 9d).
- **Events, not reaching across scenes:** C# events or a small event channel (ScriptableObject events); no `FindObjectOfType` in gameplay code, no `GameObject.Find`.
- **Singletons only for the bootstrap/service locator**, never for gameplay objects.
- **No per-frame allocations:** cache components, avoid LINQ and string building in `Update`, pool bullets, coins, particles and popups (`ObjectPool<T>`).
- **MonoBehaviours stay thin:** logic in plain C# classes that can be unit tested.
- `[SerializeField] private` fields, `PascalCase` for types and methods, `_camelCase` for private fields; nullable checks on serialized references in `OnValidate`.
- Save data: versioned JSON in `Application.persistentDataPath`, with migration; never PlayerPrefs for progress.

## 4. Graphics pipeline — the glossy, oily 3D look
- **3D assets:** modelled in Blender (or generated, then cleaned up), exported as FBX with one consistent scale, pivot and camera angle for icons. Triangle budgets per asset class written in the spec (e.g. currency icon ≤ 2k tris, hero character ≤ 15k).
- **Materials for the gloss:** URP **Complex Lit with Clear Coat** (the oily, lacquered layer), or a stylised **MatCap** shader for cheaper, controllable gloss on low-end phones; high smoothness, a fresnel rim, and **reflection probes** so the sheen picks up colour. One shared material library per sample material (jelly, chrome, ceramic…), never per-object one-offs.
- **Lighting:** one key light matching the UI's light direction (`game-design.md` §5), baked lighting and light probes for static scenes, at most 1 real-time shadow-casting light on mobile.
- **UI art:** built in Figma, exported as @2x PNG pieces (body, gloss, stroke, ledge) or as one 9-slice sprite per state; sprite atlases per screen; ASTC compression.
- **Rendered icons:** an icon-render scene (fixed camera, lights, transparent background) produces every 3D icon at the same angle and light, so they all match.
- **Text:** TextMeshPro SDF font assets per display face with presets for outline, underlay (drop shadow) and colour gradient; fallback fonts for every supported language.
- **VFX:** particle systems for rewards, sparkles and impacts with a particle budget; a gloss-sweep UI shader (Shader Graph) for primary buttons.
- **Post-processing:** bloom only on emissive reward moments, tone mapping; off on low-end quality level.
- **Quality levels:** low / medium / high, chosen by device; the low tier drops clear coat to MatCap, reduces particles and turns off bloom.

## 5. Implementation phases (Phase 9, one at a time, verify each)
- **U9a — Setup:** project, URP asset and quality levels, folders and asmdefs, packages from §1, Bootstrap scene with the composition root, Canvas Scaler (reference resolution from Figma, match 0.5), safe-area component, mock services.
- **U9b — Art and UI kit:** import art and fonts, material library, TMP presets, every kit component from `game-design.md` §8 as a prefab with all states, a **Kit scene** showing all of them (the Unity version of the Figma kit page).
- **U9c — Screens and flow:** each screen as a prefab built only from kit prefabs, the screen state machine, popups with a queue, transitions, the loading screen; navigation checked against the Figma prototype.
- **U9d — Gameplay hookup with mock data:** HUD bound to gameplay events, economy and progression from ScriptableObjects, rewards and results, the tutorial/FTUE, save and load.
- **U9e — Juice, audio and real services:** DOTween motion and haptics from `11 · Motion`, VFX, music and SFX with volume settings, reduced-effects setting, then real ads, IAP, analytics and remote config behind the same interfaces.

If a Unity MCP server is connected, use it to create and inspect objects and scenes; otherwise write the scripts and prefab specs, and give the user exact editor steps. Never claim something works in the editor without seeing it (a screenshot from the editor or a device).

## 6. Test, profile, build (Phase 10)
- **Tests:** EditMode tests for economy, progression, save migration and every service mock; PlayMode tests for screen flow and popups. Run headless:
  `Unity -batchmode -nographics -projectPath <path> -runTests -testPlatform EditMode -testResults results.xml`
- **Profile on a low-end Android device:** 60 fps target (30 for heavy 3D, agreed in the spec), draw calls, SetPass calls, UI overdraw (Frame Debugger), GC allocations per frame ≈ 0 in gameplay, texture memory, app size.
- **Visual check:** device screenshots of every screen and kit state compared with Figma on `15 · Design QA`; both orientations if supported, notch devices, reduced effects, colour-blind tiers.
- **Builds:** Android AAB with IL2CPP and ARM64, target API level current for Play; iOS via Xcode project. Build in batch mode with a build script (`-executeMethod`), never only by hand.
- **README:** Unity version, packages, architecture choices, how to open, run tests and build, then the normal final README sections (`implementation.md` Phase 10 step 7).
