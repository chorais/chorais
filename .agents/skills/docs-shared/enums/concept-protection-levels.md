# CONCEPT-PROTECTION-LEVELS-01
# Concept Protection Levels

## Status

Canonical

## Purpose

Defines the stability expectations for concepts within the documentation ecosystem.

Protection levels control:

```text
Concept Evolution

Semantic Drift Detection

Validation Behaviour

Audit Behaviour

Documentation Governance
```

Different concepts require different levels of stability.

Not all concepts should evolve at the same rate.

---

# Protection Levels

The following protection levels are valid:

```text
protected

canonical

normal

experimental
```

No additional levels are permitted without contract update.

---

# Protected

## Purpose

Core conceptual foundations.

These concepts define the semantic framework of a project.

---

## Examples

For Lattice:

```text
Assertion

Evidence

Confidence

Perspective

Lens

Relationship

Understanding

Engram

Topology

Tension
```

---

## Evolution Rules

Protected concepts:

```text
Must Not Be Redefined

Must Not Be Reinterpreted

Must Not Drift
```

without explicit lexicon update.

---

## Generator Behaviour

Generators may:

```text
Add Examples

Add Stories

Add Relationships

Improve Explanations
```

Generators must not:

```text
Modify Definition

Expand Scope

Alter Meaning
```

---

## Validation Level

```text
CRITICAL
```

---

## Audit Level

Highest.

---

# Canonical

## Purpose

Stable concepts important to project understanding.

These concepts represent established understanding but may still legitimately evolve.

---

## Examples

```text
Knowledge Cluster

Narrative

Consensus

Knowledge Drift

Organisational Memory
```

---

## Evolution Rules

Meaning should remain broadly stable.

Changes should be intentional and reviewable.

---

## Generator Behaviour

Generators may:

```text
Expand Explanations

Improve Structure

Propose Additional Relationships
```

Generators should not:

```text
Fundamentally Change Meaning
```

without review.

---

## Validation Level

```text
HIGH
```

---

# Normal

## Purpose

Regular concepts.

Most project-specific concepts belong here.

---

## Examples

```text
Plugin Catalogue

Execution Surface

Observation Stream

Runtime Registry
```

---

## Evolution Rules

May evolve naturally as understanding evolves.

---

## Generator Behaviour

Generators may:

```text
Expand

Refine

Reorganise

Clarify
```

provided truthfulness is preserved.

---

## Validation Level

```text
MEDIUM
```

---

# Experimental

## Purpose

Emerging concepts.

Candidate concepts.

Research concepts.

Unsettled concepts.

---

## Examples

```text
Proposed Capabilities

Emerging Patterns

Future Vocabulary

Research Areas
```

---

## Evolution Rules

Rapid evolution expected.

Meaning may legitimately change.

Definitions may be revised.

Concepts may be retired.

---

## Generator Behaviour

Generators may:

```text
Refine

Expand

Split

Merge

Retire
```

provided provenance is maintained.

---

## Validation Level

```text
INFO
```

unless truthfulness violations exist.

---

# Protection Hierarchy

Concepts become more stable moving upward:

```text
experimental
        ↓

normal
        ↓

canonical
        ↓

protected
```

Promotion should occur only when understanding stabilises.

---

# Promotion Rules

---

## Experimental → Normal

When:

```text
Meaning Stabilises

Real Examples Exist

Usage Becomes Consistent
```

---

## Normal → Canonical

When:

```text
Concept Becomes Foundational

Appears Across Multiple Areas

Supports Multiple Journeys
```

---

## Canonical → Protected

When:

```text
Concept Defines The Semantic Framework

Documentation Depends Upon It

Semantic Drift Becomes Dangerous
```

---

# Demotion Rules

Demotion is permitted when:

```text
Understanding Changes

Concept Is Retired

Concept Proves Too Broad

Concept Fragments
```

---

# Audit Expectations

---

## Protected

Audit every release.

---

## Canonical

Audit regularly.

---

## Normal

Audit opportunistically.

---

## Experimental

Audit when promoted.

---

# Documentation Display Guidance

Protection level may be surfaced to documentation consumers.

For example:

```yaml
protection: protected
```

---

# Concept Classification Requirements

Every concept should declare:

```yaml
protection:
```

using one of:

```text
protected

canonical

normal

experimental
```

---

# Lattice Initial Classification

## Protected

```text
Assertion

Evidence

Confidence

Perspective

Lens

Relationship

Understanding

Engram

Topology

Tension
```

---

## Canonical

```text
Narrative

Knowledge Cluster

Consensus

Conflict

Knowledge Drift

Emergence
```

---

## Normal

Project-specific and implementation-derived concepts.

---

## Experimental

New concepts not yet incorporated into the stable semantic model.

---

# Generator Rule

When uncertainty exists:

```text
Preserve Existing Protection Level
```

The generator must never automatically promote concepts.

Promotion requires explicit authority.

---

# Final Principle

The purpose of protection levels is not to prevent evolution.

The purpose of protection levels is to ensure that concepts evolve at a rate appropriate to their role in the understanding model.

Not all concepts are equal.

Some concepts describe the system.

Protected concepts define how the system thinks.