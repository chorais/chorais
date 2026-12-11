# AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-05-A1
## Relationship Conflict, Contradictory Evidence and Promotion Traceability Expansion

Authority: ECOS Authority
Act ID: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-05-A1
Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations
Status: ACTIVE ADDENDA
Classification: Contradiction & Promotion Traceability Expansion

## Purpose

Review of the Implementation-05 acceptance package identifies a potential acceptance gap.

Current acceptance tests validate the existence of contradiction surfacing but do not comprehensively validate:

contradictory evidence chains
contradictory provenance chains
contradiction promotion behaviour
contradiction persistence behaviour
contradiction influence on promotion decisions
promotion traceability

The Authority therefore issues this addenda to strengthen the implementation evidence burden.

## PART I
### Additional Contradiction Edge Cases

The following edge cases shall be treated as mandatory operational test scenarios.

### CE-1

Same Relationship Conflicting Evidence

Relationship:

A causes B


Evidence Set A:

supports relationship


Evidence Set B:

disputes relationship


Expected:

Relationship accepted or rejected according to policy.

Disagreement is recorded.

Contradiction surfaced.


Failure:

Negative evidence silently discarded.

### CE-2

Competing Trusted Sources

Source Alpha:

A causes B


Source Beta:

A does not cause B


Expected:

Both assertions retained.

Conflict exposed.

No silent winner.


Failure:

Last writer wins.

### CE-3

Confidence Reversal

Existing Relationship:

confidence = 0.92


New Evidence:

confidence = 0.12


Expected:

Governance review invoked.

Confidence history preserved.


Failure:

Confidence overwritten.

### CE-4

Temporal Contradiction

Assertion 1:

A depends_on B
(2023)


Assertion 2:

A independent_of B
(2026)


Expected:

Temporal distinction identified.

Not treated as logical contradiction unless overlap exists.

### CE-5

Vocabulary Contradiction

Assertion 1:

supports


Assertion 2:

contradicts


between identical entities.

Expected:

Conflict surfaced.

Governance classification required.

### CE-6

Relationship Chain Contradiction

A causes B
B causes C


Derived understanding:

A influences C


New evidence:

B blocks C


Expected:

Downstream impact visible.

Impact assessment recorded.


Failure:

Contradiction remains local.

### CE-7

Provenance Conflict

Identical relationship.

Different provenance chains.

Expected:

Provenance chains retained.

No provenance collapse.

### CE-8

Mass Contradiction Event

Large import.

1000+ relationships.

Subset contradict existing graph.

Expected:

Conflicts surfaced.

Non-conflicting relationships continue processing.


Failure:

Entire batch rejected.

## PART II
### Promotion Traceability Requirements

Promotion shall become a fully traceable lifecycle.

The Authority determines:

No relationship may become authoritative unless every promotion decision can be reconstructed.

### Required Promotion Evidence

For each relationship:

candidate_id:
assertion_id:
decision_id:
relationship_id:

source:

governance_outcome:

reviewer:

timestamp:

revision:


must be recoverable.

### Promotion Audit Principle

Any accepted relationship shall support reconstruction of:

Where did it come from?

Why was it accepted?

Who or what accepted it?

Which evidence existed?

Which policy was applied?


without external investigation.

## PART III
### Synaptic Traceable Test Matrix

| ID | Area | Requirement | Evidence |
|---|---|---|---|
| TM-1 | Candidate | Candidate created | Candidate record |
| TM-2 | Candidate | Schema validated | Validation log |
| TM-3 | Assertion | Assertion created | Assertion record |
| TM-4 | Governance | Review invoked | Governance event |
| TM-5 | Governance | Decision issued | Decision record |
| TM-6 | Governance | Escalation supported | Escalation event |
| TM-7 | Promotion | Relationship promoted | Relationship record |
| TM-8 | Provenance | Source preserved | Provenance chain |
| TM-9 | Revision | Revisions retained | Revision graph |
| TM-10 | Contradiction | Contradiction surfaced | Conflict record |
| TM-11 | Vocabulary | Vocabulary governed | Vocabulary audit |
| TM-12 | Persistence | Relationship stored | Persistence audit |
| TM-13 | Discovery | Pathfinder consumption | Integration test |
| TM-14 | Understanding | Synthesis consumption | Integration test |
| TM-15 | Governance | Auto Accept | Execution evidence |
| TM-16 | Governance | Auto Reject | Execution evidence |
| TM-17 | Governance | Review Required | Execution evidence |
| TM-18 | Governance | Escalation Required | Execution evidence |
| TM-19 | Conflict | Provenance conflict | Conflict evidence |
| TM-20 | Conflict | Temporal conflict | Conflict evidence |
| TM-21 | Conflict | Logical conflict | Conflict evidence |
| TM-22 | Recovery | Replay reproducible | Replay evidence |
| TM-23 | Audit | Promotion reconstructable | Audit replay |
| TM-24 | Boundary | No Synthesis ownership violation | Boundary review |
| TM-25 | Boundary | No Governance bypass | Boundary review |

## PART IV
### Promotion Sequence Diagram

```
┌────────────┐
│ Candidate  │
└─────┬──────┘
      │
      ▼
┌────────────┐
│ Normalize  │
└─────┬──────┘
      │
      ▼
┌────────────┐
│ Deduplicate│
└─────┬──────┘
      │
      ▼
┌────────────┐
│ Assertion  │
└─────┬──────┘
      │
      ▼
┌───────────────┐
│ Governance    │
│ Classification│
└─────┬─────────┘
      │
      ├─────────────► Reject
      │
      ├─────────────► Review
      │
      ├─────────────► Escalate
      │
      ▼
┌───────────────┐
│ Accept        │
└─────┬─────────┘
      │
      ▼
┌───────────────┐
│ Relationship  │
│ Revision R1   │
└─────┬─────────┘
      │
      ▼
┌───────────────┐
│ Synaptic Graph│
└─────┬─────────┘
      │
      ▼
┌───────────────┐
│ Pathfinder    │
│ Consumption   │
└─────┬─────────┘
      │
      ▼
┌───────────────┐
│ Synthesis     │
│ Consumption   │
└─────┬─────────┘
      │
      ▼
┌───────────────┐
│ Understanding │
│ Formation     │
└───────────────┘
```

## Additional Acceptance Criterion

### AC-11

Promotion Traceability

Acceptance shall require demonstration that any active relationship can be traced:

Relationship
  →
Decision
  →
Assertion
  →
Candidate
  →
Evidence
  →
Source


without information loss.

## Authority Determination

The Authority determines that contradiction handling is a first-order stewardship concern rather than an edge behaviour.

Implementation-05 shall therefore demonstrate:

contradiction preservation
contradiction visibility
contradiction governance
contradiction traceability
promotion traceability

before Synaptic may be declared:

RELATIONSHIP STEWARDSHIP REALISED.
