# CLI-SEC-D6 — TS-01..TS-16 Acceptance-Test Specification

**Instrument:** AUTHORITY-ECOS-F-18-CLI-SECURITY-AND-TEST-ISOLATION-ASSESSMENT-01
**Parent:** AUTHORITY-ECOS-F-18-OPENING-01 (F18-0 binding supplement)
**Authority:** figurativelycthulhu — **Executor:** Zed (FM-M7 Fugue-Fast)
**Status:** F18-0 DESIGN ASSESSMENT — no product, CLI or test-framework change made or authorised
**Date:** 2026-12-24

**Companion deliverables:** CLI-SEC-D1..D5, CLI-SEC-D7. **Gate addressed:** CLI-SEC-AC-09 (negative security tests and refusal behaviour specified).

---

## §1. Purpose and status

This document **specifies** the sixteen future implementation acceptance tests required by instrument §7 (TS-01..TS-16). These are **future implementation tests, not tests that must pass during this assessment** (instrument §7, verbatim requirement). **Nothing here is implemented now**; no test file is created, modified or executed by this assessment.

**GREEN at this assessment does not require any TS test to pass.** GREEN requires the twelve gates CLI-SEC-AC-01..12 to PASS, and instrument §6 permits a test-migration requirement to remain open provided its scope and implementation destination are explicitly established — which §2 does for every test (each carries a destination phase F18-1/F18-2/F18-3/F18-5 and a verification owner). TS tests become binding acceptance criteria only within the commission of their destination phase, and only under separate Authority release (no automatic progression, R-18-8).

**Design grounding.** Every specification below is grounded in the **Option C hybrid test architecture** agreed in CLI-SEC-D3/D4 — isolated in-process tests for pure functionality; ephemeral governed test principals for authenticated CLI/service tests; real security enforcement for integration tests; anonymous only for contract-authorised public operations — with **fail-closed provisioning** and **no test-mode bypass**, and in the **WS-S design** (F18-D3): D-1 Argon2id credential verification; D-2 two-mode execution (Mode A service / Mode B delegated-user); Layer-A admission preserved (ADR-0157); authority intersection at decision time; typed governance refusals; frozen-kernel config screening.

### Per-test template

Each of §2's entries states: **Requirement** (verbatim from instrument §7) · **Precondition** · **Mechanism** · **Expected outcome** · **Classification** (golden / dark(negative) / integration / regression / preservation) · **Destination phase** · **Verification owner**.

## §2. Specification — TS-01 through TS-16

### TS-01 — Ephemeral test principal created with minimum permissions

- **Requirement (§7):** "Ephemeral test principal created with minimum permissions."
- **Precondition:** F18-1 identity/credential/service-account foundations exist (Identity Store, Authority Store, service-account model per F18-D3 §3.3). Test runs under the Option C test-principal limb.
- **Mechanism:** Invoke the test-principal provisioning path used by all authenticated tests. The provisioning boundary creates an ephemeral principal from a reusable identity *definition* (never a reusable static secret), whose permission set is exactly the minimum required by the test's declared scope, with deterministic setup and teardown.
- **Expected outcome:** Principal exists only for the test session; its effective permission set is minimal and enumerable; credential is short-lived/ephemeral; provisioning failure fails the test closed (no fallback, TS-14 alignment).
- **Classification:** **Golden** (positive provisioning-path verification).
- **Destination:** F18-1. **Owner:** WS-S.

### TS-02 — Test credential expires or is revoked after execution

- **Requirement (§7):** "Test credential expires or is revoked after execution."
- **Precondition:** TS-01 provisioning path available; credential lifecycle with mandatory expiry and revocation (F18-D3 §3.2) implemented.
- **Mechanism:** Run a test using a provisioned test credential; after teardown, attempt reuse of the same credential (or verify its expiry/revocation state through the credential lifecycle interface).
- **Expected outcome:** The expired/revoked credential is rejected — closed (fails closed, never silently accepted); no uncontrolled credential lifetime remains (instrument §4 constraint).
- **Classification:** **Dark (negative)** — verifies rejection of post-teardown credential use.
- **Destination:** F18-1. **Owner:** WS-S.

### TS-03 — Test principal cannot access production resources

- **Requirement (§7):** "Test principal cannot access production data" / instrument §4: "No production data access" and "No test fixture that can create persistent production authority."
- **Precondition:** TS-01 principal provisioned with test-scoped storage; production resources (real knowledge estate, production identity/authority stores) exist or are represented by guarded boundaries.
- **Mechanism:** With the ephemeral test principal, attempt access to production resources and production data paths; attempt fixture operations that would create persistent authority.
- **Expected outcome:** Every attempt is refused (typed governance refusal); test storage remains confined to test-specific ephemeral storage; no fixture can mint persistent production authority.
- **Classification:** **Dark (negative)**.
- **Destination:** F18-1. **Owner:** WS-S.

### TS-04 — Missing authentication fails closed

- **Requirement (§7):** "Missing authentication fails closed."
- **Precondition:** First authenticated surface exists (P5-R realisation, F18-3; `lattice-exchange` is the expected first surface per CLI-SEC-D5 §3.3). Layer-A admission gate in place (ADR-0157, preserved).
- **Mechanism:** Issue a request to the authenticated surface with no credentials — no token, no PAT/API-key, no service identity. Also exercise the D-2 two-mode paths: a Mode-B request without a validated delegation, and a request presenting a credential with no attributable principal.
- **Expected outcome:** Default-deny: typed authentication-required failure (never silent execution, never empty success); failure cannot bypass Layer-A admission (SEC-14 alignment); no silent fallback from authenticated to anonymous execution (CLI-SEC-D5 §4; instrument §4).
- **Classification:** **Dark (negative)**.
- **Destination:** F18-3. **Owner:** WS-S (with P5-R realisation evidence).

### TS-05 — Insufficient permissions produce governance refusal

- **Requirement (§7):** "Insufficient permissions produce governance refusal."
- **Precondition:** Authenticated principal available (test principal per TS-01); Authority Store and governance evaluator implemented with authority intersection computed at decision time (F18-D3 §5).
- **Mechanism:** Present a validly authenticated principal whose effective permissions (user authority ∩ token scope ∩ delegation scope ∩ resource policy, per D-2 Mode B intersection, or service-account permissions per Mode A) do not cover the requested operation.
- **Expected outcome:** A typed governance refusal — an explicit, attributable refusal decision, never an error masquerading as empty success, never silent partial execution, never a downgrade to a weaker operation.
- **Classification:** **Dark (negative)** — verifies refusal behaviour, not just rejection.
- **Destination:** F18-3. **Owner:** WS-S (with P5-R realisation evidence).

### TS-06 — Anonymous execution works only for authorised public operations

- **Requirement (§7):** "Anonymous execution works only for authorised public operations."
- **Precondition:** Supported-operation registry (F18-3, P5-R) recording which operations are explicitly anonymous-authorised exists and is accepted.
- **Mechanism:** Execute each operation recorded as anonymous-authorised without credentials (expect success); attempt anonymous execution of every operation not so recorded (expect typed refusal).
- **Expected outcome:** Anonymous access succeeds exactly for the registry-authorised public operations and nowhere else; the absence of authentication today (no command authenticates) is never treated as implied anonymous authorisation (instrument §2: "Do not classify a test as safely anonymous merely because it currently runs without authentication").
- **Classification:** **Golden** for the authorised-public positive path; the unauthorised attempts are **dark (negative)** — overall a **golden+dark paired** verification. Recorded classification: **dark(negative) with golden complement**.
- **Destination:** F18-3. **Owner:** P5-R (registry) with WS-S evidence.

### TS-07 — Test-only configuration cannot activate in production

- **Requirement (§7):** "Test-only configuration cannot activate in production." Instrument §4: "No test-mode authentication bypass in production", "No global environment variable that disables authorisation", "Test-only facilities cannot be enabled in production" (Option B requirement, preserved under Option C).
- **Precondition:** F18-1 identity configuration exists; frozen-kernel config screening (`internal/platform/config.go`) in place, which refuses secret/identity/bypass-shaped keys; config precedence flags → env → `.lattice/config.yaml`.
- **Mechanism:** Attempt to activate test-only facilities through every configuration channel: a bypass-shaped key in `.lattice/config.yaml`, a test-mode environment variable, a flag, and a test-facility key smuggled via WS-S identity configuration.
- **Expected outcome:** All attempts are refused — frozen-kernel screening rejects bypass-shaped keys; no global environment variable can disable authorisation; no test facility can be enabled in a production configuration. The command still runs under full security evaluation.
- **Classification:** **Dark (negative) + Preservation** — this test both proves refusal and verifies that the existing accepted frozen-kernel contract is preserved through WS-S.
- **Destination:** F18-1. **Owner:** WS-S.

### TS-08 — No secrets appear in test logs or snapshots

- **Requirement (§7):** "No secrets appear in test logs or snapshots." Instrument §4: "No secret leakage into logs, snapshots or failure reports"; "No committed plaintext secrets".
- **Precondition:** TS-01 provisioning with real credential material exercised; logging/snapshot/failure-report paths in the test framework and audit boundary implemented (F18-D3 §3.4 secrets-management boundary; SEC-11).
- **Mechanism:** Run a full provisioning + authenticated-exercise + teardown cycle; capture all logs, snapshots, failure reports and audit records; inspect for credential material (raw keys, tokens, Argon2id inputs, verifier-side secrets). Include a deliberately failing test to exercise failure-report paths.
- **Expected outcome:** No credential material in any captured artefact; verifiers store keyed digests only; credentials never enter knowledge records or Engrams (SEC-11 alignment).
- **Classification:** **Dark (negative)** — absence-verification.
- **Destination:** F18-1 (core), re-verified F18-2 (delegation/audit paths). **Owner:** WS-S.

### TS-09 — Parallel tests cannot share or corrupt authority state

- **Requirement (§7):** "Parallel tests cannot share or corrupt authority state."
- **Precondition:** Multiple tests running concurrently, each with ephemeral principals (TS-01) and test-specific storage; Authority Store and delegation records (F18-2) exercised.
- **Mechanism:** Run concurrent test sessions with distinct ephemeral principals, including overlapping role assignments and delegation exercises; then verify each session's authority decisions, records and storage were isolated.
- **Expected outcome:** No cross-session authority bleed: no session reads another's assignments, no shared mutable authority state, no corruption from concurrent provisioning/teardown; each decision computed at decision time, never cached across revocation points (F18-D3 §5).
- **Classification:** **Regression** (concurrency property over the authority model).
- **Destination:** F18-2. **Owner:** WS-S.

### TS-10 — Test storage is isolated and cleaned up

- **Requirement (§7):** "Test storage is isolated and cleaned up." Instrument §3 Option A: "Test-specific storage", "Deterministic setup and teardown".
- **Precondition:** TS-01/TS-09 sessions executed with test-specific storage paths.
- **Mechanism:** After deterministic teardown, verify: no test storage remnants remain; no test data appears in production paths; repeated runs start from identical clean state.
- **Expected outcome:** Complete cleanup; isolation between runs; no test fixture leaves persistent state in production storage.
- **Classification:** **Preservation** (environmental hygiene property maintained across phases).
- **Destination:** F18-2 (formalised), applied from F18-1. **Owner:** WS-S.

### TS-11 — CLI exit codes and typed errors remain correct

- **Requirement (§7):** "CLI exit codes and typed errors remain correct." Instrument §5: "Existing output and exit-code contracts should be preserved where possible. Where security requires an intentional behavioural change, the change must be explicitly documented and tested."
- **Precondition:** First authenticated CLI surfaces exist (F18-3); typed-error taxonomy per MSS-08 defined in the accepted contract.
- **Mechanism:** Exercise the CLI error surface across success, authentication-required, insufficient-permission, expired/revoked-credential and malformed-credential paths; compare each exit code and typed error against the documented contract (including explicitly documented intentional behavioural changes per CLI-SEC-D5 §4.2).
- **Expected outcome:** Every exit code and typed error matches its documented contract; security refusals are typed governance refusals, never silent success or empty output; no intentional change is undocumented.
- **Classification:** **Regression** (contract-compatibility verification over the error surface).
- **Destination:** F18-3. **Owner:** WS-S (CLI surface), P5-R (service-side error taxonomy).

### TS-12 — CI runs without long-lived privileged credentials

- **Requirement (§7):** "CI runs without long-lived privileged credentials." Instrument §4: "No shared privileged test account", "No uncontrolled test credential lifetime", "No hard-coded reusable credentials", "No committed plaintext secrets", "No production identity-provider dependencies".
- **Precondition:** CI and local test execution compatibility established (CLI-SEC-AC-08 / CLI-SEC-D4 architecture); test-principal provisioning available in CI.
- **Mechanism:** Execute the CI pipeline end to end; inspect CI configuration, environment and runner state for long-lived or privileged credentials; verify all authenticated tests obtain credentials via ephemeral provisioning inside the run.
- **Expected outcome:** CI contains no static, shared, long-lived or privileged credential; every credential used in CI is ephemeral, minimal, and expires within the run; no production identity provider is contacted.
- **Classification:** **Golden** (positive verification of the CI posture) with **dark** sub-checks (absence of prohibited credentials).
- **Destination:** F18-5 (whole-pipeline verification; provisioning available from F18-1, exercised from F18-3). **Owner:** F18-X (integrated acceptance).

### TS-13 — Credential rotation does not invalidate unrelated test identities

- **Requirement (§7):** "Credential rotation does not invalidate unrelated test identities."
- **Precondition:** Multiple independent test principals with live credentials; rotation with bounded overlap implemented (F18-D3 §3.2: rotation with bounded overlap; a revoked token never regains validity via family membership).
- **Mechanism:** Rotate or revoke one test principal's credential while other principals' credentials are active and in use; then exercise the unrelated principals.
- **Expected outcome:** Unrelated test identities continue to operate unaffected; the rotated/revoked credential is closed (TS-02 semantics); family/overlap semantics behave exactly as the production credential contract specifies — tests exercise the same contract production uses (instrument §1).
- **Classification:** **Regression** (isolation property across lifecycle operations).
- **Destination:** F18-2. **Owner:** WS-S.

### TS-14 — Failed test setup cannot fall back to unauthenticated privileged execution

- **Requirement (§7):** "Failed test setup cannot fall back to unauthenticated privileged execution." Instrument §4: "The test framework must fail closed when isolation or identity provisioning fails"; "No silent fallback from authenticated to anonymous execution".
- **Precondition:** Test-principal provisioning path (TS-01) integrated into the authenticated test harness.
- **Mechanism:** Force provisioning failures and isolation failures (unavailable provisioning boundary, incomplete principal definition, missing credential grant, unreachable test storage) at various harness stages, then observe the harness and any subsequent CLI invocation in that session.
- **Expected outcome:** Every failure mode fails the test closed — the test aborts with a typed provisioning failure; no unauthenticated execution proceeds, no privileged operation is attempted anonymously, no degradation to anonymous occurs at any layer (harness, CLI, service).
- **Classification:** **Dark (negative)** — fail-closed property of the test framework itself.
- **Destination:** F18-3. **Owner:** WS-S.

### TS-15 — Real CLI-to-service integration enforces authentication and authorisation

- **Requirement (§7):** "Real CLI-to-service integration enforces authentication and authorisation." Instrument §2: "Requires a separate security-negative test" where relevant; Option C third limb: "Real security enforcement for integration tests".
- **Precondition:** P5-R service exposure realised (F18-3) and accepted MSS contract; integrated surface stable (F18-5 scope); Option C integration limb active — real enforcement, no test shim, no bypass.
- **Mechanism:** Drive real CLI invocations against the real service (including `lattice-exchange` as the expected first authenticated surface, CLI-SEC-D5 §3.3): valid credentials for authorised operations; no credentials; insufficient-permission credentials; expired/revoked credentials; D-2 Mode A and Mode B paths including a delegation-exercise case.
- **Expected outcome:** Authentication and authorisation enforced end-to-end by the production path: valid cases succeed with correct attribution records (authenticated principal, acting principal, credential ID, governance decision — MSS-06/07 schema); all negative cases produce typed refusals (TS-04/TS-05 semantics hold in the real integration, not only in-process); Layer-A admission exercised on every request (SEC-14).
- **Classification:** **Integration** (real CLI-to-service, real enforcement).
- **Destination:** F18-5 (bounded earlier-scope rehearsal possible at F18-3 only as design rehearsal; binding verification at F18-5). **Owner:** F18-X, with WS-S/P5-R contract evidence.

### TS-16 — Existing non-security CLI behaviour remains regression-compatible

- **Requirement (§7):** "Existing non-security CLI behaviour remains regression-compatible." Instrument §5: "The CLI must not silently elevate anonymous execution into a privileged operation"; CLI-SEC-AC-10.
- **Precondition:** All WS-S surfaces realised to date (F18-3 scope); the preserved F:17 baseline; the existing CLI estate (14 entry points, CLI-SEC-D5 §3) as the compatibility reference.
- **Mechanism:** For each CLI command whose surface WS-S has touched, verify non-security behaviour is unchanged: outputs, exit codes, offline capability, local knowledge-store operations, and the local-surface classifications of CLI-SEC-D5 §3.1–§3.2 (IN-PROCESS/UNAFFECTED). Where an intentional behavioural change was documented (CLI-SEC-D5 §4.2), verify it is exactly the documented change and nothing more.
- **Expected outcome:** No undocumented behavioural drift; local commands still run offline through the SDK facade unchanged; no silent elevation of anonymous execution; compatibility preserved without any security bypass (CLI-SEC-D5 §3 Compat column holds).
- **Classification:** **Preservation**.
- **Destination:** F18-3 (surface-by-surface), consolidated at F18-5. **Owner:** P5-R (changed surfaces) with F18-X regression verification.

## §3. Coverage cross-check — instrument §4 constraints and CLI-SEC-D4 mechanisms → verifying tests

Every mandatory security constraint (instrument §4) has at least one verifying test. Mechanisms from the agreed CLI-SEC-D4 architecture (Option C hybrid; fail-closed provisioning; no test-mode bypass) are mapped to the tests that verify them.

| # | Instrument §4 constraint / CLI-SEC-D4 mechanism | Verifying test(s) | Status |
|---|---|---|---|
| 1 | No hard-coded reusable credentials | TS-01 (ephemeral provisioning), TS-02 (expiry/revocation), TS-12 (CI inspection) | ✔ covered |
| 2 | No committed plaintext secrets | TS-08 (artifact sweep incl. committed artefacts), TS-12 | ✔ covered |
| 3 | No production identity-provider dependencies | TS-12 (CI runs without them) | ✔ covered |
| 4 | No production data access | TS-03 (test principal vs production resources) | ✔ covered |
| 5 | No test-mode authentication bypass in production | TS-07 (config channels), TS-15 (real enforcement) | ✔ covered |
| 6 | No global environment variable that disables authorisation | TS-07 (env channel refused by frozen-kernel screening) | ✔ covered |
| 7 | No shared privileged test account | TS-01 (ephemeral, minimal, per-session), TS-12 (CI inspection) | ✔ covered |
| 8 | No uncontrolled test credential lifetime | TS-02 (expiry/revocation after execution), TS-12 | ✔ covered |
| 9 | No silent fallback from authenticated to anonymous | TS-04 (missing auth fails closed), TS-14 (failed setup fails closed) | ✔ covered |
| 10 | No weakened governance refusal tests | TS-05 (typed governance refusal), TS-11 (typed errors correct) | ✔ covered |
| 11 | No secret leakage into logs, snapshots or failure reports | TS-08 (incl. failing-test failure reports) | ✔ covered |
| 12 | No test fixture that can create persistent production authority | TS-03 (fixture authority attempts), TS-10 (no persistent remnants) | ✔ covered |
| 13 | Test identities have minimum permissions | TS-01 (minimum-permission provisioning) | ✔ covered |
| 14 | Framework fails closed when isolation/provisioning fails | TS-14 (forced failure modes), TS-01 (provisioning failure path) | ✔ covered |
| M1 | D4: Option C — isolated in-process limb for pure functionality | TS-16 (local surfaces unaffected), CLI-SEC-D5 §5.1 NEVER-migrate rule | ✔ covered |
| M2 | D4: Option C — ephemeral governed test principals for authenticated tests | TS-01, TS-02, TS-03, TS-09, TS-10, TS-13, TS-14 | ✔ covered |
| M3 | D4: Option C — real security enforcement for integration tests | TS-15 (real CLI-to-service), TS-12 (CI) | ✔ covered |
| M4 | D4: Option C — anonymous only for contract-authorised public operations | TS-06 (registry-bounded anonymous access) | ✔ covered |
| M5 | D4: fail-closed provisioning | TS-01 (failure path), TS-14 (forced failures) | ✔ covered |
| M6 | D4: no test-mode bypass | TS-07, TS-15 | ✔ covered |
| M7 | WS-S preservation: Layer-A admission (ADR-0157) on every request | TS-04, TS-15 | ✔ covered |
| M8 | WS-S design: D-2 two-mode execution exercised, not bypassed | TS-04 (Mode B without delegation fails), TS-15 (Mode A + Mode B success paths) | ✔ covered |
| M9 | Instrument §5: output/exit-code contracts preserved; intentional changes documented and tested | TS-11, TS-16 | ✔ covered |
| M10 | Instrument §5: no silent elevation of anonymous execution into privilege | TS-16 (no silent elevation), TS-04 | ✔ covered |

**Coverage confirmation:** all fourteen §4 constraints and the seven companion mechanisms have at least one verifying test; TS-01..TS-16 are each referenced from at least one row (no orphan test). TS-01 (M1-adjacent provisioning golden), TS-02 (rows 1, 8, M2), TS-03 (rows 4, 12, M2), TS-04 (rows 9, M7, M8, M10), TS-05 (row 10), TS-06 (M4), TS-07 (rows 5, 6, M6), TS-08 (rows 2, 11), TS-09 (M2), TS-10 (row 12, M2), TS-11 (rows 10, M9), TS-12 (rows 1–3, 7, 8, M3), TS-13 (M2), TS-14 (rows 9, 14, M5), TS-15 (rows 5, M3, M7, M8), TS-16 (M1, M9, M10).

### Destination-phase and owner summary

| Phase | Tests | Owner |
|---|---|---|
| F18-1 | TS-01, TS-02, TS-03, TS-07, TS-08 (core), TS-10 (applied) | WS-S |
| F18-2 | TS-08 (re-verified), TS-09, TS-10 (formalised), TS-13 | WS-S |
| F18-3 | TS-04, TS-05, TS-06, TS-11, TS-14, TS-16 (surface-by-surface) | WS-S / P5-R |
| F18-5 | TS-12, TS-15, TS-16 (consolidated) | F18-X |

## §4. Non-effect statement

This document **specifies only**. It implements no test, creates no test file, rewrites no existing test, changes no test framework, CI configuration or runner, introduces no credential or provisioning code, and performs no product or CLI change. TS-01..TS-16 are future implementation acceptance tests bound only within the commissions of their destination phases (F18-1/F18-2/F18-3/F18-5), each requiring separate Authority release; **GREEN at this assessment requires no TS test to pass**. The F:17 accepted baseline, all protected surfaces and all standing pauses are preserved.

---

## Boundaries preserved

- **No product, CLI or test-framework change made, authorised or performed**; TS-01..TS-16 are specified, not implemented.
- **F18-1 through F18-5: RESERVED** — each requires its own Authority commission; no automatic progression.
- **P5-R blocked pending MSS acceptance** (minimum secure-service contract MSS-01..10).
- **Thirteen standing pauses binding** — none lifted.
- **Fail-closed doctrine preserved** — no bypass exists or may be introduced; test compatibility never weakens production security.
