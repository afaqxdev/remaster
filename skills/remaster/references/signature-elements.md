# Navigation, typography and first-launch screens — research first, then design

These three decide how an app feels more than anything else, and they are where generated designs repeat most. For each one: **research first** (web search, real sources, cited), write the findings on a board on Figma `01 · Research`, check how it's built in Flutter, then design it in Figma. Never pick from habit. Record the decision and its reasons on `02 · Direction`.

## 1. Bottom navigation (and navigation in general)

### Research (board: **Navigation research**)
- **The users:** how many top-level places they really need, what they do most often, one-handed use, age and vision (from the domain study), how often they switch sections.
- **Current patterns:** look up recent, well-regarded mobile apps and design galleries for navigation in this category *and outside it* — to learn principles and spot clichés, never to copy one.
- **Usability evidence:** platform guidelines (Material 3 navigation bar and rail, Apple HIG tab bars), research on thumb reach, label vs. icon-only recognition, and the number of destinations (3–5 for a bottom bar).
- **Flutter feasibility:** for every pattern considered, how it's built and what it costs. Check pub.dev packages for recent updates, null safety, likes and open issues; prefer a custom widget over an abandoned package.

| Pattern | How to build it in Flutter |
|---|---|
| Material 3 bar, restyled | `NavigationBar` + `NavigationBarTheme` (indicator shape, colour, label behaviour) |
| Floating pill / custom shape | custom widget: `Container` + `ClipRRect`/`BackdropFilter`, `AnimatedAlign` or `AnimatedPositioned` for the indicator |
| Raised centre action / notch | `BottomAppBar(shape: CircularNotchedRectangle())` + `FloatingActionButton`, or a `CustomPainter` for custom notches |
| Animated pill or "liquid" indicator | custom `AnimationController` + `CustomPainter`; packages such as `google_nav_bar`, `salomon_bottom_bar`, `curved_navigation_bar`, `animated_bottom_navigation_bar` only after checking they're maintained |
| Hub of cards, no tab bar | home screen as the hub + `go_router` routes; back returns to the hub |
| Top tabs / segmented | `TabBar` + `TabBarView`, or `SegmentedButton` |
| Rail or drawer (tablet) | `NavigationRail`, `NavigationDrawer` |
| Tab state kept per section | `StatefulShellRoute.indexedStack` in `go_router` |

### Design rules
- The plain bottom bar (4–5 icons with labels in a white strip) is **not** the default. Each of the three samples uses a **different** pattern, chosen from the research and the concept seed, never repeating a pattern + anatomy from `samples-log.md` or `~/.remaster/design-history.md`.
- **Unique but reliable:** the current place is always obvious; destinations stay in the same place; the main action is reachable with one thumb; targets are at least 48 dp; labels are visible or available to screen readers; the platform back gesture still works; no hidden gestures as the only way to navigate.
- If a bottom bar is used, design its anatomy for the concept — shape (floating, docked, pill, notched), item count, active indicator (pill, dot, underline, filled icon, colour block), label style — and its motion (indicator slide, icon morph, haptic tick), with reduced-motion fallbacks.
- **In Figma:** the navigation as a component with every state (each tab active, pressed, badge, disabled, with keyboard open, both themes if chosen), its motion on `11 · Motion`, and a note naming the Flutter approach from the table. **Test it** in the prototype by switching every destination.

## 2. Font family — chosen with a purpose

### Research (board: **Typography research**)
- **What the users need to read:** age and vision, reading situation (glance, long reading, numbers, data), languages and scripts (Arabic, Urdu, Devanagari, CJK…), numerals (tabular figures for times, prices, doses).
- **What the font must say:** the emotion and personality from the domain study (calm, precise, playful, trustworthy, premium…).
- **Candidates:** shortlist 3–5 fonts per concept from Google Fonts or other properly licensed sources. Compare at real sizes on real content: x-height and legibility at 12–14 px, similar-looking letters (I l 1, O 0, rn m), weights available, variable-font support, language coverage, tabular figures, file size, licence (e.g. SIL OFL).
- **Flutter availability:** `google_fonts` (with fonts bundled for offline/release) or bundled assets in `pubspec.yaml`; variable fonts via `FontVariation`.

### Design rules
- Every concept has a **Type rationale** on `02 · Direction`, like the colour rationale: for each font (display, body, numbers if separate) — why this font for these users and this domain, what it does for the experience, the candidates rejected and why, the languages it covers, and its licence. A font with no reason is a default: replace it or justify it.
- Use at most two families (often one is enough); every role in the type scale (display, heading, body, label, caption, button, numbers) has a reason for its size, weight and line height.
- Test it: a specimen frame with real app text in every chosen theme, at 200% text size, and in every supported language. The three samples use different type pairings, and none repeats a pairing from another project without a domain reason.
- Inter, Roboto, SF and Poppins are on the default watchlist: allowed only when the research shows they're the best fit, and the reason is written down.

## 3. Splash and onboarding — the landing screens

These are the first screens a user ever sees. If they don't impress, nothing later gets the chance. Treat them as the app's signature, never an afterthought.

### Research (board: **Onboarding research**)
- What first-time users of this domain worry about or need to understand before they trust the app (from the domain study).
- Current animated onboarding and splash patterns in well-regarded mobile apps, and what makes them work (one message per screen, motion that demonstrates, fast time to value) — for principles, never to copy.
- **Flutter feasibility** for each idea:

| Effect | How to build it in Flutter |
|---|---|
| Swipeable pages with parallax | `PageView` + `PageController`, driving layer offsets, scale and opacity from `controller.page` |
| Page indicator that morphs | custom `AnimatedContainer`, or `smooth_page_indicator` |
| Illustrations that act out the feature | Rive (interactive, state machines) or Lottie (linear), with a size budget |
| Text and element choreography | `flutter_animate` or staggered `Interval`s on one controller |
| Seamless splash → first screen | `flutter_native_splash` for the static mark, then a Flutter reveal; `Hero` from the last onboarding screen into home |
| Liquid or shape transitions | `CustomClipper` + an animation controller, or a maintained package such as `liquid_swipe` |
| Interactive demo | a real, simplified version of the main task the user can try on the screen |

### Design rules
- **Always designed:** splash and a first-launch screen are part of every sample (shown with the three core screens). Full onboarding is 1–4 screens, each with one message; skip extra screens only when the app explains itself, never skip the first impression.
- **Animated with a purpose:** every onboarding screen has motion that shows what the app does (the feature acting itself out, the user's data appearing, the metaphor coming alive) — not decoration. Built as Figma Motion timelines on `11 · Motion` (or Smart Animate frames), with the splash → onboarding → home transition designed as one continuous story.
- **Each sample's landing screens are different** in composition and motion, grown from its concept seed, and never repeat a logged sample.
- **Usable:** skip is always visible, the user reaches value quickly, permissions are asked in context (not all on the first screen), it works in every chosen theme, at 200% text and with reduced motion (crossfade to the final state), and the splash never hides slow startup.
