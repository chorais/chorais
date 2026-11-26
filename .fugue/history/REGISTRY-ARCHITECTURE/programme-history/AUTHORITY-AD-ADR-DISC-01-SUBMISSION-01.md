```text
# AUTHORITY DETERMINATION
## AD-ADR-DISC-01-SUBMISSION-01

**Programme:** REGISTRY-ARCHITECTURE

**Phase:** Architecture Adoption

**Wave:** 2

**ADR:** ADR-DISC-01

**Title:** Registry Discovery Model Submission Review

**Authority Basis:**
- ADR-DISC-01-COMMISSION-01
- CAND-0156-registry-discovery-model-discovery-package.md
- CAND-0156-registry-discovery-model-analysis-package.md
- CAND-0156-registry-discovery-model.md
- ADR-0151 Registry Identity Model
- ADR-0152 Registry Addressability Model
- ADR-0153 Registry Resolution Model
- ADR-0154 Resolution Overlay Reconciliation
- ADR-0155 Federation Architecture Model
- ADR-0126 Discovery Model
- ADR-0129 Distributed Discovery Model
- ADR-0130 Federated Discovery Exchange Model
- ADR-0133 Visibility Model
- AD-ADR-FED-01-SUBMISSION-01

**Status:** EFFECTUAL UPON ISSUE

---

# 1. Purpose

This determination reviews:

```text
ADR-DISC-01

Registry Discovery Model
```

and evaluates whether the ADR
satisfies its commission.

---

# 2. Artefacts Reviewed

The Authority reviewed:

```text
D-DISC-1

Discovery Package
```

---

```text
D-DISC-2

Analysis Package
```

---

```text
D-DISC-3

Candidate ADR
```

---

together with adopted
Registry Architecture doctrine.

---

# 3. General Finding

The Authority determines that
ADR-DISC-01 successfully ratifies
and reconciles the Registry
Discovery corpus into a single
registry-scoped model.

---

The Authority further determines
that the candidate:

```text
Does Not Reopen Identity

Does Not Reopen Addressability

Does Not Reopen Resolution

Does Not Reopen Federation

Does Not Reopen Visibility
```

and authorises no implementation.

---

The candidate remains consistent
with:

```text
ADR-0126

ADR-0129

ADR-0130

ADR-0133

ADR-0151

ADR-0152

ADR-0153

ADR-0154

ADR-0155

DIS-5

DIS-6

DIS-7

DIS-8

CON-2

FR-CAN-1
```

---

# 4. Acceptance Criteria Review

---

## AC-DISC-1

Discovery Definition Determined

```text
SATISFIED
```

---

## AC-DISC-2

Visibility / Discoverability
Relationship Defined

```text
SATISFIED
```

---

## AC-DISC-3

Candidate Construction Model
Defined

```text
SATISFIED
```

---

## AC-DISC-4

Federated Discovery Model
Defined

```text
SATISFIED
```

---

## AC-DISC-5

Discovery Expression Role
Defined

```text
SATISFIED
```

---

## AC-DISC-6

Discovery Filter Model
Defined

```text
SATISFIED
```

---

## AC-DISC-7

Discovery Failure Semantics
Defined

```text
SATISFIED
```

---

## AC-DISC-8

Discovery Surface Model
Defined

```text
SATISFIED
```

---

## AC-DISC-9

Per-Relationship Visibility
Determined

```text
SATISFIED
```

---

## AC-DISC-10

No Doctrine Reopened

```text
SATISFIED
```

---

# 5. Authority Adoption

The Authority adopts:

```text
O-DISC-1

Ratification And
Reconciliation ADR
```

as standing architecture.

---

# 6. Discovery Definition

The Authority adopts the
candidate determination.

---

```text
Discovery

=

Candidate Knowledge
Construction
```

---

Discovery is:

```text
The Governed Transformation
Of Visible Declared State

Into

Candidate Sets
Of References
```

---

Discovery produces:

```text
Candidate Sets
```

and never:

```text
Interpretations

Value Copies

Resolution Outcomes
```

---

# 7. Discovery Boundary

The Authority adopts the
candidate determination.

---

The following remain distinct:

```text
Discovery
```

---

```text
Declaration Admission
Governance
```

---

```text
Resolution
```

---

```text
Visibility
```

---

```text
Federation
```

---

None are redefined by this ADR.

---

# 8. Visibility And Discoverability

The Authority adopts the
candidate determination.

---

The governing relationship is:

```text
Discoverable

⊆

Visible
∩
Operation Scope
```

---

The Authority therefore adopts:

```text
Visible
But Not Discoverable

PERMITTED
```

---

```text
Discoverable
But Not Visible

PROHIBITED
```

---

All discovery surfaces remain
fail-closed.

---

# 9. Discovery Boundary Clarification

The Authority adopts the
candidate determination with
the following clarification.

---

### Clarification

```text
Visibility

Precedes

Discoverability
```

---

Visibility is:

```text
Necessary
```

for discoverability.

---

Visibility is not:

```text
Sufficient
```

for discoverability.

---

A discoverability determination
SHALL consume a visibility
determination.

---

A visibility determination SHALL
NOT be interpreted as a
discoverability determination.

---

# 10. Candidate Construction

The Authority adopts the
candidate determination.

---

The canonical pipeline is
ratified at registry scope.

---

```text
Governance Filter

↓

Collection Filter

↓

Discovery Execution

↓

Candidate Set
```

---

Governance remains:

```text
First

Fail Closed
```

---

Collection filtering:

```text
Narrows

Never Widens
```

---

Monotonic narrowing is preserved
throughout.

---

# 11. Federated Discovery

The Authority adopts the
candidate determination.

---

Federated discovery comprises:

```text
DIS-8

+

ADR-0130 Discovery Exchange

+

ADR-0155 Boundary Rules
```

---

Exchange carries:

```text
Candidate References

Governed Provenance
```

---

Exchange never carries:

```text
Authority

Trust Verdicts

Interpretations

Content Copies
```

---

# 12. Discovery Expressions

The Authority adopts the
candidate determination.

---

Discovery Expressions remain:

```text
Candidate Generation Constructs
```

owned by the discovery layer.

---

Discovery Expressions remain
distinct from:

```text
References

Locators

Resolution
```

---

No expression grammar is adopted.

---

# 13. Filter Model

The Authority adopts the
candidate determination.

---

Two canonical discovery filters
are established:

```text
Governance Filter

Collection Filter
```

---

Visibility is:

```text
Consumed Substrate
```

and not:

```text
A Discovery Filter
```

---

Participation is:

```text
Federation Boundary Gate
```

and not:

```text
Discovery Filter
```

---

No further filter classes are
established.

---

# 14. Failure Semantics

The Authority adopts the
candidate determination.

---

Discovery failures classify
through:

```text
FR-CAN-1
```

---

No new failure classes are
established.

---

All failures remain:

```text
Typed

Fail Closed

Conditions-Not-Records
```

---

ADR-0153 failure ownership
precedence remains unchanged.

---

# 15. Equivalent Understanding

The Authority adopts the
candidate determination.

---

The CON-2 expression at
discovery scope is:

```text
Equivalent Declared State

+

Equivalent Visibility

+

Equivalent Filters

↓

Equivalent Candidate Sets

Equivalent Provenance

Equivalent Failure Outcomes
```

---

Provenance remains:

```text
Preserved

And

Extended

Never Replaced
```

---

# 16. Discovery Surface Model

The Authority adopts the
candidate determination.

---

A discovery surface is:

```text
A Governed Execution Scope
```

within which the canonical
pipeline executes.

---

Architectural discovery surfaces:

```text
Local

Distributed

Federated
```

---

Implementation-class constructs:

```text
Aggregated
```

---

Not a surface class:

```text
Projected
```

---

# 17. Discovery Surface Clarification

The Authority adopts the
candidate determination with
the following clarification.

---

### Clarification

```text
Discovery Surface

=

Execution Scope
```

---

and not:

```text
Storage Scope

Deployment Scope

Topology Scope

Ownership Scope
```

---

Equivalent:

```text
Visible State

Filters

Discovery Expressions
```

within equivalent execution
scopes SHALL produce:

```text
Equivalent Candidate Sets
```

consistent with:

```text
CON-2
```

---

# 18. Naming Divergence Observation

The Authority adopts the
candidate determination.

---

The observed estate divergence:

```text
Registry "Discovery"

=

Declaration Ingestion
```

is recorded as:

```text
Conformance Observation
```

only.

---

No implementation change is
authorised.

---

# 19. Per-Relationship Visibility

The Authority adopts the
candidate determination.

---

```text
Per-Relationship Visibility

DETERMINED
```

---

Visibility participation and
discoverability MAY vary by:

```text
Relationship
```

when declared through
source-side governance policy.

---

The Authority adopts the
candidate reconciliation:

---

### Declaration Plane

```text
What Is Declared Visible
```

---

### Evaluation Plane

```text
How Visibility
Is Evaluated
```

---

The declaration plane owns
relationship variation.

---

The evaluation plane remains
requester-relative.

---

Neither ADR-0130 nor ADR-0133 is
amended.

---

# 20. Grammar Routing

The Authority adopts the
candidate routing decisions.

---

```text
Discovery Expression Grammar

ROUTED
```

---

```text
Visibility Policy Grammar

ROUTED
```

---

No grammar is adopted by this ADR.

---

# 21. Deliverable Disposition

---

## D-DISC-1

```text
RECEIVED
```

---

## D-DISC-2

```text
RECEIVED
```

---

## D-DISC-3

```text
RECEIVED
```

---

### ADR Position

```text
ADR-DISC-01

ACCEPTED
```

---

# 22. Architecture Position

The Authority determines that:

```text
Discovery

ESTABLISHED
```

---

Registry Architecture now
possesses ratified doctrine for:

```text
Identity

Addressability

Resolution

Declaration Admission
Governance

Federation

Discovery
```

---

# 23. Routing Determination

The Authority determines that:

```text
ADR-0155 §21

DISCHARGED
```

---

Per-Relationship Visibility has
been determined and therefore
requires no further routing.

---

The following remain future
concerns:

```text
ADR-TRUST-01

Provenance Carriage
```

---

```text
ADR-FAM-01

Family Governance
```

---

```text
ADR-FAM-02

Family Federation
```

---

```text
ADR-MESH-01

Mesh Participation
```

---

```text
CRI-LT-1

Empirical Validation
```

---

# 24. Final Position

```text
ADR-DISC-01

ACCEPTED
```

---

```text
O-DISC-1

ADOPTED
```

---

```text
Discovery

ESTABLISHED
```

---

```text
Per-Relationship Visibility

DETERMINED
```

---

```text
Discovery Boundary Clarification

ADOPTED
```

---

```text
Discovery Surface Clarification

ADOPTED
```

---

```text
ADR-0155 Routing

DISCHARGED
```

---

```text
No New Failure Classes

CONFIRMED
```

---

**ADR STATUS:**
COMPLETE

**WAVE 2 STATUS:**
IN PROGRESS

**NEXT AUTHORITY EVENT:**
ADR-TRUST-01 Commission

---
END OF DETERMINATION
```
