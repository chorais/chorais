# ECOS-F18-CLI1-CI-SEC-SAFEGUARDS-RECONCILIATION-01

Programme: ECOS, Ecosystem Expansion
Tranche: ECOS-F:18
Commission: AUTHORITY-ECOS-F-18-CLI-CI-SECURITY-FOUNDATION-IMPLEMENTATION-01 (ISSUED / OPERATIVE), §3 and §2.4
Executor: Zed (FM-M7 Fugue-Fast)
Deliverable role: **CLI1-D5** (CI safeguards, provisioning and cleanup evidence) together with the PROF-09/PROF-10 disposition.

## 1. Governing reality (never obscured in this evidence)

**No CI exists in the lattice repository.** Verified at lattice HEAD f3edf0e: there is no `.github/` directory, no workflow definition, no CI-hosted secret, and no CI job that could execute anything. Consequently:

1. No CI-execution evidence is claimed anywhere in the CLI/CI-1 milestone return.
2. This document has two statuses per safeguard: **IMPLEMENTED (application level)** — the control exists in shipped application code and is verified by executed tests — and **BINDING CI-ADOPTION SPECIFICATION** — the control is recorded as a blocking precondition that any future CI adoption (and CLI/CI-2 / F18-3 service exposure) must satisfy before a workflow is merged.
3. Per commission §3, no control was implemented by introducing a hard-coded secret or bypass, and no STOP was triggered under the external-issuer condition because no CI surface exists to require one.

The application-level controls are not decorative: they are the mechanisms a future CI configuration consumes. Where a safeguard is purely CI-platform configuration (runner permissions, branch protection, secret-store ACLs), it is specified, not simulated.

## 2. CI-SEC-01..CI-SEC-12 reconciliation

| ID | Safeguard | Status | Application-level evidence (executed) | Binding CI-adoption specification |
|---|---|---|---|---|
| CI-SEC-01 | Ephemeral, job-specific credentials | IMPLEMENTED (mechanism) + SPEC-BOUND (wiring) | Fully ephemeral isolated profile roots are the exercised pattern of the entire test estate; `LATTICE_HOME` override replaces the root verbatim (root.go `ResolveRoot`); per-profile F18-1 credential generation is unique per create (TestCreateProducesUniqueCredentialIdentity) | Each CI job provisions its own profile via `profile create` under `$RUNNER_TEMP`-scoped `LATTICE_HOME`; no static or shared test secret; where a platform identity issuer exists, workload-identity federation is preferred over stored secrets |
| CI-SEC-02 | Least-privilege test principals | IMPLEMENTED (mechanism) + SPEC-BOUND (population wiring) | Explicit scope declarations; F18-1 `EffectiveScopes` intersects credential scopes with governance-evaluated authority — a credential can never exceed its principal's evaluated grants (48b055d); profile test scope is the single minimal `lattice:test` | One principal per test population, each with only its needed scopes; no suite-wide administrator credential |
| CI-SEC-03 | Test/production environment separation | IMPLEMENTED (posture) | No production resources exist (no service released — F18-3 reserved); profile `environment` binding is explicit (default `test`) | CI credentials valid only against designated test environments; production tenants/databases/endpoints unreachable from ordinary test jobs |
| CI-SEC-04 | No committed secrets | IMPLEMENTED | Repository sweep over non-test sources: zero `latt_`-shaped matches; metadata schema structurally secret-free (TestMetadataContainsNoSecret); credential files live outside any repository by construction; root boundary refuses repo overlap | Only non-secret identifiers and provisioning instructions may be committed; secret scanning on adoption |
| CI-SEC-05 | Restricted secret exposure | SPEC-BOUND | No CI secret store exists to restrict | Smallest-necessary job scope; no repository-wide exposure; no secrets to untrusted-PR jobs; protected environments and approval controls at adoption |
| CI-SEC-06 | Credential cleanup and expiry | IMPLEMENTED (mechanism) + SPEC-BOUND (wiring) | Expiry enforced by construction — F18-1 refuses to create a credential without future-dated expiry; revocation terminal and refusal-propagating (TestRevokedCredentialFailsClosed); `profile delete` revokes-then-removes in isolation (TestDeleteIsolatedAndRevoking) | Every job revokes or expires issued credentials on success, failure and cancellation; expired credentials remain invalid even if cleanup fails |
| CI-SEC-07 | Log and artefact protection | IMPLEMENTED (application surfaces) + SPEC-BOUND (CI pipeline) | Every CLI output surface verified non-disclosing (PROF-08, CLI-T06, NEG-11); F18-1 audit stream structurally accepts no secret field (48b055d) | Redaction before publication; no secrets in traces, coverage, screenshots, uploaded artefacts or caches |
| CI-SEC-08 | Untrusted contribution isolation | SPEC-BOUND | No CI surface exists to exploit (residual LOW now / HIGH-if-adopted-without-controls, R-CLI1-4) | Privileged integration tests execute only under an explicitly trusted workflow and revision; untrusted contributions never receive privileged credentials — **blocking precondition for CI adoption and CLI/CI-2** |
| CI-SEC-09 | Network endpoint restrictions | IMPLEMENTED (posture) + SPEC-BOUND (allow-lists) | R-1 correction at f3edf0e: no default network endpoint anywhere in the CLI; undeclared endpoint configuration is a typed fail-closed refusal naming the undeclared surface (cmd/lrv TestTransportConfigEmptyEnvironmentFailsClosed, REG-03); tests never silently fall back to any external service | Explicit endpoint allow-lists per job at adoption |
| CI-SEC-10 | Cache and artefact isolation | IMPLEMENTED (posture) + SPEC-BOUND (cache config) | Credential files outside any repository and outside test working trees (TestNoMaterialInWorkingTree); repository sweep clean | Credential-bearing files excluded from shared caches; temporary credential stores per-job and excluded from retained artefacts |
| CI-SEC-11 | Parallel-worker credential separation | IMPLEMENTED | TestParallelRootsIsolated: concurrent workers on distinct roots with an identity-contamination assertion; per-worker `LATTICE_HOME` is the CI projection; independently attributable principals and storage | Worker jobs never share mutable authority state or unrestricted credentials |
| CI-SEC-12 | Fail-closed identity provisioning | IMPLEMENTED | TestFailClosedProvisioning (ENOTDIR root → typed refusal, no partial material); cmd/lattice TestBrokenRootFailsClosedAtCLI (provisioning over a file root: exit 1, nothing left behind; selection over the broken root: exit 1); no anonymous privileged fallback exists anywhere (NEG-06) | If provisioning, isolation or credential verification fails, the job fails or is blocked — never falls back to unauthenticated privileged execution |

**Reconciliation result: 12/12 dispositioned — 8 with executed application-level evidence, 4 purely specification-level (CI-SEC-05, CI-SEC-08, plus the CI-platform halves of CI-SEC-01/02/06/07/09/10). No safeguard is unaddressed; no safeguard is implemented by secret or bypass.**

## 3. PROF-09 and PROF-10 disposition (AC-11)

- **PROF-09 (CI uses isolated temporary profile home)** — DISPOSITIONED. The mechanism is implemented and boundary-tested: `LATTICE_HOME` is used verbatim as the profile root, overrides are validated for absoluteness and containment (TestRootBoundaryRefusals), and provisioning over a broken root fails closed with no residue. The CI-adoption form is recorded: `LATTICE_HOME="$RUNNER_TEMP/lattice" lattice --profile ci-test <command>` (illustrative; the exact runner variable is a CI-adoption decision). CI-execution evidence is not claimable because no CI exists; this disposition transfers executable verification to CI adoption / CLI-CI-2.
- **PROF-10 (CI cleanup removes temporary credentials)** — DISPOSITIONED. The cleanup primitives exist and are tested: expiry is enforced by construction, `profile revoke` is terminal and attributable, `profile delete` revokes-then-removes in isolation, and removal of the ephemeral profile home removes all credential material in one operation (the home is the only location of record). Job-level cleanup wiring (always-run cleanup steps) is a CI-adoption requirement recorded above (CI-SEC-06).

## 4. Transfer of obligations

The following become **binding preconditions** — they must be satisfied and evidenced before the surface they govern may go live:

1. CI adoption of any workflow: CI-SEC-01..12 as specified above, with particular blocking weight on CI-SEC-08 (trusted-workflow gating).
2. CLI/CI-2 / F18-3 (real authenticated CLI-to-service integration, TS-15): CI-SEC-03 and CI-SEC-09 become executable against real endpoints; TM-03/TM-04 residual risks re-rate at that milestone.
3. Any future shared-credential proposal: refused by construction — CI-SEC-01 and the commission forbid reusable privileged shared credentials in every context.

Signed into evidence by execution record: lattice HEAD f3edf0e + CLI/CI-1 implementation commit; full-suite and targeted test runs recorded in ECOS-F18-CLI1-ACCEPTANCE-TEST-MATRIX-01.md §1.
