# CLI-SEC-D4 — Recommended Test Identity, Isolation and CI Architecture

**Instrument:** AUTHORITY-ECOS-F-18-CLI-SECURITY-AND-TEST-ISOLATION-ASSESSMENT-01
**Parent:** AUTHORITY-ECOS-F-18-OPENING-01 (F18-0 binding supplement)
**Authority:** figurativelycthulhu — **Executor:** Zed (FM-M7 Fugue-Fast)
**Status:** F18-0 DESIGN ASSESSMENT — no product, CLI or test-framework change made or authorised
**Date:** 2026-12-24

---

## 0. Deliverable identification

This is **CLI-SEC-D4** per instrument §8 ("Recommended test identity, isolation and CI architecture"). It discharges gates **CLI-SEC-AC-06** (no production security bypass introduced), **CLI-SEC-AC-07** (credential generation, expiry, rotation and cleanup specified) and **CLI-SEC-AC-08** (CI and local test execution compatibility established). It takes as its decided direction the conclusion of **CLI-SEC-D3** — **Option C, the Hybrid** — consistent with the recorded F18-0 decision **D-5**. It specifies the architecture only; implementation is **not released** and belongs to F18-1 and successor phases under their own Authority commissions. The TS-01..16 acceptance tests that will verify this architecture at implementation are specified in **CLI-SEC-D6**.

**No product, CLI or test-framework change is made or authorised by this document.**

---

## 1. Architecture overview — Option C in four layers

The architecture partitions the test estate (captured findings: ~1,773 test functions / 187 files — internal/ ~1,530; tests/ 81; cmd/ 109; sdk/ 53) into four layers, each receiving only the mechanism its security requirement demands:

### L1 — Isolated in-process tests (the majority of the estate)

- **Surface:** the ~1,530 internal-package tests of pure knowledge and algorithmic functionality, plus the tests/ suite (81) and sdk/ unit tests (53) insofar as CLI-SEC-D5's final classification places them here.
- **Mechanism:** isolated, non-network, in-process execution. **No principals.** No credentials, no identity provisioning, no network reachability.
- **Rationale:** these tests exercise knowledge and algorithmic functionality that requires no authentication; imposing principal machinery here would create unnecessary credential surface (CLI-SEC-D3 §2.3). The estate's current structural posture — no credentials, tokens, test identities or bypass flags anywhere — is preserved, not perturbed.
- **Isolation is not bypass:** L1 tests do not exercise authority evaluation at all (no authority surface is in play); this is not a relaxation of authority evaluation, which would be prohibited. Where a test touches an authority-relevant path, it belongs in L2/L3, not L1.

### L2 — Ephemeral governed test principals for authenticated CLI and service tests

- **Surface (first candidates, per captured findings):** the cmd/ entry-point tests — `lattice` (38-case dispatcher) plus `lattice-exchange`, `lrv`, `absencecheck`, `behaviourgen`, `certify`, `conformance`, `fidelitycheck`, `lifecycle`, `reeval`, `registergen`, `restartcheck`, `semantic-matrix`, `understanding` (109 cmd/ test functions) — and the **only** two subprocess test files, `sdk/sdk_test.go` and `internal/platform/platform_test.go`.
- **Final surface list:** established by **CLI-SEC-D5** (per-test classification: requires authenticated execution / explicit anonymous access / isolated in-process / test service principal / separate security-negative test / unaffected). This document specifies the mechanism; D5 fixes the membership.
- **Mechanism:** each run provisions ephemeral test principals under the WS-S credential contract (§2) — explicit identity, minimal scoped permissions, ephemeral credentials, deterministic setup/teardown, expiry and revocation at teardown.

### L3 — Real security enforcement for integration tests

- **Surface:** tests that exercise CLI-to-service integration, including the subprocess-spawning tests, negative-path security tests and governance refusal tests.
- **Mechanism:** the **real service** and the **real security evaluator** — the preserved enforcement surface: `internal/platform/authsecrets.go` (PS-3 AUTH-1..9; PS-4 SEC-1..9; closed roles RoleNone/Deploy/Config/Ops; actions A-1..A-14; PB-2, PB-3), `internal/operator/permission.go` and `authority.go`, `internal/identity/declared.go`, `internal/authoritytrust/gate.go` (Layer-A, ADR-0157).
- **No fakes:** no stubbed evaluator, no relaxed permission model, no test-mode shortcut. This is the structural guarantee of the instrument §3 binding rule — *isolation must not mean bypassing authority evaluation* — and of constraint 10 (no weakened governance refusal tests): refusal paths are tested against the machinery production uses.
- **Alignment with the F18-X rule:** real enforcement for real surfaces matches the tranche sequencing rule that successor phases consume accepted contracts rather than inventing parallel security.

### L4 — Explicit anonymous-access tests only for authorised public operations

- **Surface:** only operations the accepted contract **explicitly declares public**.
- **Mechanism:** anonymous execution appears in tests solely where the contract permits it — never merely because a test happens to run without authentication today (instrument §2: "Do not classify a test as safely anonymous merely because it currently runs without authentication").
- **Negative space:** for every operation not declared public, the corresponding test is a **security-negative test** asserting fail-closed refusal without authentication (TS-04 shape), not an anonymous-pass test.

---

## 2. Test identity lifecycle (L2/L3)

All test principals are governed by the WS-S credential contract, consistent with the F18-D3 recorded decision **D-1** (Argon2id password lifecycle) and the credential lifecycle designed for F18-1 (API-key/PAT lifecycle with scopes/expiry/rotation/revocation; secrets-management boundary). The lifecycle is:

1. **Generation.** Test principals are created per run (or per surface group within a run) through the same identity and credential machinery production uses — same hashing contract (Argon2id, per D-1), same credential types, same scope model against the closed role/action sets. **A reusable test identity *definition* (name, permission scope, lifecycle rules) is acceptable and may be versioned; a reusable static secret is not** (instrument §3) and **no credential material is committed anywhere, ever**.
2. **Minimal scoped permissions.** Each test principal holds the minimum permissions necessary (instrument §4 closing requirement) for the specific operations its tests exercise, expressed against the closed sets (roles RoleNone/Deploy/Config/Ops; actions A-1..A-14). No test principal is privileged beyond its surface; **no shared privileged test account exists**.
3. **Expiry and revocation.** Credentials carry explicit expiry no later than run teardown; teardown deterministically revokes and destroys them. Revocation **propagates**: a revoked test credential is rejected everywhere the enforcement surface checks it, including cached-session paths — verified by TS-02 and TS-13 (rotation of one credential must not invalidate unrelated test identities, which requires per-principal independence, not a shared account).
4. **Reveal-once handling.** Provisioned credential material is returned exactly once at provisioning and never retrievable again; consumption is through the least-exposing channel available to the test harness at implementation.
5. **No leakage.** Credential material never appears in logs, snapshots, failure reports, test names, assertion messages or artefacts (TS-08). Failure reports reference the principal's identity — never its secret.
6. **Deterministic setup/teardown.** Identity and credential creation, scoping, use, revocation and destruction follow a fixed, deterministic path on every run — no manual residual state, no carry-over between runs.
7. **Fail-closed provisioning (TS-14).** If identity or isolation provisioning fails — at any step of the lifecycle — **the test run aborts**. There is **never** a fallback to unauthenticated privileged execution, never a degraded "best-effort" mode, never a silent continuation under anonymous identity. The framework fails closed. This is the direct structural satisfaction of instrument §4's closing requirement and of constraint 9 (no silent fallback from authenticated to anonymous execution).

---

## 3. Network and data isolation

- **No production credentials.** No production credential, token or identity material exists in any test context (constraint 1, 2, 3).
- **No production endpoints reachable from tests.** Test execution cannot reach production service endpoints (constraint 4); L1 additionally cannot reach any external endpoint at all.
- **Ephemeral, cleaned test data (TS-10).** Test storage is isolated, ephemeral and deterministically cleaned at teardown — no persistent residue, no production data access in either direction.
- **Explicit test-supplied configuration for any external endpoint.** Any external endpoint a test legitimately requires must be **explicitly supplied in test configuration** — no default egress.
  - **Recorded design requirement — WS_D_LLM_* hardcoded LAN-IP default.** The captured findings show `WS_D_LLM_*` environment variables carrying a **hardcoded LAN-IP default** (`http://192.168.68.86:11434`). Under config precedence flags → env → `.lattice/config.yaml`, this default would silently govern any test that does not explicitly override it — a silent egress to a hardcoded external host. **Design requirement:** test configuration shall not silently egress to any default host; every external endpoint in a test context must be explicitly configured or the test must run without external reachability. **This is recorded here as a design requirement and routed to F18-1 for implementation. Nothing is changed now** — no code, no configuration, no test is modified by this document.
  - The remaining captured environment variables (`LATTICE_TEST_LLM_NUM_CTX`, `LATTICE_TEST_LLM_PREDICT`, `LATTICE_PROVIDER`, `LATTICE_LOCATION`) are test-configuration inputs and remain subject to the same explicit-configuration rule at implementation.
- **Parallel-test isolation (TS-09).** Concurrent tests share **no authority state**: each test's principals, credentials, storage and any in-process authority fixtures are scoped to that test; no parallel test can read, corrupt or inherit another's authority state. Cross-test authority coupling is a design defect, not a convenience.

---

## 4. Production-bypass prohibition

- **No test-mode authentication bypass in production.** No code path, build tag, configuration key or flag permits tests to skip authentication or authorisation in a production-activatable way (constraint 5; TS-07).
- **No global environment variable disabling authorisation.** No environment variable — global or scoped — may disable, relax or bypass authorisation evaluation for any execution (constraint 6). The absence of any such variable today (captured findings: no bypass flags exist) is **preserved as a structural asset**.
- **Test-only facilities cannot activate in production (TS-07).** Any test-only facility introduced at implementation is structurally inert outside test execution contexts; activation requires explicit test-context configuration, never environment, defaults or production configuration.
- **Frozen-kernel config screening preserved.** `internal/platform/config.go`'s screening that **refuses bypass-shaped keys** is a load-bearing structural asset of this architecture: even a future accidental bypass-shaped configuration key would be refused at the frozen kernel. Its preservation is required, not incidental.
- **Closed role/action sets and pins preserved.** The closed roles (RoleNone/Deploy/Config/Ops) and closed actions (A-1..A-14), the PS-3 (AUTH-1..9) and PS-4 (SEC-1..9) pins, PB-2 and PB-3, and the Layer-A authority gate (`internal/authoritytrust/gate.go`, ADR-0157) are **exercised, not routed around**: L2 tests act as scoped principals against these sets; L3 tests assert real enforcement and real refusal through them. No new test role or action is invented outside the closed sets.
- **No silent elevation.** Consistent with instrument §5, the CLI must not silently elevate anonymous execution into a privileged operation; the corresponding negative tests are part of L3/L4 (TS-04, TS-05).

---

## 5. CI and local execution

- **CI runs without long-lived privileged credentials (TS-12).** No long-lived privileged credential exists in CI. Every credential used in a CI run is provisioned at run start under the §2 lifecycle and revoked and destroyed at teardown. Nothing persists between runs; nothing is stored in CI configuration, caches or secrets-adjacent stores as a reusable test secret.
- **Local developer parity.** Local execution uses the **same provisioning path** as CI — same identity machinery, same scoping, same teardown, same fail-closed behaviour. There is no "developer shortcut" mode that skips provisioning, weakens isolation or relaxes enforcement; parity is what makes negative-path results reproducible on a developer machine.
- **CI CONFIGURATION DETAIL: TO BE VERIFIED AT IMPLEMENTATION (DEST: F18-1).** The captured findings for this assessment did not include the current CI runner configuration, secret-store wiring or runner network posture. **No CI detail is invented here.** The above requirements are binding on the implementation; the concrete CI configuration (runner environment, provisioning hook placement, teardown guarantees, runner-side secret handling) shall be verified and recorded at F18-1 implementation against this section, with any divergence surfaced for Authority disposition.
- **Compatibility established (AC-08).** Under this architecture, CI and local execution remain compatible with the estate: the L1 majority requires no credentials and therefore no CI credential infrastructure; L2/L3 require only per-run ephemeral provisioning on the same deterministic path locally and in CI. Exit-code and typed-error contracts are preserved by design (TS-11; CLI-SEC-D5).

---

## 6. Constraint → mechanism table

Each of the twelve instrument §4 mandatory constraints mapped to the specific architecture mechanism that satisfies it:

| # | §4 Mandatory constraint | Satisfying mechanism |
|---|---|---|
| 1 | No hard-coded reusable credentials | §2 lifecycle: credentials generated per run through the WS-S contract; reusable static secrets prohibited; reusable identity *definitions* only. L1 holds no credentials at all. |
| 2 | No committed plaintext secrets | §2(1),(5): credential material is runtime-provisioned, reveal-once, never committed anywhere; never in logs, snapshots or failure reports (TS-08). |
| 3 | No production identity-provider dependencies | §1 L2: test principals provisioned in test-scoped identity infrastructure via the per-run lifecycle; no production IdP is consulted by test execution. |
| 4 | No production data access | §1 L1/L2/L3 layering + §3: test-specific ephemeral storage, cleaned at teardown (TS-10); no production endpoints reachable. |
| 5 | No test-mode authentication bypass in production | §4: no bypass path in production; test-only facilities structurally inert in production (TS-07); frozen-kernel screening of bypass-shaped keys preserved. |
| 6 | No global environment variable that disables authorisation | §4: prohibited outright; structural preservation of the current no-bypass-flag posture; L3 runs the real evaluator for all security-relevant tests. |
| 7 | No shared privileged test account | §1 L2 + §2(2): per-run ephemeral principals, each scoped minimal against the closed role/action sets; per-principal independence also serves TS-13. |
| 8 | No uncontrolled test credential lifetime | §2(3): explicit expiry no later than teardown; deterministic revocation at teardown with revocation propagation (TS-02). |
| 9 | No silent fallback from authenticated to anonymous execution | §2(7): fail-closed provisioning — any provisioning failure aborts the run; never unauthenticated privileged execution (TS-14). |
| 10 | No weakened governance refusal tests | §1 L3: real service, real security evaluator — refusal paths exercised against the preserved enforcement surface (Layer-A gate, PS-3/PS-4, closed sets); no stubs or fakes. |
| 11 | No secret leakage into logs, snapshots or failure reports | §2(5): credential material never enters logs, snapshots, failure reports or artefacts; failure reports reference principal identity only (TS-08). |
| 12 | No test fixture that can create persistent production authority | §2 + §3: principals are ephemeral, test-scoped, revoked and destroyed at teardown; test fixtures have no reach into production authority stores; test data cleaned (TS-10). |

**Supplementary §4 closing requirements:**

| Requirement | Satisfying mechanism |
|---|---|
| Test identities have the minimum permissions necessary | §2(2): minimal scoped permissions per principal against closed roles RoleNone/Deploy/Config/Ops and actions A-1..A-14. |
| Framework fails closed when isolation or identity provisioning fails | §2(7): abort on any provisioning or isolation failure; never fall back to unauthenticated privileged execution (TS-14). |

---

## 7. Future acceptance tests linkage

The architecture specified here is verified at implementation by the acceptance tests **TS-01 through TS-16**, specified in full in **CLI-SEC-D6** ("TS-01 through TS-16 acceptance-test specification", instrument §8/§7). In summary: TS-01..03 verify principal creation, expiry/revocation and production-resource denial; TS-04..06 verify fail-closed authentication, governance refusal and contract-scoped anonymous access; TS-07..11 verify the bypass prohibition, leak prohibition, parallel isolation, storage cleanup and CLI contract preservation; TS-12..14 verify CI credential posture, rotation independence and fail-closed setup; TS-15..16 verify real CLI-to-service enforcement and non-security regression compatibility. Per instrument §7, these are **proposed future implementation tests, not tests that must pass during this assessment**. This document makes no test change and passes no test.

---

## 8. Non-effect statement

This document is a design specification only. It makes no product, CLI or test-framework change and authorises none. It does not implement authentication, does not change existing CLI commands, does not rewrite tests, does not create persistent service accounts, does not introduce production credential storage, does not open ECOS-G, does not release F18-1 through F18-5, does not modify security policy, does not alter Lattice knowledge storage, does not change protected surfaces and does not lift standing pauses (instrument §10). The `WS_D_LLM_*` default-host design requirement recorded in §3 is routed to F18-1 and changes nothing now.

---

## 9. Boundaries preserved

- **No product, CLI or test-framework change** made or authorised by this document.
- **F18-1 through F18-5: RESERVED** — no phase below is released; each requires its own Authority commission, with no automatic progression (R-18-8).
- **P5-R remains blocked** pending separate Authority acceptance of the minimum secure-service contract (MSS-01..10).
- **All thirteen standing pauses remain binding** — none lifted by this assessment.
- **The architecture is fail-closed**: if identity or isolation provisioning fails, test execution aborts — never falls back to unauthenticated privileged execution (TS-14).
- **No production security bypass**: no test-mode bypass in production, no global authorisation-disabling variable, no test-only facility activatable in production.

*End of CLI-SEC-D4.*
