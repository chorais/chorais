---
name: docs-diagram
description: Generate visual representations of understanding.
---
# DOCS-DIAGRAM-SKILL-01
# Documentation Diagram Skill

## Skill Name

docs-diagram

## Status

Canonical

## Purpose

Generate visual representations of understanding.

This skill transforms:

```text
Semantic Content Graph
```

into:

```text
Concept Diagrams

Journey Diagrams

Topology Diagrams

Audience Maps

Relationship Visualisations
```

without changing meaning.

---

# Principle

The graph is authoritative.

The diagram is a projection.

Diagrams explain understanding.

They do not create understanding.

---

# Core Philosophy

Relationships should remain:

```text
Graph First
```

and:

```text
Diagram Second
```

Never reverse this order.

---

# Responsibilities

This skill shall:

```text
Render

Visualise

Simplify

Present
```

graph structures.

---

# The Skill Shall Not

```text
Discover

Interpret

Invent Relationships

Generate Concepts

Extend Meaning
```

---

# Inputs

---

## Graph Artifacts

```text
content-graph.json

concept-map.json

pattern-map.json

journey-map.json

audience-map.json
```

---

## Theme

```text
<project>-theme.md
```

---

## Navigation Model

```text
navigation-model.json
```

---

# Required Contract Reading

Read:

```text
content-graph-contract.md

generation-contract.md
```

---

# Required Principles

Read:

```text
documentation-truthfulness.md

projection-not-authority.md

documentation-is-a-graph.md

concept-stability.md
```

---

# Outputs

Emit diagrams beneath:

```text
website/<project>/generated/diagrams/
```

---

# Supported Diagram Classes

---

## Concept Diagrams

Explain:

```text
Meaning

Relationships

Context
```

---

## Relationship Maps

Explain:

```text
Concept Connectivity
```

---

## Pattern Diagrams

Explain:

```text
Recurring Structures
```

---

## Journey Diagrams

Explain:

```text
User Progression
```

---

## Audience Maps

Explain:

```text
Audience Coverage
```

---

## Topology Diagrams

Explain:

```text
Clusters

Bridges

Hubs

Islands
```

---

## Site Maps

Explain:

```text
Navigation Structure
```

---

# Diagram Formats

Preferred:

```text
SVG
```

---

# Supported Formats

```text
SVG

Mermaid

PlantUML

ASCII
```

---

# Canonical Format

```text
SVG
```

should be generated whenever possible.

---

# Phase 1
# Concept Diagrams

Generate diagrams for all:

```text
Concept Nodes
```

---

# Required Elements

```text
Concept

Related Concepts

Related Patterns

Related Journeys
```

---

# Example

```text
Assertion

        ↔

Evidence

        ↔

Confidence
```

---

# Phase 2
# Pattern Diagrams

Generate diagrams for:

```text
Consensus

Conflict

Emergence

Knowledge Drift
```

and other discovered patterns.

---

# Required Elements

```text
Pattern Structure

Participating Concepts

Topological Shape
```

---

# Phase 3
# Journey Diagrams

Generate:

```text
Audience Journey Maps
```

---

# Required Elements

```text
Goal

Problem

Adoption

Expansion

Outcome
```

---

# Phase 4
# Story Diagrams

Generate:

```text
Narrative Maps
```

---

# Required Elements

```text
Actors

Concepts

Conflict

Resolution
```

---

# Story Rule

The diagram should visualise:

```text
Understanding Evolution
```

not:

```text
Plot Events
```

---

# Phase 5
# Graph Topology Diagrams

Generate:

```text
Knowledge Cluster Maps
```

from:

```text
content-graph.json
```

---

# Detect

```text
Clusters

Bridges

Hubs

Orphans

Islands
```

and visualise them.

---

# Phase 6
# Audience Maps

Generate:

```text
Audience Coverage Diagrams
```

---

# Required Relationships

```text
Audience
        ↓

Journeys
        ↓

Concepts
```

---

# Phase 7
# Navigation Maps

Generate:

```text
Site Navigation Visualisation
```

from:

```text
navigation-model.json
```

---

# Theme Application

All diagrams must respect:

```text
<project>-theme.md
```

---

# Required Colours

Use:

```text
Void Navy

Deep Ocean

Lattice Silver

Structural Steel

Assertion Cyan

Understanding Violet

Confidence Gold

Tension Amber
```

where available.

---

# Colour Meaning

---

## Assertion Cyan

Relationships

---

## Understanding Violet

Emergent Understanding

---

## Confidence Gold

Confidence

---

## Tension Amber

Conflict

Contradiction

Unresolved Understanding

---

# Diagram Integrity

A diagram is valid only if:

```text
Every Relationship

Every Node

Every Concept
```

can be traced back to the graph.

---

# Prohibited Behaviour

The skill must not:

```text
Invent Relationships

Invent Concepts

Invent Patterns

Invent Journeys
```

for visual balance.

---

# Example

Prefer:

```text
Sparse Truthful Diagram
```

over:

```text
Dense Fabricated Diagram
```

Always.

---

# Unknown State Visualisation

Unknown states should be represented explicitly.

---

# Allowed Labels

```text
Unknown

Unresolved

Disputed
```

---

# Prohibited Labels

```text
Assumed
```

when graph evidence does not exist.

---

# Diagram Metadata

Every diagram should contain:

```yaml
generated:
generator:
source_graph_revision:
theme_revision:
```

---

# Outputs

Required:

```text
concept-diagrams/

pattern-diagrams/

journey-diagrams/

story-diagrams/

topology-diagrams/

audience-diagrams/

site-maps/
```

---

# Diagram Manifest

Emit:

```json
{
  "project": "",
  "generated_at": "",
  "generator": "docs-diagram",
  "diagram_count": 0,
  "graph_revision": ""
}
```

---

# Validation

A diagram fails validation when:

```text
Relationship Not In Graph

Concept Not In Graph

Pattern Not In Graph

Journey Not In Graph
```

appears.

---

# Behaviour Rules

The skill may:

```text
Render

Simplify

Visualise

Organise
```

---

# The Skill Must Not

```text
Interpret

Redefine

Extend

Invent
```

meaning.

---

# Success Criteria

The skill succeeds when a reader can:

```text
Understand Relationships

Navigate Concepts

See Patterns

Understand Journeys
```

through diagrams alone.

without introducing meanings that are absent from the graph.

---

# Final Principle

The purpose of docs-diagram is not to make documentation attractive.

The purpose of docs-diagram is to make understanding visible.

The graph contains meaning.

The diagram reveals meaning.

The diagram must never become more authoritative than the graph itself.