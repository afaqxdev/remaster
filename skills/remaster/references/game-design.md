# Game design — Phases 3–7 for games (never for apps)

Read this **instead of** `domain-immersion.md`, `design.md` → Phase 3 and Phase 4 sample rules, `signature-elements.md`, `slop-check.md`, `ui-kit.md` and the Principles of `visual-quality.md`. Those are written for apps: they ask for quiet screens, few colours, vector icons and no gloss, and a game built on them looks like a utility. From `design.md` use only: Theme mode, Ideas not copies, Design tooling, Usability test, Gate 1 and the Phase 5 deliverables.

**An app helps someone finish a task and leave. A game gives someone a feeling and makes them want one more round.** Judge every decision by that: is it fun to look at, fun to touch, and clear in half a second?

## 1. Understand the play before the look
Write these answers in `design-direction.md` before any colour or theme. If one is missing, the design can't start.

| Question | Why it decides the design |
|---|---|
| What does the player do with their finger, every second? | The pieces they touch are the most beautiful thing on the screen |
| What must they see to choose the next move? | That difference gets the strongest contrast |
| What is the satisfying moment (pop, snap, merge, escape)? | It gets the best effect, sound and haptic |
| What feeling, and for whom (relaxed adult, kid, competitive teen)? | Sets brightness, speed and character |
| What do they win, and what visibly grows? | The reward is drawn as something worth wanting |
| Why open it again tomorrow? | The lobby shows that reason without a tap |

**The fantasy** is one line: *"You are … and you …"* (e.g. "You are restoring an old kitchen, one jar at a time"). World, art and words come from it. If the game has a world, keep it. The fantasy must be something a player would want, not a clever link to the mechanic.

## 2. Quality references
Choose 3–5 **top games of the genre**, besides the game being remastered; the 2–3 competitors from the research count among them. Look at their store listings, real gameplay footage, and on the user's phone when available. For each, note as text: how big and how bright the pieces are, how quiet the background is, how the pieces are rendered, what the win moment does, what the lobby shows, what players praise. Put it on `01 · Research` → **Genre quality bar**.
- **No gameplay footage within reach?** Use the store screenshots and what reviews say, label the notes `[listing only]`, and ask the user for a screen recording if the moving parts matter. Never describe motion you didn't see.
- They set the **level of finish**, never the look. Don't put their screenshots in the design file, and don't trace, measure or rebuild any of their screens or art.
- The source game stays closed after research (SKILL.md rule 3). **Never measure its layout or rebuild its board, and never place pieces where its levels place them.** Design original levels. Only genre conventions may match (e.g. boosters at the bottom).

## 3. Three directions
The three differ in layout and structure (how the board sits, what the lobby is, where progress shows), not only in world or colours. Each direction answers **a different player feeling** (e.g. cosy and rewarding · bright and energetic · magical and calm), then picks the fantasy, world and material that deliver it. Nothing here is drawn at random. Run `design_dice.py <slug> --game` only afterwards, for small details nobody has a reason to choose (frame style, button shape, type genre, light, motion flavour). Drop any draw that makes the game less fun, less clear or less suited to its players. No quota forces a direction to be odd: **being better comes before being different**.

**Each direction shows four real screens, at full finish:**
1. **Gameplay**, mid-level, at real difficulty: a full board as a player sees it around level 15–30, never a three-piece demo.
2. **The satisfying moment**: the same board at the instant a move succeeds, with its effects.
3. **Win**: the celebration and the reward.
4. **Lobby**: the world, the progress, the Play button, the reason to return.

After the pick, add level select, lose or retry, booster or shop, daily reward, settings and the first-time tutorial.

**On the screens, only what a player would see.** Never a direction name, material name, design note or explanation. Those go beside the frame.

## 4. The gameplay screen
Build it in this order. If time is short, spend it here.
1. **Pieces first.** The board is the hero: about 55–70% of the screen height and nearly the full width unless the mechanic needs less. Pieces are the most saturated and most detailed objects.
2. **Background second.** A real place from the world with depth (far, middle, near), kept lower in contrast and saturation than the pieces, softened behind the board. A flat colour or an empty gradient is not a background.
3. **HUD last.** Only what helps this level: goal, moves or progress, pause, boosters. Thumb-reach controls at the bottom, 64 dp or more for boosters, 48 dp minimum for the rest.

**Piece readability (measure it, don't guess):**
- In a greyscale screenshot every piece still separates from the background, and touching pieces separate from each other (edge contrast at least 3:1, by body colour, outline or rim light). For light pieces the rim or outline counts; the body itself needn't reach 3:1.
- No piece uses the background's colour family: no cream ring on a cream wall.
- The set has clearly different hues **and** different lightness. Start with few colours on early levels and add more as difficulty.
- Each colour also has a second cue (shape, pattern or symbol), available as a colour-blind setting or always on.
- What can move, what is blocked and what is selected look different without reading a word.

## 5. Finish: glossy, rich, one light
**One material** for the world's UI and one for the pieces, from the fantasy (e.g. candy jelly, glazed ceramic, carved wood with brass, frosted ice, toy plastic, enamel). One light direction for every object.

| Layer of a glossy piece, button or panel (top to bottom) | Rule |
|---|---|
| Specular highlight | small, bright, crisp, on the light side |
| Gloss | a soft white strip on the top third, 30–60% opacity |
| Body | a gradient in one hue: lighter top → deeper bottom |
| Inner bevel | 2–4 px lighter edge on the light side, darker on the other |
| Bounce light | a faint warm or coloured glow on the shadow side, so it looks solid |
| Outline | a deep shade of the body hue, 3–6 px where the scene is busy |
| Ledge | a darker base, 6–10 px, that a button presses into |
| Contact shadow | tinted toward the scene, never pure black |

- **Objects are art, not icons.** Currencies, boosters, chests, rewards, stars and characters are rendered 3D objects in one style (Blender, or an image generator with a fixed camera and light; tell the user when credits are used). A one-colour line or glyph icon is allowed only for pause, settings, sound, back and close. `visual-quality.md`'s one-icon-package rule covers only those.
- **The reward is desirable:** detailed, large on the win screen, and visibly placed into the world.
- **Type:** a chunky display face for titles, numbers and buttons, with outline and shadow; a plain readable face for the few sentences. Two faces at most, licence checked for games.
- **Buttons:** Play or Claim is the biggest, brightest, glossiest thing on its screen. Label optically centred on the face, not counting the ledge. Secondary buttons are calmer.
- **Colour:** background, pieces, UI and reward each have their own place in the palette. The reward colour appears almost only on rewards.
- **Words:** short and known to every player: Play, Level 12, Next, Try again. World names may decorate (a chapter called "The pantry") but never replace a word the player needs.
- Text over the scene has an outline or a backing panel, 4.5:1 or better. No faint grey captions.

**When the tools can't reach this finish** (flat shapes where rendered art is needed), say so and ask how to get the art. Never present simple shapes as the final look.

## 6. Juice
The size of the reaction matches the size of the event: a tap ticks, a move pops, a combo builds, a win takes over the screen.

| Moment | Design |
|---|---|
| Touch a piece | lifts and brightens at once, haptic tick, follows the finger with no delay |
| Wrong move | a small shake and a soft sound; says why without words, never insults |
| Right move | squash, snap, burst in the piece's colour, rising pitch on each in a row |
| Combo | effect and pitch grow at each step |
| Win | short hold → board bursts → title lands → stars one by one → reward flies into the world, the world changes → Next |
| Lose | quick and kind: how close it was, then Try again |
| Button | squash 0.92 → 1.05 → 1.0 in ~200 ms |
| Popup | in with a slight overshoot, out faster |
| Counter | coins fly in an arc, the number counts up and pulses |
| Idle | a small gloss sweep or a breathing character; never a pulse on the board that looks like a hint |

The player can tap through every celebration. A **reduced effects** setting (and the system's reduced motion) removes shake, flashes and heavy particles. Never more than three flashes a second. Show the win as 4–6 key frames in the sample, then as a timeline in Phase 7 (`motion-research.md` for the Figma tool).

## 7. First minute
Splash → play within seconds. No text pages before the first board: the first level *is* the tutorial, with one move to make and a hand showing it. First win within 30 seconds. One new idea per level after that. Ask for permissions, accounts and purchases only after a win, when they make sense.

## 8. Game UI kit (after the pick)
Every component in every state (normal, pressed, disabled, locked, badge; both orientations if used):
- **Pieces:** every type and colour: idle, selected, blocked, moving, cleared, special, with the colour-blind cue.
- **Buttons:** Play, secondary, icon, close, back, price, rewarded ad, toggle.
- **Frames:** popup, title ribbon, tabs, cards (level, item, offer), tooltip, toast.
- **HUD:** goal, moves or timer, progress, currency bar, combo, pause, boosters (ready, empty, locked, in use).
- **Rewards:** stars (empty, filling, full), chests (closed, shaking, opening, open), fly-to-counter, rarity frames.
- **Screens:** loading, lobby, level map, gameplay, pause, win, lose, shop, daily reward, collection, settings, leaderboard if used, tutorial, offline, error, and the OS-style settings every game needs (sound, music, haptics, effects, colour-blind, language, privacy).
- A coverage table: component · states · where used · Unity prefab name.

## 9. Icon and store
- **Icon:** one big piece, reward or character with an expression or an action, in the game's material, filling the frame. Bright, with a strong edge, readable at 48 px beside the genre's other icons. No text.
- **Store:** the first screenshot is real gameplay at its best moment; the feature graphic is key art with the name. Check `store-assets.md` for sizes and policy.

## 10. Signs of a weak game design (any one = fix before showing)
Looks like an app: cards, thin grey text, line icons, lots of empty cream or white · board small or inside a box for no reason · three pieces on an easy board · pieces and background share a colour · flat or empty background · several light directions or mixed render styles · everything glowing so nothing leads · reward drawn as a plain shape · win screen that is only a dialog · words the player has to decode · design notes on the screen · the source game's board with new colours · generic AI blobs, emoji · fake timers, hidden odds, pushy offers (`engagement.md`).

Then run the sample gate: `sample-gate.md`.
