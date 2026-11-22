# ECOS-F:4:5 — D-4 Fixture & Test Evidence Report

## Status

Submitted for Authority Acceptance Review.

## 1. FF Fixture Population (all mechanically generated)

68 new files under `tests/fixtures/generated/`:

| Class | Positives | Negatives | Per-class set |
|-------|-----------|-----------|---------------|
| FF-EVOLUTION-STATE | 1 | 7 | cardinality, malformed-value, missing-required, ref-null, unknown-field, version-violation, yaml-profile-alias |
| FF-EVOLUTION-EVIDENCE | 1 | 7 | same set |
| FF-EVOLUTION-CANDIDATE | 1 | 7 | same set |
| FF-MATURITY-EVIDENCE | 1 | 10 | 7 basics + ref-untyped, ref-wrong-type, ref-embedding |
| FF-MATURITY-CANDIDATE | 1 | 10 | 7 basics + ref triple |
| FF-DISSONANCE-EVIDENCE | 1 | 10 | 7 basics + ref triple |
| FF-DISSONANCE-CANDIDATE | 1 | 10 | 7 basics + ref triple |
| **Total** | **7** | **61** | |

Negative-rule breakdown across the 61: E-UNKNOWN-FIELD 7, E-MISSING-REQUIRED 7, E-CARDINALITY 7, E-MALFORMED-VALUE 7, E-YAML-PROFILE 7, E-VERSION 7, E-REF-TYPING 19 (7 ref-null + 4×3 set-form triple). **Zero enum-violation negatives — no FF field contracts a closed set (FF-G-3; recorded-not-enumerated posture; nothing fabricated).**

All 68 fixtures declare `revision: 11`.

## 2. Register-Authoritative Negative Posture

- `ref-null` negatives **return** in FF: every FF class carries exactly-one singular references (`Subject` on all seven; plus `Supporting State`, `Evidence` on the Evolution surfaces), so an exactly-one-null reference is a contracted violation. This contrasts with the FD/FE cohort (OBS-4:4-B: all cohort singular refs zero-or-more → no ref-null negatives by register authority). Recorded as OBS-4:5-C.
- Set-form reference triples present on all four set-form classes (min-count-free sets, golden first-rule identity preserved).
- No `min_count` floor exists anywhere in the FF cohort (5 set-form fields are all zero-or-more).

## 3. Corpus State

- Total fixture files: 402 (401 fixtures + `index_gen.yaml`).
- Corpus growth: 333 → 401 entries (+68).
- Index: 401 entries, complete, no orphans (certification INDEX gate).

## 4. Legacy Fixture Behaviour

- 298 pre-existing fixtures regenerated: **revision-line-only change** (10 → 11), zero content drift.
- 35 version-violation negatives: **byte-identical** (revision 99 by design — structural non-conformance fixtures never adopt a live revision).
- 0 fixtures deleted.

## 5. Test Execution

`go test ./...` — **PASS, all packages** (fresh, non-cached runs where failure-relevant): `internal/registergen` (generator self-tests incl. identifier-derivation table), `internal/assertion`, `internal/certify`, `internal/harness`, `internal/identity`, `internal/restart`, `internal/store/fs`, `internal/store/sqlite`, `internal/store/postgres`, `tests` (contracts + revision envelope). No test file was edited at any point during execution (tests/ byte-identical to baseline).

Notable: the first test run failed exactly at the FF positive fixtures (`E-MALFORMED-VALUE (Evaluation Window): unhandled contract type: TemporalInterval` across `tests` and `internal/store/sqlite`) — the engine gap of OBS-4:5-A. After the disclosed engine correction and regeneration, the full suite passed with no test edits.

## 6. Certification Fixture Verdicts (summary; full battery in D-6)

Every FF fixture's reported rule matched its contracted expectation — 7 accepted (one per class, provider `admitted`) and 61 rejected with correct rule identity, validator verdict and provider verdict agreeing on all 68.
