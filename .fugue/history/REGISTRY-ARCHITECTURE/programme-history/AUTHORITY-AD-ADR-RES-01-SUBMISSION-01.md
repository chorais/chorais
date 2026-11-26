# AUTHORITY DETERMINATION
## AD-ADR-RES-01-SUBMISSION-01

**Programme:** REGISTRY-ARCHITECTURE

**Phase:** Architecture Adoption

**ADR:** ADR-RES-01

**Title:** Registry Resolution Model Submission Review

**Authority Basis:**
- ADR-RES-01-COMMISSION-01
- CAND-0153-registry-resolution-model-discovery-package.md
- CAND-0153-registry-resolution-model-analysis-package.md
- CAND-0153-registry-resolution-model.md
- ADR-0151 Registry Identity Model
- ADR-0152 Registry Addressability Model
- AD-PRR-01-01
- AD-ADR-ID-01-SUBMISSION-01
- AD-ADR-ADDR-01-SUBMISSION-01

**Status:** EFFECTUAL UPON ISSUE

---

# 1. Purpose

This determination reviews:

```text
ADR-RES-01

Registry Resolution Model
```

and evaluates whether the ADR
satisfies its commission.

---

# 2. Artefacts Reviewed

The Authority reviewed:

```text
D-RES-1

Discovery Package
```

---

```text
D-RES-2

Analysis Package
```

---

```text
D-RES-3

Candidate ADR
```

---

together with adopted
Registry Architecture doctrine.

---

# 3. General Finding

The Authority determines that
ADR-RES-01 successfully closes:

```text
RR-03

RC-04

RC-05

ED-30 RIA-08

ED-30 RIA-09
```

without reopening:

```text
Identity

Addressability

Discovery
```

and without authorising
implementation.

---

The Authority further determines
that the candidate remains
consistent with:

```text
ADR-0151

ADR-0152

ADR-0099

ADR-0104

ADR-0126

INV-2

FR-CAN-1

OC-01B

CON-2

TR-LAYER-1
```

---

# 4. Acceptance Criteria Review

---

## AC-RES-1

Resolution Responsibility Defined

```text
SATISFIED
```

---

## AC-RES-2

Resolution Context Defined

```text
SATISFIED
```

---

## AC-RES-3

Resolution Regimes Defined

```text
SATISFIED
```

---

## AC-RES-4

Version Selection Doctrine Defined

```text
SATISFIED
```

---

## AC-RES-5

RC-04 Dispositioned

```text
SATISFIED
```

---

## AC-RES-6

RC-05 Dispositioned

```text
SATISFIED
```

---

## AC-RES-7

Discovery / Resolution Boundary Defined

```text
SATISFIED
```

---

## AC-RES-8

Federated Resolution Model Defined

```text
SATISFIED
```

---

## AC-RES-9

Failure Semantics Defined

```text
SATISFIED
```

---

## AC-RES-10

Cross-Language Neutrality Preserved

```text
SATISFIED
```

---

# 5. Authority Adoption

The Authority adopts:

```text
O-RES-1

Authority Consultation
Under Canonical Regimes
```

as standing architecture.

---

# 6. Resolution Model

The Authority adopts the
candidate determination that:

```text
Resolution

=

Authority Consultation
```

performed under a canonical
resolution regime, resulting in:

```text
Committed Result
```

or:

```text
Typed Failure
```

---

Resolution is distinct from:

```text
Identity

Addressability

Discovery

Selection
```

while consuming outputs from
Addressability and Selection.

---

# 7. Resolution Responsibility

The Authority adopts:

```text
Resolution Layer
```

as the architectural owner of
resolution.

---

The following contribute to
resolution:

```text
Authority Domains

Discovery Surfaces

Registry Entrypoints

Selection Surfaces
```

---

None of these perform
resolution themselves.

---

# 8. Vocabulary Layering

The Authority adopts the
candidate reconciliation.

---

```text
ADR-0104

Resolution

=

Lifecycle Stage
```

---

```text
ADR-0099

Resolution

=

Resolution Process
```

---

The lifecycle stage applies the
resolution process.

---

Neither ADR is reopened,
amended or superseded.

---

# 9. Canonical Resolution Regimes

The Authority adopts the
following canonical regimes.

---

## RG-1

Exact

---

Version-specific identity
resolution.

---

## RG-2

Preferred

---

Authority-preferred version
selection under a recorded,
deterministic rule.

---

## RG-3

Bounded

---

Resolution constrained by a
declared bound.

---

## RG-4

Policy-Constrained

---

Resolution constrained through
declared policy.

---

## RG-5

Federated

---

Resolution crossing an authority
boundary.

---

# 10. RC-04

The Authority adopts the
candidate determination.

---

```text
RC-04

RESOLVED
```

---

The canonical resolution-regime
taxonomy is:

```text
RG-1

RG-2

RG-3

RG-4

RG-5
```

---

Observed implementation variants
are projections against the
canonical regime model.

---

# 11. RG-2 Clarification

The Authority adopts the
candidate determination with the
following clarification.

---

### Clarification

```text
Recorded Rule

≠

Recorded Outcome
```

---

RG-2 requires:

```text
Recorded Rule
```

that determines how the
authority-preferred version is
selected.

---

An authority may not satisfy
RG-2 solely by publishing:

```text
Current Preferred Outcome
```

---

The rule is authoritative.

The outcome is derived.

---

Replay, determinism and
equivalent-understanding
conformance depend upon the
recorded rule rather than a
transient outcome.

---

# 12. Version Selection

The Authority adopts the
candidate determination.

---

Valid version selection SHALL:

```text
Select Identity

Apply Recorded Rule

Validate Authoritative State

Produce Recordable Outcome
```

---

The Authority further adopts:

```text
Preferred Semantics
```

for:

```text
Latest
```

as:

```text
Authority-Recorded Preference
```

and not:

```text
Consumer Observation

Availability Maximum

Ambient Convention
```

---

# 13. Resolution Context

The Authority adopts the
minimal architectural resolution
context.

---

A resolution context comprises:

```text
Authority Designation

Regime Rule Reference

Declared Policy Inputs
```

---

All remaining contextual
concerns remain
implementation-class.

---

# 14. Failure Semantics

The Authority adopts the
candidate failure-ownership
model.

---

No new failure classes are
created.

---

ADR-0152 classifications remain
preserved.

---

Resolution-related failures are
classified through:

```text
FR-CAN-1
```

and remain:

```text
Typed

Fail Closed
```

---

# 15. Failure Ownership Clarification

The Authority adopts the
candidate determination with the
following clarification.

---

### Failure Ownership Precedence

```text
Discovery Failure
```

precedes:

```text
Resolution Failure
```

which precedes:

```text
Trust Failure
```

which precedes:

```text
Compatibility Failure
```

---

A failure SHALL be classified at
the earliest applicable layer.

---

The same condition SHALL NOT be
classified multiple times across
multiple ownership layers.

---

This clarification exists to
preserve:

```text
Equivalent Failure Outcomes

Single Failure Ownership

Cross-Implementation Consistency
```

---

# 16. Federated Resolution

The Authority adopts the
candidate determination.

---

Federated resolution SHALL
operate under:

```text
Verify Provenance

↓

Authority Trust

↓

Regime Evaluation

↓

Committed Result
```

---

Authority scope SHALL NOT widen
during resolution.

---

Federation changes:

```text
Which Authority
is Consulted
```

and not:

```text
How Much Authority
is Possessed
```

---

# 17. RC-05

The Authority adopts the
candidate determination.

---

```text
RC-05

RESOLVED
```

---

```text
Silent Fallback

ELIMINATED
```

---

Resolution failure SHALL be:

```text
Loud

Typed

FF-Classified

Fail Closed
```

---

Availability degradation SHALL
NOT silently re-resolve to a
different identity.

---

# 18. AF-09 Clarification

The Authority adopts the
candidate layering analysis.

---

```text
Availability Doctrine
```

and:

```text
Resolution Doctrine
```

operate at different layers.

---

An unavailable resolved identity
is:

```text
Availability Condition
```

and not:

```text
Permission
To Re-Resolve
To Another Identity
```

---

# 19. Deliverable Disposition

---

## D-RES-1

```text
RECEIVED
```

---

## D-RES-2

```text
RECEIVED
```

---

## D-RES-3

```text
RECEIVED
```

---

### ADR Position

```text
ADR-RES-01

ACCEPTED
```

---

# 20. Architecture Position

The Authority determines that:

```text
Resolution

ESTABLISHED
```

---

The Registry Architecture
programme now possesses ratified
doctrine for:

```text
Identity

Addressability

Resolution
```

---

# 21. Deferred Matters

The following remain outside
ADR-RES-01:

---

```text
ADR-RES-02

AP-M / INV-2 Reconciliation

ED-33
```

---

```text
Discovery Grammar
```

---

```text
Implementation Alignment
```

---

No silent migration is
authorised by this act.

---

# 22. Final Position

```text
ADR-RES-01

ACCEPTED
```

---

```text
O-RES-1

ADOPTED
```

---

```text
RC-04

RESOLVED
```

---

```text
RC-05

RESOLVED
```

---

```text
Silent Fallback

ELIMINATED
```

---

```text
Resolution Model

ESTABLISHED
```

---

```text
RG-2 Clarification

ADOPTED
```

---

```text
Failure Ownership Clarification

ADOPTED
```

---

**ADR STATUS:**
COMPLETE

**NEXT AUTHORITY EVENT:**
ADR-RES-02 Commission

---
END OF DETERMINATION
