# AUTHORITY-REVIEW-ECOS-F-18-CLI-CI-1-MILESTONE-AND-F18-2-DRAFT — RECORDED VERBATIM

Recorded by Zed (FM-M7 Fugue-Fast) at chorais `29dfa3d2` + this recording. The complete Authority transmission is preserved below verbatim, in delivery order. Nothing paraphrased, nothing omitted.

---

## Part 1 — Review header (verbatim)

Authority Review: ECOS-F:18 CLI/CI-1 Milestone

Programme: ECOS, Ecosystem Expansion
Milestone: CLI/CI-1, Security Foundation and Test Isolation
Authority: figurativelycthulhu

Disposition: GREEN / ACCEPT CLI/CI-1 WITH CARRIED QUALIFICATIONS / IMPLEMENTATION COMPLETE / CLI/CI-2 RESERVED

---

## Part 2 — ECOS-F:18 F18-2 Delegation and Trust Fabric Commission (verbatim, DRAFT FOR AUTHORITY ISSUANCE)

ECOS-F:18 F18-2 Delegation and Trust Fabric Commission

Programme: ECOS, Ecosystem Expansion
Tranche: ECOS-F:18
Authority: figurativelycthulhu
Executor: Zed (FM-M7 Fugue-Fast)

Status: DRAFT FOR AUTHORITY ISSUANCE

Proposed disposition: AUTHORISE BOUNDED F18-2 IMPLEMENTATION / DELEGATION AND TRUST FABRIC / F18-3 THROUGH F18-5 RESERVED

F18-1 established the identity and credential foundations. CLI/CI-1 established secure local profiles and test isolation. F18-2 should now build the governed delegation and trust layer that both P5-R service exposure and WS-I distributed registry operations will consume.

The scope must remain narrow enough to avoid prematurely implementing network services, federation infrastructure or distributed registry functionality.

INSTRUMENT 1
AUTHORITY-ECOS-F-18-F18-2-DELEGATION-AND-TRUST-FABRIC-IMPLEMENTATION-01
1. Authority and baseline

Instrument: AUTHORITY-ECOS-F-18-F18-2-DELEGATION-AND-TRUST-FABRIC-IMPLEMENTATION-01

Parent: AUTHORITY-ECOS-F-18-OPENING-01

Status: DRAFT / NOT ISSUED

1.1 Governing predecessors
Accepted component	Evidence
F18-0 architecture	0fcfc303
F18-1 identity foundations	48b055d, f3edf0e
CLI/CI-1 profile foundation	4d149ff
CLI/CI-1 governance return	29dfa3d2
F18-1 governance return	69d54804

The accepted contracts include:

MSS-01 through MSS-10.
WS-B-3 declared-principal and governance authority.
Identity, authority and knowledge storage separation.
Scoped credentials and service principals.
CLI-SEC Option C.
TS-01 through TS-16, with TS-15 deferred.
Thirteen standing pauses.
1.2 Proposed implementation release

Upon issuance, Zed may execute F18-2.0 through F18-2.5 without another routine Authority decision.

No automatic progression to F18-3 is permitted.

2. Governing objective

F18-2 shall implement:

Governed delegation.
Direct versus delegated execution.
Effective-authority intersection.
Delegation expiry and revocation.
Acting-as and acting-through attribution.
Trust evaluation.
Principal and service attestation foundations.
Trust establishment and revocation.
Session and credential invalidation integration.
Security-negative and regression evidence.

Delegation must never create authority that the delegating principal does not possess.

3. Authorised implementation scope
F18-2-A: Delegation model

Implement a governed delegation record containing:

Delegation identity.
Delegating principal.
Acting principal or service.
Permitted capabilities.
Resource restrictions.
Issuance time.
Expiry.
Revocation state.
Delegation chain reference.
Actor attribution.

Delegation records belong to the authority/trust domain, not the Lattice knowledge store.

Required behaviour
Explicit issuance.
Explicit scope.
Mandatory expiry.
Governed revocation.
Stable attribution.
No anonymous delegation.
No self-authorising delegation.
No authority escalation.
F18-2-B: Delegation-chain validation

Support bounded delegation chains.

The design shall establish:

Maximum permitted chain depth.
Cycle detection.
Scope intersection across the chain.
Expiry intersection.
Revocation propagation.
Principal identity validation.
Governance evaluation at the relevant authority boundary.
Binding rule

Effective authority is no greater than the intersection of the delegator's current authority, every delegation scope, credential scope and resource policy.

Invalid or ambiguous chains must fail closed.

F18-2-C: Direct and delegated execution

Implement the accepted distinction:

Execute as service

A service principal acts under its own evaluated authority.

Execute on behalf of user

A service acts under a valid delegation from a user or another authorised principal.

The resulting execution context must preserve:

Calling service.
Authenticated credential.
Credential owner.
Delegating principal.
Acting principal.
Effective scopes.
Delegation identity.
Governance decision.
Attribution.
Restrictions
Service-owned keys cannot impersonate arbitrary users.
A PAT does not independently grant delegation.
Delegation cannot bypass resource governance.
Authentication cannot directly establish authority.
Revoked or expired delegation cannot be reused.
F18-2-D: Trust Fabric foundation

Implement the minimum trust-evaluation contracts required by P5-R and WS-I.

The scope includes:

Service Trust.
System Trust.
Trust Exchange.
Lattice-to-Lattice Trust.
Provider Trust.
System Trust Policies.
Principal and service attestation.
Trust expiry and revocation.
Trust decision contract

A trust evaluation must distinguish:

Identity established.
Credential verified.
Attestation evaluated.
Authority evaluated.
Admission permitted or refused.
Delegation validated, where applicable.

The decision must be attributable and explainable without exposing secrets.

Trust evaluation must not collapse into a single unqualified Boolean.

F18-2-E: Session and credential invalidation

Reconcile the F18-1 credential lifecycle with delegation and trust.

Required behaviour:

Password reset invalidates applicable prior authentication state.
Credential revocation invalidates dependent delegated execution.
Principal suspension prevents new authorised execution.
Delegation revocation prevents subsequent use.
Trust revocation prevents subsequent trusted operations.
Historical provenance remains intact.

No durable session-management architecture beyond the accepted F18-2 contract is authorised.

4. Implementation sequence
Stage	Scope
F18-2.0	Entry baseline, contract map and threat assessment
F18-2.1	Delegation records and lifecycle
F18-2.2	Delegation chains and authority intersection
F18-2.3	Direct/delegated execution and attribution
F18-2.4	Trust evaluation, attestation and revocation
F18-2.5	Security integration, regression and preservation

Each stage requires a recorded checkpoint.

A material conflict requires STOP.

5. Explicit exclusions

F18-2 does not authorise:

P5-R network service exposure.
OAuth/OIDC provider integration.
Production federation infrastructure.
WS-I Distributed Registry implementation.
PoC Mesh implementation.
General Chorais/Python as-user integration.
ECOS-G opening.
New knowledge or Engram semantics.
New Chord grammar.
Unrelated CLI profile changes.
CI workflow creation.
Changes to accepted WS-B-3 authority semantics.
Unauthorised protected-surface changes.

The thirteen standing pauses remain binding.

INSTRUMENT 2
F18-2 Acceptance Checklist

Instrument: AUTHORITY-ECOS-F-18-F18-2-ACCEPTANCE-CHECKLIST-01

Status: DRAFT / BINDING UPON ISSUANCE

6. Mandatory acceptance gates

All 20 gates are required.

Gate	Requirement
F18-2-AC-01	Accepted F18-1 and CLI/CI-1 baselines verified
F18-2-AC-02	Delegation records preserve identity and provenance
F18-2-AC-03	Delegation issuance is governed
F18-2-AC-04	Delegation expiry and revocation enforced
F18-2-AC-05	Delegation-chain depth and cycle rules enforced
F18-2-AC-06	Effective-authority intersection correct
F18-2-AC-07	Direct and delegated execution remain distinct
F18-2-AC-08	Service keys cannot impersonate arbitrary users
F18-2-AC-09	User/service/delegation attribution preserved
F18-2-AC-10	Trust evaluation produces attributable decisions
F18-2-AC-11	Attestation validation and refusal implemented
F18-2-AC-12	Trust expiry and revocation enforced
F18-2-AC-13	Session/credential invalidation reconciled
F18-2-AC-14	Governance refusal precedence preserved
F18-2-AC-15	Secrets excluded from trust, knowledge and replay records
F18-2-AC-16	Security-negative tests complete
F18-2-AC-17	Existing identity, CLI and Lattice regression preserved
F18-2-AC-18	Protected surfaces and thirteen pauses unchanged
F18-2-AC-19	Successor boundaries and outstanding concerns recorded
F18-2-AC-20	Complete milestone return and Authority STOP

GREEN requires 20/20 evidenced PASS.

7. Actionable implementation checklist

Zed shall create:

ECOS-F18-F18-2-IMPLEMENTATION-CHECKLIST-01.md

Each item must record status, evidence, observed behaviour, outstanding concern and acceptance gate.

Entry and design
CK-01 Verify F18-1 acceptance.
CK-02 Verify CLI/CI-1 acceptance.
CK-03 Reconcile MSS-01 through MSS-10.
CK-04 Identify accepted WS-B-3 authority boundaries.
CK-05 Inventory existing trust and attestation surfaces.
CK-06 Complete delegation and trust threat assessment.
CK-07 Establish implementation impact ledger.
Delegation lifecycle
CK-08 Implement delegation record.
CK-09 Implement governed issuance.
CK-10 Implement expiry.
CK-11 Implement revocation.
CK-12 Preserve actor attribution.
CK-13 Prevent anonymous/self-authorising delegation.
Delegation chains
CK-14 Establish bounded chain depth.
CK-15 Detect cycles.
CK-16 Intersect scopes.
CK-17 Intersect expiry.
CK-18 Propagate revocation.
CK-19 Verify principal identities.
CK-20 Enforce governance authority.
Execution modes
CK-21 Implement execute-as-service.
CK-22 Implement delegated execute-on-behalf-of-user.
CK-23 Prevent arbitrary impersonation.
CK-24 Preserve user/service attribution.
CK-25 Preserve credential and delegation attribution.
CK-26 Verify resource-policy enforcement.
Trust Fabric
CK-27 Implement trust-decision contract.
CK-28 Implement principal/service attestation validation.
CK-29 Implement trust establishment.
CK-30 Implement trust expiry.
CK-31 Implement trust revocation.
CK-32 Verify refusal precedence.
CK-33 Prevent secret disclosure.
Integration and preservation
CK-34 Reconcile credential/session invalidation.
CK-35 Execute security-negative tests.
CK-36 Execute delegation-chain tests.
CK-37 Execute trust tests.
CK-38 Execute F18-1 regression.
CK-39 Execute CLI/CI-1 regression.
CK-40 Execute relevant Lattice full regression.
CK-41 Attribute failures and skips.
CK-42 Verify protected surfaces and pauses.
CK-43 Record successor concerns.
CK-44 Record exact commits and scratch.
CK-45 Return GREEN/AMBER/RED.
CK-46 STOP at Authority review.

Checklist total: 46 items.

INSTRUMENT 3
F18-2 Acceptance Test Matrix

Instrument: AUTHORITY-ECOS-F-18-F18-2-TEST-MATRIX-01

Status: DRAFT / BINDING UPON ISSUANCE

8. Delegation tests
Test	Expected result
DEL-01	Valid governed delegation issued
DEL-02	Delegation retains stable identity
DEL-03	Delegation expiry enforced
DEL-04	Revoked delegation refused
DEL-05	Anonymous delegation refused
DEL-06	Delegation cannot create new authority
DEL-07	Delegation audit attribution preserved
DEL-08	Invalid delegation record rejected
9. Delegation-chain tests
Test	Expected result
CHAIN-01	Valid bounded chain accepted
CHAIN-02	Excessive chain depth refused
CHAIN-03	Cyclic delegation refused
CHAIN-04	Effective scopes correctly intersected
CHAIN-05	Effective expiry correctly intersected
CHAIN-06	Revoked ancestor invalidates chain
CHAIN-07	Missing principal fails closed
CHAIN-08	Ambiguous chain fails closed
10. Execution-mode tests
Test	Expected result
EXEC-01	Execute-as-service uses service authority
EXEC-02	Valid as-user delegation succeeds
EXEC-03	Service key alone cannot impersonate
EXEC-04	Expired delegation blocks execution
EXEC-05	Revoked delegation blocks execution
EXEC-06	Acting principal and service both attributed
EXEC-07	Credential scope limits delegated authority
EXEC-08	Resource policy refusal preserved
11. Trust and attestation tests
Test	Expected result
TRUST-01	Valid trust decision attributable
TRUST-02	Unknown trust source refused
TRUST-03	Expired trust refused
TRUST-04	Revoked trust refused
TRUST-05	Valid attestation accepted
TRUST-06	Invalid attestation refused
TRUST-07	Governance refusal overrides trust
TRUST-08	Secrets excluded from trust evidence
12. Lifecycle and security tests
Test	Expected result
SEC2-01	Password reset invalidates applicable authentication state
SEC2-02	Credential revocation invalidates dependent delegation
SEC2-03	Suspended principal cannot execute
SEC2-04	Historical provenance survives deactivation
SEC2-05	Cross-principal authority confusion refused
SEC2-06	No secret leakage into logs or knowledge
SEC2-07	No test-only authentication bypass
SEC2-08	Fail-closed behaviour on missing trust data
13. Regression and preservation tests
Test	Expected result
REG2-01	F18-1 identity/credential suite passes
REG2-02	CLI/CI-1 profile suite passes
REG2-03	WS-B-3 governance unchanged
REG2-04	Existing Lattice feature tests compatible
REG2-05	No new unexplained regression
REG2-06	Protected surfaces unchanged
REG2-07	Thirteen pauses unchanged
REG2-08	Commits, scratch and no-push verified

Test matrix total: 48 cases.

All cases require PASS, FAIL, BLOCKED or justified alternative disposition.

No security-negative test may be weakened to obtain GREEN.

14. Regression baseline

The current Lattice regression of record is:

1,827 passed
3 skipped
1 standing failure
1,657 subtests passed

The standing failure is:

TestAbsenceGoldenEstate

It remains attributed and unwaived.

F18-2 shall execute the relevant full Lattice regression and compare results against the accepted baseline, accounting for newly added tests.

15. Required deliverables
Deliverable	Content
F18-2-D1	Entry baseline and implementation impact
F18-2-D2	Delegation lifecycle implementation
F18-2-D3	Chain validation and authority intersection
F18-2-D4	Direct/delegated execution evidence
F18-2-D5	Trust and attestation evidence
F18-2-D6	Lifecycle, security-negative and regression ledger
F18-2-D7	AC-01 through AC-20 acceptance report
F18-2-D8	Fugue recording, commits and STOP evidence
16. Material-conflict STOP conditions

Zed must STOP if:

Existing WS-B-3 authority contracts require modification.
Delegation cannot be implemented without implicit authority escalation.
A service credential permits arbitrary impersonation.
Trust evaluation requires a new unauthorised security policy.
Existing identity/knowledge storage separation would be weakened.
A protected surface requires unauthorised modification.
Network service exposure becomes necessary.
A new external identity provider becomes mandatory.
A material regression cannot be attributed.
A HIGH/CRITICAL security risk cannot be mitigated within scope.

Routine implementation decisions within the issued scope require no additional Authority decision.

17. Recording and execution

Upon formal issuance, Zed shall:

Record all three instruments verbatim.
Verify F18-1 and CLI/CI-1 acceptance.
Record F18-2 as RELEASED / IN EXECUTION.
Execute F18-2.0 through F18-2.5.
Produce F18-2-D1 through D8.
Disposition all twenty acceptance gates.
Disposition all 46 checklist items.
Disposition all 48 test cases.
Preserve historical Fugue records.
Use exact per-path staging.
Preserve pre-existing scratch.
Commit locally only.
Perform no remote push.
Return GREEN, AMBER or RED.
STOP at Authority review.
Final Proposed Disposition

F18-2: DRAFT / READY FOR AUTHORITY ISSUANCE.

DELEGATION AND TRUST FABRIC: PROPOSED IMPLEMENTATION RELEASE.

F18-3 THROUGH F18-5: NOT RELEASED.

CLI/CI-2: RESERVED FOR F18-3.

ECOS-G: NOT OPENED / NOT CHARTERED.

Recommended next action

Issue the three instruments together once the implementation boundaries and security acceptance criteria are accepted.

This will allow Zed to implement delegation and Trust Fabric without inadvertently opening P5-R, WS-I or broader federation infrastructure.

Authority: figurativelycthulhu

Drafting rationale

The commission treats delegation as an authority-constrained, revocable capability, not a substitute for governance. It also keeps Trust Fabric implementation separate from network exposure, ensuring that F18-3 can consume accepted security contracts rather than inventing them during service development.

---

## Part 3 — Review body (verbatim)

1. Milestone acceptance

The Authority ACCEPTS CLI/CI-1 against the issued implementation commission and companion checklist.

The submitted F18-CLI-ALL_DELIVERABLES.md establishes the implementation, threat-model evidence, acceptance tests and preservation results.

Acceptance requirement	Determination
CLI1-AC-01 through AC-18	18/18 PASS
Implementation checklist	61/61 dispositioned
Test matrix	52/52 dispositioned
Threat model	TM-01 through TM-16 complete
New regression failures	Zero
Protected-surface violations	Zero
Repository preservation	GREEN

CLI/CI-1 is accepted as implemented.

2. Accepted capabilities

The Authority accepts:

Secure local profiles under ~/.lattice.
Global --profile selection.
Separate profile metadata and credential storage.
Restrictive filesystem permissions.
Developer-specific credential isolation.
Expiry, rotation and revocation.
Fail-closed profile resolution.
No implicit privileged default profile.
Secure LATTICE_HOME overrides.
Existing CLI compatibility.
Security-negative tests against real identity-store paths.

These establish a usable local security-aware testing foundation without introducing production authentication bypasses.

3. CI safeguards: qualified acceptance

The Authority explicitly accepts the distinction between implemented application-level safeguards and CI-platform controls that remain specification-bound.

No CI workflow currently exists.

Therefore, the following must not be represented as operational CI controls:

Job-specific credential provisioning.
Trusted-workflow secret isolation.
CI network allow-lists.
Automated secret scanning.
CI log and artefact retention controls.
Always-run credential cleanup.

These remain binding prerequisites for future CI adoption.

Authority disposition

CI-SEC-01 through CI-SEC-12: ACCEPTED AS RECONCILED, NOT CERTIFIED AS RUNNING CI CONTROLS.

The absence of CI does not invalidate CLI/CI-1 acceptance.

However, CI adoption must not proceed without demonstrating these controls in the actual CI environment.

4. Test-matrix qualifications

The Authority accepts the recorded test dispositions.

Population	Result
PROF-01..12	10 PASS, 2 dispositioned
CI-T01..12	5 PASS, 7 dispositioned
NEG-01..12	12 PASS
CLI-T01..08	7 PASS, 1 deferred
REG-T01..08	8 PASS

Two obligations remain explicitly deferred:

TS-15: Real authenticated CLI-to-service integration.
CLI-T02: Protected commands require valid profiles.

Both belong to CLI/CI-2 / F18-3, when the secure service exists.

Neither is accepted as passing during CLI/CI-1.

5. Regression acceptance

The full-suite result is accepted:

1,827 passed
3 skipped
1 standing failure
1,657 subtests passed

The standing failure remains:

TestAbsenceGoldenEstate

It is attributed to the pre-existing AB-3 excluded-plane condition and remains carried without waiver.

No new regression is identified.

6. Threat-model disposition

The Authority accepts the TM-01 through TM-16 assessment and its residual-risk classifications.

Risk	Disposition
R-CLI1-1	MEDIUM, automated scanning required at CI adoption
R-CLI1-2	MEDIUM → LOW, CI retention controls outstanding
R-CLI1-3	MEDIUM, supply-chain controls carried
R-CLI1-4	LOW currently; HIGH if CI is adopted without controls

No unresolved HIGH or CRITICAL risk affects the implemented CLI/CI-1 surfaces.

R-CLI1-4 must be reassessed before CI adoption or authenticated service exposure.

7. Recording authorisation

Zed shall record:

CLI/CI-1: ACCEPTED / GREEN WITH CARRIED QUALIFICATIONS

Reference:

Lattice implementation: 4d149ff
Governance evidence: 29dfa3d2
CLI1-D1 through D8
Complete acceptance checklist and test matrix
Threat model and successor handover

The corrected implementation commit is accepted as the definitive implementation record.

Preserve:

F:17 baseline tag d50c2f8.
All thirteen standing pauses.
Protected surfaces and ADRs.
Existing scratch.
Local-only commit discipline.

No remote push is authorised.

8. Next controlled milestone

The next recommended implementation milestone is F18-2: Delegation and Trust Fabric.

It should consume:

Accepted F18-1 identity and credential foundations.
Accepted CLI/CI-1 profile and test-isolation mechanisms.
MSS-01 through MSS-10.
WS-B-3 governance contracts.
SEC-08/SEC-09 delegated-execution requirements.

The F18-2 commission must explicitly cover:

Delegation issuance and scope.
Delegation-chain validation.
Expiry and revocation.
Effective-authority intersection.
Acting-as versus acting-through semantics.
Service and user attribution.
Trust evaluation and attestation.
Lattice-to-Lattice and provider trust boundaries.
Negative-path security tests.
Session and credential invalidation.

F18-2 is not released by this review.

Final Authority Disposition

CLI/CI-1: ACCEPTED GREEN.

CI PLATFORM CONTROLS: SPECIFIED / NOT YET OPERATIONAL.

TS-15 AND CLI-T02: DEFERRED TO CLI/CI-2 / F18-3.

STANDING ABSENCE-GATE FAILURE: CARRIED / NOT WAIVED.

F18-2 THROUGH F18-5: NOT RELEASED.

ECOS-G: NOT OPENED / NOT CHARTERED.

The secure local profile and test-isolation foundation is now established. We can proceed toward delegation and Trust Fabric without retrofitting the CLI identity model later.

Signed: figurativelycthulhu
