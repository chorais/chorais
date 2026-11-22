# ECOS-F:3:5
# D-3 — Register Amendment Record

## Status

Execution Deliverable — Register Change Evidence

## Work Unit

```text
ECOS-F:3:5
F-D Discovery & Exchange + F-E Observation & Health Cohort Derivation
```

## Amendment Summary

Register revision advanced:

```text
Revision 4  →  Revision 5
```

Compatibility preserved:

```text
supported_revisions: [1, 2, 3, 4, 5]
```

Persisted revision-1, revision-2, revision-3 and revision-4 records remain
conformant; the certified persistence and restart-validation posture
(ECOS-F:2) is preserved.

---

# Amended Files

```text
lattice/contracts/register.yaml
    revision 4 → 5; supported_revisions extended; revision-5 note added
    following the existing revision-note pattern.

lattice/contracts/families/fd-discovery-exchange.yaml
    All six classes promoted class-level-staged → field-level-derived, in
    the recorded order CCR-STAGE-24 → 25 → 26 → 27 → 28 → 29. Family
    header rewritten with the derivation, grading and recorded-not-
    enumerated notes. class_count_declared unchanged (6).

lattice/contracts/families/fe-observation.yaml
    All three classes promoted class-level-staged → field-level-derived,
    in the recorded order CCR-STAGE-30 → 31 → 32. Family header rewritten
    with the derivation, grading and OBS-FE-1..3 disclosure notes.
    class_count_declared unchanged (3).

lattice/internal/registergen/generate.go
    NOT amended. Verified before execution: the generator computes
    derivation prose from live counts via derivationCounts(); no
    generator change was required for this cohort (ECOS-F:3:2
    discipline — the generator never hardcodes a summary the register
    has moved past).

lattice/internal/contract/gen/latticecontracts_gen.go
    Regenerated (never hand-edited).

docs/contracts/generated/* and tests/fixtures/generated/*
    Regenerated (never hand-edited).
```

---

# Promotions

```text
CCR-STAGE-24   FD-DISCOVERY-RESULT-RECORDS                   staged → derived
CCR-STAGE-25   FD-DISCOVERY-CONTEXT-RECORDS                  staged → derived
CCR-STAGE-26   FD-RANKING-SELECTION-RECORDS                  staged → derived
CCR-STAGE-27   FD-DISTRIBUTED-DISCOVERY-RECORDS              staged → derived
CCR-STAGE-28   FD-EXCHANGE-RECORDS                           staged → derived
CCR-STAGE-29   FD-RE-EVALUATION-TRIGGER-AND-OUTCOME-RECORDS  staged → derived
CCR-STAGE-30   FE-ANALYTICS-OBSERVATION-RECORDS              staged → derived
CCR-STAGE-31   FE-AGGREGATE-OBSERVATION-RECORDS              staged → derived
CCR-STAGE-32   FE-HEALTH-RECORDS                             staged → derived
```

All nine derived entries retain their `staging_ref` for traceability, per
the ECOS-F:3:3/3:4 pattern. Pre-existing `deferral_note` fields are
preserved verbatim in all nine entries.

---

# Disclosed Corrections And Structural Choices

## Corrections — staged metadata provenance (OBS-FE-1 posture)

```text
CCR-STAGE-30 (FE-ANALYTICS-OBSERVATION-RECORDS):
    Staged derivation_source recorded:  "ADR-0131 responsibility table"
    Corrected to:                       ADR-0131 D-2/D-3
    Nature:                             provenance correction only; no
                                        contract content changed. No
                                        "responsibility table" artefact
                                        is ratified in ADR-0131.

CCR-STAGE-32 (FE-HEALTH-RECORDS):
    Staged derivation_source recorded:  "ADR-0138 responsibility table"
    Corrected to:                       ADR-0138 D-1 / R-2
    Nature:                             same correction posture, disclosed.
```

## Structural choices disclosed (ECOS-F:3:3/3:4 precedent)

```text
Disclosed enum posture (1):
    FE-AGGREGATE-OBSERVATION-RECORDS  Aggregate Product
        [Traversal Analytics, Knowledge Heatmaps, Activation
         Distributions] — transcribed verbatim from ADR-0131 D-8, but
        the owning record does not assert closure; carried
        recorded-not-asserted-closed (OBS-FE-2), disclosed in
        enum_authority.

No-enum deliberate omissions (recorded-not-enumerated):
    S24  discovery request target-class binding (no separate register
         class; serialisation is a successor concern)
    S26  nine delivery-surface names (no closed delivery-state set
         ratified)
    S27  participation tokens (no token set ratified)
    S29  ACA-10 degraded labels (no degraded-state vocabulary ratified)
    S32  health-status vocabulary (ADR-0138: none exists, none may be
         minted)

Field-omission disclosure (1):
    FE-AGGREGATE-OBSERVATION-RECORDS carries no Recorded At field —
    no composition-timestamp convention is ratified and ADR-0131 V-D
    evaluates at consumption time (OBS-FE-3), disclosed in the
    classification basis.

Open-by-amendment typed edges (2):
    FE-ANALYTICS-OBSERVATION-RECORDS  Source Anchors (D-2 list open per
                                      ACA-09)
    FE-HEALTH-RECORDS                 Observation Inputs (D-10 CAN-observe
                                      categories mapped onto register
                                      tokens; crystallised mapping
                                      disclosed)
    Each records the current register surface with the open posture
    disclosed; widening is an owning-record amendment, never a
    register-side addition.
```

## Newly crystallised typed reference edges (28 fields, 47 targets)

Recorded as ECOS-F:3:5 evidence. The accepted ECOS-F:3:1 dependency
baseline is NOT amended; these edges are additive crystallisations of
already-ratified doctrine relationships.

```text
Cross-family (26 targets):
    FD-DISCOVERY-RESULT-RECORDS            Result References        → FA-ASSERTION, FA-RELATIONSHIP, FA-ENGRAM, FA-COLLECTION
    FD-DISCOVERY-CONTEXT-RECORDS           Activated Assertions     → FA-ASSERTION
    FD-DISCOVERY-CONTEXT-RECORDS           Activated Relationships  → FA-RELATIONSHIP
    FD-DISCOVERY-CONTEXT-RECORDS           Activated Engrams        → FA-ENGRAM
    FD-DISCOVERY-CONTEXT-RECORDS           Activated Collections    → FA-COLLECTION
    FD-DISTRIBUTED-DISCOVERY-RECORDS       Candidate Set            → FA-ASSERTION, FA-RELATIONSHIP, FA-ENGRAM, FA-COLLECTION
    FD-EXCHANGE-RECORDS                    Candidate References     → FA-ASSERTION, FA-RELATIONSHIP, FA-ENGRAM, FA-COLLECTION
    FD-RE-EVALUATION-TRIGGER-AND-OUTCOME-RECORDS  Reassessed Units  → FA-ASSERTION
    FE-ANALYTICS-OBSERVATION-RECORDS       Source Anchors           → FD-DISCOVERY-RESULT-RECORDS, FD-DISCOVERY-CONTEXT-RECORDS, FD-RANKING-SELECTION-RECORDS
    FE-HEALTH-RECORDS                      Observation Inputs       → FB-GOVERNANCE-RECORDS, FC-LIFECYCLE-STATE-RECORDS, FC-RECOVERY-OUTCOME-RECORDS, FC-REHYDRATION-RECORDS, FC-VERIFICATION-GATE-RECORDS, FC-DRIFT-OBSERVATION-RECORDS, FC-RETENTION-ENFORCEMENT-RECORDS, FD-DISCOVERY-RESULT-RECORDS, FD-EXCHANGE-RECORDS

Intra-cohort (5 targets):
    FD-DISCOVERY-RESULT-RECORDS            Ranking Strategy         → FD-RANKING-SELECTION-RECORDS
    FD-DISCOVERY-CONTEXT-RECORDS           Candidate Set Reference  → FD-DISCOVERY-RESULT-RECORDS
    FD-DISCOVERY-CONTEXT-RECORDS           Ranking Strategy Reference → FD-RANKING-SELECTION-RECORDS
    FD-RANKING-SELECTION-RECORDS           Result References        → FD-DISCOVERY-RESULT-RECORDS
    FD-DISTRIBUTED-DISCOVERY-RECORDS       Context Linkage          → FD-DISCOVERY-CONTEXT-RECORDS

Intra-family (1 target):
    FE-AGGREGATE-OBSERVATION-RECORDS       Source Observations      → FE-ANALYTICS-OBSERVATION-RECORDS

Intra-class self-references (15 targets):
    FD-DISCOVERY-CONTEXT-RECORDS           10 state-lineage self-references
    FD-RANKING-SELECTION-RECORDS            2 pipeline self-references
```

---

# Unchanged Surfaces

```text
FA family (fa-knowledge.yaml)                 unchanged
FB family (fb-governance-trust-bridge.yaml)   unchanged
FC family (fc-lifecycle-preservation.yaml)    unchanged
FF family (ff-evolution-maturity-dissonance.yaml)  unchanged
FABRIC family (post-ratification-fabric.yaml) unchanged
FA-ASSERTION implementation surface           unchanged
                                              (sole field-level-implemented
                                              and generation: active class)
```

No unrelated family was modified. No label was renamed (IC-2 discipline
preserved). The OBS-2 label-discipline note in the FABRIC family file was
not touched.

---

## End Of Register Amendment Record
