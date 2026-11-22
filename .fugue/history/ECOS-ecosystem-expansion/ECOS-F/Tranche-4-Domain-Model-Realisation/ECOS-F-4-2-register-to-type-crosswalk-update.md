# ECOS-F:4:2 — D-3 Register-to-Type Crosswalk Update

## Status

Submitted for Authority Acceptance Review.

## 1. Purpose

Update to the ECOS-F:3:7 / ECOS-F:4:1 Register-to-Type Crosswalk for the register population affected by ECOS-F:4:2. Register Revision 8 is the authoritative revision; the nine FC cohort classes move from *Architectural / Derived Only* to *Realised*. This crosswalk covers the full 43-class population at Revision 8.

## 2. Realised Population (Register Revision 8)

| Register item | Architectural state | Code representation | File(s) | Status |
|---------------|--------------------|--------------------|---------|--------|
| FC-LIFECYCLE-STATE-RECORDS (CCR-STAGE-15) | Accepted | Struct `LifecycleStateRecords` + 6 field contracts + typed ref (Subject Artefact → 4 FA classes) + closed six-state enum + validator + fixtures | `internal/contract/gen/latticecontracts_gen.go`; `tests/fixtures/generated/fc-lifecycle-state-records-*.yaml` | Realised |
| FC-DARK-TIER-DELETION-RECORDS (CCR-STAGE-16) | Accepted | Struct `DarkTierDeletionRecords` + 6 field contracts + typed ref (Deleted Artefact Reference) + validator + fixtures | same; `fc-dark-tier-deletion-records-*.yaml` | Realised |
| FC-SNAPSHOT-MANIFEST (CCR-STAGE-17) | Accepted | Struct `SnapshotManifest` + 8 field contracts + typed ref set (Archive References) + Sequence(Text) + validator + fixtures | same; `fc-snapshot-manifest-*.yaml` | Realised |
| FC-SNAPSHOT-LAYER-RECORDS (CCR-STAGE-18) | Accepted | Struct `SnapshotLayerRecords` + 5 field contracts + typed ref (Manifest Reference → FC-SNAPSHOT-MANIFEST) + closed layer enum + validator + fixtures | same; `fc-snapshot-layer-records-*.yaml` | Realised |
| FC-VERIFICATION-GATE-RECORDS (CCR-STAGE-19) | Accepted | Struct `VerificationGateRecords` + 6 field contracts + closed Pass/Fail enum + validator + fixtures | same; `fc-verification-gate-records-*.yaml` | Realised |
| FC-RECOVERY-OUTCOME-RECORDS (CCR-STAGE-20) | Accepted | Struct `RecoveryOutcomeRecords` + 7 field contracts + closed Complete/Partial enum + Sequence(StructuredRecord) + validator + fixtures | same; `fc-recovery-outcome-records-*.yaml` | Realised |
| FC-REHYDRATION-RECORDS (CCR-STAGE-21) | Accepted | Struct `RehydrationRecords` + 6 field contracts + typed ref (Rehydrated Artefact) + validator + fixtures | same; `fc-rehydration-records-*.yaml` | Realised |
| FC-DRIFT-OBSERVATION-RECORDS (CCR-STAGE-22) | Accepted | Struct `DriftObservationRecords` + 6 field contracts + typed ref (Compared Engram → FA-ENGRAM) + validator + fixtures | same; `fc-drift-observation-records-*.yaml` | Realised |
| FC-RETENTION-ENFORCEMENT-RECORDS (CCR-STAGE-23) | Accepted | Struct `RetentionEnforcementRecords` + 7 field contracts + closed three-member enum + validator + fixtures | same; `fc-retention-enforcement-records-*.yaml` | Realised |

Together with the FA population realised in ECOS-F:4:1 (FA-ASSERTION + CCR-STAGE-1..7), the realised register population is now 17 classes.

Generated crosswalk corroboration: `docs/contracts/generated/crosswalk.md` records all 17 realised classes with `generation: active` and staging refs; `docs/contracts/generated/manifest.md` records 17 classes field-level implemented. Certification INDEX gate: 157 entries, complete, no orphans.

## 3. Unrealised Population (Unchanged from ECOS-F:3:7)

The remaining 26 register classes retain their recorded realisation state. None was modified by this work unit:

| Register items | Realisation state |
|----------------|-------------------|
| F-B governance/trust/bridge classes (CCR-STAGE-8..14, 7 classes) | Architectural only — generation deferred (ECOS-F:4:3 scope) |
| F-D discovery/exchange classes (CCR-STAGE-24..29, 6 classes) | Architectural only — generation deferred |
| F-E observation/health classes (CCR-STAGE-30..32, 3 classes) | Architectural only — generation deferred |
| F-F evolution/maturity/dissonance classes (CCR-STAGE-33..39, 7 classes) | Architectural only — generation deferred |
| FABRIC-FF-A | Determined-no-derivation — generation guard active; verified absent |
| FABRIC-FF-B, FABRIC-FF-C | Architectural only — generation deferred |

Distribution at Register Revision 8: **17 implemented · 26 derived · 1 determined · 0 staged · 43 total**.

## 4. Crosswalk-Adjacent Evidence

- Crosswalk and manifest are generator outputs; both regenerated and certification-verified (`INDEX: 157 entries — PASS — no orphans`; `REGENERATION: PASS — diff empty`).
- Qualified-label discipline maintained; no crosswalk entry hand-edited.
- Register-linkage check confirms all 43 declared classes against Register Revision 8.

## 5. Boundary Statement

Realisation claims cover generated contract types, field/invariant mappings, fixtures and validation surfaces only. Runtime lifecycle behaviour (transitions, retention evaluation, recovery execution, drift evaluation) remains excluded by charter scope and standing pauses — the realised records *observe and record* (ADR-0136 D-1 negations, D-11 recorded posture); they do not act. This distinction is preserved in the generated artefacts themselves.
