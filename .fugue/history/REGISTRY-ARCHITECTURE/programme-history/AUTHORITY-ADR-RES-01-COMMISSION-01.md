# ADR COMMISSION
## ADR-RES-01-COMMISSION-01

**Programme:** REGISTRY-ARCHITECTURE

**Phase:** Architecture Adoption

**ADR:** ADR-RES-01

**Title:** Registry Resolution Model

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
AD-PRR-01-01
```

---

```text
ARM-01
```

---

The Authority determines that:

```text
Identity

ESTABLISHED
```

and:

```text
Addressability

ESTABLISHED
```

and that Resolution is the next
Wave 1 concern.

---

# 2. Purpose

The purpose of ADR-RES-01 is to
define:

```text
Resolution
```

as a distinct architectural
concept.

---

The ADR shall determine:

```text
How identities are resolved.

How locators are resolved.

How candidates become committed
resolution outcomes.

How resolution failures behave.
```

---

# 3. Binding Inputs

---

## Identity Doctrine

```text
ADR-0151
```

---

Identity remains:

```text
namespace/name@version
```

---

ADR-RES-01 SHALL NOT redefine
identity.

---

## Addressability Doctrine

```text
ADR-0152
```

---

Particularly:

```text
Authority Designation

Locator Failure Model

Discovery Boundary

URI Resolution Semantics
```

---

ADR-RES-01 SHALL NOT redefine
addressability.

---

## Resolution Vocabulary

```text
ADR-0099
```

---

## Discovery Doctrine

```text
ADR-0126

INV-4

DIS-8
```

---

## Failure Doctrine

```text
FR-CAN-1

OC-01B
```

---

## Trust Doctrine

```text
TR-LAYER-1

TR-1 .. TR-5
```

---

# 4. Governing Question

The governing question is:

```text
What transforms an identity
or locator into a committed,
usable resolution result?
```

---

# 5. Mandatory Questions

---

## RQ-1

Resolution Responsibility

---

What performs resolution?

---

What merely contributes to
resolution?

---

Explicitly evaluate:

```text
Resolution Layer

Authority Domain

Discovery Layer

Registry Entrypoint

Selection Surface
```

---

## RQ-2

Resolution Context

---

How is resolution context
chosen?

---

How is it constrained?

---

How does authority designation
participate?

---

How does local resolution differ
from federated resolution?

---

## RQ-3

Resolution Regimes

---

Evaluate all identified
resolution-regime variants.

---

Including:

```text
Version-Specific

Latest

Bounded

Policy-Constrained

Federated
```

regimes.

---

## RQ-4

Version Selection

---

What constitutes valid version
selection?

---

How shall ambiguity be handled?

---

How shall version absence be
handled?

---

The ADR SHALL explicitly dispose
of prior RR-03 and RC-04
concerns.

---

## RQ-5

Silent Fallback

---

The ADR SHALL determine whether
silent fallback is permitted.

---

RC-05 SHALL receive an explicit
determination.

---

The ADR SHALL assess consistency
with:

```text
INV-2

OC-01B

FR-CAN-1
```

---

## RQ-6

Selection Boundary

---

Where does:

```text
Discovery
```

end

and:

```text
Resolution
```

begin?

---

How are candidate sets converted
into committed results?

---

## RQ-7

Failure Semantics

---

What failures belong to:

```text
Discovery
```

?

---

What failures belong to:

```text
Resolution
```

?

---

What failures belong to:

```text
Trust
```

?

---

The ADR shall preserve the
failure taxonomy established
by ADR-0152.

---

## RQ-8

Federated Resolution

---

How does resolution behave when:

```text
Authority

Visibility

Discovery

Resolution
```

cross boundaries?

---

The ADR shall remain consistent
with:

```text
FED-4

DIS-5

ADR-0152
```

---

# 6. Required Discovery Outputs

---

## D-RES-1

```text
adr-res-01-discovery.md
```

---

Containing:

```text
Resolution Doctrine Summary

Resolution Evidence Matrix

RR-03 Review

RC-04 Review

RC-05 Review
```

---

## D-RES-2

```text
adr-res-01-analysis.md
```

---

Containing:

```text
Resolution Regime Analysis

Version Selection Analysis

Resolution Context Analysis

Failure Analysis
```

---

## D-RES-3

```text
adr-res-01-draft.md
```

---

# 7. Explicit Review Areas

The ADR SHALL explicitly review:

---

```text
RR-03
Resolution Regimes
```

---

```text
RC-04
Regime Consistency
```

---

```text
RC-05
Silent Fallback
```

---

```text
Version Selection
```

---

```text
Contextual Resolution
```

---

and all routed PRR-01
resolution residuals.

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
Redefine Discovery
```

---

The ADR SHALL NOT:

```text
Authorise Implementation
```

---

# 9. Acceptance Criteria

---

## AC-RES-1

Resolution responsibility
defined.

---

## AC-RES-2

Resolution context defined.

---

## AC-RES-3

Resolution regimes defined.

---

## AC-RES-4

Version-selection doctrine
defined.

---

## AC-RES-5

RC-04 dispositioned.

---

## AC-RES-6

RC-05 dispositioned.

---

## AC-RES-7

Discovery / Resolution boundary
defined.

---

## AC-RES-8

Federated-resolution model
defined.

---

## AC-RES-9

Failure semantics defined.

---

## AC-RES-10

Cross-language neutrality
preserved.

---

# 10. Expected Deliverables

---

## D-RES-1

Discovery Package

---

## D-RES-2

Analysis Package

---

## D-RES-3

Candidate ADR

---

# 11. Authority Observation

ADR-0151 answered:

```text
What is the thing?
```

---

ADR-0152 answered:

```text
How is the thing
referenced and located?
```

---

ADR-RES-01 shall answer:

```text
How does that reference or
locator become a committed
resolution outcome?
```

---

# 12. Authority Direction

The Authority determines:

```text
ADR-RES-01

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
How does resolution produce a committed result?

**NEXT AUTHORITY EVENT:**
ADR-RES-01 Submission Review

---
END OF COMMISSION
