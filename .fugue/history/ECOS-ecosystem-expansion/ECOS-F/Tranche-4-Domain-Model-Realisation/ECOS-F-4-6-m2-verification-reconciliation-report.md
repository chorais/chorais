# ECOS-F:4:6 — D-6 M-2 Verification & Reconciliation Report

## Status

Submitted for Authority Acceptance Review.

## 1. M-2 Verification under the Authoritative Clarified Reading (E-19)

M-2 as clarified by binding Authority determination: the milestone is satisfied when the register population is **dispositioned-or-better** — every class either type-realised as an executable implementation, or formally determined to owe no derivation and verified absent through explicit exclusion.

Fresh verification (all figures re-derived from repository truth, 2026-11-19):

```
Register Revision 11, supported_revisions [1..11]

 42  field-level-implemented      → type-realised, generated, certified
  0  derived
  0  staged
  1  determined-no-derivation     → FABRIC-FF-A, verified absent (D-2 §6)
 ──
 43 / 43 dispositioned-or-better
```

Supporting execution evidence: 42/42 restart positives; 42/42 version-envelope negatives (one per class); 401/401 certification fixtures; 42 registry entries == 42 register implemented entries (set-identical).

**M-2 Realisation Objective — VERIFIED. AC-31, AC-32, AC-33, AC-34 PASS.**

## 2. Observation Reconciliation Across the Tranche (E-18, AC-35..AC-38)

Complete observation register compiled from the six accepted work-unit packages and Authority acts:

| Origin | Observation | Recorded disposition / destination | Status |
|---|---|---|---|
| IC-2 / 4:0 | Parenthetical sanitisation note | DISCHARGED (F-6) | Closed |
| 4:1 | OBS-4:1-A store correction | ACCEPTED as corrective | Closed |
| 4:1 | TemporalInstant bare-shape enforcement | → ECOS-F:5 | Destination recorded |
| 4:1 | SQLite parent-directory cosmetic behaviour | Recorded (4:5: RECORDED, NO FURTHER ACTION) | Closed |
| 4:3 | OBS-4:3-A register-driven identity | ACCEPTED | Closed |
| 4:3 | OBS-4:3-B enum-anchor scoping | ACCEPTED | Closed |
| 4:3 | OBS-4:3-C Sequence-of-ClosedEnumValue membership | → ECOS-F:5 | Destination recorded |
| 4:3 | OBS-4:3-D stale family-header prose | → Derivation Authority Review | Destination recorded |
| 4:3 | OBS-4:3-E derived-count reconciliation discipline | ACCEPTED (repository truth governs) | Closed |
| 4:4 | OBS-4:4-A register-driven identity | ACCEPTED | Closed |
| 4:4 | OBS-4:4-B reference-cardinality clarification | ACCEPTED | Closed |
| 4:4 | OBS-4:4-C Sequence-of-ClosedEnumValue membership | → ECOS-F:5 | Destination recorded |
| 4:4 | OBS-4:4-D stale FD/FE header prose | → Derivation Authority Review | Destination recorded |
| 4:5 | OBS-4:5-A TemporalInterval engine correction | ACCEPTED as corrective | Closed |
| 4:5 | OBS-4:5-B stale FF family-header prose | → Derivation Authority Review | Destination recorded |
| 4:5 | OBS-4:5-C ref-null classification refinement | ACCEPTED | Closed |
| 4:6 | OBS-4:6-A FA-cohort rollup transcription (below) | Recorded this unit; → Derivation Authority Review | Destination recorded |

**Every observation in the tranche possesses an explicit disposition or destination. No observation lapsed silently. No cohort remains unresolved. (AC-35, AC-36, AC-38 PASS.)**

## 3. OBS-4:6-A — FA-Cohort Rollup Transcription Finding

During corpus reconciliation (D-1 §4), the FA-cohort rejected count was verified directly from the fixture corpus: **63** (70 FA-cohort fixtures − 7 positives), matching the ECOS-F:4:1 per-class rows (11+10+7+7+7+11+10 = 63).

The cohort-level rollup tables in the ECOS-F:4:2, 4:3, 4:4 and 4:5 certification reports record **66** for this row — a +3 transcription error introduced at the 4:2 rollup (the first cohort-aggregated table) and carried forward verbatim thereafter.

Materiality assessment:

- Authoritative totals are unaffected: every record's total row reads 42 accepted / 359 rejected / 401 PASS, which is correct; 4:1's own total (8/73 = 81) is also correct.
- No acceptance decision depended on the erroneous figure; the acceptance acts cite only the authoritative totals (e.g. 4:5 F-7: "401/401, 42 accepted, 359 rejected").
- Per OBS-4:3-E discipline (accepted 4:3), repository truth governs and historical records are superseded through later findings rather than rewritten.

**Disposition: recorded; routed to Derivation Authority Review alongside the family-header prose items (OBS-4:3-D, OBS-4:4-D, OBS-4:5-B).**

## 4. Population-Count Reconciliation Throughout Tranche Records (AC-39)

| Checkpoint | Implemented | Derived | Determined | Total | Record |
|---|---|---|---|---|---|
| 4:0 close | 1 | 34 | 1 (as derived→staged posture then) | 43 | 4:0 act |
| 4:1 close | 8 | 34→33 | 1 | 43 | 4:1 act: 8/34/1 |
| 4:2 close | 17 | 25 | 1 | 43 | 4:2 act |
| 4:3 close | 26 | 16 | 1 | 43 | 4:3 act |
| 4:4 close | 35 | 7 | 1 | 43 | 4:4 act |
| 4:5 close | 42 | 0 | 1 | 43 | 4:5 act |
| 4:6 (now) | 42 | 0 | 1 | 43 | Repository truth |

The sequence 1 → 8 → 17 → 26 → 35 → 42 with a constant total of 43 reconciles at every checkpoint against the current repository. (The 4:2 act's "derived 34 → 26" prose, superseded by the 4:3 act's own reconciliation OBS-4:3-E, is already dispositioned history.)

One cohort-level accepted figure does not reconcile — the FA rejected rollup — and is dispositioned as OBS-4:6-A above rather than left silent.

## 5. Disposition

**M-2 — VERIFIED under the authoritative clarified reading. Reconciliation — COMPLETE with one disclosed, non-material, routed finding.**
