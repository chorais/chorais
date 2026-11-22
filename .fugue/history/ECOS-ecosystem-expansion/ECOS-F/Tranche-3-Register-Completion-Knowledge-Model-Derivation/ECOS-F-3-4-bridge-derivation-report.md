# ECOS-F:3:4
# D-3 — Bridge Derivation Report

## Status

Execution Deliverable — Derivation Evidence

## Work Unit

```text
ECOS-F:3:4
F-B Governance, Trust, Bridge & FABRIC Cohort Derivation
```

## Scope Of This Report

Field-level derivation evidence for the mandated bridge classes:

```text
CCR-STAGE-12   FB-BRIDGE-LATTICE-AGREEMENT
CCR-STAGE-13   FB-BRIDGE-PER-LEG-POSTURE-RECORDS
CCR-STAGE-14   FB-BRIDGE-GOVERNANCE-AND-LIFECYCLE-RECORDS
```

Register location:

```text
lattice/contracts/families/fb-governance-trust-bridge.yaml
```

Ordering was honoured: S12 → S13 → S14, after the trust cohort, per the
mandated ECOS-F:3:4 sequence.

---

# CCR-STAGE-12 — FB-BRIDGE-LATTICE-AGREEMENT

## Owning Record

```text
ADR-0135 — Bridges
```

Owning determinations: **D-3** (four-state closed ownership-posture set —
Owned By Organisation A, Owned By Organisation B, Jointly Managed, Neutral
Third Party — transcribed verbatim; joint deadlock fails closed); **D-4**
(bridge governance consumes ADR-0124 unchanged, estate-scoped, no new
class or instrument — AB-05); **D-10** (failure, suspension, withdrawal
fail closed; termination never invalidates imported knowledge; replacement
is a new relationship with no inheritance); **D-11** (four-stage lifecycle
model; retirement terminal).

## Classification

```text
Grade: derived-doctrine
```

Honest grading disclosure: ADR-0135 ratifies the ownership-posture set and
governance doctrine but transcribes no stored agreement table. The field
surface derives from the ratified doctrine; every field is traceable to a
cited determination.

## Derived Field Surface

```text
Id                        Identifier         exactly-one   IR-1 identity
Ownership Posture         ClosedEnumValue    exactly-one   verbatim D-3 set
Governance Arrangements   StructuredRecord   exactly-one   ADR-0124 unchanged (AB-05)
Exchange Policies         StructuredRecord   exactly-one   exchange expectations
Party Estates             Sequence           exactly-one   FF-A identity scalars
Lineage                   StructuredRecord   exactly-one   Full/Partial/Unavailable
Agreement Status          ClosedEnumValue    exactly-one   derived, disclosed
Metadata                  Metadata           exactly-one   operational/carrying only
```

**Derived enum disclosure:** `Agreement Status` derives
`[Active, Terminated]` from D-10/D-11 doctrine (all failure modes resolve
to relationship termination; retirement is terminal). Disclosed as a
derived structural choice under the ECOS-F:3:3 precedent.

## Derived Invariants

```text
INV-1  no bridge without an agreement (D-3)
INV-2  the ownership-posture set is closed — exactly four postures (D-3)
INV-3  joint deadlock fails closed (D-3)
INV-4  the agreement is evidence, never authority transfer (D-4)
INV-5  retirement is recorded, never silent; termination never invalidates imported knowledge (D-10)
INV-6  replacement is a new relationship with no inheritance (D-10)
INV-7  single canonical identity (IR-1)
```

---

# CCR-STAGE-13 — FB-BRIDGE-PER-LEG-POSTURE-RECORDS

## Owning Record

```text
ADR-0135 — Bridges
```

Owning determinations: **D-5** (per-leg posture graph — independent records
and independent evaluation per leg; no bridge-level aggregate posture;
non-transitivity; minimum four-leg posture graph; capability is per-leg);
**D-6** (two-boundary crossing); **D-10** (failure, suspension, withdrawal
fail closed). The per-leg carried surfaces are the ADR-0134 record
structures (FB-ALIGNMENT-RECORD, FB-TRUST-POSTURE-RECORD).

## Classification

```text
Grade: derived-doctrine
```

Honest grading disclosure: ADR-0135 ratifies the leg doctrine but
transcribes no stored record table. The field surface derives from the
ratified doctrine.

## Derived Field Surface

```text
Id                         Identifier         exactly-one   IR-1 identity
Leg Holder                 Identifier         exactly-one   FF-A identity scalar
Leg Counterparty           Identifier         exactly-one   FF-A identity scalar
Leg Alignment Record       RecordReference    exactly-one   → FB-ALIGNMENT-RECORD
Leg Trust Posture Record   RecordReference    exactly-one   → FB-TRUST-POSTURE-RECORD
Leg Agreement Anchor       RecordReference    exactly-one   → FB-BRIDGE-LATTICE-AGREEMENT
Leg Status                 ClosedEnumValue    exactly-one   derived, disclosed
Lineage                    StructuredRecord   exactly-one   Full/Partial/Unavailable
Metadata                   Metadata           exactly-one   operational/carrying only
```

**Newly crystallised typed edges (3):** Leg Alignment Record →
FB-ALIGNMENT-RECORD; Leg Trust Posture Record → FB-TRUST-POSTURE-RECORD;
Leg Agreement Anchor → FB-BRIDGE-LATTICE-AGREEMENT. Each grounds a ratified
doctrine requirement (per-leg carried surfaces; no-bridge-without-an-
agreement) with typed reference discipline (IR-4).

**Derived enum disclosure:** `Leg Status` derives
`[Active, Suspended, Terminated]` from D-10 with the ADR-0134 D-8
Terminated-terminal discipline. Disclosed as a derived structural choice
under the ECOS-F:3:3 precedent.

## Derived Invariants

```text
INV-1  no leg derives from another — independent records and evaluation (D-5)
INV-2  non-transitivity across the leg graph (D-5; ADR-0134 D-2)
INV-3  no bridge-level aggregate posture exists (D-5)
INV-4  capability is per-leg, never bridge-wide (D-5)
INV-5  the posture graph holds a minimum of four legs (D-5)
INV-6  crossing is a two-boundary act (D-6)
INV-7  single canonical identity (IR-1)
```

---

# CCR-STAGE-14 — FB-BRIDGE-GOVERNANCE-AND-LIFECYCLE-RECORDS

## Owning Record

```text
ADR-0135 — Bridges
```

Owning determinations: **D-4** (bridge governance consumes ADR-0124
unchanged; no new authority class or instrument — AB-05); **D-10**
(unavailability recorded distinctly from denial; termination never
invalidates imported knowledge; replacement is a new relationship;
fail-closed on failure, suspension, withdrawal); **D-11** (four-stage
lifecycle model — Establishment, Activation, Maintenance, Retirement —
transcribed verbatim; no sixth event class).

## Classification

```text
Grade: derived-doctrine
```

Honest grading disclosure: ADR-0135 ratifies the lifecycle stage model and
governance doctrine but transcribes no stored record table.

## Derived Field Surface

```text
Id                        Identifier            exactly-one   IR-1 identity
Bridge Estate             Identifier            exactly-one   FF-A identity scalar
Lifecycle Stage           ClosedEnumValue       exactly-one   verbatim D-11 set
Governing Act             StructuredRecord      exactly-one   ADR-0124 unchanged (AB-05)
Act Outcome               StructuredRecord      exactly-one   R-2 recorded act
Per-Leg Event Reference   RecordReferenceSet    exactly-one   → FB-TRUST-EVENT-RECORDS
Stage Recorded At         TemporalInstant       exactly-one   recorded, never ambient
Metadata                  Metadata              exactly-one   operational/carrying only
```

**Newly crystallised typed edge (1):** Per-Leg Event Reference →
FB-TRUST-EVENT-RECORDS. Bridge lifecycle transitions reference per-leg
trust events rather than introducing a new event family (D-11 no sixth
event class).

## Derived Invariants

```text
INV-1  no sixth event class — transitions record through governance acts and the per-leg event surface (D-11)
INV-2  no new authority class or instrument (AB-05, D-4)
INV-3  unavailability is recorded distinctly from denial (D-10)
INV-4  termination never invalidates imported knowledge (D-10)
INV-5  replacement is a new relationship with no inheritance (D-10)
INV-6  failure, suspension and withdrawal fail closed (D-10)
INV-7  single canonical identity (IR-1)
```

---

## Cohort Totals

Counted from the register source (not estimated):

```text
Fields:        25   (S12 8, S13 9, S14 8)
Invariants:    21   (S12 7, S13 7, S14 7)
Closed enums:  2 verbatim (Ownership Posture, Lifecycle Stage)
               2 derived, disclosed (Agreement Status, Leg Status)
Typed edges:   4 newly crystallised (3 at S13, 1 at S14)
```

---

## End Of Bridge Derivation Report
