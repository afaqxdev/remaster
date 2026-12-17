# Domain immersion — the idea drives the design (start of Phase 3, before any concept)

> **Apps only.** For a game, use `game-design.md` instead.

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

## 3. Start from the user's job, then the look
The order is fixed: **job → first screen → structure → quality → style.** A sample that starts from a style is redone.

**a. The job (one page, before any style).** Who is this person at the moment they open the app, what do they want done, what worries them, and what tells them it worked? Then, for the home screen: the one thing they must see first, the one action they must be able to take, and what can wait for another screen. Test it with a sentence a real user would say: "I deleted my photos, can I get them back?" The home screen must answer that sentence.

**b. Quality references.** Pick 3–5 top-rated apps, some from the category and some outside it known for their finish, besides the app being remastered. Note as text what makes them feel finished: how the first screen leads the eye, how much real content they show, how imagery and type are used, how the main task flows. Put it on `01 · Research` → **Quality bar**. They set the level, never the look: no screenshots in the design file, nothing traced or rebuilt.

**c. Three directions that answer the job differently.** Each has: the **insight** it answers · **what leads the home screen** · how the **main task** flows · the **emotion** · one **memorable moment** made of the app's own content. Layout and navigation follow from these, so they differ because the answers differ.

| Direction (patient booking; an example only) | Insight | Leads the home screen | Memorable moment |
|---|---|---|---|
| Next step | Patients book while anxious | The next appointment, or one clear "Book a doctor" | The confirmation shows exactly when and where, with the way there |
| Family | Caregivers book for several people | The people, each with what's due | Booking for a child takes two taps |
| Right doctor | Choosing is the hard part | The question "What's wrong?" | Answers narrow to three doctors, each with the reason |

**d. Metaphors are optional.** Use one only if a user would understand it with no explanation and it makes the task clearer. Never name screens, buttons or features after it, and never dress a plain tool in a costume. When in doubt, leave it out: a plain idea, beautifully made, beats a clever one.

**e. Rich, not plain.** Removing decoration isn't a design. Each main screen needs one place with real visual weight: large photos or previews of the user's own content, a crafted illustration or 3D object, a strong chart, confident type or a bold colour field. The rest stays quiet so that it leads.

**f. Dice for small details only.** Models repeat themselves, so let chance decide what has no better reason:
```bash
python3 <remaster skill folder>/scripts/design_dice.py <app-slug>            # 3 samples
python3 <remaster skill folder>/scripts/design_dice.py <app-slug> --count 1  # "design another sample"
```
It draws shape, type genre, icon package, motion and a starting hue. These are suggestions: change any that suits the user, the content or the brand less well, with a short reason. Layout, navigation, imagery, density and first-run screens are never drawn; they come from a–e. Log the draw and its seed in `samples-log.md`; after the user has seen the samples, record it with `--record` (same `--seed`). If Python can't run, say so and continue.

Then fill a **Why** column for each direction: every major choice names the insight it comes from.

**Domain mood board** (Figma `02 · Direction`, one per concept): real-world references for the direction — materials, places, objects, light, signage, typography found in the domain. Original or licensed images, or descriptions; never screenshots of other apps.

## 4. Never repeat — inside a project or across projects
- **Sample log** — `redesign/<app-slug>/samples-log.md`: every sample ever shown for this app (round, name, seed insight, metaphor, primary hex, fonts, layout, navigation pattern and anatomy, icon package and style, component shape, and the user's verdict with the reason). Every new round — including "design another sample" — reads it first. A new sample must start from a new answer to the job and be clearly different from every logged sample at first sight. **Better comes before different:** never choose a weaker layout, font or colour only because the stronger one was used before. A rejected sample's reasons are avoided in the next round.
- **Design history** — `~/.remaster/design-history.md` (in the user's home folder, so it persists across projects): one row per sample shown on any project (date, app, domain, concept name, metaphor, primary hue, fonts, layout + navigation; for a game: date, game, genre, fantasy, material, board and lobby layout, type). Start the file with two headings, `## Samples` and `## Lessons`, when it doesn't exist yet. Read it before writing seeds; append after each round. Avoid repeating another project's whole look (the same font pairing, hue and layout together). Repeating one of them is fine when it's the best answer for these users; say why. Also read its **Lessons** section (`sample-gate.md` §4). If the file can't be read or written, say so; never claim the check ran.
- **No reused building blocks:** never reuse HTML, component code, token builders, Figma components or layouts from another project or another concept. Shared code is shared only inside one concept.
- **Default watchlist** — each allowed only with a written domain reason: Inter/Roboto/SF-only type · Poppins · a blue or purple primary · blue-purple gradients · a plain 4–5-tab bottom bar · rounded white cards on grey · glassmorphism · emoji, hand-drawn or mixed-package icons instead of a modern icon package · generic 3D blob illustrations.

## 5. The swap test (before showing any concept)
Ask: **"If I replaced this app's name with another app's, would this concept still fit?"** If yes, it isn't driven by the idea — go back to the seed and redo it.

**Recognition test:** with the logo and app name hidden, would someone recognise a distinct product identity, or think "generic AI template" or a competitor's app? If it reads as generic or as a competitor, strengthen what's distinctive (the memorable moment, imagery, type, structure) and test again. Then pass the **sample gate** (`sample-gate.md`). Then show each concept with its seed and one line on how it answers the domain.
