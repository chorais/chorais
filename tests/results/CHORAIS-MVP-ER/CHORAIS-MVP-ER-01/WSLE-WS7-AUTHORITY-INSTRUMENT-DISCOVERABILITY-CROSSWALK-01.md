# WS-7 / WS-LE AUTHORITY INSTRUMENT DISCOVERABILITY CROSSWALK (R-03)

**Deliverable of:** `AUTHORITY-CHORAIS-MVP-ER-01-PROGRAMME-RECORDS-RECONCILIATION-AND-REMEDIATION-COMMISSION-02` (REC-03)
**Executor:** Zed (FM-M7 Fugue-Fast) · **Date:** 2026-12-22 · **Baseline HEAD:** `2fd56e79`
**Class:** DISCOVERABILITY INDEX ONLY — establishes NO new or competing authority, re-dates nothing, moves nothing, copies nothing, promotes no draft.

## 1. Purpose and the filing-mode variance it documents

Several Authority instruments of the WS-7 and WS-LE chains were historically **filed in the results estate** (`tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/`) rather than in the owning programme-history directory (`.fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/` or `programme-history/`), while later programme records cite them (sometimes only by commit SHA). This pre-existing **filing-mode variance** was surfaced to Authority at the LE-M5 acceptance recording (commit `3b0873f3`) and is NOT corrected retroactively here: the canonical source of each instrument remains the file as filed, at its original path, byte-identical, with its original commit provenance. This crosswalk is the minimum officially permitted remediation: a single navigable provenance table (original path + first recording commit + SHA-256) so any record citing an instrument by name or commit SHA can reach the canonical source without duplication.

**Precedent check (REC-03 directive):** the WS-6D instrument chain IS filed in `.fugue/history/CHORAIS-MVP-ER/programme-history/`; the newer LE-M5 acceptance instrument IS filed in the per-instrument programme-history convention. The WS-7/WS-LE instruments below are the residual population of the variance. Re-filing or byte-copying them is NOT performed (no governing Fugue procedure requires it; copying would create competing authorities).

**Note:** the absence of a standalone WS-LE milestone-index file is NOT a discrepancy — the milestone journal of record is the owning-programme session log (`.fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/session-log.md`) plus the tranche map and active-tranche mirror. No milestone index is created.

## 2. How to cite these instruments going forward

Preferred citation form: instrument name + canonical path (below) + first-commit SHA. Where a record already cites only a commit SHA, the SHA below resolves it: the named file was **first added** to the repository in that commit and is unchanged at the canonical path unless a later digest is re-verified against the table. Any future state-changing act that would move or copy these files requires its own Authority authorisation.

## 3. WS-LE instrument chain (canonical provenance table)

All paths relative to `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/`. "First commit" = the commit in which the instrument file was first added (`git log --diff-filter=A`, oldest entry). SHA-256 computed at baseline HEAD `2fd56e79` against the canonical path.

### WS-LE — Opening / M0 era

| Instrument (basename) | Role of record | First commit | SHA-256 (first 16 hex) |
|---|---|---|---|
| `AUTHORITY-CHORAIS-MVP-ER-01-WSLE-WORKSTREAM-OPENING-AND-LE-M0-RELEASE-01.md` | WS-LE workstream opening + LE-M0 release (gate map, milestone checklist, error-handling addendum) | `23f399b1` | `23e414fac16e2b75…` |
| `AUTHORITY-CHORAIS-MVP-ER-01-WSLE-MILESTONE-AND-ACCEPTANCE-CHECKLIST-01.md` | WS-LE provisional milestone and acceptance checklist | `23f399b1` | `88bf662074f99998…` |
| `AUTHORITY-CHORAIS-MVP-ER-01-WSLE-WS7-DEPENDENCY-AND-ACCEPTANCE-GATE-MAP-01.md` | WS-LE vs WS-7 dependency and acceptance gate map | `23f399b1` | `298853a903f7a054…` |
| `AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M0-ENTRY-SCOPE-AND-ITERATION-CONTRACT-ASSESSMENT-01.md` | LE-M0 entry scope and iteration contract assessment | `23f399b1` | `52d53783dc104cbc…` |
| `AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M0-ERROR-HANDLING-SCOPE-RECOVERY-AND-TERMINATION-ASSESSMENT-ADDENDUM-01.md` | LE-M0 error-handling scope/recovery/termination assessment addendum | `23f399b1` | `cd6ebdcbb7d18830…` |
| `AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M0-ACCEPTANCE-MILESTONE-RATIFICATION-AND-WITH-REALISATION-DETERMINATION-01.md` | LE-M0 ACCEPTED GREEN — milestone ratification with realisation determination | `a14f43d9` | `75fd822d405c7abc…` |

### WS-LE — M1

| Instrument (basename) | Role of record | First commit | SHA-256 (first 16 hex) |
|---|---|---|---|
| `AUTHORITY-CHORAIS-MVP-ER-01-WSLE-PRE-M1-PRESERVATION-ANCHOR-AND-FINAL-WORKSTREAM-PRESERVATION-REQUIREMENT-01.md` | Pre-M1 preservation anchor + final workstream preservation requirement (anchor `46c7172a856a2e6133c808ad1ab22995e55713b9`) | `46c7172a` | `b839d7a3cf12a56e…` |
| `AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M1-COMPUTED-INDEXING-IMPLEMENTATION-AND-PARSER-REGENERATION-COMMISSION-01.md` | LE-M1 computed indexing implementation + parser regeneration commission | `46c7172a` | `cb43a3a9bde44e46…` |
| `AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M1-FINAL-ACCEPTANCE-AND-M2-PROGRESSION-DISPOSITION-01.md` | LE-M1 ACCEPTED GREEN — final acceptance + M2 progression disposition | `450836fa` | `0e6bb2a7dfbdf393…` |

### WS-LE — M2

| Instrument (basename) | Role of record | First commit | SHA-256 (first 16 hex) |
|---|---|---|---|
| `AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M2-IMMUTABLE-DEFINE-PUBLICATION-IMPLEMENTATION-AND-ACCEPTANCE-COMMISSION-01.md` | LE-M2 immutable `define` publication implementation + acceptance commission | `450836fa` | `bf0c75caa6dceb8d…` |
| `AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M2-FINAL-ACCEPTANCE-AND-M3-PROGRESSION-DISPOSITION-01.md` | LE-M2 ACCEPTED GREEN — final acceptance + M3 progression disposition | `98595d68` | `9cbeaf20ca09c877…` |

### WS-LE — M3 / pre-M4

| Instrument (basename) | Role of record | First commit | SHA-256 (first 16 hex) |
|---|---|---|---|
| `AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M3-BOUNDED-ITERATION-AND-WITH-REALISATION-IMPLEMENTATION-COMMISSION-01.md` | LE-M3 bounded `for each` + persona-scoped `with` implementation commission | `98595d68` | `6dd0e278fdf63dba…` |
| `AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M3-ACCEPTANCE-FIXTURE-AND-MILESTONE-CHECKLIST-01.md` | LE-M3 acceptance fixture + milestone checklist | `98595d68` | `7257f723e1c9ad8c…` |
| `AUTHORITY-CHORAIS-MVP-ER-01-WSLE-PRE-M4-DOCUMENTATION-MATRIX-RECONCILIATION-COMMISSION-01.md` | Pre-M4 documentation matrix reconciliation commission | `53c85b47` | `0cd7d6ddfe1c2221…` |
| `AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M3-AND-PRE-M4-DOCUMENTATION-FINAL-ACCEPTANCE-01.md` | LE-M3 + pre-M4 documentation ACCEPTED GREEN — final acceptance | `5cfd7f6e` | `cf6e7db1906bb9fd…` |
| `AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M4-AUTHORED-ERROR-STAGE-AND-ON-ERROR-INTEGRATION-COMMISSION-01.md` | LE-M4 authored ERROR-stage + on_error integration commission | `5cfd7f6e` | `9b0c8192e95cb147…` |
| `AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M4-ON-ERROR-TERMINAL-FAILURE-AND-FUTURE-STRUCTURED-EXCEPTION-COMPATIBILITY-ADDENDUM-01.md` | LE-M4 on_error terminal-failure + future structured-exception compatibility addendum | `5cfd7f6e` | `8ae5848cb124b303…` |
| `AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M4-FINAL-ACCEPTANCE-AND-M5-PROGRESSION-DISPOSITION-01.md` | LE-M4 ACCEPTED GREEN — final acceptance + M5 progression disposition | `15d0a2ce` | `7c0df96a677adcc6…` |

### WS-LE — M5 / block-scope / pre-closure

| Instrument (basename) | Role of record | First commit | SHA-256 (first 16 hex) |
|---|---|---|---|
| `AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M5-FINAL-INTEGRATION-REGRESSION-AND-CLOSURE-READINESS-COMMISSION-01.md` | LE-M5 final integration, regression + closure-readiness commission | `15d0a2ce` | `fb3d75618812627c…` |
| `AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M5-LANGUAGE-FEATURE-CHORD-FIXTURE-CORPUS-ADDENDUM-01.md` | LE-M5 language-feature .chord fixture corpus addendum | `15d0a2ce` | `9336b5bb76bb7d99…` |
| `AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M5-CHORD-FIXTURE-MANIFEST-ADDENDUM-01.md` | LE-M5 chord fixture manifest addendum | `15d0a2ce` | `df9a983936a80b0d…` |
| `AUTHORITY-CHORAIS-MVP-ER-01-WSLE-BLOCK-SCOPE-AND-PRIMITIVE-ADMISSIBILITY-ASSESSMENT-COMMISSION-01.md` | WS-LE block-scope + primitive-admissibility assessment commission | `97802724` | `6f45d55408851e98…` |
| AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M5-FINAL-ACCEPTANCE-AND-PRE-CLOSURE-PROGRESSION-01.md | LE-M5 ACCEPTED GREEN WITH ATTRIBUTED QUALIFICATIONS + pre-closure progression — RECORDED IN PROGRAMME HISTORY at `.fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M5-FINAL-ACCEPTANCE-AND-PRE-CLOSURE-PROGRESSION-01/` (commit `3b0873f3`; the filing-mode variance does not apply to this instrument) | — | — |
| `AUTHORITY-CHORAIS-MVP-ER-01-WSLE-PRE-CLOSURE-FULL-REGRESSION-AND-PRESERVATION-RECONCILIATION-COMMISSION-01.md` | Mandatory WS-LE pre-closure preservation commission — DRAFT FOR AUTHORITY ISSUANCE, NOT ISSUED, NOT EXECUTED (prepared by the LE-M5 acceptance recording, commit `3b0873f3`) | `3b0873f3` | `e5a6354a542e7085…` |

## 4. WS-7 instrument chain (canonical provenance table)

All paths relative to `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/`.

### WS-7 — Design / readiness

| Instrument (basename) | Role of record | First commit | SHA-256 (first 16 hex) |
|---|---|---|---|
| `AUTHORITY-CHORAIS-MVP-ER-01-WS7-SCOPE-AND-IMPLEMENTATION-ENTRY-READINESS-COMMISSION-01.md` | WS-7 scope + implementation-entry readiness commission | `51adfbe4` | `8afae48554f892ab…` |
| `AUTHORITY-CHORAIS-MVP-ER-01-WS7-D0-GOVERNANCE-PROVENANCE-AND-EXECUTION-EVIDENCE-DESIGN-COMMISSION-01.md` | WS-7 D0 governance/provenance/execution-evidence design commission | `1d9c509f` | `a96628f93a1e78e9…` |
| `AUTHORITY-CHORAIS-MVP-ER-01-WS7-D0-DESIGN-ACCEPTANCE-ARCHITECTURAL-DETERMINATIONS-AND-IMPLEMENTATION-ENTRY-DIRECTION-01.md` | WS-7 D0 design acceptance + architectural determinations + implementation entry direction | `3aaf02ba` | `d0e4ff6a60a1d0df…` |
| `AUTHORITY-CHORAIS-MVP-ER-01-WS7-AD5-ERROR-ROUTING-ARCHITECTURE-AND-ADAPTER-FEASIBILITY-INVESTIGATION-01.md` | WS-7 AD5 error-routing architecture + adapter feasibility investigation | `08f552b6` | `70f8a11bd6681aea…` |
| `AUTHORITY-CHORAIS-MVP-ER-01-WS7-AD5-PRODUCTION-EXECUTION-ARCHITECTURE-DECISION-SYNTHESIS-COMMISSION-01.md` | WS-7 AD5 production-execution architecture decision synthesis commission | `8f32504c` | `22143e2eaf04a521…` |

### WS-7 — Milestones M1..M6

| Instrument (basename) | Role of record | First commit | SHA-256 (first 16 hex) |
|---|---|---|---|
| `AUTHORITY-CHORAIS-MVP-ER-01-WS7-M1-CANONICAL-GOVERNANCE-AND-EXECUTION-EVIDENCE-IMPLEMENTATION-COMMISSION-01.md` | WS-7 M1 canonical governance + execution evidence commission | `486da516` | `571820b065d0e0a4…` |
| `AUTHORITY-CHORAIS-MVP-ER-01-WS7-M2-CANONICAL-ERROR-TAXONOMY-IMPLEMENTATION-AND-ACCEPTANCE-COMMISSION-01.md` | WS-7 M2 canonical error taxonomy implementation + acceptance commission | `dc27027c` | `a43fbcf2d44eac8f…` |
| `AUTHORITY-CHORAIS-MVP-ER-01-WS7-M3-ERROR-PROPAGATION-TERMINATION-AND-EVIDENCE-INTEGRITY-IMPLEMENTATION-COMMISSION-01.md` | WS-7 M3 error propagation/termination + evidence integrity commission | `6f01ff55` | `abb39adb4e8a437f…` |
| `AUTHORITY-CHORAIS-MVP-ER-01-WS7-M4-ON_ERROR-TRANSITION-RECONCILIATION-AND-ACCEPTANCE-COMMISSION-01.md` | WS-7 M4 on_error transition reconciliation + acceptance commission | `3773b83e` | `9d60c71a4cc02227…` |
| `AUTHORITY-CHORAIS-MVP-ER-01-WS7-M5-PROVIDER-MODEL-AND-SOURCE-PROVENANCE-IMPLEMENTATION-COMMISSION-01.md` | WS-7 M5 provider model + source provenance commission | `7fb76131` | `6d202a2190d53892…` |
| `AUTHORITY-CHORAIS-MVP-ER-01-WS7-M5-RELEASE-CONDITIONS-AND-EXECUTION-SEQUENCE-01.md` | WS-7 M5 release conditions + execution sequence | `726b0eda` | `60994458b3d864e3…` |
| `AUTHORITY-CHORAIS-MVP-ER-01-WS7-PRE-M6-REGRESSION-CHECKPOINT-ACCEPTANCE-01.md` | WS-7 pre-M6 regression checkpoint acceptance | `acdef99a` | `ee6870d24267772d…` |
| `AUTHORITY-CHORAIS-MVP-ER-01-WS7-PRE-M6-FULL-UNIT-REGRESSION-AND-BASELINE-RECONCILIATION-ADDENDUM-01.md` | WS-7 pre-M6 full-unit regression + baseline reconciliation addendum | `4f1e24f0` | `1ac74b92b278e088…` |
| `AUTHORITY-CHORAIS-MVP-ER-01-WS7-M6-EVIDENCE-INTEGRITY-AND-REPLAY-IMPLEMENTATION-COMMISSION-01.md` | WS-7 M6 evidence integrity + replay commission | `acdef99a` | `ac00c62564412f35…` |
| `AUTHORITY-CHORAIS-MVP-ER-01-WS7-M6-FINAL-ACCEPTANCE-AND-W7-M7-ENTRY-RELEASE-01.md` | WS-7 M6 final acceptance + W7-M7 entry release | `e1700f65` | `23a783fa061ea1a5…` |
| `AUTHORITY-CHORAIS-MVP-ER-01-WS7-M7-FINAL-REGRESSION-EVIDENCE-INTEGRITY-AND-CLOSURE-COMMISSION-01.md` | WS-7 M7 final regression, evidence integrity + closure commission | `dde4c1c5` | `bee6218143cc43e1…` |
| `AUTHORITY-CHORAIS-MVP-ER-01-WS7-FINAL-WORKSTREAM-CLOSURE-AND-SUCCESSOR-HANDOVER-01.md` | WS-7 FINAL WORKSTREAM CLOSURE + successor handover (WS-7 CLOSED with carried qualifications) | `60d28071` | `d0e41441ff6b72fc…` |

### WS-7 — Corrections

| Instrument (basename) | Role of record | First commit | SHA-256 (first 16 hex) |
|---|---|---|---|
| `AUTHORITY-CHORAIS-MVP-ER-01-WS7-X7T-STAGE-IDENTITY-FIXTURE-CORRECTION-01.md` | WS-7 X7T stage-identity fixture correction | `acdef99a` | `189235718544294c…` |

## 5. Milestone-journal linkage (by reference, no duplication)

WS-LE milestone acceptance facts (M0..M5) are journaled in the owning programme's authoritative records — session-log dated sections, tranche-map WS-LE bullets (terminal bullet `:01-ws-le-m5-accepted-green-with-attributed-qualifications`) and the active-tranche mirror — all at `.fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/` and `.fugue/state/CHORAIS-MVP-ER/`. The CLE handoff crosswalk (`D7`, in the CLE tranche context) and the CLE registry row reference the same chain; this crosswalk adds only per-instrument canonical provenance for the instruments themselves.

## 6. Preservation and stop boundary

No instrument moved, copied, rewritten, re-dated or re-pinned; no draft promoted; the LE-M5 acceptance instrument and the pre-closure draft commission keep their existing statuses (DRAFT FOR AUTHORITY ISSUANCE — NOT ISSUED, NOT EXECUTED). Full SHA-256 digests are re-computable from the canonical paths; the truncated digests above are navigational, with full-digest verification to be performed against this table whenever a dispute of identity arises. Filing-mode variance remains SURFACED to Authority for a future re-filing decision if Authority directs one.

**Return:** R-03 complete — STOP at Authority review.
