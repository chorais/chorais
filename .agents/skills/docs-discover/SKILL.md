---
name: docs-discover
description: Discover documentation-relevant knowledge from a project.
---

# DOCS-DISCOVER-SKILL-01
# Documentation Discovery Skill

## Skill Name

docs-discover

## Status

Canonical

## Purpose

Discover documentation-relevant knowledge from a project.

This skill identifies:

```text
Concepts

Patterns

Journeys

Stories

References

Audiences

Themes
```

It does not generate documentation.

It does not generate websites.

It does not generate content graphs.

---

# Principle

Discovery precedes interpretation.

Interpretation precedes generation.

The purpose of this skill is to identify:

```text
What exists.
```

not:

```text
What should exist.
```

---

# Responsibilities

This skill shall:

```text
Read

Discover

Classify

Summarise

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
design-concerns/

docs/

src/

tests/

ADRs

Fugue artefacts
```

---

# Discovery Order

The discovery process must follow:

```text
1.
Documentation Invariants

2.
Theme

3.
Lexicon

4.
Audience Model

5.
Concepts

6.
Patterns

7.
Journeys

8.
Stories

9.
References

10.
Implementation Surfaces
```

Never reverse this sequence.

---

# Required Contract Reading

Before discovery begins the skill must read:

```text
docs-shared/contracts/

    design-concerns-contract.md

    content-graph-contract.md

    generation-contract.md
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
# Design Concerns Discovery

Read:

```text
<project>/design-concerns/
```

Mandatory files:

```text
documentation-invariants.md

semantic-docs-generation.md

content-graph-updates-spec.md

repository-layout-spec.md

<project>-theme.md
```

---

# Discovery Goals

Identify:

```text
Theme

Visual Language

Audience Groups

Documentation Philosophy

Generation Constraints
```

---

# Deliverable

Produce:

```text
design-concerns-summary.json
```

---

# Phase 2
# Concept Discovery

Search:

```text
docs/

architecture/

ADRs/

design-concerns/
```

for:

```text
Definitions

Vocabulary

Canonical Concepts
```

---

# Discovery Rules

A candidate concept should:

```text
Appear Multiple Times

Possess Meaning

Participate In Relationships
```

---

# Examples

Likely concepts:

```text
Assertion

Evidence

Confidence

Perspective
```

---

# Deliverable

Produce:

```text
discovered-concepts.json
```

---

# Phase 3
# Pattern Discovery

Search for:

```text
Repeated Structures

Repeated Behaviours

Repeated Relationships
```

---

# Examples

```text
Consensus

Conflict

Knowledge Drift

Emergence
```

---

# Deliverable

Produce:

```text
discovered-patterns.json
```

---

# Phase 4
# Audience Discovery

Search for:

```text
For Me

For Teams

For Organisations

Developer

Researcher

Operator

Executive
```

and similar classifications.

---

# Deliverable

Produce:

```text
discovered-audiences.json
```

---

# Phase 5
# Journey Discovery

Search for:

```text
Workflows

Adoption Paths

User Narratives

Example Usage
```

---

# Examples

```text
Research Journey

Architecture Journey

Knowledge Preservation Journey
```

---

# Deliverable

Produce:

```text
discovered-journeys.json
```

---

# Phase 6
# Story Discovery

Search for:

```text
Narratives

Case Studies

Examples

Scenarios
```

---

# Example

```text
Two Architects Disagree

Confidence Is Not Truth
```

---

# Deliverable

Produce:

```text
discovered-stories.json
```

---

# Phase 7
# Reference Discovery

Search:

```text
API

CLI

Configuration

Deployment

Build

Integration
```

materials.

---

# Deliverable

Produce:

```text
discovered-reference-surfaces.json
```


---

# Phase 8
# Implementation Surface Discovery

For projects with a realisable code surface, inventory:

```text
Source Packages

Command Entry Points

Test Surfaces

Generated Contract Types
```

Then, for each discovered concept, record candidate
implementation evidence:

```text
State (Implemented / Partial / NotStarted)

Cited Paths
```

---

# Evidence Rules

A candidate state must:

```text
Cite Paths That Exist In The Scanned Revision

Use Declaration-Level Evidence (Types, Functions,
Constants) For Concepts Whose Names Are Common Words

Never Substitute Prose Hits Or Test Names
For Realisation
```

---

# Candidate Rule

Discovery emits candidate states only.

States become recorded only through the project's
implementation register, dispositioned by authority.

Discovery must never present a candidate state
as recorded.

---

# Deliverable

Produce:

```text
discovered-implementation-surfaces.json
```


---

## Phase 9

## Interview Candidate Discovery

Identify:

```text
Missing Definitions

Missing Examples

Missing Stories

Missing Journeys

Missing Pattern Descriptions

Missing Audience Goals

Missing Relationships
```

that would benefit from structured subject matter expert interviews.

---

## Candidate Rules

Interview candidates should be generated only when:

```text
Evidence Exists

Meaning Appears Important

Discovery Cannot Complete The Item
```

Concepts whose candidate implementation state is
NotStarted or Partial, and whose definitions are
missing or thin, are natural interview candidates.

---

## Priority Order

Highest Priority:

```text
Protected Concepts
```

Examples:

```text
Topology

Tension

Belief

Signal
```

---

Next Priority:

```text
Canonical Concepts

Stories

Journeys
```

---

Lowest Priority:

```text
Presentation

Visual Design

Diagram Requests
```

---

## Deliverable

Produce:

```text
interview-candidates.json
```

---

# Discovery Outputs

All outputs should be written beneath:

```text
<project>/design-concerns/generated/
```

Large generated artefacts that exceed GitHub's 100 MB file limit
are stored gzipped under their .gz name and must never be committed
inflated. Before regenerating or committing generated output, read
the Large Artefact Handling rules in the docs-graph skill.

---

# Required Artifacts

```text
design-concerns-summary.json

discovered-concepts.json

discovered-patterns.json

discovered-audiences.json

discovered-journeys.json

discovered-stories.json

discovered-reference-surfaces.json

discovered-implementation-surfaces.json

interview-candidates.json

discovery-report.md

discovery-readiness-report.md
```

---

# Discovery Report

The report should summarise:

```text
Theme

Concept Count

Pattern Count

Audience Count

Journey Count

Story Count

Reference Surfaces

Implementation Surfaces
```

and identify:

```text
Potential Gaps

Potential Orphans

Missing Concepts
```

---

## Discovery Readiness Report

Discovery shall produce:

```text
discovery-readiness-report.md
```

This report is distinct from:

```text
discovery-report.md
```

The discovery report records:

```text
What Was Found
```

The readiness report evaluates:

```text
What Can Be Safely Used By
Downstream Skills
```

---

## Readiness Categories

The report shall assess:

```text
Lexicon Readiness

Pattern Readiness

Journey Readiness

Story Readiness

Interview Readiness

Reference Readiness

Implementation Readiness

Graph Readiness

Documentation Generation Readiness

Publication Readiness
```

---

## Allowed Ratings

```text
NONE

LOW

MEDIUM

HIGH

COMPLETE
```

---

## Lexicon Readiness

Evaluate:

```text
Definitions

Term Stability

Concept Coverage

Concept Protection Alignment
```

Questions:

```text
Can downstream skills
construct stable concept nodes?
```

---

## Pattern Readiness

Evaluate:

```text
Pattern Definitions

Pattern Topologies

Indicators

Examples
```

Questions:

```text
Can patterns be graphed
without invention?
```

---

## Journey Readiness

Evaluate:

```text
Audience Mapping

Discovery Stage

Adoption Stage

Expansion Stage

Outcome Stage
```

Questions:

```text
Can journeys be generated
without fabrication?
```

---

## Interview Readiness

Evaluate:

```text
Missing Definitions

Missing Narrative Coverage

Missing Journey Coverage

Missing Audience Knowledge
```

Questions:

```text
Can readiness be materially improved
through structured interviews?
```

---

## Story Readiness

Evaluate:

```text
Completed Narratives

Conflict

Resolution

Concept Demonstration
```

Questions:

```text
Do story candidates contain
sufficient narrative evidence?
```

---

## Reference Readiness

Evaluate:

```text
CLI

API

Configuration

Integration

Deployment
```

Questions:

```text
Can reference documentation
be generated accurately?
```

---

## Implementation Readiness

Evaluate:

```text
Implementation Register Existence

Surface Inventory Coverage

Concept Realisation Coverage

Candidate State Discipline
```

Questions:

```text
Can implementation state be carried
into the graph without invention?
```

---

## Graph Readiness

Evaluate:

```text
Concept Inventory

Relationship Evidence

Pattern Evidence

Audience Evidence
```

Questions:

```text
Can docs-graph construct
a meaningful content graph?
```

---

## Documentation Generation Readiness

Evaluate:

```text
Concept Coverage

Journey Coverage

Pattern Coverage

Story Coverage
```

Questions:

```text
Would docs-generate create
meaningful documentation
or mostly placeholders?
```

---

## Publication Readiness

Evaluate:

```text
Navigation

Audience Coverage

Reference Completeness

Story Density
```

Questions:

```text
Would publication provide
a useful user experience?
```

---

## Readiness Rule

The report must never:

```text
Promote

Complete

Invent
```

missing material.

Missing material must remain:

```text
Missing

Unknown

Unresolved
```

---

### Downstream Guidance

The report shall include:

```text
Recommended Next Activities

Blocked Activities

Suitable Next Skill

Interview Candidates

Interview Priority
```

based solely upon discovered evidence.

---

### Interview Recommendation Rule

When discovery identifies:

```text
Missing Definitions

Missing Stories

Missing Journeys

Missing Audience Knowledge
```

the preferred next skill should be:

```text
docs-interview
```

rather than:

```text
docs-graph
```

unless sufficient semantic coverage already exists.


---

# Behaviour Rules

The skill may:

```text
Discover

Classify

Summarise
```

The skill may:

```text
Detect Interview Candidates

Prioritise Interview Candidates
```

---

The skill must not:

```text
Ask Interview Questions

Conduct Interviews

Capture Subject Matter Responses

Generate Candidate Documentation
```

These responsibilities belong to:

```text
docs-interview
```

The skill must not:

```text
Generate Documentation

Create Concepts

Create Stories

Create Journeys

Rewrite Definitions

Modify Sources
```

---

# Truthfulness Rule

Discovery should report:

```text
Found

Not Found

Unknown
```

It must never report:

```text
Assumed
```

---

# Output Quality Gates

Discovery is complete only when:

```text
All Required Design Concerns Read

Concept Inventory Produced

Audience Inventory Produced

Reference Inventory Produced

Discovery Report Generated

Discovery Readiness Report Generated
```

---

# Success Criteria

The next skill:

```text
docs-graph
```

should be able to construct a semantic content graph using only the discovery outputs.

If docs-graph requires direct source inspection, discovery is incomplete.

---

## Discovery Completion Principle

Discovery completion does not imply:

```text
Graph Readiness

Website Readiness

Publication Readiness
```

Discovery may successfully complete while reporting:

```text
LOW

MEDIUM

UNKNOWN
```

readiness in downstream areas.

This is expected behaviour.

The purpose of discovery is to expose reality.

Not to manufacture readiness.

---

# Final Principle

The purpose of docs-discover is not to understand the project.

The purpose of docs-discover is to expose all of the information required for later skills to understand the project.

Discovery creates evidence.

It does not create understanding.