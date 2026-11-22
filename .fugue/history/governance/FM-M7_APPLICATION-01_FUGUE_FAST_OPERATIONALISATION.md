# Methodology Application Record — FM-M7-APPLICATION-01 Fugue-Fast Operationalisation

```text
Status:   ADOPTED — ACTIVE (per the record's Final Determination, issued
          verbatim by the Authority; recorded as issued).

Type:     Methodology Application Record
Parent:   FM-M7 — Fugue-Fast Operational Model
          (FM-M7_FUGUE_FAST_OPERATIONAL_MODEL.md, recorded 2026-11-22)
```

**Record ID:** FM-M7-APPLICATION-01 (Fugue-Fast Operationalisation)
**Series:** Fugue Model methodology amendments (FM-M series) — application records
**Recorded:** 2026-11-22
**Authority source:** Programme Authority (Tech Lead) — record supplied verbatim in session 2026-11-22 and recorded below in full.

**Placement:** `.fugue/history/governance/` — persistent governance record, application sibling of the parent directive record `FM-M7_FUGUE_FAST_OPERATIONAL_MODEL.md`. This record reproduces the application record verbatim; it adds no interpretation, amendment, or application beyond what the record itself authorises.

**Standing of this record:** the record text below is the authoritative record of the FM-M7-APPLICATION-01 determination as issued. It operationalises FM-M7 by defining how Fugue-Fast is used (application rules AF-1..AF-8, compliance rules FC-1..FC-5, compression report CR-1..CR-5, conformance test) and authorises initial operational adoption for ECOS-F:7 and successor ECOS-F tranches where DM eligibility is demonstrated. Per the record's own Authority Intent, Fugue skills continue to operate using pre-FM-M7 patterns — this record establishes the operational semantics as a governance overlay; no skill file is modified by this recording act, and no programme state changes.

**Consistency verification (recording-time):**

- **AF-1 legacy pattern matches recorded practice (Fact):** the ECOS-F:7 opening consumed exactly the legacy packaging the record describes — `ECOS-F/ECOS-F-7-R-01-commission-authority-act.md` + `ECOS-F/ECOS-F-7-R-01-acceptance-determination-authority-act.md` (Readiness Review + acceptance) and `ECOS-F/ECOS-F-7-C-01-commission-authority-act.md` + `ECOS-F/ECOS-F-7-C-01-acceptance-determination-authority-act.md` (Charter Evaluation + acceptance), each a separate authority act. RC-01 would compress this to one evaluation + one acceptance act. Verified against the act records directly.
- **Parent directive exists and is ACTIVE (Fact):** `FM-M7_FUGUE_FAST_OPERATIONAL_MODEL.md` (recorded 2026-11-22, ADOPTED/ACTIVE per its Final Determination). The application record's DM-1/DM-2/DM-3 citations resolve to that parent's Decision Matrix.
- **Protected activities unchanged (Fact):** AF-6 restates FM-M7 NC-1..NC-4 / DM-4..DM-6 verbatim in effect — certification, independent validation, closure determination and repository truth verification remain non-compressible; consistent with Governance Core GP-5/GP-6/GP-7 postures and the parent directive's FF-4..FF-6.
- **Initial Operational Adoption scope (Fact):** ECOS-F:7 is currently the active ECOS tranche (`.fugue/state/ecos/tranche-map.md` tranche header; registry refresh 40) — the authorised adoption target exists and is live. This authorisation creates no programme state change and triggers no registry write (registry discipline R-2).
- No contradiction between this record and the parent directive or the Governance Core was found at recording time.

---

## Verbatim Record

# FM-M7-APPLICATION-01
# Fugue Methodology Application Record
## Fugue-Fast Operationalisation

### Record Classification

```text
FM-M7-APPLICATION-01
```

### Status

```text
ACTIVE
```

### Parent Directive

```text
FM-M7
Fugue-Fast Operational Model
```

### Authority Class

```text
Methodology Application Record
```

### Purpose

Operationalise:

```text
FM-M7
```

within the Fugue governance process.

This application record defines:

```text
How Fugue-Fast Is Used
```

It does not redefine:

```text
What Fugue-Fast Is
```

which remains governed exclusively by:

```text
FM-M7
```

---

# Authority Intent

The Authority records that:

```text
FM-M7
```

authorised governance compression through:

```text
Compressed Packaging
```

while preserving:

```text
Governance
Certification
Validation
Repository Truth
```

The Authority further records that:

```text
Fugue Skills
Fugue Tranche Reviews
Work-Unit Governance
```

continue to operate using pre-FM-M7 patterns.

This application record therefore establishes the operational semantics required to apply:

```text
FM-M7
```

consistently.

---

# Operational Principle

## OP-1

Fugue-Fast changes:

```text
Authority Packaging
```

It does not change:

```text
Evidence Obligations
```

```text
Certification Obligations
```

```text
Validation Obligations
```

```text
Closure Obligations
```

---

# Application Rule AF-1
## RC-01 Combined Readiness & Charter Evaluation

### Legacy Pattern

```text
R-01
Readiness Review
```

↓

```text
R-01 Acceptance
```

↓

```text
C-01
Charter Evaluation
```

↓

```text
C-01 Acceptance
```

### Fugue-Fast Pattern

```text
RC-01
Readiness & Charter Evaluation
```

↓

```text
RC-01 Acceptance
```

### Mandatory Contents

The combined activity shall still include:

```text
Readiness Assessment
```

```text
Risk Assessment
```

```text
Governance Assessment
```

```text
Inheritance Assessment
```

```text
Scope Assessment
```

```text
Charter Assessment
```

```text
Conditions Matrix
```

### Authority Requirement

The activity must explicitly evaluate:

```text
DM-1
```

before compression is allowed.

---

# Application Rule AF-2
## Combined Acceptance & Successor Commission

### Legacy Pattern

```text
Work Unit Submission
```

↓

```text
Disposition Review
```

↓

```text
Acceptance Determination
```

↓

```text
Successor Commission
```

### Fugue-Fast Pattern

```text
Disposition Review
```

↓

```text
Combined Acceptance &
Successor Commissioning Act
```

### Preconditions

The following must be true:

```text
No Blockers
```

```text
Successor Path Known
```

```text
DM-2 Passes
```

### Deliverable Requirement

The implementation submission must include:

```text
Successor Readiness Assessment
```

```text
Dependency Assessment
```

```text
Commission Recommendation
```

---

# Application Rule AF-3
## Establishment Absorption

### Legacy Pattern

```text
:0 Establishment
```

↓

```text
:1 Implementation
```

### Fugue-Fast Pattern

```text
:1
```

containing:

```text
Planning Validation
```

and:

```text
Implementation
```

as separately dispositioned sections.

### Preconditions

```text
DM-3 Passes
```

and:

```text
No New Governance Area
```

and:

```text
No New Architectural Domain
```

### Required Preserved Outputs

```text
Ownership Validation
```

```text
Inheritance Validation
```

```text
Certification Planning
```

```text
Execution Planning
```

remain mandatory.

---

# Application Rule AF-4
## Mandatory Decision-Matrix Citation

Every use of Fugue-Fast shall explicitly cite:

```text
DM-1
```

```text
DM-2
```

```text
DM-3
```

or another relevant FM-M7 decision matrix rule.

Authority acts shall include:

```text
Fugue-Fast Eligibility Assessment
```

when compression is applied.

---

# Application Rule AF-5
## Compression Report

Every compressed activity shall record:

### CR-1

What was compressed.

### CR-2

Why compression was permitted.

### CR-3

Which DM rule authorised compression.

### CR-4

Which assurance activities remained unchanged.

### CR-5

Verification that evidence obligations were preserved.

---

# Application Rule AF-6
## Protected Activities

The following remain non-compressible:

```text
Certification
```

```text
Independent Validation
```

```text
Closure Determination
```

```text
Repository Truth Verification
```

Any attempt to compress these activities shall be treated as:

```text
Methodology Non-Conformance
```

---

# Application Rule AF-7
## Fast-Track Work-Unit Model

Where authorised by:

```text
FM-M7
```

and:

```text
DM-2
```

an implementation sequence may operate as:

```text
Submission
```

↓

```text
Acceptance
+
Successor Commission
```

↓

```text
Next Execution
```

without a separate successor-commissioning cycle.

Certification, Validation and Closure remain separate.

---

# Application Rule AF-8
## Repository Truth Preservation

A compressed authority path shall never be permitted to bypass:

```text
Repository Truth
```

requirements.

If compression would reduce:

```text
Traceability
```

```text
Evidence Quality
```

```text
Certification Quality
```

```text
Validation Quality
```

then:

```text
Fugue-Fast is prohibited.
```

---

# Compliance Rules

## FC-1

Every Fugue-Fast activity must be auditable.

---

## FC-2

Every Fugue-Fast activity must remain independently certifiable.

---

## FC-3

Every Fugue-Fast activity must preserve repository truth.

---

## FC-4

Every Fugue-Fast activity must preserve:

```text
Schema ≠ Governance
```

```text
Engines Propose
Governance Decides
```

```text
Trust Never Cached
```

```text
Visibility Evaluated At Access
```

---

## FC-5

Every Fugue-Fast activity must be reversible to its equivalent:

```text
Full Fugue
```

representation.

---

# Initial Operational Adoption

The Authority authorises Fugue-Fast for:

```text
ECOS-F:7
```

and successor ECOS-F tranches where:

```text
DM Eligibility
```

has been demonstrated.

The first preferred applications are:

```text
RC-01
```

and:

```text
Acceptance + Successor Commission
```

compression.

---

# Conformance Test

A Fugue-Fast activity is compliant if:

```text
Evidence Produced
=
Evidence Produced
```

under both:

```text
Full Fugue
```

and:

```text
Fugue-Fast
```

If not:

```text
Compression Fails.
```

---

# Application Determination

The Authority determines:

```text
FM-M7
```

to be operationally complete through:

```text
FM-M7-APPLICATION-01
```

The directives and decision matrix are now actionable.

---

# Final Determination

**FM-M7-APPLICATION-01 — ADOPTED.**

**Status:** ACTIVE.

**Parent Directive:** FM-M7.

**Authority Effect:** Operationalisation of Fugue-Fast.

**Governance Assurance:** Unchanged.

**Certification / Validation / Closure Independence:** Preserved.

**Primary Objective:** Fewer Authority Turns, Identical Assurance.
