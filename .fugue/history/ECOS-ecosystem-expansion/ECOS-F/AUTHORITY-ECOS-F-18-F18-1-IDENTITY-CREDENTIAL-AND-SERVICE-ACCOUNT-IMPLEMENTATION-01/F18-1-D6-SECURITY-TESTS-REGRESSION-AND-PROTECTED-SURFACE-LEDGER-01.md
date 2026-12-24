# F18-1-D6 — Security Test Matrix, Regression and Protected-Surface Ledger

**Instrument:** AUTHORITY-ECOS-F-18-F18-1-IDENTITY-CREDENTIAL-AND-SERVICE-ACCOUNT-IMPLEMENTATION-01 (ISSUED / OPERATIVE)
**Stage:** F18-1.4 · **Executor:** Zed (FM-M7 Fugue-Fast) · **Authority:** figurativelycthulhu · **Date:** 2026-12-24

## 1. Mandatory 28-case test matrix — 28/28 DISPOSITIONED, all PASS at `f3edf0e`

Command: `GOPROXY=off go test ./internal/identity/ -v` (both `internal/identity` and external `identity_test` packages run together).

### Identity and storage (ID-01..05)

| Case | Test | Result |
|---|---|---|
| ID-01 | `TestID01UserPrincipalCreationAndStableIdentity` | PASS |
| ID-02 | `TestID02ServicePrincipalCreationAndStableIdentity` | PASS |
| ID-03 | `TestID03IdentityAndKnowledgeStorageSeparation` | PASS |
| ID-04 | `TestID04GovernanceRecordsCannotEnterIdentityStore` + `TestID04AuthorityNotInferredFromIdentityOrKnowledge` (governance half, external pkg) | PASS |
| ID-05 | `TestID05DeactivatedPrincipalCannotAuthenticate` | PASS |

### Password security (PW-01..05)

| Case | Test | Result |
|---|---|---|
| PW-01 | `TestPW01IdenticalPasswordsProduceDifferentSaltedHashes` | PASS |
| PW-02 | `TestPW02CorrectPasswordVerifies` | PASS |
| PW-03 | `TestPW03IncorrectPasswordFails` | PASS |
| PW-04 | `TestPW04PasswordResetInvalidatesPreviousVerifier` | PASS |
| PW-05 | `TestPW05HashParametersVersionedAndMigrationCompatible` | PASS |

### API keys and PATs (KEY-01..06)

| Case | Test | Result |
|---|---|---|
| KEY-01 | `TestKEY01GeneratedSecretsAreCryptographicallyRandom` | PASS |
| KEY-02 | `TestKEY02PlaintextSecretNotRecoverableFromStorage` | PASS |
| KEY-03 | `TestKEY03ExpiredCredentialFails` | PASS |
| KEY-04 | `TestKEY04RevokedCredentialFails` | PASS |
| KEY-05 | `TestKEY05RotationPreservesOnlyAuthorisedOverlap` | PASS |
| KEY-06 | `TestKEY06CredentialScopeCannotExceedPrincipalAuthority` | PASS |

### Service accounts (SA-01..04)

| Case | Test | Result |
|---|---|---|
| SA-01 | `TestSA01ServicePrincipalHasExplicitOwner` | PASS |
| SA-02 | `TestSA02ServiceCredentialAuthenticatesOnlyItsPrincipal` | PASS |
| SA-03 | `TestSA03SuspendedServiceAccountFailsClosed` | PASS |
| SA-04 | `TestSA04ServiceKeyCannotImpersonateArbitraryUsers` | PASS |

### Governance and disclosure (GOV-01..05)

| Case | Test | Result |
|---|---|---|
| GOV-01 | `TestGOV01AuthenticationDoesNotBypassGovernance` (external pkg, real operator) | PASS |
| GOV-02 | `TestGOV02InsufficientAuthorityProducesGovernanceRefusal` (external pkg) | PASS |
| GOV-03 | `TestGOV03SecretsAbsentFromLogsAndErrorPayloads` | PASS |
| GOV-04 | `TestGOV04CredentialMaterialAbsentFromKnowledgeRecords` (external pkg) | PASS |
| GOV-05 | `TestGOV05ActorAndCredentialAttributionPreserved` | PASS |

### Regression and preservation (REG-01..03)

| Case | Evidence | Result |
|---|---|---|
| REG-01 | Full suite green except the standing absence-gate failure (§3) | PASS (with standing exception recorded) |
| REG-02 | WS-B-3 declared-principal tests (`TestDeclare*`, `TestIsULID*`) unchanged and PASS; `operator` untouched, its tests PASS in the full suite | PASS |
| REG-03 | `TestTransportConfigEmptyEnvironmentFailsClosed` (cmd/lrv) — no unintended LAN-IP egress under default configuration | PASS |

## 2. SEC-01..16 / TS-01..16 crosswalk (no duplicated test implementations)

| SEC | Requirement | Crosswalk |
|---|---|---|
| SEC-01 | Approved salted hashing | PW-01, PW-02, PW-05 (Argon2id + per-hash salt) |
| SEC-02 | Identical passwords → distinct hashes | PW-01 |
| SEC-03 | Reset invalidates credentials/sessions | PW-04 (verifier invalidation demonstrated; broader session-invalidation semantics follow the accepted reset policy — no sessions exist in F18-1; F18-2+ destination) |
| SEC-04 | Expired/revoked PATs fail closed | KEY-03, KEY-04 |
| SEC-05 | Rotation authorised overlap | KEY-05 |
| SEC-06 | Service accounts within assigned permissions | KEY-06 (+ GOV-01/GOV-02) |
| SEC-07 | Service keys cannot impersonate arbitrary users | SA-04 |
| SEC-08 | Valid delegated as-user succeeds | **F18-2 scope** — delegated mode refused by design in F18-1 |
| SEC-09 | Revoked delegation prevents execution | **F18-2 scope** — no delegation exists to revoke |
| SEC-10 | User/service attribution distinct | GOV-05, SA-02 |
| SEC-11 | Secrets never enter knowledge/logs/replay | GOV-03, GOV-04, KEY-02 |
| SEC-12 | Provenance references identities safely | ID-05 (deactivated principal still resolvable) + fixed-struct audit stream |
| SEC-13 | Cross-tenant/system confusion fails closed | Uniform ET-1 refusal + closed class set (multi-tenant surfaces not in F18-1 scope) |
| SEC-14 | Authentication failure cannot bypass admission | Uniform-refusal population (ID-05, SA-03, KEY-03/04) + GOV-01 |
| SEC-15 | Service identity rotation/revocation enforced | KEY-04, KEY-05, ID-05 |
| SEC-16 | Storage separation verified | ID-03 (+ ID-04 identity half) |

| TS | Requirement | Crosswalk / disposition |
|---|---|---|
| TS-01 | Ephemeral test principal, minimum permissions | L2 helpers create per-test scoped principals in `t.TempDir` stores |
| TS-02 | Credential expires/revoked after execution | KEY-03, KEY-04 |
| TS-03 | Test principal cannot reach production | Isolated temp-dir stores; no production endpoints touched |
| TS-04 | Missing authentication fails closed | Uniform ET-1 refusal population |
| TS-05 | Insufficient permissions → governance refusal | GOV-02 |
| TS-06 | Anonymous only for authorised public operations | No anonymous pathway exists in F18-1 (none implemented; P5-R contract scope) |
| TS-07 | Test-only config cannot activate in production | No test-only bypass surface exists in the implementation (no env/flag/auth-disable pathway) |
| TS-08 | No secrets in logs/snapshots | GOV-03 |
| TS-09 | Parallel tests cannot share authority state | Per-test isolated stores (`t.TempDir`) |
| TS-10 | Test storage isolated and cleaned | `t.TempDir` lifecycle |
| TS-11 | CLI exit codes and typed errors correct | REG-01/REG-02; ET-1/ET-2 estate convention reused, not modified |
| TS-12 | CI without long-lived privileged credentials | **CLI/CI successor commission destination** — no CI credential code exists in F18-1 |
| TS-13 | Rotation does not break unrelated identities | KEY-05 (independent credential records, bounded overlap) |
| TS-14 | Failed setup cannot fall back to unauthenticated privileged execution | Fail-closed constructors + uniform refusal; no fallback path implemented |
| TS-15 | Real CLI-to-service integration enforces auth | **F18-3 / P5-R destination** — no service implemented in F18-1 |
| TS-16 | Existing non-security CLI behaviour regression-compatible | REG-01..03 (R-1 behaviour change explicitly documented, tests not weakened) |

## 3. Regression ledger

| Item | Value |
|---|---|
| Command | `GOPROXY=off go test ./...` (full suite) |
| HEAD | `f3edf0e` (lattice main) |
| Baseline | `d50c2f8` (tag `ecos-f17-wsg-accepted-preservation-baseline`) |
| Result | **3629 PASS / 3 SKIP / 1 FAIL** (re-verified 2026-12-24; skip count stable) |
| Skips | `TestLLMPhase1Golden`, `TestLLMPhase2Dark`, `TestLLMPhase3Adversarial` — gated live-LLM phase tests requiring a declared `WS_D_LLM_ENDPOINT`; intentional and pre-existing |
| Failure | `TestAbsenceGoldenEstate` — **standing, verified pre-existing**: fails identically in a pristine `git worktree` at `d50c2f8` (AB-3 excluded-plane "stem federat" from `internal/iceberg/iceberg_test.go` `TestIRT18NoNetworkNoFederation`, 2 occurrences). **Not an F18-1 regression**; recorded for Authority adjudication; NOT fixed by this commission (out of scope) |
| New failures introduced by F18-1 | **None** |
| `gofmt` | F18-1-touched files clean. Two pre-existing unformatted files (`internal/contract/gen/latticecontracts_gen.go`, `internal/harness/harness.go`) are **absent from the change set** — posture inherited unchanged from `d50c2f8` |
| `go vet` | Clean on `./internal/identity/` and `./cmd/lrv/` |

## 4. Protected-surface ledger

| Surface | Status |
|---|---|
| `docs/adr/` (pause #9) | Zero paths in `d50c2f8..f3edf0e` (grep verified) |
| `tests/results/**` (historical) | Zero paths in change set; quoted, never rewritten |
| Preservation-baseline tag | `ecos-f17-wsg-accepted-preservation-baseline` still resolves to `d50c2f8` — additive commits only, pin intact |
| Thirteen standing pauses | UNLIFTED; no pause-gated surface touched |
| Protected CLI/output/exit-code contracts | Preserved except the **intentional, documented R-1 posture change** (no-flag endpoint configuration now fails closed) — required by the commission's corrective scope, tested by REG-03, recorded in `docs/developer-build-guide.md` |
| Scratch | All pre-existing `??` entries preserved untouched in both lanes (D8 inventory) |
| Remote push | None performed (local commits only) |
