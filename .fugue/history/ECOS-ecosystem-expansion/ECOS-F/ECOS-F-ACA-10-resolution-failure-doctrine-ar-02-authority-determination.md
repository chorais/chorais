# ECOS-F ACA-10
# Resolution Failure Doctrine & AR-02 Authority Determination

> **Transcription note.** This document is a verbatim transcription of the Authority
> Determination supplied on 2026-11-18. The body below is unaltered.
>
> **Recording context (verified corpus cross-references, not part of the act).** This
> determination discharges the condition recorded as NOT DISCHARGED by the ACA-09
> execution record (`ECOS-F-ACA-09-adr-reconciliation-understanding-output-doctrine-artefact-authority-execution-record.md`, §10 — AC-08-2 "NOT DISCHARGED") and issues the scoping statement requested as RC-1 by the Final Tranche A Readiness Assessment
> (`ECOS-F-ACA-09-final-tranche-a-readiness-assessment.md`, §4 Conditions). The live
> conflict it resolves is recorded in the ACA-08 execution record §3 as ADR-C11
> (prior finding AR-02; PSU-006.16–.18 and PSU-007.15 degradation-over-invalidation
> vs fail-closed discovery/visibility doctrine in ADR-0126/0129/0133). Execution
> status of this act is tracked separately from this transcription.

## Status

Authority Determination

## Purpose

Disposition the final outstanding condition identified by:

```text
ACA-08

AC-08-2

ADR-C11

AR-02
```

and establish the authoritative failure-handling doctrine for:

```text
Discovery

Visibility

Governance

Reference Resolution

Address Resolution

Knowledge Resolution
```

within the Lattice Architecture.

---

# Background

ACA-08 identified a continuing tension between:

```text
Discovery Doctrine

Visibility Doctrine
```

which consistently express:

```text
Fail Closed
```

behaviour

and:

```text
Reference Resolution

Address Resolution
```

which consistently express:

```text
Graceful Degradation
```

behaviour through PSU-006 and PSU-007.

ACA-08 concluded that this is not an architectural contradiction but a doctrinal boundary requiring an explicit Authority determination.

---

# Authority Findings

## F-1

Discovery determines:

```text
What may be found.
```

---

## F-2

Visibility determines:

```text
What may be seen.
```

---

## F-3

Governance determines:

```text
What may occur.
```

---

## F-4

Resolution determines:

```text
How an artefact is located,
resolved or materialised.
```

---

## F-5

Authority, Visibility and Governance are protection disciplines.

Resolution is an availability discipline.

---

# D-1 Discovery Failure Doctrine

## Determination

Discovery SHALL fail closed.

---

## Principle

Where Discovery cannot determine the correctness of a result:

```text
No Result
```

shall be preferred over:

```text
Potentially Incorrect Result
```

---

## Consequence

Discovery uncertainty shall never be interpreted as success.

---

# D-2 Visibility Failure Doctrine

## Determination

Visibility SHALL fail closed.

---

## Principle

An artefact whose visibility cannot be established shall be treated as:

```text
Not Visible
```

until visibility can be proven.

---

## Consequence

Visibility uncertainty shall never grant access.

---

# D-3 Governance Failure Doctrine

## Determination

Governance SHALL fail closed.

---

## Principle

Governance uncertainty shall never be interpreted as approval.

---

## Consequence

Actions requiring Governance approval shall not proceed when Governance evaluation cannot be completed.

---

# D-4 Resolution Failure Doctrine

## Determination

Resolution MAY degrade according to policy.

---

## Scope

This determination applies to:

```text
Reference Resolution

Address Resolution

Locator Resolution

Knowledge Resolution

Knowledge Materialisation
```

---

## Principle

Resolution concerns availability rather than authority.

Where permitted by policy, degraded outcomes may be returned.

---

## Examples

Examples include:

```text
Partial Resolution

Fallback Resolution

Stale Resolution

Deferred Resolution

Unresolved Resolution
```

---

# D-5 Degradation Discipline

## Determination

Degraded outcomes SHALL remain explicitly identifiable.

---

## Requirement

Implementations MUST preserve sufficient metadata to indicate:

```text
Partial

Fallback

Incomplete

Unresolved

Stale
```

resolution conditions.

---

# D-6 Boundary Clarification

## Determination

The architectural boundary is:

### Fail Closed

```text
Authority

Visibility

Discovery Scope

Governance

Access Control

Authorisation
```

### Graceful Degradation

```text
Resolution

Retrieval

Location

Materialisation

Availability
```

---

## Clarification

These behaviours are complementary.

They are not contradictory.

---

# D-7 ACA-08 Condition Closure

## Determination

The Authority determines that:

```text
ADR-C11

AR-02

AC-08-2
```

are resolved by this act.

---

## Consequence

ACA-08 Condition:

```text
AC-08-2
```

is closed.

---

# D-8 Tranche A Readiness Position

## Determination

No remaining architecture condition exists that prevents commencement of:

```text
Tranche A
```

activities authorised by:

```text
ACA-07
```

---

## Clarification

Any remaining concerns are implementation, technology, operational or future-tranche concerns.

---

# D-9 Final Readiness Review Authorisation

## Direction

A final readiness review shall be performed following execution of:

```text
ACA-09

ACA-10
```

and all associated reconciliation work.

---

## Purpose

Confirm alignment across:

```text
Shared Understanding

ADR Estate

Platform Decisions

Implementation Architecture

Authority Determinations
```

and verify that:

```text
No unresolved doctrinal conflicts remain.

No unresolved reconciliation actions remain.

No unresolved ownership conflicts remain.

No unresolved architecture conditions remain.
```

---

## Required Outcome

The review shall conclude with one of:

```text
Ready

Ready With Conditions

Not Ready
```

and provide the final recommendation regarding operational commencement of Tranche A.

---

# Authority Statement

The Authority determines:

```text
Discovery fails closed.

Visibility fails closed.

Governance fails closed.

Resolution may degrade.

Retrieval may degrade.
```

These positions are complementary and collectively define the Lattice Resolution Failure Doctrine.

---

# Expected Outcome

Successful execution of this act shall:

```text
Close AR-02.

Close ADR-C11.

Close AC-08-2.

Establish the authoritative
failure doctrine for Lattice.

Leave the programme with a
single remaining activity:

Final Tranche A Readiness Review.
```

## End Of Authority Determination
