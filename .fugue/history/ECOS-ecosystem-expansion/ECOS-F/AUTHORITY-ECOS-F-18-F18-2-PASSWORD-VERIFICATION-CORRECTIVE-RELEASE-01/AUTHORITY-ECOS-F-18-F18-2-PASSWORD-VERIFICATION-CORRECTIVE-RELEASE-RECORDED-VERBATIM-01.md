# AUTHORITY-ECOS-F-18-F18-2-PASSWORD-VERIFICATION-CORRECTIVE-RELEASE-01 — RECORDED VERBATIM

> Status: ISSUED / OPERATIVE. Recorded verbatim and unmodified from the Authority transmission of 2026-12-24.
> Recording executor: Zed (FM-M7 Fugue-Fast). Recording commit: this recording commit (state lane: session-log Tranche-18 §13).
> Companion receipt: `AUTHORITY-ECOS-F-18-F18-2-PASSWORD-VERIFICATION-CORRECTIVE-RELEASE-RECEIPT-01.md`.

---

# Authority Review: ECOS-F:18 F18-2 Material-Conflict Return

Programme: ECOS, Ecosystem Expansion
Milestone: F18-2, Delegation and Trust Fabric
Authority: figurativelycthulhu

Disposition: RED RETURN ACCEPTED / MATERIAL DEFECT CONFIRMED / BOUNDED CORRECTIVE IMPLEMENTATION AUTHORISED / F18-2 ACCEPTANCE RESERVED

## 1. Authority determination

The Authority ACCEPTS the RED milestone return as accurate and properly governed.

The submitted F18-2-ALL_DELIVERABLES.md establishes that Zed correctly stopped when an accepted F18-1 password-verification contract prevented completion of F18-2 acceptance.

| Requirement | Result |
|---|---|
| F18-2 acceptance gates | 19 PASS / 1 BLOCKED |
| Implementation checklist | 45 PASS / 1 BLOCKED |
| Test matrix | 47 PASS / 1 BLOCKED |
| New trustfabric implementation | 9 files, 3,005 lines |
| Unexplained regressions | Zero |
| Protected-surface violations | Zero |
| Security-negative tests weakened | None |

The RED disposition is upheld.

The implementation is substantially complete, but F18-2 cannot be accepted GREEN until the password-verification defect is corrected and the blocked evidence is rerun.

## 2. Defect adjudication

Decision: AUTHORISE A BOUNDED CORRECTION TO THE ACCEPTED F18-1 PASSWORD-VERIFICATION SURFACE.

The defect is confirmed:

internal/identity/password.go

The existing VerifyPassword contract conflates:

- Whether the password is correct.
- Whether the stored verifier needs rehashing.

A correct password hashed using the production parameters:

64 MiB / t=3 / p=2

currently produces (false, nil), indistinguishable from an incorrect password.

The accepted F18-1 tests used reduced parameters:

8 MiB / t=1 / p=1

which masked the defect.

This is a correctness defect in an accepted security foundation.

It should not be carried into F18-3.

## 3. Bounded Corrective Authority

Instrument: AUTHORITY-ECOS-F-18-F18-2-PASSWORD-VERIFICATION-CORRECTIVE-RELEASE-01

Status: ISSUED / OPERATIVE

Disposition: AUTHORISE MINIMAL F18-1 VERIFY PASSWORD CORRECTION / RE-EXECUTE BLOCKED F18-2 ACCEPTANCE / STOP AT AUTHORITY REVIEW

### Authorised scope

Zed may:

- Correct the password-verification result contract.
- Distinguish verification success from rehash requirements.
- Preserve existing Argon2id hashing and PHC encoding.
- Preserve versioned work factors.
- Preserve constant-time verifier comparison.
- Update affected password tests.
- Rerun F18-2 SEC2-01.
- Reconcile F18-2 acceptance gates.
- Execute the relevant regression.
- Record the corrective evidence.

### Preferred contract

The corrected API should expose separate results:

```go
type PasswordVerificationResult struct {
    Verified    bool
    NeedsRehash bool
}
```

The exact signature may differ if source inspection identifies a safer minimal implementation.

However, the following distinction is mandatory:

- Correct password: Verified == true.
- Incorrect password: Verified == false.
- Rehash requirement: independently reported.
- Malformed verifier: explicit typed failure.

A correct password must never be reported as incorrect merely because its hash parameters are current.

### Compatibility requirement

Zed must inspect all existing callers and tests before changing the signature.

If a safe compatibility-preserving correction is possible, prefer it.

Do not retain an ambiguous Boolean contract merely to avoid a small, justified API correction.

## 4. Corrective acceptance criteria

| Gate | Requirement |
|---|---|
| PW-COR-01 | Existing defect reproduced |
| PW-COR-02 | Verification success separated from rehash status |
| PW-COR-03 | Correct password under production defaults succeeds |
| PW-COR-04 | Incorrect password under production defaults fails |
| PW-COR-05 | Legacy weaker verifier succeeds with rehash indication |
| PW-COR-06 | Malformed verifier fails canonically |
| PW-COR-07 | Existing F18-1 password tests reconciled |
| PW-COR-08 | SEC2-01 passes without weakening |
| PW-COR-09 | F18-2 AC-13 and CK-34 re-evaluated |
| PW-COR-10 | Full relevant regression reconciled |
| PW-COR-11 | No unrelated identity or protected-surface changes |
| PW-COR-12 | Exact commits, preservation and Authority STOP evidenced |

GREEN requires 12/12 PASS.

## 5. Mandatory corrective test matrix

| Test | Required result |
|---|---|
| PWX-01 | Correct password, default parameters |
| PWX-02 | Incorrect password, default parameters |
| PWX-03 | Correct password, weaker legacy parameters |
| PWX-04 | Incorrect password, weaker legacy parameters |
| PWX-05 | Correct password, current parameters, no rehash |
| PWX-06 | Correct password, weaker parameters, rehash required |
| PWX-07 | Malformed PHC verifier rejected |
| PWX-08 | Unsupported algorithm/version rejected |
| PWX-09 | Password reset invalidates previous verifier |
| PWX-10 | Reset password verifies under current parameters |
| PWX-11 | Existing F18-1 password tests pass |
| PWX-12 | F18-2 SEC2-01 passes |

No reduced-work-factor substitution may be used as the sole evidence for production-default correctness.

## 6. Regression and carried qualification

The F18-2 regression baseline is:

- 1,866 passed
- 3 skipped
- 2 failed
- 1,657 subtests passed

One failure is the blocked SEC2-01.

The other is the standing:

TestAbsenceGoldenEstate

That standing failure remains attributed, unwaived and outside this corrective scope.

### Required result

After correction, Zed shall demonstrate:

- SEC2-01 PASS.
- No new unexplained failures.
- Existing F18-1 and CLI/CI-1 populations preserved.
- Existing F18-2 delegation and trust tests preserved.
- The standing absence-gate failure still attributed.

A successful correction should permit F18-2 to return for GREEN acceptance, but does not automatically constitute F18-2 acceptance.

## 7. Explicit restrictions

This corrective release does not authorise:

- Other F18-1 identity changes.
- New password policy.
- Credential-store redesign.
- New delegation semantics.
- Changes to WS-B-3 authority.
- F18-3 service exposure.
- F18-4 registry implementation.
- F18-5 integration.
- CLI/CI-2 implementation.
- ECOS-G opening.
- Protected-surface or pin modifications.
- Lifting standing pauses.
- Remote push.

If the correction requires a broader change, STOP.

## 8. Recording instructions

Zed shall:

- Record this corrective instrument verbatim.
- Verify the current F18-2 RED return and implementation commit e6ed43b.
- Verify the accepted F18-1 baseline 48b055d.
- Reproduce the defect.
- Implement the bounded correction.
- Execute PW-COR-01 through PW-COR-12.
- Execute PWX-01 through PWX-12.
- Re-evaluate SEC2-01, CK-34 and AC-13.
- Execute the required regression.
- Produce the corrective evidence report.
- Use exact per-path staging.
- Preserve pre-existing scratch.
- Commit locally only.
- Perform no remote push.
- STOP at Authority review.

## Final Authority Disposition

F18-2 RED RETURN: ACCEPTED AS ACCURATE.

PASSWORD-VERIFICATION DEFECT: CONFIRMED.

BOUNDED CORRECTIVE IMPLEMENTATION: ISSUED / AUTHORISED.

SEC2-01 / CK-34 / AC-13: REMAIN BLOCKED UNTIL VERIFIED.

F18-2 GREEN ACCEPTANCE: RESERVED.

F18-3 THROUGH F18-5: NOT RELEASED.

Zed may execute the correction immediately under this instrument without another routine Authority decision.

Signed: figurativelycthulhu

### Why this is the right disposition

Carrying a known password-verification defect into network service exposure would undermine the security foundation established by F18-1.

The defect is narrow, reproduced and has no production callers. Correcting it now is preferable to accepting an incomplete F18-2 milestone or allowing later service work to build around an ambiguous authentication API.
