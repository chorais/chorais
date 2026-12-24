# F18-2 Corrective Evidence Report — AUTHORITY-ECOS-F-18-F18-2-PASSWORD-VERIFICATION-CORRECTIVE-RELEASE-01

**Programme:** ECOS, Ecosystem Expansion
**Tranche:** ECOS-F:18
**Milestone:** F18-2, Delegation and Trust Fabric — bounded corrective execution
**Authority:** figurativelycthulhu
**Executor:** Zed (FM-M7 Fugue-Fast)
**Instrument:** AUTHORITY-ECOS-F-18-F18-2-PASSWORD-VERIFICATION-CORRECTIVE-RELEASE-01 (ISSUED / OPERATIVE)
**Matrix date:** 2026-12-24
**Status:** CORRECTIVE EXECUTION COMPLETE — EVIDENCE RETURN SUBMITTED — STOP AT AUTHORITY REVIEW

---

## 1. Purpose

This report evidences execution of the corrective instrument authorising a bounded correction to the accepted F18-1 password-verification surface (`internal/identity/password.go`), following the F18-2 RED milestone return (accepted as accurate by the Authority; chorais recording `5888fa1d`; lattice implementation commit `e6ed43b`).

The defect of record: `VerifyPassword` returned a single `bool` that was the **legacy-migration signal only**. A correct password hashed under `DefaultPasswordParams` (64 MiB / t=3 / p=2, the production work factors of record) returned `(false, nil)` — indistinguishable from an incorrect password. The accepted F18-1 tests PW-02/03/04 masked the defect by hashing with sub-default parameters (8 MiB / t=1 / p=1), where `weakerThan` was true. F18-2 SEC2-01 (password reset invalidates applicable authentication state) requires verifying a correct password under production parameters and therefore could not pass by any non-weakened test.

**Reproduction (PW-COR-01 evidence, before correction):**

```
GOPROXY=off go test ./internal/trustfabric -run 'TestSEC201' -v
→ lifecycle_test.go:44: the reset password must verify
```

---

## 2. Corrective implementation — exact per-path ledger

**Lattice corrective commit: `dd87774`** (4 paths, 235 insertions / 34 deletions, local only, no push). HEAD `dd87774` descends from `e6ed43b` (F18-2 implementation) and `48b055d` (accepted F18-1 identity foundations).

| # | Path | Change |
|---|------|--------|
| 1 | `internal/identity/password.go` | Added `PasswordVerificationResult{Verified, NeedsRehash bool}`. `VerifyPassword` now returns `(PasswordVerificationResult, error)`: empty/malformed verifier ⇒ zero result + canonical typed ET-1 failure; incorrect password ⇒ `{Verified:false, NeedsRehash:false}, nil`; correct password ⇒ `{Verified:true, NeedsRehash: stored params weaker than DefaultPasswordParams}, nil`. Doc comments rewritten to the corrected contract. Argon2id hashing, PHC encoding, versioned work factors, unique salts and constant-time verifier comparison preserved unchanged. |
| 2 | `internal/identity/wsfoundation_test.go` | PW-02/03/04 updated to the struct contract, never weakened: PW-02 asserts `Verified:true`; PW-03 asserts `Verified:false` AND `NeedsRehash:false`; PW-04 asserts both `Verified:true` and `NeedsRehash:true` on the legacy weaker verifier (rehash indication now explicit). PW-05 unchanged in substance. |
| 3 | `internal/trustfabric/lifecycle_test.go` | SEC2-01 now verifies the reset password under `DefaultPasswordParams` and passes. No reduced-work-factor substitution. |
| 4 | `internal/identity/password_corrective_test.go` | **NEW** — PWX-01..10 corrective test population (§4 below). |

Zero changes to any other file. No password-policy change, no credential-store redesign, no delegation semantics change, no WS-B-3 change, no protected-surface or pin modification, no standing pause lifted. Instrument §7 restrictions: fully honoured. No broader change was required — the STOP condition was not triggered.

---

## 3. PW-COR-01..12 — corrective acceptance gates (12/12 PASS)

| Gate | Requirement | Disposition | Evidence |
|------|-------------|-------------|----------|
| PW-COR-01 | Existing defect reproduced | **PASS** | Pre-correction run: `TestSEC201` failed at `lifecycle_test.go:44: the reset password must verify`; `VerifyPassword` returned `(false, nil)` for a correct password under `DefaultPasswordParams` (64MiB/t3/p2). |
| PW-COR-02 | Verification success separated from rehash status | **PASS** | `PasswordVerificationResult{Verified, NeedsRehash}` implemented exactly per the preferred contract (instrument §3); `VerifyPassword` returns the struct. |
| PW-COR-03 | Correct password under production defaults succeeds | **PASS** | PWX-01: `{Verified:true, ...}` under `DefaultPasswordParams`. |
| PW-COR-04 | Incorrect password under production defaults fails | **PASS** | PWX-02: `{Verified:false, NeedsRehash:false}, nil` under `DefaultPasswordParams`. |
| PW-COR-05 | Legacy weaker verifier succeeds with rehash indication | **PASS** | PWX-03/PWX-06: `Verified:true`, `NeedsRehash:true` for 8MiB/t1/p1 verifier; PW-04 asserts the same. |
| PW-COR-06 | Malformed verifier fails canonically | **PASS** | PWX-07 (malformed PHC) and PWX-08 (unsupported algorithm/version): zero result + typed ET-1 failure. |
| PW-COR-07 | Existing F18-1 password tests reconciled | **PASS** | PW-01..05 all PASS under the corrected contract (identity suite `ok 1.483s`); PWX-11 disposition. |
| PW-COR-08 | SEC2-01 passes without weakening | **PASS** | `TestSEC201` PASS (0.26s); reset password verified under `DefaultPasswordParams` — no reduced-work-factor substitution; trustfabric suite 40/40 PASS (`ok 0.563s`). |
| PW-COR-09 | F18-2 AC-13 and CK-34 re-evaluated | **PASS** | AC-13 re-dispositioned PASS (F18-2-D7: 20/20 gates PASS); CK-34 re-dispositioned PASS (F18-2 checklist: 46/46 PASS). Both previously BLOCKED solely by the SEC2-01 defect now unblocked by this correction. |
| PW-COR-10 | Full relevant regression reconciled | **PASS** | Full suite: **1881 top-level = 1877 PASS / 1 FAIL / 3 SKIP + 1657 subtests PASS.** Only failure: `TestAbsenceGoldenEstate` (standing, unwaived, AB-3-attributed). See §5. |
| PW-COR-11 | No unrelated identity or protected-surface changes | **PASS** | Exactly 4 paths changed (§2 ledger); protected surfaces, pins, `docs/adr/` (pause #9), `tests/results/**` untouched; thirteen pauses intact. |
| PW-COR-12 | Exact commits, preservation and Authority STOP evidenced | **PASS** | Lattice `dd87774` (per-path staging of exactly the 4 in-scope paths; pre-existing scratch preserved untouched; commit local only, no push); chorais recording `d0541260` (instrument verbatim record + receipt + state lane) and this report. **STOP AT AUTHORITY REVIEW.** |

**GREEN rule: 12/12 PASS — met.**

---

## 4. PWX-01..12 — mandatory corrective test matrix (12/12 dispositioned PASS)

All PWX tests use the production-default parameter context where mandated by the instrument; no reduced-work-factor substitution is used as sole evidence for production-default correctness (PWX-01/02/05/09/10 hash under `DefaultPasswordParams`, 64MiB/t3/p2).

| Test | Required result | Disposition | Evidence |
|------|-----------------|-------------|----------|
| PWX-01 | Correct password, default parameters | **PASS** | `TestPWX01CorrectPasswordDefaultParams` — `Verified:true`. |
| PWX-02 | Incorrect password, default parameters | **PASS** | `TestPWX02IncorrectPasswordDefaultParams` — `Verified:false, NeedsRehash:false`. |
| PWX-03 | Correct password, weaker legacy parameters | **PASS** | `TestPWX03CorrectPasswordWeakerLegacyParams` — `Verified:true, NeedsRehash:true`. |
| PWX-04 | Incorrect password, weaker legacy parameters | **PASS** | `TestPWX04IncorrectPasswordWeakerLegacyParams` — `Verified:false`. |
| PWX-05 | Correct password, current parameters, no rehash | **PASS** | `TestPWX05CorrectPasswordCurrentParamsNoRehash` — `NeedsRehash:false`. |
| PWX-06 | Correct password, weaker parameters, rehash required | **PASS** | `TestPWX06CorrectPasswordWeakerParamsRehashRequired` — `NeedsRehash:true`. |
| PWX-07 | Malformed PHC verifier rejected | **PASS** | `TestPWX07MalformedPHCVerifierRejected` — zero result + typed ET-1. |
| PWX-08 | Unsupported algorithm/version rejected | **PASS** | `TestPWX08UnsupportedAlgorithmVersionRejected` — typed ET-1. |
| PWX-09 | Password reset invalidates previous verifier | **PASS** | `TestPWX09PasswordResetInvalidatesPreviousVerifier` — old verifier no longer verifies. |
| PWX-10 | Reset password verifies under current parameters | **PASS** | `TestPWX10ResetPasswordVerifiesUnderCurrentParams` — `Verified:true` under `DefaultPasswordParams`. |
| PWX-11 | Existing F18-1 password tests pass | **PASS** | PW-01 (unique salts), PW-02, PW-03, PW-04, PW-05 (versioned params) all PASS under the corrected contract — identity suite `ok 1.483s`. |
| PWX-12 | F18-2 SEC2-01 passes | **PASS** | `TestSEC201PasswordResetInvalidatesPriorVerifier` PASS (0.26s); trustfabric suite 40/40 PASS. |

---

## 5. Regression reconciliation

| Baseline | Top-level | PASS | FAIL | SKIP | Subtests PASS | Failures |
|----------|-----------|------|------|------|---------------|----------|
| F:18 accepted baseline of record | 1831 | 1827 | 1 | 3 | 1657 | TestAbsenceGoldenEstate |
| F18-2 RED return (`e6ed43b`) | 1871 | 1866 | 2 | 3 | 1657 | TestAbsenceGoldenEstate + TestSEC201 (blocked) |
| **Corrective (`dd87774`)** | **1881** | **1877** | **1** | **3** | **1657** | **TestAbsenceGoldenEstate only** |

**Delta vs F18-2 RED baseline:** +10 top-level (the PWX population), +11 PASS, −1 FAIL (SEC2-01 unblocked).

**Sole remaining failure:** `TestAbsenceGoldenEstate` — the standing, unwaived, AB-3-attributed exclusion-plane failure carried from the accepted baselines of record; byte-identical in cause; outside corrective scope; **carried, not waived**. The standing 3 SKIPs are the gated live-LLM tests.

`go vet ./...` clean; `gofmt -l .` reports only the two pre-existing untouched files (`internal/contract/gen/latticecontracts_gen.go`, `internal/harness/harness.go`) — no new deviations.

---

## 6. Unchanged surfaces and preserved boundaries

- `internal/identity` beyond the bounded `password.go` verifier-contract correction: untouched (identity storage, service accounts, credential lifecycle untouched).
- `internal/trustfabric` product files: untouched (tests only, `lifecycle_test.go`).
- `internal/operator`, `internal/store`, `internal/iceberg`, `cmd/**`, `docs/adr/` (pause #9), `tests/results/**`, pins: untouched.
- WS-B-3 authority contracts: binding, unchanged. Thirteen standing pauses: binding, unchanged.
- CLI/CI-1 profile foundation: unchanged. F18-2 delegation and trust implementation (`e6ed43b`): unchanged.
- Pre-existing lattice scratch preserved untouched; pre-existing chorais untracked records (including the flagged external-provenance aggregates `F18-2-ALL_DELIVERABLES.md`, `F18-1-ALL_DELIVERABLES.md`, `F18-CLI-ALL_DELIVERABLES.md`) preserved untouched and NOT staged.
- Commits local only; NO remote push performed.

## 7. F18-2 acceptance posture after correction

With SEC2-01, AC-13 and CK-34 unblocked, the F18-2 acceptance evidence of record is now complete:

- **20/20 acceptance gates** F18-2-AC-01..AC-20 PASS (AC-13 re-dispositioned via PW-COR-09).
- **46/46 checklist items** CK-01..CK-46 PASS (CK-34 re-dispositioned via PW-COR-09).
- **48/48 test cases** DEL/CHAIN/EXEC/TRUST/SEC2/REG2 dispositioned (SEC2-01 PASS).
- **PW-COR 12/12, PWX 12/12.**
- Zero unexplained regression; zero protected-surface change; no security-negative test weakened.

**F18-2 GREEN acceptance remains RESERVED for the Authority.** This report is submitted as the corrective evidence return.

## 8. Commits of record

| Repository | Commit | Content |
|------------|--------|---------|
| lattice | `dd87774` | Corrective implementation — 4 paths (§2), per-path staging, local only |
| chorais | `d0541260` | Corrective instrument verbatim record + receipt + state lane (§13), local only |
| chorais | *(this commit)* | Corrective evidence report + state lane §14 |

Historical Fugue records preserved. Pre-existing scratch preserved. **STOP AT AUTHORITY REVIEW** — the next gate is the F18-2 corrective-evidence review and GREEN acceptance decision.

---

*Prepared by Zed (FM-M7 Fugue-Fast) under AUTHORITY-ECOS-F-18-F18-2-PASSWORD-VERIFICATION-CORRECTIVE-RELEASE-01. F18-3 through F18-5 NOT RELEASED; CLI/CI-2 RESERVED FOR F18-3; ECOS-G NOT OPENED / NOT CHARTERED.*
