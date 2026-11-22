# ECOS-F:3:1 — CCR-STAGE Inventory (D-2)

**Work unit:** ECOS-F:3:1 — Register Audit & Derivation Baseline
**Date:** 2026-11-19
**Machine-readable companion:** `results/ECOS-F-3-1-register-inventory.yaml` (authoritative per-class data with rationale and rationale_source line citations)

The Canonical Contract Register (revision 1, revised 2026-11-18) contains **43 classes** across **7 family files**: 1 field-level implemented (FA-ASSERTION, generation active) and **42 staged classes carrying staging refs CCR-STAGE-1..42** — a 1:1 mapping corroborated by the generated crosswalk (`docs/contracts/generated/crosswalk.md`, "Total staged classes: 42").

## Inventory

| Staging ref | Class | Family | Owning record | Register status | Inventory class | Readiness | Generation |
|---|---|---|---|---|---|---|---|
| — | FA-ASSERTION | F-A | ADR-0116 D-3/D-4 | field-level-implemented | Implemented / Derived | Already Satisfied | active |
| CCR-STAGE-1 | FA-RELATIONSHIP | F-A | ADR-0118 D-8 | class-level-staged | Staged / Deferred | Ready For Derivation | deferred |
| CCR-STAGE-2 | FA-RELATIONSHIP-AGGREGATE | F-A | ADR-0139 D-3 | class-level-staged | Staged / Deferred | Ready For Derivation | deferred |
| CCR-STAGE-3 | FA-COLLECTION | F-A | ADR-0125 D-6 | class-level-staged | Staged / Deferred | Ready For Derivation | deferred |
| CCR-STAGE-4 | FA-PERSPECTIVE | F-A | ADR-0121 | class-level-staged | Staged / Deferred | Ready For Derivation | deferred |
| CCR-STAGE-5 | FA-LENS | F-A | ADR-0121 D-7 | class-level-staged | Staged / Deferred | Ready For Derivation | deferred |
| CCR-STAGE-6 | FA-ENGRAM | F-A | ADR-0122 D-5 | class-level-staged | Staged / Deferred | Ready For Derivation | deferred |
| CCR-STAGE-7 | FA-UNDERSTANDING-EVENT | F-A | ADR-0123 (w. ADR-0122) | class-level-staged | Staged / Deferred | Ready For Derivation | deferred |
| CCR-STAGE-8 | FB-GOVERNANCE-RECORDS | F-B | ADR-0124 | class-level-staged | Staged / Deferred | Ready For Derivation | deferred |
| CCR-STAGE-9 | FB-TRUST-POSTURE-RECORD | F-B | ADR-0134 | class-level-staged | Staged / Deferred | Ready For Derivation | deferred |
| CCR-STAGE-10 | FB-ALIGNMENT-RECORD | F-B | ADR-0134 | class-level-staged | Staged / Deferred | Ready For Derivation | deferred |
| CCR-STAGE-11 | FB-TRUST-EVENT-RECORDS | F-B | ADR-0134 | class-level-staged | Staged / Deferred | Ready For Derivation | deferred |
| CCR-STAGE-12 | FB-BRIDGE-LATTICE-AGREEMENT | F-B | ADR-0135 | class-level-staged | Staged / Deferred | Ready For Derivation | deferred |
| CCR-STAGE-13 | FB-BRIDGE-PER-LEG-POSTURE-RECORDS | F-B | ADR-0135 | class-level-staged | Staged / Deferred | Ready For Derivation | deferred |
| CCR-STAGE-14 | FB-BRIDGE-GOVERNANCE-AND-LIFECYCLE-RECORDS | F-B | ADR-0135 | class-level-staged | Staged / Deferred | Ready For Derivation | deferred |
| CCR-STAGE-15 | FC-LIFECYCLE-STATE-RECORDS | F-C | ADR-0136 D-1/D-4 | class-level-staged | Staged / Deferred | Ready For Derivation | deferred |
| CCR-STAGE-16 | FC-DARK-TIER-DELETION-RECORDS | F-C | ADR-0136 D-9 | class-level-staged | Staged / Deferred | Ready For Derivation | deferred |
| CCR-STAGE-17 | FC-SNAPSHOT-MANIFEST | F-C | ADR-0137 D-3 | class-level-staged | Staged / Deferred | Ready For Derivation | deferred |
| CCR-STAGE-18 | FC-SNAPSHOT-LAYER-RECORDS | F-C | ADR-0137 D-3 | class-level-staged | Staged / Deferred | Ready For Derivation | deferred |
| CCR-STAGE-19 | FC-VERIFICATION-GATE-RECORDS | F-C | ADR-0137 | class-level-staged | Staged / Deferred | Ready For Derivation | deferred |
| CCR-STAGE-20 | FC-RECOVERY-OUTCOME-RECORDS | F-C | ADR-0137 | class-level-staged | Staged / Deferred | Ready For Derivation | deferred |
| CCR-STAGE-21 | FC-REHYDRATION-RECORDS | F-C | ADR-0137 | class-level-staged | Staged / Deferred | Ready For Derivation | deferred |
| CCR-STAGE-22 | FC-DRIFT-OBSERVATION-RECORDS | F-C | ADR-0137 | class-level-staged | Staged / Deferred | Ready For Derivation | deferred |
| CCR-STAGE-23 | FC-RETENTION-ENFORCEMENT-RECORDS | F-C | ADR-0137 | class-level-staged | Staged / Deferred | Ready For Derivation | deferred |
| CCR-STAGE-24 | FD-DISCOVERY-RESULT-RECORDS | F-D | ADR-0126 | class-level-staged | Staged / Deferred | Ready For Derivation | deferred |
| CCR-STAGE-25 | FD-DISCOVERY-CONTEXT-RECORDS | F-D | ADR-0127 | class-level-staged | Staged / Deferred | Ready For Derivation | deferred |
| CCR-STAGE-26 | FD-RANKING-SELECTION-RECORDS | F-D | ADR-0128 | class-level-staged | Staged / Deferred | Ready For Derivation | deferred |
| CCR-STAGE-27 | FD-DISTRIBUTED-DISCOVERY-RECORDS | F-D | ADR-0129 | class-level-staged | Staged / Deferred | Ready For Derivation | deferred |
| CCR-STAGE-28 | FD-EXCHANGE-RECORDS | F-D | ADR-0130 | class-level-staged | Staged / Deferred | Ready For Derivation | deferred |
| CCR-STAGE-29 | FD-RE-EVALUATION-TRIGGER-AND-OUTCOME-RECORDS | F-D | ADR-0132 | class-level-staged | Staged / Deferred | Ready For Derivation | deferred |
| CCR-STAGE-30 | FE-ANALYTICS-OBSERVATION-RECORDS | F-E | ADR-0131 | class-level-staged | Staged / Deferred | Ready For Derivation | deferred |
| CCR-STAGE-31 | FE-AGGREGATE-OBSERVATION-RECORDS | F-E | ADR-0131 | class-level-staged | Staged / Deferred | Ready For Derivation | deferred |
| CCR-STAGE-32 | FE-HEALTH-RECORDS | F-E | ADR-0138 | class-level-staged | Staged / Deferred | Ready For Derivation | deferred |
| CCR-STAGE-33 | FF-EVOLUTION-STATE | F-F | ACA-09 D-3 | class-level-staged | Staged / Deferred | Requires Clarification | deferred |
| CCR-STAGE-34 | FF-EVOLUTION-EVIDENCE | F-F | ACA-09 D-3 | class-level-staged | Staged / Deferred | Requires Clarification | deferred |
| CCR-STAGE-35 | FF-EVOLUTION-CANDIDATE | F-F | ACA-09 D-3 | class-level-staged | Staged / Deferred | Requires Clarification | deferred |
| CCR-STAGE-36 | FF-MATURITY-EVIDENCE | F-F | ACA-09 D-4 | class-level-staged | Staged / Deferred | Requires Clarification | deferred |
| CCR-STAGE-37 | FF-MATURITY-CANDIDATE | F-F | ACA-09 D-4 | class-level-staged | Staged / Deferred | Requires Clarification | deferred |
| CCR-STAGE-38 | FF-DISSONANCE-EVIDENCE | F-F | ACA-09 D-5 | class-level-staged | Staged / Deferred | Requires Clarification | deferred |
| CCR-STAGE-39 | FF-DISSONANCE-CANDIDATE | F-F | ACA-09 D-5 | class-level-staged | Staged / Deferred | Requires Clarification | deferred |
| CCR-STAGE-40 | FABRIC-FF-A | FABRIC | ADR-0142 | class-level-staged (field_derivation: not-applicable) | Staged / Deferred | Already Satisfied (no derivation owed) | deferred |
| CCR-STAGE-41 | FABRIC-FF-B | FABRIC | ADR-0143 | class-level-staged | Staged / Deferred | Ready For Derivation | deferred |
| CCR-STAGE-42 | FABRIC-FF-C | FABRIC | ADR-0143 | class-level-staged | Staged / Deferred | Ready For Derivation | deferred |

## Counts

- Classes total: **43** (1 implemented/derived, 42 staged)
- Staging refs: **42** — 34 ready-for-derivation, 7 requires-clarification, 1 already-satisfied/no-derivation-owed
- Blocked: 0 · Superseded: 0
- Every staged class carries a named `derivation_source` and a recorded deferral note; no entry is in an undefined state (AC1/AC2/AC9)

## Traceability (AC3)

Every inventory row traces to its family-file entry (line-precise citations in the YAML inventory) and is corroborated 1:1 by the generated crosswalk table and staged-derivation register.
