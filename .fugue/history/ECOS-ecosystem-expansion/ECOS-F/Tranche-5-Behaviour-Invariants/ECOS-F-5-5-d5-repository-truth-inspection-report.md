# ECOS-F:5:5 D-5 — Repository Truth Inspection Report

Work unit ECOS-F:5:5. Deliverable D-5 per the commission: CP-2 C-8 —
closing repository truth inspection, non-sampled, of implementation,
tests, fixtures, evidence, generation and documentation; Claim →
Repository Reality for every certification claim; documentation never
counts as implementation. Status: Submitted for Authority Disposition
Review (no self-acceptance).

## 1. Complete Artefact Inventory (non-sampled)

Layer-2 engine (`internal/semantic/`):

| File | LOC | Role |
|---|---|---|
| engine.go | 684 | B-1 evaluation engine incl. routed obligations |
| corpus.go | 254 | realised-corpus loading |
| outcome.go | 175 | outcome model (incl. OBS-4:3-C/OBS-4:4-C merged surface) |
| view.go | 171 | evaluation view |
| classify.go | 97 | invariant classification (259 total) |
| engine_test.go | 530 | 22 test functions |
| **Production total** | **1,381** | |
| **Test total** | **530** | |

Behaviour package (`internal/behaviour/`):

| File | LOC | Role |
|---|---|---|
| behaviour.go | 495 | behaviour core + B-2 ladder driver surfaces |
| ladder.go | 247 | B-2 fact-status ladder evaluation |
| relationship.go | 181 | B-3 relationship lifecycle |
| collection.go | 393 | B-4 collection behaviour |
| machine.go | 244 | B-5 lifecycle state machines |
| trust.go | 338 | B-6 trust evaluation |
| visibility.go | 241 | B-7 visibility evaluation |
| estate.go | 150 | X-12 estate policy consumption |
| behaviour_test.go | 1,198 | behaviour battery (116 top-level tests PASS) |
| trust_test.go | 270 | 15 test functions |
| visibility_test.go | 212 | 10 test functions |
| estate_test.go | 109 | 5 test functions |
| integration_test.go | 277 | 3 integration test functions |
| **Production total** | **2,289** | |
| **Test total** | **2,066** | |

Fixtures: 29 + index under `tests/fixtures/generated/behaviour/` (D-3).
`internal/record/` is empty (expected at this programme stage).

## 2. Claim → Repository Reality (behaviour claims)

Every behaviour claim made across ECOS-F:5:1..5:4 was inspected against
source and tests:

| Claim | Source artefact | Test artefact | Reality |
|---|---|---|---|
| Layer-2 engine over 259 invariants | `internal/semantic/engine.go`; `classify.go` documents 259 total | `engine_test.go:73` asserts `Invariants == 259`; `:108` asserts 259 matrix rows | CONFIRMED |
| OBS-4:3-C / OBS-4:4-C merged routed obligation | `outcome.go:6-7` (merged surface); engine evaluation paths | semantic engine tests PASS | CONFIRMED |
| TemporalInstant bare-shape enforcement | `engine.go:161` `evaluateTemporalInstants` (ISO-8601 instant semantics) | `TestTemporalInstantNegative`, `TestTemporalInstantRequiresExplicitOffset` PASS | CONFIRMED |
| B-2 fact-status ladder | `ladder.go` | ladder tests in behaviour battery | CONFIRMED |
| B-3 relationship lifecycle (two machines, twelve-rule inventory) | `relationship.go` | behaviour + integration tests | CONFIRMED |
| B-4 collection behaviour (six actions, twenty-nine rules) | `collection.go` | behaviour + integration tests | CONFIRMED |
| B-5 lifecycle state machines | `machine.go` | behaviour + integration tests | CONFIRMED |
| B-6 trust evaluation | `trust.go` | `trust_test.go` 15 functions PASS | CONFIRMED |
| B-7 visibility evaluation | `visibility.go` | `visibility_test.go` 10 functions PASS | CONFIRMED |
| X-12 estate consumption | `estate.go` | `estate_test.go` 5 functions PASS | CONFIRMED |
| B-12 non-mutation | standing gates (`registergen -verify`, `certify` DRIFT) | VB-6/VB-7 fresh PASS | CONFIRMED |
| Trust Never Cached | evaluation-at-use implementation | `TestTrustNoCache` PASS | CONFIRMED |
| Visibility Evaluated At Access | evaluation-at-access implementation | `TestVisibilityAssertionNoCache` PASS | CONFIRMED |

No documentation-only claims were accepted; no claim relied on narrative
without a code or test artefact.

## 3. DI-4 Verification (generator/store untouched)

Filesystem inspection: no `.go` file under `internal/contract/gen` or
`internal/store` was modified on 2026-11-20 (the ECOS-F:5:5 execution
window). Therefore the DI-4 trigger condition is NOT MET and no direct
generator/store test obligation arose. This also corroborates AC-15/AC-26
(Register Revision 11 and layer-1 unchanged).

## 4. Shadow-Implementation Search

Full search of `internal/` and `cmd/` non-test Go sources for `TODO`,
`FIXME`, `XXX`, `panic("not implemented")` and "unimplemented" markers:
**zero matches**. No shadow, stub or placeholder implementation exists in
the runtime estate. The one deliberate placeholder — `cmd/lattice/main.go`
(an empty `main()` documented in-file as the WP-03 toolchain proof) — is
pre-existing, declared, and outside ECOS-F:5 scope. `internal/record/`
remains empty as expected.

## 5. Findings & Observations Surfaced (no self-remediation)

**OBS-5:5-A (resolved during execution; recorded for the record).** The
initial fresh unit battery (VB-3) reported 16 skips. Non-sampled census
root-caused all 16 to a single class: PostgreSQL-reachability guards —
15 in `internal/store/postgres/postgres_test.go` via the
`serverReachable`/`provisionForTest` helper family (skip sites at lines
61, 419, 474) and 1 in `internal/restart/restart_test.go`
(`TestTwoPhaseRestartPostgres`, skip at line 258). The local PostgreSQL
15 server was stopped; it was started (`brew services start
postgresql@15`), and the affected packages were re-run fresh: 0 skips,
all PASS. The complete battery was then re-executed in full: 13 packages
ok, 1,019 test executions, 239 PASS, **0 SKIP, 0 FAIL**. No provider was
excluded from certification. The guards are honest environment guards
(they skip with a directive, never fail silently); the finding is
recorded because the certification posture depends on server
availability, and the disposition review should know the battery is only
fully skip-free with PostgreSQL running.

**OBS-5:5-B (recorded, not remediated).** `cmd/restartcheck` sqlite
persist fails closed with ET-1 when the `-storage` root does not
pre-exist (the sqlite provider opens `file:<root>/records.db`; the
filesystem provider creates its own root; the in-repo tests always pass
an existing `t.TempDir()`). The battery resolved this by creating the
directory before invocation. No code was changed. Destination: future
commissioning decision if normalisation is desired.

**OBS-5:5-C (recorded, no action taken).** The semantic engine's
duplicate-key detection skip guard (`engine_test.go:294`, "layer-1
rejects duplicate identity keys; layer-2 detection unreachable
post-gate") did not trigger during the battery — the duplicate-key
detection test executed and passed. The guard remains correctly
positioned as documentation of the layer-1 shielding posture.

## 6. Documentation Reality

Governance documentation in `chorais` was treated as governance
narrative only. No implementation claim in this work unit's estate rests
on documentation: every claim above maps to a named source file and a
named executed test.

Determination: CP-2 C-8 — COMPLETE; repository truth established.
