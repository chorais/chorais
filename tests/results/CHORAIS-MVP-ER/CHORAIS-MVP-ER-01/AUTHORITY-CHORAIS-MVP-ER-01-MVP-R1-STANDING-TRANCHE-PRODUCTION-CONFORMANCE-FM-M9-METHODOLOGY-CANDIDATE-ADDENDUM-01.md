AUTHORITY-CHORAIS-MVP-ER-01-MVP-R1-STANDING-TRANCHE-PRODUCTION-CONFORMANCE-FM-M9-METHODOLOGY-CANDIDATE-ADDENDUM-01
Proposed Fugue FM-M9: Role-Appropriate Production-Surface Conformance and Safe Exposure

Authority: figurativelycthulhu
Executor: Zed
Classification: Additive governance amendment and methodology-assessment direction
Parent instrument: AUTHORITY-CHORAIS-MVP-ER-01-MVP-R1-CLI-RECORDED-REPLAY-CONTRACT-RECONCILIATION-AND-IMPLEMENTATION-COMMISSION-01, Part II
Status: DRAFT FOR AUTHORITY ISSUE

1. Purpose

The Authority directs Zed to assess whether the standing tranche production-surface conformance requirement should become a permanent component of Fugue methodology, provisionally designated FM-M9.

The proposed principle is:

A capability SHALL NOT be represented as fully delivered merely because its implementation and acceptance tests pass, where an authorised user would reasonably expect to exercise that capability through a production interface.

Production conformance SHALL be assessed against the intended user, deployment environment, supported interface and applicable governance constraints.

This requirement SHALL NOT create an automatic obligation to expose internal, privileged, unsafe, deferred or test-only functionality.

FM-M9 is a proposed methodology designation. Its final numbering, scope and adoption remain subject to separate Authority ratification.

2. Role-Appropriate Production Surfaces

Production conformance SHALL NOT be limited to command-line interfaces.

The appropriate interface depends on the intended capability and user population.

Intended user	Potential production surface
End user	Web application, desktop interface, mobile application or CLI
Developer	CLI, SDK, API, IDE integration or development tooling
Administrator	Governed administration interface, API or CLI
Operator	Operational console, observability interface or authorised automation
Service/integration	Authenticated API, event interface or service contract
Internal subsystem	Approved internal runtime interface, where no direct user invocation is intended
Binding principle

A capability SHALL be evaluated against the interface through which its intended authorised user would reasonably expect to invoke it.

A web-first project need not expose every capability through a CLI.

A developer-oriented project need not provide a graphical interface.

An internal runtime capability need not be exposed directly to users.

Production conformance means appropriate authorised reachability, not universal accessibility.

3. No Automatic Exposure

The Authority establishes an explicit prohibition:

An Executor SHALL NOT automatically expose functionality through a CLI, web frontend, API, SDK or other production interface merely because the functionality exists or its tests pass.

Production-surface reconciliation is an assessment obligation, not independent implementation authority.

Any new exposure requires the applicable:

Product-scope authority.
Security review.
Governance admission.
Authentication and authorisation controls.
Certified-surface permission.
Regression and acceptance evidence.
Standing-pause compliance.

No agent may weaken the accepted security or governance posture to satisfy a production-conformance gate.

4. Explicit Exceptions

The proposed FM-M9 contract SHALL recognise the following legitimate exceptions.

Exception	Required treatment
Security-sensitive functionality	Retain restricted exposure; document the threat or control
Governance weakening	Prohibit exposure that bypasses admission, refusal or policy enforcement
Platform vulnerability	Withhold exposure until the relevant vulnerability is addressed or mitigated
Privileged administration	Restrict to authorised roles and interfaces
Internal implementation detail	Demonstrate integration through its intended internal consumer
Negative-path or dark-test capability	Preserve as a test; do not expose prohibited behaviour
Future downstream dependency	Record the dependency and successor owner
Intentionally deferred capability	Preserve its approved deferred status
Unsupported platform or deployment	Record the supported-platform boundary
Experimental or test-only functionality	Retain test-only status unless separately promoted
Exception evidence

Every exception SHALL identify:

Capability.
Intended user or consumer.
Reason production exposure is inappropriate or unavailable.
Applicable security, governance or platform restriction.
Supporting evidence.
Current acceptance classification.
Responsible owner.
Required successor action, if any.
Review trigger.
Authority disposition.

An exception must be justified, not assumed.

5. In-Tranche Remediation

The Authority recognises that a tranche may contain workstreams specifically intended to resolve security, governance or platform limitations.

Such workstreams MAY enable later production exposure.

Examples include:

Authentication and authorisation implementation.
Governance-admission integration.
Vulnerability remediation.
Secure provider binding.
Privileged administration controls.
Production replay integration.
API or frontend integration.
Mandatory sequence
Identify the restriction.
Establish the responsible workstream.
Implement the authorised control.
Verify security and governance.
Reassess production reachability.
Execute role-appropriate production acceptance.
Record the resulting disposition.

A remediation workstream does not automatically lift the restriction it addresses.

The relevant Authority must accept the control and authorise the resulting exposure.

6. Proposed FM-M9 Acceptance Principle

At tranche completion, Zed SHALL reconcile each accepted capability against five questions:

Gate	Required question
FM9-01	What functionality was accepted as delivered?
FM9-02	Who is reasonably expected to invoke or consume it?
FM9-03	Which authorised production surface provides that capability?
FM9-04	Does executable evidence demonstrate the expected behaviour through that surface?
FM9-05	If not, is there an explicit, evidence-backed Authority disposition?
Permitted outcomes
PRODUCTION-CONFORMANT
INTERNAL-CONFORMANT
RESTRICTED BY DESIGN
AUTHORISED DOWNSTREAM DEPENDENCY
TEST-ONLY BY DESIGN
PRODUCTION GAP
CONTRACT CONFLICT
Completion rule

A tranche SHALL NOT claim unqualified production completion while a reasonably expected user-facing capability remains a PRODUCTION GAP or CONTRACT CONFLICT without an accepted disposition.

Restricted, internal, deferred and test-only capabilities SHALL retain their honest classifications.

7. Golden, Dark and Test-Only Evidence

The Authority confirms:

Golden and dark tests remain essential acceptance mechanisms.

However:

A golden test does not automatically prove production reachability.
A dark test does not create an obligation to expose prohibited behaviour.
A mock test does not prove live-provider integration.
A component test does not prove end-user invocation.
A production test must not bypass governance merely to succeed.
Specific safeguard

Some tests SHALL remain tests.

A negative-path fixture designed to prove that an operation is prohibited must not be converted into an accessible production feature.

FM-M9 SHALL preserve this distinction.

8. Methodology Adoption Assessment

Zed SHALL assess whether the proposed rule can be adopted generally across Fugue-managed projects.

Required assessment
Compatibility with existing FM-M7 execution.
Appropriate FM-M9 designation.
Tranche-completion checkpoint placement.
Applicability beyond Chorais.
Role-appropriate interface classification.
Security and governance exceptions.
Downstream-dependency treatment.
Golden/dark-test interpretation.
Required evidence templates.
Whether existing methodology instruments require amendment.
Required recommendation

Zed SHALL return one of:

ADOPT FM-M9
ADOPT WITH MODIFICATIONS
RETAIN AS CHORAIS-SPECIFIC
DEFER METHODOLOGY ADOPTION

No methodology-wide adoption occurs automatically through this addendum.

9. Continuing Authority Boundaries

This addendum SHALL NOT:

Open a new production interface.
Authorise CLI or web functionality.
Weaken security or governance.
Lift a standing pause.
Modify certified surfaces.
Close an FCQR concern.
Reclassify test-only functionality as delivered.
Open WS-LE.
Change XM8 membership.
Authorise remote push.
Rewrite historical acceptance evidence.

The existing MVP-R1 implementation commission remains otherwise unchanged.

10. Required Return

Zed SHALL append a short methodology assessment containing:

FM9-D01: General Applicability Assessment.

FM9-D02: Role-to-Production-Surface Matrix.

FM9-D03: Security, Governance and Platform Exception Contract.

FM9-D04: Tranche Completion Acceptance Template.

FM9-D05: Methodology Adoption Recommendation.

This assessment may be completed alongside MVP-R1 evidence recording.

It SHALL NOT delay authorised MVP-R1 implementation unless an actual security, governance or certified-surface conflict is discovered.

11. Authority Determinations

D-1: Role-appropriate production-surface conformance is ADOPTED AS A STANDING CHORAIS TRANCHE-COMPLETION PRINCIPLE.

D-2: FM-M9 is PROPOSED FOR GENERAL FUGUE METHODOLOGY ASSESSMENT.

D-3: Production conformance is not CLI-specific.

D-4: Intended user roles and authorised interfaces SHALL determine the required evidence.

D-5: No automatic production exposure is authorised.

D-6: Security, governance and platform restrictions SHALL take precedence over production-surface completion pressure.

D-7: Exceptions SHALL be explicit, evidenced and Authority-controlled.

D-8: In-tranche remediation MAY discharge an exception only after its controls are accepted.

D-9: Golden, dark, mock and test-only evidence SHALL retain their appropriate classifications.

D-10: A tranche SHALL NOT silently claim completion of functionality that its intended authorised users cannot reasonably exercise.

D-11: Methodology-wide FM-M9 adoption remains separately Authority-reserved.

D-12: No behavioural implementation, standing-pause change or remote push is authorised by this addendum.

Authority Sign-off

Authority: figurativelycthulhu

Disposition: ADOPT ROLE-APPROPRIATE TRANCHE PRODUCTION-CONFORMANCE PRINCIPLE; COMMISSION FM-M9 METHODOLOGY APPLICABILITY ASSESSMENT

Current tranche: STANDING REQUIREMENT
FM-M9: PROPOSED, NOT YET METHODOLOGY-RATIFIED
Production surfaces: ROLE-APPROPRIATE
Automatic exposure: PROHIBITED
Security/governance weakening: PROHIBITED
Evidence-backed exceptions: PERMITTED UNDER AUTHORITY
Remote push: NOT AUTHORISED

End of Addendum.

AUTHORITY-CHORAIS-MVP-ER-01-MVP-R1-STANDING-TRANCHE-PRODUCTION-CONFORMANCE-FM-M9-METHODOLOGY-CANDIDATE-ADDENDUM-01

Drafting rationale

This addendum makes the production-conformance principle broadly applicable without turning it into a demand that every tested feature become publicly accessible.

It distinguishes reasonable role-specific access from unsafe exposure, and explicitly allows security, governance, platform and downstream-dependency exceptions.

Most importantly, it prevents a tranche from claiming functionality as delivered when the intended authorised user has no reasonable way to exercise it, while preserving the right for internal, dark, negative-path and experimental capabilities to remain unexposed.
