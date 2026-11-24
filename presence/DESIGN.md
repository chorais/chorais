# Design System — Lattice Visual Language (CHORAIS-UI:01)

Directive: `CHORAIS-UI:01` — adopted across Presence Web and the embedded Chorais Web surface (`chorais/web/static`, built from this app).

## Theme

Single dark institutional theme ("Lattice"). Deep navy substrates, silver typography, layered accent colours. There is no light mode; the ThemeManager maps both colour modes onto this palette.

## Colour

### Core tokens (CSS custom properties, defined on `:root` in `main.scss`)

| Token | Value | Layer / meaning |
|---|---|---|
| `--void-navy` | `#061326` | Background. Structure, persistence, institution |
| `--deep-ocean` | `#0F2747` | Elevated background. Panels, cards |
| `--lattice-silver` | `#DCE8F0` | Primary text. Records, knowledge, clarity |
| `--structural-steel` | `#92A8BD` | Muted text. Secondary information |
| `--chorais-cyan` | `#55D8FF` | Connection layer. Links, hovers, active patterns, interactive controls |
| `--lattice-blue` | `#3B82F6` | Understanding layer. Primary buttons, selected states, focus indicators |
| `--synthesis-violet` | `#8B7DFF` | Synthesis layer. Chorus activity, reconciliation, understanding views |
| `--determination-gold` | `#F5C85A` | Authority layer. **Rare** — accepted determinations, authority status, ratified decisions, governance milestones. Never generic buttons |
| `--success` | `#3DD598` | Positive status |
| `--warning` | `#F5A623` | Caution status |
| `--danger` | `#FF5B6E` | Failure status |

SCSS aliases (auto-injected into every component via `variables.scss`): `$color-background` (void navy), `$color-background-alt` (deep ocean), `$color-surface` (card glass), `$color-text`, `$color-text-muted`, `$color-primary` (lattice blue), `$color-primary-interactive` (chorais cyan), `$color-info` (cyan), `$color-secondary` (steel), plus `$color-success/warning/error`.

### Usage rules

- Gold is scarce by law. If an element is not a determination, authority marker, or ratification milestone, it does not get gold.
- Chorais surfaces (personas, choruses, emergence) bias cyan/blue/violet; Lattice surfaces (records, structure, authority) bias navy/silver/cyan.
- Hovers on interactive elements glow cyan: `0 0 10px rgba(85,216,255,.4), 0 0 20px rgba(85,216,255,.2)`.
- Chorus surfaces take violet glow accents; authority surfaces take gold edge highlights and subtle gold node illumination.

## Typography

| Role | Family | Usage |
|---|---|---|
| Display | Space Grotesk (`@fontsource-variable/space-grotesk`) | Hero titles, page titles, section headers, architecture diagrams |
| Body | Inter (`@fontsource-variable/inter`) | Paragraphs, navigation, cards, forms, governance commentary |
| Mono | JetBrains Mono (`@fontsource-variable/jetbrains-mono`) | Record IDs, determinations, trace IDs, governance evidence, authority references, execution receipts |

Self-hosted via Fontsource variable fonts (no network dependency at runtime). Headings use Space Grotesk with `letter-spacing` ≥ -0.02em; hierarchy steps ≥ 1.25 ratio.

## Visual motif

**Wave Lattice** — connected node fields, structural meshes, curved lattice surfaces, organically flowing geometry; suggests understanding propagating through structure (not network traffic). Implemented as low-opacity SVG layers (`static/lattice-hero.svg` on the login hero, `static/lattice-field.svg` as the faint app background).

## Components

### Cards / panels

```css
background: rgba(15, 39, 71, 0.65);   /* --deep-ocean at 65% */
backdrop-filter: blur(20px);
border: 1px solid rgba(85, 216, 255, 0.15);
border-radius: 16px;
```

Panels layer on the void-navy substrate; hover lifts with the cyan glow, never a drop shadow.

### Navigation

Mission control: wide spacing, understated typography, minimal decoration. Active item = cyan connection edge + subtle glow; no filled pills.

### Forms

Dark inputs on deep-ocean: `background: rgba(6, 19, 38, 0.6)`, steel border at rest, cyan border + glow on focus. Labels in steel, small caps only for short field labels.

### Status

Status communicates through text + colour; the semantic palette (`--success/--warning/--danger`) is used for health and execution states. Severity badges keep a tinted background of their own hue at ~12% opacity.

## Layout

- App shell: fixed header, left rail (sidebar), scrollable main region. Wide spacing rhythm (base spacing unchanged).
- Main content caps around 1200px wide with generous gutters.
- Lists and tables separate records with hairline cyan-tinted borders, never heavy dividers.

## Surface State Convention (P6 — Truthful Surface Completion)

Governing authorities: `DEMO-AL:1-P6-OPEN-01` (D-1..D-4), `DA-P1 — Demonstrations Must Be True`, AP-1 Truthfulness. Implementation documentation only — not a protected-area act.

Every Presence fetch of an operator-origin capability resolves into exactly one of four surface states (`src/lib/api/surface.ts`):

| State | Meaning | Trigger | Rendering |
|---|---|---|---|
| `data` | Truthful payload (Runtime / Governance / Evidence derived) | 2xx | Normal surface |
| `unknown` | Capability not served by the operator origin | HTTP 404 | `<SurfaceUnknown>` — structural-steel dashed panel, mono `UNKNOWN` badge |
| `unavailable` | Origin answered but capability failed | 5xx, malformed body | Warning-amber banner |
| `error` | Transport or authorisation failure | network, 401, 403 | Danger-red banner |

Rules:

- **UNKNOWN is a first-class truthful state** (Truthful 404 Principle). A 404 is never an error and never triggers fabrication. `Unknown` is preferred over `Estimated`, `Placeholder`, `Mocked`, `Assumed` — an unknown value is not a defect; an unexplained value is.
- **UNKNOWN is visually distinct** from error (red), unavailable (amber), loading (spinner), and empty (muted text) — P6-AC-3.
- A missing capability is preferable to a fabricated capability. A 404's first question is *"should this capability exist on the operator origin?"*, never *"how fast can it be ported?"*.
- Exemplar: `/mesh` (a DEMO-AL:4 surface) renders `SurfaceUnknown` when `/api/mesh/topology` returns 404. Catalogue-only plugins (`src/lib/plugins/loader.ts`) register truthful empty-UI metadata, and `/plugins/[plugin]` renders `SurfaceUnknown` for the absent detail surface.

## Motion

- Exponential ease-out (`cubic-bezier(0.16, 1, 0.3, 1)`) for hovers, panel transitions, view entries.
- Hover glows and border transitions at 150–250ms.
- No bounce, no elastic, no playful motion.
- All decorative motion disabled under `prefers-reduced-motion: reduce` (crossfade or none).
