# COMMISSIONING ACT
## AL3-WP-2-COMMISSION-01

**Programme:** DEMO-ALIGNMENT

**Tranche:** DEMO-AL:3 Runtime Alignment

**Work Package:** AL3-WP-2 Runtime Alignment Corrections

**Authority Basis:**
- AD-DEMO-AL3-OPEN-01
- AD-AL3-WP1-REVIEW-01 【1-dc5b50】
- AD-AL3-WP1-REVIEW-01-A1
- AL3-WP1-CAPABILITY-INVENTORY.md 【2-a2e31d】
- AL3-WP1-RUNTIME-MAP.md 【3-300260】
- AL3-WP1-RISK-REGISTER.md 【4-ac4bd6】
- AL3-WP1-AUTHORITY-QUESTIONS.md 【5-3d5320】
- DA-P1 Truthfulness
- FM-M7 Fugue-Fast Methodology

**Status:** COMMISSIONED

---

# 1. Purpose

AL3-WP-1 established:

```text
What exists

What executes

What is demonstrated

What is misaligned
```

AL3-WP-2 exists to execute the authority rulings arising from that
inventory.

The work package shall:

```text
Correct alignment defects

Improve runtime truthfulness

Classify authority surfaces

Preserve capability

Preserve historical estate
```

It shall not:

```text
Delete capability

Reduce platform scope

Destroy historical estate

Perform unauthorised redesign
```

---

# 2. Governing Principles

In addition to DA-P1:

```text
AL3-P1 .. AL3-P14
```

are binding.

Particular emphasis is placed upon:

```text
AL3-P6  No Deletion Authority

AL3-P7  Mandatory Archive Routing

AL3-P8  Capability Preservation Test

AL3-P12 Capability Non-Regression Gate

AL3-P14 Completion over Retrenchment
```

Any conflict shall be resolved in favour of:

```text
Preservation
Completion
Truthfulness
```

in that order.

---

# 3. Execution Tracks

AL3-WP-2 shall execute four parallel tracks.

---

# TRACK A
## Identity & Authority Alignment

### Purpose

Resolve authority-surface defects identified by WP-1.

---

### Scope

R-01
R-02
R-03
R-17

【4-ac4bd6】【5-3d5320】

---

### Required Outcomes

#### A-1

Classify:

```text
/auth/me
```

within the authoritative route-classification model.

---

#### A-2

Apply Q1 classify-or-archive determination to:

```text
/ws/presence
/ws/observability
/ws/registry
/ws/cluster
```

If retained:

```text
classified
RBAC-gated
WS-3 aligned
```

If not retained:

```text
archive/DEMO-ALIGNMENT/
```

with AL3-P7 and AL3-P13 compliance.

---

#### A-3

Correct cluster-proxy authority-path deficiencies.

---

# TRACK B
## Runtime Truthfulness Corrections

### Purpose

Align runtime outputs with runtime reality.

---

### Scope

R-08
R-11
R-12
R-13

【4-ac4bd6】

---

### Required Outcomes

#### B-1

Presence hardcoded values replaced with:

```text
Runtime Value
or
Truthful Unknown
```

as appropriate.

---

#### B-2

Presence GET routes cease unintended mutation-on-read behaviour.

---

#### B-3

Registry convergence presentation is aligned with actual evidence.

---

#### B-4

Error surfaces preserve intended response fidelity.

---

### Constraint

No fabricated producer may be introduced.

Unknown remains preferable to invention.

---

# TRACK C
## Narrative Alignment Corrections

### Purpose

Reduce narrative inflation while preserving strategic capability.

---

### Scope

R-05
R-09
R-10
R-16
R-21

【4-ac4bd6】【5-3d5320】

---

### Required Outcomes

Correct:

```text
Ghost commands

Dead flags

Visualisation documentation

CLI authentication guidance

Join semantics

Shutdown semantics

Echo-only command wording
```

---

### Constraint

Narrative corrections shall:

```text
Lower claims to evidence
```

but shall not:

```text
Declare future capability impossible

Remove capability ambition

Reclassify intended capability as abandoned
```

---

# TRACK D
## Archive & Preservation Actions

### Purpose

Execute archive-class dispositions arising from WP-1.

---

### Scope

Q1 archive candidates

R-20 housekeeping candidates

Any successor archive disposition generated during WP-2

【4-ac4bd6】【5-3d5320】

---

### Mandatory Archive Record

Every archived estate shall include:

```text
Original Location

Archive Location

Ownership History

Authority Chain

Disposition Rationale

Restoration Instructions

Capability Impact Assessment
```

per AL3-P13.

---

### Prohibition

```text
DELETE = PROHIBITED
```

No archive action may result in destruction.

---

# 4. Explicit Non-Scope

The following remain out of scope for AL3-WP-2:

```text
CLI governed-token implementation

Chord evidence parity implementation

New SPA consumers

Chaos recovery

Stress recovery

Runtime capability expansion
```

These are successor capability candidates.

---

# 5. Capability Ledger

Every WP-2 action shall produce:

```text
Capability Before

Capability After

Net Change
```

classified as:

```text
IMPROVED

UNCHANGED

REDUCED
```

---

## Authority Constraint

A finding of:

```text
REDUCED
```

cannot be accepted under delegated authority.

Such a finding shall trigger authority review.

---

# 6. Deliverables

```text
AL3-WP2-IDENTITY-ALIGNMENT.md

AL3-WP2-TRUTHFULNESS-CORRECTIONS.md

AL3-WP2-NARRATIVE-CORRECTIONS.md

AL3-WP2-ARCHIVE-REGISTER.md

AL3-WP2-CAPABILITY-LEDGER.md

AL3-WP2-ACCEPTANCE.md

AL3-WP2-COMPLETION.md
```

---

# 7. Acceptance Criteria

## AL3-WP2-AC-1

All Q1 archive-or-classify dispositions completed.

---

## AL3-WP2-AC-2

Identity-plane classification questions resolved.

---

## AL3-WP2-AC-3

Truthful-unknown remediations completed where authorised.

---

## AL3-WP2-AC-4

Narrative-correction batch completed.

---

## AL3-WP2-AC-5

Every archive action satisfies:

```text
AL3-P7
AL3-P13
```

requirements.

---

## AL3-WP2-AC-6

No source deletion performed.

---

## AL3-WP2-AC-7

No historical estate destroyed.

---

## AL3-WP2-AC-8

No fabricated producer introduced.

---

## AL3-WP2-AC-9

No capability ledger entry records:

```text
REDUCED
```

without explicit authority approval.

---

## AL3-WP2-AC-10

Authority-path corrections preserve or improve runtime security posture.

---

## AL3-WP2-AC-11

The runtime-alignment inventory can be updated such that every corrected
item demonstrates a measurable improvement in alignment.

---

# 8. Completion Criteria

AL3-WP-2 shall be considered complete only when:

### CC-1

All Acceptance Criteria pass.

---

### CC-2

Capability ledger completed.

---

### CC-3

Archive register completed.

---

### CC-4

All Q1, Q4 and Q5 rulings have been fully executed.

---

### CC-5

Q2, Q3 and Q7 capability candidates have been formally routed and
recorded for successor authority consideration.

---

### CC-6

No unresolved HIGH-risk item remains within WP-2 scope.

---

### CC-7

The executor can demonstrate:

```text
Post-WP2 Capability
>=
Pre-WP2 Capability
```

with supporting ledger evidence.

---

### CC-8

The Authority can conclude:

```text
The estate is more truthful,
more aligned,
and no less capable
than when WP-2 opened.
```

---

# 9. FM-M7 Completion Authority

Upon successful satisfaction of:

```text
AC-1 through AC-11

and

CC-1 through CC-8
```

the executor may record:

```text
AL3-WP-2 = COMPLETE
```

under delegated authority.

Any REDUCED capability finding immediately suspends delegated closure
authority and returns the matter to Authority review.

---

**DETERMINATION:** APPROVED

**WORK PACKAGE:** OPEN

**NEXT AUTHORITY EVENT:**
AL3-WP-2 Completion Review

---
END OF ACT
