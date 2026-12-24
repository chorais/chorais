# INSTRUMENT RECORDED VERBATIM — 01

- **Instrument:** AUTHORITY-ECOS-F-18-CLI-SECURITY-AND-TEST-ISOLATION-ASSESSMENT-01
- **Parent:** AUTHORITY-ECOS-F-18-OPENING-01 — **Status:** ISSUED / BINDING F18-0 SUPPLEMENT
- **Recorded as delivered by the Authority** (figurativelycthulhu), 2026-12-24, as a sixth binding supplement to the consolidated opening package.
- **Receipt determination:** VERBATIM COPY / NO EDITORIAL CHANGE / NO PARAPHRASE.

---

AUTHORITY COMMISSION
ECOS-F:18 CLI Security Compatibility and Test-Isolation Assessment

Instrument: AUTHORITY-ECOS-F-18-CLI-SECURITY-AND-TEST-ISOLATION-ASSESSMENT-01

Parent: AUTHORITY-ECOS-F-18-OPENING-01
Programme: ECOS, Ecosystem Expansion
Tranche: ECOS-F:18
Authority: figurativelycthulhu
Executor: Zed (FM-M7 Fugue-Fast)

Status: ISSUED / BINDING F18-0 SUPPLEMENT

Disposition: AUTHORISE CLI AND TEST-SECURITY ASSESSMENT / REQUIRE SECURE TESTING DESIGN / NO PRODUCT IMPLEMENTATION RELEASE

1. Authority determination

The Authority recognises that implementing WS-S authentication, authorisation and Trust Fabric may change the behaviour of existing Lattice CLI surfaces.

Those changes may affect tests that currently execute without authenticated principals.

The Authority therefore requires a secure and consistent testing architecture.

Test compatibility must not be achieved by weakening production security.

The assessment shall determine how existing CLI tests can continue to operate while exercising the same security contracts that production uses.

2. Assessment scope

Zed shall inspect:

Existing Lattice CLI commands and their entry points.
Current CLI authentication and authorisation assumptions.
Tests that depend on unauthenticated execution.
Existing test identities, fixtures and credentials.
Test data storage and isolation.
Test runner configuration.
CI execution behaviour.
Potential test-only security bypasses.
Existing negative-path security tests.
Protected CLI and test contracts.

Classify each affected test as:

Requires authenticated execution.
Requires explicit anonymous/public access.
Requires isolated in-process execution.
Requires a test service principal.
Requires a separate security-negative test.
Unaffected.

Do not classify a test as safely anonymous merely because it currently runs without authentication.

3. Required design alternatives

Zed shall compare three approaches.

Option A: Governed test service account

Use a dedicated test principal with:

Explicit identity.
Minimal permissions.
Ephemeral or securely provisioned credentials.
Scoped authority.
Test-specific storage.
Deterministic setup and teardown.
Credential expiry and revocation.
No access to production data.

A reusable test identity definition is acceptable.

A reusable static secret is not.

Option B: Isolated non-network test environment

Use a consistent isolated test environment where:

No production credentials exist.
No production service endpoints are reachable.
Test data is ephemeral.
Authentication contracts can be exercised through deterministic test identities.
Anonymous operations are permitted only where the accepted contract explicitly allows them.
Test-only facilities cannot be enabled in production.

Isolation must not mean bypassing authority evaluation.

Option C: Hybrid

Use:

Isolated in-process tests for pure knowledge and algorithmic functionality.
Ephemeral test principals for authenticated CLI and service tests.
Real security enforcement for integration tests.
Explicit anonymous-access tests only for authorised public operations.

Option C is the preferred design direction, subject to evidence.

4. Mandatory security constraints

The resulting testing architecture must ensure:

No hard-coded reusable credentials.
No committed plaintext secrets.
No production identity-provider dependencies.
No production data access.
No test-mode authentication bypass in production.
No global environment variable that disables authorisation.
No shared privileged test account.
No uncontrolled test credential lifetime.
No silent fallback from authenticated to anonymous execution.
No weakened governance refusal tests.
No secret leakage into logs, snapshots or failure reports.
No test fixture that can create persistent production authority.

Test identities must have the minimum permissions necessary.

The test framework must fail closed when isolation or identity provisioning fails.

5. CLI compatibility requirements

The design must establish how existing CLI commands will behave under WS-S.

For each command, specify:

Whether authentication is required.
Which principal is acting.
Which authority is evaluated.
Whether anonymous access is permitted.
How credentials are supplied.
How failures are reported.
Whether the command can run offline.
How test execution supplies identity.
How existing tests must change.
Whether compatibility can be preserved without bypassing security.

The CLI must not silently elevate anonymous execution into a privileged operation.

Existing output and exit-code contracts should be preserved where possible.

Where security requires an intentional behavioural change, the change must be explicitly documented and tested.

6. Acceptance criteria
Gate	Requirement
CLI-SEC-AC-01	Complete CLI command and authentication-assumption inventory
CLI-SEC-AC-02	Existing tests classified by security requirements
CLI-SEC-AC-03	Test service-principal option evaluated
CLI-SEC-AC-04	Isolated test-environment option evaluated
CLI-SEC-AC-05	Hybrid approach evaluated and recommendation justified
CLI-SEC-AC-06	No production security bypass introduced
CLI-SEC-AC-07	Credential generation, expiry, rotation and cleanup specified
CLI-SEC-AC-08	CI and local test execution compatibility established
CLI-SEC-AC-09	Negative security tests and refusal behaviour specified
CLI-SEC-AC-10	Protected CLI, governance and test contracts preserved
CLI-SEC-AC-11	Bounded implementation and migration proposal produced
CLI-SEC-AC-12	Evidence, recording and Authority STOP completed

GREEN requires all twelve gates to PASS.

A test migration requirement may remain open if its scope and implementation destination are explicitly established.

7. Required test-security matrix

Zed shall specify future tests covering:

Test	Requirement
TS-01	Ephemeral test principal created with minimum permissions
TS-02	Test credential expires or is revoked after execution
TS-03	Test principal cannot access production resources
TS-04	Missing authentication fails closed
TS-05	Insufficient permissions produce governance refusal
TS-06	Anonymous execution works only for authorised public operations
TS-07	Test-only configuration cannot activate in production
TS-08	No secrets appear in test logs or snapshots
TS-09	Parallel tests cannot share or corrupt authority state
TS-10	Test storage is isolated and cleaned up
TS-11	CLI exit codes and typed errors remain correct
TS-12	CI runs without long-lived privileged credentials
TS-13	Credential rotation does not invalidate unrelated test identities
TS-14	Failed test setup cannot fall back to unauthenticated privileged execution
TS-15	Real CLI-to-service integration enforces authentication and authorisation
TS-16	Existing non-security CLI behaviour remains regression-compatible

These are proposed future implementation tests, not tests that must pass during this assessment.

8. Deliverables
Deliverable	Required content
CLI-SEC-D1	CLI command and test-estate inventory
CLI-SEC-D2	Authentication-assumption and exposure-risk matrix
CLI-SEC-D3	Option A/B/C comparison
CLI-SEC-D4	Recommended test identity, isolation and CI architecture
CLI-SEC-D5	CLI compatibility and test-migration plan
CLI-SEC-D6	TS-01 through TS-16 acceptance-test specification
CLI-SEC-D7	Preservation, recording and Authority decision register

9. Execution and recording

Zed shall:

Verify the F:18 opening and F18-0 design authority.
Record this issued commission verbatim.
Inspect Lattice CLI and test infrastructure.
Produce CLI-SEC-D1 through D7.
Disposition CLI-SEC-AC-01 through AC-12.
Preserve the accepted F:17 baseline.
Make no product, CLI or test-framework changes.
Preserve all protected surfaces and standing pauses.
Use exact per-path Git staging.
Preserve pre-existing scratch.
Commit locally only.
Perform no remote push.
Return GREEN, AMBER or RED.
STOP at Authority review.

10. Explicit non-effects

This commission does not:

Implement authentication.
Change existing CLI commands.
Rewrite tests.
Create persistent service accounts.
Introduce production credential storage.
Open ECOS-G.
Release F18-1 through F18-5.
Modify security policy.
Alter Lattice knowledge storage.
Change protected surfaces.
Lift standing pauses.

Final Authority Disposition

CLI SECURITY AND TEST-ISOLATION ASSESSMENT: ISSUED.

F18-0 DESIGN SCOPE: SUPPLEMENTED.

PRODUCTION SECURITY BYPASS: PROHIBITED.

TEST-SERVICE-PRINCIPAL AND ISOLATION OPTIONS: REQUIRED FOR ASSESSMENT.

IMPLEMENTATION: NOT RELEASED.

The intended outcome is a testing architecture that remains usable as Lattice gains authentication and authorisation, without becoming a privileged backdoor into the production system.

Signed: figurativelycthulhu

---

*End of Instrument 6 verbatim recording.*
