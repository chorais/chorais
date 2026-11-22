# ECOS-F:3:4
# D-2 — Trust Derivation Report

## Status

Execution Deliverable — Derivation Evidence

## Work Unit

```text
ECOS-F:3:4
F-B Governance, Trust, Bridge & FABRIC Cohort Derivation
```

## Scope Of This Report

Field-level derivation evidence for the mandated trust classes:

```text
CCR-STAGE-9    FB-TRUST-POSTURE-RECORD
CCR-STAGE-10   FB-ALIGNMENT-RECORD
CCR-STAGE-11   FB-TRUST-EVENT-RECORDS
```

Register location:

```text
lattice/contracts/families/fb-governance-trust-bridge.yaml
```

Ordering was honoured: S9 → S10 → S11, after S8, per the mandated
ECOS-F:3:4 sequence.

---

# CCR-STAGE-9 — FB-TRUST-POSTURE-RECORD

## Owning Record

```text
ADR-0134 — Trust Posture
```

Owning determinations: **D-2** (trust taxonomy and trust doctrine —
non-transitivity, fail-closed evaluation as None, no-direct-write,
governance-metadata-never-artefact-content, read-only crossing) and
**D-3** (Trust Posture Record structure transcribed verbatim: identity,
holder, subject, level, confidence, basis, lineage, status), with lineage
availability classes per the **ADR-0122** discipline (Full, Partial,
Unavailable).

## Classification

```text
Grade: full
```

ADR-0134 D-3 transcribes the record structure verbatim.

## Derived Field Surface

```text
Id                 Identifier         exactly-one   IR-1 identity
Holder             Identifier         exactly-one   FF-A identity scalar
Subject            Identifier         exactly-one   FF-A identity scalar
Trust Level        ClosedEnumValue    exactly-one   verbatim D-2 taxonomy
Trust Confidence   ConfidenceValue    exactly-one   ADR-0117 ordinal doctrine
Agreement Basis    StructuredRecord   exactly-one   agreement + governed events
Lineage            StructuredRecord   exactly-one   Full/Partial/Unavailable
Posture Status     ClosedEnumValue    exactly-one   derived, disclosed
Metadata           Metadata           exactly-one   operational/carrying only
```

**Divergence disclosure (recorded, resolved-to-record):** an ADR-0134
disposition-summary paraphrase renders the trust taxonomy as
`(None, Low, Moderate, High, Equivalent)`. The ratified **D-2 record body**
carries `(None, Limited, Moderate, Strong, Equivalent)`. Under the
divergence-resolves-to-the-record rule (ADR-0140 D-11), the register
transcribes the D-2 body verbatim and the divergence is recorded in the
field's `enum_authority` note.

**Derived enum disclosure:** the D-3 status field is not enumerated
verbatim. `Posture Status` derives `[Active, Suspended, Terminated]` from
the D-8 event doctrine (suspension events exist; termination is terminal).
Disclosed as a derived structural choice under the ECOS-F:3:3 precedent.

**FF-A note:** Holder and Subject carry FF-A identity scalars. FF-A has no
stored record class (ADR-0142 D-8; see D-4 determination), so the fields
carry identity values rather than typed references. This is a structural
consequence of the ratified identity discipline, not an omission.

## Derived Invariants

```text
INV-1  trust is not transitive (D-2; ADR-0135 D-5)
INV-2  fail-closed evaluation as None (D-2)
INV-3  no direct write — posture changes only through recorded events (D-8)
INV-4  governance metadata is never artefact content (D-2)
INV-5  read-only crossing — trust is estate-scoped, never transferable (D-2; ADR-0135 D-6)
INV-6  single canonical identity (IR-1)
```

---

# CCR-STAGE-10 — FB-ALIGNMENT-RECORD

## Owning Record

```text
ADR-0134 — Trust Posture
```

Owning determinations: **D-7** (Alignment Record structure transcribed
verbatim: identity, parties, level, basis, mappings, agreement, lineage,
status) and **D-2** (alignment level names verbatim — Level 0 No Trust /
Level 1 Governance Equivalence / Level 2 Governance Mapping / Level 3
Governance Negotiation; alignment-is-not-merger; Level 0 denies entirely;
per-fabric holding with no canonical joint record; Level 2 mappings typed,
scoped, directed).

## Classification

```text
Grade: full
```

ADR-0134 D-7 transcribes the record structure verbatim.

## Derived Field Surface

```text
Id                  Identifier         exactly-one   IR-1 identity
Parties             Sequence           exactly-one   exactly two FF-A identities
Alignment Level     ClosedEnumValue    exactly-one   verbatim D-2 level names
Basis               ClosedEnumValue    exactly-one   verbatim D-7 set
Mappings            StructuredRecord   exactly-one   Level-2-only populated
Agreement Anchor    StructuredRecord   exactly-one   recorded anchor, evidence only
Lineage             StructuredRecord   exactly-one   Full/Partial/Unavailable
Alignment Status    ClosedEnumValue    exactly-one   derived, disclosed
Metadata            Metadata           exactly-one   operational/carrying only
```

**Derived enum disclosure:** `Alignment Status` derives
`[Active, Suspended, Terminated]` from the ADR-0134 doctrine (D-8
termination terminal). Disclosed as a derived structural choice under the
ECOS-F:3:3 precedent.

**Agreement Anchor note:** the anchor is recorded content (agreement
identity, parties, scope), typed as StructuredRecord. A typed
RecordReference surface crystallises when consuming capability work is
commissioned; no cross-family typed edge was crystallised here without
ratified authority.

## Derived Invariants

```text
INV-1  alignment is not merger (D-2)
INV-2  Level 0 denies entirely (D-2)
INV-3  held per fabric — no canonical joint record (D-2)
INV-4  mappings only at Level 2; typed, scoped, directed (D-7)
INV-5  the agreement anchor is evidence, never authority transfer (D-2; ADR-0135 D-4)
INV-6  single canonical identity (IR-1)
```

---

# CCR-STAGE-11 — FB-TRUST-EVENT-RECORDS

## Owning Record

```text
ADR-0134 — Trust Posture
```

Owning determinations: **D-8** — closed five-class event taxonomy
(Established, Reassessed, Adjusted, Suspended, Terminated) transcribed
verbatim; co-occurrence discipline (an Adjusted event never stands alone; a
Terminated event is terminal; every event records its own outcome and
provenance; at least one event exists); evidence classes; no-direct-write;
fail-closed evaluation; analytics output never evidence (DA-FC1); symmetry
never presumed.

## Classification

```text
Grade: derived-doctrine
```

Honest grading disclosure: D-8 ratifies the event taxonomy and
co-occurrence discipline but transcribes no stored record table. The field
surface derives from the ratified event doctrine; every field is traceable
to a cited determination.

## Derived Field Surface

```text
Id                  Identifier         exactly-one   IR-1 identity
Event Class         ClosedEnumValue    exactly-one   verbatim D-8 taxonomy
Subject Posture     RecordReference    exactly-one   → FB-TRUST-POSTURE-RECORD
Event Basis         StructuredRecord   exactly-one   ratified evidence classes
Outcome             StructuredRecord   exactly-one   event's own outcome
Provenance          StructuredRecord   exactly-one   recorded-not-enumerated
Event Recorded At   TemporalInstant    exactly-one   R-2 recorded-act posture
Metadata            Metadata           exactly-one   operational/carrying only
```

**Newly crystallised typed edge:** `Subject Posture` →
`FB-TRUST-POSTURE-RECORD`. Trust events reference the posture they move;
no event writes a posture directly (D-8 no-direct-write).

## Derived Invariants

```text
INV-1  co-occurrence discipline (Adjusted never alone; Terminated terminal; own outcome+provenance; at-least-one)
INV-2  no direct write — events are the only posture-change path (D-8)
INV-3  analytics output is never evidence (DA-FC1)
INV-4  symmetry never presumed (D-2)
INV-5  event taxonomy closed — no sixth class (D-8; ADR-0135 D-11)
INV-6  single canonical identity (IR-1)
```

---

## Cohort Totals

Counted from the register source (not estimated):

```text
Fields:        26   (S9 9, S10 9, S11 8)
Invariants:    18   (S9 6, S10 6, S11 6)
Closed enums:  4 verbatim (Trust Level, Alignment Level, Basis, Event Class)
               2 derived, disclosed (Posture Status, Alignment Status)
Typed edges:   1 newly crystallised (S11 Subject Posture → FB-TRUST-POSTURE-RECORD)
```

---

## End Of Trust Derivation Report
