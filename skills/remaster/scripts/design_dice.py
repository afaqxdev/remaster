#!/usr/bin/env python3
"""Design dice: draw a truly random, non-repeating starting direction for each sample.

LLMs collapse to the same "random" choices, so every user would get the same three samples.
This draws one option per design axis from real randomness (os.urandom), makes the three
samples differ on every axis, and avoids what this machine has already shown.

  python3 design_dice.py <app-slug>                 # draw 3 directions
  python3 design_dice.py <app-slug> --count 1       # one new sample ("design another")
  python3 design_dice.py <app-slug> --seed 1234     # reproduce a draw
  python3 design_dice.py <app-slug> --record        # also append the draw to the history
  python3 design_dice.py <game-slug> --game         # game UI axes (Game mode)
  python3 design_dice.py --selftest
"""
import argparse
import datetime
import json
import random
import secrets
from pathlib import Path

HISTORY = Path.home() / ".remaster" / "dice-history.jsonl"

AXES = {
    "layout": ["editorial columns with big type", "full-bleed immersive media", "single-focus one task per screen",
               "card stack you swipe through", "timeline / feed of moments", "map or canvas first",
               "horizontal shelves", "dense list or table, data first", "bottom-sheet driven over a live surface",
               "document / paper pages", "split header + scrolling detail", "conversation-led (chat-like steps)"],
    "navigation": ["floating pill bar", "docked bar with a raised centre action", "hub of cards, no tab bar",
                   "top segmented tabs", "single stack from a home hub", "labelled chip bar",
                   "contextual bottom sheet menu", "vertical step path", "edge rail (tablet) + compact bar (phone)",
                   "metaphor-led control from the domain"],
    "shape": ["sharp 0-4 corners", "soft 12-16 corners", "pill-heavy controls", "cut / chamfered corners",
              "ticket notches and perforations", "hairline outlines, no fills", "layered paper with offsets",
              "mixed: sharp containers, round controls"],
    "surface": ["flat colour blocks", "surface steps + hairlines", "soft neutral shadows", "tactile material texture",
                "deep tonal dark", "bold colour fields per section", "light paper with ink lines"],
    "type genre": ["humanist sans", "geometric sans", "neo-grotesk", "serif display + sans body", "slab serif accents",
                   "monospace accents for figures", "rounded sans", "condensed display + plain body",
                   "high-contrast didone headlines"],
    "colour strategy": ["tinted neutrals + one vivid accent", "duotone", "analogous warm family", "analogous cool family",
                        "complementary pair", "black/white + one signal colour", "muted earth palette",
                        "pastel fields + deep ink", "monochrome in one hue"],
    "density": ["airy", "balanced", "compact"],
    "imagery": ["photography from the domain", "flat illustration", "line illustration", "rendered 3D objects (no blobs)",
                "data visualisation as the hero", "typography only", "pattern / texture from domain material",
                "paper cut-out collage", "isometric scenes"],
    "icon package": ["Phosphor regular", "Phosphor duotone", "Lucide", "Iconsax linear", "Iconsax bulk",
                     "Hugeicons stroke", "Material Symbols rounded", "Material Symbols sharp", "Tabler"],
    "motion": ["crisp and quick", "calm, slow ease", "physical springs (for content, not chrome)",
               "choreographed stagger", "minimal, almost instant", "morphing shapes between states"],
    "onboarding": ["interactive demo of the main task", "story pages with parallax", "one screen: value + start",
                   "short personalisation quiz", "the domain metaphor comes alive", "the user's first result built live"],
}

GAME_AXES = {
    "world": ["candy workshop", "deep-sea station", "sky islands", "desert bazaar", "arctic outpost",
              "volcanic forge", "enchanted garden", "neon-free retro arcade", "toy box", "ancient temple",
              "space junkyard", "cosy kitchen"],
    "material": ["glossy jelly candy", "oily liquid chrome", "glazed ceramic", "carved wood with brass",
                 "frosted ice", "toy plastic", "molten glass", "soft clay", "polished stone with gold inlay",
                 "enamel and lacquer", "liquid-sheen metallic paint", "translucent gummy"],
    "frame style": ["thick rounded frames with bevel", "ribbon banner titles", "hexagon frames", "cut metal plates",
                    "stitched leather", "paper scroll", "carved stone tablets", "bubble frames"],
    "button shape": ["capsule with ledge", "rounded square tile", "hexagon", "shield", "wide pill",
                     "chunky rounded rectangle with tilt", "circle cluster"],
    "type genre": ["chunky rounded display", "bold slab display", "brush display", "condensed sporty",
                   "fantasy serif", "blocky geometric", "bubbly hand-lettered (licensed)"],
    "palette": ["warm candy brights", "cool ocean jewel tones", "earthy with gold accents", "sunset gradient family",
                "high-contrast complementary pair", "pastel with deep outlines", "mono hue with one reward colour",
                "rich jewel tones on dark"],
    "light": ["top-left key light", "top-right key light", "overhead soft light", "warm rim light from below"],
    "hud layout": ["resources top bar + actions bottom", "corner clusters", "minimal edge HUD",
                   "side rails", "bottom dock with big centre action"],
    "icon style": ["rendered 3D objects", "flat with thick outline", "painted", "embossed in the material"],
    "motion": ["bouncy juicy", "snappy arcade", "floaty magical", "heavy mechanical", "elastic gummy"],
    "onboarding": ["play first, explain later", "guided hand-pointer tutorial", "story intro then play",
                   "playable mini level"],
}


def load_history():
    if not HISTORY.exists():
        return []
    rows = []
    for line in HISTORY.read_text().splitlines():
        try:
            rows.append(json.loads(line))
        except ValueError:
            pass  # a damaged line must not stop the draw
    return rows


def draw(count, history, rng, axes=AXES):
    used = {axis: [] for axis in axes}
    hues = []
    for row in history:
        for axis in axes:
            if axis in row:
                used[axis].append(row[axis])
        if "hue" in row:
            hues.append(row["hue"])
    picks = [{} for _ in range(count)]
    for axis, options in axes.items():
        # prefer options never drawn here; then the least recently drawn
        fresh = [o for o in options if o not in used[axis]]
        rng.shuffle(fresh)
        stale = sorted((o for o in options if o in used[axis]), key=lambda o: max(
            i for i, v in enumerate(used[axis]) if v == o))
        order = fresh + stale
        if len(order) < count:
            order = order + rng.sample(options, count - len(order))
        for i in range(count):
            picks[i][axis] = order[i]
    for p in picks:
        p["hue"] = pick_hue(rng, hues)
        hues.append(p["hue"])
    return picks


def hue_gap(a, b):
    d = abs(a - b) % 360
    return min(d, 360 - d)


def pick_hue(rng, taken):
    # far from this round's hues (60°) and from past ones (25°); relax if the wheel is full
    for need_now, need_past in ((60, 25), (40, 15), (0, 0)):
        for _ in range(500):
            h = rng.randrange(360)
            if all(hue_gap(h, t) >= need_past for t in taken) and all(
                    hue_gap(h, t) >= need_now for t in taken[-2:]):
                return h
    return rng.randrange(360)


def selftest():
    rng = random.Random(7)
    picks = draw(3, [], rng)
    for axis in AXES:
        assert len({p[axis] for p in picks}) == 3, axis
    assert all(hue_gap(a["hue"], b["hue"]) >= 60 for a in picks for b in picks if a is not b)
    history = [dict(p) for p in picks]
    again = draw(3, history, random.Random(8))
    for axis in AXES:  # every axis has more than 6 options except density
        if len(AXES[axis]) >= 6:
            assert not {p[axis] for p in again} & {p[axis] for p in picks}, axis
    game = draw(3, [], random.Random(9), GAME_AXES)
    for axis in GAME_AXES:
        assert len({p[axis] for p in game}) == 3, axis
    print("selftest OK")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("app", nargs="?")
    ap.add_argument("--count", type=int, default=3)
    ap.add_argument("--seed", type=int)
    ap.add_argument("--record", action="store_true")
    ap.add_argument("--game", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    if not a.app:
        ap.error("app slug required")
    seed = a.seed if a.seed is not None else secrets.randbits(32)
    axes = GAME_AXES if a.game else AXES
    kind = "game" if a.game else "app"
    history = [r for r in load_history() if r.get("kind", "app") == kind]
    picks = draw(a.count, history, random.Random(seed), axes)
    print(f"Design dice for {a.app} — seed {seed}\n")
    print("| Axis | " + " | ".join(f"Sample {i + 1}" for i in range(a.count)) + " |")
    print("|---|" + "---|" * a.count)
    for axis in list(axes) + ["hue"]:
        cells = [f"{p[axis]}°" if axis == "hue" else p[axis] for p in picks]
        print(f"| {axis} | " + " | ".join(cells) + " |")
    if a.record:
        HISTORY.parent.mkdir(parents=True, exist_ok=True)
        today = datetime.date.today().isoformat()
        with HISTORY.open("a") as f:
            for p in picks:
                f.write(json.dumps({"date": today, "app": a.app, "kind": kind, "seed": seed, **p}) + "\n")
        print(f"\nRecorded in {HISTORY}")


if __name__ == "__main__":
    main()
