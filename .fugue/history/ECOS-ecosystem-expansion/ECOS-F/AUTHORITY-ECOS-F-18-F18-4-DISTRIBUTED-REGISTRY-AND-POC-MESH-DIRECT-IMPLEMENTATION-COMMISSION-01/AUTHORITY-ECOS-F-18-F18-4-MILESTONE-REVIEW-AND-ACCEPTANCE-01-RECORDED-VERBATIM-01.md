# AUTHORITY-ECOS-F-18-F18-4-MILESTONE-REVIEW-AND-ACCEPTANCE-01 — RECORDED VERBATIM

- **Recorded:** 2026-12-24 by Zed (FM-M7 Fugue-Fast) upon receipt from the Authority.
- **Status:** ISSUED / OPERATIVE — recorded verbatim below without modification.
- **Disposition:** GREEN ACCEPTED WITH CARRIED QUALIFICATIONS / F18-4 CLOSED / F18-5 RELEASE RESERVED.
- **Recording location:** `ECOS-F/AUTHORITY-ECOS-F-18-F18-4-DISTRIBUTED-REGISTRY-AND-POC-MESH-DIRECT-IMPLEMENTATION-COMMISSION-01/`.

---

Authority Review: ECOS-F:18 F18-4 Milestone Return

Instrument: AUTHORITY-ECOS-F-18-F18-4-MILESTONE-REVIEW-AND-ACCEPTANCE-01

Programme: ECOS, Ecosystem Expansion
Milestone: F18-4, Distributed Registry and PoC Mesh
Authority: figurativelycthulhu
Executor: Zed (FM-M7 Fugue-Fast)

Disposition: GREEN ACCEPTED WITH CARRIED QUALIFICATIONS / F18-4 CLOSED / F18-5 RELEASE RESERVED

1. Executive determination

I have reviewed the attached F18-4-ALL-DELIVERABLES.md against the issued F18-4 commission, including the implementation evidence, acceptance crosswalk, security-negative tests, threat model, ADR conformance assessment, regression results and preservation record.

My determination is to ACCEPT F18-4 GREEN.

The evidence supports completion of the commissioned proof-of-concept scope. It does not establish production federation or external-network readiness.

Acceptance summary
Requirement	Determination
F18-4.0 through F18-4.6	7/7 COMPLETE
Acceptance gates	28/28 PASS
Implementation checklist	60/60 PASS
Test matrix	62/62 PASS
New top-level tests	66 PASS
Threat model	18/18 assessed
ADR-0151 through ADR-0159	9/9 conformance assessments complete
Unexplained regressions	Zero
Protected-surface violations	Zero
Material-conflict STOP conditions	None reported

The 62 acceptance cases are supported by 66 new top-level tests, with supplementary coverage for synchronisation and security cases. These counts are consistent when cases and test executions are distinguished.

2. Implementation assessment

Definitive Lattice implementation: f6c1663

The implementation introduces two new packages across ten files, with 4,225 insertions.

A. Distributed Registry

Assessment: GREEN

The internal/distregistry implementation provides:

Closed eleven-field registry records.
SHA-256 integrity digests.
Governed publication.
Explicit expiry, withdrawal and revocation.
Deterministic resolution states.
Version-aware synchronisation.
Duplicate suppression.
Stale-revision rejection.
Conflict quarantine.
Terminal revocation protection.
Storage isolation.

The important architectural achievement is that registry discovery does not confer execution authority.

This preserves the separation between discovering a capability and receiving permission to exercise it.

The implementation also preserves the existing governed meaning register and Registry Seam rather than attempting to replace them.

B. Three-node PoC Mesh

Assessment: GREEN

The internal/mesh implementation demonstrates:

Three independently identified nodes.
Separate identity, trust, registry and audit roots.
Distinct credentials.
Explicit peer enrolment.
Authenticated HTTP exchanges over loopback.
Unknown-peer refusal.
Revoked-peer refusal.
Trust-expiry enforcement.
Cross-node registry exchange.
Node withdrawal.
Partition and recovery testing.

The real HTTP boundary is important. This is stronger evidence than an entirely mocked distributed-system implementation.

The accepted F18-3 service remains unchanged and loopback-only.

C. Distributed authority

Assessment: GREEN

The evidence demonstrates that distributed operations retain:

Authenticated caller identity.
Receiving-node trust evaluation.
Valid delegation where required.
Credential-scope restrictions.
Local governance evaluation.
Resource-policy enforcement.
Attributable outcomes.

A remote registry entry cannot override local governance.

A service credential cannot independently impersonate a user.

These are fundamental security requirements, and the negative-test evidence supports their implementation.

3. ADR conformance review

The D1 addendum evaluates ADR-0151 through ADR-0159.

I accept the reported semantic conformance for the bounded F18-4 implementation.

However, five observations deserve preservation.

Observation	Authority determination
O-1: FF failure vocabulary represented through ET1/ET2 and closed outcomes	Accept semantic equivalence within F18-4
O-2: Provenance distributed between registry records and execution-boundary evidence	Accept; deeper provenance enrichment carried
O-3: Discovery returns declared-state metadata rather than the full doctrine-side candidate-reference pipeline	Accept bounded implementation
O-4: JSON-over-loopback Mesh transport is implementation-class	Accept; not a production federation protocol
O-5: Peer enrolment is explicit and governed	Accept

These observations do not require reopening F18-4.

They must not disappear from successor planning.

4. Security review: two important qualifications

The threat-model evidence is sufficient for PoC acceptance, but I would not adopt the summary's blanket LOW-risk characterization without qualification.

TM4-08: Cross-node principal confusion

The detailed D1 threat model records MEDIUM residual risk, with node-qualification formalisation reserved for successor work.

The later D7 summary reports LOW.

TM4-10: Partition-induced stale trust

D1 also records MEDIUM residual risk, acknowledging inherent distributed revocation lag.

The later D7 summary reports LOW.

These are not necessarily implementation failures.

They are, however, inconsistent residual-risk dispositions within the same evidence package.

Authority adjudication

For F18-4 closure:

TM4-08: MEDIUM / CARRIED
TM4-10: MEDIUM / CARRIED
Remaining threats: LOW as evidenced.
No unresolved HIGH or CRITICAL risk identified on the implemented PoC surfaces.

The earlier, more conservative assessment governs until a documented reassessment justifies reduction.

Zed shall record this reconciliation additively.

F18-4 GREEN remains valid because its acceptance rule prohibits unresolved HIGH/CRITICAL risk, not all MEDIUM residual risk.

5. Additional security observation

The registry's SHA-256 digest provides integrity checking against accidental or unauthorised modification of the record contents relative to its digest.

It does not, by itself, establish the publisher's cryptographic authenticity.

That guarantee depends on the surrounding authenticated transport, peer identity binding, trust evaluation and governance controls.

The submitted implementation uses those surrounding controls.

This is acceptable for the isolated PoC, but F18-5 must explicitly test that record integrity is never confused with publisher authentication.

No production authenticity guarantee is inferred from the digest alone.

6. Regression acceptance

The full regression evidence is consistent.

Metric	F18-3 baseline	F18-4 result
Top-level tests	1,922	1,988
Passed	1,918	1,984
Failed	1	1
Skipped	3	3
Subtests passed	1,657	1,657

All 66 additional top-level tests are attributed to the new registry and Mesh packages.

The sole remaining failure is:

TestAbsenceGoldenEstate

It remains the standing AB-3 exclusion-plane failure.

Disposition: CARRIED / NOT WAIVED.

The three live-LLM skips and two pre-existing formatting deviations also remain attributed.

7. Preservation and governance

Assessment: GREEN

The reported preservation evidence establishes:

Lattice implementation commit f6c1663.
Chorais evidence commit f0a23b44.
No remote push.
Exact per-path staging.
Thirteen standing pauses unchanged.
Protected surfaces unchanged.
Existing F18-1, F18-2 and F18-3 foundations preserved.
Historical RED evidence preserved.
Pre-existing scratch untouched.

The three flagged external-provenance *ALL_DELIVERABLES.md aggregates remain reserved for separate adjudication.

8. F18-5 successor requirements

The next milestone should be F18-5 Integrated Acceptance, not an unbounded expansion of distributed functionality.

F18-5 should verify the complete security and execution chain across F18-1 through F18-4.

I recommend making the following mandatory.

Priority	F18-5 obligation
P0	End-to-end identity → credential → trust → delegation → governance → execution → attribution
P0	Cross-node revocation and recovery under realistic failure injection
P0	Verify no authority creation through registry discovery or Mesh membership
P0	Verify SHA-256 record integrity is not mistaken for publisher authentication
P0	Reconcile TM4-08 and TM4-10 residual-risk evidence
P0	Preserve WS-B-3 refusal precedence across the integrated system
P1	Test complete provenance reconstruction across nodes
P1	Test concurrent synchronisation, duplicate delivery and conflict quarantine
P1	Reconcile the F18-3/F18-4 acceptance and regression baselines
P1	Produce an explicit production-readiness exclusion ledger

F18-5 must not silently expand into:

Production federation.
Public-network deployment.
Automated anti-entropy scheduling.
New conflict-merge algorithms.
OAuth/OIDC infrastructure.
New Chord or Engram semantics.
Changes to protected ADRs or authority contracts.

9. Recording instructions

Zed shall:

Record this Authority review verbatim.
Mark F18-4 ACCEPTED GREEN / CLOSED.
Record f6c1663 as the definitive implementation.
Preserve the original milestone return.
Reconcile TM4-08 and TM4-10 to MEDIUM/CARRIED.
Preserve all five ADR conformance observations.
Record the SHA-256 authenticity distinction.
Record F18-5 successor obligations.
Preserve all standing qualifications.
Use exact per-path staging.
Preserve scratch.
Commit locally only.
Perform no remote push.
STOP pending F18-5 issuance.

No additional product implementation is authorised by this review.

Final Authority Disposition
Component	Status
F18-0 Architecture	ACCEPTED GREEN
F18-1 Identity Foundation	ACCEPTED GREEN
CLI/CI-1	ACCEPTED GREEN
F18-2 Delegation and Trust Fabric	ACCEPTED GREEN / CLOSED
F18-3 Secure Service Foundation	ACCEPTED GREEN / CLOSED
CLI/CI-2	ACCEPTED / CLOSED
F18-4 Distributed Registry and PoC Mesh	ACCEPTED GREEN / CLOSED
F18-5 Integrated Acceptance	NOT RELEASED
ECOS-G	NOT OPENED / NOT CHARTERED
Thirteen standing pauses	UNLIFTED
Standing AB-3 failure	CARRIED / NOT WAIVED

Authority decision

F18-4: GREEN / ACCEPTED / CLOSED.

TM4-08 AND TM4-10: MEDIUM / CARRIED.

DISTRIBUTED REGISTRY AND THREE-NODE POC MESH: ACCEPTED FOR THE COMMISSIONED SCOPE.

PRODUCTION FEDERATION AND EXTERNAL EXPOSURE: NOT AUTHORISED.

F18-5: NEXT CONTROLLED MILESTONE / RELEASE RESERVED.

The central architectural result is sound: the distributed registry and Mesh can exchange information and execute governed operations without allowing distribution itself to manufacture authority.

The next task is to demonstrate that this remains true across the fully integrated system.

Signed: figurativelycthulhu

Review rationale

The milestone has sufficient executed evidence for GREEN acceptance. The two residual-risk inconsistencies warrant explicit correction, but neither invalidates the bounded implementation or its security-negative tests.

Accepting F18-4 while carrying those qualifications into F18-5 preserves both implementation progress and governance accuracy.

---

END OF VERBATIM RECORD.
