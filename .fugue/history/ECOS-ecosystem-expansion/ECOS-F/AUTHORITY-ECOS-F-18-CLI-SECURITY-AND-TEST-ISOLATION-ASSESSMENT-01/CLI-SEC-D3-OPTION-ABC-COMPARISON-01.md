# CLI-SEC-D3 — Test-Security Option A/B/C Comparison

**Instrument:** AUTHORITY-ECOS-F-18-CLI-SECURITY-AND-TEST-ISOLATION-ASSESSMENT-01
**Parent:** AUTHORITY-ECOS-F-18-OPENING-01 (F18-0 binding supplement)
**Authority:** figurativelycthulhu — **Executor:** Zed (FM-M7 Fugue-Fast)
**Status:** F18-0 DESIGN ASSESSMENT — no product, CLI or test-framework change made or authorised
**Date:** 2026-12-24

---

## 0. Deliverable identification

This is **CLI-SEC-D3** per instrument §8 ("Option A/B/C comparison"). It discharges gates **CLI-SEC-AC-03** (test service-principal option evaluated), **CLI-SEC-AC-04** (isolated test-environment option evaluated) and **CLI-SEC-AC-05** (hybrid approach evaluated and recommendation justified). It consumes the captured Lattice inspection findings recorded for this commission and the F18-0 recorded decision **D-5**: *"test-security direction Option C hybrid preferred, subject to the full comparison in CLI-SEC-D3/D4"* (F18-D8 — Implementation Milestone Proposals). This document supplies that full comparison; D4 specifies the resulting architecture. D5 (migration plan), D6 (TS-01..16 specification) and D7 (decision register) remain their own deliverables.

**No product, CLI or test-framework change is made or authorised by this document.**

---

## 1. Evaluation basis

### 1.1 Criteria

The instrument §4 fixes twelve mandatory security constraints that the resulting testing architecture must ensure:

1. No hard-coded reusable credentials.
2. No committed plaintext secrets.
3. No production identity-provider dependencies.
4. No production data access.
5. No test-mode authentication bypass in production.
6. No global environment variable that disables authorisation.
7. No shared privileged test account.
8. No uncontrolled test credential lifetime.
9. No silent fallback from authenticated to anonymous execution.
10. No weakened governance refusal tests.
11. No secret leakage into logs, snapshots or failure reports.
12. No test fixture that can create persistent production authority.

§4 additionally requires: *test identities must have the minimum permissions necessary*, and *the test framework must fail closed when isolation or identity provisioning fails*. These two closing requirements are assessed as supplementary criteria (§5, note after the table) because they are obligations on the architecture's operating behaviour rather than prohibitions, but they are binding all the same.

Instrument §3 also states the binding rule that governs every option: **"Isolation must not mean bypassing authority evaluation."** An option that satisfies a constraint by making the authority evaluator unreachable to tests does not satisfy it.

### 1.2 Evidence base

All factual assertions below rest on the captured Lattice inspection findings recorded for this commission (authoritative for this assessment; not re-inspected):

- **CLI entry points:** `lattice` (38-case dispatcher) plus `lattice-exchange`, `lrv`, `absencecheck`, `behaviourgen`, `certify`, `conformance`, `fidelitycheck`, `lifecycle`, `reeval`, `registergen`, `restartcheck`, `semantic-matrix`, `understanding`.
- **SDK:** pure-data facade `Open(ProviderSpec{Name, Location})`; no server code; no Version constant.
- **Test estate:** ~1,773 test functions across 187 files — internal/ ~1,530; tests/ 81; cmd/ 109; sdk/ 53. Subprocess-spawning tests exist **only** in `sdk/sdk_test.go` and `internal/platform/platform_test.go`.
- **Environment variables:** `WS_D_LLM_*` with a **hardcoded LAN-IP default** (`http://192.168.68.86:11434`); `LATTICE_TEST_LLM_NUM_CTX`, `LATTICE_TEST_LLM_PREDICT`, `LATTICE_PROVIDER`, `LATTICE_LOCATION`. Config precedence: flags → env → `.lattice/config.yaml`.
- **Current credential posture:** no credentials, tokens, test identities or bypass flags exist anywhere today — the estate is structurally fail-closed by absence.
- **Protected auth surface to preserve:** `internal/platform/authsecrets.go` (PS-3 AUTH-1..9; PS-4 SEC-1..9; closed roles RoleNone/Deploy/Config/Ops; actions A-1..A-14; PB-2, PB-3); `internal/operator/permission.go` and `internal/operator/authority.go`; `internal/identity/declared.go`; `internal/authoritytrust/gate.go` (Layer-A authority gate, ADR-0157); `internal/platform/config.go` frozen-kernel screening refusing bypass-shaped keys.

The decisive structural fact for this comparison is the **shape of the estate**: the overwhelming majority of tests (~1,530 of ~1,773 functions) are internal-package tests of pure knowledge and algorithmic functionality that exercise no network service and no principal at all, while a small authenticated surface (cmd/ entry-point tests, the two subprocess test files) genuinely exercises CLI-to-service behaviour.

---

## 2. Option A — Governed test service account

### 2.1 Faithful description (instrument §3)

Use a dedicated test principal with:

- **Explicit identity** — a named, first-class test identity rather than implicit anonymous execution.
- **Minimal permissions** — the least authority the tests under it require.
- **Ephemeral or securely provisioned credentials** — provisioned at run time, never a reusable static secret.
- **Scoped authority** — bounded to the operations and surfaces the tests exercise.
- **Test-specific storage** — no production data.
- **Deterministic setup and teardown** — identity and credential state created and removed on a fixed path.
- **Credential expiry and revocation** — credentials die at or before teardown.
- **No access to production data.**

The instrument itself qualifies the option: *a reusable test identity definition is acceptable; a reusable static secret is not.* The identity (name, permission scope, lifecycle rules) may be declared and versioned; the secret must be born and die inside a single run.

### 2.2 Strengths on the evidence

- **Directly honest to the security contract.** The authenticated surface (cmd/ entry-point tests across the 38-case `lattice` dispatcher and the thirteen subsidiary binaries; the two subprocess test files) would exercise exactly the authority evaluation production uses — real principal, real permission scope, real refusal paths. This is the only one of the three options that, alone, specifies how tests acquire a genuine principal.
- **Compatible with the closed role/action model.** A scoped test principal maps cleanly onto the preserved surface (RoleNone/Deploy/Config/Ops; A-1..A-14) without inventing new role shapes.
- **Closes the current credential vacuum deliberately.** Today the estate has no credentials at all (structurally fail-closed by absence). Option A would introduce credentials only where authentication is genuinely exercised, with expiry and revocation built into the option's own definition.

### 2.3 Deficiencies on the evidence

- **Forced principal provisioning across tests that need none.** Applied as the whole architecture, Option A imposes identity and credential machinery on the ~1,530 internal-package tests of pure knowledge and algorithmic functionality. These tests exercise no service and no principal; requiring each to obtain, scope and revoke a test identity adds setup/teardown churn to the bulk of the estate and, worse, **creates credential surface where none is needed** — every unnecessary credential is a new opportunity for leak, staleness or misuse, directly in tension with constraints 1, 7 and 11.
- **Does not by itself guarantee network isolation.** Option A governs *who* acts, not *where* execution reaches. The `WS_D_LLM_*` environment variables carry a **hardcoded LAN-IP default** (`http://192.168.68.86:11434`); absent an explicit isolation requirement, tests could silently egress to that default host. Option A's "no access to production data" clause does not, on its own terms, prevent test processes from reaching configured external endpoints.
- **Does not address the unauthenticated majority's behaviour under WS-S.** Internal-package tests currently run with no principal. Option A is silent on whether they must adopt principals (see the churn point above) or remain principal-free — leaving the compatibility answer for the bulk of the estate unspecified.
- **No structural protection against fallback or bypass.** Option A specifies provisioning but not failure behaviour: nothing in the option requires the framework to fail closed if provisioning fails, nor forbids a test-mode bypass or an authorisation-disabling environment variable as a "convenience" for tests that could not obtain credentials.

### 2.4 Assessment

Option A is **necessary but not sufficient**: it is the correct mechanism for the authenticated surface and is retained inside the recommendation, but alone it misfits the estate's actual shape and leaves isolation, fallback and bypass constraints unaddressed.

---

## 3. Option B — Isolated non-network test environment

### 3.1 Faithful description (instrument §3)

Use a consistent isolated test environment where:

- **No production credentials exist.**
- **No production service endpoints are reachable.**
- **Test data is ephemeral.**
- **Authentication contracts can be exercised through deterministic test identities.**
- **Anonymous operations are permitted only where the accepted contract explicitly allows them.**
- **Test-only facilities cannot be enabled in production.**

With the instrument's binding qualification: **isolation must not mean bypassing authority evaluation.**

### 3.2 Strengths on the evidence

- **Correct for the estate's majority.** The ~1,530 internal-package tests of pure knowledge and algorithmic functionality need exactly this: no network, no credentials, ephemeral data, deterministic execution. Option B costs them nothing.
- **Structurally strong on the leakage constraints.** An environment holding no production credentials and no secrets makes constraints 1, 2, 3, 4 and 11 largely self-enforcing — there is nothing secret present to hard-code, commit or leak.
- **Preserves the current fail-closed posture.** Since no credentials or bypass flags exist in the estate today, an isolated no-credential environment is the natural continuation of the existing structural posture rather than a new risk.
- **Correctly forbids production activation of test facilities** ("test-only facilities cannot be enabled in production"), which is constraint 5 stated as a design requirement.

### 3.3 Deficiencies on the evidence

- **The binding rule is where Option B is most fragile.** A purely isolated environment achieves its isolation by controlling what tests can *reach*. There is a standing temptation — and nothing in the option's own mechanism prevents it — to achieve isolation by *stubbing or relaxing authority evaluation* instead, i.e. by not exercising the real security evaluator at all. The instrument prohibits exactly this ("isolation must not mean bypassing authority evaluation"), and a governance refusal test run against a stubbed evaluator is a weakened refusal test (constraint 10). Option B as described contains no structural mechanism that guarantees the real evaluator runs.
- **The CLI and integration surface still needs real principals.** The cmd/ entry points (the 38-case dispatcher and thirteen subsidiary binaries) and the subprocess tests genuinely exercise CLI-to-service behaviour. Deterministic test identities *definitions* do not exercise real credential verification, real revocation propagation or real permission scoping; for that, tests need real principals with real credentials — which is Option A's mechanism, not Option B's.
- **Isolation can mask missing-principal failure.** In an environment where nothing requires a principal, a test that *should* fail closed without credentials can silently pass unauthenticated. This is the mirror image of constraint 9 (no silent fallback from authenticated to anonymous execution): the isolated environment can make the fallback invisible rather than fail-closed.
- **Network isolation must still be explicit.** "No production service endpoints are reachable" is a requirement, not a mechanism. The `WS_D_LLM_*` hardcoded LAN-IP default shows the estate already has a default external host wired into configuration; Option B requires that default to be neutralised in test contexts but does not itself specify how.

### 3.4 Assessment

Option B is **necessary but not sufficient**: it is the correct substrate for the in-process majority, and is retained inside the recommendation, but alone it either under-serves the authenticated surface (no real principals, no real enforcement) or, if stretched to cover it, collapses into stubbed authority evaluation — the exact violation the instrument forbids.

---

## 4. Option C — Hybrid

### 4.1 Faithful description (instrument §3)

Use:

- **Isolated in-process tests for pure knowledge and algorithmic functionality.**
- **Ephemeral test principals for authenticated CLI and service tests.**
- **Real security enforcement for integration tests.**
- **Explicit anonymous-access tests only for authorised public operations.**

### 4.2 Reading on the evidence

Option C is not a third mechanism standing beside A and B; it is the **partitioned application** of both, matched to the estate's observed shape, plus two explicit commitments the other options lack:

- **L1 — Isolated in-process** (Option B's mechanism): the ~1,530 internal-package tests of pure knowledge and algorithmic functionality run in an isolated, non-network, credential-free environment. No principal provisioning is imposed where no authentication is exercised; the existing structural fail-closed posture (no credentials anywhere today) is preserved rather than perturbed.
- **L2 — Ephemeral governed test principals** (Option A's mechanism): applied **only** where authentication is genuinely exercised — the cmd/ entry-point tests and the two subprocess test files (`sdk/sdk_test.go`, `internal/platform/platform_test.go`) as first candidates, with the final surface list established by CLI-SEC-D5. Real identity, minimal scoped permissions, ephemeral credentials, expiry and revocation.
- **L3 — Real security enforcement for integration tests:** CLI-to-service integration tests run against the real service with the real security evaluator. No fakes, no stubs, no relaxed evaluator — honouring the binding rule that isolation must not mean bypassing authority evaluation, and keeping governance refusal tests (constraint 10) exercised against the machinery production uses.
- **L4 — Explicit anonymous-access tests only for authorised public operations:** anonymous execution appears in tests only where the accepted contract explicitly declares the operation public — never merely because a test happens to run without authentication today (instrument §2: "Do not classify a test as safely anonymous merely because it currently runs without authentication").

The detailed architecture (layer boundaries, credential lifecycle, network isolation, CI posture) is specified in **CLI-SEC-D4**; this document evaluates the option as a direction.

### 4.3 Strengths on the evidence

- **Fits the measured shape of the estate.** The partition matches the actual distribution: ~1,530 principal-free internal tests; 109 cmd/ test functions and two subprocess files that genuinely exercise CLI behaviour. Each surface gets the mechanism it needs, and only that mechanism.
- **Preserves the current structural posture.** The estate is fail-closed by absence of credentials today. Option C keeps the majority credential-free and introduces credentials only on the authenticated surface, ephemeral and revoked — the smallest possible credential surface expansion.
- **Honours the binding rule structurally.** L3 makes real enforcement a layer of the architecture rather than a hope: where enforcement matters, the real evaluator runs.
- **Protects the preserved surfaces.** The closed role/action sets, PS-3/PS-4 pins, Layer-A gate and frozen-kernel config screening are exercised as-is by L2/L3 tests, not routed around.

---

## 5. Constraint-by-constraint comparison

Legend: **PASS** — the option as described structurally ensures the constraint; **PARTIAL** — ensured only with additional mechanisms the option does not itself supply; **FAIL** — the option does not ensure the constraint or creates pressure against it.

| # | §4 Mandatory constraint | Option A | Option B | Option C | Rationale |
|---|---|---|---|---|---|
| 1 | No hard-coded reusable credentials | **PASS** | **PASS** | **PASS** | A and C require ephemeral/securely provisioned credentials with reusable static secrets prohibited; B holds no credentials at all in the isolated environment. |
| 2 | No committed plaintext secrets | **PASS** | **PASS** | **PASS** | A/C credentials are runtime-provisioned, never committed; B has no secrets present to commit. (C's reveal-once and log-redaction handling is specified in D4.) |
| 3 | No production identity-provider dependencies | **PARTIAL** | **PASS** | **PASS** | A does not itself prohibit provisioning test principals through a production identity provider; B is unreachable from production by design; C provisions principals in test-scoped infrastructure. |
| 4 | No production data access | **PASS** | **PASS** | **PASS** | A mandates test-specific storage; B is fully isolated and ephemeral; C combines both per surface. |
| 5 | No test-mode authentication bypass in production | **PARTIAL** | **PASS** | **PASS** | A governs the principal path but is silent on test-only facilities elsewhere; B explicitly forbids production activation; C carries B's prohibition plus no-bypass architecture (D4 §4). |
| 6 | No global environment variable that disables authorisation | **PARTIAL** | **PARTIAL** | **PASS** | Neither A nor B supplies a mechanism guaranteeing real authorisation evaluation for every security-relevant test; a disabling env var is a foreseeable compatibility shortcut both leave open. C's L3 runs the real evaluator and D4 forbids any such variable structurally (frozen-kernel screening preserved). |
| 7 | No shared privileged test account | **PARTIAL** | **PASS** | **PASS** | A's minimal-permission intent is right, but a single dedicated test principal reused across all authenticated tests can drift into a shared privileged account; C uses per-run ephemeral principals scoped per surface. |
| 8 | No uncontrolled test credential lifetime | **PASS** | **PASS** | **PASS** | A mandates expiry and revocation; B has no credentials to outlive anything; C inherits A's lifecycle at L2 only (D4 §2). |
| 9 | No silent fallback from authenticated to anonymous execution | **PARTIAL** | **PARTIAL** | **PASS** | A specifies provisioning but not failure behaviour; B's isolation can mask missing-principal failure as a silent unauthenticated pass; C makes provisioning failure fail-closed (TS-14 shape): the run aborts, never falls back. |
| 10 | No weakened governance refusal tests | **PARTIAL** | **PARTIAL** | **PASS** | A exercises real evaluation where applied but leaves the majority unspecified; B can be implemented by stubbing the evaluator — exactly the violation §3 forbids; C's L3 mandates the real evaluator for integration/refusal tests. |
| 11 | No secret leakage into logs, snapshots or failure reports | **PARTIAL** | **PASS** | **PASS** | A implies secure provisioning but specifies no redaction handling; B has no secrets to leak; C combines B's absence with explicit never-log/never-snapshot credential handling at L2 (D4 §2, TS-08). |
| 12 | No test fixture that can create persistent production authority | **PARTIAL** | **PASS** | **PASS** | A creates test principals — if provisioned in a production identity store, a fixture could create persistent authority; B is unreachable from production; C provisions ephemeral principals in test-scoped stores, torn down at run end. |

**Supplementary §4 closing requirements:**

| Requirement | Option A | Option B | Option C |
|---|---|---|---|
| Test identities have the minimum permissions necessary | **PASS** (stated in the option) | **PASS** (vacuously — deterministic test identities, no privileged account) | **PASS** (per-run principals scoped minimal at L2; D4 §2) |
| Framework fails closed when isolation or identity provisioning fails | **PARTIAL** (not specified) | **PARTIAL** (isolation failure behaviour not specified) | **PASS** (fail-closed provisioning; abort, never unauthenticated privileged fallback; D4 §2, TS-14) |

**Result:** Option A passes or partially passes all twelve but supplies no isolation and no fallback/bypass protection; Option B is structurally strongest on leakage and reachability but cannot serve the authenticated surface without violating the binding rule; **Option C is the only option that passes all twelve constraints and both supplementary requirements on its own terms.**

---

## 6. Recommendation

**Recommendation: Option C — the Hybrid.**

This conclusion is supported by the evidence and is consistent with the recorded F18-0 decision **D-5** ("test-security direction Option C hybrid preferred, subject to the full comparison in CLI-SEC-D3/D4"); this document is that comparison, and the evidence sustains the recorded preference:

1. **The estate's shape demands partition, not uniformity.** ~1,530 of ~1,773 test functions are principal-free internal tests of pure knowledge and algorithmic functionality; 109 cmd/ test functions and two subprocess files genuinely exercise CLI-to-service behaviour. A single uniform mechanism either imposes unnecessary credential machinery on the majority (Option A's misfit) or fails to serve the authenticated minority with real enforcement (Option B's misfit).
2. **Option C incorporates Option A.** The governed test principal — explicit identity, minimal scoped permissions, ephemeral provisioned credentials, expiry and revocation, deterministic setup/teardown, test-scoped storage, no production data, reusable identity definition but never a reusable static secret — is adopted **for the authenticated surface only** (cmd/ entry-point tests and the two subprocess test files as first candidates; final surface list per CLI-SEC-D5). Option A is not discarded; it is scoped to where authentication is genuinely exercised.
3. **Option C incorporates Option B.** The isolated non-network environment — no production credentials, no reachable production endpoints, ephemeral test data, deterministic test identities, anonymous only where the accepted contract allows, test-only facilities inert in production — is adopted **for the in-process majority**, with the binding rule enforced structurally: where authority evaluation matters, the real evaluator runs (L3); isolation is never achieved by bypassing it.
4. **Only Option C satisfies all twelve §4 constraints and both supplementary requirements as a whole architecture** (§5), including the two neither A nor B guarantees: no authorisation-disabling escape hatch, and fail-closed provisioning with no silent authenticated→anonymous fallback.
5. **The `WS_D_LLM_*` hardcoded LAN-IP default is an isolation risk that Option C's network-isolation requirement must and does address** (explicit test-supplied configuration for any external endpoint; no silent egress to any default host) — specified in CLI-SEC-D4 §3 and routed to F18-1 for implementation. Option A leaves this entirely unaddressed; Option B states the requirement without a mechanism.

The resulting architecture is specified in **CLI-SEC-D4**; the TS-01..16 acceptance tests that will verify it at implementation are specified in **CLI-SEC-D6**.

---

## 7. Non-effect statement

This document is a design assessment only. It makes no product, CLI or test-framework change and authorises none. It does not implement authentication, does not change existing CLI commands, does not rewrite tests, does not create persistent service accounts, does not introduce production credential storage, does not open ECOS-G, does not release F18-1 through F18-5, does not modify security policy, does not alter Lattice knowledge storage, does not change protected surfaces and does not lift standing pauses (instrument §10).

---

## 8. Boundaries preserved

- **No product, CLI or test-framework change** made or authorised by this document.
- **F18-1 through F18-5: RESERVED** — no phase below is released; each requires its own Authority commission, with no automatic progression (R-18-8).
- **P5-R remains blocked** pending separate Authority acceptance of the minimum secure-service contract (MSS-01..10).
- **All thirteen standing pauses remain binding** — none lifted by this assessment.
- **The architecture is fail-closed**: if identity or isolation provisioning fails, test execution aborts — never falls back to unauthenticated privileged execution (TS-14).
- **No production security bypass**: no test-mode bypass in production, no global authorisation-disabling variable, no test-only facility activatable in production.

*End of CLI-SEC-D3.*
