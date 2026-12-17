# ADDENDUM WS5-B-CL-01

> Recorded VERBATIM in programme history by the Executor (Zed) under the §13 Recording Direction of the parent commission.
> Status at time of recording: DRAFT FOR AUTHORITY ISSUE, as delivered by the Authority.
> Parent commission: AUTHORITY-CHORAIS-MVP-ER-01-WS5B-CLOSURE-READINESS-AND-ACCEPTANCE-CHECKLIST-01

Authority Addendum: P4 Acceptance, PP-16 Closure, R-17/C-7b Reconciliation and Final Preservation Gates

Parent commission:
AUTHORITY-CHORAIS-MVP-ER-01-WS5B-CLOSURE-READINESS-AND-ACCEPTANCE-CHECKLIST-01

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: CHORAIS-MVP-ER-01-WS-5
Phase: WS5-B
Classification: Binding closure-assessment and evidence-acceptance addendum
Status: DRAFT FOR AUTHORITY ISSUE

1. Purpose

The Authority considers the completed P4 evidence package:

WS5B-P4-AUTHORED-END-TO-END-EVIDENCE-01.md

The Authority determines:

Acceptance of P4 authored end-to-end conformance.
Final disposition of PP16-F09.
Treatment of remaining persona-authorability qualifications.
R-17 original-scope reconciliation requirements.
C-7b closure-decision requirements.
Final regression and XM8 preservation conditions.
The boundary between WS5-B closure and WS5-C opening.
2. P4 Acceptance

The Authority ACCEPTS WS5-B P4 AS PASS.

The following evidence is accepted:

Population	Determination
P4-A01..P4-A20	20/20 PASS
E2E-B1..E2E-B6	ACCEPTED
PP16-F09	10/10 PASS
P4 conformance module	13/13 PASS
Targeted regression	89 PASS, zero failures
Chord sanity	155/155 PASS
XM8	Three authorised discrepancies
Unexplained drift	Zero

The accepted evidence includes literal CLI execution and canonical mirror-injection tests. Their respective evidence classifications SHALL remain distinguishable.

3. PP-16 Final Acceptance

The Authority ACCEPTS PP16-F09 AS PASS.

The accepted authored reference is:

${joins.J.participants.Ana.output}


The end-to-end fixture demonstrates:

Chord source parses and lowers.
Authored persona participants execute.
Join J records the eligible participant.
The existing WS3-B participant projection resolves the output field.
The existing WS-3 resolver returns the correct value.
The downstream Synthesist receives {"question": "mock-output"}.
The declared composition output publishes mock-output.
Text output remains visible without trace.
No internal stage: key is required in authored Chord.
No second resolver or persona namespace is introduced.
Negative paths

The Authority accepts:

Unknown participant: binding.reference.unknown_participant.
Missing field: binding.reference.unresolved_path.
Colon-bearing internal identity: binding.interpolation.invalid_filter_expression.

No interpolation or grammar correction is required.

PP-16 IS SATISFIED.

No PP-16 future concern SHALL be created.

4. Persona Authorability Qualification

The Authority preserves the E2E-B4 finding that the accepted Chord surface does not provide independently authorable provider selection for each persona participant.

Consequently, the demonstrated allowlist narrowing refuses both participants.

Determination

RC-WS5A-P-1 REMAINS OPEN.

The Executor SHALL:

Preserve the precise authorability limitation.
Avoid representing shared provider resolution as independent authored selection.
Preserve the existing provider-admission contract.
Preserve the E2E-B4 refusal evidence.
Carry the limitation into the WS5-B completion recommendation.

No provider-authoring syntax or registry change is authorised.

5. Literal None Qualification

The Authority confirms that the existing lookup contract treats a field containing literal None as unresolved.

This remains distinguishable in the evidence narrative from a genuinely absent field, although the current lookup produces the same failure classification.

Determination

EXISTING BEHAVIOUR ACCEPTED WITH QUALIFICATION.

No WS5-B correction is authorised.

The Executor SHALL preserve the limitation in the final acceptance report.

6. R-17 Original-Scope Reconciliation

The Authority requires Zed to complete B-AD3 before recommending R-17 closure.

The reconciliation SHALL include:

ID	Required assessment
R17-01	Original concern wording and Authority
R17-02	Historical Level-S tool-work obligations
R17-03	Accepted WS-4 tool-work evidence
R17-04	WS5-A single-persona prerequisite
R17-05	WS5-B Level-S persona execution
R17-06	Participant identity and eligibility
R17-07	Failure, refusal and cancellation
R17-08	Join-result consumption
R17-09	Remaining original-scope obligations
R17-10	Closure or continued-deferral recommendation
Acceptance rule

Persona participation alone SHALL NOT automatically close R-17.

If historical tool-work requirements remain unresolved, the Executor SHALL preserve them under their existing Authority and propose an explicit disposition.

R-17 remains OPEN pending final Authority determination.

7. C-7b Final Determination Preparation

The Authority accepts the P4 participant-scope evidence as supporting the recommendation:

EXISTING CONTRACT SUFFICIENT WITH CONDITIONS.

Zed SHALL complete B-AD2 against C7B-01..07.

The final report must demonstrate:

Expected participants determinable from authored source.
Unexpected participants rejected.
Missing participants classified.
Abandoned participants distinguished.
Participant identity attributable.
Join eligibility preserved.
Selected results restricted to eligible participants.
Required recommendation

Zed SHALL recommend either:

A. CLOSE C-7b: Existing participant-scope contract is sufficient.

B. RETAIN C-7b: An explicitly identified limitation remains.

No new expected-participant-set syntax is authorised.

C-7b remains OPEN until separately dispositioned.

8. Full Regression Gate

The Authority confirms that the complete unit regression SHALL run once against the final WS5-B implementation baseline.

The Executor SHALL record:

Repository HEAD.
Exact test command.
Environment.
Passed, failed and skipped counts.
Comparison with the accepted baseline.
Attribution of unexpected failures.

The full suite SHALL be repeated only if subsequent implementation changes invalidate the tested baseline.

No unexplained new regression is acceptable.

9. XM8 Re-freeze Preparation

The accepted starting manifest remains:

761abb8090bcfed734571e0f330ea66ea13defb49c42d8e336e8fad973720eab

Membership: 398.

The proposed final digest population is:

File	SHA-256
chord/ir/effective_builder.py	67c8a4d7da09e4211d3c55a0e2684d2bbbc070ed165e492f13b525ccb80ec1f0
chorais/runtime/stage_executor.py	64f047e62865aea51a45a2893e8ede42516aca97e725776c486ec4f4bcd54655
chorais/runtime/runtime_loop.py	f6aabb158a31a77d70dcaa85f81b6e2059d2b524d11594027b8a4f4e4bfc4ccc

Zed SHALL independently reverify all digests before submitting the final re-freeze request.

No membership change is proposed.

The manifest SHALL NOT be modified under this addendum.

The consolidated re-freeze requires a separate Authority act.

10. WS5-C Handover Boundary

The Authority recognises WS5-C as the proposed successor phase for persona materialisation and live LLM conformance.

The WS5-B completion report SHALL identify:

Existing structured-output limitations.
Provider/model authorability.
io_schema request carriage.
CIET IOValidator ownership.
Markdown-fenced JSON behaviour.
Schema-less opaque_text fallback.
Live-provider governance prerequisites.

These are handover requirements, not WS5-B implementation obligations.

WS5-C SHALL NOT absorb unresolved R-17 or C-7b obligations without separate Authority.

11. Required Closure Deliverables

The original B-D1..B-D15 and B-AD1..B-AD6 schedules remain binding.

The closure package SHALL additionally contain:

CL-AD1: P4 Acceptance and PP16-F09 Closure Record.

CL-AD2: R17-01..R17-10 Original-Scope Matrix.

CL-AD3: C7B-01..C7B-07 Final Conformance Matrix.

CL-AD4: Full Unit Regression Baseline and Results.

CL-AD5: Three-Entry XM8 Re-freeze Request.

CL-AD6: WS5-C Materialisation and Live-LLM Handover.

These may be incorporated into existing deliverables with explicit cross-references.

12. Completion Gates
Gate	Required result
CL-ADG1	P4 evidence accepted
CL-ADG2	PP16-F09 accepted
CL-ADG3	R-17 original scope reconciled
CL-ADG4	C-7b final recommendation returned
CL-ADG5	Full unit regression completed
CL-ADG6	Chord sanity green
CL-ADG7	XM8 drift fully attributed
CL-ADG8	Re-freeze request prepared
CL-ADG9	Documentation and residual concerns reconciled
CL-ADG10	WS5-C handover prepared
CL-ADG11	Standing pauses preserved
CL-ADG12	Closure recommendation returned without self-certification
13. Recording Direction

Zed SHALL:

Record this addendum under the WS5-B closure commission.
Record P4 and PP16-F09 acceptance in the tranche session log.
Update active-tranche Working State additively.
Preserve P4-D1..D12.
Complete the remaining B-D and B-AD deliverables.
Execute the final full unit regression.
Prepare the XM8 re-freeze request.
Preserve R-17 and C-7b pending Authority decisions.
Prepare the WS5-C handover.
Return the final WS5-B closure package.

No additional behavioural implementation authority is granted.

14. Final Authority Determination

WS5-B P4: ACCEPTED.

PP16-F09: PASS.

R-17: OPEN, ORIGINAL-SCOPE RECONCILIATION REQUIRED.

C-7b: OPEN, FINAL DETERMINATION REQUIRED.

FULL UNIT REGRESSION: MANDATORY AT CLOSURE REVIEW.

XM8 RE-FREEZE: SEPARATE AUTHORITY REQUIRED.

WS5-C: OPENING ASSESSMENT MAY BE ISSUED SEPARATELY.

WS5-B CLOSURE: AUTHORITY-RESERVED.

WS-6: NOT OPENED.

Sign-off

Authority: figurativelycthulhu
Addendum: WS5-B-CL-01
Parent: AUTHORITY-CHORAIS-MVP-ER-01-WS5B-CLOSURE-READINESS-AND-ACCEPTANCE-CHECKLIST-01
Classification: BINDING CLOSURE AND PRESERVATION ADDENDUM
Additional implementation authority: NONE

End of Addendum.
