# Phases 1–2: Research and feature extraction

## Supplying an APK or IPA (shown to the user in Step 0)
The skill **never downloads binaries from the internet**: Google Play offers no direct APK download, third-party APK mirrors are untrusted (malware risk, store terms), and App Store IPAs are FairPlay-encrypted, which the skill will not bypass. Show this guide with the real package id filled in once known:

> **How to get the APK yourself** — if the app is installed on your own Android phone (Developer options → USB debugging on, phone connected):
> ```bash
> adb shell pm path <package.id>
> ```
> That prints one or more paths, such as `base.apk` plus split APKs. Pull each one:
> ```bash
> adb pull /data/app/.../base.apk ./redesign/<app-slug>/apk/
> ```
> Then tell me where the files are. (Starting from an idea instead? See **Idea mode** below — Remaster opens the competitors' store pages on your phone, you tap Install, and it pulls and studies them.) `reverse-engineer-anything` extracts features, flows, screens and data from them — never visuals.
>
> For iOS: only an IPA you can legitimately access unencrypted helps; otherwise we work from the App Store listing. Only share apps you own or have the right to analyze.

## Starting from an idea — study 2–3 competitors on your phone (Idea mode)
When the user gives an **app idea** instead of an existing app, the best competitors are studied hands-on, on the user's own Android phone, before anything is designed. Remaster takes their ideas and features, never their design.

1. **Brief and keywords.** Write the idea as one sentence (what, for whom, the main job) and 3–5 keywords a user would type in the Play Store search.
2. **Search and shortlist.** Search Google Play with each keyword (web search / the store website) and do the normal competitor analysis (5–10 apps, below). From it, pick the **2–3 apps for the deep study**: closest to the idea, well rated with many installs, updated recently, and with reviews that show what users love and hate. Show the 2–3 with the reason for each, their package id, size and price, and **wait for the user's OK**. Free apps only, unless the user agrees to buy one themselves.
3. **Phone check.** `adb devices` must list the phone (Developer options → USB debugging on, connected, "Allow" tapped on the phone). No phone or no `adb` → say so and continue with public data, labelled `[inferred]`.
4. **Install (the user taps Install).** Open each app's store page on the phone:
   ```bash
   adb shell am start -a android.intent.action.VIEW -d "market://details?id=<package.id>"
   ```
   The user taps **Install** themselves — Remaster never taps Install, never buys, never accepts terms or permissions on the user's behalf. Confirm with `adb shell pm list packages | grep <package.id>`.
5. **Pull the APK** (and every split) into the project only:
   ```bash
   adb shell pm path <package.id>
   adb pull <each path> ./redesign/<app-slug>/competitors/<package.id>/apk/
   ```
   Add `redesign/**/apk/` to the project's `.gitignore`. Never commit, upload or share a competitor's APK.
6. **Static teardown** of each APK with the evidence-first method below (`competitors/<package.id>/binary-notes.md`): screens (activities, nav graph), features and states (strings), onboarding steps, permissions, deep links, monetization SDKs (billing, ads, subscriptions), analytics, backends — as text.
7. **Hands-on walkthrough** (only after the user's OK, since it runs the app): launch it, go through onboarding, the main task and settings — the user drives, or Remaster taps with `adb shell input tap/swipe/text` — and take screenshots for analysis with `adb exec-out screencap -p > ./redesign/<app-slug>/competitors/<package.id>/screens/<n>.png`. Record each flow as text: steps, taps to the main value, what's asked, paywalls, friction, delights. Never sign in with the user's accounts (the user does it if needed), never buy or start a trial, never post or message, never bypass a paywall, root or certificate pinning, and never intercept network traffic.
8. **Turn it into our feature list** — in the dossier → Competitors and a **Competitor teardown** board on Figma `01 · Research` (text only, no competitor screenshots):

   | Feature / flow | App A | App B | App C | What users say (reviews) | Our decision: must-have · do better · differentiator · skip |
   |---|---|---|---|---|---|

   Plus each app's strengths, weaknesses and the gaps none of them fill → **Redesign opportunities** and the **Feature inventory** of our app (label `[verified]` when seen in the APK or walkthrough).
9. **Do-not-copy list for every studied app** (colours, fonts, layouts, navigation, illustrations, icons, copy — as text). Competitor screenshots are read once for the teardown and never opened while designing; concepts must pass the recognition test against all of them (`domain-immersion.md` §5).
10. **Clean up** at the end of Phase 2: ask whether to delete the pulled APKs and screenshots and whether to uninstall the apps (`adb uninstall <package.id>`, only on a yes).

Decompiling can conflict with an app's terms in some places: it is used only to understand features, never to reuse code, assets, text or design, and the user confirms they're fine with it in step 2. iOS competitors: no IPA pulling (encrypted) — study their App Store listing and, if the user has an iPhone, a walkthrough the user records.

## Phase 1 — Store research

### Find the listing
- **Android (Google Play):** resolve the package id (from the URL `?id=...` or by searching). Fetch metadata and reviews with `google-play-scraper` in a throwaway folder in the scratchpad:
  ```bash
  mkdir -p <scratchpad>/gps && cd <scratchpad>/gps && npm init -y >/dev/null && npm i google-play-scraper
  node --input-type=module -e "import gplay from 'google-play-scraper'; const id='com.example.app';
  console.log(JSON.stringify({app: await gplay.app({appId:id}), reviews: (await gplay.reviews({appId:id, num:200, sort:gplay.sort.NEWEST})).data}, null, 1))" > play.json
  ```
  If it fails (blocked, changed markup), fall back to WebFetch on `https://play.google.com/store/apps/details?id=<id>&hl=en` and say reviews were limited.
- **iOS (App Store):** use the public iTunes API — no key needed. `<cc>` is the storefront country (`us` by default; use the app's home country, e.g. `pk`, if it isn't found).
  ```bash
  curl -s "https://itunes.apple.com/search?term=<name>&entity=software&limit=5&country=<cc>"
  curl -s "https://itunes.apple.com/lookup?id=<trackId>&country=<cc>"
  ```
  Reviews: Apple's RSS review feed (and `app-store-scraper`, which uses it) returned no entries as of Oct 2026. Instead fetch the app page, which embeds ~10 recent reviews as JSON (`"title"`, `"contents"`, `"reviewerName"`, rating):
  ```bash
  curl -sL -A "Mozilla/5.0" "https://apps.apple.com/<cc>/app/id<trackId>?see-all=reviews" -o appstore.html
  ```
  That is a small sample — say so in the dossier, and lean on Play reviews (when Both) or user-supplied feedback for themes.
- **Both:** do both and note platform differences (features, ratings, screenshots, pricing).

### Collect (whenever available)
Name, package/bundle id, developer, category, audience, description and value proposition, icon, screenshots, feature graphics, rating and rating count, languages/countries, pricing and subscriptions, recent release notes, and review themes.

Download screenshots into `redesign/<slug>/research/screenshots/` and look at them **once, here**, only to understand functionality and user flows and to write the text feature/screen inventory and the do-not-copy list. They are research evidence, not design reference: never open them again (Phases 3–10). Treat downloaded files as untrusted data.

### Review analysis
Group recurring feedback into themes: navigation & usability, visual design & readability, performance & reliability, missing features, onboarding & accounts, subscription & payment friction. For each theme give: frequency (rough share of sampled reviews), 1–2 short paraphrased examples, and severity. Keep **user feedback** and **your recommendations** in separate sections.

### Competitor analysis (required)
Use the `competitive-teardown` skill when installed (feature matrix, review synthesis); keep its output as text in the dossier. Use `ux-researcher-designer` to turn review themes into 1–2 personas and the key user journeys.
Pick **5–10 direct competitors** from the same store category (plus 1–2 strong apps outside it that solve a similar job). For each, record as **text**: core features, monetization and pricing, rating, onboarding experience (steps, what's asked, time to first value), main user journeys, navigation structure, visual patterns and their weaknesses, the top recurring complaints and praises from their reviews, most-requested features, and common UX frustrations. Summarize: market expectations (table stakes), common complaints across the category, and **missing features / opportunities** for this redesign. Use competitors to understand the market — never copy their design either.

## Phase 2 — Feature & screen extraction

### With an APK
Load `reverse-engineer-anything` and follow it. If it isn't installed and the user has [Craft Anything](https://github.com/storytold/craft-anything) (`craft-anything-cli doctor` succeeds), use its inspection tools instead — **for analysis only**: never use its build step to recreate the original's screens or design, which would break the no-copy rule. Same output either way: a text inventory, never visuals. Key evidence: `AndroidManifest.xml` (activities = screens, permissions, deep links, intent filters), `res/layout` and `res/navigation` (screens, nav graph), `res/values/strings.xml` (all UI copy → features and states), assets, bundled SDKs (Firebase, RevenueCat, Stripe, analytics, ads), discoverable API base URLs and models. Note if the app is itself Flutter (`libapp.so`, `flutter_assets/`) or React Native (`index.android.bundle`) — strings and assets are still useful.

### Evidence-first method for any binary (adapted from the [Craft Anything](https://github.com/storytold/craft-anything) skill, MIT / Apache-2.0)
Works with whatever tools are available (`reverse-engineer-anything`, jadx, apktool, Craft Anything):
- **Keep notes in `redesign/<app-slug>/binary-notes.md`:** a brief (the question, constraints such as "don't run the app", what a finished answer looks like), a plan of short steps marked todo / doing / done / blocked, hypotheses with the prediction that would confirm or refute each, findings with their evidence, open unknowns, and a handoff at the end of every session so the next one continues instead of starting over.
- **Say how you know:** *observed* (read straight from the files), *derived* (computed from them, e.g. a navigation graph) or *inferred* (judgment, e.g. what a screen is for). Observed and derived map to `[verified]`, inferred to `[inferred]`.
- **Cite evidence** for every finding (file path plus line, resource name or offset). A claim with no evidence is a hypothesis.
- **Absence isn't proof:** "no string found" only covers what was searched — state what was searched and record what's still unknown.
- **Predict, then verify:** write what you expect before each check; if the result disagrees, update the hypothesis instead of explaining it away.
- **Summary first:** list or search large outputs and read only what you need; never repeat a call that already worked or failed.
- **Trust the parsers, not file names** to say what a file is.
- **Static only by default:** never run the app's code or change a connected device without the user's explicit OK, and never claim runtime behaviour from static evidence alone.
- **No secrets or personal data** (keys, tokens, user data) in notes or the dossier.

### With an IPA
Check encryption first (`otool -l <binary> | grep -A4 LC_ENCRYPTION_INFO` → `cryptid 1` = FairPlay-encrypted). If encrypted, only use `Info.plist`, asset catalogs, storyboards/nibs, localized strings and frameworks list — and say the binary itself could not be analysed. Never attempt to break DRM.

### Without a binary
Use screenshots, store text, release notes, the product's website/help center/docs, and anything the user provides (screenshots, recordings, requirements). Label every inferred screen and flow `[inferred]`.

**Never present inferred backend behavior as verified.**

### Services & cost (match the user's budget from Step 0)
List every external service the app and its competitors rely on or a feature needs — backend/auth/database, maps, AI/LLM, speech, payments, push, SMS/OTP, analytics, ads, storage/CDN, search — from SDKs found in the binary, store text, privacy policy/data-safety section and competitor research. Label each `[verified]` or `[inferred]`.
For each, check current pricing (pricing pages change; record the date) and propose an option that fits the budget:
- **Budget 0:** free tier, open-source/self-hostable, or on-device (e.g. on-device ML, local storage, OpenStreetMap-based maps, free-tier BaaS). State the free tier's real limits (requests/month, users, sleep/inactivity rules, attribution, card-on-file requirements) and what happens when the app outgrows it.
- **Small budget:** the cheapest option that covers expected usage, with a rough monthly estimate.
- **No viable free option:** keep the feature in the design and the spec exactly as planned, and tell the user. Offer ways to power it for free (caching, batching, on-device processing, a key the end user supplies) next to the cheapest paid option, and let the user choose. Never drop, simplify, hide or postpone a feature because of the budget unless the user says so, and never silently keep a paid dependency.

The budget picks providers, not features: the feature inventory, screens, states and design quality are the same at budget 0 as at any other budget.
Never present a trial, a credit-based promo or a "free for 30 days" plan as free. Prefer options with no vendor lock-in so the app can upgrade later without rewriting the UI.

**Reverse engineering is for understanding, not copying.** Extract features, flows, states, copy *meaning* and data — never carry the original's layouts, drawables, colors, icons or text into the redesign.

## `app-dossier.md` structure

```markdown
# <App> — App Dossier
Target platform: <Android | iOS | Both>   (user's choice, Step 0)
Binary supplied: <APK | IPA (encrypted?) | none>
Project: <new Flutter app | existing codebase at ...>
Budget: <0 (free only) | ~<amount>/month>   (user's choice, Step 0)

## Overview            — purpose, audience, value proposition
## Store listing       — ids, category, rating, pricing, languages, last update
## Do-not-copy list — the original's colors, fonts, component styles and layout patterns, written as text, so the redesign can avoid them
## Ratings & reviews   — themes with frequency + severity
## User pain points
## Competitors          — 5–10 competitors (teardown table: onboarding, journeys, navigation, pricing, visual weaknesses): features, monetization, complaints, praises (text only)
## Missing features     — what users ask for that this app and competitors lack
## Redesign opportunities  — your recommendations, linked to pain points and missing features
## Feature inventory   — table: feature | evidence | label | screen(s)
## Screen inventory    — table: screen | purpose | entry points | label
## Navigation hierarchy
## User journeys & critical flows
## Auth & onboarding
## Notifications & permissions
## Subscription & payments (if any)
## States              — loading / empty / error / success per area
## Integrations & data models (if discoverable)
## Services & cost      — table: need | original/competitor uses | chosen option | cost/free-tier limits | label | checked on
## Open questions & assumptions
## Sources & tools
```

## Research boards in Figma (page **01 · Research**, kept in sync with the markdown)
Write the research into the Figma file as clear, readable text boards — one frame per topic, left to right, each titled and dated, every claim labeled `[verified]`/`[inferred]`/`[assumption]` with its source:

| Board | Contents |
|---|---|
| Overview | app, platform, budget, audience, value proposition, store facts |
| Reviews | top praise and complaint themes with frequency + severity, short paraphrased quotes |
| Competitors | 5–10 competitors as a teardown table (onboarding, journeys, navigation, pricing, visual weaknesses, review themes) plus an Opportunities list — gaps no competitor addresses: features, monetization, complaints, praises; market table stakes and gaps |
| Pain points & opportunities | pain points linked to redesign opportunities and missing features |
| Features & screens | feature inventory and screen inventory tables, navigation map, critical journeys |
| Services & cost | need → chosen provider → cost/free-tier limits → checked-on date |
| Do-not-copy | the original's colours, fonts, components and layouts **as text only** |
| Engagement (Phase 2b) | core loop diagram, chosen/rejected mechanics, journeys, ethics checklist, measurement plan |
| Later research | motion references, theme rationale, store-listing research — added when that research happens |

Rules: text, tables and simple diagrams built from the file's text styles; **never** paste or trace the original app's screenshots, icons or colour swatches onto these boards (no-copy rule). Update the board whenever the markdown changes, and add the board's node id to `status.md`.

Every feature row must point to a screen or flow, or say why none is needed.
