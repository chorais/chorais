DOCUMENT 1
AUTHORITY-CHORAIS-MVP-ER-01-WS5B-P3-ACCEPTANCE-AND-P4-DIRECTION-01
Authority Disposition: Phase P3 Acceptance, Participant-Result Projection, Refusal Classification and P4 Progression

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: CHORAIS-MVP-ER-01-WS-5
Phase: WS5-B
Classification: Implementation-gate acceptance and successor-phase direction
Status: DRAFT FOR AUTHORITY ISSUE

Governing instruments:

AUTHORITY-CHORAIS-MVP-ER-01-WS5B-OPENING-AND-IMPLEMENTATION-COMMISSION-01
AUTHORITY-CHORAIS-MVP-ER-01-WS5B-CERTIFIED-SURFACE-AND-IMPLEMENTATION-DIRECTION-01
AUTHORITY-CHORAIS-MVP-ER-01-WS5B-P3-CONFORMANCE-AND-PP16-CORRECTIVE-DIRECTION-01
1. Purpose

The Authority considers the completed WS5-B Phase P3 evidence and determines:

P3 implementation acceptance.
The PP-16 Outcome B correction.
Level-S governance-refusal classification.
PP16-F01..F10 status.
Remaining end-to-end evidence requirements.
P4 implementation authority.
Preservation and regression obligations.

No WS5-B closure is granted.

2. P3 Evidence Acceptance

The Authority ACCEPTS P3 AS PASS.

The following Executor-reported results are accepted:

Population	Result
Participant-conformance tests	14/14 PASS
PP-01..04	PASS
PP-10..15	PASS
PP-19a/b	PASS
PP16-F02/F05	PASS at component level
PP16-F01..F08, F10	PASS
PP16-F09	PENDING P4
Chord sanity	149/149
XM8	Three authorised discrepancies
Unexplained drift	Zero

The complete unit suite remains deferred to WS5-B11 under the existing tiered regression policy.

3. PP-16 Outcome B Acceptance

The Authority ACCEPTS THE FIELD-LEVEL PROJECTION CORRECTION.

Implementation surface:

chorais/runtime/stage_executor.py

Corrective digest transition:

5404e9ed… → 64f047e62865…54655

The accepted correction extends the existing _ws3b_resolve_join_reference participant-category projection.

Accepted behaviour

The following whole-participant reference remains operational:

${joins.J.participants.Ana}


The following natural dotted field reference resolves at component level:

${joins.J.participants.Ana.output}


The correction:

Reuses the accepted WS-3 resolver.
Projects through the internal single-entry stage:<sid> wrapper.
Preserves participant identity.
Preserves typed values.
Introduces no second resolver.
Introduces no persona-specific namespace.
Requires no grammar or parser change.
Negative-path preservation

Unknown participants SHALL continue to fail with:

binding.reference.unknown_participant

Missing fields SHALL continue to fail with:

binding.reference.unresolved_path

Both failures SHALL occur before prohibited downstream provider execution.

4. Colon-Path Determination

The Authority determines that the colon-bearing internal identity form is not an accepted authoring requirement.

The expression:

${joins.J.participants.Ana.stage:…}


is interpreted according to the existing interpolation-filter delimiter contract.

Its rejection is not a defect requiring correction.

No colon-delimiter reinterpretation is authorised.

5. Literal None Qualification

The Authority records the existing _lookup_path limitation:

A missing field fails explicitly.
A field containing literal None also fails as unresolved.

This behaviour remains unchanged.

The Executor SHALL preserve the qualification in the P4 evidence and final WS5-B completion assessment.

No absence-semantics modification is authorised under P4.

6. Level-S Governance-Refusal Classification

The Authority ACCEPTS THE BOUNDED REFUSAL CLASSIFICATION CORRECTION.

Implementation surface:

chorais/runtime/runtime_loop.py

Digest transition:

c124c343… → f6aabb158a31…4ccc

The correction uses existing metadata.admission_code evidence to classify governance-refused persona participants as:

STATUS_REFUSED

Required preserved behaviour
X9.E002 remains attributable.
refused_before_provider_execution=True remains evidenced.
Provider attribution remains available.
Refused participants remain excluded from selected and eligible populations.
Refused participants remain excluded from merge_order.
Coordinator selection remains unchanged.
No new error taxonomy is introduced.
7. PP16-F09 Status

The Authority confirms:

PP16-F09: PENDING END-TO-END ACCEPTANCE.

Component-level success does not discharge the authored Chord conformance requirement.

P4 SHALL demonstrate the natural dotted reference through the canonical execution and OUTPUTS pathway.

PP16-F09 may be recommended for PASS only after successful P4 evidence.

8. XM8 Preservation

The Authority accepts the interim drift posture.

The existing manifest remains unchanged:

761abb8090bcfed734571e0f330ea66ea13defb49c42d8e336e8fad973720eab

Membership: 398.

The three authorised discrepancies remain individually attributed.

The Executor SHALL preserve the supersession chains recorded in Ledger Addendum 3.

No XM8 re-freeze is authorised.

9. P4 Progression

The Authority AUTHORISES WS5-B PHASE P4 under the separate commission below.

P4 SHALL establish authored end-to-end evidence for:

ALL.
ANY.
QUORUM.
Governance refusal.
Timeout and late-result exclusion.
Downstream participant-result consumption.

The existing PP-05..PP-09 and PP-16 component tests remain regression-protected.

10. Continuing Concerns

The Authority confirms:

Concern	Status
R-17	OPEN, WS5-B Level-S obligation
C-7b	OPEN, FCQR Stream G
RC-WS5A-TOOL-BINDING-01	OPEN
RC-WS5A-P-1..4	Existing dispositions preserved
Literal None qualification	Recorded, no correction authorised
WS5-C materialisation	Potential future phase, unopened

No concern is closed or reassigned.

11. Recording Direction

Zed SHALL:

Record this disposition verbatim in programme history.
Append the P3 acceptance milestone to the tranche session log.
Update active-tranche Working State additively.
Preserve P3-D1..D9.
Record PP-16 Outcome B acceptance.
Record refusal-classification acceptance.
Preserve PP16-F09 as PENDING.
Preserve the literal None qualification.
Preserve the interim XM8 ledger.
Proceed to P4 only within its authorised scope.
12. Final Determination

WS5-B P3: ACCEPTED.

PP-16 COMPONENT CORRECTION: ACCEPTED.

LEVEL-S REFUSAL CLASSIFICATION: ACCEPTED.

PP16-F09: PENDING P4.

GRAMMAR/PARSER: UNCHANGED.

XM8 RE-FREEZE: NOT AUTHORISED.

WS5-B P4: AUTHORISED UPON ISSUE.

WS5-B CLOSURE: RESERVED.

WS5-C AND WS-6: NOT OPENED.

Sign-off

Authority: figurativelycthulhu
Disposition: ACCEPT P3 AND DIRECT P4

End of Authority Disposition.
