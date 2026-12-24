# F18-3-D6 — Security-Negative and Regression Ledger

**Instrument:** AUTHORITY-ECOS-F-18-F18-3-P5-R-SECURE-SERVICE-FOUNDATION-IMPLEMENTATION-01 (ISSUED / BINDING / OPERATIVE)
**Executor:** Zed (FM-M7 Fugue-Fast) · **Authority:** figurativelycthulhu · **Date:** 2026-12-24
**Stages:** F18-3.5 · **Gates served:** AC-18, AC-19 · **Evidence:** full-suite regression of record + all 46-case dispositions (D7 §3)

## 1. Security-negative population (nothing weakened)

All twelve security-negative behaviours of the matrix are evidenced by executed tests; none was weakened, skipped or reduced to a design-only claim:

| Negative behaviour | Tests |
|---|---|
| Anonymous privileged execution refused | SEC3-01 |
| Test-only bypass inactive in production | SEC3-02 |
| Cross-principal credential confusion refused | SEC3-03 |
| Privilege escalation via admission refused | SEC3-04 |
| Path/endpoint traversal to protected operations refused | ADM-04b, SEC3-05 posture |
| Failed admission setup cannot fall back to privileged execution | SEC3-06 |
| Secret-bearing request rejected and never echoed | SEC3-07 |
| Missing trust/delegation data fails closed | SEC3-08 |
| Service key alone cannot act as a user | DEX-02 |
| Revoked/expired/suspended fail closed (all layers) | SVC-04/05/06, DEX-03/04/06, INT-05 |
| Internal failure reason excluded from edge responses | ADM-04 |
| No default network binding under default configuration | ADM-01, ADM-06 |

## 2. Regression of record (authoritative run)

Command: `GOPROXY=off go clean -testcache && GOPROXY=off go test ./... -v` at lattice `5ebd1e5` (log of record `/tmp/f18-3-full-verbose.txt`):

| Metric | Baseline (F18-2 GREEN) | F18-3 run | Delta |
|---|---|---|---|
| Top-level tests | 1881 | **1922** | +41 |
| Passed | 1877 | **1918** | +41 |
| Failed | 1 | **1** | 0 |
| Skipped | 3 | **3** | 0 |
| Subtests passed | 1657 | **1657** | 0 |

**Delta reconciliation:** +41 = 35 new `internal/service` tests + 6 new `cmd/lattice` INT tests. Every added test is accounted for; no existing test was removed, renamed-away or weakened.

## 3. Failure and skip attribution (every failure/skip attributed — AC-18)

- **FAIL 1 — `TestAbsenceGoldenEstate`**: the standing, unwaived, AB-3-attributed exclusion-plane failure. Cause in this run — `absence_validation_test.go:200: AB-3 (Realised-source absence) failed over the real estate: 2 excluded-plane occurrence(s): func TestIRT18NoNetworkNoFederation (../internal/iceberg/iceberg_test.go (stem federat)); ident TestIRT18NoNetworkNoFederation (../internal/iceberg/iceberg_test.go (stem federat))` — **byte-identical** to the cause recorded in the accepted F18-2 baselines of record (F18-2-ALL_DELIVERABLES L420; F18-2-D6 L110). `internal/iceberg` and its tests are untouched by `5ebd1e5`. Carried, NOT waived, NOT fixed.
- **SKIP 1..3**: the 3 gated live-LLM skips, identical to every baseline of record.
- No other failure, no unexplained regression, no flake observed.

## 4. Static checks

- `go vet ./...` — clean.
- `gofmt` — clean except the 2 pre-existing deviations of record (`internal/contract/gen/latticecontracts_gen.go`, `internal/harness/harness.go`); no new deviation introduced.

## 5. Predecessor population preservation (REG3-01..04)

- REG3-01 — F18-1 identity/credential suite: fully green in the run of record (`internal/identity` ok, cached state re-verified by the clean-testcache run).
- REG3-02 — CLI/CI-1 profile suite: fully green (`internal/profile` ok 0.936s incl. the new additive resolution surface).
- REG3-03 — F18-2 delegation/trust suite: fully green (`internal/trustfabric` ok).
- REG3-04 — WS-B-3 governance contracts unchanged: `internal/operator` untouched; governance refusal precedence verified at the boundary (EFF-02).

## 6. Outstanding concerns

The standing AB-3 failure remains outside F18-3 scope under its existing governance constraints, as in every accepted baseline since F18-1. It is not a waiver candidate in this milestone return.
