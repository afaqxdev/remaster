# Domain immersion — the idea drives the design (start of Phase 3, before any concept)

Without this step every app falls back to the same defaults, and the samples for app B look like the samples for app A. The design must come from **this app's idea, its domain and its people** — a patient-booking app should feel like it understands patients, not like a generic booking template.

## 1. Study the domain and its people
Write the findings to `design-direction.md` → Domain and to a **Domain** board on Figma `01 · Research` (labeled `[verified]` with a source, or `[inferred]`). Use the dossier, reviews, published research, communities where these users talk, and official guidelines for the domain. If something about the users is unclear and it changes the design, ask the user one or two questions.

| Study | Example (patient booking) |
|---|---|
| **Who, and in what state** | Anxious or in pain; elderly; a caregiver booking for a parent or child; low vision; one hand free; weak network in a clinic |
| **Journey and emotional curve** | Symptom → find a doctor → book → wait → visit → follow-up. Mark the stress peaks (choosing, waiting, uncertainty) and the relief moments (confirmed, reminder, done) |
| **Moments and environment** | At night when symptoms start; in a waiting room; on the way to the clinic |
| **Real-world material** (the source of metaphors — never other apps) | Appointment cards, clinic signage and wayfinding, prescription labels, triage colours, a doctor's notepad, a calm waiting room |
| **Trust, safety and rules** | Privacy of health data, clear confirmations, error prevention, readable text, local regulations |
| **Language** | The words users use ("my appointment", "my doctor") vs. jargon ("encounter", "provider") |
| **Category clichés to avoid** | Blue-and-white, stethoscope and red-cross icons, stock photos of smiling doctors |

## 2. Design principles
Derive 3–5 principles, each written as **"Because \<insight\>, the design \<does\>"** — e.g. "Because patients book while anxious, every screen shows one obvious next step." Every later design decision must trace back to a principle or an insight.

## 3. Concept seeds — each sample starts from a different idea
**Roll the design dice first.** Models pick the same "random" choices every time, so without real randomness every project — and every user of this public skill — gets the same three samples. Run the `remaster` skill's script:
```bash
python3 <remaster skill folder>/scripts/design_dice.py <app-slug>            # 3 samples
python3 <remaster skill folder>/scripts/design_dice.py <app-slug> --count 1  # "design another sample"
```
For a game add `--game` (`game-mode.md` §3). It draws, from real randomness, one option per axis (layout, navigation, shape, surface, type genre, colour strategy, primary hue, density, imagery, icon package, motion, onboarding) so the three samples differ on every axis and avoid what this machine has already shown (`~/.remaster/dice-history.jsonl`). Copy the table and its seed into `samples-log.md`. Each seed below **must be built on its draw**: interpret every axis through the domain (e.g. "ticket notches" becomes appointment-card perforations; hue 304° becomes a calm plum, adjusted at most ±20° for meaning and contrast). Re-roll a single axis only when the domain truly rejects it (a safety, legal or accessibility reason), written in the Why column — never because another choice feels more familiar. After the user has seen the samples, record the draw with `--record` (same `--seed`). If Python can't run, say so and write the axes by hand, flagged `[no dice]`.

Before drawing anything, write one seed per concept. Each seed has: the **insight** it answers · a **real-world metaphor** from the domain · the **emotion** it targets · a **signature moment** (one interaction only this concept has). The three seeds must use three different insights and metaphors. Example for patient booking (an illustration only — never reuse it for another app):

| Concept | Insight | Metaphor | Emotion | Signature moment |
|---|---|---|---|---|
| Calm Waiting Room | Patients book while anxious | A quiet, daylight-filled clinic | Reassured | Confirmation breathes in slowly instead of popping |
| Care Card | Caregivers book for the whole family | Paper appointment cards in a wallet | Organised | The booked card slides into the family wallet |
| Clear Signage | Many users are elderly or low-vision | Hospital wayfinding signs | Confident | Booking steps shown as a numbered path, like signs to a ward |

From the seed, derive palette, type, layout, navigation, components, imagery and motion — then fill a **Why** column for each concept: every major choice names the insight or principle it comes from. A choice with no domain reason is a default: replace it.

**Domain mood board** (Figma `02 · Direction`, one per concept): real-world references for the metaphor — materials, places, objects, light, signage, typography found in the domain. Original or licensed images, or descriptions; never screenshots of other apps.

## 4. Never repeat — inside a project or across projects
- **Sample log** — `redesign/<app-slug>/samples-log.md`: every sample ever shown for this app (round, name, seed insight, metaphor, primary hex, fonts, layout, navigation pattern and anatomy, icon package and style, component shape, and the user's verdict with the reason). Every new round — including "design another sample" — reads it first. A new sample must start from a seed not used yet and differ from **every** logged sample on every row of the distinctness table, not only from the other two in its round. A rejected sample's reasons are avoided in the next round.
- **Design history** — `~/.remaster/design-history.md` (in the user's home folder, so it persists across projects): one row per sample shown on any project (date, app, domain, concept name, metaphor, primary hue, fonts, layout + navigation). Read it before writing seeds; append after each round. A new project's concepts must not reuse another project's metaphor, font pairing, layout + navigation combination, or a primary hue within ~25° of one already used — unless the domain truly requires it (a genre convention), written in the Why column. If the file can't be read or written, say so; never claim the check ran.
- **No reused building blocks:** never reuse HTML, component code, token builders, Figma components or layouts from another project or another concept. Shared code is shared only inside one concept.
- **Default watchlist** — each allowed only with a written domain reason: Inter/Roboto/SF-only type · Poppins · a blue or purple primary · blue-purple gradients · a plain 4–5-tab bottom bar · rounded white cards on grey · glassmorphism · emoji, hand-drawn or mixed-package icons instead of a modern icon package · generic 3D blob illustrations.

## 5. The swap test (before showing any concept)
Ask: **"If I replaced this app's name with another app's, would this concept still fit?"** If yes, it isn't driven by the idea — go back to the seed and redo it.

**Recognition test:** with the logo and app name hidden, would someone recognise a distinct product identity, or think "generic AI template" or a competitor's app? If it reads as generic or as a competitor, strengthen what's distinctive (the seed's metaphor, signature moment, type, navigation) and test again. Then show each concept with its seed and one line on how it answers the domain.
