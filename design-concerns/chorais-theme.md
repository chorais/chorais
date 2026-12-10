# CHORAIS-THEME-01
# Chorais Visual Theme Specification

## Status

Canonical

Ratified by programme authority, 2026-12-10. Stage Black and Pit hex values
remain derivations from the design sheet pending confirmation against the
design source; if the source publishes exact values they supersede the ones
recorded here.

## Purpose

Defines the visual language, design philosophy, aesthetic principles and user experience guidelines for all Chorais documentation and website generation.

This document is consumed by:

```text
docs-discover

docs-graph

docs-generate

docs-diagram

docs-validate

docs-publish
```

and acts as the authoritative visual specification for Chorais once promoted.

Companion specification: `lattice/design-concerns/lattice-theme.md` (LATTICE-THEME-01). The two specifications describe one site family with distinct brand identities. Where they conflict, each project's specification governs its own section.

## Evidence Basis

The linguistic and nomenclature claims in this document are grounded in the repository record, principally:

```text
.fugue/history/BRANCH-0_core-runtime/X0-initial-tasks/X.1-x2-ebnf-ir/
2026-03-29-branch-0-task-x-chorais-rename-runtime-split-and-chorus-scena.md

.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/
service-nomenclature-and-stewardship-model.md
```

and in the brand design sheet (`chorais-design-sheet.png`) held alongside this document.

---

# Core Brand Concept

## Chorais

Chorais is a runtime substrate and governance-first system for orchestrating independent cognitive voices into coherent performance.

It is not:

```text
A Chatbot

A Model Provider

A Workflow Engine

A Framework

A Single Monolithic Intelligence
```

Chorais coordinates:

```text

Personas

Choruses

Scena

Providers

Memory

Governance
```

into performances that are inspectable, traceable and governed.

---

# Name and Linguistic Root

## Chorais

The name is Lithuanian. "Chorais" carries the sense of:

```text
With Choruses

By Means Of Choruses
```

The name was chosen deliberately (Branch 0, Task X rename record) to:

```text
Avoid conflict with an existing AI product named Chorus

Remain distinct and searchable

Preserve the musical metaphor of the system

Keep Chord as the language name
```

The tagline of record is:

```text
By Means Of Choruses
```

with the supporting line:

```text
Different Strengths. Shared Performance.
```

---

# The Central Visual Metaphor

## The Performance

The core visual motif of Chorais is:

```text
Independent Voices Converging Into Coherent Output
```

The construction sequence of the brand mark states it exactly:

```text
1. Multiple Inputs  -  Distinct Perspectives

2. Composition      -  Independent Voices Converge

3. Coherent Output  -  A Unified Performance
```

Visuals should evoke:

```text
Voices

Convergence

Performance

Orchestration

Ensemble

Coherence Without Uniformity
```

rather than:

```text
Storage

Hierarchy

Administration

Mechanical Pipelines
```

The musical metaphor is structural, not decorative. Chord (the language), Chorus (system-level orchestration), Scena (the container on a Chorais host) and ensemble (the execution grouping) all inherit their names from it. The visual language should honour that lineage without resorting to literal musical illustration.

---

# Design Narrative

The website should communicate:

```text
Five Distinct Inputs
        ↓

Composition
        ↓

Independent Voices Converge
        ↓

Coherent Output
        ↓

A Governed Performance
```

The website should feel like:

```text
Watching A Performance Come Together
```

rather than:

```text
Reading A Product Manual
```

---

# Visual Language

## Preferred Imagery

Use:

```text
Converging Strands

Woven Voice Lines

Ensemble Groupings

Stage Light On A Dark Stage

Composition Diagrams (inputs to output)

Coherent Points Of Resolution
```

---

## Avoid

```text
Literal Sheet Music

Treble Clefs

Pianos And Orchestra Photography

Robots

Artificial Intelligence Faces

Corporate Stock Photography

Gaming Aesthetics

Cyberpunk Themes
```

The stylised note-mark of the logo is the single permitted literal musical element, used as brand identity only. Page content and diagrams should not add further literal musical symbols.

---

# Colour System

## Foundation Colours

### Stage Black

```css
#0A0D12
```

Represents:

```text
The Stage
```

The performance space itself: near-black, warm-neutral rather than blue-navy. Chorais pages sit on a darker, less blue ground than Lattice's Void Navy; the two systems are siblings, not twins.

---

### Pit

```css
#131A22
```

Represents:

```text
Structural Depth
```

Panels, cards, code surfaces, the orchestra pit beneath the performance.

---

## Text Colours

### Ivory

```css
#F8F8F2
```

Primary content. Drawn from the brand palette (Ivory #F8F8F2) and doubling as the Experience voice colour.

---

### Silver

```css
#A8B0BC
```

Secondary content. Large sizes only.

---

## Semantic Colours

The five brand accents are the five input strands of the design sheet. Their semantic roles are fixed by the sheet's own labelling and must be used consistently.

### Knowledge Cyan

```css
#00E5D7
```

Represents:

```text
Knowledge

Relationships

Connectivity

Primary Accent (links, flow, active states)
```

The leading voice. Cyan carries the default interactive accent across the site.

---

### Perspective Amber

```css
#FFB347
```

Represents:

```text
Perspective

Highlight

Attention Without Alarm
```

---

### Values Violet

```css
#A855F7
```

Represents:

```text
Values

Emergence

Synthesis
```

---

### Constraints Blue

```css
#3B82F6
```

Represents:

```text
Constraints

Boundaries

Structural Elements
```

---

### Experience Ivory

```css
#F8F8F2
```

Represents:

```text
Experience

Coherent Output

The Resolved Line
```

The strand that carries through the composition to the single point of resolution in the brand mark. Ivory is reserved for text and for depictions of coherent output; it is not used as a decorative accent.

---

## Derived Values

```css
--line:  rgba(248, 248, 242, 0.12);   /* hairlines, borders */
--panel: rgba(19, 26, 34, 0.6);       /* panel fill on Stage Black */
```

---

## Colour Discipline

```text
One Leading Voice Per Composition

Cyan leads interactive elements; the other accents support.

Never Render A Voice As An Error

Amber is attention, not failure. Failure states use dedicated error
semantics outside the five-voice palette.

No Voice Blending

The five accents may converge visually (crossing strands) but must
remain distinguishable. Coherence is not uniformity.
```

---

# Typography

## Headings

```text
Space Grotesk
```

Characteristics:

```text
Clear

Modern

Performative
```

Shared with Lattice; the family resemblance across the site is intentional.

---

## Body

```text
Inter
```

Characteristics:

```text
Readable

Neutral

Professional
```

---

## Technical Content

```text
JetBrains Mono
```

Used for:

```text
Chord Source Examples

Chorus Definitions

Scena Configurations

CLI

Schemas

Reference Material
```

---

# Performance Visualisation

The website should visualise orchestration.

---

## Voices (Personas, Providers)

Represented as:

```text
Distinct Strands

Separate Lines
```

Each voice keeps its own colour and identity throughout a composition.

---

## Composition (Choruses)

Represented as:

```text
Convergence

Weaving

Crossing Points
```

between voice lines, without the lines losing their distinctness.

---

## Constraints And Boundaries

Represented through:

```text
Structural Blue Elements

Frames

Edges Of The Stage
```

not:

```text
Cages

Locks

Warning Tape
```

---

## Coherent Output

Represented through:

```text
The Resolved Point

The Carried Line

Ivory Continuity
```

matching the brand mark's single luminous point of resolution.

---

## Governance

Represented through:

```text
Visible Structure

Stage Boundaries

Programme Records
```

Governance is part of the stage, not an overlay applied afterwards.

---

# Motion Design

## Permitted Motion

```text
Voice Convergence

Strand Flow Along Lines

Breathing Pulse (ensemble presence, like Lattice node pulsing)

Coherence Glow (the resolution point)

Subtle Perspective Shifts
```

---

## Forbidden Motion

```text
Continuous Rotation

Particle Storms

Neon Effects

Equaliser Bars And Waveform Cliches

Gaming Aesthetics

Cyberpunk Themes
```

All motion respects `prefers-reduced-motion`, as in the Lattice implementation.

---

# User Experience Principles

## Understanding Before Features

Every page should explain:

```text
Why It Matters
```

before:

```text
How It Works
```

---

## Relationships Before Lists

Prefer:

```text
Connected Information
```

over:

```text
Enumerated Information
```

---

## Exploration Before Reference

The website should encourage:

```text
Discovery
```

before:

```text
Lookup
```

---

## The Audience Is A Witness, Not An Operator

Documentation should show the reader how a performance comes together and how to inspect it, before instructing them in operation.

---

# Audience Experience

The site should support the audiences of record from the foundations audience matrix:

```text
End User

Executive

Manager

Administrator

Technical Reader

Technical Enthusiast

Developer

Architect

AI Engineer
```

Each audience should feel as though:

```text
They Are Watching Independent Voices Perform Together
```

rather than:

```text
Reading Documentation
```

---

# Diagram Guidance

Generated diagrams should prioritise:

```text
Meaning

Relationships

Voice Identity

Convergence

Performance Topology
```

over:

```text
Implementation Detail
```

Diagrams use the five-voice palette; a voice keeps its colour wherever it appears.

---

# Theme Invariants

The website must never imply:

```text
One Voice

One Perspective

Uniformity Disguised As Coherence

Unbiased Output Without Governance
```

The visual language should reinforce:

```text
Distinct Strengths

Shared Performance

Convergence Without Erasure

Governed Coherence

Inspectability
```

"Different strengths. Shared performance." is a design constraint, not a slogan: any composition that renders the voices as indistinguishable violates the brand.

---

# Asset Register

Held in this folder (`design-concerns/`):

```text
chorais-design-sheet.png   - Brand design sheet of record

chorais-logo.png           - Logo of record
```

Held in `design-concerns/additional-assets/` (and published to `website/chorais/assets/`):

```text
chorais-control-plane.jpg  - The Control Plane

chorais-in-concert.jpg     - In Concert

chorais-stage.jpg          - The Stage

cognition-performer.jpg    - The Cognition Performer

presences.jpg              - Presences
```

All five are 1536x1024 stage-format works intended as section backdrops and narrative illustrations. See Additional Brand Imagery below for their semantic roles.

Published website assets (header, hero, favicon, app icons) are cut from these by the website project and placed in:

```text
website/chorais/assets/
```

mirroring the `website/lattice/assets/` convention. The generator copies published assets into the generated tree at build time.

Logo variations of record (per the design sheet): Full Colour (dark), Light Background, Mono Dark, Mono Light.

---

# Additional Brand Imagery

The five additional works extend the visual metaphor into named scenes. Each carries thematic language that page copy may reuse.

## The Control Plane

`chorais-control-plane.jpg`

Represents:

```text
Governance

Programme Records

The Conductor's View
```

Language it carries:

```text
The performance is directed and inspected from the control plane.
Nothing on stage is unseen from here.
```

Usage: governance, programme records, authority and audit material.

---

## In Concert

`chorais-in-concert.jpg`

Represents:

```text
Choruses Performing Together

Coherence In Motion

The Full Ensemble
```

Language it carries:

```text
Different strengths. Shared performance.
Voices do not blend into sameness; they hold their line
and still arrive together.
```

Usage: choruses, orchestration, ensemble execution, the homepage hero.

---

## The Stage

`chorais-stage.jpg`

Represents:

```text
Scena

The Host

The Space Where Performance Happens
```

Language it carries:

```text
Every performance needs a stage.
The stage is prepared, bounded and lit before the voices arrive.
```

Usage: scena, hosts, containers, runtime substrate material.

---

## The Cognition Performer

`cognition-performer.jpg`

Represents:

```text
The Cognition Engine

Personas As Performers
```

Language it carries:

```text
A performer is not the performance.
Each performer brings a distinct strength to the ensemble.
```

Usage: cognition engine, personas, provider and model material.

---

## Presences

`presences.jpg`

Represents:

```text
Personas Materialising

Presence Within Performance
```

Language it carries:

```text
A presence is felt before it is named.
Presences take the stage with intent, memory and constraint.
```

Usage: persona materialisation, memory, working state, audience-facing narrative pages.

---

## Imagery Discipline

All five works follow the same rules as every other visual element:

```text
Stage Black ground

One leading voice per composition

No literal musical illustration beyond the note-mark

No metaphor mixing with Lattice's fabric imagery
```

They are narrative and backdrop assets. They never replace diagrams as the carrier of technical meaning.

---

# Relationship To Lattice

```text
One Site Family

Shared layout skeleton, typography and evidence-aware components.

Two Brands

Lattice: the cognitive fabric, Void Navy, structural coolness.
Chorais: the performance, Stage Black, converging warmth.

No Metaphor Mixing

A Chorais page does not borrow Lattice's fabric imagery; a Lattice
page does not borrow Chorais's strands. Cross-links between sections
are permitted and encouraged where concepts genuinely connect.
```

---

# Success Criterion

A first-time visitor should leave with the impression:

```text
Chorais helps independent voices
- knowledge, perspective, values,
constraints and experience -
perform together coherently,
and lets me inspect how.
```

not:

```text
Chorais runs my prompts.
```

---

# Final Principle

Chorais is not a system for generating text.

Chorais is a system for conducting performances by means of choruses.

The website should make the performance visible: distinct voices, honest composition, coherent output.
