# F18-2-D6 — Lifecycle, Security-Negative and Regression Ledger (48-Case Matrix of Record)

**Instrument:** AUTHORITY-ECOS-F-18-F18-2-DELEGATION-AND-TRUST-FABRIC-IMPLEMENTATION-01 (ISSUED / OPERATIVE) · Companion: AUTHORITY-ECOS-F-18-F18-2-TEST-MATRIX-01
**Stage:** F18-2.5 (security integration, regression and preservation)
**Executor:** Zed (FM-M7 Fugue-Fast) · **Authority:** figurativelycthulhu · **Date:** 2026-12-24

**Matrix result: 47/48 PASS · 1 BLOCKED (SEC2-01, material-conflict §16 — see §4). No security-negative test was weakened, bypassed or deleted.**

Every case below records its test function, expected behaviour and observed result at lattice `4d149ff` + the trustfabric change set. Commands: per-population `GOPROXY=off go test ./internal/trustfabric -run '<prefix>' -v`; full suite `GOPROXY=off go test ./... -v` (output of record: `/tmp/f18-2-tests.txt`, `/tmp/f18-2-full-v.txt`).

## 1. Delegation population (DEL-01..08) — 8/8 PASS

| Test | Requirement | Result | Function |
|---|---|---|---|
| DEL-01 | Valid governed delegation issued | PASS | `TestDEL01ValidGovernedDelegationIssued` |
| DEL-02 | Delegation retains stable identity | PASS | `TestDEL02DelegationRetainsStableIdentity` |
| DEL-03 | Delegation expiry enforced | PASS | `TestDEL03DelegationExpiryEnforced` |
| DEL-04 | Revoked delegation refused | PASS | `TestDEL04RevokedDelegationRefused` |
| DEL-05 | Anonymous and self-authorising delegation refused | PASS | `TestDEL05AnonymousAndSelfAuthorisingDelegationRefused` |
| DEL-06 | Delegation cannot create new authority | PASS | `TestDEL06DelegationCannotCreateAuthority` |
| DEL-07 | Delegation audit attribution preserved | PASS | `TestDEL07DelegationAuditAttributionPreserved` |
| DEL-08 | Invalid/malformed delegation record rejected | PASS | `TestDEL08MalformedDelegationRecordRejected` |

## 2. Chain population (CHAIN-01..08) — 8/8 PASS

| Test | Requirement | Result | Function |
|---|---|---|---|
| CHAIN-01 | Valid bounded chain accepted | PASS | `TestCHAIN01ValidBoundedChainAccepted` |
| CHAIN-02 | Excessive chain depth refused | PASS | `TestCHAIN02ExcessiveChainDepthRefused` |
| CHAIN-03 | Cyclic delegation refused | PASS | `TestCHAIN03CyclicDelegationRefused` |
| CHAIN-04 | Effective scopes correctly intersected | PASS | `TestCHAIN04EffectiveScopesCorrectlyIntersected` |
| CHAIN-05 | Effective expiry correctly intersected | PASS | `TestCHAIN05EffectiveExpiryCorrectlyIntersected` |
| CHAIN-06 | Revoked ancestor invalidates chain | PASS | `TestCHAIN06RevokedAncestorInvalidatesChain` |
| CHAIN-07 | Missing principal fails closed | PASS | `TestCHAIN07MissingOrInactivePrincipalFailsClosed` |
| CHAIN-08 | Ambiguous / missing parent fails closed | PASS | `TestCHAIN08MissingParentFailsClosed` |

## 3. Execution population (EXEC-01..08) — 8/8 PASS

| Test | Requirement | Result | Function |
|---|---|---|---|
| EXEC-01 | Execute-as-service uses service authority | PASS | `TestEXEC01ExecuteAsServiceUsesServiceAuthority` |
| EXEC-02 | Valid as-user delegation succeeds | PASS | `TestEXEC02ValidDelegatedExecutionSucceeds` |
| EXEC-03 | Service key alone cannot impersonate | PASS | `TestEXEC03ServiceKeyAloneCannotImpersonate` |
| EXEC-04 | Expired delegation blocks execution | PASS | `TestEXEC04ExpiredDelegationBlocksExecution` |
| EXEC-05 | Revoked delegation blocks execution | PASS | `TestEXEC05RevokedDelegationBlocksExecution` |
| EXEC-06 | Acting principal and service both attributed | PASS | `TestEXEC06ActingPrincipalAndServiceBothAttributed` |
| EXEC-07 | Credential scope limits delegated authority | PASS | `TestEXEC07CredentialScopeLimitsDelegatedAuthority` |
| EXEC-08 | Resource policy refusal preserved | PASS | `TestEXEC08ResourcePolicyRefusalPreserved` |

## 4. Lifecycle and security population (SEC2-01..08) — 7/8 PASS, 1 BLOCKED

| Test | Requirement | Result | Function | Observed |
|---|---|---|---|---|
| SEC2-01 | Password reset invalidates applicable authentication state | **BLOCKED** | `TestSEC201PasswordResetInvalidatesPriorVerifier` | Fails at `lifecycle_test.go:44: the reset password must verify` — see §4.1 |
| SEC2-02 | Credential revocation invalidates dependent delegation | PASS | `TestSEC202CredentialRevocationInvalidatesDependentDelegation` | Revoked credential's dependent delegated execution refuses |
| SEC2-03 | Suspended principal cannot execute | PASS | `TestSEC203SuspendedPrincipalFailsClosed` | Suspension blocks both execution modes; restoration works |
| SEC2-04 | Historical provenance survives deactivation | PASS | `TestSEC204DeactivationIsTerminalWithProvenancePreserved` | Deactivation is terminal; records and attribution remain readable |
| SEC2-05 | Cross-principal authority confusion refused | PASS | `TestSEC205CrossPrincipalDelegationConfusionRefused` | Delegation to principal A cannot be ridden by principal B's credential |
| SEC2-06 | No secret leakage into logs or knowledge | PASS | `TestSEC206ForeignClassesAndSecretExcludedFromTrustStorage` | FA-*/FB-*/ID-* classes refused by the trust store; audit struct accepts no secret field |
| SEC2-07 | No test-only authentication bypass | PASS | `TestSEC207UniformOracleFreeRefusals` | All delegated-execution failure paths fold into one uniform oracle-free refusal |
| SEC2-08 | Fail-closed behaviour on missing trust data | PASS | `TestSEC208FailClosedOnMissingTrustData` | Missing trust/policy/attestation data refuses, never defaults to permit |

### 4.1 SEC2-01 BLOCKED — material defect in the accepted F18-1 `VerifyPassword` API (§16 STOP trigger)

- **Surface of record:** `internal/identity/password.go` `VerifyPassword(password, encoded string) (needsRehash bool, err error)` — an **accepted F18-1 surface** (commit `48b055d`), outside F18-2's authorisation to modify.
- **Behaviour:** a wrong password returns `(false, nil)`; a correct password returns `(params.weakerThan(DefaultPasswordParams), nil)`. A correct password hashed under `DefaultPasswordParams` (64 MiB / t3 / p2 — the production work factors of record) therefore returns `(false, nil)` — **indistinguishable from a wrong password**. The function exposes no output that can express verification success; the bool is the needsRehash migration signal only, and the doc comment documents exactly this conflation.
- **Why the accepted F18-1 suite does not see it:** PW-02/03/04 (`wsfoundation_test.go`) hash with low params (8 MiB / t1 / p1), so a correct password yields `weakerThan == true` → `(true, nil)`, and the tests' success-style assertions on the bool happen to pass. The defect is invisible to the accepted F18-1 tests yet present for every production-default verifier.
- **F18-2 impact:** SEC2-01 must verify a correct password after a governed reset under the work factors of record (`identity.DefaultPasswordParams`). The API cannot express success in that configuration, so the mandatory lifecycle invalidation evidence cannot be produced by any test that is not weakened (hashing with sub-default params purely to make the test pass would mask the defect and is forbidden by the no-weakening rule).
- **Blast radius:** verified by grep — `VerifyPassword` has **no production caller** anywhere in the repository (tests only); `HashPassword` likewise. The defect is latent for F18-2 behaviour but material for the F18-1-B mandatory requirement "Password verification" and for any future password-authentication wiring (F18-3+).
- **Fugue disposition:** §16 of the issued commission lists "Password hashing or token storage cannot meet the accepted design" as a material-conflict STOP condition. The binding session rule (zero changes to accepted identity/F18-1/WS-B-3 surfaces by construction) forbids fixing it inside F18-2. SEC2-01 is dispositioned **BLOCKED, not FAILED-and-waived and not weakened**; the reproduction, evidence and required Authority decision are recorded in D7 §3 and D8 §2.

## 5. Trust population (TRUST-01..08) — 8/8 PASS

| Test | Requirement | Result | Function |
|---|---|---|---|
| TRUST-01 | Valid trust decision attributable | PASS | `TestTRUST01ValidTrustDecisionAttributable` |
| TRUST-02 | Unknown trust source refused | PASS | `TestTRUST02UnknownTrustSourceRefused` |
| TRUST-03 | Expired trust refused | PASS | `TestTRUST03ExpiredTrustRefused` |
| TRUST-04 | Revoked trust refused | PASS | `TestTRUST04RevokedTrustRefused` |
| TRUST-05 | Valid attestation accepted | PASS | `TestTRUST05ValidAttestationAccepted` |
| TRUST-06 | Invalid attestation refused | PASS | `TestTRUST06InvalidAttestationRefused` |
| TRUST-07 | Governance refusal overrides trust | PASS | `TestTRUST07GovernanceRefusalOverridesTrust` |
| TRUST-08 | Secrets excluded from trust evidence | PASS | `TestTRUST08SecretsExcludedFromTrustEvidence` |

## 6. Regression and preservation population (REG2-01..08) — 8/8 PASS

| Test | Requirement | Result | Evidence |
|---|---|---|---|
| REG2-01 | F18-1 identity/credential suite passes | PASS | `internal/identity` fully green in the full-suite run (37 F18-1 tests within the 1866) |
| REG2-02 | CLI/CI-1 profile suite passes | PASS | Profile/CLI suites fully green in the full-suite run |
| REG2-03 | WS-B-3 authority contracts unchanged | PASS | `internal/operator` untouched (change set = 9 new trustfabric paths only); governance-negative tests green |
| REG2-04 | Existing Lattice feature tests compatible | PASS | Full-suite counts identical to baseline outside trustfabric |
| REG2-05 | No new unexplained regression | PASS | Both failures attributed (SEC2-01 blocker; standing `TestAbsenceGoldenEstate`) — see §7 |
| REG2-06 | Protected surfaces unchanged | PASS | `docs/adr/`, `tests/results/**`, pins absent from the change set |
| REG2-07 | Thirteen standing pauses unchanged | PASS | No pause touched or lifted |
| REG2-08 | Commits, scratch and no-push verified | PASS | D8 §3 |

## 7. Regression report of record

Command: `GOPROXY=off go test ./... -v 2>&1 | tee /tmp/f18-2-full-v.txt` · HEAD: lattice `4d149ff` + uncommitted trustfabric change set (commit sha in D8) · matrixNow 2026-12-24.

| Metric | Accepted baseline (`4d149ff` of record) | F18-2 run | Delta |
|---|---|---|---|
| Top-level tests | 1831 | 1871 | +40 (trustfabric) |
| Top-level PASS | 1827 | 1866 | +39 |
| SKIP | 3 (gated live-LLM) | 3 | 0 |
| Subtest results | 1657 PASS | 1657 PASS | 0 |
| FAIL | 1 — `TestAbsenceGoldenEstate` | 2 | +1 = `TestSEC201PasswordResetInvalidatesPriorVerifier` (blocker §4.1) |

- `TestAbsenceGoldenEstate` remains the standing, unwaived, AB-3-attributed exclusion-plane failure, byte-identical in cause to the baseline of record (`2 excluded-plane occurrence(s): func TestIRT18NoNetworkNoFederation …`). Carried, not waived, not deleted.
- The 3 skips are the gated live-LLM phase tests (`internal/generation/llm_phase{1,2,3}`), unchanged from baseline.
- **Zero unexplained regressions.** Every failure and skip is attributed above.
- Trustfabric sub-populations of record: 39 PASS / 1 BLOCKED across 40 top-level tests (DEL 8/8, CHAIN 8/8, EXEC 8/8, TRUST 8/8, SEC2 7/8). `gofmt -l internal/trustfabric` and `go vet ./internal/trustfabric` clean.
