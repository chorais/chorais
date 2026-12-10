# CHORD-THEME-01
# Chord Visual Theme Specification

## Status

Draft — pending programme authority ratification.

Prepared 2026-12-10 alongside the generation of `website/chord/`. The light
("manuscript") ground is a deliberate derivation, recorded below; if the
authority amends any value, the amendment supersedes this document and the
published site assets follow.

**2026-12-10:** the authority delivered the **Chord Brand System v1.0**
design sheet (A1 Single Chord as canonical mark). Its colour system,
brand principles and symbol rules supersede the provisional ink/indigo/ochre
palette recorded below; the operative sections of this document have been
amended to align, and the superseded values are marked as historical.
See Amendments.

## Purpose

Defines the visual language, design philosophy, aesthetic principles and user
experience guidelines for all Chord language documentation and website
generation (`website/chord/`).

This document is consumed by the same documentation pipeline as
`chorais-theme.md` (CHORAIS-THEME-01) and acts as the authoritative visual
specification for the Chord section once promoted.

Companion specifications:

```text
chorais/design-concerns/chorais-theme.md   (CHORAIS-THEME-01)

lattice/design-concerns/lattice-theme.md   (LATTICE-THEME-01)
```

The three specifications describe one site family with distinct brand
identities. Where they conflict, each project's specification governs its own
section.

## Evidence Basis

Grounded in the repository record:

```text
docs/chord/language_overview.md        - Chord as the configuration and
                                        orchestration language used by Chorais

docs/chord/grammar_reference.md       - authoritative grammar sources
                                        (chord/grammar/Chord.g4, spec/chord.ebnf)

docs/spec/chord/chord-ebnf-frozen.md  - the frozen language contract (X.M.1)

.fugue/history/BRANCH-0_core-runtime/X0-initial-tasks/X.1-x2-ebnf-ir/
2026-03-29-branch-0-task-x-chorais-rename-runtime-split-and-chorus-scena.md
                                        - "Keep Chord as the language name"
```

and in the tree-sitter editor extension repository
(`tree-sitter-chord`), which packages the grammar for Zed.

---

# Core Brand Concept

## Chord

Chord is the description language of the Chorais family: the configuration and
orchestration language in which personas, choruses, scena, assemblies,
profiles and postures are written down.

Chord is:

```text
A Language

A Score

The Written Form Of The Performance
```

Chord is not:

```text

A Runtime

A Stage

A Database

A General-Purpose Programming Language

```

---

# The Central Visual Metaphor

## The Manuscript

Every Chorais performance is written before it is played. Chord is that
writing.

The family's three visual grounds therefore map onto one musical arc:

```text

Chorais   -  The Stage        (dark ground; light made visible)

Lattice   -  The Map          (dark ground; understanding held)

Chord     -  The Manuscript   (light ground; the language written down)

```

The core visual motif of Chord is:

```text
Three Perspectives, One Chord
```

The canonical mark (A1) expresses it directly: three primary strands —
Burgundy, Violet and Sage — remaining visually distinct, connected by a
single thinner Antique Gold chord. The strands are independent
perspectives; the gold is shared understanding. Gold always connects,
aligns, transfers and synthesises; it never dominates.

The convergence motif is shared with the family (independent lines arriving at
one point of resolution) but the medium is inverted: strands on a light,
ruled manuscript ground instead of light strands on a dark stage. The same
composition, seen from the composer's desk rather than the auditorium.
Written-before-performed remains the ground character: ruled paper, ink,
margin annotations, hand-set clarity.

Visuals should evoke:

```text
Ruled Paper

Ink Strands

Margin Annotations

Hand-Set Clarity

Precision Before Performance
```

rather than:

```text
Dark Consoles

Neon Grids

Corporate Stationery

Literal Sheet Music, Clefs Or Staves With Notes
```

The note-mark (the stylised quaver used across the family) remains the single
permitted literal musical element. Ruled hairlines are abstract paper rules,
not a musical staff: they carry no clef, no bar lines and no printed notes.

---

# Colour System

Amended 2026-12-10 to the Brand System v1.0 four-colour relationship model.
The former ink/indigo/ochre values are historical (see Amendments).

## Foundation Colours

### Warm Ivory

```css
#F7F3EB
```

Represents:

```text
The Manuscript Ground
```

The primary page background: documentation, the knowledge workspace. Warm,
not clinical white — working paper. `color-scheme: light` is set site-wide;
Chord is deliberately the family's only light surface, giving the strongest
possible juxtaposition against Stage Black (Chorais) and Void Navy (Lattice).

---

### Card (derived)

```css
#FFFDF8
```

Represents:

```text

The Raised Sheet

```

Panels, cards and code surfaces: a half-step brighter than the ivory ground,
like a fresh sheet laid on the desk. Derived; retained from the provisional
system and re-anchored to Warm Ivory.

---

## Text Colours

### Deep Ink

```css
#1D2430
```

Primary content. Typography, headings, navigation. A cool deep near-black —
the ink of record on the warm ivory ground.

---

### Secondary Text (derived)

```css
rgba(29, 36, 48, 0.62)
```

Secondary content: labels, captions, supporting UI text. Derived from Deep
Ink; supersedes the retired Pencil #6B645A.

---

## Semantic Colours — The Four-Voice Relationship Model

### Burgundy Primary

```css
#7B3253
```

Represents:

```text

Perspective

```

Usage: primary accents, key navigation, primary links. The first strand —
the leading interactive voice on the manuscript ground.

---

### Violet Secondary

```css
#6D5A8D
```

Represents:

```text

Interpretation

```

Usage: feature highlights, secondary actions, diagram emphasis. The second
strand.

---

### Sage Context

```css
#7F9277
```

Represents:

```text

Context

```

Usage: supporting UI, status elements, section accents. The third strand.
For small text on ivory, a darkened derivative is used (see Derived Values);
Sage itself carries blocks, borders and accents.

---

### Antique Gold

```css
#C29A58
```

Represents:

```text

Meaning, Synthesis, Connection

```

Usage: key interactions, active state, relationship indicators, chord
connectors. The gold chord. It may connect the strands; it never dominates
them: gold lines remain thinner than primary strands, and gold appears as
connection — never as mass.

---

## Retired Values (historical record)

```text
Paper      #FAF6EE  -> superseded by Warm Ivory #F7F3EB
Ink        #23201C  -> superseded by Deep Ink   #1D2430
Pencil     #6B645A  -> superseded by derived secondary text
Indigo     #453CA8  -> superseded by Burgundy  #7B3253 (leading voice)
Ochre      #A85B1C  -> superseded by Violet/Gold per role
Chalk      #9C93E8  -> superseded by Antique Gold #C29A58 as Chord's
                      voice on dark family surfaces
```

---

## Derived Values

```css
--line:       rgba(29, 36, 48, 0.14);  /* hairlines, borders, paper rules */
--card:       #FFFDF8;                 /* raised sheet */
--ink:        #1D2430;
--text-2:     rgba(29, 36, 48, 0.62);  /* secondary text */
--burgundy:   #7B3253;
--violet:     #6D5A8D;
--sage:       #7F9277;
--sage-deep:  #55684E;                 /* sage darkened for small text */
--gold:       #C29A58;
--gold-deep:  #8A6828;                 /* gold darkened for small text */
```

---

## Colour Discipline

```text

Strands Remain Distinct

Burgundy, Violet and Sage never blend into one another. Each perspective
stays visually identifiable wherever the three appear.

Gold Connects, Never Dominates

Gold indicates relationship, interpretation and synthesis — not importance.
Gold lines are thinner than strands; gold fills are lighter than strand fills.

Light Means Light

Chord pages never darken toward the family's stage grounds. The juxtaposition
is the point: you leave the auditorium when you open the manuscript.

No Voice Blending

Where Chorais's five-voice palette appears (cross-links, shared diagrams),
its strands stay distinguishable and follow CHORAIS-THEME-01.

```

---

# Brand System v1.0 — The Relationship Model

Recorded 2026-12-10 from the authority-delivered design sheet. The sheet
establishes A1 Single Chord as the canonical mark and builds the visual
system around the four-colour relationship model.

## Primary Logo

The Fraunces wordmark with the A1 symbol above it.

## Brand Principles

```text
Independent Perspectives

Represented by the three primary strands - Burgundy, Violet, Sage.
They remain visually distinct.

Shared Understanding

Represented by the gold chord. The gold element should always:
connect, align, transfer, synthesise. Never dominate.

```

## Symbol Construction

The symbol consists of three primary strands and one gold chord.

```text
Permitted

The chord may connect strands

Primary strands remain dominant

The gold line remains thinner

Curves are continuous

Prohibited

Hard angles

Geometric intersections

Complex mesh structures

Multiple chord connections

```

## UI Language

Section dividers carry the strand colours (Burgundy, Violet, Sage) with the
gold connector. Card headers may use subtle strand motifs — Perspective,
Interpretation, Context — linked by gold highlights.

## Information Architecture Rule

Gold always indicates relationship, interpretation and synthesis — rather
than importance. This differentiates Chord from Lattice, where gold acts
more like authority and validation.

## Hero Visual Direction

Unlike Lattice's network-wave hero:

```text
Large flowing strands

Occasional gold connectors

Cream background

Editorial layout

Lots of whitespace

```

The register is publishing, manuscript, score, interpretation — rather than
graph, network, infrastructure.

## App Icon Direction (future)

The recommended future icon is the symbolic relationship alone: three
strands, one gold chord, no text, no Fraunces — giving consistency between
website, application, documentation, GitHub and IDE tooling. The current app
icon of record (dark ground, from `tree-sitter-chord`) is retained until the
authority issues the replacement icon.

## Brand Positioning

```text
Lattice  - Structure, networks, authority

Chord    - Interpretation, synthesis, relationships

Chorus   - Collective voice, collaboration, resonance

```

---

# Typography

## Display / Hero H1

```text
Fraunces
```

Fraunces carries the hero and page H1 alone, and — under Brand System v1.0 —
the brand wordmark: the primary logo lockup is the Fraunces wordmark with the
A1 symbol above it, and the site header uses the A1 mark beside the Fraunces
word "Chord". It is the engraved-score
note: musical scores are traditionally titled in serif faces, and
Fraunces at weight 600 with its optical-size axis evokes engraved plate
titling without imitating handwriting or literal notation — honouring
the family-wide no-literal-sheet-music discipline (see CHORAIS-THEME-01).
Selected from a five-candidate comparison (Fraunces, EB Garamond,
Cormorant Garamond, Spectral, Space Grotesk baseline) against the shipped
paper/ink/indigo palette. Scoping it to H1 keeps the dense reading pages
calm and the JetBrains Mono code blocks untouched.

---

## Headings (H2–H4) And Brand

```text
Space Grotesk
```

Shared with Lattice and Chorais; the family resemblance is intentional.
Keeping Grotesk below the H1 means the serif reads as Chord's own voice
rather than a different website, and preserves the sibling signature on
every secondary heading.

---

## Body

```text
Inter
```

---

## Technical Content

```text
JetBrains Mono
```

Named for Chord source in CHORAIS-THEME-01 and used as the code face of
record here:

```text

Chord Source Examples

Grammar Rules (EBNF, ANTLR)

Scena Configurations

CLI Transcripts

```

Code is the leading content type on Chord pages and is set generously: large
line-height, visible surface (Card on Paper), a labelled header rule on
example blocks.

---

# Motion Design

## Permitted Motion

```text

Written-Once Strand Draw (strands draw themselves on load, then rest)

Convergence Sounding (soft gold resonance rings at the focal node only)

Fade Convergence

Quiet Settling Of Cards

```

## Forbidden Motion

```text

Continuous Rotation

Particle Storms

Neon Effects

Equaliser Bars And Waveform Cliches

```

All motion respects `prefers-reduced-motion`.

---

# User Experience Principles

## The Reader Is A Composer

Chord documentation addresses the reader as someone about to write:

```text

Show The Shape Of A Declaration Before Its Rules

Show A Working Example Before Its Edge Cases

Explain What The Runtime Will Do With What Is Written

```

## Precision Without Pedantry

The frozen grammar is authoritative, but pages lead with readable statements
and keep the EBNF close at hand rather than in front.

## Honesty About Freeze Status

The language contract is frozen (X.M.1). Pages state this plainly and mark
policy material (for example the dotted identifier policy) with its own
status.

---

# Theme Invariants

The website must never imply:

```text

That Chord Executes Anything Itself

That The Language Is Unfrozen Or Fluid

That Chord Is A General Configuration Format Independent Of Chorais

```

The visual language should reinforce:

```text

Written Before Performed

Precision As Care

The Same Composition From The Composer's Desk

One Family, Three Grounds

```

---

# Asset Register

Held in `website/chord/assets/`:

```text
chord-logo.PNG  - Canonical A1 symbol mark, supplied by the authority
                  (806×263). The non-text and menu logo of record; used in
                  the header lockup on all six chord pages beside the
                  Fraunces wordmark. Uppercase extension is part of the
                  filename (GitHub Pages URLs are case-sensitive).

chord-logo-text.PNG - Canonical wordmark lockup (symbol above Fraunces
                  "CHORD"), supplied by the authority (1075×717). Held;
                  no directed use yet.

icon.png        - Chord app icon of record (dark ground, from
                  tree-sitter-chord); retained as the site favicon until
                  the A1-derived icon is issued.

site.css        - Published theme implementation

hero-ink.svg    - The manuscript hero: three tapered wave strands
                  (Burgundy, Violet, Sage) flowing across ruled paper,
                  crossed by the single thinner gold chord, in the visual
                  language of the canonical A1 mark. The ink sweeps in
                  once on load (left-to-right wipe), then rests; small
                  fully-opaque glints travel the strands thereafter
                  (strand base opacity 0.9, glint 1.0). Static full
                  manuscript is the default; motion is gated under
                  prefers-reduced-motion: no-preference.
```

The derived `a1-mark.svg` web adaptation (an agent recreation of A1 pending
the canonical asset) was retired on the same date the canonical assets were
supplied and is no longer referenced.

## 2026-12-10 - Hero Restyled To The A1 Wave Language (authority-directed)

The authority directed that `hero-ink.svg` adopt the flowing wave
composition of the canonical A1 mark, with subtle animated highlights
travelling the strands. The convergence composition (strands meeting at a
focal node, gold outflow connector, resonance rings, focal dot and wash)
was retired. The hero is now three tapered wave strands — crest left,
trough mid, rise right, in the Burgundy/Violet/Sage of the colour system —
crossed by the single thinner gold chord (strand bodies 22-26 units, gold
14: strands dominant, gold connects). The ink is written once on load by a
left-to-right sweep, then rests.

Continuous motion returns as **travelling glints**: a small fully-opaque
section per strand (base strand opacity 0.9, glint 1.0 — a breath, not a
note; no glyphs), looping every 16-22s per strand. This supersedes the
heading-zone stillness posture of the Hero Motion amendment above: motion
is opacity-only and was explicitly directed by the authority. The static
manuscript remains the default render — animation is gated under
`prefers-reduced-motion: no-preference` — so reduced-motion users and any
renderer that cannot evaluate the query see the finished, fully drawn page.
Verified by canvas sampling (strand geometry, widths and crossings in SVG
space), timed pixel-diff (glints move; nothing else does), and a
never-matching-media-query copy rendering the static fallback with zero
pixel change over time.

No additional brand imagery is ratified for Chord yet. Photographic or
illustrated backdrops, if later ratified, belong in
`chorais/design-concerns/additional-assets/` and are published to the site by
the website project, mirroring the Chorais convention.

---

# Amendments

## 2026-12-10 - Chord Brand System v1.0 integrated (A1 canonical mark)

The authority delivered the **Chord Brand System v1.0** design sheet,
establishing **A1 Single Chord** as the canonical mark and the
four-colour relationship model as the colour system: Burgundy #7B3253
(Perspective), Violet #6D5A8D (Interpretation), Sage #7F9277 (Context) and
Antique Gold #C29A58 (Meaning, synthesis, connection), on Warm Ivory
#F7F3EB with Deep Ink #1D2430 typography. Gold indicates relationship,
interpretation and synthesis — never importance or dominance — which
differentiates Chord from Lattice, where gold carries authority and
validation.

Supersedences: Paper → Warm Ivory; Ink → Deep Ink; Pencil → derived
secondary text; Indigo → Burgundy (leading interactive voice); Ochre →
Violet/Gold per role; Chalk Violet → Antique Gold as Chord's voice on dark
family surfaces (root landing page card gradient and swatches updated to
the four-voice system).

Brand principles recorded: three strands remain visually distinct
(Independent Perspectives); the gold chord always connects, aligns,
transfers and synthesises, never dominates (Shared Understanding). Symbol
rules: chord may connect strands; strands remain dominant; gold remains
thinner; curves are continuous; no hard angles, no geometric
intersections, no mesh structures, no multiple chord connections. Fraunces
is elevated to the brand wordmark (lockup: A1 symbol above the Fraunces
wordmark; site header: A1 mark beside the Fraunces word).

Site propagation (published assets follow the amendment): `site.css`
recoloured to the four-voice system; `hero-ink.svg` strands recoloured to
Burgundy/Violet/Sage with the gold chord as the outflow connector and gold
resonance rings; `a1-mark.svg` added as a derived web adaptation of A1
(pending the canonical asset); header lockup updated on all six chord
pages; root index Chord card and swatches updated. The app icon of record
is unchanged pending an authority-issued A1 icon.

## 2026-12-10 - Hero Motion Amended (authority-directed)

The travelling note-marks (the family's animated quavers) were removed from
the manuscript hero. On the light ground the glyphs crossed the heading zone
while in motion, harming heading discernibility - a problem the dark-family
heros do not share, since their glyphs read against Stage Black and Void
Navy. The hero now moves in two quieter registers: the ink is **written
once** on load (strands draw themselves, then rest - a manuscript is
written, not looped), and the only continuous motion is **convergence
sounding**: soft resonance rings expanding from the focal node, positioned
glyph-free and right of the text. Verified by timed pixel comparison: the
heading zone (x 0-720 of the 1280-wide hero) is pixel-stable from the
moment the ink completes onward; rings never enter it. Reduced-motion
behaviour is unchanged: a static, fully drawn manuscript.

## 2026-12-10 - Canonical A1 Assets Supplied

The authority supplied the canonical logo assets. `chord-logo.PNG`
(806×263, the A1 symbol mark) is now the non-text and menu logo of record,
replacing `a1-mark.svg` in the header lockup on all six chord pages. The
derived SVG recreation is retired and removed from the asset register.
`chord-logo-text.PNG` (1075×717, the symbol-above-wordmark lockup) is held
in `website/chord/assets/` with no directed use yet. `icon.png` remains the
app icon of record and the site favicon pending an authority-issued
A1-derived icon. Filenames retain the uppercase `.PNG` extension; site URLs
must match case exactly.

The family landing page (`website/index.html`) Chord card icon also now
uses the canonical `chord-logo.PNG`, displayed whole on a Warm Ivory tile
(`#F7F3EB`, the family's only light surface) instead of being cropped to a
square on the dark `icon.png` tile previously used. `icon.png` remains the
site favicon of record on chord pages.

---

# Relationship To The Family

```text

One Site Family

Shared layout skeleton, typography pairing and convergence motif.

Three Grounds

Lattice:  the map, Void Navy, cool structural calm.
Chorais:  the performance, Stage Black, converging warmth.
Chord:    the manuscript, Warm Ivory, ink precision.

No Metaphor Mixing

A Chord page does not borrow Lattice's fabric or Chorais's stage photography.
Cross-links between sections are permitted and encouraged where concepts
genuinely connect.

```

---

# Success Criterion

A first-time visitor should leave with the impression:

```text

Chord is the language in which a Chorais performance is written -
declarations, stages and governance, precise and inspectable -
and I could write it.

```

not:

```text

Chord is a config file format for some AI tool.

```

---

# Final Principle

The score is written before the performance.

Chord pages are the desk where that writing happens: light, ruled, precise,
ink-first.
