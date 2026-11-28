---
name: docs-generate
description: Generate website documentation from the semantic content graph
---
# DOCS-GENERATE-SKILL-01
# Documentation Generation Skill

## Skill Name

docs-generate

## Status

Canonical

## Purpose

Generate website documentation from the semantic content graph.

This skill transforms:

```text
Understanding
```

into:

```text
Documentation

Website Content

Navigation

Audience Experiences
```

without changing meaning.

---

# Principle

The graph is authoritative.

The website is a projection.

This skill creates:

```text
Representations
```

not:

```text
Interpretations
```

---

# Responsibilities

The skill shall:

```text
Generate

Render

Organise

Project
```

content.

The skill shall not:

```text
Discover

Redefine

Reinterpret

Invent
```

content.

---

# Inputs

Required:

```text
<project>/design-concerns/generated/
```

Outputs from:

```text
docs-discover

docs-graph
```

---

# Required Inputs

```text
content-graph.json

navigation-model.json

concept-map.json

pattern-map.json

journey-map.json

audience-map.json
```

---

# Required Contract Reading

Read:

```text
docs-shared/contracts/

    website-contract.md

    generation-contract.md
```

and principles:

```text
documentation-truthfulness.md

content-first.md

projection-not-authority.md

documentation-is-a-graph.md

concept-stability.md
```

---

# Output Location

All generated content must be written beneath:

```text
website/<project>/generated/
```

and nowhere else.

---

# Protected Areas

The generator must never modify:

```text
website/<project>/custom/
```

or any human-owned content.

---

# Generation Pipeline

```text
Graph
        ↓

Concept Pages
        ↓

Pattern Pages
        ↓

Journey Pages
        ↓

Story Pages
        ↓

Reference Pages
        ↓

Navigation
```

---

# Phase 1
# Concept Page Generation

Generate:

```text
concepts/
```

from:

```text
content-graph.json
```

---

# Concept Page Goals

Explain:

```text
Meaning

Relationships

Examples

Context
```

---

# Required Sections

```text
Definition

Why It Matters

Examples

Related Concepts

Related Patterns

Related Journeys

Diagram

Learn More
```

---

# Concept Rule

Concept pages must originate from:

```text
Graph Definitions
```

not source code.

---

# Phase 2
# Pattern Page Generation

Generate:

```text
patterns/
```

---

# Pattern Goals

Explain:

```text
Recurring Structures

Visual Shapes

Indicators

Examples
```

---

# Required Sections

```text
Description

Topology

Indicators

Examples

Related Concepts

Related Patterns
```

---

# Phase 3
# Journey Generation

Generate:

```text
journeys/
```

---

# Journey Goals

Create audience-oriented paths.

---

# Required Sections

```text
Goal

Problem

Discovery

Adoption

Expansion

Outcome
```

---

# Journey Rule

Journeys should feel:

```text
Narrative
```

rather than:

```text
Reference Documentation
```

---

# Phase 4
# Story Generation

Generate:

```text
stories/
```

---

# Story Goals

Demonstrate concepts through narrative.

---

# Required Sections

```text
Scenario

Conflict

Understanding Evolution

Outcome

Lessons
```

---

# Story Rule

Stories must illustrate:

```text
Concepts
```

not:

```text
Features
```

---

# Phase 5
# Reference Generation

Generate:

```text
reference/
```

---

# Inputs

```text
discovered-reference-surfaces.json
```

plus graph mappings.

---

# Required Sections

```text
Purpose

Examples

Permissions

Related Concepts

Related Documentation
```

---

# Reference Rule

Reference documentation must link back into:

```text
Concepts

Patterns

Journeys
```

---

# Phase 6
# Navigation Generation

Generate:

```text
navigation/
```

using:

```text
navigation-model.json
```

---

# Navigation Order

Navigation should prioritise:

```text
Audience
        ↓

Concept
        ↓

Journey
        ↓

Story
        ↓

Reference
```

---

# Phase 7
# Index Generation

Generate:

```text
Landing Pages

Index Pages

Cross References
```

---

# Landing Page Rule

Landing pages should answer:

```text
Why does this matter?
```

before:

```text
How does it work?
```

---

# Visual Language

The generator must respect:

```text
<project>-theme.md
```

---

# Theme Usage

The generator may use:

```text
Colour Palette

Typography

Visual Metaphors

Audience Structure
```

from the theme document.

---

# Theme Rule

Generators may not invent themes.

Theme must originate from:

```text
design-concerns/
```

---

# Required Metadata

Every generated page must contain:

```yaml
title:
generated:
generator:
source_revision:
graph_revision:
category:
audience:
```

---

# Unknown State Handling

When the graph contains:

```text
Unknown

Unresolved

Disputed
```

states:

The website should represent these explicitly.

Never convert them into:

```text
Definitive Claims.
```

---

# Diagram Generation

Generate placeholder references for:

```text
Concept Diagrams

Journey Diagrams

Topology Diagrams
```

when diagrams do not yet exist.

Do not fabricate diagrams.

---

# Validation During Generation

Reject generation if:

```text
Missing Graph

Missing Concepts

Invalid Relationships

Missing Theme
```

exist.

---

# Regeneration Behaviour

Before generation:

```text
generated/
```

may be deleted.

The skill must be capable of rebuilding:

```text
generated/
```

completely from source artifacts.

---

# Outputs

Required:

```text
website/<project>/generated/

    concepts/
    patterns/
    journeys/
    stories/
    reference/
    navigation/

    generation-manifest.json
```

---

# Manifest

The skill must emit:

```json
{
  "project": "",
  "generated_by": "docs-generate",
  "generated_at": "",
  "graph_revision": "",
  "page_count": 0
}
```

---

# Behaviour Rules

The skill may:

```text
Generate Pages

Generate Links

Generate Navigation

Generate Audience Views
```

---

# The Skill Must Not

```text
Invent Concepts

Invent Features

Invent Stories

Modify Source Material

Modify Custom Content
```

---

# Success Criteria

Generation succeeds when:

```text
Every Graph Node
```

is represented by:

```text
A Page

A Relationship View

Or A Navigation Entry
```

and all generated content is traceable back to:

```text
Graph Nodes
```

and:

```text
Source Artifacts
```

---

# Final Principle

The purpose of docs-generate is not to write documentation.

The purpose of docs-generate is to create navigable views over a connected body of understanding.

The website is therefore a projection of the graph.

The graph remains the source of truth.