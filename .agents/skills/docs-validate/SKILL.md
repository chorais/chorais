---
name: docs-validate
description: Validate the integrity, truthfulness, completeness and connectivity of generated documentation.
---
# DOCS-VALIDATE-SKILL-01
# Documentation Validation Skill

## Skill Name

docs-validate

## Status

Canonical

## Purpose

Validate the integrity, truthfulness, completeness and connectivity of generated documentation.

This skill verifies that generated artifacts remain consistent with:

```text
Documentation Contracts

Documentation Principles

Content Graph

Design Concerns

Source Understanding
```

This skill acts as the quality gate for the documentation ecosystem.

---

# Principle

Documentation generation creates content.

Validation protects understanding.

---

# Core Philosophy

The purpose of validation is not:

```text
Formatting Quality
```

The purpose of validation is:

```text
Semantic Integrity
```

---

# Inputs

The skill consumes:

---

## Source

```text
<project>/design-concerns/
```

---

## Graph

```text
<project>/design-concerns/generated/
```

---

## Website

```text
website/<project>/generated/
```

---

# Required Inputs

```text
documentation-invariants.md

semantic-docs-generation.md

content-graph-updates-spec.md

repository-layout-spec.md

content-graph.json

navigation-model.json

generation-manifest.json
```

---

# Required Contract Reading

Read:

```text
design-concerns-contract.md

content-graph-contract.md

website-contract.md

website-areas-contract.md

generation-contract.md
```

---

# Required Principles

Read:

```text
documentation-truthfulness.md

content-first.md

projection-not-authority.md

documentation-is-a-graph.md

concept-stability.md
```

---

# Validation Categories

Validation executes:

```text
Structural Validation

Graph Validation

Coverage Validation

Truthfulness Validation

Concept Validation

Website Validation
```

---

# Phase 1
# Structural Validation

Verify required artifacts exist.

---

# Required Inputs

```text
Design Concerns

Graph Artifacts

Generated Content

Manifest
```

---

# Required Outputs

Every expected directory exists:

```text
concepts/

patterns/

journeys/

stories/

reference/

navigation/
```

---

# Failure Level

```text
BLOCKING
```

---

# Phase 2
# Graph Validation

Validate graph integrity.

---

# Checks

## Node Validation

```text
No Duplicate IDs
```

---

## Relationship Validation

```text
Supported Relationship Type
```

only.

---

## Connectivity Validation

No disconnected nodes.

---

## Degree Validation

Required:

```text
Degree >= 3
```

where evidence supports such relationships.

---

## Circular Definition Validation

Detect:

```text
A defined by B

B defined by A
```

without independent meaning.

---

# Outputs

```text
graph-validation-report.md
```

---

# Phase 3
# Concept Validation

Validate protected concepts.

---

# Protected Concepts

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

# Checks

## Definition Drift

Detect incompatible definitions.

---

## Scope Drift

Detect expanding meanings.

---

## Vocabulary Drift

Detect competing terminology.

---

# Failure Level

```text
HIGH
```

---

# Phase 4
# Truthfulness Validation

Validate capability claims.

---

# Objective

Ensure generated documentation reflects:

```text
Current Understanding
```

not:

```text
Desired Future State
```

---

# Checks

Detect:

```text
Future Capability Presented As Current

Invented Features

Invented APIs

Invented Behaviour

Marketing Claims Without Evidence
```

---

# Approved Labels

Future content must be marked:

```text
Draft

Candidate

Experimental

Planned

Future Direction
```

---

# Failure Level

```text
CRITICAL
```

---

# Phase 5
# Audience Coverage Validation

Validate audience support.

---

# Required Audiences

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

# Checks

Every audience must have:

```text
Journey Coverage

Concept Coverage

Story Coverage
```

---

# Outputs

```text
audience-coverage-report.md
```

---

# Phase 6
# Journey Validation

Validate journeys.

---

# Every Journey Must Include

```text
Goal

Problem

Discovery

Adoption

Expansion

Outcome
```

---

# Every Journey Must Link

```text
5+ Concepts

3+ Patterns
```

---

# Failure Level

```text
MEDIUM
```

---

# Phase 7
# Story Validation

Validate stories.

---

# Every Story Must Include

```text
Conflict

Understanding Evolution

Outcome

Lessons
```

---

# Every Story Must Demonstrate

```text
Minimum:
    3 Concepts
```

---

# Stories Must Not Become

```text
Feature Walkthroughs
```

without conceptual content.

---

# Phase 8
# Reference Validation

Validate technical documentation.

---

# Every Reference Page Must Include

```text
Purpose

Examples

Permissions

Related Concepts
```

---

# Every Reference Page Must Link

back to:

```text
Concepts

Patterns

Journeys
```

---

# Failure Level

```text
MEDIUM
```

---

# Phase 9
# Website Validation

Validate projected site structure.

---

# Navigation Validation

Ensure:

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

ordering remains intact.

---

# Orphan Detection

Detect:

```text
Pages With No Inbound Links

Pages With No Outbound Links

Unreachable Pages
```

---

# Output

```text
website-validation-report.md
```

---

# Phase 10
# Unknown-State Validation

Validate truthful unknown handling.

---

# Checks

Unknown values should appear as:

```text
Unknown

Unresolved

Disputed
```

where appropriate.

---

# Detect

```text
Fabricated Completions

Assumed Answers

Placeholder Assertions
```

presented as facts.

---

# Failure Level

```text
CRITICAL
```

---

# Validation Outputs

All reports emitted beneath:

```text
<project>/design-concerns/generated/
```

---

# Required Outputs

```text
graph-validation-report.md

audience-coverage-report.md

website-validation-report.md

truthfulness-report.md

concept-stability-report.md

validation-summary.md
```

---

# Validation Manifest

Emit:

```json
{
  "project": "",
  "validated_at": "",
  "validator": "docs-validate",
  "warnings": 0,
  "errors": 0,
  "status": ""
}
```

---

# Severity Levels

## INFO

Observation only.

---

## WARNING

Improvement recommended.

---

## HIGH

Significant issue.

Requires review.

---

## CRITICAL

Generation should be considered invalid.

---

## BLOCKING

Publication prohibited.

---

# Publication Gate

Documentation may only proceed to:

```text
docs-publish
```

when:

```text
BLOCKING = 0

CRITICAL = 0
```

---

# Automatic Failure Conditions

Examples:

```text
Missing Design Concerns

Missing Graph

Broken Navigation

Invented Features

Protected Concept Drift

Missing Manifest
```

---

# Behaviour Rules

The skill may:

```text
Inspect

Validate

Measure

Report
```

---

# The Skill Must Not

```text
Modify Sources

Fix Documentation

Regenerate Content

Reinterpret Concepts
```

---

# Success Criterion

Validation succeeds when:

```text
The Website

The Graph

The Concepts

The Journeys

The Stories

The References
```

all remain consistent with:

```text
Contracts

Principles

Source Understanding
```

---

# Final Principle

The purpose of docs-validate is not to determine whether documentation exists.

The purpose of docs-validate is to determine whether the documentation continues to tell the truth.

Documentation quality is important.

Documentation truthfulness is mandatory.