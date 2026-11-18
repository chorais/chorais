# ECOS-F Shared Understanding

# IA-07 - Knowledge Evolution Contract

## Version 1

### Status

Implementation Architecture Candidate

### Purpose

Define how Knowledge characteristics evolve over time as a consequence of observed behaviour, review activity, reinforcement patterns, challenge patterns and lifecycle activity.

This contract establishes:

- Knowledge Evolution
- Evolution State
- Evolution Evidence
- Evolution Candidates
- Evolution Handlers
- Evolution Policies
- Mutation Boundaries
- Confidence Evolution
- Maturity Evolution
- Lifecycle Evolution
- Materialisation Evolution

This contract does not define:

- Stimulus Event emission
- Stimulus Event observation
- Stimulus Event transport
- Understanding execution
- Governance acceptance of Knowledge
- Assertion structure
- Relationship structure
- Engram structure

These concerns remain owned by IA-06, IA-05 and existing Shared Understanding documents.

---

# 1. Foundational Principles

## 1.1 Evolution Principle

Knowledge Evolution exists to determine whether observed behavioural patterns justify changes to Knowledge characteristics.

Evolution does not determine Knowledge truth.

Evolution determines whether characteristics surrounding Knowledge should evolve.

---

## 1.2 Observation Separation Principle

Evolution does not consume activity directly.

Evolution consumes observations produced by IA-06.

```text
Stimulus

↓

Aggregation

↓

Evolution
```

---

## 1.3 Candidate Driven Principle

Observation alone shall not cause mutation.

Pattern recognition alone shall not cause mutation.

Evolution produces:

```text
Evolution Candidates
```

which are subsequently evaluated.

---

## 1.4 Correlation Principle

Recognition of a pattern does not imply acceptance of a conclusion.

Recognition of correlation does not mandate a particular action.

Evolution identifies candidate changes.

Policy determines whether those changes should occur.

---

# 2. Evolution Flow

## 2.1 Canonical Flow

```text
Stimulus Event

↓

Evolution State

↓

Evolution Handler

↓

Evolution Evidence

↓

Evolution Candidate

↓

Policy Evaluation

↓

Evolution Decision

↓

Mutation

↓

Knowledge Metadata
```

---

## 2.2 Separation Of Responsibilities

Observation belongs to:

```text
IA-06
```

Evolution begins at:

```text
Evolution State
```

---

# 3. Evolvable Characteristics

## 3.1 Purpose

Knowledge Statements remain stable.

Knowledge Characteristics may evolve.

---

## 3.2 Examples

Examples include:

```text
Canonical Confidence
Perspective Confidence
Relationship Strength
Relationship Confidence
Priority
Importance
Materialisation State
Lifecycle State
Maturity
Trust Metadata
Review Metadata
```

> **Reconciliation note (ACA-07 D-2, 2026-11-18).** Maturity appears in this list as an evolvable
> characteristic, but ownership of Maturity is assigned to Engram Lifecycle & Maturity (IA-08).
> Knowledge Evolution may provide Evidence, Signals and Inputs to Maturity evaluation; Maturity
> mutation itself is owned and applied by IA-08.

---

## 3.3 Non-Evolvable Knowledge

Evolution shall not modify:

```text
Assertion Statements

Subject

Verb

Object

Evidence Sources

References
```

except through separate Knowledge governance processes.

---

# 4. Evolution Space

## 4.1 Purpose

Evolution operates within its own persistence space.

---

## 4.2 Architectural Separation

Evolution artefacts are not:

```text
Knowledge Artefacts
Stimulus Artefacts
Governance Artefacts
```

although they may reference all three.

---

## 4.3 Evolution Artefact Types

Examples:

```text
Evolution State
Evolution Evidence
Evolution Candidate
```

---

# 5. Evolution State

## 5.1 Purpose

Evolution State maintains rolling behavioural information derived from observations.

---

## 5.2 Characteristics

Evolution State is:

```text
Mutable
Derived
Reconstructable
Implementation Defined
```

---

## 5.3 Example Structure

```yaml
evolutionStateId: state-001

subject:
  assertion://finance/q4-capex

usageCount: 1243

uniqueUsers: 12

firstObserved:
  2026-11-01

lastObserved:
  2026-11-17

challengeCount: 2

corroborationCount: 16
```

---

## 5.4 Ownership

Evolution State exists solely to support Evolution analysis.

It is not authoritative Knowledge.

---

# 6. Aggregation

## 6.1 Purpose

Aggregation transforms large observation streams into meaningful Evolution State.

---

## 6.2 Aggregation Ownership

Aggregation belongs to Evolution.

Aggregation is not part of the Stimulus Surface.

---

## 6.3 Aggregation Strategies

Examples include:

```text
Time Windows
Count Windows
Threshold Windows
User Windows
Perspective Windows
```

---

## 6.4 Aggregation Inputs

Examples:

```text
Usage Events

Interpretation Events

Challenge Events

Corroboration Events

Review Events
```

---

# 7. Evolution Evidence

## 7.1 Purpose

Evolution Evidence explains why an Evolution Candidate exists.

---

## 7.2 Characteristics

Evolution Evidence is:

```text
Durable
Reviewable
Queryable
Persistable
```

---

## 7.3 Example Structure

```yaml
evidenceId: evd-001

subject:
  assertion://finance/q4-capex

reason:
  FrequentUsage

summary:
  Frequently referenced by six
  unique users over a 30 day period.

supportingState:
  state-001

createdAt:
  2026-11-17
```

---

## 7.4 Audit Principle

Every Evolution Candidate should be explainable through Evolution Evidence.

---

# 8. Evolution Handlers

## 8.1 Purpose

Evolution Handlers identify patterns within Evolution State.

---

## 8.2 Responsibilities

Handlers:

```text
Observe
Analyse
Recognise
Suggest
```

---

## 8.3 Non-Responsibilities

Handlers shall not:

```text
Mutate Knowledge
Approve Mutation
Apply Mutation
```

---

## 8.4 Example

```yaml
when:

  subject:
    assertion

  challenges:
    > 5

within:
    21d

suggest:

  perspective-confidence:
    -0.005
```

---

## 8.5 Pattern Recognition Principle

Pattern recognition identifies a recommendation.

It does not create a decision.

---

# 9. Evolution Candidates

## 9.1 Purpose

Evolution Candidates represent proposed changes.

---

## 9.2 Characteristics

Candidates are:

```text
Durable
Reviewable
Persistable
Governable
```

---

## 9.3 Example Structure

```yaml
candidateId: evo-001

subject:
  assertion://finance/q4-capex

type:
  PerspectiveConfidenceReduction

evidence:
  evd-001

suggestedChange:
  value: -0.005

generatedAt:
  2026-11-17
```

---

## 9.4 Candidate Independence

Multiple candidates may exist simultaneously for a single subject.

---

# 10. Policy Evaluation

## 10.1 Purpose

Policies determine whether Evolution Candidates should result in mutation.

---

## 10.2 Policy Outcomes

Examples include:

```text
Accepted

Rejected

Modified

Deferred

Escalated
```

---

## 10.3 Policy Authority

Policies own:

```text
Decision
```

Handlers own:

```text
Recommendation
```

---

# 11. Mutation

## 11.1 Purpose

Mutation applies accepted Evolution outcomes.

---

## 11.2 Mutation Targets

Examples include:

```text
Canonical Confidence

Perspective Confidence

Relationship Strength

Priority

Maturity

Materialisation State

Lifecycle State

Review Metadata

Trust Metadata
```

> **Reconciliation note (ACA-07 D-2, 2026-11-18).** Maturity is listed above as a mutation target,
> but per ACA-07 D-2 the mutation of Maturity is owned by Engram Lifecycle & Maturity (IA-08).
> Knowledge Evolution may propose or supply inputs affecting Maturity; it shall not own or apply
> Maturity mutation directly.

---

## 11.3 Knowledge Preservation Principle

Mutation modifies characteristics.

Mutation does not directly modify Knowledge statements.

---

# 12. Confidence Evolution

## 12.1 Purpose

Confidence may evolve over time.

---

## 12.2 Canonical Confidence

Canonical Confidence represents confidence in the assertion itself.

---

## 12.3 Perspective Confidence

Perspective Confidence represents perspective-specific confidence overlays.

---

## 12.4 Evolution Principle

Canonical and Perspective Confidence may evolve.

Such evolution must be evidence-backed and policy-approved.

---

## 12.5 Usage Principle

Usage alone shall not imply confidence increase.

Additional evidence may be required.

---

# 13. Maturity Evolution

## 13.1 Ownership

Maturity is owned by Knowledge Evolution.

> **Superseded (ACA-07 D-2, 2026-11-18).** The statement above is superseded by Authority
> Determination ACA-07 D-2: **Maturity is owned by Engram Lifecycle & Maturity (IA-08)**, which is
> authoritative for Maturity and Dissonance. Knowledge Evolution owns Evolution State, Evolution
> Evidence, Evolution Candidate, Evolution Policies and Evolution Mutation, and may provide
> Evidence, Signals and Inputs to Maturity evaluation. Knowledge Evolution shall not own Maturity.
> See IA-08 §7.1 (authoritative) and the ACA-07 execution record.

---

## 13.2 Purpose

Maturity represents observed stability of Knowledge over time.

> **Superseded (ACA-07 D-2, 2026-11-18).** The subject of Maturity is reconciled to the IA-08
> definition: Maturity represents the stability of an **Understanding** (IA-08 §1.2, §2.2), not of
> Knowledge. IA-08 is authoritative for Maturity and Dissonance.

---

## 13.3 Candidate Influences

Examples include:

```text
Longevity

Usage

Corroboration

Review

Challenge Stability

Agreement

Reuse
```

---

## 13.4 Maturity Principle

Maturity represents observed behavioural confidence in stability.

Maturity does not imply truth.

---

# 14. Lifecycle Evolution

## 14.1 Purpose

Evolution may influence Knowledge lifecycle behaviour.

---

## 14.2 Candidate Outcomes

Examples:

```text
Retain

Materialise

Rehydrate

Archive

Prune Recommendation
```

---

## 14.3 Separation Principle

Lifecycle recommendations shall remain subject to policy review.

---

# 15. Conditional Persistence

## 15.1 Purpose

Not all observations require persistence.

---

## 15.2 State Retention Principle

Evolution State may be retained, compacted, refreshed or discarded according to policy.

---

## 15.3 Example

Instead of storing:

```text
AssertionUsed

x10000
```

Evolution may maintain:

```text
Usage Count

Unique Users

Last Observed
```

only.

---

## 15.4 Compression Principle

Evolution should persist meaningful state rather than raw observation streams where practical.

---

# 16. Expiry And Refresh

## 16.1 Principle

Expiry shall not be time-only.

---

## 16.2 Candidate Inputs

Examples:

```text
Age

Usage

Unique Users

Challenge Rate

Corroboration Rate

Review Activity

Importance

Materialisation State
```

---

## 16.3 Refresh Principle

Ongoing activity may refresh Evolution State.

---

## 16.4 Expiry Principle

Inactive Evolution State may be:

```text
Compacted

Archived

Removed
```

subject to policy.

---

# 17. Reviewability

## 17.1 Explainability Principle

Every accepted mutation should be reviewable.

---

## 17.2 Traceability Chain

```text
Mutation

↓

Policy Decision

↓

Evolution Candidate

↓

Evolution Evidence

↓

Evolution State
```

---

## 17.3 Audit Principle

The rationale for change should remain inspectable.

---

# Current Position Summary

```text
Stimulus
    =
    Observation

Evolution State
    =
    Rolling Behavioural State

Evolution Evidence
    =
    Durable Justification

Evolution Handler
    =
    Pattern Recognition

Evolution Candidate
    =
    Proposed Change

Policy
    =
    Decision

Mutation
    =
    Characteristic Evolution

Knowledge
    =
    Preserved
```

# IA-07 Findings

### IA-07.1

Knowledge Evolution operates on observations rather than direct Knowledge mutation.

### IA-07.2

Evolution State provides rolling behavioural context.

### IA-07.3

Evolution Evidence provides durable justification for change.

### IA-07.4

Evolution Handlers recognise patterns and produce recommendations.

### IA-07.5

Pattern recognition alone shall not cause mutation.

### IA-07.6

Evolution Candidates are reviewable proposed changes.

### IA-07.7

Policy evaluation determines whether mutation occurs.

### IA-07.8

Mutation targets Knowledge characteristics rather than Knowledge statements.

### IA-07.9

Canonical Confidence and Perspective Confidence may evolve subject to evidence and policy.

### IA-07.10

Maturity is owned by the Knowledge Evolution subsystem.

> **Superseded (ACA-07 D-2, 2026-11-18).** Reversed by Authority Determination ACA-07 D-2:
> Maturity is owned by the Engram Lifecycle & Maturity subsystem (IA-08); Knowledge Evolution
> provides Evidence, Signals and Inputs only.

### IA-07.11

Evolution persistence shall favour meaningful state over raw event retention.

### IA-07.12

Every mutation should be explainable through Evolution Evidence.

# Open Questions

### IA-07-O1

Formal maturity calculation remains implementation-defined.

### IA-07-O2

Confidence adjustment algorithms remain implementation-defined.

### IA-07-O3

Evolution policy language remains implementation-defined.

### IA-07-O4

Evolution State persistence strategies remain implementation-defined.

### IA-07-O5

Future cross-node Evolution semantics remain unresolved.
