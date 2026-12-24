# AUTHORITY-ECOS-F-18-F18-2-CORRECTIVE-ACCEPTANCE-AND-MILESTONE-CLOSURE-01 — RECORDED VERBATIM

> Status: ISSUED / OPERATIVE. Recorded verbatim and unmodified from the Authority transmission of 2026-12-24.
> Recording executor: Zed (FM-M7 Fugue-Fast). Recording commit: this recording commit (state lane: session-log Tranche-18 §15).
> Companion receipt: `AUTHORITY-ECOS-F-18-F18-2-CORRECTIVE-ACCEPTANCE-AND-MILESTONE-CLOSURE-RECEIPT-01.md`.

---

# Authority Review: ECOS-F:18 F18-2 Corrective Evidence and Final Milestone Acceptance

Instrument: AUTHORITY-ECOS-F-18-F18-2-CORRECTIVE-ACCEPTANCE-AND-MILESTONE-CLOSURE-01

Programme: ECOS, Ecosystem Expansion
Tranche: ECOS-F:18
Milestone: F18-2, Delegation and Trust Fabric
Authority: figurativelycthulhu
Executor: Zed (FM-M7 Fugue-Fast)

Status: ISSUED / OPERATIVE

Disposition: CORRECTIVE ACCEPTED GREEN / F18-2 ACCEPTED GREEN / MILESTONE CLOSED / F18-3 RELEASE RESERVED

1. Authority determination

The Authority ACCEPTS the corrective evidence return and formally closes F18-2 GREEN.

The previously identified F18-1 password-verification defect has been corrected within the expressly authorised scope.

The correction resolves the sole F18-2 acceptance blocker without weakening security-negative tests, modifying protected surfaces or introducing unexplained regressions.

Acceptance of record
Requirement	Final determination
PW-COR-01..12	12/12 PASS
PWX-01..12	12/12 PASS
SEC2-01	PASS / UNBLOCKED
F18-2-AC-01..20	20/20 PASS
CK-01..46	46/46 PASS
F18-2 test matrix	48/48 PASS
Unexplained regressions	Zero
Protected-surface violations	Zero
Security-negative tests weakened	Zero

The previous F18-2 RED disposition is superseded by GREEN acceptance.

The historical RED return remains preserved and must not be rewritten.

2. Password-verification correction accepted

Definitive implementation commit: dd87774

The Authority accepts the corrected VerifyPassword contract:

type PasswordVerificationResult struct {
    Verified    bool
    NeedsRehash bool
}

The following behaviours are now established:

Correct passwords verify under production-default Argon2id parameters.
Incorrect passwords are explicitly distinguished from successful verification.
Legacy verifier rehash requirements remain independently detectable.
Malformed verifiers produce typed failures.
Password reset verification succeeds under production defaults.
Existing F18-1 password tests remain valid.
SEC2-01 passes without reduced-work-factor substitution.

The correction is accepted as a bounded repair to the F18-1 security foundation, not a reopening of F18-1 implementation scope.

No further password-verification correction is required for F18-2 acceptance.

3. Regression adjudication

The Authority accepts the final regression evidence:

Result	Count
Top-level tests	1,881
Passed	1,877
Failed	1
Skipped	3
Subtests passed	1,657
New unexplained failures	0

The sole remaining failure is:

TestAbsenceGoldenEstate

Authority qualification

This failure remains:

Attributed to the standing AB-3 exclusion-plane condition.
Outside the authorised corrective scope.
Unwaived.
Carried into successor work under its existing governance constraints.

F18-2 GREEN does not constitute a waiver of the standing absence-gate failure.

The regression is accepted against the established baseline, not represented as an entirely passing full suite.

4. F18-2 implementation acceptance

The Authority accepts the combined implementation:

Component	Commit
Delegation and Trust Fabric	e6ed43b
Password-verification correction	dd87774

The accepted F18-2 foundation includes:

Governed delegation issuance, expiry and revocation.
Bounded delegation-chain validation.
Cycle detection and fail-closed chain evaluation.
Effective-authority intersection.
Direct versus delegated execution.
Calling-service and principal attribution.
Service, System, Trust Exchange, Lattice-to-Lattice and Provider Trust foundations.
Principal and service attestation.
Attributable trust decisions.
Credential and delegation invalidation.
Security-negative verification.

F18-2 is accepted as an implemented Trust Fabric foundation.

This acceptance does not certify production federation, network service exposure or distributed registry operations.

Those remain successor responsibilities.

5. Governance and preservation acceptance

The Authority accepts the recording chain:

Record	Commit
Original F18-2 implementation	e6ed43b
RED milestone recording	5888fa1d
Corrective instrument recording	d0541260
Corrective implementation	dd87774
Corrective evidence recording	13ae9b54

The following preservation conditions remain binding:

Thirteen standing pauses remain UNLIFTED.
Protected surfaces and pins remain unchanged.
Existing scratch remains preserved.
Historical RED evidence remains intact.
All commits remain local.
No remote push is authorised.

The two flagged external-provenance *ALL_DELIVERABLES.md aggregates remain untouched and reserved for separate Authority adjudication.

Their status is not changed by this acceptance.

6. Successor boundary

F18-2 is now available as an accepted dependency for F18-3.

The next implementation milestone is:

F18-3: P5-R Secure Service Foundation

F18-3 must consume the accepted:

F18-1 identity and credential foundations.
CLI/CI-1 profile and test-isolation foundation.
F18-2 delegation and Trust Fabric.
Corrected password-verification contract.
WS-B-3 governance authority.
MSS-01 through MSS-10.
Existing security refusal and provenance requirements.
Mandatory successor obligations

The F18-3 commission must explicitly address:

Authenticated service admission.
Service-principal authentication.
Delegated user execution.
Credential and delegation revocation at service boundaries.
Effective-authority enforcement.
Service trust and attestation.
Secure request attribution.
Secret-excluding operational evidence.
CLI/CI-2 authenticated integration.
TS-15 and CLI-T02 deferred acceptance.
R-CLI1-4 reassessment before authenticated service exposure.

These obligations are reserved for F18-3. They are not authorised for implementation by this disposition.

7. Recording instructions

Zed shall:

Record this Authority disposition verbatim.
Mark the corrective instrument EXECUTED / ACCEPTED GREEN.
Mark F18-2 ACCEPTED GREEN / CLOSED.
Record dd87774 as the definitive corrective implementation.
Preserve e6ed43b as the original F18-2 implementation commit.
Preserve the historical RED return and its material-conflict attribution.
Record SEC2-01, CK-34 and AC-13 as PASS / UNBLOCKED.
Preserve the standing TestAbsenceGoldenEstate qualification.
Update the session log, active-tranche record, tranche map and INDEX consistently.
Use exact per-path staging.
Preserve all pre-existing scratch.
Commit governance recording locally only.
Perform no remote push.
Make no additional Lattice implementation changes.
STOP pending the next Authority issuance.

This is a governance-recording authorisation only.

8. Final Authority Disposition
Programme component	Status
F18-0 Architecture	ACCEPTED GREEN
F18-1 Identity Foundation	ACCEPTED GREEN
CLI/CI-1 Security Foundation	ACCEPTED GREEN
F18-2 Delegation and Trust	ACCEPTED GREEN / CLOSED
F18-2 Password Correction	ACCEPTED GREEN / CLOSED
F18-3 P5-R Secure Service	NOT RELEASED
CLI/CI-2	RESERVED FOR F18-3
F18-4 Distributed Registry / PoC Mesh	NOT RELEASED
F18-5 Integrated Acceptance	NOT RELEASED
ECOS-G	NOT OPENED / NOT CHARTERED
Thirteen standing pauses	UNLIFTED
Final determination

F18-2: GREEN / ACCEPTED / CLOSED.

F18-1 PASSWORD-VERIFICATION DEFECT: CORRECTED AND ACCEPTED.

STANDING AB-3 FAILURE: CARRIED / NOT WAIVED.

F18-3: NEXT CANDIDATE / RELEASE RESERVED.

NO FURTHER PRODUCT IMPLEMENTATION AUTHORISED.

The Delegation and Trust Fabric foundation is now accepted. The next controlled decision is the F18-3 secure-service implementation commission, including the previously deferred CLI/CI-2 integration obligations.

Signed: figurativelycthulhu

Acceptance rationale

The corrective work resolved the exact defect that triggered the material-conflict STOP. All previously blocked acceptance evidence now passes, and the regression delta is fully attributed.

Closing F18-2 GREEN is therefore justified without expanding the milestone, waiving the standing absence-gate failure or prematurely authorising authenticated service exposure.
