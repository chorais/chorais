# ECOS-F:3:4
# D-5 — Register Amendment Record

## Status

Execution Deliverable — Register Change Evidence

## Work Unit

```text
ECOS-F:3:4
F-B Governance, Trust, Bridge & FABRIC Cohort Derivation
```

## Amendment Summary

Register revision advanced:

```text
Revision 3  →  Revision 4
```

Compatibility preserved:

```text
supported_revisions: [1, 2, 3, 4]
```

Persisted revision-1, revision-2 and revision-3 records remain conformant;
the certified persistence and restart-validation posture (ECOS-F:2) is
preserved.

---

# Amended Files

```text
lattice/contracts/register.yaml
    revision 3 → 4; supported_revisions extended; revision-4 note added
    following the existing revision-note pattern.

lattice/contracts/families/fb-governance-trust-bridge.yaml
    All seven classes promoted class-level-staged → field-level-derived,
    in the mandated order CCR-STAGE-8 → 9 → 10 → 11 → 12 → 13 → 14.
    Family header comment rewritten per the ECOS-F:3:3 pattern.
    class_count_declared unchanged (7).

lattice/contracts/families/post-ratification-fabric.yaml
    FABRIC-FF-A: class-level-staged → determined-no-derivation with the
    explicit No-Derivation-Owed determination recorded (destination and
    IC-1 coverage statement included).
    FABRIC-FF-B and FABRIC-FF-C: class-level-staged → field-level-derived.
    Family header comment updated (derivation and OBS-2 routing notes).
    class_count_declared unchanged (3).

lattice/internal/registergen/generate.go
    Fourth derivation status added to derivationCounts/derivationSummary
    and to the manifest/crosswalk emitters: determined-no-derivation.
    Rationale: the generator must never hardcode a summary the register
    has moved past (ECOS-F:3:2 discipline); the S40 determination is a
    new register state that generated prose must report truthfully.
    Expected distribution: 1 implemented, 25 derived, 16 staged,
    1 determined — total 43.

lattice/internal/contract/gen/latticecontracts_gen.go
    Regenerated (never hand-edited).

docs/contracts/generated/* and tests/fixtures/generated/*
    Regenerated (never hand-edited).
```

---

# Promotions

```text
CCR-STAGE-8    FB-GOVERNANCE-RECORDS                         staged → derived
CCR-STAGE-9    FB-TRUST-POSTURE-RECORD                       staged → derived
CCR-STAGE-10   FB-ALIGNMENT-RECORD                           staged → derived
CCR-STAGE-11   FB-TRUST-EVENT-RECORDS                        staged → derived
CCR-STAGE-12   FB-BRIDGE-LATTICE-AGREEMENT                   staged → derived
CCR-STAGE-13   FB-BRIDGE-PER-LEG-POSTURE-RECORDS             staged → derived
CCR-STAGE-14   FB-BRIDGE-GOVERNANCE-AND-LIFECYCLE-RECORDS    staged → derived
CCR-STAGE-41   FABRIC-FF-B (Capability Advertisement)        staged → derived
CCR-STAGE-42   FABRIC-FF-C (Membership)                      staged → derived
CCR-STAGE-40   FABRIC-FF-A                                   staged → determined (no derivation owed)
```

All nine derived entries retain their `staging_ref` for traceability, per
the ECOS-F:3:3 pattern.

---

# Disclosed Corrections And Structural Choices

## Correction — FF-B owning ADR

```text
Staged entry recorded:  ADR-0143
Corrected to:           ADR-0142 D-8
Nature:                 provenance correction only; no contract content
                        changed. The capability-advertisement record grant
                        is ADR-0142 D-8; the staged entry's ADR-0143
                        attribution was an inventory-stage mislabel.
```

## Structural choices disclosed (ECOS-F:3:3 precedent)

```text
Derived enums (4):
    FB-TRUST-POSTURE-RECORD  Posture Status    [Active, Suspended, Terminated]
    FB-ALIGNMENT-RECORD      Alignment Status  [Active, Suspended, Terminated]
    FB-BRIDGE-LATTICE-AGREEMENT  Agreement Status  [Active, Terminated]
    FB-BRIDGE-PER-LEG-POSTURE-RECORDS  Leg Status  [Active, Suspended, Terminated]

    Each derives from ratified termination/suspension doctrine, is not
    enumerated verbatim in its owning determination, and is disclosed in
    its enum_authority citation.

Grade label (1):
    derived-doctrine — introduced for classes whose owning determination
    ratifies taxonomies and doctrine but no stored record table (S8, S11,
    S12, S13, S14). Distinguishes the honest position from the full grade
    used where a record structure is transcribed verbatim. No field is
    inferred beyond ratified authority under this grade.

Identifier fields (8):
    Holder/Subject (S9), Leg Holder/Leg Counterparty (S13), Fabric Id and
    Node Id (FF-B, FF-C) carry FF-A identity scalars rather than typed
    references — a structural consequence of FF-A having no stored record
    class (ADR-0142 D-8), disclosed in each field's value_rule.
```

## Newly crystallised typed reference edges (6)

Recorded as ECOS-F:3:4 evidence. The accepted ECOS-F:3:1 dependency
baseline is NOT amended; these edges are additive crystallisations of
already-ratified doctrine relationships.

```text
FB-TRUST-EVENT-RECORDS        Subject Posture        → FB-TRUST-POSTURE-RECORD
FB-BRIDGE-PER-LEG-POSTURE-RECORDS  Leg Alignment Record    → FB-ALIGNMENT-RECORD
FB-BRIDGE-PER-LEG-POSTURE-RECORDS  Leg Trust Posture Record → FB-TRUST-POSTURE-RECORD
FB-BRIDGE-PER-LEG-POSTURE-RECORDS  Leg Agreement Anchor    → FB-BRIDGE-LATTICE-AGREEMENT
FB-BRIDGE-GOVERNANCE-AND-LIFECYCLE-RECORDS  Per-Leg Event Reference → FB-TRUST-EVENT-RECORDS
FABRIC-FF-C                   Advertisement Reference → FABRIC-FF-B
```

---

# Unchanged Surfaces

```text
FA family (fa-knowledge.yaml)                 unchanged
FC family (fc-lifecycle-preservation.yaml)    unchanged
FD family (fd-discovery-exchange.yaml)        unchanged
FE family (fe-observation.yaml)               unchanged
FF family (ff-evolution-maturity-dissonance.yaml)  unchanged
FA-ASSERTION implementation surface           unchanged
                                              (sole field-level-implemented
                                              and generation: active class)
```

No unrelated family was modified (AC20). The OBS-2 label-discipline header
note in the FABRIC family file was preserved verbatim; no label was
renamed (AC17 — routed to IC-2, not resolved here).

---

## End Of Register Amendment Record
