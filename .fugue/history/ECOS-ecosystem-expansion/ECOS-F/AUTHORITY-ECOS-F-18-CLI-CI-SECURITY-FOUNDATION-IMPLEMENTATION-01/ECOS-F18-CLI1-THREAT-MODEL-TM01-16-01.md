# ECOS-F18-CLI1-THREAT-MODEL-TM01-16-01

Programme: ECOS, Ecosystem Expansion
Tranche: ECOS-F:18
Commission: AUTHORITY-ECOS-F-18-CLI-CI-SECURITY-FOUNDATION-IMPLEMENTATION-01 (ISSUED / OPERATIVE)
Executor: Zed (FM-M7 Fugue-Fast)
Status: DRAFT EVIDENCE — CLI1-D2 (recorded in the chorais lane at CLI/CI-1 milestone return)
Mandate: Commission §4 and CK-06/CK-07 — the threat model is completed BEFORE security-sensitive implementation. This document is written before any profile, CLI, or CI-safeguard code exists in the lattice lane.

## 0. Grounding facts (verified at threat-model time, lattice HEAD f3edf0e)

The model is written against the verified repository posture, not an assumed one:

1. No CI workflow exists. There is no `.github/` directory, no workflow file, no CI runner configuration anywhere in the lattice lane. Every CI-scoped threat is therefore dispositioned against (a) application-level controls implemented in CLI/CI-1 and (b) the binding specification any future CI adoption must satisfy. No CI control is claimed as implemented-in-CI.
2. No network service exists. P5-R is not released (F18-3 NOT RELEASED). There is no Lattice service, no production endpoint, and no CLI-to-service path. TS-15 (real authenticated CLI-to-service integration) is explicitly DEFERRED to CLI/CI-2 / F18-3 and is not treated as passing.
3. The identity foundation is F18-1's `internal/identity` (lattice 48b055d, f3edf0e): file-backed IdentityStore with a closed record-class set (ID-IDENTITY-PRINCIPAL, ID-CREDENTIAL-VERIFIER; FA-*/FB-* refused), EnforceStorageSeparation refusing coincident/nested identity↔knowledge roots, Argon2id password hashing, 256-bit reveal-once `latt_` secrets with SHA-256 verifier-only storage, mandatory future-dated expiry, governed rotation bounded by original expiry, terminal fail-closed revocation, uniform typed ET-1 authentication refusal with no state oracle, authority-free AuthContext, and an append-only audit stream whose closed struct accepts no secret material.
4. The CLI is a fleet of 14 command binaries under `cmd/`; the `lattice` dispatcher (cmd/lattice/main.go) routes 38 cases and exits 2 on unknown usage with a typed `LATTICE: FAIL (usage)` degradation. No command currently performs authenticated work.
5. The R-1 corrective posture (f3edf0e) is repository precedent: undeclared required endpoints fail closed; no silent fallback to a network address.

## 1. Assets (commission §4.1)

| Asset | Classification | Location of record |
|---|---|---|
| Profile credential secrets (developer test identities) | CRITICAL-secret | `~/.lattice/credentials/<profile>/` (0600), outside any repository |
| Profile metadata (names, environment binding, credential references) | Internal | `~/.lattice/profiles/<name>.yaml`, non-secret by schema rule |
| Per-profile identity stores (principals, verifiers, audit) | Internal | `~/.lattice/identities/<name>/` (F18-1 IdentityStore, 0700/0600) |
| Lattice knowledge stores | Governed knowledge | repository working trees; profile boundary refuses overlap |
| CI secrets | Not present | no CI exists; any future CI secrets are governed by CI-SEC-01..12 specification |
| Build artefacts | Internal | test binaries, coverage files; must exclude profile material |
| Test fixtures | Internal | under test temp roots; never under the real profile home |
| Production service endpoints | Not present | none exist (no service released) |
| Audit and provenance records | Governance evidence | identity-store audit.jsonl streams |
| Developer workstations | Trusted-local | host of `~/.lattice` |

## 2. Trust boundaries (commission §4.2)

| # | Boundary | Status in CLI/CI-1 |
|---|---|---|
| B1 | Developer workstation → local test runner | Implemented: profile root boundary validation; tests run against temp LATTICE_HOME |
| B2 | CI platform → test job | Specification only (no CI); governed by CI-SEC-01..12 |
| B3 | Test job → credential issuer | Not present (no issuer); per-profile local identity stores are the test-time credential record |
| B4 | Test runner → Lattice CLI | Implemented: the CLI is the test runner's child process; profile resolution is in-process |
| B5 | CLI → Lattice service | Not present (no service; TS-15 deferred) |
| B6 | Service → identity/authority store | Not present (F18-1 identity store is local/test-side in CLI/CI-1) |
| B7 | Service → knowledge store | Not present |
| B8 | Trusted workflow → untrusted contribution | Specification only (no CI); CI-SEC-08 |
| B9 | Parallel worker → shared test infrastructure | Implemented: parallel tests must each hold a private profile root |
| B10 | Test artefact → persistent storage | Implemented at application level: profile material excluded from artefacts; CI retention controls specified |

## 3. Threat scenarios (TM-01..TM-16)

Each entry records: threat actor / initiating condition; entry point; trust boundary crossed; potential impact; existing control; proposed mitigation; residual risk (justified by likelihood × impact, no invented numerics); verification test; owner.

### TM-01 — Committed or leaked test credential
- Actor / initiating condition: a developer (or an automated tool) commits a profile secret, credential file, or test fixture containing secret material into the repository.
- Entry point: git history, fixtures, snapshots, golden outputs, workflow definitions.
- Boundary crossed: B1 (workstation → repository); subsequently every consumer of the repository.
- Potential impact: impersonation of a developer test identity; reusable privileged secret in the wild.
- Existing control: profile architecture places credential material outside any repository by construction; F18-1 secrets are reveal-once with verifier-only storage; the profile schema separates metadata (non-secret) from secret files; the commission forbids committed credentials (CI-SEC-04).
- Proposed mitigation: profile-root boundary validation refuses roots inside the repository or overlapping the working directory, so credential files cannot silently land in the repo; `lattice profile delete`/`revoke` give governed revocation; documented revocation procedure for suspected leaks.
- Residual risk: MEDIUM — likelihood low (outside-repo-by-construction), impact moderate (test-estate scope only, no production authority exists). Automated secret scanning is not deployable (no CI); this is recorded as a CI-adoption requirement, not an implemented-surface gap.
- Verification tests: PROF-02, CI-T04, REG-T07, NEG-09.
- Owner: Zed (CLI/CI-1 implementation); scanning control assigned to future CI adoption.

### TM-02 — Test-only authentication bypass enabled in production
- Actor / initiating condition: a test-only bypass (env var, build tag, or test hook) is introduced into identity or profile resolution and later reaches a production surface.
- Entry point: `internal/identity`, `internal/profile`, CLI wiring.
- Boundary crossed: B4 → any future production path.
- Potential impact: unauthenticated privileged execution.
- Existing control: F18-1 `Authenticate` is fail-closed in every direction with a single uniform refusal and no bypass mode; the profile package is specified with no bypass; NEG-06/NEG-07/NEG-12 assert the absence of anonymous-privileged and test-only activation paths.
- Proposed mitigation: profile resolution performs real `identity.Authenticate` (no mock path); fail-closed provisioning (CK-47); no secret-bearing or authority-bearing flag exists on any CLI command.
- Residual risk: LOW — likelihood low (no bypass surface exists and none is authorised), impact high if introduced; bounded by negative tests and the uniform-refusal design that gives a bypass nothing to hook.
- Verification tests: NEG-06, NEG-07, NEG-12, CI-T12.
- Owner: Zed (CLI/CI-1).

### TM-03 — CI job reaches production resources
- Actor / initiating condition: a misconfigured (future) CI job resolves a production endpoint or database.
- Entry point: CI workflow configuration; environment inheritance.
- Boundary crossed: B2 → production.
- Potential impact: test code operating against production state.
- Existing control: no CI exists; no production resources exist (no service, no shared database endpoints in the CLI path). The R-1 posture is precedent: required-but-undeclared endpoints fail closed.
- Proposed mitigation: profile environment binding records the target environment explicitly; CI specification (binding on adoption) requires endpoint allow-lists (CI-SEC-09) and no production fallback (CI-SEC-03); NEG-10 verifies no fallback posture in code.
- Residual risk: LOW at CLI/CI-1 (no CI, no production resources); the risk transfers to F18-3/CLI-CI-2 where the specification becomes binding before any service exposure.
- Verification tests: CI-T03, CI-T09, NEG-10 (specification + application posture).
- Owner: Zed (CLI/CI-1 posture); CI platform controls assigned to CI adoption / CLI/CI-2.

### TM-04 — Untrusted pull request accesses privileged secrets
- Actor / initiating condition: a fork or untrusted contributor's change executes in a privileged CI context.
- Entry point: (future) CI pull-request workflows.
- Boundary crossed: B8.
- Potential impact: secret exfiltration from CI context.
- Existing control: no CI exists; no CI secrets exist; profile credentials are outside CI reach by construction.
- Proposed mitigation: binding CI-adoption requirement (CI-SEC-05, CI-SEC-08): secrets only in protected-environment jobs; untrusted contributions run credential-free.
- Residual risk: LOW as dispositioned — there is no implemented CI surface to exploit; if CI is adopted without the control this would be HIGH, so the CI-adoption specification records it as a blocking precondition.
- Verification tests: CI-T08 (dispositioned against the specification; cannot claim CI execution evidence while no CI exists).
- Owner: Zed (specification); CI platform owner at adoption.

### TM-05 — Shared test principal enables privilege escalation
- Actor / initiating condition: two developers (or two CI jobs) authenticate with the same reusable privileged credential.
- Entry point: profile credentials.
- Boundary crossed: B1 / B9 between identities.
- Potential impact: unattributable actions; one party revoking or expanding the other's access.
- Existing control: one principal per profile with independently generated credentials; per-profile isolated identity stores; scopes are explicit and credential scopes never exceed principal authority (F18-1 KEY-06); AuthContext carries no authority (WS-B-3).
- Proposed mitigation: `profile create` generates a unique credential identity per profile; cross-developer access is refused by store isolation (NEG-08, PROF-06).
- Residual risk: LOW.
- Verification tests: PROF-01, PROF-06, CI-T01, CI-T02.
- Owner: Zed (CLI/CI-1).

### TM-06 — Parallel tests contaminate authority state
- Actor / initiating condition: parallel test workers share a mutable identity store or profile root.
- Entry point: test harness configuration.
- Boundary crossed: B9.
- Potential impact: flaky security assertions; one worker's revocation affecting another's assertions; cross-contaminated audit.
- Existing control: F18-1 identity stores are self-contained roots; the profile package requires an explicit root per process; tests use per-test temp roots.
- Proposed mitigation: parallel-isolation test (CI-T11) runs concurrent workers against distinct roots and asserts no shared state; documentation requires one root per worker.
- Residual risk: LOW.
- Verification tests: CI-T11, PROF-03/04 executed in parallel variants.
- Owner: Zed (CLI/CI-1).

### TM-07 — Logs or artefacts expose credentials
- Actor / initiating condition: CLI diagnostics, error paths, traces, coverage reports or retained artefacts capture secret material.
- Entry point: CLI output writers, audit stream, artefact upload.
- Boundary crossed: B1/B10 → anyone with log or artefact access.
- Potential impact: credential disclosure.
- Existing control: the F18-1 audit stream struct is closed — no field accepts secret material; profile metadata is non-secret by schema rule; CK-25/PROF-08/CLI-T06 mandate no-secret diagnostics.
- Proposed mitigation: disclosure tests scan CLI stdout/stderr/help and profile metadata for the secret value and assert absence; secret file contents are never formatted into errors; CI-adoption specification requires redaction and retention controls (CI-SEC-07).
- Residual risk: MEDIUM reduced to LOW-on-implemented-surfaces — disclosure tests give direct evidence over CLI outputs; log-aggregation retention remains a CI-adoption requirement (no CI exists to leak into).
- Verification tests: PROF-08, CI-T07, CLI-T06, NEG-11, REG-T07.
- Owner: Zed (CLI/CI-1); retention controls at CI adoption.

### TM-08 — Failed cleanup leaves valid credentials
- Actor / initiating condition: a job or local flow crashes after credential creation and before cleanup.
- Entry point: cleanup paths in profile deletion, rotation, CI teardown (future).
- Boundary crossed: time — credential outlives its intended session.
- Potential impact: orphaned valid credential.
- Existing control: F18-1 mandates expiry on every credential — unbounded credentials are refused at creation — so expiry bounds any cleanup failure even if revocation never runs.
- Proposed mitigation: `profile delete` revokes the credential before removing local material (revocation first, deletion second); rotation bounds overlap by original expiry.
- Residual risk: LOW.
- Verification tests: CI-T06, PROF-05, PROF-10.
- Owner: Zed (CLI/CI-1).

### TM-09 — Malicious fixture modifies persistent authority
- Actor / initiating condition: a test fixture or tooling writes forged principal or credential records into a long-lived identity store.
- Entry point: filesystem paths reachable from test code.
- Boundary crossed: B1 (test data → persistent identity store).
- Potential impact: forged identity in a developer's local test estate.
- Existing control: identity store closed record-class set refuses foreign classes; profile-root boundary refuses in-repo or CWD-overlapping roots so repo-carried fixtures cannot masquerade as profile storage; tests are required to target temp roots, never the real profile home.
- Proposed mitigation: NEG-09 (path traversal refused), PROF-11 (override cannot escape its boundary), REG-T05 (protected surfaces unchanged).
- Residual risk: LOW/MEDIUM reduced to LOW — a local test estate carries no production authority (none exists), and store isolation bounds blast radius to one profile.
- Verification tests: NEG-09, PROF-11, REG-T05.
- Owner: Zed (CLI/CI-1).

### TM-10 — Test environment silently uses production configuration
- Actor / initiating condition: a test run resolves configuration that points at production resources.
- Entry point: environment variables, profile metadata.
- Boundary crossed: B1/B2 → production.
- Potential impact: tests operating on production state.
- Existing control: no production configuration exists in the CLI/CI-1 surface; profile schema binds an explicit environment label; R-1 posture (undeclared required endpoint fails closed) is repository precedent.
- Proposed mitigation: profile resolution reports the bound environment in safe diagnostics (identity context visibility without secrets); CI-adoption specification requires endpoint validation at startup (CI-SEC-03).
- Residual risk: LOW.
- Verification tests: NEG-10, CI-T03.
- Owner: Zed (CLI/CI-1).

### TM-11 — Credential rotation breaks unrelated tests
- Actor / initiating condition: rotation of one identity invalidates credentials used by independent tests or developers.
- Entry point: `RotateCredential` overlap semantics.
- Boundary crossed: within one identity's lifecycle; must not leak across identities.
- Potential impact: unrelated failures; accidental shared validity.
- Existing control: F18-1 rotation is bounded by the original expiry and produces predecessor-limited overlap; stores are per-profile, so rotation of profile A cannot touch profile B's records.
- Proposed mitigation: `profile rotate` drives the governed rotation and rewrites only the rotated profile's secret file; PROF-07 asserts only authorised overlap survives.
- Residual risk: LOW.
- Verification tests: PROF-07, CI-T11.
- Owner: Zed (CLI/CI-1).

### TM-12 — Dependency or CI workflow compromise
- Actor / initiating condition: a compromised dependency or (future) workflow action gains execution inside the build/test context.
- Entry point: module supply chain; CI action supply chain (future).
- Boundary crossed: B2/B4.
- Potential impact: arbitrary code in a context that could read profile material.
- Existing control: repository builds run with GOPROXY=off against a pinned module cache; the only security-relevant third-party dependency is golang.org/x/crypto (Argon2id), a pinned, audited package; no dependency in the CLI/CI-1 surface handles secrets.
- Proposed mitigation: no new dependencies in CLI/CI-1 (REG-T07 evidence); CI-adoption specification requires minimal workflow permissions and pinned action references (CI-SEC-05 posture).
- Residual risk: MEDIUM — supply-chain exposure is inherent and only reducible, not eliminable; the implemented-surface contribution is held at the no-new-dependency and offline-build posture.
- Verification tests: REG-T07, CI-T04.
- Owner: Zed (CLI/CI-1 posture); workflow controls at CI adoption.

### TM-13 — Test service account impersonates arbitrary users
- Actor / initiating condition: a holder of a service credential attempts as-user execution.
- Entry point: credential presentation with a delegated mode.
- Boundary crossed: identity → authority.
- Potential impact: arbitrary user impersonation.
- Existing control: F18-1 refuses ModeOnBehalfOfUser everywhere (SA-04); no delegation semantics exist in CLI/CI-1 (F18-2 scope); WS-B-3 keeps authority governance-evaluated and outside authentication.
- Proposed mitigation: unchanged from F18-1; profile resolution exposes only the authority-free AuthContext; REG-T02 verifies WS-B-3 contracts unchanged.
- Residual risk: LOW.
- Verification tests: NEG-06, REG-T02, F18-1 SA-04 regression.
- Owner: Zed (CLI/CI-1 posture; delegation F18-2).

### TM-14 — Secrets enter knowledge records or Engrams
- Actor / initiating condition: credential material is filed as a knowledge or governance record, or stored where knowledge records live.
- Entry point: storage placement decisions.
- Boundary crossed: identity storage ↔ knowledge storage (the F18-1-AC-02 boundary).
- Potential impact: secret material entering the knowledge plane, violating the storage separation and disclosure rules.
- Existing control: identity store closed class set refuses FA-*/FB-* classes; EnforceStorageSeparation refuses coincident/nested roots; profile credential files live under the profile root, separated from any knowledge store by the root-boundary rule (TM-09 controls).
- Proposed mitigation: profile-root boundary refuses overlap with the working repository (the knowledge-plane location in this estate); REG-T07 and GOV-04 regression assert absence of credential material from knowledge records.
- Residual risk: LOW.
- Verification tests: NEG-09, PROF-02, REG-T07, F18-1 GOV-04 regression.
- Owner: Zed (CLI/CI-1).

### TM-15 — Test identity remains active after job completion
- Actor / initiating condition: a test or CI identity survives its session.
- Entry point: identity lifecycle.
- Boundary crossed: time.
- Potential impact: stale identities accumulating standing access.
- Existing control: every credential carries mandatory future-dated expiry (unbounded refused); profile deletion revokes before removing material; CI-adoption specification requires per-job provisioning and cleanup (CI-SEC-06).
- Proposed mitigation: profile lifecycle commands make revocation explicit and auditable; CI specification makes cleanup mandatory with expiry as the fail-safe.
- Residual risk: LOW.
- Verification tests: CI-T06, PROF-05, PROF-10.
- Owner: Zed (CLI/CI-1); CI cleanup at adoption.

### TM-16 — Security-negative tests bypass real governance evaluation
- Actor / initiating condition: a negative test asserts refusal against a stub rather than the real enforcement path, manufacturing GREEN.
- Entry point: test implementations.
- Boundary crossed: test → production enforcement semantics.
- Potential impact: false assurance; weakened negative evidence.
- Existing control: F18-1 governance-negative tests drive a real operator session; the profile package resolves through the real `identity.Authenticate`; the acceptance rules forbid weakening negative tests.
- Proposed mitigation: all NEG-* tests assert refusals produced by the real store/Authenticate path against real stores on disk; TS-16/REG-T03 keep existing CLI tests passing unchanged.
- Residual risk: LOW.
- Verification tests: NEG-01..NEG-06, TS-16 crosswalk, REG-T01..REG-T04.
- Owner: Zed (CLI/CI-1).

## 4. Residual-risk register (CK-07)

| Risk | Threat | Rating | Justification | Disposition |
|---|---|---|---|---|
| R-CLI1-1 | TM-01 | MEDIUM | Outside-repo-by-construction bounds likelihood; impact limited to the test estate; automated scanning undeployable (no CI) | Carried as CI-adoption requirement; implemented-surface controls tested (PROF-02, CI-T04, REG-T07) |
| R-CLI1-2 | TM-07 | MEDIUM→LOW | Direct disclosure tests over CLI outputs; log retention remains CI-adoption scope | Implemented-surface portion closed by tests; retention control specified |
| R-CLI1-3 | TM-12 | MEDIUM | Supply-chain exposure inherent; offline build + no-new-dependency posture holds the implemented surface | Carried; CI-adoption specification binding |
| R-CLI1-4 | TM-03/TM-04/TM-10 | LOW now / HIGH-if-CI-adopted-without-controls | No CI and no production resources exist; specification recorded as blocking preconditions for CI adoption and F18-3 | Specification disposition; transfers to CLI/CI-2 / F18-3 where they become binding before service exposure |

No HIGH or CRITICAL residual risk affects any implemented CLI/CI-1 surface: the only risks rated above MEDIUM attach to surfaces that do not exist (CI, production service) and are recorded as binding preconditions on the surfaces that will introduce them. CK-07 disposition: no Authority adjudication required before implementation proceeds; the register transfers unchanged to the CLI/CI-2 handover (CLI1-D7).

## 5. Verification crosswalk

Threat → matrix evidence (detailed mapping lives in ECOS-F18-CLI1-THREAT-MITIGATION-CROSSWALK-01.md):

- Credential leakage: TM-01, TM-07, TM-14 → PROF-02, PROF-08, CI-T04, CI-T07, CLI-T06, NEG-11, REG-T07
- Production bypass / access: TM-02, TM-03, TM-10 → NEG-06, NEG-07, NEG-10, NEG-12, CI-T03, CI-T09, CI-T12
- Untrusted contributions: TM-04 → CI-T08 (specification disposition)
- Shared / parallel authority: TM-05, TM-06 → PROF-01, PROF-06, CI-T01, CI-T02, CI-T11
- Lifecycle: TM-08, TM-11, TM-15 → CI-T06, PROF-05, PROF-07, PROF-10
- Fixture / traversal: TM-09 → NEG-09, PROF-11, REG-T05
- Impersonation: TM-13 → NEG-06, REG-T02
- Governance-real negative evidence: TM-16 → NEG-01..06, TS-16 crosswalk, REG-T01..04
