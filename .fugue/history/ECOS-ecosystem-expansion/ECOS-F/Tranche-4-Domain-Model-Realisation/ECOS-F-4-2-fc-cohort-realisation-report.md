# ECOS-F:4:2 — D-1 FC Cohort Realisation Report

## Status

Submitted for Authority Acceptance Review.

## 1. Commission

ECOS-F:4:2 FC Cohort Realisation was commissioned under ECOS-F:4 Domain Model Realisation (OPEN), following acceptance and closure of ECOS-F:4:0 and ECOS-F:4:1.

Purpose: realise the FC family (CCR-STAGE-15..23, Lifecycle & Preservation) as executable artefacts using the generation infrastructure validated by ECOS-F:4:0 and the cohort execution model proven by ECOS-F:4:1.

## 2. Executive Summary

All nine commissioned FC classes are realised as generated Go types with validator surfaces, fixtures, tests, crosswalk entries, manifest entries and class documentation pages. The register advanced from Revision 7 to Revision 8. The full gate battery passed:

| Gate | Result |
|------|--------|
| Build | PASS |
| Vet | PASS |
| Tests (all packages) | PASS |
| Regeneration verification (empty diff) | PASS |
| Determinism double-run (byte-identical) | PASS |
| Certification (full battery) | PASS |
| SD-1 restart — filesystem provider (two-phase, separate processes) | PASS |
| SD-1 restart — sqlite provider (two-phase, separate processes) | PASS |

Of particular significance: **no engine, store or test-source modification was required.** The cohort was realised purely through register-driven generation — the 4:0 hardening and 4:1 execution model absorbed a second, structurally different family (lifecycle/preservation: closed enums, sequences, singular and set-form typed references, cross-family targets) without a single generator change. This is the second major validation point the commission anticipated.

## 3. Independent Surface Verification

The commission recorded 9 classes / 57 fields / 34 invariants. Independent verification against `contracts/families/fc-lifecycle-preservation.yaml`:

| Class | Staging ref | Owning ADR | Fields | Invariants |
|-------|-------------|------------|--------|-----------|
| FC-LIFECYCLE-STATE-RECORDS | CCR-STAGE-15 | ADR-0136 (Lifecycle) | 6 | 5 |
| FC-DARK-TIER-DELETION-RECORDS | CCR-STAGE-16 | ADR-0136 | 6 | 4 |
| FC-SNAPSHOT-MANIFEST | CCR-STAGE-17 | ADR-0137 (Preservation and Recovery) | 8 | 4 |
| FC-SNAPSHOT-LAYER-RECORDS | CCR-STAGE-18 | ADR-0137 | 5 | 3 |
| FC-VERIFICATION-GATE-RECORDS | CCR-STAGE-19 | ADR-0137 | 6 | 3 |
| FC-RECOVERY-OUTCOME-RECORDS | CCR-STAGE-20 | ADR-0137 | 7 | 4 |
| FC-REHYDRATION-RECORDS | CCR-STAGE-21 | ADR-0137 | 6 | 3 |
| FC-DRIFT-OBSERVATION-RECORDS | CCR-STAGE-22 | ADR-0137 | 6 | 3 |
| FC-RETENTION-ENFORCEMENT-RECORDS | CCR-STAGE-23 | ADR-0137 | 7 | 5 |
| **Cohort total** | | | **57** | **34** |

The commission's figures are confirmed exactly.

## 4. Register Amendment

- `contracts/register.yaml`: revision advanced `7 → 8`; `supported_revisions: [1..8]`; revision-provenance comments added for revisions 7 and 8.
- `contracts/families/fc-lifecycle-preservation.yaml`: all nine classes promoted from `field-level-derived` / `deferred` to `field-level-implemented` / `active`.
- Register distribution after amendment: **17 implemented · 26 derived · 1 determined · 0 staged** across **43 classes**.
- No derivation content (fields, types, cardinalities, enums, value rules, invariants, determination text) was altered. Historical `deferral_note` prose left untouched (see execution record §AC-37/AC-41).

## 5. Cohort Realisation Content

Generated (not hand-written), in `internal/contract/gen/latticecontracts_gen.go` (901 lines):

- Nine Go contract types: `LifecycleStateRecords`, `DarkTierDeletionRecords`, `SnapshotManifest`, `SnapshotLayerRecords`, `VerificationGateRecords`, `RecoveryOutcomeRecords`, `RehydrationRecords`, `DriftObservationRecords`, `RetentionEnforcementRecords`.
- Per-class registry entries: 57 field contracts with names, types, cardinality, requiredness, enum member sets and typed-reference targets — counts match the register exactly per class.
- Engine validator behaviour exercised through the full ten-rule taxonomy.

Field-type coverage exercised by this cohort: `Identifier`, `RecordReference` (singular), `RecordReferenceSet`, `ClosedEnumValue` (5 closed enum fields), `Sequence` (Text and StructuredRecord element types), `StructuredRecord`, `TemporalInstant`, `Text`, `Metadata`. Cardinalities: `exactly-one`, `zero-or-more`; all fields `required: true`.

## 6. Typed-Reference Realisation

Six typed-reference fields resolved and emitted as recorded:

| Field | Class | Typed targets | Form |
|-------|-------|---------------|------|
| Subject Artefact | FC-LIFECYCLE-STATE-RECORDS | FA-ASSERTION, FA-RELATIONSHIP, FA-COLLECTION, FA-ENGRAM | singular, exactly-one |
| Deleted Artefact Reference | FC-DARK-TIER-DELETION-RECORDS | FA-ASSERTION, FA-RELATIONSHIP, FA-COLLECTION, FA-ENGRAM | singular, exactly-one |
| Archive References | FC-SNAPSHOT-MANIFEST | FA-ASSERTION, FA-RELATIONSHIP, FA-COLLECTION, FA-ENGRAM | set, zero-or-more |
| Manifest Reference | FC-SNAPSHOT-LAYER-RECORDS | FC-SNAPSHOT-MANIFEST | singular, exactly-one |
| Rehydrated Artefact | FC-REHYDRATION-RECORDS | FA-ASSERTION, FA-RELATIONSHIP, FA-COLLECTION, FA-ENGRAM | singular, exactly-one |
| Compared Engram | FC-DRIFT-OBSERVATION-RECORDS | FA-ENGRAM | singular, exactly-one |

Two firsts for the generator, both handled without change: **FC→FC typed references** (`Manifest Reference`) and **cross-family FC→FA references** at this scale. Closed enum members are transcribed verbatim with their `enum_authority` intact (e.g. the ADR-0136 six-state lifecycle set).

## 7. Fixture Population

76 FC fixtures (9 accepted / 67 rejected) in `tests/fixtures/generated/`; corpus total 157 fixtures + index (157 entries, complete, no orphans).

| Class | Fixtures | Distinct negative kinds |
|-------|----------|-------------------------|
| FC-LIFECYCLE-STATE-RECORDS | 9 | unknown-field, missing-required, cardinality, ref-null, enum-violation, malformed-value, yaml-profile-alias, version-violation |
| FC-DARK-TIER-DELETION-RECORDS | 8 | as above minus enum-violation |
| FC-SNAPSHOT-MANIFEST | 10 | incl. ref-untyped, ref-wrong-type, ref-embedding (set-form) |
| FC-SNAPSHOT-LAYER-RECORDS | 9 | incl. enum-violation + ref-null |
| FC-VERIFICATION-GATE-RECORDS | 8 | incl. enum-violation |
| FC-RECOVERY-OUTCOME-RECORDS | 8 | incl. enum-violation |
| FC-REHYDRATION-RECORDS | 8 | incl. ref-null |
| FC-DRIFT-OBSERVATION-RECORDS | 8 | incl. ref-null |
| FC-RETENTION-ENFORCEMENT-RECORDS | 8 | incl. enum-violation |

The generator's reference-negative discipline held exactly: singular typed references produce `ref-null` negatives; reference sets produce `ref-untyped` / `ref-wrong-type` / `ref-embedding`.

## 8. Scope-Relevant Corrections

**None.** Unlike ECOS-F:4:1, this work unit required no store or engine correction. The only repository changes are the register amendment, regenerated artefacts, new fixtures and new class pages. This absence of change is itself recorded as an observation (OBS-4:2-A).

## 9. Acceptance Boundary Status

All strong acceptance criteria AC-1..AC-42 are reported satisfied; the evidence matrix E-1..E-20 is complete. Full dispositions are recorded in D-8 Execution Record. The completion statement is reported demonstrably true (D-8 §5).

## 10. Posture

- ECOS-F:4 remains OPEN. ECOS-F:4:2 is submitted, not self-accepted.
- ECOS-F:4:3..4:6 remain uncommissioned. Serial commissioning remains in force.
- All thirteen standing pauses remain unlifted.
- CP-1 and M-2 remain tranche-level targets; this work unit contributes toward both.
