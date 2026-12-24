# F18-5-D9 — Full Regression and Baseline Reconciliation

Programme: ECOS, Ecosystem Expansion
Tranche: ECOS-F:18
Milestone: F18-5
Deliverable: F18-5-D9 of 12 (commission §17)
Status: COMPLETE

## Regression of record

- Exact test command: `GOPROXY=off go clean -testcache; GOPROXY=off go test ./... -v -count=1` (Lattice repo, module `github.com/chorais/lattice`).
- Exact implementation commit of record: `e41f5ad` (lineage `f6c1663` ← `9d370b0` ← `e41f5ad`).
- Evidence log of record: `/tmp/f18_5_regression_corrective.txt` (post-correction, definitive; supersedes the STOP-phase log).

## Results

| Metric | F18-4 accepted baseline | F18-5 STOP baseline | F18-5 corrective (of record) |
|---|---|---|---|
| Top-level tests | 1,988 | 2,054 | 2,066 |
| Passed | 1,984 | 2,050 | 2,062 |
| Failed | 1 | 1 | 1 |
| Skipped | 3 | 3 | 3 |
| Subtests passed | 1,657 | 1,835 | 1,835 |

## Delta analysis

- Corrective vs STOP baseline: exactly +12 top-level (DUPX-01..12), zero subtest delta, zero unexplained regression.
- Corrective vs accepted F18-4 baseline: +78 top-level (66 F18-5 integration + 12 DUPX) and +178 subtests — all attributed: 12 IA5 + 10 E2E5 + 12 RI5 + 14 MR5 + 12 PS5 + 6 RISK5 = 66 (`internal/f18integration`), plus 12 DUPX (`internal/distregistry`); subtest growth from subtest-bearing F18-5 tests.
- New test population: 78 top-level tests, all named 1:1 with commission matrix cases (except DUPX, named 1:1 with the corrective matrix).
- Regression (REG5) cases: REG5-01..10 discharged through this full regression — F18-1 identity, F18-2 Trust Fabric, F18-3 service, CLI/CI-1 and CLI/CI-2, F18-4 registry and Mesh populations all preserved within the suite; no new unexplained failure.

## Failure attribution

Sole failure: `TestAbsenceGoldenEstate` — the standing, unwaived, AB-3-attributed exclusion-plane failure, with the baseline 2-occurrence iceberg signature (`TestIRT18NoNetworkNoFederation`, stem `federat`). Disposition: **AB-3-ATTRIBUTED / CARRIED / NOT WAIVED** — byte-identical in cause to the accepted F18-3 and F18-4 baselines. This is not a new regression and is not attributable to F18-5 work.

## Skips

Three gated live-LLM skips (`TestLLMPhase1Golden`, `TestLLMPhase2Dark`, `TestLLMPhase3Adversarial`) — pre-existing, attributed, unchanged.

## Formatting and vet

- `gofmt`: clean except the 2 pre-existing formatting deviations of record (carried, outside F18-5 scope, unwaived).
- `go vet`: clean.

## Baseline reconciliation note

The F18-3/F18-4 acceptance and regression baselines are reconciled: every prior accepted baseline is a strict subset of the current suite state apart from the sole carried AB-3 failure. The F18-3 matrix-count discrepancy (46 vs 49) remains reconciled per the F18-3 closure addendum and is not reopened.

*End of F18-5-D9.*
