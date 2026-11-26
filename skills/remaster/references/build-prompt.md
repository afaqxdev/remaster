# Phase 8: Development spec (`build-prompt.md`)

After Phase 4, write a short version that covers only the approved sample. In Phase 8, rewrite it as the full prompt that maps **every Figma screen, component, asset, interaction and animation** to its implementation, and documents dependencies, project conventions, localization, accessibility and acceptance criteria. It must let Claude implement the design without guessing: link to the other deliverables for detail, but put every decision that affects code in the prompt itself.

## Ask first: state management and project structure (start of Phase 8)
Before writing the spec, ask both in one message, with options and a recommendation for this app. Never pick silently.

**"Which state management do you want?"**
1. **Riverpod** (recommended for most new apps) — compile-safe, easy to test, dependency injection built in.
2. **Bloc / Cubit** — explicit events and states; suits larger teams and complex flows; more boilerplate.
3. **Provider** — simplest; fine for small apps with little shared state.
4. **GetX** — fast to write, but mixes navigation, DI and state; harder to test and scale.
Other choices (MobX, Signals, …) are welcome.

**"Which project structure do you want?"** — show each as a short folder tree:
1. **Feature-first, clean architecture** (recommended for most apps) — `lib/core/…`, `lib/features/<feature>/{data,domain,presentation}`.
2. **Feature-first, simple** — `lib/features/<feature>/{models,screens,widgets,state}`; less layering for small apps.
3. **Layer-first** — `lib/{data,domain,presentation}/<feature>`; one layer per folder.
4. **MVVM** — `lib/{models,views,viewmodels,services}`.

**Existing project:** detect what it already uses, show it, and ask "Keep this?" — changing it needs a reason and the user's yes.
Record both answers in `status.md` and in §2 below; Gate 2 restates them; the final `README.md` documents them (`implementation.md` → Phase 10 step 7).

## Template

```markdown
# Build: <App> (Flutter)

You are implementing an approved redesign. Source of truth, in order: this prompt,
design-system.md, screen-specifications.md, ux-flows.md, motion-system.md, app-dossier.md.
Do not invent features, APIs, data or backend services. Use placeholders only where marked
APPROVED-PLACEHOLDER. If something is ambiguous, ask.

## 1. Product
Purpose, audience, target platform(s): <Android | iOS | Both>. Verified features vs assumptions.

## 2. Architecture & data contract (required before Phase 9)
- **Folder structure:** the structure the user chose (full folder tree), or the existing project's.
- **State management:** the user's choice, or the existing project's. Never `setState` sprawl across large screens.
- **Navigation:** GoRouter route table — name, path, params, transition, guards, deep links (e.g., `/c/:code` for challenges), `StatefulShellRoute` for tabs.
- **Data contract:** every model (fields, types, nullability, JSON keys) and every repository interface (methods, errors) per feature.
- **Dependency injection & mock data layer:** every repository/service is an interface injected via DI matching the chosen state management (Riverpod providers, Bloc + `get_it`, Provider, constructors). Mock implementations + fixtures cover every state in `screen-specifications.md` (empty, loading, error, offline, success) and are selected by DI overrides, so 9b–9c run without a backend and 9d swaps to real implementations with zero UI changes.
- **Persistence & services:** local storage choice, analytics/ads/billing boundaries behind interfaces.
- **Engagement:** approved mechanics' logic (progress, rewards, streak rules incl. freeze/repair), notification schedule, permission timing and per-type controls, and the analytics events from the measurement plan in `engagement-retention.md` — all behind interfaces.

## 2b. Project
- New app: `flutter create --org <org> --platforms=<...> <name>`; build from the approved Figma frames.
- Existing app: audit first; keep its architecture, state management and business logic;
  restyle without replacing working logic.
- Stack (unless the project already uses something else): go_router (StatefulShellRoute for tabs),
  <the chosen state management>, `animations` package, <fonts via google_fonts or bundled>.
- Folder structure: the one the user chose (§2).

## 3. Design tokens
Paste final tokens: colors (per chosen theme mode), text styles, spacing, radii, elevation, motion.
Fonts: the approved families with their purpose, source and licence, loaded via bundled assets or `google_fonts` (bundled for release).
Implement in theme/tokens.dart + ThemeData + ThemeExtension. No hardcoded values in screens.

## 4. Components
List each reusable widget, its variants, states and tokens.
Icons: the icon package and version from the approved design (e.g. `iconsax`, `phosphor_flutter`), its style and size — the same icons as Figma, no substitutes.

## 5. Navigation & routes
The approved navigation pattern and the Flutter approach chosen in `signature-elements.md` §1 (widget or vetted package, indicator motion, states).
Route table: name | path | params | transition | back behavior | state preservation. Deep links.

## 6. Screens (MVP order)
For each: purpose, layout, components, copy, actions, validation, all states, responsive, a11y, motion.

## 7. Motion
Landing screens first: splash → onboarding → home as approved in Figma, with the Flutter techniques from `signature-elements.md` §3. Then transition rules per route, splash, onboarding, nav, micro-interactions, reduced motion.

## 8. Data & backend boundaries
Repositories/interfaces per feature; which are real (with known endpoints) vs approved placeholders.
Services from `app-dossier.md` → Services & cost, within the user's budget: the chosen provider/package per need, its free-tier limits, and the upgrade path behind the same interface. With budget 0, no paid-only package or service appears in the spec — but every feature, screen and state still does; only the provider behind each interface changes.

## 9. Localization & accessibility
ARB-based l10n, RTL if relevant, semantics labels, text scaling, contrast, 48dp targets.

## 10. Priorities
MVP: <screens/features>. Then: <...>. Then: <...>.

## 11. Quality, testing, performance
- `flutter analyze` clean; widget tests for key components; navigation tests for critical journeys;
  golden tests for the main screens if practical.
- Verify on small/large phones (and tablet if relevant) for each target platform.
- No jank in profile mode on key transitions; controllers disposed; no needless rebuilds.

## 12. Acceptance criteria
Checklist per screen and flow — observable and testable.
```
