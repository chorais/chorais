# ECOS-F:18 CLI/CI-1 IMPLEMENTATION CHECKLIST AND TEST MATRIX DIRECTION — RECORDED VERBATIM

**Recorded:** 2026-12-24 · **Executor:** Zed (FM-M7 Fugue-Fast) · **Lane:** ECOS-F history · **Status of record:** ISSUED / BINDING IMPLEMENTATION AND TEST DIRECTION (recorded as received; not amended, not paraphrased)

Companion to `CLI-CI-1-COMMISSION-INSTRUMENT-RECORDED-VERBATIM-01.md` (this directory). Executor receipt determinations and entry-baseline verification are at `AUTHORITY-ECOS-F-18-CLI-CI-SECURITY-FOUNDATION-IMPLEMENTATION-RECEIPT-01.md`.

---

ECOS-F:18 CLI/CI-1 Implementation Checklist and Test Matrix

Programme: ECOS, Ecosystem Expansion
Tranche: ECOS-F:18
Authority: figurativelycthulhu
Executor: Zed (FM-M7 Fugue-Fast)

Parent commission: AUTHORITY-ECOS-F-18-CLI-CI-SECURITY-FOUNDATION-IMPLEMENTATION-01

Status: ISSUED / BINDING IMPLEMENTATION AND TEST DIRECTION

Disposition: EXECUTE UNDER EXISTING CLI/CI-1 AUTHORITY / NO ADDITIONAL IMPLEMENTATION RELEASE REQUIRED / STOP AT MILESTONE RETURN

The checklist below translates the issued commission into executable checkpoints. The test matrix establishes the evidence required for the existing 18 acceptance gates without expanding the implementation scope.

Part I. CLI/CI-1 Implementation Checklist
1. Checklist rules

Zed shall create:

ECOS-F18-CLI1-IMPLEMENTATION-CHECKLIST-01.md

Each item must record:

Status: PASS / FAIL / BLOCKED / NOT APPLICABLE.
Evidence: Exact implementation path, test or commit.
Observed result: What was verified.
Outstanding concern: Any limitation.
Acceptance gate: Applicable CLI1-AC identifier.

Do not mark an item PASS merely because its design exists.

2. CLI/CI-1.0: Entry and security baseline
ID	Required action	Acceptance
CK-01	Verify accepted F18-1 implementation and commits	AC-01
CK-02	Verify CLI-SEC-D1 through D7 baseline	AC-02
CK-03	Reconcile earlier CLI/CI draft without rewriting history	AC-02
CK-04	Inventory current CLI command and configuration entry points	AC-02
CK-05	Identify current CI workflow and credential exposure	AC-03
CK-06	Complete TM-01 through TM-16 threat model	AC-03
CK-07	Identify HIGH/CRITICAL residual risks	AC-04
CK-08	Verify protected surfaces and scratch baseline	AC-17

Checkpoint: No security-sensitive implementation proceeds with an unresolved HIGH/CRITICAL risk affecting that surface.

3. CLI/CI-1.1: Local profile foundation
ID	Required action	Acceptance
CK-09	Establish ~/.lattice as default profile root	AC-05
CK-10	Implement named-profile configuration schema	AC-05
CK-11	Separate profile metadata from secret material	AC-09
CK-12	Enforce restrictive local permissions	AC-09
CK-13	Implement profile creation	AC-06
CK-14	Implement profile deletion without affecting unrelated profiles	AC-06
CK-15	Implement deterministic profile lookup	AC-07
CK-16	Reject malformed or missing profiles	AC-07
CK-17	Prevent path traversal and unsafe profile-home overrides	AC-12
CK-18	Prevent repository or artefact leakage	AC-13

Checkpoint: Local profile storage is isolated, deterministic and fail-closed.

4. CLI/CI-1.2: CLI integration
ID	Required action	Acceptance
CK-19	Implement global --profile selection	AC-07
CK-20	Define safe default-profile behaviour	AC-07
CK-21	Reject missing explicit profiles without fallback	AC-07
CK-22	Preserve established CLI exit-code contracts	AC-16
CK-23	Preserve typed error behaviour	AC-16
CK-24	Prevent implicit privilege elevation	AC-12
CK-25	Prevent secret disclosure in CLI diagnostics	AC-13
CK-26	Verify unaffected commands remain compatible	AC-16

Checkpoint: Profile selection changes identity context, never authority.

5. CLI/CI-1.3: Developer test identities
ID	Required action	Acceptance
CK-27	Generate independent developer test identities	AC-08
CK-28	Use cryptographically secure credential generation	AC-09
CK-29	Bind credentials to explicit test environments	AC-08
CK-30	Enforce minimum permissions	AC-08
CK-31	Support credential expiry	AC-09
CK-32	Support rotation and revocation	AC-09
CK-33	Prevent cross-developer authority access	AC-08
CK-34	Preserve stable profile identity across local runs	AC-08
CK-35	Reject revoked or suspended principals	AC-09

Checkpoint: Developer A's test credentials cannot unlock Developer B's authority.

6. CLI/CI-1.4: CI security and isolation
ID	Required action	Acceptance
CK-36	Provision isolated temporary profile homes	AC-11
CK-37	Create job-specific ephemeral identities	AC-10
CK-38	Enforce least-privilege credentials	AC-10
CK-39	Prevent developer-profile inheritance	AC-11
CK-40	Prevent production endpoint fallback	AC-12
CK-41	Isolate untrusted contributions from privileged secrets	AC-10
CK-42	Prevent credential leakage into logs	AC-13
CK-43	Exclude credentials from caches and artefacts	AC-13
CK-44	Isolate parallel workers	AC-11
CK-45	Revoke or expire credentials after execution	AC-11
CK-46	Clean temporary credential storage	AC-11
CK-47	Fail closed when provisioning fails	AC-12
CK-48	Reconcile CI-SEC-01 through CI-SEC-12	AC-10

Checkpoint: CI cannot become a privileged access path into production.

7. CLI/CI-1.5: Regression and milestone return
ID	Required action	Acceptance
CK-49	Execute PROF-01 through PROF-12	AC-15
CK-50	Reconcile TS-01 through TS-16	AC-14
CK-51	Execute credential disclosure tests	AC-13
CK-52	Execute negative authentication tests	AC-12
CK-53	Execute parallel-isolation tests	AC-11
CK-54	Execute existing CLI regression	AC-16
CK-55	Execute relevant Lattice regression	AC-16
CK-56	Attribute every failure and skip	AC-16
CK-57	Verify protected surfaces and thirteen pauses	AC-17
CK-58	Record exact commits and changed paths	AC-17
CK-59	Preserve pre-existing scratch	AC-17
CK-60	Return GREEN / AMBER / RED	AC-18
CK-61	STOP at Authority review	AC-18

Checklist total: 61 items.

Part II. CLI/CI-1 Acceptance Test Matrix
8. Test execution requirements

For every test, Zed shall record:

Test ID.
Test function or executable command.
Test environment.
Expected behaviour.
Actual result.
PASS / FAIL / BLOCKED / justified deferral.
Evidence location.
Related acceptance gate.

The matrix distinguishes:

Local profile tests.
Developer identity tests.
CI isolation tests.
Security-negative tests.
CLI compatibility tests.
Regression and preservation tests.
9. Profile tests
Test	Expected result	Gates
PROF-01	Profile creation generates unique credential identity	AC-06, AC-09
PROF-02	Profiles remain outside repository	AC-05
PROF-03	Explicit --profile resolves correct identity	AC-07
PROF-04	Missing profile fails closed	AC-07
PROF-05	Expired/revoked credential fails	AC-09
PROF-06	Developer A cannot access Developer B's authority	AC-08
PROF-07	Rotation preserves only authorised overlap	AC-09
PROF-08	Secrets absent from CLI output and logs	AC-13
PROF-09	CI uses temporary profile home	AC-11
PROF-10	CI cleanup removes credentials	AC-11
PROF-11	Profile-home override cannot escape boundary	AC-12
PROF-12	Existing CLI behaviour remains compatible	AC-16

Required: 12/12 dispositioned.

10. CI credential safeguards
Test	Expected result	Gates
CI-T01	Every CI job receives independent credential identity	AC-10
CI-T02	Test credentials have minimum permissions	AC-10
CI-T03	Production endpoints inaccessible	AC-12
CI-T04	No secrets committed to repository	AC-13
CI-T05	Secrets restricted to authorised jobs	AC-10
CI-T06	Credentials expire or revoke after job	AC-11
CI-T07	Logs and artefacts contain no credentials	AC-13
CI-T08	Untrusted PR cannot access privileged credentials	AC-10
CI-T09	Network endpoint restrictions enforced	AC-12
CI-T10	Credential material excluded from caches	AC-13
CI-T11	Parallel workers cannot share authority state	AC-11
CI-T12	Failed provisioning cannot fall back to privileged execution	AC-12

These tests provide executable evidence for CI-SEC-01 through CI-SEC-12.

Where a control is enforced by CI configuration rather than application code, the evidence must include the actual workflow configuration and a negative-path verification.

11. Security-negative tests
Test	Expected result	Gates
NEG-01	Unknown profile rejected	AC-07
NEG-02	Malformed profile rejected	AC-07
NEG-03	Revoked credential rejected	AC-09
NEG-04	Suspended principal rejected	AC-09
NEG-05	Insufficient authority refused	AC-12
NEG-06	Anonymous privileged execution refused	AC-12
NEG-07	Test-only bypass cannot activate in production	AC-12
NEG-08	Cross-developer profile access refused	AC-08
NEG-09	Profile path traversal refused	AC-12
NEG-10	Production endpoint fallback refused	AC-12
NEG-11	Credential disclosure attempts fail safely	AC-13
NEG-12	Failed test setup does not bypass authentication	AC-12

Required: 12/12 dispositioned.

12. CLI compatibility tests
Test	Expected result	Gates
CLI-T01	Existing command works without profile where legitimately public	AC-16
CLI-T02	Protected command requires valid profile	AC-07
CLI-T03	Explicit profile takes precedence over safe default	AC-07
CLI-T04	Invalid profile produces established error convention	AC-16
CLI-T05	Exit codes remain compatible where authorised	AC-16
CLI-T06	No credential appears in help or diagnostics	AC-13
CLI-T07	Profile selection does not alter command semantics	AC-16
CLI-T08	Existing non-security CLI tests remain passing	AC-16
13. Regression and preservation tests
Test	Expected result	Gates
REG-T01	F18-1 identity and credential tests pass	AC-01
REG-T02	WS-B-3 authority contracts unchanged	AC-12
REG-T03	Existing Lattice feature tests remain compatible	AC-16
REG-T04	No new unexplained full-suite failures	AC-16
REG-T05	Protected surfaces unchanged	AC-17
REG-T06	Thirteen standing pauses unchanged	AC-17
REG-T07	No secrets in repository or test artefacts	AC-13
REG-T08	Exact commits, scratch and no-push verified	AC-17
14. TS-01 through TS-16 Crosswalk

The existing TS requirements remain authoritative. The new matrix provides their implementation evidence.

TS	Successor evidence
TS-01	PROF-01, CI-T01, CI-T02
TS-02	PROF-05, CI-T06
TS-03	CI-T03, CI-T09
TS-04	NEG-01, NEG-03
TS-05	NEG-05
TS-06	NEG-06, CLI-T01
TS-07	NEG-07
TS-08	PROF-08, CI-T07
TS-09	CI-T11
TS-10	PROF-09, PROF-10
TS-11	CLI-T04, CLI-T05
TS-12	CI-T01 through CI-T12
TS-13	PROF-07
TS-14	NEG-12, CI-T12
TS-15	DEFERRED: CLI/CI-2 / F18-3
TS-16	CLI-T01 through CLI-T08, REG-T03

TS-15 remains an explicit future acceptance obligation.

It must not be reported as passing during CLI/CI-1.

15. Threat-model verification

The existing TM-01 through TM-16 threat model remains binding.

Zed shall add a verification column identifying which tests demonstrate each mitigation.

At minimum:

Threat group	Required evidence
Credential leakage	PROF-08, CI-T04, CI-T07
Production bypass	NEG-07, NEG-10
Production access	CI-T03, CI-T09
Untrusted contributions	CI-T08
Shared authority	PROF-06, CI-T11
Failed cleanup	CI-T06, PROF-10
Privilege escalation	NEG-05, NEG-08
Secret disclosure	NEG-11, REG-T07
Failed provisioning	NEG-12, CI-T12

A threat is not considered mitigated solely because a proposed control is documented.

16. Acceptance and regression rules
GREEN requires
CLI1-AC-01 through CLI1-AC-18: 18/18 PASS.
CK-01 through CK-61: all dispositioned.
PROF-01 through PROF-12: all dispositioned.
CI-T01 through CI-T12: all dispositioned.
NEG-01 through NEG-12: all dispositioned.
CLI-T01 through CLI-T08: all dispositioned.
REG-T01 through REG-T08: all dispositioned.
TM-01 through TM-16: all assessed and linked to verification evidence.
No unresolved HIGH/CRITICAL risk on implemented surfaces.
No unexplained regression or unauthorised protected-surface change.

The test matrix contains 52 cases:

12 profile tests.
12 CI tests.
12 security-negative tests.
8 CLI compatibility tests.
8 regression/preservation tests.

Existing TS requirements are crosswalked, not duplicated.

Standing regression treatment

The previously attributed TestAbsenceGoldenEstate failure remains carried unless separately remediated under its governing authority.

It must not be waived, deleted or silently counted as passing.

17. Deliverables and recording

Zed shall incorporate the checklist and matrix into the existing CLI1-D1 through D8 deliverables.

Suggested artefacts:

ECOS-F18-CLI1-IMPLEMENTATION-CHECKLIST-01.md
ECOS-F18-CLI1-ACCEPTANCE-TEST-MATRIX-01.md
ECOS-F18-CLI1-THREAT-MITIGATION-CROSSWALK-01.md

Recording direction
Record this direction alongside the issued CLI/CI-1 commission.
Preserve the original commission and CLI-SEC assessment.
Execute the checklist and tests within the existing release.
Record exact results and any justified deferrals.
Use exact per-path staging.
Preserve pre-existing scratch.
Commit locally only.
Perform no remote push.
Return the milestone evidence.
STOP at Authority review.

Final Authority Direction

CLI/CI-1 IMPLEMENTATION CHECKLIST: ISSUED.

52-CASE TEST MATRIX: BINDING.

TS-01 THROUGH TS-16: CROSSWALKED.

TM-01 THROUGH TM-16: VERIFICATION REQUIRED.

CLI/CI-2 / F18-3 SERVICE INTEGRATION: RESERVED.

No additional implementation scope is released beyond the existing CLI/CI-1 commission.

Signed: figurativelycthulhu

Drafting rationale

The checklist converts the broad security commission into 61 executable actions, while the 52-case matrix ensures profile isolation, CI credential handling and negative security behaviour are actually verified.

It preserves the accepted F18-1 foundations and avoids prematurely implementing network service functionality that belongs to F18-3.

---

**End of verbatim checklist-and-matrix direction text.**
