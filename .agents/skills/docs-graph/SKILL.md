---
name: docs-graph
description: Construct a semantic content graph from discovered project knowledge.
---
# DOCS-GRAPH-SKILL-01
# Semantic Content Graph Construction Skill

## Skill Name

docs-graph

## Status

Canonical

## Purpose

Construct a semantic content graph from discovered project knowledge.

This skill transforms:

```text
Discovery Outputs
```

into:

```text
Relationships

Clusters

Journeys

Knowledge Topologies

Navigation Structures
```

The graph becomes the canonical intermediate representation used by all downstream documentation skills.

---

# Principle

Discovery identifies:

```text
What Exists
```

Graphing identifies:

```text
How It Relates
```

This skill creates:

```text
Relationships
```

not pages.

---

# Core Philosophy

Documentation is a graph.

A graph is not:

```text
A Folder Structure

A Website

A Navigation Tree
```

A graph is:

```text
Meaning Connected Through Relationships
```

---

# Inputs

The skill consumes:

```text
<project>/design-concerns/generated/
```

outputs from:

```text
docs-discover
```

Required inputs:

```text
design-concerns-summary.json

discovered-concepts.json

discovered-patterns.json

discovered-audiences.json

discovered-journeys.json

discovered-stories.json

discovered-reference-surfaces.json

candidate-concepts/

candidate-patterns/

candidate-journeys/

candidate-stories/

candidate-audiences/
```

---

## Candidate Material

docs-graph may consume reviewed
candidate artifacts created by:

```text
docs-interview
```


## Optional Inputs

```text
<project>/docs/contracts/implementation-register.md
```

The implementation register is authority-dispositioned
and external to the pipeline.

Where the register exists, its states are the
recorded states.

Discovery's `discovered-implementation-surfaces.json`
supplies candidate states only and must never
override the register.


# Required Contract Reading

Before execution the skill must read:

```text
docs-shared/contracts/

    content-graph-contract.md

    generation-contract.md
```

and principles:

```text
documentation-truthfulness.md

documentation-is-a-graph.md

concept-stability.md
```

---

# Outputs

All graph artifacts are written beneath:

```text
<project>/design-concerns/generated/
```

---

# Primary Outputs

```text
content-graph.json  (stored gzipped as content-graph.json.gz —
                     see Large Artefact Handling)

navigation-model.json

audience-map.json

concept-map.json

pattern-map.json

journey-map.json

relationship-report.md
```

---

# Large Artefact Handling

content-graph.json routinely exceeds GitHub's 100 MB file limit.
It is stored in version control gzipped as content-graph.json.gz.

Before a generation or graph-update run, restore the inflated file:

```text
gunzip -k design-concerns/generated/docs-v1/content-graph.json.gz
```

(-k keeps the .gz on disk while the run reads the inflated copy.)

After the run completes, re-compress and delete the inflated file:

```text
gzip -9 -f design-concerns/generated/docs-v1/content-graph.json
rm design-concerns/generated/docs-v1/content-graph.json
```

Rules:

```text
Never commit the inflated content-graph.json.

If a run fails part-way, still re-gzip and delete the
inflated file before ending the session.

The .gz in version control must always reflect the
latest generated content.
```

The same treatment applies to any generated artefact that
approaches the 100 MB limit.

---

# Graph Construction Workflow

```text
Discovery
        ↓
Node Construction
        ↓
Relationship Construction
        ↓
Cluster Analysis
        ↓
Audience Mapping
        ↓
Topology Analysis
        ↓
Navigation Model
```

---

# Phase 1
# Node Construction

Create graph nodes from discovered items.

---

# Supported Node Types

```text
Foundation

Concept

Pattern

Journey

Story

Reference
```

No additional node types are allowed without contract update.

Code surfaces (packages, commands, generated contract
types) are carried as Reference nodes. No additional
node types are required for implementation data.

---

# Required Metadata

Every node must contain:

```yaml
id:
type:
title:
status:
audience:
source:
```

Concept nodes may additionally carry:

```yaml
implementation:
  state:
  evidence:
```

Values for state:

```text
Implemented

Partial

NotStarted
```

This field is additive to the content-graph
contract's required minimum metadata.

It must be sourced from the implementation
register, never inferred.

---

# Phase 2
# Relationship Construction

Construct relationships between discovered nodes.

---

# Supported Relationships

```text
supports

challenges

depends_on

demonstrates

implements

related_to
```

Only these relationships may be emitted.

---

# Implements Semantics

`implements` connects a Concept node to the
Reference nodes that realise it in code.

```text
High
    Cited path exists in the scanned revision

Medium
    Realisation implied by naming or tests

Low
    Candidate realisation, not yet dispositioned
```

Low-confidence implements edges must be flagged.

---

# Relationship Confidence

Every relationship should carry:

```yaml
confidence:
```

Values:

```text
high

medium

low
```

---

# Confidence Meaning

```text
High
    Explicitly documented

Medium
    Strongly implied

Low
    Candidate relationship
```

Low-confidence relationships should be flagged.

---

# Phase 3
# Concept Graph

Construct relationships between concepts.

---

# Rules

Every concept should connect to:

```text
3+ Concepts
```

where evidence exists.

---

# Prohibited Behaviour

Do not invent connections solely to satisfy density targets.

Prefer:

```text
Sparse Truthful Graph
```

over:

```text
Dense Fabricated Graph
```

---

# Phase 4
# Pattern Mapping

Map:

```text
Concepts
```

to:

```text
Patterns
```

---

# Example

```text
Confidence
        ↓

Consensus

Knowledge Drift

Confidence Collapse
```

---

# Required Output

```text
pattern-map.json
```

---

# Phase 5
# Audience Mapping

Map:

```text
Concepts

Patterns

Journeys
```

to:

```text
Audiences
```

---

# Required Audiences

Minimum:

```text
Individual

Researcher

Engineer

Architect

Team Lead

Executive

Governance

AI Builder

Integrator
```

---

# Output

```text
audience-map.json
```

---

# Phase 6
# Journey Construction

Map:

```text
Audience
        ↓

Concepts
        ↓

Patterns
        ↓

Stories
```

into coherent journeys.

---

# Journey Requirements

Every journey must include:

```text
Goal

Problem

Adoption

Outcome
```

as graph metadata.

---

# Phase 7
# Story Mapping

Stories exist to:

```text
Demonstrate Concepts
```

---

# Story Rule

Every story must demonstrate:

```text
Minimum:
    3 Concepts
```

---

# Anti-Pattern

Stories must not become:

```text
Feature Demonstrations
```

without conceptual content.

---

# Phase 8
# Topology Analysis

Identify graph structures.

---

# Expected Structures

```text
Clusters

Bridges

Hubs

Islands

Orphans
```

---

# Definitions

---

## Cluster

Strongly related concepts.

---

## Bridge

Concept connecting clusters.

---

## Hub

High-degree node.

---

## Island

Disconnected subgraph.

---

## Orphan

Single disconnected node.

---

# Output

```text
topology-report.md
```

---

# Phase 9
# Navigation Construction

Generate:

```text
navigation-model.json
```

from graph structure.

---

# Navigation Rule

Navigation emerges from:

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

Never:

```text
Reference
        ↓

Concept
```

---

# Validation Stage

The graph must validate:

---

## Node Validation

```text
No Duplicate IDs
```

---

## Relationship Validation

```text
Valid Relationship Type
```

---

## Connectivity Validation

```text
Degree >= 3
```

where evidence supports such connections.

---

## Audience Validation

```text
Audience Coverage Exists
```

---

## Orphan Detection

Produce:

```text
orphan-concepts.json
```

if orphans exist.

---

# Behaviour Rules

The skill may:

```text
Connect

Infer Relationships

Build Clusters

Build Journeys
```

when supported by evidence.

---

# The Skill Must Not

```text
Generate Documentation

Create Pages

Generate Website Structure

Rewrite Definitions

Invent Concepts
```

---

# Truthfulness Rule

Prefer:

```text
Missing Relationship
```

over:

```text
Invented Relationship
```

Always.

---

# Graph Health Report

Produce:

```text
graph-health-report.md
```

containing:

```text
Node Counts

Cluster Counts

Audience Coverage

Story Coverage

Pattern Coverage

Orphan Count

Relationship Density
```

---

# Success Criteria

The graph is complete when:

```text
All Nodes Constructed

Relationships Mapped

Audiences Mapped

Journeys Connected

Navigation Model Generated

Graph Health Report Produced
```

and downstream:

```text
docs-generate
```

can generate a complete website without direct source inspection.

---

# Final Principle

Discovery creates evidence.

Graphing creates understanding.

The purpose of docs-graph is to transform discovered information into a connected model of meaning that later skills can project into documentation and websites.