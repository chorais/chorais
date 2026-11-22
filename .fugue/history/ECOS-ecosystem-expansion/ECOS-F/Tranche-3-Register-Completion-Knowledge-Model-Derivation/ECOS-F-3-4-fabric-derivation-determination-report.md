# ECOS-F:3:4
# D-4 — FABRIC Derivation & Determination Report

## Status

Execution Deliverable — Derivation and Determination Evidence

## Work Unit

```text
ECOS-F:3:4
F-B Governance, Trust, Bridge & FABRIC Cohort Derivation
```

## Scope Of This Report

Evidence for the mandated FABRIC positions:

```text
CCR-STAGE-40   FABRIC-FF-A   No-Derivation-Owed determination
CCR-STAGE-41   FABRIC-FF-B   Capability Advertisement Record
CCR-STAGE-42   FABRIC-FF-C   Membership Record
```

Register location:

```text
lattice/contracts/families/post-ratification-fabric.yaml
```

Ordering was honoured: FF-B (S41) was derived before FF-C (S42), because
the membership record references the advertisement record; the FF-A
determination (S40) was recorded in the mandated final position of the
ECOS-F:3:4 sequence.

---

# CCR-STAGE-40 — FABRIC-FF-A — Determination

## Owning Record

```text
ADR-0142 — Fabric Identity and Capability Advertisement, D-8
```

## Determination

```text
No-Derivation-Owed
```

ADR-0142 D-8 grants FF-A fabric **identity semantics only**: identity
constructs (fabric identity, node identity) consumed by FF-B, FF-C and
every estate-scoped surface. No stored record class is ratified, no field
surface exists to derive, and no future derivation obligation attaches.

## Recorded Outcome

```text
Status:        determined-no-derivation
field_derivation: not-applicable
Destination:   CCR-STAGE-40 closed as determined
IC-1 coverage: satisfied by determination, not by derivation
```

Nothing silently lapses: the determination is an explicit register status,
carried in the family file, the register amendment record, the generated
manifest/crosswalk prose and the results artefacts.

---

# CCR-STAGE-41 — FABRIC-FF-B — Capability Advertisement Record

## Owning Record

```text
ADR-0142 — Fabric Identity and Capability Advertisement, D-8
```

Owning determinations: **D-8** (Capability Advertisement Record structure
transcribed verbatim — Advertisement Id, Fabric Id, Node Id, Advertised
Capabilities, Advertisement State, Provenance, Metadata); **D-2** (closed
five-capability set — Knowledge Stewardship, Synaptic, Discovery,
Understanding, Mesh Re-Evaluation — transcribed verbatim); **F9-FC9**
(whole-MCD granularity resolution).

**Register correction disclosed:** the staged entry recorded ADR-0143 as
the owning ADR; the record grant is ADR-0142 D-8. The register entry has
been corrected and the correction is recorded in the register amendment
record (D-5). No contract content changed — this is a provenance
correction, not an amendment of ratified material.

## Classification

```text
Grade: full
```

ADR-0142 D-8 transcribes the record structure verbatim.

## Derived Field Surface

```text
Advertisement Id          Identifier         exactly-one   IR-1 identity
Fabric Id                 Identifier         exactly-one   FF-A identity scalar
Node Id                   Identifier         exactly-one   FF-A identity scalar
Advertised Capabilities   Sequence (enum)    exactly-one   verbatim D-2 set, subset rule
Advertisement State       ClosedEnumValue    exactly-one   verbatim [Active, Withdrawn]
Provenance                StructuredRecord   exactly-one   automation-provenance discipline
Metadata                  Metadata           exactly-one   operational only (D-8 Metadata row)
```

**FF-A note:** Fabric Id and Node Id carry FF-A identity scalars — a
structural consequence of FF-A having no stored record class (see the
determination above), not an omission.

## Derived Invariants

```text
INV-1  whole-MCD granularity — never per-artefact (F9-FC9)
INV-2  never silently empty — empty capability set exists only as a recorded withdrawal event (D-8)
INV-3  state changes are recorded acts, never silent replacement (D-8)
INV-4  fabric participation record, not a governance record (D-8)
INV-5  lifecycle mechanics are FF-C's, not this surface's (ADR-0143 D-9)
INV-6  single canonical identity (IR-1)
```

---

# CCR-STAGE-42 — FABRIC-FF-C — Membership Record

## Owning Record

```text
ADR-0143 — Membership, D-9
```

Owning determinations: **D-9** (Membership Record structure transcribed
verbatim — Membership Record Id, Fabric Id, Node Id, Membership State,
Advertisement Reference, Provenance, Metadata; one record per
(Fabric Id, Node Id); lease is not a contract class; advertisement
lifecycle discharged here); **D-2** (closed seven-state membership set —
Joining, Operating, Sleeping, Dormant, Unreachable, Retiring, Retired —
transcribed verbatim; silence-is-not-retirement; standing persists across
planned withdrawal, dormancy and unreachability; membership is not trust,
visibility, placement or authority).

## Classification

```text
Grade: full
```

ADR-0143 D-9 transcribes the record structure verbatim.

## Derived Field Surface

```text
Membership Record Id    Identifier         exactly-one   IR-1 identity
Fabric Id               Identifier         exactly-one   FF-A identity scalar
Node Id                 Identifier         exactly-one   FF-A identity scalar
Membership State        ClosedEnumValue    exactly-one   verbatim D-2 seven-state set
Advertisement Reference RecordReference    exactly-one   → FABRIC-FF-B
Provenance              StructuredRecord   exactly-one   recorded-not-enumerated
Metadata                Metadata           exactly-one   operational/carrying only
```

**Newly crystallised typed edge (1):** Advertisement Reference →
FABRIC-FF-B. The membership record references the advertisement it
carries forward; advertisement lifecycle mechanics are discharged here
(ADR-0143 D-9).

## Derived Invariants

```text
INV-1  one record per (Fabric Id, Node Id) (D-9)
INV-2  membership is not capability advertisement (D-9)
INV-3  silence is not retirement — lease expiry never terminates (D-2)
INV-4  standing persists across planned withdrawal, dormancy, unreachability (D-2)
INV-5  state changes are recorded acts, never silent (D-2, D-9)
INV-6  membership is not trust, visibility, placement or authority (D-2)
INV-7  the lease is not contract grade (D-9)
INV-8  single canonical identity (IR-1)
```

---

## OBS-2 — FF-/FABRIC Prefix Collision (AC17)

The prefix collision between ADR-0142/0143 fabric-family labels (`FF-`)
and ADR-0140 family F-F is explicitly treated, not silently ignored:

```text
Treatment:  recorded in the family-file header label-discipline note
            (already present; verified intact after amendment)
Routing:    routed to IC-2 (CC-4 Naming Flags) review — ECOS-F:3:4 does
            not rename any label and does not resolve the collision
            itself
Boundary:   no label was renamed; no unrelated family was touched
```

This satisfies AC17 by explicit treatment and routing; resolution remains
an IC-2 review outcome, not a derivation act.

---

## Cohort Totals

Counted from the register source (not estimated):

```text
Fields:        14   (FF-B 7, FF-C 7)
Invariants:    14   (FF-B 6, FF-C 8)
Closed enums:  3 verbatim (Advertised Capabilities, Advertisement State, Membership State)
Derived enums: 0
Typed edges:   1 newly crystallised (FF-C Advertisement Reference → FABRIC-FF-B)
Determinations: 1 (FF-A No-Derivation-Owed)
```

---

## End Of FABRIC Derivation & Determination Report
