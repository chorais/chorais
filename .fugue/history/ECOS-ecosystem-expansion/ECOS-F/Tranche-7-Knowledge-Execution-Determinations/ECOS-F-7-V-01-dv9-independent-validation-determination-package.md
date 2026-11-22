# D-V9 — Independent Validation Determination Package (ECOS-F:7:V-01)

**Work Unit:** ECOS-F:7:V-01 — Independent Validation (protected activity)
**Date:** 2026-11-22
**Prepared for:** ECOS-F:7:V-01 Validation Determination (Authority act)

## Commissioned purpose

Independently challenge certification claims, repository truth, provider equivalence, restart equivalence, governance doctrine claims and M-5 achievement — assuming certification may be wrong, favouring disproof. This package offers evidence for the Authority's validation determination; it does not constitute one.

## Validation execution summary

- Fresh battery: build PASS, vet PASS, `go test ./... -count=1` **21 packages ok, 0 FAIL** (PostgreSQL legs executed), `registergen -verify` PASS (empty diff), `behaviourgen -verify` PASS (0 orphans).
- Ordering-divergence challenge: `-shuffle=on` ×2 — 21 packages ok both, no divergence.
- **Four** independent 11-phase SD-1 chains (filesystem ×2 for determinism, sqlite, postgres) — 44 phase executions, all exit 0, `pass: true / failed: 0` each.
- Five compare phases across all four runs — **all AGREE / PASS**.
- Foundation SHAs byte-identical across all four runs and identical to the :7:3/:7:5 recorded values:
  - det-001 `faf4b4633ea3da161c28d833333575a00860180f54af3da29a78ffd38c356a82` (Governance Initiation, linkage 2)
  - det-002 `01986c4cde0d61d9b58af9b3c7c68cde4cfad2df870a35ae16ec783bea925d49` (Explicit Submission, linkage 0)
- Live production-CLI probes: foundation smoke full outcome (`round_trip_verified: true`, `governance_proposals: 1`, transition proposed `Evidenced → Authorised` with `stored: Evidenced`); identical FD record SHA `5dd532bee931…` across filesystem and sqlite; re-execution collision fail-closed (exit 1); assessment idempotent ×2 (live zero-grant-path proof).
- Doctrine/truth greps: 0 persist in assessment production; 32 cache/memo hits all comments; 3 benign mapNode invariants (identical to certification); 6 kinds with single implementation point; test inventories 22/38/38 (+28 restart) matching certification; every production file test-referenced.
- Validation modified nothing in `lattice`; all artefacts at fresh `/tmp/lattice-v01-*` roots.

## Per-scope verdicts

| Scope | Deliverable | Verdict |
|---|---|---|
| VS-1 CP-4 reproduction challenge | D-V6 | **REPRODUCED — all 8 components** (2 beyond certification evidence) |
| VS-2 Repository truth inspection | D-V2 | **NO MATERIAL DIVERGENCE** |
| VS-3 Provider equivalence challenge | D-V3 | **NO MATERIAL DIVERGENCE** (1 observation) |
| VS-4 SD-1 challenge | D-V4 | **REPRODUCED & STRENGTHENED** (4 runs vs 3) |
| VS-5 Doctrine challenge | D-V5 | **NO COUNTEREXAMPLE SUSTAINED** (2 live probes) |
| VS-6 M-5 achievement review | D-V7 | **SUSTAINED — M5-1..M5-10 re-derived** |

## Success criteria scorecard

| Criterion | Result |
|---|---|
| No Material Repository Truth Divergence | **MET** |
| No Material Certification Error | **MET** |
| No Material Doctrine Violation | **MET** |
| No Material Provider Divergence | **MET** |

## Offered outcome

**VALIDATED WITH OBSERVATIONS** — all four success criteria met; three non-blocking observations carried (V-F-1 sqlite bootstrap root nuance; V-F-2 stale repo-root binaries; V-F-3 live postgres smoke not re-executable post-chain). No remediation indicated; nothing certified requires repair or re-certification.

## Non-claim statement

This package exercises no Authority act: no validation determination, no tranche closure, no milestone determination, no certification execution, no governance authority, no commits. VE-1..VE-8 held. CP-4 and M-5 remain ACHIEVED pending the Authority's validation determination. Register Revision 11 unchanged; CP-1/CP-2/CP-3 and M-4 preserved; all thirteen standing pauses unlifted.

## Deliverable index

| ID | Deliverable | File |
|---|---|---|
| D-V1 | Validation Execution Record | `ECOS-F-7-V-01-execution-record.md` |
| D-V2 | Repository Truth Validation Report | `ECOS-F-7-V-01-dv2-repository-truth-validation-report.md` |
| D-V3 | Provider Equivalence Validation Report | `ECOS-F-7-V-01-dv3-provider-equivalence-validation-report.md` |
| D-V4 | SD-1 Validation Report | `ECOS-F-7-V-01-dv4-sd1-validation-report.md` |
| D-V5 | Governance Doctrine Challenge Report | `ECOS-F-7-V-01-dv5-governance-doctrine-challenge-report.md` |
| D-V6 | CP-4 Certification Challenge Report | `ECOS-F-7-V-01-dv6-cp4-certification-challenge-report.md` |
| D-V7 | M-5 Achievement Challenge Report | `ECOS-F-7-V-01-dv7-m5-achievement-challenge-report.md` |
| D-V8 | Validation Findings & Recommendations | `ECOS-F-7-V-01-dv8-validation-findings-recommendations.md` |
| D-V9 | Independent Validation Determination Package | `ECOS-F-7-V-01-dv9-independent-validation-determination-package.md` |
| — | Commission act (verbatim) | `ECOS-F-7-V-01-commission-authority-act.md` |

## Completion statement

ECOS-F:7:V-01 is complete on the basis that: all six validation scopes were executed with fresh, disproof-seeking evidence; certification claims were reproduced rather than accepted; repository truth, provider equivalence, restart equivalence, doctrine claims and M-5 achievement were independently challenged with no material divergence, error, violation or sustained challenge found; observations are classified and carried; and the Authority possesses sufficient evidence to issue the ECOS-F:7:V-01 Validation Determination and, if supported, to progress toward the ECOS-F:7 Tranche Closure Determination.
