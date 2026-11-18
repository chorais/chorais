# ECOS-F Shared Understanding

# IA-08 - Engram Lifecycle & Maturity Contract

## Version 1

### Status

Implementation Architecture Candidate

### Purpose

Define how Understanding matures, regresses, stabilises, becomes contested and evolves throughout its lifecycle.

This contract establishes:

- Engram Maturity
- Engram Dissonance
- Maturity Evaluation
- Dissonance Evaluation
- Engram Status Alignment
- Engram Lifecycle Behaviour
- Maturity Evidence
- Maturity Transitions
- Dissonance Behaviour
- Relationship to Knowledge Evolution

This contract intentionally does not define:

- Assertion Confidence
- Relationship Confidence
- Knowledge Evolution mechanics
- Stimulus Event mechanics
- Governance authority
- Knowledge acceptance

These concerns remain owned by IA-06, IA-07 and Governance contracts.

---

# 1. Foundational Principles

## 1.1 Understanding Maturity Principle

Maturity is a characteristic of Understanding rather than Knowledge.

Maturity applies primarily to:

```text
Engrams
```

and other Understanding artefacts.

Maturity does not directly apply to:

```text
Assertions
Relationships
Relationship Assertions
```

which possess separate confidence, trust and lifecycle characteristics.

---

## 1.2 Stability Principle

Maturity represents the observed stability of an Understanding over time.

Maturity is not:

```text
Truth
Authority
Correctness
Acceptance
```

An Understanding may be highly mature and still be:

```text
Incorrect
Contested
Deprecated
Superseded
```

---

## 1.3 Independent Dimension Principle

Maturity, Dissonance, Status and Lifecycle are independent dimensions.

No dimension may be inferred solely from another.

---

## 1.4 Reversibility Principle

Maturity may increase or decrease.

Maturity is not a one-way progression.

Engrams may:

```text
Mature
Stabilise
Regress
Become Dormant
Be Revisited
```

throughout their lifecycle.

---

# 2. Terminology

## 2.1 Status

Status represents governance and admissibility posture.

Status answers:

```text
What is the official position
regarding this Understanding?
```

Examples include:

```text
Candidate
Accepted
Rejected
Deprecated
Superseded
```

---

## 2.2 Maturity

Maturity represents the observed stability of an Understanding.

Maturity answers:

```text
How established is this Understanding?
```

---

## 2.3 Dissonance

Dissonance represents observed conflict surrounding an Understanding.

Dissonance answers:

```text
How disputed is this Understanding?
```

---

## 2.4 Lifecycle

Lifecycle represents operational activity.

Lifecycle answers:

```text
How operationally active is
this Understanding?
```

Examples include:

```text
Active
Dormant
Archived
Rehydrated
```

---

# 3. Engram Status Alignment

## 3.1 Alignment Principle

Engrams shall adopt the same governance status concepts used by other Knowledge Artefacts where practical.

---

## 3.2 Example

```text
Status:
    Accepted

Maturity:
    High

Dissonance:
    Low

Lifecycle:
    Active
```

---

## 3.3 Separation Principle

Status is independent from Maturity.

An Engram may be:

```text
Accepted but Immature

Immature but Low Dissonance

Highly Mature but Deprecated

Accepted and Highly Contested
```

---

# 4. Maturity Model

## 4.1 Purpose

Maturity provides an assessment of Understanding stability.

---

## 4.2 Maturity Inputs

Examples include:

```text
Stability

Reuse

Longevity

Reinforcement

Corroboration

Review Activity

Consistency

Reference Behaviour
```

---

## 4.3 Maturity Evidence

Maturity shall be derived from evaluation evidence rather than direct observation.

Examples include:

```text
Maturity Evidence

Reuse Evidence

Longevity Evidence

Corroboration Evidence

Review Evidence
```

---

## 4.4 Maturity Axis

The architecture defines a continuous maturity axis.

```text
Low Maturity

↑

|

|

|

↓

High Maturity
```

Implementation-specific scoring remains undefined.

---

## 4.5 Maturity Assessment

Implementations may expose maturity assessments such as:

```text
Immature

Developing

Mature
```

or equivalent interpretations.

These assessments represent evaluations rather than permanent ranks.

---

# 5. Dissonance Model

## 5.1 Purpose

Dissonance measures conflict surrounding an Understanding.

---

## 5.2 Dissonance Inputs

Examples include:

```text
Challenge

Contradiction

Competing Engrams

Perspective Divergence

Review Conflict

Corroboration Disagreement
```

---

## 5.3 Dissonance Evidence

Dissonance shall be derived from evaluation evidence.

Examples include:

```text
Challenge Evidence

Contradiction Evidence

Perspective Conflict Evidence

Engram Competition Evidence
```

---

## 5.4 Dissonance Axis

```text
Low Dissonance

↑

|

|

|

↓

High Dissonance
```

---

## 5.5 Independence Principle

Dissonance is independent from Maturity.

An Understanding may simultaneously be:

```text
Highly Mature
Highly Contested
```

or:

```text
Immature
Highly Contested
```

---

# 6. Maturity-Dissonance Matrix

## 6.1 Purpose

Understanding should be evaluated across two orthogonal dimensions.

---

## 6.2 Matrix

```text
                    Dissonance

                Low ------------ High

Maturity

High        Established       Established
             Consensus          Conflict

Low         Emerging          Emerging
            Consensus         Conflict
```

---

## 6.3 Interpretation

The matrix enables distinction between:

```text
Well understood and agreed

Well understood but contested

Poorly understood but agreed

Poorly understood and contested
```

---

# 7. Maturity Evaluation

## 7.1 Ownership

Maturity evaluation is owned by the Engram Lifecycle subsystem.

---

## 7.2 Inputs

Maturity evaluators consume:

```text
Evolution Evidence

Status History

Review History

Usage Behaviour

Corroboration Behaviour
```

---

## 7.3 Output

Maturity evaluation produces:

```text
Maturity Assessment

Maturity Evidence

Maturity Transition Candidates
```

---

## 7.4 Evaluation Principle

Observed behaviour informs maturity.

Observed behaviour does not automatically change maturity.

---

# 8. Dissonance Evaluation

## 8.1 Inputs

Examples include:

```text
Challenge Evidence

Contradiction Evidence

Perspective Conflict Evidence

Competing Engram Evidence
```

---

## 8.2 Output

Dissonance evaluation produces:

```text
Dissonance Assessment

Dissonance Evidence

Dissonance Transition Candidates
```

---

# 9. Maturity Transitions

## 9.1 Purpose

Maturity transitions describe movement along the maturity axis.

---

## 9.2 Positive Transition Examples

Examples include:

```text
Increased Reuse

Long-Term Stability

Corroboration

Governed Review

Successful Reuse Across Perspectives
```

---

## 9.3 Negative Transition Examples

Examples include:

```text
Loss of Relevance

Reduction in Reuse

Lack of Reinforcement

Instability

Persistent Challenges
```

---

## 9.4 Transition Principle

Maturity may improve or regress based upon new evidence.

---

# 10. Dissonance Transitions

## 10.1 Positive Dissonance Movement

Examples include:

```text
Challenge

Contradiction

Competing Understandings

Perspective Disagreement
```

---

## 10.2 Negative Dissonance Movement

Examples include:

```text
Resolution

Review

Alignment

Corroboration

Consensus
```

---

# 11. Lifecycle Relationship

## 11.1 Lifecycle Independence

Lifecycle and Maturity are separate concerns.

---

## 11.2 Dormancy Principle

Dormancy is a Lifecycle State.

Dormancy is not a Maturity State.

---

## 11.3 Examples

Valid states include:

```text
High Maturity
+
Dormant
```

and

```text
Low Maturity
+
Dormant
```

---

# 12. Branching Behaviour

## 12.1 Branch Independence Principle

When:

```text
Engram A

↓

Engram B
```

is created,

Engram A becomes source material for Engram B.

---

## 12.2 Inherited Elements

Examples include:

```text
Provenance

Lineage

Source References
```

---

## 12.3 Non-Inherited Elements

Examples include:

```text
Status

Maturity

Dissonance

Acceptance

Trust
```

---

## 12.4 Reason

Each Understanding must establish its own maturity and dissonance characteristics.

---

# 13. Maturity Evidence

## 13.1 Purpose

Maturity changes should be explainable.

---

## 13.2 Characteristics

Maturity Evidence is:

```text
Durable
Queryable
Reviewable
Governable
```

---

## 13.3 Example Structure

```yaml
evidenceId: mat-001

engram:
  engram://sales-definition

reason:
  RepeatedCrossDepartmentUsage

supportingEvidence:
  reuseCount: 720
  corroborations: 14
  longevity: 18_months

createdAt:
  2026-11-17
```

---
# 13A. Maturity Evidence Contract

## 13A.1 Purpose

Maturity Evidence records the observations and rationale supporting a maturity assessment or maturity transition.

---

## 13A.2 Characteristics

Maturity Evidence is:

```text
Durable
Queryable
Reviewable
Immutable
Persistable
```

---

## 13A.3 Schema

```yaml
maturityEvidenceId:

subject:

evidenceType:

reason:

supportingEvolutionEvidence:

supportingAggregates:

evaluationWindow:

observedCharacteristics:

generatedAt:

generatedBy:
```

---

## 13A.4 Example

```yaml
maturityEvidenceId: mat-001

subject:
  engram://sales-definition

evidenceType:
  Reinforcement

reason:
  RepeatedCrossDepartmentUsage

supportingEvolutionEvidence:
  - evd-001
  - evd-002
  - evd-003

evaluationWindow:
  start: 2026-01-01
  end: 2026-11-01

observedCharacteristics:

  reuse:
    high

  corroboration:
    high

  stability:
    high

  longevity:
    18_months

generatedAt:
  2026-11-17

generatedBy:
  maturity-evaluator
```


---

# 14. Dissonance Evidence

## 14.1 Purpose

Dissonance changes should be explainable.

---

## 14.2 Example Structure

```yaml
evidenceId: dis-001

engram:
  engram://sales-definition

reason:
  CompetingUnderstandings

supportingEvidence:
  challenges: 12
  conflictingEngrams: 3
  departmentsInConflict: 2

createdAt:
  2026-11-17
```

---

# 14A. Dissonance Evidence Contract

## 14A.1 Purpose

Dissonance Evidence records supporting observations relating to conflict, contradiction and competing understandings.

---

## 14A.2 Characteristics

Dissonance Evidence is:

```text
Durable
Queryable
Reviewable
Immutable
Persistable
```

---

## 14A.3 Schema

```yaml
dissonanceEvidenceId:

subject:

evidenceType:

reason:

supportingEvolutionEvidence:

supportingEngrams:

evaluationWindow:

observedConflict:

generatedAt:

generatedBy:
```

---

## 14A.4 Example

```yaml
dissonanceEvidenceId: dis-001

subject:
  engram://sales-definition

evidenceType:
  CompetingUnderstanding

reason:
  MultipleContradictoryInterpretations

supportingEngrams:
  - engram://sales-finance
  - engram://sales-commercial

evaluationWindow:
  start: 2026-08-01
  end: 2026-11-01

observedConflict:

  challengeCount: 12

  conflictingEngrams: 3

  conflictingPerspectives: 2

generatedAt:
  2026-11-17

generatedBy:
  dissonance-evaluator
```

---

# 15. Reviewability

## 15.1 Explainability Principle

Every maturity or dissonance transition should be reviewable.

---

## 15.2 Traceability Chain

```text
Transition

↓

Transition Candidate

↓

Maturity/Dissonance Evidence

↓

Evolution Evidence

↓

Evolution State
```

---

## 15.3 Audit Principle

The rationale for any change should remain inspectable.

---

# 15A. Maturity Candidate

## 15A.1 Purpose

A Maturity Candidate represents a proposed maturity transition.

---

## 15A.2 Schema

```yaml
candidateId:

subject:

currentAssessment:

proposedAssessment:

supportingEvidence:

confidence:

generatedAt:
```

---

## Example

```yaml
candidateId: mat-cand-001

subject:
  engram://sales-definition

currentAssessment:
  Developing

proposedAssessment:
  Mature

supportingEvidence:
  - mat-001

confidence:
  0.92

generatedAt:
  2026-11-17
```

---

# 15B. Dissonance Candidate

## Purpose

Represents a proposed dissonance transition.

---

## Example

```yaml
candidateId: dis-cand-001

subject:
  engram://sales-definition

currentAssessment:
  Low

proposedAssessment:
  Medium

supportingEvidence:
  - dis-001

confidence:
  0.88
```

---

# Current Position Summary

```text
Status
    =
    Governance Position

Maturity
    =
    Stability Of Understanding

Dissonance
    =
    Conflict Around Understanding

Lifecycle
    =
    Operational Activity State
```

---

# IA-08 Findings

### IA-08.1

Maturity is a characteristic of Understanding rather than Knowledge.

### IA-08.2

Maturity and Dissonance are independent dimensions.

### IA-08.3

Maturity may increase or decrease over time.

### IA-08.4

Status, Maturity, Dissonance and Lifecycle are independent concerns.

### IA-08.5

Engrams adopt governance status concepts.

### IA-08.6

Dormancy is a lifecycle characteristic rather than a maturity characteristic.

### IA-08.7

Maturity shall be derived from evaluation evidence.

### IA-08.8

Dissonance shall be derived from conflict-based evaluation evidence.

### IA-08.9

An Understanding may be simultaneously mature and contested.

### IA-08.10

Branching shall not inherit maturity, dissonance or status.

### IA-08.11

Maturity and Dissonance transitions must be explainable and reviewable.

### IA-08.12

The Maturity-Dissonance matrix provides the canonical model for evaluating Understanding stability and contestation.

### IA-08.13

Maturity and Dissonance assessments shall not directly modify governance status.

## IA-08.14 Evidence Derived Principle

Maturity and Dissonance assessments shall be derived exclusively from supporting evidence.

No assessment may occur without traceable supporting evidence.

All maturity and dissonance transitions shall remain explainable through reviewable evidence artefacts.

---

# Open Questions

### IA-08-O1

Formal maturity scoring algorithms remain implementation-defined.

### IA-08-O2

Formal dissonance scoring algorithms remain implementation-defined.

### IA-08-O3

Transition thresholds remain implementation-defined.

### IA-08-O4

Cross-node maturity and dissonance evaluation semantics remain unresolved.

### IA-08-O5

Future interactions between maturity and materialisation policies remain implementation-defined.

# Open Findings Register

## IA-08-O1

### Maturity Scoring Model

The architecture defines a maturity axis but does not define a canonical scoring model.

Examples include:

```text
Numeric Scores
Weighted Scores
Banding Models
Probability Models
```

The maturity computation algorithm remains implementation-defined.

---

## IA-08-O2

### Dissonance Scoring Model

The architecture defines a dissonance axis but does not define a canonical scoring model.

Examples include:

```text
Numeric Scores
Weighted Scores
Banding Models
Conflict Density Models
```

The dissonance computation algorithm remains implementation-defined.

---

## IA-08-O3

### Transition Thresholds

The conditions under which maturity or dissonance transitions occur remain implementation-defined.

Examples include:

```text
Magnitude Thresholds

Confidence Thresholds

Evidence Thresholds

Governance Thresholds
```

---

## IA-08-O4

### Cross-Node Evaluation

The interaction between Maturity and Dissonance assessments across federated nodes remains unresolved.

Questions include:

```text
Node Local Assessments

Mesh Assessments

Federated Aggregation

Ownership Boundaries
```

---

## IA-08-O5

### Materialisation Integration

The relationship between:

```text
Maturity

Materialisation

Lifecycle
```

remains implementation-defined.

Maturity may influence materialisation policies but shall not directly determine them.

---

## IA-08-O6

### Assessment Vocabulary

The architecture does not prescribe a canonical assessment vocabulary.

Examples include:

```text
Immature

Developing

Mature
```

or alternative terminology.

Assessment presentation remains implementation-defined.

---

## IA-08-O7

### Evaluation Domains

Whether Maturity should be represented as:

```text
Single Assessment
```

or:

```text
Multiple Independent Assessments
```

remains unresolved.

The current contract assumes a singular Maturity assessment derived from multiple evidence domains.

---

## IA-08-O8

### Evaluation Triggers

Maturity and Dissonance evaluations may be initiated through:

```text
Event Driven

Periodic

Review Driven

Manual
```

The architecture permits all approaches.

Trigger selection remains implementation-defined.

Event-driven evaluation should be interpreted as scheduling evaluation rather than immediate mandatory reassessment.

# Acceptance Criteria

## IA-08-AC1 - Engram Scope

Implementations shall demonstrate that Maturity and Dissonance apply to Understanding artefacts rather than individual Knowledge artefacts.

Engrams shall be first-class Maturity participants.

---

## IA-08-AC2 - Dimension Separation

Implementations shall maintain independent representations of:

```text
Status
Maturity
Dissonance
Lifecycle
```

No dimension shall be derived solely from another.

---

## IA-08-AC3 - Status Alignment

Engrams shall support the same governance-oriented status concepts used throughout the Knowledge Fabric.

Examples include:

```text
Candidate
Accepted
Rejected
Deprecated
Superseded
```

or equivalent status models.

---

## IA-08-AC4 - Maturity Axis

Implementations shall provide a Maturity assessment capability derived from supporting evidence.

The implementation shall support both increasing and decreasing Maturity outcomes.

---

## IA-08-AC5 - Dissonance Axis

Implementations shall provide a Dissonance assessment capability derived from supporting evidence.

The implementation shall support both increasing and decreasing Dissonance outcomes.

---

## IA-08-AC6 - Evidence Derived Assessment

No Maturity assessment shall exist without supporting Maturity Evidence.

No Dissonance assessment shall exist without supporting Dissonance Evidence.

---

## IA-08-AC7 - Maturity Evidence

Implementations shall support durable, queryable and reviewable Maturity Evidence records.

Each record shall reference:

```text
Subject

Supporting Evidence

Reason

Evaluation Window
```

at minimum.

---

## IA-08-AC8 - Dissonance Evidence

Implementations shall support durable, queryable and reviewable Dissonance Evidence records.

Each record shall reference:

```text
Subject

Supporting Evidence

Reason

Evaluation Window
```

at minimum.

---

## IA-08-AC9 - Transition Candidates

Implementations shall support:

```text
Maturity Transition Candidates

Dissonance Transition Candidates
```

prior to application of any assessment changes.

---

## IA-08-AC10 - Reviewability

All assessment changes shall be traceable through:

```text
Transition

↓

Transition Candidate

↓

Assessment Evidence

↓

Evolution Evidence
```

or equivalent review chain.

---

## IA-08-AC11 - Reversibility

Implementations shall demonstrate that Maturity may:

```text
Increase

Decrease

Stabilise
```

over time.

---

## IA-08-AC12 - Dissonance Independence

Implementations shall demonstrate that:

```text
High Maturity
```

does not imply:

```text
Low Dissonance
```

and vice versa.

---

## IA-08-AC13 - Lifecycle Independence

Implementations shall demonstrate that Dormancy remains a Lifecycle concept rather than a Maturity concept.

Valid examples include:

```text
High Maturity
+
Dormant
```

and

```text
Low Maturity
+
Dormant
```

---

## IA-08-AC14 - Branch Independence

When a new Engram is created from another Engram:

```text
Engram A

↓

Engram B
```

the implementation shall demonstrate that:

```text
Maturity

Dissonance

Status

Trust
```

are not inherited automatically.

---

## IA-08-AC15 - Maturity-Dissonance Matrix

Implementations shall support evaluation of Understanding across both:

```text
Maturity
```

and:

```text
Dissonance
```

dimensions.

---

## IA-08-AC16 - Governance Separation

Maturity and Dissonance evaluations shall not directly alter:

```text
Governance Status
```

without separate governance processes.

---

## IA-08-AC17 - Explainability

Every Maturity or Dissonance assessment shall be explainable through persisted evidence and reviewable reasoning.

Opaque transitions shall not satisfy this contract.

---

## IA-08-AC18 - Confidence Separation

Implementations shall demonstrate that:

```text
Assertion Confidence

Relationship Confidence

Engram Maturity
```

remain distinct concepts and are not treated as interchangeable measures.

---

## IA-08-AC19 - Dissonance Evidence Sources

Implementations shall support generation of Dissonance Evidence from:

```text
Challenge

Contradiction

Perspective Divergence

Competing Engrams
```

or equivalent conflict signals.

---

## IA-08-AC20 - Maturity Evidence Sources

Implementations shall support generation of Maturity Evidence from:

```text
Reinforcement

Reuse

Longevity

Corroboration

Review

Stability
```

or equivalent stability signals.
