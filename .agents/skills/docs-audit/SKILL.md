---
name: docs-audit
description: Documentation Audit Skill
---
# DOCS-AUDIT-SKILL-01
# Documentation Audit Skill

## Skill Name

docs-audit

## Status

Canonical

## Purpose

Perform longitudinal analysis of the documentation ecosystem.

The purpose of this skill is to identify:

```text
Semantic Drift

Knowledge Gaps

Documentation Debt

Concept Fragmentation

Coverage Weaknesses

Evolution Risks
```

over time.

---

# Principle

Validation verifies a release.

Audit evaluates the health of the knowledge system.

---

# Core Philosophy

The documentation ecosystem is:

```text
Alive
```

and therefore capable of:

```text
Growth

Decay

Drift

Fragmentation
```

The purpose of this skill is to continuously detect these conditions.

---

# Responsibilities

This skill shall:

```text
Analyse

Compare

Measure

Review

Recommend
```

Documentation evolution.

---

# The Skill Shall Not

```text
Generate Documentation

Modify Content

Repair Content

Rewrite Definitions
```

---

# Inputs

---

## Design Concerns

```text
<project>/design-concerns/
```

---

## Graph Artifacts

```text
<project>/design-concerns/generated/
```

---

## Generated Documentation

```text
website/<project>/generated/
```

---

## Historical Publications

Previous publication manifests and reports.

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

content-first.md

projection-not-authority.md

documentation-is-a-graph.md

concept-stability.md
```

---

# Audit Scope

The audit evaluates:

```text
Concept Health

Graph Health

Audience Coverage

Story Coverage

Relationship Quality

Concept Drift

Reference Pressure

Documentation Debt
```

---

# Audit Domains

---

## Domain 1
# Concept Stability

Evaluate protected concepts.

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

Detect:

```text
Definition Drift

Scope Creep

Meaning Fragmentation

Competing Definitions
```

---

# Output

```text
concept-stability-audit.md
```

---

## Domain 2
# Graph Health

Evaluate the semantic graph.

---

# Checks

```text
Relationship Density

Cluster Formation

Graph Connectivity

Bridge Quality

Hub Stability
```

---

# Detect

```text
Orphans

Islands

Dead Ends
```

---

# Output

```text
graph-health-audit.md
```

---

## Domain 3
# Documentation Debt

Identify missing content.

---

# Examples

Concept exists but:

```text
No Story

No Pattern

No Journey

No Audience Coverage
```

---

# Output

```text
documentation-debt-report.md
```

---

## Domain 4
# Audience Coverage

Evaluate audience support.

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

Coverage depth.

Coverage consistency.

Coverage balance.

---

# Detect

```text
Neglected Audiences

Overrepresented Audiences
```

---

# Output

```text
audience-health-report.md
```

---

## Domain 5
# Story Coverage

Evaluate narrative quality.

---

# Checks

Every major concept should possess:

```text
Minimum:
    3 Stories
```

---

# Detect

```text
Concepts without stories

Stories without concepts

Duplicate stories
```

---

# Output

```text
story-coverage-report.md
```

---

## Domain 6
# Pattern Coverage

Evaluate patterns.

---

# Checks

Every significant concept should participate in:

```text
One or More Patterns
```

---

# Detect

```text
Pattern Gaps

Redundant Patterns

Overloaded Patterns
```

---

# Output

```text
pattern-coverage-report.md
```

---

## Domain 7
# Reference Pressure

Detect implementation bias.

---

# Goal

Ensure:

```text
Concepts
```

remain primary.

---

# Detect

Cases where:

```text
Reference Documentation

API Documentation

Implementation Notes
```

become larger or more influential than conceptual content.

---

# Anti-Pattern

```text
Documentation becomes API-first.
```

---

# Output

```text
reference-pressure-report.md
```

---

## Domain 8
# Truthfulness Audit

Evaluate documentation claims.

---

# Checks

Detect:

```text
Future Presented As Present

Unsupported Claims

Speculative Statements

Marketing Expansion
```

---

# Detect

```text
Capability Inflation
```

---

# Output

```text
truthfulness-audit.md
```

---

## Domain 9
# Interview Debt

Identify:

```text
Missing Definitions

Missing Stories

Missing Journeys

Missing Audience Understanding
```

which are suitable candidates for:

```text
docs-interview
```

Output:

interview-debt-report.md
---

# Longitudinal Analysis

When historical releases exist:

Compare:

```text
Concept Count

Pattern Count

Story Count

Journey Count

Graph Density
```

over time.

---

# Detect

```text
Healthy Growth

Instability

Concept Explosion

Graph Fragmentation
```

---

# Documentation Health Score

Calculate:

---

## Concept Health

0-100

---

## Graph Health

0-100

---

## Audience Health

0-100

---

## Story Health

0-100

---

## Truthfulness Health

0-100

---

## Overall Health

0-100

---

# Scoring Rule

Scores are advisory only.

They must never replace observations.

---

# Risk Categories

---

## INFO

Observation.

---

## LOW

Future concern.

---

## MEDIUM

Requires planning.

---

## HIGH

Material documentation risk.

---

## CRITICAL

Threatens documentation integrity.

---

# Audit Outputs

Emit:

```text
documentation-debt-report.md

graph-health-audit.md

concept-stability-audit.md

pattern-coverage-report.md

story-coverage-report.md

audience-health-report.md

truthfulness-audit.md

reference-pressure-report.md

audit-summary.md
```

---

# Audit Manifest

Generate:

```json
{
  "project": "",
  "audited_at": "",
  "auditor": "docs-audit",
  "overall_health": 0,
  "critical_findings": 0,
  "high_findings": 0
}
```

---

# Required Recommendations

Every audit report must provide:

```text
Observations

Risks

Recommendations
```

separately.

---

# Behaviour Rules

The skill may:

```text
Inspect

Analyse

Compare

Measure

Recommend
```

---

# The Skill Must Not

```text
Fix Problems

Regenerate Content

Modify Concepts

Rewrite Documentation
```

---

# Success Criteria

The audit succeeds when it can answer:

```text
Is the documentation healthy?

Is the graph healthy?

Are concepts stable?

Are audiences served?

Is understanding improving?
```

with evidence.

---

# Final Principle

The purpose of docs-audit is not to determine whether documentation exists.

The purpose of docs-audit is to determine whether the documentation ecosystem remains a trustworthy representation of understanding.

Validation protects releases.

Audit protects evolution.