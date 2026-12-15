# AUTHORITY-CHORAIS-MVP-ER-01-WS5A-P5-STRUCTURAL-FINDINGS-AND-CORRECTIVE-DIRECTION-01

Authority Disposition: P5 Acceptance, Structural Findings Adjudication and Narrow Bootstrap Persona-Executor Correction

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: CHORAIS-MVP-ER-01-WS-5
Phase: WS5-A, Canonical Single-Persona Execution
Classification: Authority acceptance, structural adjudication and bounded corrective implementation
Status: DRAFT FOR AUTHORITY ISSUE

Governing instruments:

AUTHORITY-CHORAIS-MVP-ER-01-WS5-A-PERSONA-EXECUTION-REALISATION-01
AUTHORITY-CHORAIS-MVP-ER-01-WS5A-CERTIFIED-SURFACE-AND-DREQ1-DISPOSITION-01
AUTHORITY-CHORAIS-MVP-ER-01-WS5A-PROVIDER-RESOLUTION-AND-MATERIALISATION-IMPLEMENTATION-01
WS5-A2-P-PROVIDER-AND-MATERIALISATION-01

Evidence: PRM-D1..D14, P4 preservation assessment and P5 consolidated Authority return.

1. Purpose

The Authority determines:

Acceptance of the completed WS5-A Phase P5 assessment.
Disposition of structural findings SF-1..SF-4.
Treatment of residual concerns RC-WS5A-P-1..4.
Authorisation of the minimum bootstrap persona-executor correction.
Required literal CLI and provider-resolution conformance.
Documentation and preservation obligations.
Conditions for final XM8 re-freeze and WS5-A acceptance.

No general architectural expansion is authorised.

2. P5 Evidence Acceptance

The Authority ACCEPTS PRM-D1..D14 AS A COMPLETED ASSESSMENT PACKAGE.

The Executor reports:

Acceptance population	Determination
P5-01..P5-12	12/12 PASS
PR-01..PR-16	PASS
PM-01..PM-20	PASS, PM-12 qualified
CS5-01..CS5-12	PASS
PA-04	QUALIFIED
PA-16	QUALIFIED
T1	QUALIFIED
T10	PARTIAL
WS5-A11	PENDING
XM8	Two authorised discrepancies
Completion recommendation	PASS WITH RESIDUAL CONCERNS

These classifications SHALL remain individually traceable.

Acceptance of the assessment does not constitute acceptance or closure of WS5-A implementation.

3. SF-1: Provider Authorability
Determination: ACCEPT AS A DOCUMENTED LIMITATION

The Authority accepts that the existing Chord authoring vocabulary does not establish general provider/model authorability.

The accepted WS5-A implementation MAY use:

An explicitly injected provider through an authorised execution interface.
An accepted execution-context configuration.
An accepted governed default.

However:

Runtime provider injection SHALL NOT be represented as Chord-authored provider selection.
Unsupported provider/model fields SHALL NOT be silently accepted.
No new Chord syntax is authorised.
Actual resolved provider identity SHALL remain attributable.
Provider governance SHALL remain effective.

SF-1: ACCEPTED WITH AUTHORABILITY LIMITATION.

The limitation SHALL remain linked to RC-WS5A-P-1.

4. SF-2: Governance Metadata Behaviour
Determination: ACCEPT EXISTING BEHAVIOUR WITH RECORDED RESIDUAL

The Authority accepts the reported governanceMetadata camelCase/InitVar behaviour as an existing implementation characteristic for the bounded WS5-A scope.

The Executor SHALL preserve the distinction between:

Metadata supplied to the execution context.
Metadata consumed by governance admission.
Metadata merely accepted by a constructor.
Metadata actually affecting execution.

Mandatory safeguard

Constructor acceptance alone SHALL NOT be treated as proof that governance metadata has been applied.

Zed SHALL demonstrate that the admission consumer receives and enforces the intended metadata.

No general InitVar redesign or governance-metadata normalisation is authorised.

SF-2: ACCEPTED AS RECORDED BEHAVIOUR, SUBJECT TO CONSUMER-LEVEL EVIDENCE.

Any remaining silent-no-op concern SHALL remain attributable under RC-WS5A-P-4.

5. SF-3: Refusal Metadata and Bootstrap Injection
5.1 SF-3(a): Refusal metadata shape
Determination: ACCEPT, NO CORRECTION REQUIRED

The Authority accepts the existing refusal metadata representation for WS5-A.

The Executor SHALL preserve:

Governance refusal classification.
X9.E002 where applicable.
Attribution to the executing persona and stage.
Prevention of prohibited provider execution.
Prevention of successful output publication following refusal.

No new refusal schema or diagnostic mechanism is authorised.

The separate ECOS-J refusal-diagnostic concern remains under its existing ownership.

SF-3(a): ACCEPTED.

5.2 SF-3(b): Canonical bootstrap injection
Determination: NARROW CORRECTION AUTHORISED

The Authority authorises the smallest necessary correction to the canonical bootstrap execution pathway.

Primary permitted surface:

chord/bootstrap/run_chord.py

Identified location: Existing DefaultStageExecutor construction around lines 808–815, subject to current-source verification.

Required correction

The bootstrap pathway SHALL supply the existing persona-execution dependency to the canonical stage executor using the accepted injection contract.

The correction SHALL:

Reuse the existing PersonaExecutor.
Preserve the existing runtime execution spine.
Preserve provider injection and admission.
Preserve authored persona identity and cognition carriage.
Avoid introducing a second persona executor.
Avoid a new provider resolver.
Preserve existing execution behaviour for non-persona stages.
Preserve the existing frozen API contract.

Scope limitation

The Authority authorises only the minimum dependency-wiring change necessary for the accepted persona-dispatch path.

The Executor SHALL verify the current source before editing.

If the correction requires additional certified surfaces, new constructor contracts, frozen API modifications or broader runtime restructuring, Zed SHALL stop and return for Authority adjudication.

SF-3(b): CORRECTION AUTHORISED.

6. SF-4: WS-3 Field-Keyed References and PA-16
Determination: QUALIFICATION RETAINED PENDING REVALIDATION

The Authority does not promote PA-16 to PASS.

Following the SF-3(b) correction, Zed SHALL demonstrate that a downstream stage consumes the actual persona result through the accepted WS-3 binding model.

Mandatory tests

SF4-T1: Persona execution produces an attributable stage result.

SF4-T2: The result is available through the accepted stages. reference domain.

SF4-T3: Field-keyed references resolve according to the existing WS-3 contract.

SF4-T4: Downstream execution consumes the resolved value.

SF4-T5: Declared composition output presents the expected value.

SF4-T6: No persona-specific namespace or second resolver is introduced.

SF4-T7: Missing fields fail explicitly.

SF4-T8: Governance-refused results cannot be consumed as successful values.

Acceptance

PA-16 MAY be recommended for PASS only after successful literal CLI conformance.

SF-4: RETURN FOR BOUNDED REVALIDATION.

7. Residual Concern Dispositions

The Authority adopts the following treatment.

Concern	Determination
RC-WS5A-P-1	REMAIN OPEN, provider/model authorability
RC-WS5A-P-2	REMAIN OPEN, narrowed to its outstanding authorability limitation
RC-WS5A-P-3	REMAIN OPEN, CIET-owned IOValidator integration
RC-WS5A-P-4	WS5-A-specific aspect SATISFIED; remaining SF-2 concern preserved

The Executor SHALL preserve the exact authoritative descriptions and existing ownership of all four concerns.

No concern is closed, merged or reassigned by this disposition.

Future treatment

Any proposed closure or transfer SHALL require its applicable Authority and FCQR procedure.

8. Corrective Acceptance Gates

The following gates are mandatory before requesting final WS5-A implementation acceptance.

Gate	Required outcome
COR-01	Exact bootstrap constructor site verified
COR-02	Only authorised implementation surfaces modified
COR-03	Existing PersonaExecutor dependency supplied
COR-04	Literal chorais run executes the authored persona
COR-05	Correct provider instance reaches cognition
COR-06	Actual provider identity attributable
COR-07	Governance admission exercised
COR-08	Refusal prevents prohibited execution
COR-09	Authored identity/version preserved
COR-10	Supported cognition configuration preserved
COR-11	Persona result enters generic WS-3 binding
COR-12	PA-16 downstream consumption demonstrated
COR-13	CLI text/JSON output conformance
COR-14	Existing non-persona execution unaffected
COR-15	Determinism and replay preserved
COR-16	No new unexplained regression
COR-17	XM8 drift fully attributed
COR-18	No grammar/parser modification

Evidence requirement

COR-04, COR-05, COR-07, COR-11 and COR-12 SHALL be demonstrated through actual canonical execution, not component-level tests alone.

9. Regression and Preservation

The Executor SHALL establish the post-correction baseline.

Required validation
Persona-focused tests.
Provider-resolution tests.
Materialisation tests.
Governance refusal tests.
WS-3 binding tests.
CLI subprocess tests.
Chord sanity.
Golden/dark regression.
Full unit regression.
XM8 lockdown.

XM8 preservation

The current P4 re-freeze proposal contains two digest replacements and no membership change.

Zed SHALL:

Recompute all affected digests after correction.
Determine whether run_chord.py is pinned.
Reconcile any additional authorised drift.
Preserve the original two-entry attribution chains.
Update the proposed re-freeze diff only where justified.
Stop on unexplained drift.

No manifest modification is authorised by this disposition.

The re-freeze request SHALL represent the final corrected implementation baseline.

10. Documentation Acceptance

The Authority authorises preparation of WS5-A documentation-designator evidence.

Zed SHALL:

Reconcile proposed designators against current documentation matrices.
Preserve stable existing identifiers.
Record supported persona-execution examples.
Preserve provider-authorability limitations.
Distinguish R4 execution evidence from R5 end-user evidence.
Keep DOC-WT-006 and DOC-TUT-009 EVIDENCE-PENDING until their acceptance requirements are met.
Avoid citing the legacy persona-compatibility example as WS5-A implementation proof.

Additive documentation-matrix changes SHALL follow their established approval requirements.

No full tutorial generation is authorised.

11. WS5-A Completion Recommendation

Following correction and revalidation, Zed SHALL return:

COR-01..COR-18 results.
Updated PA-16 and T1 classifications.
Updated WS5-A1..A11 gate matrix.
Provider-resolution and materialisation evidence.
SF-1..SF-4 disposition compliance.
RC-WS5A-P-1..4 preservation evidence.
Documentation readiness.
Final XM8 re-freeze proposal.
WS5-B dependency and readiness summary.
Recommended WS5-A acceptance classification.

The Executor SHALL recommend one of:

PASS
PASS WITH RESIDUAL CONCERNS
RETURN FOR CORRECTION
BLOCKED

The Executor SHALL NOT self-certify WS5-A closure.

12. Continuing Restrictions

The Authority confirms:

All thirteen standing pauses remain in force.
R-17 remains OPEN and phased.
C-7b remains OPEN for WS5-B reconsideration.
D-REQ-1 remains administratively CLOSED.
WS-3 C-8a/C-8b qualifications remain binding.
CIET-owned validation remains separately governed.
Cluster cognition and consensus remain excluded.
WS5-B remains unopened.
WS-6 remains unopened.
Runtime Resilience remains separately commissioned.
No remote Git push is authorised.

13. Recording Direction

Zed SHALL:

Record this disposition verbatim in programme history.
Append the Authority adjudications to the tranche session log.
Update active-tranche Working State additively.
Preserve PRM-D1..D14 and P4 evidence unchanged.
Execute only the authorised SF-3(b) correction.
Run COR-01..COR-18 and applicable existing tests.
Reconcile PA-16, T1 and WS5-A11.
Update the XM8 re-freeze preparation package if required.
Return the corrective completion evidence.
Await separate Authority permission before re-freeze execution or WS5-A closure.

No new .fugue/work/ population is authorised.

14. Final Authority Determination

D-1: PRM-D1..D14 are ACCEPTED AS A COMPLETED P5 ASSESSMENT.

D-2: SF-1 is ACCEPTED WITH AUTHORABILITY LIMITATION.

D-3: SF-2 is ACCEPTED WITH CONSUMER-LEVEL EVIDENCE REQUIRED.

D-4: SF-3(a) is ACCEPTED WITHOUT CORRECTION.

D-5: SF-3(b) is AUTHORISED FOR NARROW BOOTSTRAP CORRECTION.

D-6: SF-4 remains QUALIFIED PENDING LITERAL CLI REVALIDATION.

D-7: RC-WS5A-P-1..4 remain preserved under their recorded dispositions.

D-8: COR-01..COR-18 are MANDATORY.

D-9: XM8 re-freeze execution remains RESERVED.

D-10: WS5-A completion and closure remain AUTHORITY-RESERVED.

D-11: WS5-B and WS-6 remain UNOPENED.

D-12: No additional architectural or provider authority is granted.

Sign-off

Authority: figurativelycthulhu
Disposition: ACCEPT P5 AND AUTHORISE NARROW SF-3(b) CORRECTION
Implementation: BOOTSTRAP PERSONA-EXECUTOR INJECTION ONLY
Structural findings: ADJUDICATED WITH CONDITIONS
XM8 re-freeze: NOT YET AUTHORISED
WS5-A closure: RESERVED
Remote push: NOT AUTHORISED

End of Authority Disposition.
