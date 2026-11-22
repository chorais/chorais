# D-V8 — Validation Findings & Recommendations (ECOS-F:7:V-01)

**Date:** 2026-11-22 · **Scope:** consolidated findings · **Posture:** disproof-favouring

## Findings register

| ID | Finding | Classification | Evidence |
|---|---|---|---|
| V-F-1 | SQLite bootstrap root requirement: filesystem `persist` auto-creates its storage root; sqlite `persist` fails with `unable to open database file (14)` when the root is absent (reproduced once during validation, resolved by `mkdir -p`). No equivalence, persistence or restart claim depends on root auto-creation; consistent with CP-3-era chain usage. | Observation (non-blocking) | D-V1 §6; D-V3 |
| V-F-2 | Stale untracked repo-root binaries (`lattice`, `restartcheck`) may lag the work estate. Validation used `go run` exclusively. Same observation carried from :7:5 D-8. | Observation (non-blocking) | D-V1 posture |
| V-F-3 | Live third-provider (postgres) CLI smoke not re-executable post-chain because the chain's final `verify` disposes the store by design. Postgres equivalence covered by corpus provider-conformance tests + four-run compare estate. | Observation (non-blocking) | D-V3 scope limits |
| V-F-4 | Cache/memo grep sweep over :7 production estates returns 32 hits, all comment-text doctrine assertions; zero executable memoisation. | Observation (informational — strengthens certification) | D-V5 |
| V-F-5 | Validation produced evidence beyond certification: a fourth SD-1 run (filesystem determinism re-run), a live assessment-idempotence zero-grant probe, and a live cross-provider FD-record byte-identity check. | Observation (informational) | D-V1, D-V4, D-V6 |

## Material divergences

**None.** Zero blockers, zero material findings, zero sustained challenges.

## Scorecard against commission success criteria

| Success criterion | Result |
|---|---|
| No Material Repository Truth Divergence | **MET** (D-V2) |
| No Material Certification Error | **MET** (D-V6) |
| No Material Doctrine Violation | **MET** (D-V5) |
| No Material Provider Divergence | **MET** (D-V3) |

## Recommendations to the Authority

1. **Adopt outcome VALIDATED WITH OBSERVATIONS** — all four success criteria met; three non-blocking observations carried (V-F-1..V-F-3).
2. **Carry V-F-1 and V-F-2 into the closure estate** as recorded observations (operator/bootstrap nuance and stale-binary hygiene) — neither affects any certified claim; V-F-2 would be naturally resolved by the Authority's commit of the work estate.
3. **No remediation commission is indicated.** Nothing validated requires implementation, repair or re-certification.
4. The evidence supports **ECOS-F:7:V-01 Validation Determination**, and, if the determination supports it, progression toward the **ECOS-F:7 Tranche Closure Determination** (which remains an independent protected Authority act).

## Exclusions held

VE-1..VE-8 held throughout: no implementation, no certification execution, no feature development, no governance authority, no tranche closure, no milestone determination, no :9/:11 activity. Register Revision 11 unchanged; CP-1/CP-2/CP-3 and M-4 preserved; all thirteen standing pauses unlifted.
