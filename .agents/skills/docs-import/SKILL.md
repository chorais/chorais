---
name: docs-import
description: Absorb an existing documentation corpus into the docs pipeline. Sits before docs-discover.
---

# DOCS-IMPORT-SKILL-01
# Documentation Import Skill

## Skill Name

docs-import

## Status

Canonical

## Purpose

Absorb an existing documentation corpus into the documentation pipeline.

This skill is the first stage of the pipeline:

```text
docs-import

docs-discover

docs-graph

docs-generate

docs-validate

docs-publish
```

It runs before discovery because many real projects already hold a
large corpus of documentation that predates the pipeline. Discovery
assumes a prepared project. Import prepares the project.

This skill:

```text

Inventories existing documentation surfaces

Classifies every item in the corpus

Bootstraps design-concerns/

Analyses the existing colour usage

Emits a visual theme sheet brief

Produces an absorption report
```

It does not generate documentation.

It does not generate websites.

It does not modify the corpus it inventories.

---

# Principle

Import precedes discovery.

A corpus that cannot be classified cannot be discovered.

The purpose of this skill is to establish:

```text
What documentation exists.

What each item is.

What may happen to each item.
```

not:

```text
What the project means.
```

Meaning belongs to docs-discover.

---

# Responsibilities

This skill shall:

```text

Read

Inventory

Classify

Interview (corpus structure only)

Bootstrap

Analyse

Brief

Report
```

and nothing more.

---

# Inputs

The skill consumes:

```text
<project>/
```

with emphasis on:

```text
Existing documentation surfaces

README and navigation files

Historical and archived material

Static styles and theme files

Any pre-existing documentation map
```

The skill may also read, for family alignment:

```text
website/fugue/assets/BRAND-PALETTE.md

<lattice-repo>/design-concerns/lattice-theme.md
```

These are reference material only. They are never modified.

---

# Write Scope

The skill may write only beneath:

```text
<project>/design-concerns/
```

The skill must never write to:

```text
docs/

codex/

website/

conversation-history/

src/

tests/

Any corpus location

Any source location
```

If a corpus item requires retirement, relocation or repair, the
skill records the recommendation in its report. It never performs
the action itself.

---

# Required Contract Reading

Before import begins the skill must read:

```text
docs-shared/contracts/

    design-concerns-contract.md

    website-contract.md

    website-areas-contract.md

    generation-contract.md

    content-graph-contract.md
```

and the principles:

```text
documentation-truthfulness.md

content-first.md

projection-not-authority.md

documentation-is-a-graph.md

concept-stability.md
```

These documents govern behaviour.

---

# Phase 1
# Documentation Map Acquisition

Import requires a documentation map before it can classify anything.

The documentation map is a single artefact:

```text
<project>/design-concerns/documentation-map.md
```

It records, per documentation surface:

```text

Path

What the surface is

What it is for

Who it is written for

Whether it is authoritative

Whether it is generated

Whether it is historical

Whether it may be published

Known duplication with other surfaces
```

---

# Acquisition Order

The map must be assembled in this order:

```text
1.
Existing Recorded Evidence

2.
User Interview
```

Never reverse this sequence.

## Source 1: Existing Recorded Evidence

First attempt to assemble the map from evidence already recorded in
the project, such as:

```text

Prior audit reports and manifests

README and navigation documents

Fugue governance records

A documentation map that already exists
```

If the recorded evidence is sufficient to describe every surface
with cited sources, no interview is required. The map records its
provenance as evidence-derived.

## Source 2: User Interview

If the recorded evidence cannot describe the corpus, the skill must
interview the user before classification begins.

The interview asks about the corpus, and only about the corpus:

```text

What documentation surfaces exist in this project?

What is each surface for?

Who is each surface written for?

Which surface is authoritative for each topic?

Which surfaces are generated rather than written?

Which surfaces are historical records?

Which surfaces must never be published?

Which surfaces duplicate one another?
```

---

# Interview Boundary

The interview covers corpus structure, provenance, ownership and
publication intent.

The interview must never ask about:

```text

Project concepts

Project patterns

Domain meaning

Stories or journeys
```

Concept discovery belongs to:

```text
docs-discover
```

Structured concept interviews belong to:

```text
docs-interview
```

---

# Interview Rules

```text

Ask only questions the recorded evidence could not answer

Record answers with their source

Prefer Unknown over a guess

Stop when the map can classify every surface
```

---

# Deliverable

Produce:

```text
documentation-map.md
```

The map must state its provenance:

```text
Evidence Derived

Interview Derived

Mixed
```

and cite the evidence or record the interview answers.

---

# Phase 2
# Corpus Inventory

Using the documentation map, inventory every documentation surface
in the project.

For each surface, enumerate:

```text

Path

Item count

Format

Last modified evidence

Duplication links
```

Inventory is read-only. Nothing is moved, renamed, edited or
deleted during this phase.

---

# Deliverable

Produce:

```text
corpus-inventory.json
```

---

# Phase 3
# Disposition Classification

Classify every corpus item into exactly one disposition:

```text
Authoritative Local

Port Candidate

Generated Snapshot

Retire Candidate

Historical

Code Adjacent

Unknown
```

## Disposition Meanings

### Authoritative Local

The item is a living source of truth on its own surface. It stays
where it is. The public portal may render it, but never copies it.

### Port Candidate

The item is suitable for the public portal as human-owned content
in `website/<project>/custom/`, with styling amendments only.
Import classifies; the portal build performs the port.

### Generated Snapshot

The item was produced by a tool from another source. It is a
projection, not a source.

### Retire Candidate

The item is byte-verified duplicated elsewhere, superseded, or
proven obsolete. Import only recommends retirement. Removal is an
authority act performed outside this skill.

### Historical

The item is a point-in-time record. Its content must never be
rewritten, even where it is now wrong. It is imported as-is or
retired to an archive location by a later phase.

### Code Adjacent

The item serves the developer on the machine, such as local
documentation server content. It is not part of the public corpus.
It is left untouched.

### Unknown

The item cannot be classified from the map and evidence. Unknown is
an acceptable, reportable outcome. Every Unknown item is listed in
the absorption report for the user to resolve.

---

# Classification Rules

```text

Every item receives exactly one disposition

Every classification cites the documentation map or evidence

Byte-verify before proposing any duplicate for retirement

Never rewrite point-in-time content

Never propose modification of Code Adjacent content
```

---

# Deliverable

Produce:

```text
corpus-dispositions.json
```

---

# Phase 4
# Design Concerns Bootstrap

Discovery cannot run until `design-concerns/` exists. If it does not
exist, or is missing mandatory files, import bootstraps it.

Mandatory files, per the design concerns contract:

```text
documentation-invariants.md

semantic-docs-generation.md

content-graph-updates-spec.md

repository-layout-spec.md

<project>-theme.md
```

Every file must be grounded in:

```text

Corpus evidence

The documentation map

The family design language
```

A bootstrap file that cannot be grounded in evidence must state
what is missing rather than inventing content.

---

# Theme File Status

The theme file is created in one of two states:

```text
Provisional

Confirmed
```

Import always creates the theme file as:

```text
Provisional
```

Only the human confirmation gate in Phase 7 may change the status
to Confirmed. The skill must never invent a confirmation.

---

# Deliverable

Produce the five mandatory files beneath:

```text
<project>/design-concerns/
```

---

# Phase 5
# Palette Analysis

Inventory the colours actually present in the project's visual
surfaces:

```text

Static stylesheets

Editor extensions

Local documentation server themes

Diagram and image assets where inspectable
```

For each attested colour, record:

```text

Hex value

Where it was found (cited path)

What it appears to be used for
```

Then compare the attested palette against the proposed
family-aligned direction, and report:

```text

Attested colours

Proposed family colours

Colors to retain

Colors to re-token

Conflicts between attested and proposed
```

## Family Alignment Reference

The family palettes are recorded at:

```text
website/fugue/assets/BRAND-PALETTE.md
```

The family currently comprises:

```text
Lattice: navy, cyan, authority gold
         network, knowledge, structure

Chord:   burgundy, violet, sage
         interpretation, harmony, relationships

Fugue:   Midnight Navy, Slate Steel, Warm Ivory,
         Brass Gold, Petrol Blue
         recurrence, variation, composition, counterpoint
```

The project being imported should adopt a palette that is
distinguishable from the existing family members while remaining
part of the same family.

---

# Analysis Rules

```text

Cite a path for every attested colour

Never present a proposed colour as attested

Never modify a stylesheet in this phase

Record conflicts, do not resolve them silently
```

---

# Deliverable

Produce:

```text
<project>/design-concerns/palette-analysis.md
```

---

# Phase 6
# Theme Sheet Brief

Emit a brief that allows an external image generation model to
produce a visual theme sheet.

The brief is consumed outside this conversation. It must therefore
be self-contained: anyone reading it, or any model receiving it,
must be able to produce the sheet without further context.

The brief must include:

```text

Project name and one-line identity statement

Central visual metaphor

Core palette with hex values, names and meanings

Extended palette where proposed

Usage rules per colour

Typography direction

Imagery guidance (preferred and avoided)

Diagrams showing how colours combine

The design rule for the project, where one exists
```

The brief must clearly state that the sheet is for visual
comparison and iteration, and that the user will amend it
externally before confirmation.

---

# Brief Rules

```text

Write the brief for a reader with no access to this project

Propose, never assert: the sheet is a candidate

Include a "what this theme is not" list, following the
lattice theme template

Place hex values in css code spans
```

---

# Deliverable

Produce:

```text
<project>/design-concerns/candidates/<project>-theme-sheet-brief.md
```

---

# Phase 7
# Human Confirmation Gate

The theme remains provisional until the user confirms it.

The expected loop:

```text
1.
Import emits the theme sheet brief

2.
The user generates a visual theme sheet externally

3.
The user iterates until the sheet is right

4.
The confirmed sheet returns as an asset beneath:

    <project>/design-concerns/additional-assets/

5.
Import finalises the theme file:

    Status changes Provisional to Confirmed

    The theme records the sheet as its visual reference
```

If the confirmed sheet contradicts the provisional theme file, the
theme file is amended to match the sheet. The sheet wins. It is
the confirmed visual record.

Import may never:

```text

Mark a theme Confirmed without the returned sheet
or explicit user confirmation

Treat silence as confirmation

Finalise the theme file inside the same pass that
created it as Provisional, unless the user has
explicitly confirmed in that pass
```

---

# Deliverable

On confirmation:

```text
<project>-theme.md with Status: Confirmed
```

Until then:

```text
<project>-theme.md remains Status: Provisional
```

---

# Phase 8
# Absorption Report

Produce the closing report. It is the handoff artefact to
docs-discover.

The report summarises:

```text

Documentation map provenance

Corpus inventory totals

Disposition counts per class

Every Unknown item, listed for user resolution

Every Retire Candidate, with byte-verification evidence

Palette analysis summary

Theme status

Design concerns bootstrap state
```

and recommends:

```text

Suitable next skill

Blocked activities

Items requiring user decisions
```

---

# Deliverable

Produce:

```text
<project>/design-concerns/absorption-report.md
```

---

# Output Locations

All import outputs are written beneath:

```text
<project>/design-concerns/
```

Suggested layout:

```text
<project>/design-concerns/

    documentation-map.md

    documentation-invariants.md

    semantic-docs-generation.md

    content-graph-updates-spec.md

    repository-layout-spec.md

    <project>-theme.md

    palette-analysis.md

    absorption-report.md

    candidates/

        <project>-theme-sheet-brief.md

    additional-assets/

        (confirmed design sheet, placed by the user)

    generated/

        corpus-inventory.json

        corpus-dispositions.json
```

---

# Behaviour Rules

The skill may:

```text

Read the entire project

Interview the user about corpus structure

Bootstrap design-concerns/

Analyse palettes with citations

Emit briefs and reports
```

The skill must not:

```text

Modify corpus content

Delete any file

Rewrite point-in-time records

Port content to the website

Generate documentation

Create concepts, patterns, journeys or stories

Ask about domain meaning

Modify stylesheets

Mark a theme Confirmed without human confirmation
```

Porting content to `website/<project>/custom/` belongs to the
portal build. Retiring content belongs to an authority act outside
this skill. Concept discovery belongs to docs-discover.

---

# Truthfulness Rule

Import should report:

```text
Found

Not Found

Unknown
```

It must never report:

```text
Assumed
```

An item classified Unknown is a valid outcome. An item classified
on assumption is a defect.

---

# Output Quality Gates

Import is complete only when:

```text

Documentation Map Produced

Every Corpus Surface Inventoried

Every Item Classified Or Recorded Unknown

All Five Mandatory Design Concern Files Exist

Palette Analysis Cites Only Attested Paths

Theme Sheet Brief Emitted

Theme Status Recorded As Provisional Or Confirmed

Absorption Report Produced
```

---

# Success Criteria

The next skill:

```text
docs-discover
```

should be able to run without stopping, because the design concerns
contract is satisfied, and should be able to understand the shape
and provenance of the corpus using only the import outputs.

If docs-discover must re-inventory the corpus to know what things
are, import is incomplete.

---

# Import Completion Principle

Import completion does not imply:

```text
Discovery Readiness

Graph Readiness

Publication Readiness
```

Import may successfully complete while the corpus contains:

```text
Unknown items

Retire Candidates awaiting authority acts

Thin or contradictory documentation
```

This is expected behaviour.

The purpose of import is to make the corpus legible.

Not to make it complete.

---

# Final Principle

The purpose of docs-import is not to understand the project.

The purpose of docs-import is to establish what documentation
already exists, what it is, and what may happen to it, so that
discovery begins from a classified corpus instead of an unsorted
room.

Import creates order.

It does not create understanding.
