# ADR COMMISSION
## ADR-RES-02-COMMISSION-01

**Programme:** REGISTRY-ARCHITECTURE

**Phase:** Architecture Adoption

**ADR:** ADR-RES-02

**Title:** Resolution Overlay Reconciliation

**Status:** APPROVED TO COMMENCE

---

# 1. Authority Basis

This commission is issued under:

```text
ADR-0151
Registry Identity Model
```

---

```text
ADR-0152
Registry Addressability Model
```

---

```text
ADR-0153
Registry Resolution Model
```

---

```text
AD-PRR-01-01
```

---

```text
ED-33
```

---

```text
AD-RA-ADR-1-SUBMISSION-01
```

---

The Authority notes that:

```text
Identity

Addressability

Resolution
```

are now standing doctrine.

---

ADR-RES-02 SHALL NOT reopen
those determinations.

---

# 2. Purpose

The purpose of ADR-RES-02 is to
reconcile:

```text
AP-M

INV-2

RegistryHub Overlay Behaviour
```

with:

```text
ADR-0153
```

---

This ADR owns the explicit
reconciliation ordered by:

```text
AD-PRR-01-01 §8
```

---

No silent migration is
authorised.

---

# 3. Governing Question

The governing question is:

```text
Can AP-M overlay mechanics
remain consistent with
Identity, Addressability and
Resolution doctrine?
```

---

If yes:

```text
How?
```

---

If not:

```text
What must be amended,
decommissioned or routed?
```

---

# 4. Binding Inputs

---

## Identity

```text
ADR-0151
```

---

Identity doctrine is fixed.

---

## Addressability

```text
ADR-0152
```

---

Addressability doctrine is fixed.

---

## Resolution

```text
ADR-0153
```

---

Including:

```text
RG-1 .. RG-5

RC-04 Resolution

RC-05 Resolution

Resolution Context

Failure Ownership
```

---

All are fixed inputs.

---

## Reconciliation Inputs

```text
ED-33
```

---

```text
AP-M
```

---

```text
INV-2
```

---

```text
RA-API-4
```

---

```text
PRR-01
```

---

# 5. Mandatory Questions

---

## R2Q-1

Overlay Semantic Role

---

What architectural role does the
RegistryHub overlay perform?

---

Is it:

```text
Resolution

Selection

Compatibility

Policy

Trust

Something Else
```

?

---

## R2Q-2

Consumption Ordering

---

Evaluate overlay behaviour
against:

```text
Discovery

Selection

Resolution

Validation

Invocation
```

---

Where does overlay logic
actually belong?

---

## R2Q-3

AP-M Interaction

---

Does AP-M modify:

```text
Identity

Addressability

Resolution
```

?

---

Or does it operate only after
those concerns complete?

---

## R2Q-4

INV-2 Interaction

---

Can overlay mechanics coexist
with:

```text
INV-2

Conditions Not Records

Fail Closed

Trust At Use
```

?

---

## R2Q-5

Failure Ownership

---

What failures belong to:

```text
Overlay Behaviour
```

?

---

Can overlay mechanics introduce
new failure classes?

---

The expected answer must be
evaluated against:

```text
ADR-0153

FR-CAN-1
```

---

## R2Q-6

Compatibility Interaction

---

Evaluate overlay behaviour
against:

```text
CMP-2
```

---

Does overlay behaviour:

```text
Replace

Influence

Consume

Or Follow
```

compatibility evaluation?

---

## R2Q-7

Retain / Amend / Retire

---

For each identified overlay
behaviour determine whether it
should be:

```text
Retained

Amended

Retired

Routed Elsewhere
```

---

No silent preservation.

---

# 6. Required Outputs

---

## D-RES2-1

```text
adr-res-02-discovery.md
```

---

Containing:

```text
ED-33 Review

Overlay Evidence Matrix

AP-M Review

Overlay Behaviour Inventory
```

---

## D-RES2-2

```text
adr-res-02-analysis.md
```

---

Containing:

```text
Overlay Role Analysis

Consumption-Ordering Analysis

Compatibility Analysis

Failure Analysis
```

---

## D-RES2-3

```text
adr-res-02-draft.md
```

---

# 7. Explicit Review Items

---

```text
ED-33
```

---

```text
AP-M
```

---

```text
INV-2
```

---

```text
CMP-2
```

---

```text
RegistryHub Overlay Mechanics
```

---

```text
No Silent Migration Constraint
```

---

# 8. ADR Constraints

The ADR SHALL NOT:

```text
Redefine Identity
```

---

The ADR SHALL NOT:

```text
Redefine Addressability
```

---

The ADR SHALL NOT:

```text
Redefine Resolution
```

---

The ADR SHALL NOT:

```text
Authorise Implementation
```

---

The ADR SHALL NOT:

```text
Preserve Overlay Behaviour
Without Explicit Determination
```

---

# 9. Acceptance Criteria

---

## AC-RES2-1

Overlay behaviour inventory
completed.

---

## AC-RES2-2

Overlay role defined.

---

## AC-RES2-3

Consumption ordering reconciled.

---

## AC-RES2-4

AP-M interaction reconciled.

---

## AC-RES2-5

INV-2 interaction reconciled.

---

## AC-RES2-6

CMP-2 interaction reconciled.

---

## AC-RES2-7

Failure ownership determined.

---

## AC-RES2-8

Every identified overlay
behaviour dispositioned.

---

## AC-RES2-9

ED-33 dispositioned.

---

## AC-RES2-10

No doctrine reopened.

---

# 10. Authority Observation

ADR-0151 answered:

```text
What is the thing?
```

---

ADR-0152 answered:

```text
How is the thing addressed?
```

---

ADR-0153 answered:

```text
How is the thing resolved?
```

---

ADR-RES-02 shall answer:

```text
Can overlay behaviour survive
those answers?
```

and if so:

```text
In what architectural position?
```

---

# 11. Authority Direction

The Authority determines:

```text
ADR-RES-02

COMMENCED
```

---

The authorised sequence is:

```text
Discover

↓

Analyse

↓

Draft
```

---

**ADR STATUS:**
ACTIVE

**PRIMARY QUESTION:**
Can RegistryHub overlay mechanics be reconciled with ADR-0153?

**NEXT AUTHORITY EVENT:**
ADR-RES-02 Submission Review

---
END OF COMMISSION
