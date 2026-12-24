# DRAFT AUTHORITY-ECOS-F-18-F18-5-INTEGRATED-ACCEPTANCE-IMPLEMENTATION-COMMISSION-AND-ACCEPTANCE-RESERVED-01

Programme: ECOS, Ecosystem Expansion
Tranche: ECOS-F:18
Milestone: F18-5, Integrated Security, Trust, Registry and Mesh Acceptance
Authority: figurativelycthulhu
Executor: Zed (FM-M7 Fugue-Fast)

Status: DRAFT / READY FOR AUTHORITY ISSUANCE / NOT RELEASED / RECORDED VERBATIM AWAITING ISSUANCE

Recording note (executor, Zed): This file records the complete F18-5 package verbatim as transmitted by the Authority. It is a DRAFT and does NOT authorise implementation. Issuance is a separate signed Authority act binding the recorded texts, consistent with F18-1/F18-2/F18-3 precedent. No self-issuance has occurred or will occur. The security-risk register `.fugue/future/risks/LATTICE-F-18-SECURITY.md` is NOT created by this recording; ADDENDUM 01 binds upon issuance only.

Combined draft population upon issuance: 38 acceptance gates · 74 checklist items · 84 test cases · TM5-01..TM5-20 · 12 deliverables · 7 implementation stages · 12 binding integration invariants.

---

ECOS-F:18 F18-5 Integrated Acceptance Commission

Programme: ECOS, Ecosystem Expansion
Tranche: ECOS-F:18
Milestone: F18-5, Integrated Security, Trust, Registry and Mesh Acceptance
Authority: figurativelycthulhu
Executor: Zed (FM-M7 Fugue-Fast)

Status: DRAFT / READY FOR AUTHORITY ISSUANCE

Proposed disposition: AUTHORISE BOUNDED F18-5 INTEGRATED ACCEPTANCE / EXECUTABLE END-TO-END VERIFICATION / CORRECTIVE WORK STRICTLY LIMITED / STOP AT FINAL AUTHORITY REVIEW

F18-0 through F18-4 have established the architectural, identity, delegation, service and distributed-system foundations. F18-5 must now determine whether those accepted components operate together without introducing authority escalation, provenance loss, revocation bypass or unsafe distributed behaviour.

This is primarily an integration and acceptance milestone, not another feature-development tranche.

The commission deliberately distinguishes three outcomes:

Integrated correctness: The implemented components satisfy their accepted contracts when composed.
Security and governance integrity: No interaction creates authority, bypasses refusal or compromises attribution.
Readiness classification: The completed foundation is accurately classified without claiming production federation or external-network readiness.

F18-5 GREEN would establish integrated acceptance of the commissioned ecosystem foundation. It would not automatically close ECOS-F:18, release ECOS-G or authorise production deployment.

INSTRUMENT 1
AUTHORITY-ECOS-F-18-F18-5-INTEGRATED-ACCEPTANCE-IMPLEMENTATION-COMMISSION-01
1. Authority and governing baseline
1.1 Accepted predecessors
Component	Implementation of record	Status
F18-0 Architecture	0fcfc303	ACCEPTED GREEN
F18-1 Identity Foundation	48b055d, f3edf0e	ACCEPTED GREEN
CLI/CI-1 Security Foundation	4d149ff	ACCEPTED GREEN
F18-2 Delegation and Trust Fabric	e6ed43b	ACCEPTED GREEN
F18-2 Password Correction	dd87774	ACCEPTED GREEN
F18-3 Secure Service Foundation	5ebd1e5	ACCEPTED GREEN
CLI/CI-2	Included in F18-3	ACCEPTED
F18-4 Distributed Registry and PoC Mesh	f6c1663	ACCEPTED GREEN

The F18-4 implementation is the product baseline for F18-5.

1.2 Binding contracts

The following remain binding:

MSS-01 through MSS-10.
WS-B-3 governance authority.
F18-1 identity and credential lifecycle.
F18-2 delegation and Trust Fabric.
F18-3 authenticated service admission.
CLI/CI-1 and CLI/CI-2 security contracts.
F18-4 distributed registry and PoC Mesh.
ADR-0151 through ADR-0159.
Identity, authority and knowledge storage separation.
Existing ET-1/ET-2 refusal conventions.
Thirteen standing pauses.
All protected ADRs, pins and preservation surfaces.

No accepted predecessor contract may be silently modified to obtain integrated acceptance.

2. Proposed implementation release

Upon formal issuance, Zed may execute F18-5.0 through F18-5.6.

Routine progression between stages shall not require further Authority approval.

No intermediate commission-readiness approval is required once this instrument is issued.

However, this draft does not itself authorise implementation.

Permitted work

F18-5 may:

Add integration tests.
Add security-negative tests.
Add deterministic failure-injection fixtures.
Add integration harnesses.
Add evidence and diagnostic tooling.
Correct defects confined to newly introduced F18-5 test infrastructure.
Produce integration and readiness reports.
Reconcile existing risk and provenance evidence.
Product correction restriction

Changes to accepted F18-1 through F18-4 product implementations are not automatically authorised.

If an integrated test exposes a material predecessor defect, Zed must:

Reproduce it.
Attribute it to the responsible contract.
Assess its security impact.
Identify the minimum corrective scope.
Return a material-conflict STOP.

A separate bounded corrective instrument is required before modifying the accepted product surface.

3. Governing objective

F18-5 shall demonstrate the complete execution chain:

Identity → Credential → Authentication → Trust → Delegation → Effective Authority → Governance → Service Execution → Registry/Mesh Interaction → Attribution → Audit/Provenance

The chain must be exercised through actual implemented boundaries wherever technically applicable.

Governing invariants

INV-01: Authentication does not create authority.

INV-02: Trust does not create authority.

INV-03: Delegation cannot create or expand authority.

INV-04: Registry discovery does not create authority.

INV-05: Mesh membership does not create authority.

INV-06: Remote assertions cannot override local governance.

INV-07: Revocation prevents subsequent authorised use.

INV-08: A partition cannot create authority.

INV-09: Historical provenance survives credential, trust and delegation invalidation.

INV-10: Secrets do not enter knowledge, audit, replay or registry records.

INV-11: Effective authority never exceeds the intersection of applicable constraints.

INV-12: Failure must remain attributable, typed and fail-closed.

All twelve invariants require executed evidence.

4. Authorised acceptance workstreams
F18-5-A: Integrated identity and service execution

Establish an integration harness exercising the accepted F18-1, F18-2 and F18-3 implementations.

Required scenarios
Valid service-principal authentication.
Valid delegated user execution.
Credential expiry.
Credential revocation.
Principal suspension.
Delegation expiry.
Delegation revocation.
Trust expiry.
Trust revocation.
Governance refusal.
Resource-policy refusal.
Request attribution.
Acceptance requirement

Every protected operation must demonstrate the distinction between:

Authenticated identity.
Credential scope.
Delegated authority.
Trust admission.
Governance permission.
Effective execution authority.

A successful authentication response must not be treated as an execution grant.

F18-5-B: CLI-to-service-to-Mesh integration

Demonstrate an authenticated operation initiated through the accepted CLI profile foundation and carried through the service and distributed-system boundaries.

Required execution path

CLI profile → F18-3 service → F18-2 trust/delegation → F18-4 Mesh → receiving-node governance → attributable outcome

Mandatory conditions
Explicit --profile selection.
Valid credential resolution.
No implicit privileged profile.
No plaintext secret output.
Correct authenticated principal.
Correct calling-service attribution.
Valid delegation where required.
Receiving-node trust evaluation.
Receiving-node governance evaluation.
Complete request correlation.
Evidence standard

At least one positive and one negative scenario must exercise the real local service and Mesh transport boundaries.

If the accepted CLI exposes no command capable of traversing the complete chain, Zed may construct a test-only integration harness using the real exported APIs.

Do not expand the production CLI command surface merely to satisfy an integration test.

F18-5-C: Distributed registry integrity

Exercise F18-4 registry publication, synchronisation, discovery, conflict and revocation within the integrated environment.

Required scenarios
Governed publication.
Valid discovery.
Unknown publisher.
Forged record.
Invalid digest.
Stale revision.
Duplicate delivery.
Equal-revision conflict.
Revocation propagation.
Revoked-record resurrection attempt.
Expired record.
Unavailable peer.
Critical authenticity requirement

A valid SHA-256 record digest is not proof of publisher authenticity.

The integrated test must demonstrate that a structurally valid, correctly digested record from an unauthorised publisher is still refused.

This is a mandatory security-negative acceptance condition.

F18-5-D: Mesh failure and recovery

Exercise a three-node topology using real loopback listeners.

Required topology
Three independently identified trusted nodes.
Distinct credentials.
Separate identity, trust, registry and audit roots.
One unauthorised peer.
One revoked peer.
One partitioned relationship.
One conflicting registry update.
Failure-injection requirements
Partition before exchange.
Partition during exchange.
Revocation during partition.
Recovery after revocation.
Duplicate delivery.
Out-of-order delivery.
Stale-record replay.
Conflicting revision delivery.
Trust expiry during interruption.
Peer credential revocation.
Acceptance requirement

After recovery, no node may resume protected operations using stale authentication, trust or governance decisions.

F18-5-E: Provenance and attribution

Verify that an integrated operation can be reconstructed from the available evidence without exposing secrets.

Required provenance chain
Originating request.
CLI profile or calling service.
Authenticated principal.
Credential identifier.
Delegating principal.
Delegation identifier.
Trust decision.
Governance decision.
Receiving node.
Registry record and revision.
Execution outcome.
Refusal or failure classification.

Not every operation requires every field. For example, direct service execution has no user delegation.

The evidence must explicitly distinguish not applicable from missing.

ADR-0157 reconciliation

F18-5 must examine the six-element provenance requirements identified in the F18-4 ADR conformance addendum.

Particular attention is required for:

PR-4: Execution evidence.
PR-5: Delegation attribution.

If existing evidence cannot support the required reconstruction, record the gap.

Do not manufacture provenance or silently introduce new product fields.

F18-5-F: Residual-risk adjudication

F18-5 must explicitly reconcile the two carried F18-4 risks.

TM4-08: Cross-node principal confusion

Current Authority disposition: MEDIUM / CARRIED.

Required evidence:

Node-qualified principal identity.
Cross-node same-name collision.
Credential-owner binding.
Receiving-node principal resolution.
No remote-to-local principal substitution.
TM4-10: Partition-induced stale trust

Current Authority disposition: MEDIUM / CARRIED.

Required evidence:

Trust revocation during partition.
Revocation knowledge at the receiving node.
Behaviour before reconnection.
Behaviour after reconnection.
Residual revocation-lag exposure.
Risk disposition rule

A risk may be reduced from MEDIUM to LOW only with new executed evidence supporting the reduction.

Otherwise, retain MEDIUM and record the successor mitigation.

F18-5 GREEN does not require every MEDIUM risk to become LOW.

It requires accurate classification, bounded exposure and no unresolved HIGH/CRITICAL risk on the implemented surfaces.

5. Implementation stages
Stage	Scope	Mandatory checkpoint
F18-5.0	Entry verification, contract reconciliation, integration threat model	Baseline and invariants established
F18-5.1	Identity, service, delegation and trust integration	Integrated authentication/authority tests PASS
F18-5.2	CLI, service and Mesh integration	Real-boundary positive/negative tests PASS
F18-5.3	Registry integrity and distributed authority	Registry/authenticity tests PASS
F18-5.4	Partition, recovery and revocation	Failure-injection tests PASS
F18-5.5	Provenance, risk and readiness assessment	Attribution and residual-risk ledger complete
F18-5.6	Full regression, preservation and milestone return	Acceptance crosswalk complete; Authority STOP

Each stage requires a recorded checkpoint.

Successful checkpoints permit direct progression without another routine Authority decision.

INSTRUMENT 2
AUTHORITY-ECOS-F-18-F18-5-ACCEPTANCE-CHECKLIST-01

Status: DRAFT / BINDING UPON ISSUANCE

6. Mandatory acceptance gates

30 acceptance gates are proposed.

Gate	Requirement
F18-5-AC-01	Accepted F18-0 through F18-4 baselines verified
F18-5-AC-02	All twelve integrated invariants mapped to executed evidence
F18-5-AC-03	Real authentication boundary exercised
F18-5-AC-04	Service-principal execution correctly authorised
F18-5-AC-05	Delegated execution correctly authorised
F18-5-AC-06	Credential expiry/revocation enforced
F18-5-AC-07	Principal suspension enforced
F18-5-AC-08	Delegation expiry/revocation enforced
F18-5-AC-09	Trust expiry/revocation enforced
F18-5-AC-10	Effective-authority intersection preserved
F18-5-AC-11	WS-B-3 governance refusal precedence preserved
F18-5-AC-12	CLI profile isolation preserved
F18-5-AC-13	CLI-to-service-to-Mesh positive integration demonstrated
F18-5-AC-14	CLI-to-service-to-Mesh negative integration demonstrated
F18-5-AC-15	Registry publication and discovery remain governed
F18-5-AC-16	Registry integrity distinguished from publisher authentication
F18-5-AC-17	Stale, duplicate and conflicting updates safely handled
F18-5-AC-18	Revocation propagation and anti-rollback preserved
F18-5-AC-19	Three-node Mesh isolation preserved
F18-5-AC-20	Partition and recovery fail closed
F18-5-AC-21	Cross-node attribution complete
F18-5-AC-22	ADR-0157 provenance requirements reconciled
F18-5-AC-23	TM4-08 reassessed
F18-5-AC-24	TM4-10 reassessed
F18-5-AC-25	Secrets excluded from all integrated evidence
F18-5-AC-26	Security-negative and threat-model tests pass
F18-5-AC-27	Existing F18-1 through F18-4 regression preserved
F18-5-AC-28	Production-readiness exclusions explicitly recorded
F18-5-AC-29	Protected surfaces, pauses and scratch preserved
F18-5-AC-30	Complete evidence return and Authority STOP
GREEN rule

F18-5 GREEN requires:

30/30 acceptance gates PASS.
All mandatory security-negative tests PASS.
All twelve invariants evidenced.
All seven implementation stages completed.
No unexplained regression.
No unmitigated HIGH/CRITICAL risk on implemented surfaces.
No unauthorised predecessor product modification.
Complete readiness and successor-obligation ledger.
Complete preservation evidence.

An identified integration defect cannot be counted as passing merely because it has been documented.

7. Implementation checklist

Checklist: ECOS-F18-F18-5-IMPLEMENTATION-CHECKLIST-01

Each item shall record status, executed evidence, acceptance-gate mapping and outstanding concerns.

Entry and design
CK-01 Verify F18-0 acceptance.
CK-02 Verify F18-1 acceptance.
CK-03 Verify CLI/CI-1 acceptance.
CK-04 Verify F18-2 acceptance.
CK-05 Verify F18-3 and CLI/CI-2 acceptance.
CK-06 Verify F18-4 acceptance.
CK-07 Verify implementation baseline f6c1663.
CK-08 Reconcile MSS-01..10, WS-B-3 and ADR-0151..0159.
CK-09 Record protected-surface and scratch baseline.
CK-10 Produce integration threat model.
Integrated execution
CK-11 Construct isolated integration harness.
CK-12 Exercise service-principal authentication.
CK-13 Exercise delegated user execution.
CK-14 Exercise credential expiry and revocation.
CK-15 Exercise principal suspension.
CK-16 Exercise delegation expiry and revocation.
CK-17 Exercise trust expiry and revocation.
CK-18 Verify authority intersection.
CK-19 Verify governance refusal precedence.
CK-20 Verify request attribution.
CLI and Mesh
CK-21 Exercise explicit CLI profile selection.
CK-22 Exercise real CLI-to-service authentication.
CK-23 Exercise service-to-Mesh exchange.
CK-24 Execute complete positive integration.
CK-25 Execute complete negative integration.
CK-26 Verify secret-free CLI and service output.
Registry and distribution
CK-27 Verify governed publication.
CK-28 Verify discovery does not create authority.
CK-29 Verify publisher authenticity independently of digest.
CK-30 Verify duplicate suppression.
CK-31 Verify stale-revision rejection.
CK-32 Verify conflict quarantine.
CK-33 Verify revocation propagation.
CK-34 Verify terminal revocation and anti-rollback.
Failure and recovery
CK-35 Exercise three-node partition.
CK-36 Exercise interrupted exchange.
CK-37 Exercise revocation during partition.
CK-38 Exercise trust expiry during partition.
CK-39 Exercise recovery reauthentication.
CK-40 Exercise recovery trust reevaluation.
CK-41 Verify no authority escalation during recovery.
CK-42 Verify no duplicate side effects.
Provenance and risk
CK-43 Reconstruct complete positive-operation provenance.
CK-44 Reconstruct complete refusal provenance.
CK-45 Reconcile ADR-0157 PR-1..PR-6.
CK-46 Reassess TM4-08.
CK-47 Reassess TM4-10.
CK-48 Verify no secret leakage.
CK-49 Produce production-readiness exclusion ledger.
CK-50 Produce successor-risk ledger.
Regression and preservation
CK-51 Execute F18-1 identity regression.
CK-52 Execute F18-2 Trust Fabric regression.
CK-53 Execute F18-3 service and CLI regression.
CK-54 Execute F18-4 registry and Mesh regression.
CK-55 Execute full Lattice regression.
CK-56 Attribute failures and skips.
CK-57 Verify protected surfaces and thirteen pauses.
CK-58 Verify scratch and commit integrity.
CK-59 Complete acceptance crosswalk.
CK-60 Produce final milestone return.
CK-61 Commit evidence locally only.
CK-62 STOP at Authority review.

Checklist total: 62 items.

INSTRUMENT 3
AUTHORITY-ECOS-F-18-F18-5-INTEGRATED-TEST-MATRIX-01

Status: DRAFT / BINDING UPON ISSUANCE

8. Integrated identity and authority tests
Test	Expected result
IA5-01	Valid service credential authenticates correct principal
IA5-02	Invalid credential refused
IA5-03	Expired credential refused
IA5-04	Revoked credential refused
IA5-05	Suspended principal refused
IA5-06	Valid delegated execution succeeds
IA5-07	Missing delegation refused
IA5-08	Expired delegation refused
IA5-09	Revoked delegation refused
IA5-10	Invalid delegation chain refused
IA5-11	Effective-authority intersection enforced
IA5-12	Governance refusal overrides authentication and trust

Population: 12 cases.

9. CLI, service and Mesh integration tests
Test	Expected result
E2E5-01	Explicit CLI profile authenticates to real service
E2E5-02	Missing profile refused
E2E5-03	Invalid profile refused
E2E5-04	Real service-to-Mesh exchange succeeds
E2E5-05	Complete positive execution chain succeeds
E2E5-06	Complete negative execution chain refuses
E2E5-07	Client-supplied identity cannot impersonate
E2E5-08	Service credential alone cannot impersonate user
E2E5-09	Receiving-node governance refusal preserved
E2E5-10	Complete cross-boundary attribution preserved

Population: 10 cases.

10. Registry integrity and authenticity tests
Test	Expected result
RI5-01	Governed registry publication succeeds
RI5-02	Unauthorised publication refused
RI5-03	Valid digest with unauthorised publisher refused
RI5-04	Invalid digest refused
RI5-05	Expired record excluded
RI5-06	Revoked record excluded
RI5-07	Duplicate update idempotent
RI5-08	Stale revision rejected
RI5-09	Equal-revision conflict quarantined
RI5-10	Revoked record cannot be resurrected
RI5-11	Discovery cannot create execution authority
RI5-12	Unknown publisher fails closed

Population: 12 cases.

11. Mesh partition and recovery tests
Test	Expected result
MR5-01	Three independently identified nodes operate
MR5-02	Distinct credentials and storage roots preserved
MR5-03	Unauthorised peer refused
MR5-04	Revoked peer refused
MR5-05	Partition prevents unsafe exchange
MR5-06	Interrupted exchange leaves consistent state
MR5-07	Revocation during partition survives recovery
MR5-08	Trust expiry during partition enforced
MR5-09	Recovery reauthenticates peer
MR5-10	Recovery reevaluates trust
MR5-11	Duplicate delivery creates no duplicate effects
MR5-12	Out-of-order delivery cannot roll back state
MR5-13	Conflicting updates remain quarantined
MR5-14	Recovery cannot create authority

Population: 14 cases.

12. Provenance and security tests
Test	Expected result
PS5-01	Positive execution provenance reconstructed
PS5-02	Refusal provenance reconstructed
PS5-03	Credential identifier attributable without secret
PS5-04	Delegation identifier attributable
PS5-05	Trust decision attributable
PS5-06	Governance decision attributable
PS5-07	Receiving node attributable
PS5-08	Registry identity and revision attributable
PS5-09	ADR-0157 PR-1..PR-6 reconciled
PS5-10	No secret in registry evidence
PS5-11	No secret in audit or replay
PS5-12	No secret in CLI or service output

Population: 12 cases.

13. Residual-risk tests
Test	Expected result
RISK5-01	Same-name principals on different nodes remain distinct
RISK5-02	Remote principal cannot substitute for local principal
RISK5-03	Credential owner bound to correct node principal
RISK5-04	Revocation during partition cannot bypass local checks
RISK5-05	Recovery cannot reuse stale trust
RISK5-06	TM4-08 and TM4-10 accurately dispositioned

Population: 6 cases.

14. Regression and preservation tests
Test	Expected result
REG5-01	F18-1 identity regression preserved
REG5-02	F18-2 Trust Fabric regression preserved
REG5-03	F18-3 service regression preserved
REG5-04	CLI/CI-1 and CLI/CI-2 regression preserved
REG5-05	F18-4 registry regression preserved
REG5-06	F18-4 Mesh regression preserved
REG5-07	Full Lattice regression attributed
REG5-08	No new unexplained failure
REG5-09	Protected surfaces unchanged
REG5-10	Thirteen pauses and scratch preserved

Population: 10 cases.

Test matrix total
Population	Cases
IA5	12
E2E5	10
RI5	12
MR5	14
PS5	12
RISK5	6
REG5	10
TOTAL	76

All 76 cases require explicit evidence and disposition.

The number of executable tests may exceed 76 where multiple tests substantiate one acceptance case.

No mandatory security-negative case may be marked PASS based solely on design evidence.

INSTRUMENT 4
AUTHORITY-ECOS-F-18-F18-5-SECURITY-AND-READINESS-ACCEPTANCE-01

Status: DRAFT / BINDING UPON ISSUANCE

15. Integrated threat model

Zed shall assess the following threats across the combined system.

Threat	Required verification
TM5-01	Authentication confused with authority
TM5-02	Trust confused with governance permission
TM5-03	Delegation scope escalation
TM5-04	Service credential impersonation
TM5-05	Cross-node principal substitution
TM5-06	Forged registry publisher
TM5-07	Valid digest misused as authenticity proof
TM5-08	Registry discovery treated as authority
TM5-09	Mesh membership treated as authority
TM5-10	Stale credential reuse
TM5-11	Revoked delegation reuse
TM5-12	Stale trust during partition
TM5-13	Revoked registry-record resurrection
TM5-14	Duplicate distributed side effects
TM5-15	Conflicting revision misresolution
TM5-16	Secret leakage across evidence surfaces
TM5-17	Cross-boundary provenance loss
TM5-18	Governance refusal bypass
TM5-19	Unsafe recovery after partition
TM5-20	Unauthorised external-network exposure

Each threat requires:

Preconditions.
Affected trust boundary.
Attack or failure scenario.
Existing mitigation.
Executed negative test.
Observed result.
Residual severity.
Successor disposition.

No unresolved HIGH/CRITICAL risk on implemented surfaces is compatible with GREEN.

16. Production-readiness exclusion ledger

F18-5 shall explicitly record that integrated PoC acceptance does not certify:

Public-network deployment.
Production TLS or mutual TLS.
Production federation infrastructure.
OAuth/OIDC provider integration.
Production node-enrolment protocols.
Automated anti-entropy scheduling.
Advanced conflict-merge algorithms.
Production registry quotas and rate limiting.
Production-grade attestation manifests.
Operational CI-platform controls.
Production secret-management infrastructure.
Production availability or disaster-recovery guarantees.
Performance or scalability service-level objectives.

Each exclusion must be classified as:

NOT IMPLEMENTED / NOT TESTED / SPECIFICATION-BOUND / SUCCESSOR-REQUIRED, as appropriate.

No excluded capability may be described as production-ready.

17. Regression baseline

The accepted F18-4 regression baseline is:

Metric	Accepted result
Top-level tests	1,988
Passed	1,984
Failed	1
Skipped	3
Subtests passed	1,657

The sole standing failure remains:

TestAbsenceGoldenEstate

Disposition: AB-3-ATTRIBUTED / CARRIED / NOT WAIVED.

F18-5 shall report:

Exact test command.
Exact implementation commit.
New test population.
PASS/FAIL/SKIP counts.
Subtest counts.
Delta against F18-4.
Failure attribution.
Formatting and vet results.

The three gated live-LLM skips and two pre-existing formatting deviations remain carried unless separately authorised for correction.

18. Required deliverables
Deliverable	Content
F18-5-D1	Entry baseline, contract map and integrated threat model
F18-5-D2	Identity, service, delegation and trust integration evidence
F18-5-D3	CLI-to-service-to-Mesh end-to-end evidence
F18-5-D4	Registry integrity, authenticity and synchronisation evidence
F18-5-D5	Partition, recovery and revocation evidence
F18-5-D6	Provenance reconstruction and ADR-0157 reconciliation
F18-5-D7	TM4-08/TM4-10 reassessment and integrated security ledger
F18-5-D8	Production-readiness exclusion and successor-obligation ledger
F18-5-D9	Full regression and baseline reconciliation
F18-5-D10	Acceptance gates, checklist and test-matrix crosswalk
F18-5-D11	Preservation, commits and governance recording
F18-5-D12	Final milestone return and Authority STOP

Deliverable total: 12.

19. Material-conflict STOP conditions

Zed must STOP if:

An accepted predecessor product contract requires modification.
Integrated execution creates authority absent from local governance.
Trust or registry discovery bypasses governance refusal.
Delegation scope intersection is violated.
A service credential enables arbitrary user impersonation.
A revoked credential, delegation or trust relationship remains usable.
A partition causes unauthorised execution.
Recovery accepts stale authorisation.
Registry integrity is incorrectly treated as publisher authentication.
Mandatory provenance cannot be reconstructed.
A protected surface requires modification.
A HIGH/CRITICAL risk cannot be mitigated within scope.
A material regression cannot be attributed.
Production network exposure becomes necessary.
A required integration test cannot be implemented without adding unauthorised production functionality.
STOP return requirements

The return must include:

Exact failing test.
Reproduction.
Responsible component.
Affected contract.
Security impact.
Minimum proposed correction.
Acceptance impact.
Preservation evidence.

Zed shall not weaken tests, reinterpret requirements or silently expand scope to obtain GREEN.

20. Recording and execution

Upon formal issuance, Zed shall:

Record all four instruments verbatim.
Verify F18-4 GREEN acceptance.
Verify f6c1663 as the implementation baseline.
Verify protected surfaces and thirteen pauses.
Record F18-5 as RELEASED / IN EXECUTION.
Execute F18-5.0 through F18-5.6.
Produce F18-5-D1 through D12.
Disposition all 30 acceptance gates.
Disposition all 62 checklist items.
Disposition all 76 test cases.
Complete TM5-01 through TM5-20.
Reconcile TM4-08 and TM4-10.
Preserve historical Fugue records.
Use exact per-path staging.
Preserve all pre-existing scratch.
Commit locally only.
Perform no remote push.
Return GREEN, AMBER or RED.
STOP at final Authority review.
Final Proposed Disposition
Component	Status
F18-0 through F18-4	ACCEPTED GREEN
CLI/CI-1 and CLI/CI-2	ACCEPTED
F18-5 Integrated Acceptance	DRAFT / READY FOR ISSUANCE
F18-5.0 through F18-5.6	NOT YET RELEASED
ECOS-F:18 programme closure	RESERVED
ECOS-G	NOT OPENED / NOT CHARTERED
Thirteen standing pauses	UNLIFTED
Standing AB-3 failure	CARRIED / NOT WAIVED
Recommended Authority action

Formally issue the four F18-5 instruments together.

The package establishes:

30 mandatory acceptance gates
62 implementation checklist items
76 test-matrix cases
20 integrated security threats
12 deliverables
7 implementation stages
12 binding integration invariants

Upon issuance, Zed may progress directly through the seven stages without intermediate routine Authority approval.

F18-5 GREEN acceptance and ECOS-F:18 closure remain separate Authority decisions.

Authority: figurativelycthulhu

Drafting rationale

The commission treats integration as a potential source of new security failures, even where every individual component has already passed acceptance.

Its strongest requirements are real-boundary end-to-end execution, independent publisher authentication, revocation during partition, cross-node principal isolation and complete provenance reconstruction.

These tests should establish whether the accepted ecosystem components operate safely together while preserving a clear distinction between PoC integration acceptance and production readiness.

---

ADDENDUM 01
AUTHORITY-ECOS-F-18-F18-5-SECURITY-RISK-REGISTER-AND-FUTURE-CONCERN-CROSS-REFERENCE-01

Parent: AUTHORITY-ECOS-F-18-F18-5-INTEGRATED-ACCEPTANCE-IMPLEMENTATION-COMMISSION-01

Authority: figurativelycthulhu
Executor: Zed (FM-M7 Fugue-Fast)

Status: DRAFT / BINDING UPON F18-5 ISSUANCE

Disposition: MANDATORY SECURITY-RISK REGISTRATION / BIDIRECTIONAL FUTURE-CONCERN TRACEABILITY / NO SILENT DEFERRAL

F18-5 consolidates security evidence across F18-1 through F18-4. Any unresolved or deferred security concern must remain discoverable, attributable and actionable after the milestone closes.

This addendum establishes a durable security-risk register and requires explicit two-way references between that register and every relevant successor programme, tranche or future concern.

1. Mandatory risk register

Zed shall establish and maintain:

.fugue/future/risks/LATTICE-F-18-SECURITY.md

The register shall contain every outstanding, deferred or carried security concern identified during ECOS-F:18, including concerns originating in earlier F18 milestones.

It shall include:

Unresolved security vulnerabilities.
Deferred security controls.
Residual security risks.
Security-related implementation limitations.
Production-hardening requirements.
Authentication, delegation and trust concerns.
Registry and Mesh security concerns.
CI-platform security prerequisites.
Security-related provenance gaps.
Risks requiring later Authority adjudication.

A concern must not be omitted because it falls outside the current implementation scope.

Existing programme-level risks shall be referenced rather than silently duplicated or reclassified.

2. Required register fields

Every registered concern shall contain:

Field	Requirement
Risk ID	Stable identifier, LATTICE-F18-SEC-001 onward
Title	Concise description
Origin	Milestone, instrument and evidence reference
Affected surface	Package, interface or governance boundary
Security consequence	What could fail or be exploited
Current mitigation	Existing controls
Residual severity	LOW / MEDIUM / HIGH / CRITICAL
Current disposition	OPEN / MITIGATED / DEFERRED / CARRIED / CLOSED
Authority decision	Applicable disposition or outstanding decision
Required corrective action	Explicit successor obligation
Destination	Named programme, tranche or future concern
Forward reference	Link to destination concern or commission
Back-reference	Confirmation that destination references this Risk ID
Closure evidence	Tests, implementation commit and Authority acceptance
Last review	Date and reviewing milestone

Unknown destinations must be recorded as DESTINATION UNASSIGNED / AUTHORITY DETERMINATION REQUIRED.

They must not be invented.

3. Bidirectional referencing rule

Every security concern carried into future work must have two references.

A. Risk register → future concern

The register must identify:

Destination programme or tranche.
Future-concern identifier.
Relevant commission or implementation milestone.
Required acceptance or mitigation obligation.
B. Future concern → risk register

The corresponding .fugue/future/ concern, programme planning record or successor commission must explicitly reference:

LATTICE-F18-SEC-XXX
.fugue/future/risks/LATTICE-F-18-SECURITY.md
Required security determination.
Evidence necessary for closure.

A one-way reference does not satisfy this addendum.

Where a successor concern has not yet been created, the register shall record the proposed destination and pending backlink. That condition remains OPEN until the reciprocal reference exists. In the event of there not being a suitable successor or paretn for the future concern, the use of .fugue/future/unestablished is an allowed destination

4. Forward-commission requirement

Any future Authority commission that consumes, mitigates or adjudicates a registered security concern shall explicitly cite the relevant Risk ID.

Its acceptance requirements must identify:

The inherited security obligation.
The expected mitigation or determination.
Mandatory positive and negative tests.
Residual-risk reassessment.
Evidence required for closure.
The register update required at milestone return.

A future commission may carry a risk without implementing its mitigation only when that disposition is explicit and authorised.

Commission silence does not constitute risk acceptance or waiver.

5. Initial mandatory population

Zed shall inspect the accepted F18-1 through F18-4 evidence and populate the register.

At minimum, reconcile:

Concern	Initial disposition
TM4-08: Cross-node principal confusion	MEDIUM / CARRIED
TM4-10: Partition-induced stale trust	MEDIUM / CARRIED
CI-SEC-01..12 operational adoption prerequisites	SPECIFICATION-BOUND
Production transport security and external exposure	DEFERRED
Production node enrolment and attestation	DEFERRED
Registry anti-entropy and reconciliation scheduling	DEFERRED
Registry conflict-resolution expansion	DEFERRED
Production registry rate limits and quotas	DEFERRED
Cross-node provenance enrichment	CARRIED
Production federation security controls	NOT IMPLEMENTED / SUCCESSOR-REQUIRED

The standing AB-3 failure must also be cross-referenced where its exclusion-plane implications affect security acceptance, without changing its existing unwaived disposition.

This list is a minimum inventory, not permission to omit other security concerns.

6. Acceptance requirements

Add the following mandatory obligations to F18-5:

Gate	Requirement
F18-5-RISK-AC-01	Risk register created at the exact required path
F18-5-RISK-AC-02	All identified deferred security concerns inventoried
F18-5-RISK-AC-03	Every risk has a stable ID and source evidence
F18-5-RISK-AC-04	Every carried risk has a destination or explicit pending determination
F18-5-RISK-AC-05	Bidirectional references verified for existing future concerns
F18-5-RISK-AC-06	Missing successor backlinks explicitly dispositioned
F18-5-RISK-AC-07	Future-commission obligations mapped to Risk IDs
F18-5-RISK-AC-08	No risk closed without mitigation evidence and Authority acceptance

GREEN requires 8/8 PASS.

These are additional gates, not replacements for F18-5-AC-01 through AC-30.

The combined F18-5 acceptance population becomes 38 gates.

7. Checklist additions

Append the following items to the F18-5 checklist:

CK-63 Create the security-risk register.
CK-64 Inventory security concerns from F18-1 through F18-4.
CK-65 Assign stable Risk IDs.
CK-66 Record residual severity and mitigation.
CK-67 Record successor programme/tranche destinations.
CK-68 Add forward references from register to existing future concerns.
CK-69 Add reciprocal references in existing future concerns.
CK-70 Record pending destination determinations without inventing destinations.
CK-71 Verify future-commission risk obligations.
CK-72 Cross-reference the standing AB-3 condition where applicable.
CK-73 Verify no security concern was silently waived or closed.
CK-74 Include the complete register reconciliation in the F18-5 return.

The combined checklist becomes 74 items.

8. Test-matrix additions
Test	Expected result
RREG-01	Register exists at required path
RREG-02	Every risk has a unique stable ID
RREG-03	Required metadata fields populated
RREG-04	All known deferred security concerns represented
RREG-05	Forward references resolve to existing concerns where available
RREG-06	Existing destination concerns contain reciprocal Risk IDs
RREG-07	Missing destinations/backlinks explicitly flagged
RREG-08	No CLOSED risk lacks Authority acceptance and evidence

These are mandatory governance-verification tests.

The combined F18-5 matrix becomes 84 cases.

9. Protected-surface and preservation rule

Zed may create and update the designated risk register and the minimum necessary reciprocal references within the normal Fugue future-concern process.

This authority does not permit:

Rewriting historical Authority instruments.
Changing protected ADRs.
Altering accepted implementation contracts.
Modifying unrelated future concerns.
Lifting standing pauses.
Silently creating new programme charters.
Remote push.

Any required change to a protected future-concern surface must be returned for Authority adjudication.

10. Recording instructions

Upon issuance, Zed shall:

Record this addendum verbatim alongside the four F18-5 instruments.
Incorporate its eight additional gates.
Incorporate its twelve checklist items.
Incorporate its eight governance tests.
Establish the risk register.
Populate and cross-reference all applicable risks.
Preserve historical risk dispositions.
Include register completeness and backlink verification in F18-5-D8, D10 and D12.
Commit locally using exact per-path staging.
Preserve pre-existing scratch.
Perform no remote push.
STOP at F18-5 Authority review.
Final Addendum Disposition

SECURITY RISK REGISTER: MANDATORY UPON ISSUANCE.

DEFERRED SECURITY CONCERNS: EXPLICIT REGISTRATION REQUIRED.

FUTURE-CONCERN REFERENCES: BIDIRECTIONAL.

RISK CLOSURE: REQUIRES EVIDENCE AND AUTHORITY ACCEPTANCE.

F18-5 ACCEPTANCE: 38 GATES / 74 CHECKLIST ITEMS / 84 TEST CASES.

F18-5 IMPLEMENTATION: NOT RELEASED BY THIS DRAFT ADDENDUM.

Authority: figurativelycthulhu

Drafting rationale

The addendum prevents deferred security obligations from becoming disconnected from the programme that must eventually resolve them.

The register becomes the durable security-risk index, while the normal Fugue future-concern process remains responsible for programme allocation, commissioning and implementation.

The mandatory two-way references ensure that both an originating risk and its eventual successor obligation can be traced independently.

---

*End of recorded draft. Not issued. Not released. Implementation NOT authorised by this record.*
