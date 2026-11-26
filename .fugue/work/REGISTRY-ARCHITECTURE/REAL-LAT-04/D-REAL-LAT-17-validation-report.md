# D-REAL-LAT-17 — Validation Report

**Deliverable:** D-REAL-LAT-17
**Commission:** REAL-LAT-04 (PL-5 "Registry Seam Activation")
**Programme:** REGISTRY-ARCHITECTURE
**Repository:** `/Users/calum.shaw-mackay/dev/lattice` (uncommitted working-tree diff; nothing committed)
**Register revision:** 14
**Date:** 2026-11-26

This document records every validation requirement with its command and outcome. All outcomes below were observed on the working tree as delivered; evidence symbols are real test names verified passing.

---

## 1. Estate gates

| Gate | Command | Outcome |
|---|---|---|
| Contract regeneration | `go run ./cmd/registergen` | **PASS** — `GENERATION: OK` |
| Regeneration verify | `go run ./cmd/registergen -verify` | **PASS** — `REGENERATION GATE: PASS (empty diff)` |
| Behavioural corpus regeneration | `go run ./cmd/behaviourgen` | **PASS** — `GENERATION: OK` |
| Behavioural corpus verify | `go run ./cmd/behaviourgen -verify` | **PASS** — `BEHAVIOURAL CORPUS GATE: PASS (empty diff, 0 orphans)` |
| Full test suite | `go test ./...` | **PASS** — 26 packages `ok`, 0 `FAIL`, 7 packages with no test files (exact counts from the run log) |

Test-volume context: 507 top-level `func Test` declarations across `internal/` and `tests/` (verified by source count). The suite includes the postgres-backed provider suites; all green.

## 2. Commission validation requirements

| # | Requirement | Evidence (command → outcome) |
|---|---|---|
| V-1 | **Seam instantiation** | `go test ./internal/registryseam/` → ok; `TestSeamConstructionOverRealRegister`, `TestSeamConstructionFailsClosed` (`internal/registryseam/seam_test.go`); `TestSeamInstantiation` (RV-1, `tests/registry_seam_validation_test.go`) → PASS: seam constructs over the real revision-14 register; declared regime RG-1, modes `[chorais plugins]`, failure classes `[FF-4]`, 6 bounds; refuses nil source and revision drift |
| V-2 | **Resolution execution** | `TestSeamResolutionExecution` (RV-2) → PASS: all three modes resolve deterministically (`FA-ASSERTION` class, `assertion://**`/`assertion://*` scheme, `chorais://FA-ASSERTION` registry) with regime RG-1 and revision 14 bound into each outcome; `TestSeamResolvesClassDesignation`, `TestSeamResolvesKnowledgeScheme`, `TestSeamResolvesRegistryExactDesignation` |
| V-3 | **Resolution arbitration** | `TestSeamArbitration`, `TestSeamArbitrationPartitionIsTotal` (seam tests) + `TestSeamResolutionArbitration` (RV-3) → PASS: partition total and mutually exclusive over class/scheme/registry designations; arbitration outcome-independent; mode/scheme non-aliasing construction-guaranteed |
| V-4 | **Typed failure emission** | `TestSeamTypedFailureEmission` (RV-4) + `TestSeamTypedFailures` → PASS: every failure a typed `*Failure` in the closed kind set; FF-4 classed resolution failures carry rule `FF-4`; grammar failures carry `E-UNKNOWN-FIELD`/`E-MALFORMED-VALUE` with byte-identical legacy details |
| V-5 | **Fail-closed behaviour** | `TestSeamFailClosedNoSilentFallback` (RV-5) → PASS: registry miss, no-authority mode and case-folded designation all refuse typed; no fallback, no synthesised outcome; `TestQueryRegistrySurfaceFailClosed` proves the query-level ET-1 refusal with rule `FF-4` |
| V-6 | **Behavioural delta accounting** | D-REAL-LAT-15 (deltas D-1..D-7 + test-change ledger + preservation table); delta-encoding tests all green (`TestQueryRegistryModeResolutionEquivalence`, `TestQueryRegistrySurfaceFailClosed`, corpus fixtures `qry-neg-registry-*.yaml` rule `FF-4`, `qry-pos-registry-exact-designation.yaml`) |
| V-7 | **Identity preservation** | `TestSeamIdentityPreservation` (RV-6) → PASS: seam-resolved class identity equals direct `gen.IdentityOf` derivation (`FA/ASSERTION@14`); identity suite green |
| V-8 | **Addressability preservation** | `TestSeamAddressabilityPreservation` (RV-7) → PASS: legacy E-rule failure surfaces byte-identical for non-registry designations; `tests/addressability_test.go` green |
| V-9 | **Admission preservation** | `TestSeamAdmissionAndTrustPreservation` (RV-8) → PASS: registry-mode query execution runs the unmodified admission pipeline and persists nothing (store population unchanged over every register class); admission suites green |
| V-10 | **Trust preservation** | `TestSeamAdmissionAndTrustPreservation` (RV-9) → PASS: B-6 trust consumption per execution unchanged; seam outcome struct admits exactly the six documented surfaces and no trust/admission/capability surface; `tests/trust_layer_test.go` green |
| V-11 | **Operational validation evidence** | Full harness `go test ./tests/ -run TestSeam -v` → 8/8 PASS with RV-1..RV-9 log lines; end-to-end registry-mode execution over the real filesystem provider with the generated positive fixture (`chorais://FA-ASSERTION` → 1 record, same outcome surfaces as class mode) |
| V-12 | **Corpus conformance incl. §16** | `go test ./internal/query/ -run TestQueryCorpusConformance` → ok: full corpus green including the two updated negative registry fixtures (typed FF-4) and the new positive registry-mode fixture |

## 3. Focused seam tests (commission-required)

| Requirement | Tests |
|---|---|
| Typed failures | `TestSeamTypedFailures`, `TestSeamTypedFailureEmission` |
| Arbitration | `TestSeamArbitration`, `TestSeamArbitrationPartitionIsTotal`, `TestSeamResolutionArbitration` |
| Fail-closed refusals | `TestSeamFailClosedNoSilentFallback`, `TestQueryRegistrySurfaceFailClosed`, `TestSeamConstructionFailsClosed` |
| Seam behaviour (resolution contracts) | `TestSeamResolutionIsDeterministic`, `TestSeamDeclaresLocalAuthorityOnly`, `TestQueryRegistryModeResolutionEquivalence` |

## 4. Test changes made in this stage

All test changes are enumerated with justification in D-REAL-LAT-15 §2 (delta-encoding changes only; no test deleted, skipped or weakened). Every existing gate stayed green; the only expectation changes encode documented deltas D-1..D-7.
