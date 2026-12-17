# Slop check — no AI-looking screens (Phase 3 onward, before every gate)

Adapted for mobile, Figma and Flutter from **unslop** by Damir Sokolovsky ([@heydamir](https://x.com/heydamir), https://github.com/heydamir/unslop), licensed CC BY 4.0. Changes: web/Tailwind rules rewritten for Figma frames and Flutter widgets, merged with Remaster's domain immersion. Keep this credit in copies and adaptations.

Generated UI fails in the same ways: every surface glows, labels carry emoji, spacing is random, copy shouts. A screen that is clean but could belong to any app is just the next template. **Plain is also a failure:** a screen with the slop removed and nothing strong left is not finished (`domain-immersion.md` §3e). **Craft keeps the chrome quiet and puts the richness into one or two moments of content** people remember (a rendered object, a beautiful chart, an image from the app's world).

## 1. Direction lines (add to each direction, `domain-immersion.md` §3)
- **Character** — two or three concrete words (`calm, exact, a little warm`). Banned: clean, modern, sleek, minimal, premium — they describe every template.
- **World** — the place or material the app belongs to (its users, content and setting). It sets the neutral tint, the accent and the visuals.
- **Moments** — one or two places per screen that get rich colour, material and detail, chosen from what the app shows. Everything around them stays quiet.
- **Signature** — one small detail only this app has, used consistently where it belongs and nowhere else. One, not five.

## 2. Audit — list every sign with where it lives, then fix it
| Area | Sign of slop | Fix |
|---|---|---|
| Colour | purple→blue / violet→pink gradients on surfaces, buttons, active nav; gradient text; coloured glows and shadows; blurred blobs or radial washes behind content; neon borders; five near-identical tints for text; everything highlighted | one neutral ramp tinted toward the world; 3 text roles (primary, secondary, muted); one accent used rarely; hairline borders at 6–10% opacity; depth from surface steps (dark) or small neutral shadows (light); gradients only as a tone shift inside one hue |
| Type | 800–900 headings everywhere; UPPERCASE tracked labels; too many sizes/weights; mixed number formats; negative tracking on small text; italic for emphasis | a few sizes from the scale, 2–3 weights, hierarchy from size and colour; sentence case; tabular figures and one number format; tight tracking only on large display text |
| Icons | emoji as icons, in labels or counts; ✨ for anything AI; mixed sizes and colours; icons off their column | one icon package at one size and stroke (`visual-quality.md` §3), icons take their text role's colour, fixed icon box and gap |
| Spacing | off-grid values (13, 7, 31); list rows with different heights; groups closer to neighbours than to their own items; uneven card padding | 4 dp grid; same thing, same size; space inside a group smaller than between groups; everything aligned to one column |
| Copy | greeting headlines (`Welcome back, Sara! 👋`); `!` and `!!`; changes without a reference (`+12%!!`); `Search anything...`; hype (supercharge, seamless, unlock, magic, AI-powered); periods on labels and buttons; fake data (`$123,456`, `[X]`); unverifiable claims (`Loved by 10,000+`) | the screen or period as the title; plain statements; `+12% vs last month`; `Search`; say what it does; no trailing periods on short strings; plausible real-looking data; claims only if the user confirms them |
| Components | glowing pills for counts and status; `PRO` / `New ✨` / `Beta 🚀` everywhere; every element a full pill; rainbow or glowing chart bars; sparklines in every stat card; equal cards each with the same mini chart; gradient-tile or glossy-orb logo | quiet text or a small badge; radius by size with nested radius (inner = outer − padding, min 4); one main chart with one accent, the rest neutral; stat cards are label + figure + change; varied card widths; flat logo mark |
| Visuals | glossy 3D blobs, orbs, nebulas, robots, glowing brains, circuit lines; text baked into images; an image with a hard edge or a different black; a visual on every screen | one concrete visual from the app's world or the product itself; real text over a clean image; image blended into the background; visuals where they help (onboarding, empty states, marketing) |
| Motion | looping pulse, shimmer or breathing glows on things that aren't live; bouncy springs on simple UI; cards scaling on press beyond a tiny amount; everything flying in from different sides; parallax for decoration | motion that explains (`signature-elements.md` §3 and `motion-research.md`); one easing family, a few durations; press = tiny scale down; one staggered entrance per screen; reduced-motion fallback |
| RTL (Arabic, Urdu, Persian, Hebrew) | left-aligned text; unmirrored layout and back arrows; letter spacing on Arabic; Latin font falling back; mixed digit systems; tight line height clipping marks | `Directionality` / locale set; mirrored layout and directional icons only; zero tracking; a family drawn for the script with real weights; one digit system; line height 1.6–1.8 body |

## 3. Template look — check after the fixes
Not slop, but what a cleaned screen falls back to when nobody decided: a pure grey page, Inter, white text and one coloured button on an app whose world is warm or bright · a headline that fits another app · an empty or generic hero visual · every app getting the same layout, type and palette. Fix with the direction lines and the swap test (`domain-immersion.md` §5).

## 4. Where it runs
- **Before showing concepts (Gate 1)** and **before Gate 2:** audit every screen and kit component; write the findings and fixes to `design-direction.md` → Slop check and a frame on `15 · Design QA` (sign · where · fix · done). Nothing with an open sign goes to a gate.
- **Audit phase:** run the table against the built Flutter screens too.
- **Apps only.** Games use `game-design.md` §10 instead.
- Rules from `domain-immersion.md`, `signature-elements.md` and the user's approved direction win where they differ (e.g. animated onboarding with purpose is required, not slop).

## 5. Do not
- Don't replace removed decoration with new decoration or swap one trend for another (glass, grain, noise, neon, bento grids).
- Don't invent features, claims or data. Don't rename the product.
- Don't fall back to the same look for every app — the direction decides.

---
Part of Remaster. Slop-check rules adapted from unslop by Damir Sokolovsky (@heydamir), CC BY 4.0.
