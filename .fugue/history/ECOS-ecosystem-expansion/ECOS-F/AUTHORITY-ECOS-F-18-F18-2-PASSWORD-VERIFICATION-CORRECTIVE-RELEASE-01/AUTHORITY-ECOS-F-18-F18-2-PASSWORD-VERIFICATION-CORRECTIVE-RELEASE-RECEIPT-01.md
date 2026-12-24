# AUTHORITY-ECOS-F-18-F18-2-PASSWORD-VERIFICATION-CORRECTIVE-RELEASE-01 — RECEIPT AND EXECUTION VERIFICATION

Executor: Zed (FM-M7 Fugue-Fast)
Date: 2026-12-24
Parent review: Authority Review: ECOS-F:18 F18-2 Material-Conflict Return (recorded verbatim at `AUTHORITY-ECOS-F-18-F18-2-PASSWORD-VERIFICATION-CORRECTIVE-RELEASE-RECORDED-VERBATIM-01.md`)
Status: ISSUED / OPERATIVE — RECORDED — EXECUTION COMMENCED UNDER §8

## 1. Receipt determinations

| Element | Determination |
|---|---|
| Instrument status | ISSUED / OPERATIVE upon receipt |
| Disposition | RED RETURN ACCEPTED / MATERIAL DEFECT CONFIRMED / BOUNDED CORRECTIVE IMPLEMENTATION AUTHORISED / F18-2 ACCEPTANCE RESERVED |
| F18-2 RED return | ACCEPTED AS ACCURATE (upheld) |
| Defect | CONFIRMED — `internal/identity/password.go` `VerifyPassword` conflates verification success with the needsRehash signal |
| Corrective scope | Minimal F18-1 `VerifyPassword` correction + affected-test reconciliation + blocked-evidence re-execution |
| Preferred contract | `PasswordVerificationResult{Verified, NeedsRehash}` (exact signature may differ if inspection identifies a safer minimal implementation; separation is mandatory) |
| Acceptance framework | 12 gates PW-COR-01..12 · 12-test matrix PWX-01..12 · GREEN = 12/12 PASS |
| F18-2 GREEN acceptance | RESERVED — successful correction permits re-return, does not constitute acceptance |
| Restrictions | §7 explicit list binding; broader change ⇒ STOP |

## 2. §8 recording-instruction verification (performed before any product change)

| Instruction | Verification | Result |
|---|---|---|
| Record instrument verbatim | Done — companion file, this instrument dir | PASS |
| Verify current F18-2 RED return and implementation commit | chorais RED recording commit `5888fa1d` (13 paths, 626 insertions, additive; session-log §12, tranche-map `:18-f18-2-milestone-01`, INDEX refresh 481); lattice implementation commit **`e6ed43b`** verified as lattice HEAD (message and `internal/trustfabric/` 9-file population present) | PASS |
| Verify accepted F18-1 baseline `48b055d` | `48b055d` verified as lattice ancestor (F18-1 identity foundations; governance return `69d54804`; acceptance 20/20 gates) | PASS |
| Verify pre-corrective baselines of record | F18-2 regression baseline: 1871 top-level = 1866 PASS / 3 SKIP / 2 FAIL + 1657 subtests; failures SEC2-01 (blocked) + `TestAbsenceGoldenEstate` (standing, AB-3, unwaived, outside corrective scope) | PASS |

## 3. Entry-state inventory

| Lane | State at receipt |
|---|---|
| lattice | HEAD `e6ed43b`; F:17 baseline tag `ecos-f17-wsg-accepted-preservation-baseline` (`d50c2f8`) intact; 27 pre-existing scratch entries untouched; NO corrective work commenced |
| chorais | HEAD `5888fa1d`; 24 untracked entries = 23 pre-existing scratch + ONE new flagged untracked `ECOS-F/AUTHORITY-ECOS-F-18-F18-2-DELEGATION-AND-TRUST-FABRIC-IMPLEMENTATION-01/F18-2-ALL_DELIVERABLES.md` (external-provenance aggregate of the recorded F18-2 corpus; referenced by the Authority review §1 as the submitted evidence; preserved untouched, NOT staged, flagged for adjudication alongside `F18-1-ALL_DELIVERABLES.md` and `F18-CLI-ALL_DELIVERABLES.md`) |
| Protected surfaces | `docs/adr/` (pause #9), `tests/results/**`, pins — unchanged |
| Standing pauses | All thirteen UNLIFTED |
| Programme posture | ECOS-F:18 OPEN · ACTIVE · F18-0/F18-1 ACCEPTED GREEN · CLI/CI-1 ACCEPTED GREEN WITH CARRIED QUALIFICATIONS · F18-2 RED RETURN ACCEPTED · **corrective release ISSUED / OPERATIVE** · F18-3..F18-5 NOT RELEASED · CLI/CI-2 RESERVED for F18-3 · ECOS-G NOT OPENED / NOT CHARTERED |

## 4. Execution authority

Under the issued instrument, Zed executes: defect reproduction → bounded correction of the password-verification result contract → affected-test reconciliation (F18-1 password tests, F18-2 SEC2-01) → PW-COR-01..12 → PWX-01..12 → SEC2-01/CK-34/AC-13 re-evaluation → required regression → corrective evidence report → per-path local commit(s), NO push → **STOP at Authority review**.

No product change is performed before this recording. State lane for this recording: session-log Tranche-18 §13; active-tranche dated additive section; tranche-map `:18-f18-2-corrective-release-01`; INDEX refresh 482.
