# Registry Trust Model — v1
## Artefact: D-17 — registry-trust-model-v1.md

**Programme:** REGISTRY-ARCHITECTURE  
**Tranche:** RA-FED:5 — Registry Federation  
**Status:** SUBMITTED  
**Date:** 2026-11-25  
**Executor:** ZED  
**Tech Lead:** Authority  

---

# 1. Purpose

This artefact addresses the unresolved
federation concerns:

```text
Authority

Trust

Provenance

Authenticity
```

identified during review of:

```text
D-14

D-15

D-16
```

---

Specifically:

```text
FQ-TR-1

How is authority conveyed
across federation boundaries?
```

---

```text
FQ-TR-2

What provenance information
must survive federation?
```

---

This artefact does not define:

```text
TLS

Certificates

JWT

OAuth

Cryptographic Algorithms

Identity Providers
```

except as implementation examples.

---

Trust remains an architectural
concern.

Security mechanisms remain
implementation concerns.

---

# 2. Settled Inputs

Not reopened.

---

## Core Inputs

```text
RP-3

Authority
```

---

```text
RP-4

Evidence
```

---

```text
RP-5

Lineage
```

---

```text
C-7

Trust At Use
```

---

## Federation Inputs

```text
FED-1

Authority Domain Federation
(Provisional)
```

---

```text
DIS-8

Federated Discovery
```

---

```text
CON-4

Federation Convergence
```

---

```text
FG-1 .. FG-4

Federation Failure Posture
```

---

# 3. Problem Statement

Within a single Domain:

```text
Authority

Evidence

Lineage
```

are locally defined.

---

Federation introduces a new
question:

```text
How does a Domain evaluate
authority claims made
by another Domain?
```

---

This concern cannot be answered
solely by:

```text
Visibility

Discovery

Resolution
```

because each answers:

```text
What Exists?
```

and not:

```text
Why Should It Be Trusted?
```

---

# 4. Candidate Trust Models

---

## TM-A

Visibility Implies Trust

---

Model:

```text
If Visible

Then Trusted
```

---

Evaluation:

```text
REJECTED
```

---

Reason:

Violates:

```text
FG-4

Participation Does Not
Imply Trust
```

---

## TM-B

Resolution Implies Trust

---

Model:

```text
If Resolvable

Then Trusted
```

---

Evaluation:

```text
REJECTED
```

---

Reason:

Resolution establishes access.

It does not establish legitimacy.

---

## TM-C

Authority Provenance Model

---

Model:

```text
Trust

derived from

Authority Provenance
```

---

Evaluation:

```text
SUPPORTED
```

---

## TM-D

Local Trust Model

---

Model:

```text
Each Domain
chooses trust freely.
```

---

Evaluation:

```text
PARTIALLY SUPPORTED
```

---

Reason:

Trust determination is local.

However provenance requirements
must remain interoperable.

---

# 5. Provenance Findings

---

## TR-1

Trust Requires Provenance

---

Equivalent understanding of
authority requires explanation of:

```text
Origin
```

before:

```text
Acceptance.
```

---

Determination:

```text
Trust

depends upon

Provenance.
```

---

# 6. Provenance Requirements

The architecture identifies the
minimum provenance information
required to survive federation.

---

## PR-1

Authority Origin

---

Must answer:

```text
Who asserts this?
```

---

## PR-2

Authority Domain

---

Must answer:

```text
Which Domain
stands behind the claim?
```

---

## PR-3

Lineage

---

Must answer:

```text
How did the declaration
reach its present state?
```

---

## PR-4

Evidence

---

Must answer:

```text
What supports the claim?
```

---

## PR-5

Delegation

---

Must answer:

```text
Is authority direct

or delegated?
```

---

## PR-6

Integrity Context

---

Must answer:

```text
Can federation participants
determine whether the declaration
has changed?
```

---

The architecture specifies:

```text
Integrity Requirement
```

and not:

```text
Integrity Mechanism.
```

---

# 7. Authority Provenance

---

## TR-2

Authority Provenance Model

---

Authority provenance is the
minimum explanatory chain required
to establish trust.

---

Authority provenance consists of:

```text
Authority Origin

Authority Domain

Lineage

Evidence

Delegation
```

---

Determination:

```text
Authority Provenance

SUPPORTED
```

---

# 8. Trust Findings

---

## TR-3

Trust Is Evaluated

Not Propagated

---

Trust may be informed by
federation.

---

Trust itself remains a local act.

---

A federation participant may
receive:

```text
Authority Provenance
```

but still determine:

```text
Trust Refused.
```

---

Determination:

```text
Trust

is local.

Provenance

is federated.
```

---

# 9. Discovery And Trust

The discovery chain now becomes:

---

## TR-4

Federated Trust Chain

```text
Advertise

↓

Visible

↓

Discover

↓

Resolve

↓

Verify Provenance

↓

Establish Trust

↓

Validate

↓

Invoke
```

---

This extends:

```text
DIS-4

Visibility Chain
```

without altering it.

---

# 10. Trust And Equivalent Understanding

---

## TR-5

Equivalent Understanding
Requires Trust Evaluation

---

Equivalent understanding is only
possible when participants can
evaluate the provenance of
authority claims.

---

Equivalent trust outcomes are
not required.

---

Equivalent trust evaluation
capability is required.

---

Example:

```text
Domain A

Trusts Claim
```

---

```text
Domain B

Rejects Claim
```

---

provided both examined:

```text
Equivalent Provenance.
```

---

# 11. Federation Failure Extensions

The following failure classes
are refined.

---

## FF-3

Authority Failure

Expanded Definition:

```text
Authority Origin

cannot be established
```

or:

```text
Authority Claims
contradict.
```

---

## FF-9

Provenance Failure

Condition:

```text
Required Provenance
is unavailable
```

or:

```text
Required Provenance
cannot be evaluated.
```

---

Outcome:

```text
Typed Failure

Fail Closed
```

---

## FF-10

Trust Failure

Condition:

```text
Trust Evaluation

returns refusal.
```

---

Outcome:

```text
Typed Failure

Fail Closed
```

---

# 12. Cross-Language Evaluation

The trust model was evaluated
against:

```text
FED-Q1

CL-1 .. CL-8

MESH-1

CRI-LT-1
```

---

Finding:

```text
Authority Provenance
```

survives language boundaries.

---

Finding:

```text
Trust Evaluation
```

survives language boundaries.

---

Finding:

```text
Language-Specific Trust
```

fails neutrality requirements.

---

# 13. Conformance Requirements

---

## CL-9

Equivalent Provenance

---

Equivalent declarations must
produce:

```text
Equivalent Provenance Context
```

regardless of language.

---

## CL-10

Equivalent Authority Reading

---

Equivalent provenance inputs
must produce:

```text
Equivalent Authority Evaluation
```

even if trust decisions differ.

---

## CL-11

Equivalent Failure Classification

---

Equivalent provenance failures
must produce:

```text
Authority Failure

or

Provenance Failure
```

consistently.

---

# 14. Interim Determinations

---

## TR-1

Trust requires provenance.

```text
SUPPORTED
```

---

## TR-2

Authority provenance model.

```text
SUPPORTED
```

---

## TR-3

Trust is local.
Provenance is federated.

```text
SUPPORTED
```

---

## TR-4

Federated trust chain.

```text
SUPPORTED
```

---

## TR-5

Equivalent understanding
requires provenance evaluation.

```text
SUPPORTED
```

---

# 15. Acceptance Mapping

---

## AC-FED-4

Cross-Estate Resolution

```text
FURTHER SATISFIED
```

through trust boundary definition.

---

## AC-FED-6

Federation Failure Framework

```text
EXTENDED
```

through provenance and trust.

---

## AC-FED-8

Consistent with prior doctrine.

```text
SATISFIED
```

---

# 16. Routed Matters

---

## CRI-1

Recorded:

```text
Authority Source

Trust Evaluation

Authority Consultation
```

interactions.

---

No disposition adopted.

---

## Future Security Evaluation

Receives:

```text
Authority Provenance

Trust Gate

Integrity Requirement
```

if later commissioned.

---

# 17. Authority Observation

A distinction emerges that mirrors
earlier programme separations.

---

Just as:

```text
Visibility

is not

Authority
```

---

and:

```text
Discovery

is not

Resolution
```

---

it now appears that:

```text
Provenance

is not

Trust.
```

---

Federation appears capable of:

```text
Exchanging Provenance
```

without:

```text
Exchanging Trust.
```

---

If this finding survives review,
the resulting architecture becomes:

```text
Authority Domain
```

↓

```text
Visibility
```

↓

```text
Discovery
```

↓

```text
Resolution
```

↓

```text
Provenance
```

↓

```text
Trust
```

↓

```text
Validation
```

↓

```text
Invocation
```

---

No final position is adopted.

---

END OF ARTEFACT

Status: SUBMITTED

Companion Artefacts:

```text
D-14
registry-federation-model-v1.md

D-15
registry-discovery-model-v1.md

D-16
registry-convergence-model-v1.md
```
