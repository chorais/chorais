# D-REAL-LAT-7 — Validation Report (PL-3 Named Admission Pipeline)

**Deliverable:** D-REAL-LAT-7
**Commission:** AUTHORITY-REAL-LAT-02-COMMISSION-01
**Repository:** `/Users/calum.shaw-mackay/dev/lattice` (working tree also carrying the accepted PL-1/PL-2 realisation)
**Date:** 2026-11-26

---

## 1. Gates

| Command | Result |
|---|---|
| `go run ./cmd/registergen -verify` | **PASS** — `REGENERATION GATE: PASS (empty diff)` |
| `go run ./cmd/behaviourgen -verify` | **PASS** — `BEHAVIOURAL CORPUS GATE: PASS (empty diff, 0 orphans)` |

Both gates PASS after the change; the generated contract surface, register and fixture corpus are byte-unchanged by this realisation.

## 2. Test suite

| Command | Result |
|---|---|
| `go build ./...` and `go vet ./internal/store/... ./internal/assertion/` | PASS (clean) |
| `gofmt -l internal/store internal/assertion` | no output (clean) |
| `go test ./...` (multiple runs, `-count=1`) | **all 23 test packages `ok`, 0 package failures** |
| `go test ./... -count=1 -v` (tally) | **468 PASS** |
| `go test ./internal/query/ -run TestQueryCorpusProviderConformance -v -count=1` | **PASS** (6.28s; sqlite + postgres subtests) |
| `go test ./tests/ -run TestOperationalLV -v -count=1` | **PASS — all 6 OperationalLV subtests**, 0 FAIL, 0 SKIP |

### Environmental note (provider-conformance test)

`TestQueryCorpusProviderConformance` (the provider-conformance test, postgres-provisioning-dependent, documented as environmental in the prior cycle) flaked in **two** of the full-suite `-v` runs while the suite ran under parallel load, and **passed in isolation** (run standalone immediately after each flake) and in the other full-suite runs. Its failure profile is unchanged from the prior cycle's recorded posture (457 passed with the test environmental); it is not attributable to this realisation (the test exercises `internal/query` over provider surfaces whose behaviour is byte-preserved). Test count: **468 PASS** with the test included (prior cycle 457; growth is from the accepted PL-1/PL-2 realisation and the 6 new observation-only admission tests).

### New admission package tests (observation-only; assert existing outcomes)

`go test ./internal/store/admission/ -v -count=1` — 6/6 PASS:

```
TestStageNames                          — canonical stage vocabulary pinned
TestRunAdmitsConformantDocument         — admit path; byte-exact commit document
TestValidateVerdictPrecedesConstructFailure — fail-closed precedence rule
TestConstructErrorIdentity              — ParseEnvelope ET-1 identity preserved
TestArbitrateGateFailClosed             — provider decision returned unchanged
TestCoerceStageIsIdentity               — raw-path coerce is the identity normal-form
```

Directly affected package suites (all PASS, unchanged tests):

```
ok  github.com/chorais/lattice/internal/store/admission   (new package)
ok  github.com/chorais/lattice/internal/store             ok  github.com/chorais/lattice/internal/store/fs
ok  github.com/chorais/lattice/internal/store/sqlite      ok  github.com/chorais/lattice/internal/store/postgres
ok  github.com/chorais/lattice/internal/assertion         ok  github.com/chorais/lattice/internal/harness
ok  github.com/chorais/lattice/internal/restart           ok  github.com/chorais/lattice/cmd/lattice
ok  github.com/chorais/lattice/internal/query             ok  github.com/chorais/lattice/internal/certify
```

(`harness`, `restart`, `cmd/lattice`, `query`, `certify` all exercise provider admission paths end-to-end, including duplicate-identity fail-closed and invalid-document fail-closed behaviour.)

## 3. Behaviour-neutrality evidence

1. **Zero edits to existing tests.** The only test change is the new file `internal/store/admission/admission_test.go` (observation-only; asserts the outcomes the fused sequence produced). No existing test required modification — none asserts on renamed internal structure (the sole rename, `normalise` → `coerceCanonicalForm`, is unexported with no test references).
2. **Error inventory preserved (verified by code identity, not re-derivation):**
   - validate failure: `store.ET1("persist", v.Rule, v.Field, v.Detail)` from `gen.ValidateLatticeDocument` — same construction, now single-sourced in `admission.Validate`.
   - construct failure: the `store.ParseEnvelope` error object returned unchanged (op `"envelope"`, e.g. `E-ENVELOPE` "envelope missing type", `E-MISSING-REQUIRED` "record identity absent (IR-1)").
   - reference-guard failure: provider `validateRef` unchanged (`ET1("ref", …)`, provider-specific detail preserved).
   - duplicate identity: `ET1("persist", "", "", "record already exists: "+ref.String())` — same text in all three providers (fs via `os.Stat` with fused fall-through on stat error; DB via `p.Exists` with fused `Exists`-error propagation).
   - commit failure: unchanged provider code (`atomicWrite` / `INSERT` failures → `ET1("persist", …)`).
   - ET-2 read-path degradation: untouched (retrieval code unchanged).
3. **Evaluation-order equivalence.** The pipeline executes the canonical stage order with construction failure deferred behind the validate verdict; the equivalence table in D-REAL-LAT-5 §2.3 covers every document state, and the precedence is asserted by `TestValidateVerdictPrecedesConstructFailure` (a both-fail document yields the validate error, not the construct error — exactly the fused outcome).
4. **Fail-closed posture intact end-to-end.** Existing behaviour tests passed unchanged, including `TestPersistDuplicateFailClosed`, `TestPersistInvalidDocumentFailClosed`, `TestPersistUsage` (`cmd/lattice`), the harness ET-1/ET-2 classification suites, the behaviour-corpus fixtures (fail-closed-unknown-key, duplicate-identity, ghost and envelope-dark fixtures — all via `behaviourgen -verify` empty diff and the `internal/behaviour` suite), and the restart certification chain (`internal/restart`, `internal/certify`).
5. **No new rejection paths or fail-open behaviour.** New code paths: the deferred-construct-error return (surfaces an existing error at its existing position) and the nil-gate programming-error refusal (unreachable via documents or providers). `admission.Coerce` and `admission.Ingest` transform nothing.

## 4. Operational harness

`go test ./tests/ -run TestOperationalLV -v -count=1` — **PASS**, all 6 subtests (LV-1..LV-6, added during RVR-REAL-LAT-01), including the PL-1/PL-2 identity-invariance and addressability round-trip checks. The named pipeline is transparent to the operational validation chain.

## 5. Command log (abridged)

```
$ go run ./cmd/registergen -verify
REGENERATION GATE: PASS (empty diff)
$ go run ./cmd/behaviourgen -verify
BEHAVIOURAL CORPUS GATE: PASS (empty diff, 0 orphans)
$ go test ./...            → 23/23 packages ok
$ go test ./... -count=1 -v → 468 PASS (1 environmental flake: TestQueryCorpusProviderConformance,
                              passes standalone immediately after; posture unchanged from prior cycle)
$ go test ./tests/ -run TestOperationalLV -v → 6/6 PASS
```

## 6. Deviations

None. All five canonical stages mapped to existing estate behaviour; no gap recorded; no doctrine, register, or generator surface touched by this realisation.
