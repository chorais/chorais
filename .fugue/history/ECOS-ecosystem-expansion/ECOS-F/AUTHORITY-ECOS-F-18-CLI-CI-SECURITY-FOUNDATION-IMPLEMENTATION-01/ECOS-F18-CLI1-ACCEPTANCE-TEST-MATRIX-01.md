# ECOS-F18-CLI1-ACCEPTANCE-TEST-MATRIX-01

Programme: ECOS, Ecosystem Expansion
Tranche: ECOS-F:18
Commission: AUTHORITY-ECOS-F-18-CLI-CI-SECURITY-FOUNDATION-IMPLEMENTATION-01 (ISSUED / OPERATIVE)
Executor: Zed (FM-M7 Fugue-Fast)

## 1. Execution record

- Command: `GOPROXY=off go test ./cmd/lattice/ ./internal/profile/` (targeted, also `-race` clean) and `GOPROXY=off go test ./... -v` (full suite).
- HEAD: lattice f3edf0e + the CLI/CI-1 implementation commit (sha recorded in the milestone return; changed paths: `internal/profile/profile.go`, `internal/profile/profile_test.go`, `cmd/lattice/main.go`, `cmd/lattice/profile.go`, `cmd/lattice/profile_cli_test.go`).
- Environment: local developer workstation, isolated per-test profile roots under the OS temp tree (`LATTICE_HOME` override, `t.TempDir()`), real process clock (no clock-override variable exists — TM-02 posture), macOS `/var`↔`/private/var` symlink aliasing handled by `resolveReal`.
- Full-suite population: 1831 top-level tests — 1827 PASS, 3 SKIP (gated live LLM tests, attributed), 1 FAIL (standing TestAbsenceGoldenEstate, carried and attributed); 1657 subtests, all passing. No new regression.
- Status vocabulary: PASS (executed and verified), DEFERRED (explicitly deferred to a future commission — never claimed passing), DISPOSITIONED (satisfied by recorded specification + application-level evidence; no CI-execution evidence claimed because no CI exists).

## 2. Profile tests (PROF-01..PROF-12) — 12/12 dispositioned

| Test | Expected result | Status | Evidence (test function / path) | Gates |
|---|---|---|---|---|
| PROF-01 | Profile creation generates unique credential identity | PASS | internal/profile TestCreateProducesUniqueCredentialIdentity; F18-1 store generates fresh 256-bit secret per create | AC-06, AC-09 |
| PROF-02 | Profiles remain outside repository | PASS | internal/profile TestNoMaterialInWorkingTree; root boundary refuses any override inside the working tree (root.go validateRoot); default root is `<home>/.lattice` | AC-05 |
| PROF-03 | Explicit `--profile` resolves correct identity | PASS | cmd/lattice TestExplicitProfileSelectionRoundTrip; internal/profile TestExplicitResolutionStable | AC-07 |
| PROF-04 | Missing profile fails closed | PASS | cmd/lattice TestMissingProfileRefusedAtCLI (exit 1, `LATTICE: FAIL (profile)`, empty stdout); internal/profile TestMissingProfileFailsClosed | AC-07 |
| PROF-05 | Expired/revoked credential fails | PASS | cmd/lattice TestExpiredProfileRefusedAtCLI (real clock, 1s lifetime); TestRevokedProfileRefusedAtCLI; internal/profile TestExpiredCredentialFailsClosed, TestRevokedCredentialFailsClosed | AC-09 |
| PROF-06 | Developer A cannot access Developer B's authority | PASS | internal/profile TestCrossDeveloperIsolation (distinct roots → distinct credential identities; credential resolution cannot leak across roots) | AC-08 |
| PROF-07 | Rotation preserves only authorised overlap | PASS | internal/profile TestRotationPreservesOnlyAuthorisedOverlap (zero overlap; successor never extends beyond the metadata expiry ceiling); CLI `profile rotate` exercises the same path | AC-09 |
| PROF-08 | Secrets absent from CLI output and logs | PASS | cmd/lattice TestNoCredentialMaterialInCLIOutput (create/show/rotate + usage text); `noSecretOutput` asserted on every multi-stream CLI test; create/rotate print only the secret *path* | AC-13 |
| PROF-09 | CI uses isolated temporary profile home | DISPOSITIONED | Mechanism implemented and boundary-tested: `LATTICE_HOME` override replaces the root entirely (root.go; internal/profile TestRootBoundaryRefusals; TestFailClosedProvisioning); CI-adoption command form recorded in CLI1-D5; CI-execution evidence not claimable — no CI exists (verified: no `.github/`) | AC-11 |
| PROF-10 | CI cleanup removes temporary credentials | DISPOSITIONED | Cleanup primitives exist and are tested (`profile delete` revokes-then-removes, TestDeleteIsolatedAndRevoking; ephemeral-root removal is the CI cleanup primitive per CLI1-D5 §CI-SEC-06); job wiring spec-bound — no CI exists | AC-11 |
| PROF-11 | Profile-home override cannot escape allowed boundary | PASS | internal/profile TestRootBoundaryRefusals: relative overrides refused; root-in-cwd and cwd-in-root refusals both directions; symlink-alias (resolveReal) cannot smuggle containment | AC-12 |
| PROF-12 | Existing CLI behaviour remains compatible | PASS | All 13 pre-existing cmd/lattice main_test tests pass unchanged; TestExistingCommandWithoutProfile; REG-T01..T08 | AC-16 |

## 3. CI credential safeguards (CI-T01..CI-T12) — 12/12 dispositioned

Grounding fact: no CI exists in the repository (no `.github/`, no workflow definitions — verified by directory inspection). Tests whose only enforcement surface is CI-platform configuration are DISPOSITIONED against the binding CI-adoption specification in ECOS-F18-CLI1-CI-SEC-SAFEGUARDS-RECONCILIATION-01.md (CLI1-D5); no CI-execution evidence is claimed. Application-level surfaces are PASS with executed evidence.

| Test | Expected result | Status | Evidence | Gates |
|---|---|---|---|---|
| CI-T01 | Every CI job receives independent credential identity | DISPOSITIONED | D5 §CI-SEC-01: per-job `profile create` under a job-unique temporary `LATTICE_HOME`; application mechanism (fully ephemeral isolated roots) proven by the test estate; unique-identity property executed at TestCreateProducesUniqueCredentialIdentity | AC-10 |
| CI-T02 | Test credentials have minimum permissions | DISPOSITIONED | D5 §CI-SEC-02: per-population principals/scopes; application enforces explicit scope declarations + F18-1 EffectiveScopes governance intersection (authority never exceeds evaluated grants) | AC-10 |
| CI-T03 | Production endpoints inaccessible | PASS (application posture) + spec-bound | No production resources exist (no service released — F18-3 reserved); R-1 correction at f3edf0e: no default network endpoint anywhere, undeclared endpoint configuration fails closed (cmd/lrv TestTransportConfigEmptyEnvironmentFailsClosed, REG-03); CI network allow-lists recorded in D5 §CI-SEC-03/§CI-SEC-09 | AC-12 |
| CI-T04 | No secrets committed to repository | PASS | Repository sweep: `grep -rEn "latt_[A-Za-z0-9]{40,}"` over non-test sources → zero matches; TestMetadataContainsNoSecret; secret files live outside any repository by construction | AC-13 |
| CI-T05 | Secrets restricted to authorised jobs | DISPOSITIONED | D5 §CI-SEC-05: job-scoped secret exposure rules recorded as blocking CI-adoption preconditions; no CI secret store exists | AC-10 |
| CI-T06 | Credentials expire or revoke after job | DISPOSITIONED | D5 §CI-SEC-06: post-job `profile revoke` + ephemeral-home removal; expiry enforced by construction (F18-1 mandatory future-dated expiry — cannot create a non-expiring credential); revocation executed and tested (TestRevokedCredentialFailsClosed) | AC-11 |
| CI-T07 | Logs and artefacts contain no credentials | PASS (application posture) + spec-bound | All CLI output surfaces verified non-disclosing (PROF-08, NEG-11, CLI-T06); F18-1 audit stream structurally cannot carry secret material (48b055d); CI log/redaction pipeline controls recorded in D5 §CI-SEC-07 | AC-13 |
| CI-T08 | Untrusted PR cannot access privileged credentials | DISPOSITIONED | D5 §CI-SEC-08 + TM-04: trusted-workflow gating is a blocking CI-adoption precondition (residual LOW now / HIGH-if-adopted-without-controls, R-CLI1-4); binding before CLI/CI-2 / F18-3 | AC-10 |
| CI-T09 | Network endpoint restrictions enforced | DISPOSITIONED | D5 §CI-SEC-09: explicit allow-list requirement recorded; application posture already fail-closed (no endpoint default, NEG-10) | AC-12 |
| CI-T10 | Credential material excluded from caches | PASS (application posture) + spec-bound | Credential files reside outside any repository and outside test working directories (TestNoMaterialInWorkingTree); CI cache-exclusion rules recorded in D5 §CI-SEC-10 | AC-13 |
| CI-T11 | Parallel workers cannot share authority state | PASS | internal/profile TestParallelRootsIsolated (concurrent workers, distinct roots, identity-contamination check); per-worker `LATTICE_HOME` is the CI projection | AC-11 |
| CI-T12 | Failed provisioning cannot fall back to privileged execution | PASS | internal/profile TestFailClosedProvisioning (ENOTDIR root → refusal, no partial material); cmd/lattice TestBrokenRootFailsClosedAtCLI (exit 1, no metadata left behind); no anonymous fallback exists in the codebase (NEG-06) | AC-12 |

## 4. Security-negative tests (NEG-01..NEG-12) — 12/12 PASS

| Test | Expected result | Status | Evidence | Gates |
|---|---|---|---|---|
| NEG-01 | Unknown profile rejected | PASS | cmd/lattice TestMissingProfileRefusedAtCLI; internal/profile TestMissingProfileFailsClosed | AC-07 |
| NEG-02 | Malformed profile rejected | PASS | cmd/lattice TestMalformedProfileRefusedAtCLI (also `profile list` fails closed over malformed metadata); internal/profile TestMalformedMetadataFailsClosed | AC-07 |
| NEG-03 | Revoked credential rejected | PASS | cmd/lattice TestRevokedProfileRefusedAtCLI; internal/profile TestRevokedCredentialFailsClosed | AC-09 |
| NEG-04 | Suspended principal rejected | PASS | cmd/lattice TestSuspendedProfileRefusedAtCLI (suspension through the profile's real F18-1 store); internal/profile TestSuspendedPrincipalFailsClosed, TestDeactivatedPrincipalFailsClosed | AC-09 |
| NEG-05 | Insufficient authority refused | PASS | F18-1 governance-negative tests (48b055d): authenticated principal without ACTIVE role assignment REFUSED for Review/Promote/Escalate; profile resolution yields authority-free AuthContext — no authority to inherit | AC-12 |
| NEG-06 | Anonymous privileged execution refused | PASS | No anonymous/privileged fallback exists: all resolution failures are typed refusals; F18-1 uniform ET-1 on every authentication failure path; no bypass surface in the codebase (TestNoBypassEnvironment, TestNoBypassAtCLI) | AC-12 |
| NEG-07 | Test-only bypass cannot activate in production | PASS | No bypass variable is honoured anywhere: TestNoBypassEnvironment (package) and TestNoBypassAtCLI (CLI) prove LATTICE_PROFILE_BYPASS / LATTICE_SKIP_AUTH / LATTICE_INSECURE / LATTICE_TEST_MODE change nothing; process clock only (no clock-override variable) | AC-12 |
| NEG-08 | Cross-developer profile access refused | PASS | internal/profile TestCrossDeveloperIsolation | AC-08 |
| NEG-09 | Profile path traversal refused | PASS | internal/profile TestRootBoundaryRefusals: relative overrides refused outright; containment refusals both directions; symlink-resolved comparison | AC-12 |
| NEG-10 | Production endpoint fallback refused | PASS | R-1 corrected at f3edf0e: no endpoint default exists; undeclared endpoint configuration is a typed refusal naming WS_D_LLM_ENDPOINT (cmd/lrv TestTransportConfigEmptyEnvironmentFailsClosed, REG-03) | AC-12 |
| NEG-11 | Credential disclosure attempts fail safely | PASS | cmd/lattice TestNoCredentialMaterialInCLIOutput (create/show/rotate/usage); no command prints secret material; secret file path disclosed to the local operator only | AC-13 |
| NEG-12 | Failed test setup does not bypass authentication | PASS | TestFailClosedProvisioning; TestBrokenRootFailsClosedAtCLI; CI-T12 | AC-12 |

## 5. CLI compatibility tests (CLI-T01..CLI-T08) — 7/8 PASS, 1 DEFERRED

| Test | Expected result | Status | Evidence | Gates |
|---|---|---|---|---|
| CLI-T01 | Existing command works without profile where legitimately public | PASS | TestExistingCommandWithoutProfile (capabilities runs identically with no selection) | AC-16 |
| CLI-T02 | Protected command requires valid profile | DEFERRED | No protected command exists: no network service is released (F18-3 reserved, CLI/CI-2 deferred). The protection mechanism (profile resolution before dispatch, fail-closed) is implemented and tested via the refusal tests; the protected-command population arrives with F18-3. Never claimed passing | AC-07 (deferred scope) |
| CLI-T03 | Explicit profile takes precedence over safe default | PASS | TestExplicitProfileSelectionRoundTrip; no default exists, so explicit selection is the only selection | AC-07 |
| CLI-T04 | Invalid profile produces established error convention | PASS | TestMissingProfileRefusedAtCLI: exit 1 + `LATTICE: FAIL (profile)` banner, empty stdout | AC-16 |
| CLI-T05 | Exit codes remain compatible where authorised | PASS | TestProfileSelectionUsageErrors (usage exit 2) + refusal tests (runtime exit 1); 13 pre-existing main_test tests unchanged | AC-16 |
| CLI-T06 | No credential appears in help or diagnostics | PASS | TestNoCredentialMaterialInCLIOutput incl. `usage(&b)` scan; usage text carries no material | AC-13 |
| CLI-T07 | Profile selection does not alter command semantics | PASS | TestExplicitProfileSelectionRoundTrip asserts byte-identical stdout between profiled and unprofiled runs of the same command | AC-16 |
| CLI-T08 | Existing non-security CLI tests remain passing | PASS | All 13 pre-existing cmd/lattice main_test tests pass unchanged in the full-suite run | AC-16 |

## 6. Regression and preservation tests (REG-T01..REG-T08) — 8/8 PASS

| Test | Expected result | Status | Evidence | Gates |
|---|---|---|---|---|
| REG-T01 | F18-1 identity and credential tests pass | PASS | internal/identity suite green in the full-suite run (37 F18-1 tests, 48b055d) | AC-01 |
| REG-T02 | WS-B-3 authority contracts unchanged | PASS | No authority contract touched: profile resolution yields authority-free AuthContext; no governance file modified (working-tree diff limited to the five implementation paths); F18-1 governance tests pass | AC-12 |
| REG-T03 | Existing Lattice feature tests remain compatible | PASS | Full suite: 1827/1831 top-level PASS, 1657/1657 subtests PASS | AC-16 |
| REG-T04 | No new unexplained full-suite failures | PASS | Single failure = standing TestAbsenceGoldenEstate, attributed at pristine baseline d50c2f8 and carried under its governing authority (never waived/deleted/silently passing); 3 SKIPs = gated live LLM tests by design | AC-16 |
| REG-T05 | Protected surfaces unchanged | PASS | `git diff HEAD --stat -- docs/adr/ tests/results/` = zero lines; pause #9 intact | AC-17 |
| REG-T06 | Thirteen standing pauses unchanged | PASS | No pause-lifting change in the diff; no protected-surface path touched | AC-17 |
| REG-T07 | No secrets in repository or test artefacts | PASS | Repository sweep (non-test sources): zero `latt_`-shaped matches; metadata schema structurally secret-free; TestMetadataContainsNoSecret | AC-13 |
| REG-T08 | Exact commits, scratch and no-push verified | PASS | Per-path staging of exactly the five implementation paths; 27 pre-existing scratch entries preserved; local commit only — NO remote push | AC-17 |

## 7. TS-01 through TS-16 crosswalk (AC-14)

| TS | Requirement | Disposition | Evidence |
|---|---|---|---|
| TS-01 | Ephemeral minimum-permission test principal | DISPOSITIONED (implemented at application level; CI wiring spec-bound) | PROF-01, CI-T01, CI-T02 |
| TS-02 | Credential expiry/revocation | PASS (reused F18-1, verified through profile integration) | PROF-05, CI-T06 |
| TS-03 | No production-resource access | DISPOSITIONED (no production resources exist; endpoint fail-closed posture PASS) | CI-T03, CI-T09 |
| TS-04 | Missing authentication fails closed | PASS (reused F18-1, verified at CLI projection) | NEG-01, NEG-03 |
| TS-05 | Insufficient permissions refused | PASS (reused F18-1 governance tests; CLI projection authority-free) | NEG-05 |
| TS-06 | Anonymous only where authorised | PASS | NEG-06, CLI-T01 |
| TS-07 | Test-only configuration unavailable in production | PASS | NEG-07 (bypass variables change nothing) |
| TS-08 | No secrets in logs/snapshots | PASS (implemented-surface portion) | PROF-08, CI-T07 |
| TS-09 | Parallel tests isolate authority state | PASS | CI-T11 (TestParallelRootsIsolated) |
| TS-10 | Test storage isolation and cleanup | DISPOSITIONED (application primitives PASS; CI job wiring spec-bound) | PROF-09, PROF-10 |
| TS-11 | CLI exit codes and typed errors | PASS | CLI-T04, CLI-T05 |
| TS-12 | CI without long-lived privileged credentials | DISPOSITIONED (specification binding; short-lived/ephemeral posture specified) | CI-T01..CI-T12 |
| TS-13 | Rotation isolation | PASS (reused F18-1, verified through profile rotation) | PROF-07 |
| TS-14 | Failed setup cannot fall back to privileged anonymous execution | PASS | NEG-12, CI-T12 |
| TS-15 | Real authenticated CLI-to-service integration | **DEFERRED to CLI/CI-2 / F18-3** — no service exists to integrate with. Recorded as an outstanding acceptance obligation; never claimed passing | — |
| TS-16 | Existing CLI behaviour compatible | PASS | CLI-T01..CLI-T08, REG-T03 |

## 8. Matrix rollup

- PROF-01..12: 10 PASS, 2 DISPOSITIONED (PROF-09, PROF-10 — mechanism implemented and tested; CI-execution evidence not claimable).
- CI-T01..12: 5 PASS (incl. application-posture passes), 7 DISPOSITIONED against the binding CI-adoption specification. Zero FAIL.
- NEG-01..12: 12/12 PASS.
- CLI-T01..08: 7 PASS, 1 DEFERRED (CLI-T02 → CLI/CI-2 / F18-3).
- REG-T01..08: 8/8 PASS.
- **52/52 dispositioned. No case is claimed passing without executed evidence. TS-15 and CLI-T02 are explicitly DEFERRED and remain outstanding acceptance obligations.**
- Standing regression treatment: TestAbsenceGoldenEstate remains carried under its governing authority — not waived, not deleted, not silently counted as passing.
