# ECOS-F:3:4
# D-1 — Governance Derivation Report

## Status

Execution Deliverable — Derivation Evidence

## Work Unit

```text
ECOS-F:3:4
F-B Governance, Trust, Bridge & FABRIC Cohort Derivation
```

## Scope Of This Report

Field-level derivation evidence for the mandated first class:

```text
CCR-STAGE-8   FB-GOVERNANCE-RECORDS
```

Register location:

```text
lattice/contracts/families/fb-governance-trust-bridge.yaml
```

---

# CCR-STAGE-8 — FB-GOVERNANCE-RECORDS

## Owning Record

```text
ADR-0124 — Governance
```

Owning surfaces: the closed **authority-class set** (Acceptance, Review,
Approval, Escalation, Replay, Evolution), the closed **governing-instrument
set** (Visibility, Promotion, Challenge, Delegation), the **role model**
(Knowledge Curator, Reviewer, Approver, Collection Owner, Governance
Officer, Administrator), the **provenance attribution names** (Approved By,
Rejected By, Reviewed By, Escalated By, Challenged By) and the **audit-tier
set** (No Audit, Basic Audit, Governed Audit, Regulated Audit) — all
transcribed verbatim.

Persistence grounding: **ADR-0136 D-3** lifecycle-records row and **D-4**
governance and authority record persistence — governance act records persist
as governance records of the acts themselves (the R-2 pattern, ADR-0129),
never ephemeral.

Dependency position: first class in the mandated ECOS-F:3:4 order. Its
lifecycle dependencies (S15/S16) were discharged beforehand by ECOS-F:3:3.

## Classification

```text
Grade: derived-doctrine
```

Honest grading disclosure: ADR-0124 ratifies no stored record table. The
field surface therefore derives from the ratified authority-class,
instrument, role, attribution and audit-tier taxonomies with the ADR-0136
D-3/D-4 persistence posture. Every field is traceable to a cited
determination; no field is introduced beyond those surfaces (no inference,
no architectural preference). The `derived-doctrine` grade label is
introduced by this work unit to distinguish this honest position from the
`full` grade used where the owning determination transcribes a record
structure verbatim.

## Derived Field Surface

```text
Id                     Identifier         exactly-one   IR-1 identity
Governance Act         StructuredRecord   exactly-one   the act itself (R-2)
Authority Class        ClosedEnumValue    exactly-one   6 values, verbatim
Governing Instrument   ClosedEnumValue    exactly-one   4 values, verbatim
Roles                  Sequence (enum)    exactly-one   6 roles, verbatim
Attribution            StructuredRecord   exactly-one   F:7.9 attribution names
Audit Tier             ClosedEnumValue    exactly-one   4 values, verbatim
Act Recorded At        TemporalInstant    exactly-one   recorded, never ambient
Metadata               Metadata           exactly-one   operational/carrying only
```

All four enum surfaces carry recorded `enum_authority` citations; no
enumeration was introduced without verbatim inline ratified authority.

## Derived Invariants

```text
INV-1  persists as a governance record of the act (R-2; ADR-0136 D-3, D-4)
INV-2  exempt from lifecycle observation (ADR-0136 D-1 exemption)
INV-3  all four taxonomies closed; AB-05 for bridge consumers
INV-4  records, never exercises — no executable consequence
INV-5  attribution and roles are provenance, never authority grants
INV-6  single canonical identity (IR-1)
```

## Observations

```text
OBS-4: none recorded for this class.
```

The FB-GOVERNANCE-RECORDS staged deferral note (Governance Runtime excluded,
TA-01 D-7) remains true and unchanged: derivation defines the contract
surface; no governance runtime was implemented.

---

## End Of Governance Derivation Report
