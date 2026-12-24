# AUTHORITY-ECOS-F-18-CLI-CI-SECURITY-FOUNDATION-IMPLEMENTATION-01 — COMMISSION RECORDED VERBATIM

**Recorded:** 2026-12-24 · **Executor:** Zed (FM-M7 Fugue-Fast) · **Lane:** ECOS-F history · **Status of record:** ISSUED / OPERATIVE (recorded as received; not amended, not paraphrased)

The complete issued commission text is preserved verbatim below. The companion checklist-and-test-matrix direction is recorded verbatim separately at `CLI-CI-1-CHECKLIST-AND-TEST-MATRIX-DIRECTION-RECORDED-VERBATIM-01.md` (this directory). Executor receipt determinations and entry-baseline verification are at `AUTHORITY-ECOS-F-18-CLI-CI-SECURITY-FOUNDATION-IMPLEMENTATION-RECEIPT-01.md`.

---

AUTHORITY COMMISSION
ECOS-F:18 CLI/CI Security Foundation and Test-Isolation Realisation

Instrument: AUTHORITY-ECOS-F-18-CLI-CI-SECURITY-FOUNDATION-IMPLEMENTATION-01
Programme: ECOS, Ecosystem Expansion
Tranche: ECOS-F:18
Authority: figurativelycthulhu
Executor: Zed (FM-M7 Fugue-Fast)

Status: ISSUED / OPERATIVE

Disposition: AUTHORISE CLI/CI-1 IMPLEMENTATION / CLI/CI-2 RESERVED / NO FURTHER ROUTINE AUTHORITY RELEASE REQUIRED / STOP AT MILESTONE RETURN

Signed: figurativelycthulhu

1. Authority determination

The Authority hereby issues the bounded CLI/CI successor implementation commission.

The purpose is to establish a secure, reusable testing and credential-management foundation before F18-2 delegation and F18-3 service exposure.

This commission is operative upon receipt.

Zed may proceed directly from entry verification through CLI/CI-1 implementation without another routine Authority decision.

1.1 Governing predecessor evidence
Record	Status
F18-0 architecture	ACCEPTED GREEN
F18-1 identity and credential foundations	ACCEPTED GREEN
CLI-SEC assessment	ACCEPTED GREEN
CLI-SEC Option C	RATIFIED
MSS-01 through MSS-10	ACCEPTED design baseline
TS-01 through TS-16	Binding future testing requirements

Relevant F18-1 implementation commits:

Lattice identity foundations: 48b055d
R-1 LAN-IP egress correction: f3edf0e
Governance recording: 69d54804
1.2 Supersession and deduplication

The previously completed:

AUTHORITY-ECOS-F-18-CLI-SECURITY-AND-TEST-ISOLATION-ASSESSMENT-01

remains accepted historical evidence.

Its CLI-SEC-D1 through D7 deliverables are authoritative inputs to this commission.

The earlier reserved draft:

AUTHORITY-ECOS-F-18-CLI-CI-CREDENTIAL-AND-TEST-ISOLATION-ASSESSMENT-01

is superseded as a proposed commissioning approach, not erased or retroactively executed.

This instrument does not repeat the completed CLI inventory or Option C comparison.

It authorises implementation of the accepted security-aware testing foundation.

2. CLI/CI-1 implementation scope
2.1 Local profile architecture

Establish ~/.lattice as the standard user-local Lattice configuration root.

The implementation shall support:

Named profiles.
Explicit credential references.
Separate developer and test identities.
Profile creation and deletion.
Profile selection.
Credential expiry and revocation.
Secure local storage.
Deterministic configuration resolution.

Illustrative structure
~/.lattice/
  config.yaml
  profiles/
    default.yaml
    developer-test.yaml
  credentials/
    developer-test/


The exact schema is an implementation decision within the accepted security boundaries.

Binding requirements
Profiles must reside outside the repository by default.
Profile names do not confer authority.
Secrets must not be embedded in ordinary profile configuration.
Credential material must use approved local secret storage.
Local credential files, where unavoidable, must use restrictive permissions.
A profile must not silently resolve to another developer's identity.
Missing, invalid or revoked profiles must fail closed.
Profile storage must not enter logs, snapshots or build artefacts.
2.2 CLI profile selection

Introduce a consistent:

lattice --profile <name> <command>

interface, or an equivalent global CLI option compatible with the existing command structure.

Required behaviour:

Explicit named-profile selection.
Deterministic resolution.
No silent fallback to another profile.
Safe handling of missing or malformed profiles.
Clear expired/revoked credential refusal.
No implicit privilege elevation.
Existing CLI exit-code conventions preserved where compatible.

The default-profile policy must be explicit.

Security-sensitive commands must not silently select a privileged default.

2.3 Developer-specific test identities

Each developer shall be able to create a local test profile backed by independently generated credentials.

Required properties:

Cryptographically secure credential generation.
Unique identity per developer.
No shared static test secret.
Scoped permissions.
Explicit test-environment binding.
Stable profile identity across local runs.
Credential expiry and rotation.
Revocation.
No production authority by default.

A reusable local profile is permitted. A reusable privileged credential shared between developers is not.

2.4 CI job identity and isolation

CI shall use an isolated temporary profile home.

Requirements:

Per-job identity.
Short-lived credentials.
Minimum permissions.
No developer-profile inheritance.
No production credentials.
No production endpoint fallback.
Credential cleanup.
Secret redaction.
Isolated test storage.
Fail-closed provisioning.

CI must not depend on a developer's ~/.lattice directory.

Where possible, prefer workload identity federation or short-lived credentials over static CI secrets.

3. Mandatory CI credential safeguards

The following twelve safeguards are binding.

ID	Requirement
CI-SEC-01	Ephemeral, job-specific credentials
CI-SEC-02	Least-privilege test principals
CI-SEC-03	Test/production environment separation
CI-SEC-04	No committed secrets
CI-SEC-05	Restricted secret exposure
CI-SEC-06	Credential cleanup and expiry
CI-SEC-07	Log and artefact protection
CI-SEC-08	Untrusted contribution isolation
CI-SEC-09	Network endpoint restrictions
CI-SEC-10	Cache and artefact isolation
CI-SEC-11	Parallel-worker credential separation
CI-SEC-12	Fail-closed identity provisioning

Zed shall implement controls appropriate to the existing CI environment.

If a control requires an unavailable external identity service, credential issuer or CI-platform permission, record the dependency and STOP rather than introducing a hard-coded secret or bypass.

4. Test-isolation threat model

The accepted threat-model requirements TM-01 through TM-16 are binding.

Zed shall complete the threat model before implementing security-sensitive test infrastructure.

The model must address:

Credential leakage.
Production test-bypass activation.
Production endpoint access.
Untrusted pull-request execution.
Shared-principal privilege escalation.
Parallel-test contamination.
Log and artefact leakage.
Failed cleanup.
Persistent authority mutation.
Production configuration fallback.
Credential rotation.
CI workflow compromise.
Arbitrary user impersonation.
Secrets entering knowledge storage.
Stale test identities.
Bypassed governance-negative tests.

Each threat requires a mitigation, residual-risk classification and verification test.

Unresolved HIGH or CRITICAL residual risks require Authority adjudication before affected implementation proceeds.

5. Implementation sequence
Stage	Scope
CLI/CI-1.0	Entry baseline, accepted CLI-SEC evidence and threat-model reconciliation
CLI/CI-1.1	Local profile storage and resolution
CLI/CI-1.2	CLI --profile integration
CLI/CI-1.3	Developer-specific test identities
CLI/CI-1.4	CI ephemeral profiles, isolation and cleanup
CLI/CI-1.5	Security-negative tests, regression and preservation

Zed may execute all six stages under this issued commission.

No additional routine Authority release is required.

6. CLI/CI-1 acceptance gates

All 18 gates are mandatory.

Gate	Requirement
CLI1-AC-01	F18-1 and CLI-SEC accepted baselines verified
CLI1-AC-02	Prior CLI-SEC deliverables reused without duplication
CLI1-AC-03	Threat model TM-01..16 completed
CLI1-AC-04	No unresolved HIGH/CRITICAL risk on implemented surfaces
CLI1-AC-05	~/.lattice profile architecture implemented securely
CLI1-AC-06	Named-profile creation, selection and deletion work
CLI1-AC-07	--profile resolution deterministic and fail-closed
CLI1-AC-08	Developer test identities isolated
CLI1-AC-09	Credential storage, expiry, rotation and revocation enforced
CLI1-AC-10	CI-SEC-01..12 implemented or explicitly dispositioned
CLI1-AC-11	CI temporary profiles and cleanup verified
CLI1-AC-12	No production authentication bypass or privileged fallback
CLI1-AC-13	Secret/log/artefact disclosure tests pass
CLI1-AC-14	TS-01..16 crosswalk complete
CLI1-AC-15	PROF-01..12 tests dispositioned
CLI1-AC-16	Existing CLI and Lattice regression reconciled
CLI1-AC-17	Protected surfaces, pauses and repository integrity preserved
CLI1-AC-18	Milestone return and Authority STOP evidenced

Acceptance rule

GREEN requires 18/18 PASS, with no unexplained regression, security bypass or unauthorised protected-surface change.

An explicitly deferred future service-integration test may be dispositioned without claiming it passed.

7. TS-01 through TS-16 successor mapping

The accepted CLI-SEC test requirements map as follows.

Test	Requirement	CLI/CI-1 treatment
TS-01	Ephemeral minimum-permission test principal	Implement and test
TS-02	Credential expiry/revocation	Reuse F18-1, verify profile integration
TS-03	No production-resource access	Implement isolation tests
TS-04	Missing authentication fails closed	Reuse F18-1, test CLI projection
TS-05	Insufficient permissions refused	Reuse governance tests, verify CLI behaviour
TS-06	Anonymous only where authorised	Verify no unauthorised anonymous fallback
TS-07	Test-only configuration unavailable in production	Implement negative tests
TS-08	No secrets in logs/snapshots	Implement disclosure tests
TS-09	Parallel tests isolate authority state	Implement parallel-isolation tests
TS-10	Test storage isolation and cleanup	Implement
TS-11	CLI exit codes and typed errors	Regression verification
TS-12	CI without long-lived privileged credentials	Implement now
TS-13	Rotation isolation	Reuse F18-1, verify profile isolation
TS-14	Failed setup cannot fall back to privileged anonymous execution	Implement negative tests
TS-15	Real authenticated CLI-to-service integration	DEFER to CLI/CI-2 / F18-3
TS-16	Existing CLI behaviour compatible	Regression verification

TS-15 is not considered passing merely because its destination is recorded.

8. PROF-01 through PROF-12 acceptance tests
Test	Requirement
PROF-01	Profile creation produces unique credential identity
PROF-02	Profile files reside outside repository
PROF-03	Explicit --profile selection works
PROF-04	Missing profile fails closed
PROF-05	Expired/revoked profile credential fails
PROF-06	Developer A cannot access Developer B's authority
PROF-07	Rotation preserves only authorised access
PROF-08	Secrets absent from CLI output/logs
PROF-09	CI uses isolated temporary profile home
PROF-10	CI cleanup removes temporary credentials
PROF-11	Profile-home override cannot escape allowed boundary
PROF-12	Existing CLI behaviour remains compatible

All twelve cases require evidence.

9. Deliverables
Deliverable	Required content
CLI1-D1	Entry baseline and accepted CLI-SEC crosswalk
CLI1-D2	TM-01..16 threat model and residual-risk register
CLI1-D3	Profile architecture and credential-storage implementation
CLI1-D4	CLI integration and developer test-identity evidence
CLI1-D5	CI safeguards, provisioning and cleanup evidence
CLI1-D6	TS/PROF security-test matrix and regression
CLI1-D7	AC-01..18 acceptance and CLI/CI-2 handover
CLI1-D8	Fugue recording, commits, scratch preservation and STOP
10. Material-conflict STOP conditions

Zed must STOP if:

Existing CLI contracts require unauthorised breaking changes.
A protected surface requires modification without authority.
Production authentication would need weakening.
Profile isolation cannot prevent cross-developer authority access.
CI requires reusable privileged credentials.
An unresolved HIGH/CRITICAL risk affects implementation.
An external identity or credential issuer is required but unavailable.
Test isolation requires access to production resources.
A material regression cannot be attributed.
The implementation requires F18-2 or F18-3 functionality.

Routine implementation choices within scope require no additional Authority decision.

11. Recording and execution

Zed shall:

Record this issued commission verbatim.
Verify the entry baseline.
Reconcile the completed CLI-SEC assessment and reserved successor draft.
Record CLI/CI-1 as RELEASED / IN EXECUTION.
Execute CLI/CI-1.0 through CLI/CI-1.5.
Produce CLI1-D1 through D8.
Disposition all 18 acceptance gates.
Disposition TS-01 through TS-16.
Disposition PROF-01 through PROF-12.
Preserve historical records and standing pauses.
Use exact per-path Git staging.
Preserve pre-existing scratch.
Commit locally only.
Perform no remote push.
Return GREEN, AMBER or RED.
STOP at Authority review.

Final Authority Disposition

CLI/CI SUCCESSOR: ISSUED / OPERATIVE.

CLI/CI-1: IMPLEMENTATION AUTHORISED.

CLI/CI-2: RESERVED FOR F18-3.

F18-2 THROUGH F18-5: NOT RELEASED.

ECOS-G: NOT OPENED / NOT CHARTERED.

Zed may begin CLI/CI-1 implementation immediately after successful entry verification.

Signed: figurativelycthulhu

Commissioning rationale

The commission deliberately implements secure local and CI testing foundations before delegation and network service exposure.

It reuses the completed CLI-SEC assessment rather than repeating it, establishes developer-specific profiles and ephemeral CI identities, and preserves TS-15 for the later real-service integration milestone.

This should minimise F18-2/F18-3 retrofitting while keeping security boundaries explicit and independently testable.

---

**End of verbatim commission text.**
