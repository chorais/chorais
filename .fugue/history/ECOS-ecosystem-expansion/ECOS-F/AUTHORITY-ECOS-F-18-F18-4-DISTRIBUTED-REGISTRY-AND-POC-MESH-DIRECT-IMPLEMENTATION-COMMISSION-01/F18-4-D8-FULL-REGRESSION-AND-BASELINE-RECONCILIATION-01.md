# F18-4-D8 — Full Regression and Baseline Reconciliation

**Instrument:** AUTHORITY-ECOS-F-18-F18-4-DISTRIBUTED-REGISTRY-AND-POC-MESH-DIRECT-IMPLEMENTATION-COMMISSION-01 (ISSUED / BINDING / OPERATIVE)
**Stage:** F18-4.6
**Executor:** Zed (FM-M7 Fugue-Fast) · **Authority:** figurativelycthulhu · **Date:** 2026-12-24
**Definitive implementation commit:** lattice `f6c1663`

## 1. Regression of record

Command: `GOPROXY=off go clean -testcache && GOPROXY=off go test ./... -v` at lattice `f6c1663`.

| Metric | Accepted F18-3 baseline | F18-4 result | Delta |
|---|---|---|---|
| Top-level tests | 1,922 | **1,988** | +66 |
| Passed | 1,918 | **1,984** | +66 |
| Failed | 1 | **1** | 0 |
| Skipped | 3 | **3** | 0 |
| Subtests passed | 1,657 | **1,657** | 0 |
| New unexplained failures | — | **0** | — |

## 2. Delta attribution (REGRESS4-05)

The +66 top-level delta is fully attributed:

| Package | New tests | Content |
|---|---|---|
| `internal/distregistry` | 20 | REG4-01..10 (10), store-level SYNC-02..09 (8), SEC4-01/SEC4-05 store-level (2) |
| `internal/mesh` | 46 | MESH-01..10 + SYNC-01..10 + SEC4-01..06 (`mesh_test.go`, 26); AUTH4-01..10 + FAIL4-01..10 (`authority_failure_test.go`, 20) |
| **Total** | **66** | Exactly the new F18-4 populations; no unrelated population changed |

## 3. Standing failure (REGRESS4 carries the qualification)

The sole remaining failure is **`TestAbsenceGoldenEstate`** — the standing AB-3 exclusion-plane condition, byte-identical in cause to every accepted baseline of record (F18-1, F18-2, F18-3). It remains:

- Attributed to the standing AB-3 exclusion-plane condition.
- Outside the F18-4 implementation scope.
- **Unwaived.** F18-4 GREEN does not constitute a waiver.

The regression is accepted against the established baseline, not represented as an entirely passing full suite.

## 4. Skips

The 3 skipped tests are the gated live-LLM population (`TestLLMPhase1Golden`, `TestLLMPhase2Dark`, `TestLLMPhase3Adversarial`) — unchanged from baseline, attributed to the standing LLM-gate condition, outside F18-4 scope.

## 5. Quality gates

- `go vet`: clean (all packages).
- `gofmt`: clean except the two pre-existing deviations of record (`internal/contract/gen/latticecontracts_gen.go`, `internal/harness/harness.go`) — unchanged, outside F18-4 scope.
- No formatting deviations introduced.

## 6. F18-3 matrix-count discrepancy reconciliation (CK-03)

The F18-3 test-matrix count discrepancy (reported 46/46 against enumerated populations summing to 49) was reconciled during F18-4.0 entry in the dedicated addendum **`F18-3-TEST-MATRIX-COUNT-RECONCILIATION-ADDENDUM-01.md`** in the F18-3 directory, recorded at the Authority's direction: the canonical matrix inventory was reconciled against executed evidence additively, the original return preserved unrewritten, and the reconciliation confirmed **no unexecuted mandatory security test** — the discrepancy was a recording arithmetic inconsistency, not missing evidence. No STOP condition was triggered.

## 7. REGRESS4 disposition

| Case | Requirement | Result |
|---|---|---|
| REGRESS4-01 | F18-1 identity regression preserved | PASS — identity population unchanged, 0 new failures |
| REGRESS4-02 | F18-2 Trust Fabric regression preserved | PASS — trustfabric population unchanged |
| REGRESS4-03 | F18-3 secure-service regression preserved | PASS — service population unchanged |
| REGRESS4-04 | CLI/CI-2 regression preserved | PASS — INT population unchanged |
| REGRESS4-05 | Full Lattice regression attributed | PASS — §1–§2 above; delta fully attributed |
| REGRESS4-06 | Protected surfaces, pauses and scratch preserved | PASS — D10 |
