# ECOS-F18-CLI1-THREAT-MITIGATION-CROSSWALK-01

Programme: ECOS, Ecosystem Expansion
Tranche: ECOS-F:18
Commission: AUTHORITY-ECOS-F-18-CLI-CI-SECURITY-FOUNDATION-IMPLEMENTATION-01 (ISSUED / OPERATIVE)
Executor: Zed (FM-M7 Fugue-Fast)

## 1. Purpose and rule

This crosswalk satisfies the checklist direction §15: each TM-01..TM-16 threat is linked to the tests that demonstrate its mitigation, with the execution status of those tests recorded. A threat is **not** considered mitigated solely because a control is documented — every row states whether the verifying evidence was executed, and any portion that rests on the binding CI-adoption specification (no CI exists in the repository) is marked as such. Source threat detail: ECOS-F18-CLI1-THREAT-MODEL-TM01-16-01.md (CLI1-D2).

Verification status vocabulary: EXECUTED (test run and passed this milestone), SPEC-BOUND (mitigation recorded as a binding CI-adoption precondition; verifying evidence is the specification plus the executed application-level portion), REGRESSION-LINKED (executed as part of the F18-1 regression population).

## 2. Per-threat verification column

| Threat | Mitigation (implemented surface) | Verifying tests | Status | Residual |
|---|---|---|---|---|
| TM-01 Committed/leaked test credential | Credential material outside any repository by construction; root boundary refuses repo/working-tree overlap; metadata schema secret-free; governed revoke/delete | PROF-02 (TestNoMaterialInWorkingTree), CI-T04 (repository secret sweep: zero matches), REG-T07, NEG-09 (TestRootBoundaryRefusals) | EXECUTED; automated secret scanning remains a CI-adoption requirement (R-CLI1-1) | MEDIUM |
| TM-02 Test-only bypass reaches production | No bypass surface exists; no clock-override variable; uniform typed refusals give a bypass nothing to hook | NEG-06, NEG-07 (TestNoBypassEnvironment, TestNoBypassAtCLI — four bypass variables change nothing), NEG-12, CI-T12 | EXECUTED | LOW |
| TM-03 CI job reaches production resources | No production resources exist; R-1: no endpoint default anywhere, undeclared endpoint configuration fails closed; CI network allow-lists specified | CI-T03, CI-T09, NEG-10 (TestTransportConfigEmptyEnvironmentFailsClosed, cmd/lrv REG-03) | Application posture EXECUTED; CI platform controls SPEC-BOUND (CLI/CI-2 / F18-3 binding) | LOW now / HIGH-if-adopted-without-controls |
| TM-04 Untrusted PR accesses privileged secrets | Trusted-workflow gating specified as blocking CI-adoption precondition | CI-T08 | SPEC-BOUND (no CI surface exists to exploit; transfers to CI adoption / CLI/CI-2) | LOW now / HIGH-if-adopted-without-controls |
| TM-05 Shared test principal enables escalation | Per-profile independently generated credentials; single minimal scope; no shared static secret | PROF-01 (TestCreateProducesUniqueCredentialIdentity), PROF-06 (TestCrossDeveloperIsolation), CI-T01, CI-T02 | EXECUTED (application level); CI population wiring SPEC-BOUND | LOW |
| TM-06 Parallel tests contaminate authority state | Per-worker roots; no shared mutable store | CI-T11 (TestParallelRootsIsolated), PROF-03/PROF-04 executed across isolated roots in the CLI suite | EXECUTED | LOW |
| TM-07 Logs or artefacts expose credentials | No CLI output contains secret material; audit stream structurally cannot carry secrets; retention/redaction specified for CI | PROF-08 (TestNoCredentialMaterialInCLIOutput incl. usage text), CI-T07, CLI-T06, NEG-11, REG-T07 | Application portion EXECUTED; CI retention controls SPEC-BOUND | MEDIUM→LOW (R-CLI1-2) |
| TM-08 Failed cleanup leaves valid credentials | Mandatory future-dated expiry (a credential that never expires cannot be created); governed revocation; ephemeral-home removal as CI cleanup primitive | CI-T06, PROF-05 (TestExpiredCredentialFailsClosed, TestRevokedCredentialFailsClosed), PROF-10 | Application portion EXECUTED; job wiring SPEC-BOUND | LOW |
| TM-09 Malicious fixture modifies persistent authority | Root boundary refuses fixture-controlled locations; stores under the validated root only | NEG-09, PROF-11 (TestRootBoundaryRefusals), REG-T05 | EXECUTED | LOW |
| TM-10 Test environment silently uses production configuration | No configuration fallback exists; fail-closed on undeclared endpoints | NEG-10, CI-T03 | EXECUTED (application posture) | LOW now |
| TM-11 Rotation breaks unrelated tests | Rotation is per-credential, zero-overlap, bounded by the profile's own expiry ceiling | PROF-07 (TestRotationPreservesOnlyAuthorisedOverlap), CI-T11 | EXECUTED | LOW |
| TM-12 Dependency or CI workflow compromise | Offline build posture (GOPROXY=off), no new dependencies, no workflow files exist; workflow permission rules specified | REG-T07, CI-T04 | Application posture EXECUTED; workflow controls SPEC-BOUND | MEDIUM (R-CLI1-3) |
| TM-13 Test service account impersonates arbitrary users | F18-1: delegated as-user execution refused everywhere; service credentials authenticate only their principal; profiles are KindUser test identities | NEG-06, REG-T02, F18-1 SA-04 regression (48b055d) | REGRESSION-LINKED (executed in full suite); delegation design lands F18-2 | LOW |
| TM-14 Secrets enter knowledge records or Engrams | Identity-store class separation refuses knowledge classes in identity storage; profile material outside knowledge trees; metadata schema secret-free | NEG-09, PROF-02, REG-T07, F18-1 GOV-04 regression (48b055d) | EXECUTED | LOW |
| TM-15 Test identity remains active after job completion | Expiry enforced by construction; revocation terminal; cleanup primitives exist | CI-T06, PROF-05, PROF-10 | Application portion EXECUTED; CI cleanup wiring SPEC-BOUND | LOW |
| TM-16 Security-negative tests bypass real governance | All NEG tests drive the real store/Authenticate path against real stores on disk; acceptance rules forbid weakening negatives | NEG-01..NEG-06 (all EXECUTED), TS-16 crosswalk, REG-T01..REG-T04 | EXECUTED | LOW |

## 3. Threat-group rollup (checklist direction §15)

| Threat group | Required evidence | Execution status |
|---|---|---|
| Credential leakage | PROF-08, CI-T04, CI-T07 (+ CLI-T06, NEG-11, REG-T07) | EXECUTED (application surfaces); retention spec-bound |
| Production bypass | NEG-07, NEG-10 | EXECUTED |
| Production access | CI-T03, CI-T09 | Application posture EXECUTED; allow-lists SPEC-BOUND |
| Untrusted contributions | CI-T08 | SPEC-BOUND (binding precondition) |
| Shared authority | PROF-06, CI-T11 | EXECUTED |
| Failed cleanup | CI-T06, PROF-10 | Application portion EXECUTED |
| Privilege escalation | NEG-05, NEG-08 | EXECUTED |
| Secret disclosure | NEG-11, REG-T07 | EXECUTED |
| Failed provisioning | NEG-12, CI-T12 | EXECUTED |

## 4. Residual-risk disposition (links to CLI1-D2 §4 and AC-04)

- R-CLI1-1 (MEDIUM, TM-01): implemented-surface controls executed; automated scanning carried as a CI-adoption requirement. No implemented-surface gap.
- R-CLI1-2 (MEDIUM→LOW, TM-07): direct-disclosure portion closed by executed tests; retention control specified.
- R-CLI1-3 (MEDIUM, TM-12): offline-build, no-new-dependency posture holds; workflow controls carried as binding CI-adoption specification.
- R-CLI1-4 (LOW now / HIGH-if-adopted-without-controls, TM-03/TM-04/TM-10): specification disposition; becomes binding before CLI/CI-2 / F18-3 service exposure.

**No unresolved HIGH/CRITICAL residual risk affects any implemented surface (AC-04 satisfied).** The two carried MEDIUM risks are specification-level, recorded with owners and destinations; neither is remediable on an implemented surface this milestone.
