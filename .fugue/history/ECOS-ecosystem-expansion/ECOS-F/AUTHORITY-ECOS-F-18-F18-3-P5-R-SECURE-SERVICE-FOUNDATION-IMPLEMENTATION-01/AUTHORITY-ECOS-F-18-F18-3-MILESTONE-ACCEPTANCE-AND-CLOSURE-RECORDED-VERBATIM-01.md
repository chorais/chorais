# F18-3 MILESTONE ACCEPTANCE AND CLOSURE — RECORDED VERBATIM (2026-12-24)

Record of: Authority Instrument 1 **AUTHORITY-ECOS-F-18-F18-3-MILESTONE-ACCEPTANCE-AND-CLOSURE-01** (ISSUED / OPERATIVE), received this session and transcribed below verbatim and complete. It is part of the "ECOS-F:18 Authority Package — F18-3 GREEN Acceptance and F18-4 Direct Implementation Release" whose companion F18-4 instruments are recorded at `ECOS-F/AUTHORITY-ECOS-F-18-F18-4-DISTRIBUTED-REGISTRY-AND-POC-MESH-DIRECT-IMPLEMENTATION-COMMISSION-01/`. The F18-3 test-matrix count reconciliation directed by §1.1 is executed additively at `F18-3-TEST-MATRIX-COUNT-RECONCILIATION-ADDENDUM-01.md` (same directory); the original milestone return is preserved unmodified.

---

# INSTRUMENT 1 — AUTHORITY-ECOS-F-18-F18-3-MILESTONE-ACCEPTANCE-AND-CLOSURE-01 (VERBATIM)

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

INSTRUMENT 1
AUTHORITY-ECOS-F-18-F18-3-MILESTONE-ACCEPTANCE-AND-CLOSURE-01

Status: ISSUED / OPERATIVE

Disposition: F18-3 ACCEPTED GREEN / CLI-CI-2 ACCEPTED / F18-3 CLOSED / F18-4 SUCCESSOR AUTHORISED UNDER INSTRUMENT 2

1. Authority determination

The Authority accepts the F18-3 milestone return submitted under:

AUTHORITY-ECOS-F-18-F18-3-P5-R-SECURE-SERVICE-FOUNDATION-IMPLEMENTATION-01

Together with its issued acceptance checklist and test matrix.

The Authority determines that the reported evidence satisfies the F18-3 implementation commission.

Acceptance of record
Requirement	Determination
F18-3 acceptance gates	20/20 PASS
Implementation checklist	44/44 PASS
Test matrix	46/46 PASS, as reported
Implementation stages	F18-3.0 through F18-3.5 complete
New unexplained regressions	Zero
Security-negative tests weakened	Zero
Protected-surface violations	Zero
Material-conflict STOP conditions	None reported

F18-3 is ACCEPTED GREEN and CLOSED.

The acceptance is based on the submitted implementation and evidence record, not an independent re-execution of the test suite.

1.1 Test-matrix reconciliation

The Authority notes an arithmetic discrepancy in the return.

The reported populations are:

Population	Reported cases
ADM	9
SVC	6
DEX	6
EFF	4
ATTR	4
INT	6
SEC3	8
REG3	6
Enumerated total	49

The return states 46/46 PASS, while the population counts sum to 49. The ADM row also lists eight identifiers while reporting nine cases.

This is a recording inconsistency, not evidence of a failing security test.

Authority direction: Zed shall reconcile the canonical matrix inventory against the executed evidence during F18-3 closure recording. Preserve the original return and record the correction additively. Do not invent or discard tests to force a count.

If reconciliation reveals an unexecuted mandatory security test, STOP and return the discrepancy for Authority adjudication. The acceptance does not waive missing mandatory evidence.

2. Accepted implementation

Lattice implementation: 5ebd1e5
Chorais evidence: 542d1bcc

The Authority accepts the following capabilities:

2.1 Secure service admission
Fail-closed authenticated admission.
Loopback-only binding.
Non-loopback binding refusal.
Typed unauthenticated refusal envelopes.
Separation of authentication-stage 401 and authorisation-stage 403 outcomes.
No implicit privileged service admission.
2.2 Identity and credentials
F18-1 credential verification integrated with the service.
Corrected PasswordVerificationResult contract preserved.
Credential expiry, revocation and principal suspension enforced.
No unauthorised modification to accepted identity foundations.
2.3 Delegation and Trust Fabric
F18-2 direct and delegated execution semantics preserved.
Service credentials cannot independently impersonate users.
Delegation and trust revocation effective on subsequent requests.
Request-scoped effective-authority evaluation.
WS-B-3 governance refusal precedence preserved.
2.4 Attribution and security evidence
Complete service execution attribution.
Secret-free service responses.
Secret-free audit evidence.
Secret-free CLI output.
No new external authentication dependency.

These capabilities are accepted for the implemented local service boundary.

They do not establish production external-network readiness.

3. CLI/CI-2 acceptance

The Authority formally accepts the discharge of:

Obligation	Evidence	Determination
TS-15	INT-01, real authenticated CLI-to-service execution	PASS / CLOSED
CLI-T02	INT-02, explicit profile required for protected service commands	PASS / CLOSED
R-CLI1-4	Boundary reassessment and loopback enforcement	ACCEPTED FOR IMPLEMENTED SURFACE

CLI/CI-2 is accepted as completed within F18-3.

No further standalone CLI/CI-2 implementation milestone is required to discharge these obligations.

However, this acceptance does not certify operational CI-platform controls that remain specification-bound.

Those controls remain prerequisites to future CI adoption.

4. Regression acceptance

The Authority accepts the reported full regression:

Metric	Result
Top-level tests	1,922
Passed	1,918
Failed	1
Skipped	3
Subtests passed	1,657
New unexplained failures	0

The sole remaining failure is:

TestAbsenceGoldenEstate

It remains attributed to the standing AB-3 exclusion-plane condition.

Binding qualification

The AB-3 failure remains CARRIED / NOT WAIVED.

F18-3 GREEN does not represent an entirely passing full test suite.

The two pre-existing formatting deviations also remain attributed and outside this milestone's implementation scope.

5. Preservation acceptance

The Authority accepts the reported preservation state:

Thirteen standing pauses remain UNLIFTED.
Protected ADRs, pins and test-result surfaces remain unchanged.
WS-B-3 authority contracts remain unchanged.
F18-1 and F18-2 accepted product foundations remain intact.
Historical F18-2 RED evidence remains preserved.
Pre-existing scratch remains untouched.
Both repository lanes contain no outstanding tracked modifications.
No remote push occurred.

The three flagged external-provenance *ALL_DELIVERABLES.md aggregates remain outside the accepted recording chain pending separate adjudication.

6. F18-3 closure recording

Zed shall:

Record this instrument verbatim.
Mark F18-3 ACCEPTED GREEN / CLOSED.
Mark CLI/CI-2 ACCEPTED / OBLIGATIONS DISCHARGED.
Record 5ebd1e5 as the definitive F18-3 implementation commit.
Preserve 542d1bcc as the milestone evidence commit.
Reconcile the test-matrix count discrepancy without rewriting historical evidence.
Preserve the standing AB-3 qualification.
Record F18-4 as authorised under Instrument 2.
Use exact per-path staging.
Preserve existing scratch.
Commit locally only.
Perform no remote push.

F18-3 closure does not require another Authority review before F18-4 begins.

Signed: figurativelycthulhu

---

RECORDING NOTE (executor, additive): transcribed verbatim and complete; nothing above modified. Companion instruments 2–5 recorded at `ECOS-F/AUTHORITY-ECOS-F-18-F18-4-DISTRIBUTED-REGISTRY-AND-POC-MESH-DIRECT-IMPLEMENTATION-COMMISSION-01/`. The §1.1 reconciliation direction is executed at `F18-3-TEST-MATRIX-COUNT-RECONCILIATION-ADDENDUM-01.md` in this directory — reconciliation result: 46/46 canonical cases evidenced; NO unexecuted mandatory security test; NO STOP.
