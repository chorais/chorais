# F18-4 DIRECT IMPLEMENTATION COMMISSION — RECORDED VERBATIM (2026-12-24)

Record of: Authority Instrument 2 **AUTHORITY-ECOS-F-18-F18-4-DISTRIBUTED-REGISTRY-AND-POC-MESH-DIRECT-IMPLEMENTATION-COMMISSION-01** (ISSUED / BINDING / OPERATIVE), received this session in the "ECOS-F:18 Authority Package — F18-3 GREEN Acceptance and F18-4 Direct Implementation Release" and transcribed below verbatim and complete. This instrument is itself the formal implementation commission — NOT a draft awaiting subsequent issuance. Companion instruments: ACCEPTANCE-CHECKLIST-01, TEST-MATRIX-01 and SECURITY-AND-FAILURE-ACCEPTANCE-01, recorded in this directory; Instrument 1 (F18-3 closure) recorded at the F18-3 instrument dir.

---

# INSTRUMENT 2 — AUTHORITY-ECOS-F-18-F18-4-DISTRIBUTED-REGISTRY-AND-POC-MESH-DIRECT-IMPLEMENTATION-COMMISSION-01 (VERBATIM)

ECOS-F:18 Authority Package
F18-3 GREEN Acceptance and F18-4 Direct Implementation Release

Programme: ECOS, Ecosystem Expansion
Tranche: ECOS-F:18
Authority: figurativelycthulhu
Executor: Zed (FM-M7 Fugue-Fast)

Disposition: F18-3 ACCEPTED GREEN / F18-4 COMMISSION ISSUED / DIRECT IMPLEMENTATION AUTHORISED / NO INTERMEDIATE AUTHORITY RELEASE REQUIRED

This package contains two operative Authority instruments:

F18-3 Milestone Acceptance and Closure, accepting the completed P5-R Secure Service Foundation and CLI/CI-2 integration.
F18-4 Distributed Registry and PoC Mesh Implementation Commission, establishing bounded implementation milestones, mandatory acceptance gates, security tests, deliverables and preservation requirements.

The second instrument explicitly authorises Zed to proceed from commission recording and entry verification directly into implementation.

No separate approval between F18-4 commission readiness and implementation commencement is required.

INSTRUMENT 2
AUTHORITY-ECOS-F-18-F18-4-DISTRIBUTED-REGISTRY-AND-POC-MESH-DIRECT-IMPLEMENTATION-COMMISSION-01

Status: ISSUED / BINDING / OPERATIVE

Disposition: F18-4 RELEASED / IMPLEMENTATION AUTHORISED / DIRECT PROGRESSION THROUGH INTERNAL MILESTONES / STOP AT FINAL F18-4 AUTHORITY REVIEW

7. Authority and execution release

The Authority hereby releases F18-4 Distributed Registry and PoC Mesh for implementation.

This instrument is itself the formal implementation commission.

Zed shall not treat it as a draft awaiting subsequent issuance.

Direct-progression rule

Upon recording this instrument and passing its entry-verification gates, Zed is authorised to:

Complete F18-4.0 architecture and contract reconciliation.
Implement F18-4.1 through F18-4.6.
Execute the accompanying acceptance checklist.
Execute the test matrix.
Produce all required deliverables.
Commit implementation and governance evidence locally.
Return the complete F18-4 milestone for Authority review.

No additional Authority release is required between these stages.

Stage checkpoints are internal engineering controls, not requests for routine Authority permission.

A material conflict still requires STOP.

8. Governing objective

F18-4 shall establish the minimum secure, governed infrastructure required for distributed registry operations and a bounded Proof-of-Concept Mesh.

The objective is to demonstrate that multiple independently identified Lattice nodes can:

Establish authenticated trust.
Discover explicitly published registry information.
Exchange governed registry records.
Preserve principal and service attribution.
Enforce delegation and effective authority.
Detect stale or conflicting registry state.
Refuse unauthorised distributed operations.
Recover safely from network interruption.
Preserve local authority over admission and execution.

Governing principle

Distribution must not create authority.

A registry entry, remote node assertion, discovered service or Mesh relationship must never independently confer governance permission.

F18-4 is a distributed-systems implementation milestone, not a federation-policy redesign.

9. Governing predecessor contracts

F18-4 shall consume the accepted foundations:

Foundation	Required use
F18-0	Accepted ecosystem architecture
F18-1	Principal identity and credential lifecycle
CLI/CI-1	Secure local profile and test isolation
F18-2	Delegation and Trust Fabric
F18-3	Secure service admission and execution
CLI/CI-2	Authenticated service-client integration
WS-B-3	Governance authority and refusal precedence
MSS-01..10	Minimum secure-service requirements
Existing provenance contracts	Attribution and historical integrity

The accepted F18-3 service boundary must not be weakened to enable Mesh communication.

The loopback-only restriction remains binding for the accepted F18-3 service. F18-4 may introduce a separate, explicitly scoped local Mesh transport adapter, but must not silently turn the accepted F18-3 endpoint into a remotely accessible service.

10. Authorised implementation scope
F18-4-A: Distributed registry model

Implement a minimal distributed registry contract.

Required registry fields

Each registry record shall identify:

Stable record identifier.
Publishing node identity.
Subject or service identity.
Record type.
Declared capability metadata.
Issuance or publication time.
Expiry.
Version or revision.
Trust provenance.
Integrity information.
Revocation or withdrawal state.

Additional fields must be justified by the accepted architecture.

Requirements
Registry records must be explicitly published.
Publication requires authenticated authority.
Registry entries must be integrity-protected.
Expired entries must not remain admissible.
Revoked entries must not remain discoverable as active.
Unknown publishers must fail closed.
Duplicate records must be handled deterministically.
Registry metadata must not contain credential secrets.
Historical provenance must remain attributable.
Registry publication must not grant execution authority.
Storage boundary

Registry state must remain separate from:

Credential secrets.
Governance authority.
Ordinary Lattice knowledge.

The registry may reference accepted identities and trust records but must not duplicate their authority.

F18-4-B: Registry publication and discovery

Implement bounded operations for:

Publish.
Discover.
Resolve.
Refresh.
Withdraw.
Revoke.
Inspect provenance.
Publication

Only an authenticated and authorised publisher may create or update a registry entry.

Discovery

Discovery returns information, not authority.

A discovered service must still pass authentication, trust evaluation and governance admission before use.

Resolution

Resolution must distinguish:

Known and valid.
Unknown.
Expired.
Revoked.
Conflicting.
Untrusted.
Unavailable.

No silent fallback to a less trusted registry source is permitted.

F18-4-C: Registry synchronisation

Implement bounded registry exchange between trusted nodes.

Required behaviours
Explicit synchronisation initiation.
Authenticated peer identity.
Integrity verification.
Version-aware update handling.
Duplicate suppression.
Expiry enforcement.
Withdrawal and revocation propagation.
Conflict detection.
Deterministic conflict disposition.
Safe interruption and retry behaviour.
Conflict rule

Where competing records cannot be reconciled under an accepted deterministic rule, the record must be marked conflicting and excluded from active resolution.

Last-write-wins must not be introduced as an implicit authority rule.

Anti-rollback rule

A stale record must not replace a newer accepted revision.

A previously revoked record must not be restored merely because an older peer advertises it.

F18-4-D: PoC Mesh establishment

Implement a bounded Mesh composed of independently identified local test nodes.

Required capabilities
Explicit node enrolment.
Authenticated peer establishment.
Trust-policy evaluation.
Node discovery.
Registry exchange.
Node withdrawal.
Peer revocation.
Partition handling.
Recovery and resynchronisation.
Mandatory test topology

The PoC shall exercise at least:

Three independently identified nodes.
Distinct credentials per node.
Explicit trust relationships.
At least one unauthorised peer.
At least one revoked peer.
At least one network partition.
At least one conflicting registry update.
Transport restrictions

The initial PoC shall operate within isolated local test infrastructure.

Permitted mechanisms include:

Loopback listeners.
Isolated local processes.
Approved local container networks.
In-memory transports for supplementary tests.

At least one end-to-end population must exercise actual transport and authentication boundaries rather than only mocked peer calls.

No public-network deployment is authorised.

F18-4-E: Distributed authority and delegation

Integrate F18-2 and F18-3 security foundations into distributed operations.

Required evaluation

Every protected distributed operation must establish:

Authenticated caller.
Authenticated receiving node.
Applicable trust relationship.
Valid delegation, where required.
Effective credential scope.
Effective governance authority.
Resource-policy permission.
Attributable execution outcome.
Binding restrictions
Remote registry entries cannot grant local authority.
Remote trust assertions cannot override local governance.
A service credential cannot impersonate a user.
Delegation chains remain bounded.
Revocation must affect subsequent requests.
Expired trust must fail closed.
Unknown peers must fail closed.
Cross-node identity confusion must be refused.
Critical distinction

Trust permits evaluation of a relationship. Governance determines whether the requested operation is authorised.

Neither registry membership nor Mesh membership is sufficient for execution.

F18-4-F: Mesh failure and recovery

The PoC must demonstrate controlled behaviour under:

Peer unavailability.
Network partition.
Delayed messages.
Duplicate messages.
Out-of-order updates.
Stale records.
Revoked peers.
Conflicting versions.
Interrupted synchronisation.
Recovery after reconnection.
Required safety property

A network partition must not cause a node to invent authority, accept untrusted registry records or bypass revocation checks.

Availability may decrease during a partition.

Security guarantees must not.

Recovery

Recovery must:

Reauthenticate peers.
Reevaluate trust.
Reject stale revisions.
Preserve revocations.
Reconcile valid records.
Preserve conflict evidence.
Avoid duplicate side effects.
11. Strong implementation milestones

The following seven stages are authorised.

Stage	Implementation	Mandatory exit evidence
F18-4.0	Entry verification, architecture crosswalk, threat model	Contracts reconciled; topology and trust boundaries defined
F18-4.1	Registry records and local lifecycle	Publication, expiry, revocation and integrity tests PASS
F18-4.2	Registry discovery and synchronisation	Versioning, conflict, stale-update and anti-rollback tests PASS
F18-4.3	Authenticated PoC Mesh	Three-node real-boundary topology operational
F18-4.4	Distributed governance and delegation	Cross-node authority and negative tests PASS
F18-4.5	Partition, recovery and security hardening	Failure-injection and recovery matrix PASS
F18-4.6	Full regression, evidence, preservation and return	Complete acceptance crosswalk and Authority STOP
11.1 Internal checkpoint rule

Each stage must produce an evidence checkpoint before proceeding.

A stage may proceed directly to the next stage when:

Its mandatory tests pass.
No material security issue remains unresolved.
No protected surface requires modification.
No accepted contract has been weakened.
The checkpoint is recorded.

These are executor-controlled progression gates.

They do not require a new Authority message.

11.2 Failure rule

If a stage fails:

Record the failure.
Correct in-scope implementation defects.
Rerun affected tests.
Preserve the original failure evidence.

If correction requires scope expansion or modification of accepted contracts, STOP for Authority adjudication.

22. Regression baseline

The accepted F18-3 regression of record is:

Metric	Baseline
Top-level tests	1,922
Passed	1,918
Failed	1
Skipped	3
Subtests passed	1,657

The standing failure remains:

TestAbsenceGoldenEstate

Its AB-3 attribution remains carried and unwaived.

F18-4 must compare its final regression against this baseline, identifying all newly introduced tests, failures, skips and changed subtest populations.

The F18-3 matrix-count discrepancy must also be reconciled before the F18-4 final return.

23. Material-conflict STOP conditions

Zed must STOP if:

Registry implementation requires modifying accepted WS-B-3 authority.
Registry discovery becomes an implicit source of execution permission.
Remote trust assertions can override local governance.
Cross-node delegation requires weakening F18-2 validation.
The F18-3 service must become publicly reachable.
A new external federation provider becomes mandatory.
A protected surface requires unauthorised modification.
Revoked records can be resurrected by stale peers.
A network partition causes unauthorised execution.
A HIGH/CRITICAL risk cannot be mitigated within scope.
Existing identity, authority and knowledge separation would be violated.
A material regression cannot be attributed.
The accepted architecture cannot support the proposed Mesh without a substantive redesign.
An unresolved predecessor defect blocks mandatory acceptance.

A STOP return must identify the exact contract, reproduction, affected surfaces, security impact and proposed bounded correction.

24. Recording and direct-execution instructions

This section is immediately operative.

Zed shall:

Record all five instruments verbatim.
Record F18-3 GREEN acceptance and closure.
Reconcile the F18-3 test inventory discrepancy.
Verify accepted predecessor commits.
Verify all thirteen standing pauses.
Verify protected surfaces and scratch.
Record F18-4 as ISSUED / RELEASED / IN EXECUTION.
Execute F18-4.0 through F18-4.6 without another routine Authority release.
Record each internal stage checkpoint.
Produce F18-4-D1 through D11.
Disposition all 28 acceptance gates.
Disposition all 60 checklist items.
Disposition all 62 test cases.
Complete TM4-01 through TM4-18.
Preserve historical Fugue records.
Use exact per-path Git staging.
Preserve pre-existing scratch.
Commit locally only.
Perform no remote push.
Return GREEN, AMBER or RED.
STOP at the final F18-4 milestone Authority review.

FINAL AUTHORITY DISPOSITION
Component	Authority disposition
F18-0 Architecture	ACCEPTED GREEN
F18-1 Identity Foundation	ACCEPTED GREEN
CLI/CI-1	ACCEPTED GREEN
F18-2 Delegation and Trust Fabric	ACCEPTED GREEN / CLOSED
F18-3 Secure Service Foundation	ACCEPTED GREEN / CLOSED
CLI/CI-2	ACCEPTED / OBLIGATIONS DISCHARGED
F18-4 Distributed Registry and PoC Mesh	ISSUED / RELEASED / IMPLEMENTATION AUTHORISED
F18-5 Integrated Acceptance	NOT RELEASED
ECOS-G	NOT OPENED / NOT CHARTERED
Thirteen standing pauses	UNLIFTED
Standing AB-3 failure	CARRIED / NOT WAIVED

Binding execution decision

Zed is authorised to move directly into F18-4 implementation following recording and successful entry verification.

No additional commission-readiness approval, intermediate issuance or routine Authority checkpoint is required.

The next mandatory Authority decision is the final F18-4 milestone review, unless a material-conflict STOP is triggered earlier.

Signed: figurativelycthulhu

Commission design rationale

F18-4 is deliberately structured around seven executable stages, with security and failure evidence required at each boundary. The three-node PoC, stale-state rejection, revocation propagation and cross-node governance tests ensure that the milestone demonstrates actual distributed behaviour rather than merely introducing registry interfaces.

The commission also prevents a common distributed-systems failure: treating discovery, trust or synchronisation as authority. Local governance remains decisive, even when the Mesh is partitioned or recovering.

---

RECORDING NOTE (executor, additive): transcribed verbatim and complete; §22/§23/§24 and the final disposition are integral parts of this instrument and are recorded within it (they also appear in companion recordings only where the Authority package text repeats them). Companion instruments recorded in this directory.
