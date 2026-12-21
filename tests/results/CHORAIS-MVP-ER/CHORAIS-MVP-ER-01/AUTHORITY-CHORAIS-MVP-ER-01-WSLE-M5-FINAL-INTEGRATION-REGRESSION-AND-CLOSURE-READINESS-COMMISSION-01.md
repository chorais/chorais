# AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M5-FINAL-INTEGRATION-REGRESSION-AND-CLOSURE-READINESS-COMMISSION-01

> Recorded verbatim by Zed (FM-M7 Fugue-Fast) at HEAD 6ca145a5, 2026-12-21. Drafted-for-authority text below transcribed without amendment.

---

INSTRUMENT
AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M5-FINAL-INTEGRATION-REGRESSION-AND-CLOSURE-READINESS-COMMISSION-01
Final Language Integration, Production Conformance, Evidence Integrity, Full Regression and WS-LE Closure Readiness

Authority: figurativelycthulhu
Executor: Zed (FM-M7 Fugue-Fast)
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS-LE, Language Evolution
Milestone: LE-M5
Classification: Final integration, evidence reconciliation and closure-readiness assessment
Execution model: FM-M7 Fugue-Fast
Production-conformance methodology: FM-M9
Status: DRAFT FOR AUTHORITY ISSUE

Governing instruments
WS-7 Final Workstream Closure and Successor Handover.
WS-7 → WS-LE Dependency and Acceptance Gate Map.
WS-LE Workstream Opening and LE-M0 Acceptance.
LE-M1 Computed Indexing Acceptance.
LE-M2 Immutable Publication Acceptance.
LE-M3 Bounded Iteration and with Acceptance.
LE-M4 Model A′ and Normative on_error Acceptance.
Pre-M4 Documentation Matrix Reconciliation Acceptance.
Pre-LE-M1 Preservation Anchor and Final Preservation Requirement.
Applicable XM8, M7, FCQR, EMR and standing-pause instruments.
1. Purpose

The Authority commissions LE-M5 to establish whether the accepted WS-LE language capabilities remain coherent and production-conformant across the canonical Chord execution architecture.

LE-M5 SHALL:

Verify LE-M1 through LE-M4 acceptance.
Reconcile the accepted language contracts.
Verify canonical grammar and parser integrity.
Verify AST, FileIR and EffectiveIR carriage.
Verify the single evaluator, resolver and scheduler.
Verify immutable binding and publication.
Verify bounded for each.
Verify persona-scoped with.
Verify authored ERROR stages and on_error.
Verify governance admission and refusal.
Verify provenance, journal and replay integrity.
Verify production CLI execution.
Verify Sutarti delegated execution.
Reconcile documentation requirements.
Execute the mandatory complete unit suite.
Reconcile XM8/M7/parser drift.
Produce final preservation-readiness evidence.
Return a WS-LE closure recommendation.

No new language or runtime behaviour is authorised.

2. Entry Conditions
LE-M5-ENTRY01..ENTRY16
Gate	Required condition
ENTRY01	LE-M1 Authority acceptance recorded
ENTRY02	LE-M2 Authority acceptance recorded
ENTRY03	LE-M3 Authority acceptance recorded
ENTRY04	LE-M4 Authority acceptance recorded
ENTRY05	Pre-M4 documentation reconciliation accepted
ENTRY06	WS-7 closure recorded
ENTRY07	Current HEAD and tracked tree verified
ENTRY08	Pre-M1 preservation anchor verified
ENTRY09	XM8 manifest SHA and membership verified
ENTRY10	Thirty-two attributed drift members reconciled
ENTRY11	M7 and DS18 preservation qualifications verified
ENTRY12	Parser/grammar epoch and generated artifacts verified
ENTRY13	Thirteen standing pauses verified binding
ENTRY14	FCQR R-31 registration and status verified
ENTRY15	FM-M9 methodology and documentation matrices available
ENTRY16	No unauthorised implementation or remote push

16/16 PASS required before the final regression sweep.

A missing acceptance instrument SHALL be reported, not inferred from an implementation report.

3. Canonical Language Contract Reconciliation

LE-M5 SHALL reconcile the accepted language features against the current production implementation.

Capability	Accepted source	Required verification
Typed scalar expressions	WS6-D D2	Existing evaluator preserved
Immutable let	WS6-D D2	Lexical scope unchanged
Conditional if/else	WS6-D D2	Boolean-only admissibility
Literal indexing	WS6-D D2	Zero-based ordinal semantics
Computed indexing	LE-M1	Non-negative integer evaluation
Immutable define	LE-M2	Single-assignment publication
Bounded for each	LE-M3	Finite deterministic iteration
Persona-scoped with	LE-M3	Deterministic target fan-out
Authored ERROR stage	LE-M4	Existing ERROR executor reused
on_error	WS-7/LE-M4	Final governed error disposition
Mandatory cross-contract assertions
No mutable global state.
No second expression evaluator.
No second WS-3 resolver.
No second scheduler.
No implicit parallelism.
No silent provider substitution.
No unauthorised recovery.
No fabricated provenance.
No silent result loss.
No weakened governance admission.
4. Grammar and Parser Integrity

The Authority requires verification of the accepted grammar-regeneration history.

Mandatory checks
Canonical EBNF consistency.
Generator grammar-text consistency.
Chord.g4 consistency.
Pinned ANTLR 4.13.2.
Generated parser reproducibility.
Lexer/parser/visitor compatibility.
AST model artifact compatibility.
Reserved-word pin consistency.
Existing syntax preservation.
Unsupported syntax remains fail-closed.
Accepted progression

The reserved-word population has progressed through the language milestones:

LE-M2: 113 → 114 (define).
LE-M3: 114 → 117 (for, each, in).
LE-M4: 117 → 118 (error).

Zed SHALL verify the current live grammar rather than rely solely on historical reports.

Restriction

LE-M5 authorises verification, not regeneration-driven source modification.

If generated artifacts are inconsistent, Zed SHALL stop and return the exact discrepancy.

5. Golden Integration Acceptance
LE-M5-GOLD01..GOLD16
Fixture	Required result
GOLD01	D2 immutable let preserved
GOLD02	D2 conditional execution preserved
GOLD03	Literal indexing preserved
GOLD04	Computed indexing preserved
GOLD05	Immutable define preserved
GOLD06	Downstream publication consumption
GOLD07	Single-item for each
GOLD08	Multi-item for each
GOLD09	Nested iteration
GOLD10	Persona-scoped with
GOLD11	with all target resolution
GOLD12	Authored ERROR stage
GOLD13	Existing on_error transition
GOLD14	Failed-but-complete termination
GOLD15	Deterministic journal/replay
GOLD16	Existing WS6-D/WS-7 golden population unchanged

16/16 PASS required.

6. Dark and Negative-Path Acceptance
LE-M5-DARK01..DARK18
Fixture	Required rejection
DARK01	Invalid computed-index type
DARK02	Negative or out-of-range index
DARK03	Duplicate define
DARK04	Forward publication reference
DARK05	Mutable assignment
DARK06	Unbounded iteration
DARK07	Iteration ceiling exceeded
DARK08	Invalid current-item reference
DARK09	Unknown persona target
DARK10	Unsupported with stage kind
DARK11	Governance refusal bypass
DARK12	Unsupported ERROR-stage body
DARK13	Unsupported recovery strategy
DARK14	try/catch/finally remains rejected
DARK15	Missing journal evidence
DARK16	Tampered replay evidence
DARK17	Cross-execution replay substitution
DARK18	Provider/tool reinvocation during replay

Every fixture SHALL assert a specific typed error or refusal.

18/18 PASS required.

7. Production Integration Acceptance
LE-M5-INT01..INT16
Fixture	Required integration
INT01	Canonical Chord parsing
INT02	AST carriage
INT03	FileIR carriage
INT04	EffectiveIR carriage
INT05	Canonical Scena materialisation
INT06	Single evaluator
INT07	Single WS-3 resolver
INT08	Single scheduler
INT09	Governance admission
INT10	Canonical error taxonomy
INT11	Journal integrity
INT12	Recorded replay
INT13	Production CLI computed indexing
INT14	Production CLI define
INT15	Production CLI for each and with
INT16	Production CLI authored ERROR stage and Sutarti compatibility
FM-M9 requirement

At least one production-path demonstration SHALL be retained for each accepted language capability.

Historical accepted production evidence MAY be reused where the current source baseline remains equivalent and targeted regression confirms preservation.

16/16 PASS required.

8. WS-7 Inherited Contract Verification

LE-M5 SHALL verify:

Governance admission and refusal.
Canonical error identity.
Original diagnostic identity.
Error propagation.
Transition selection.
Source provenance.
Provider/model attribution.
Journal integrity.
Historical/current governance separation.
Zero-call recorded replay.
Zero Registry/CSP rediscovery.
Failed-but-complete terminal outcomes.
on_error compatibility

Existing valid on_error Chord files SHALL remain executable without rewriting.

Future try/catch/finally remains a DX/RC successor concern.

9. Documentation-Matrix Reconciliation

The accepted pre-M4 baseline is:

Matrix	Requirements
Examples	70
Walkthroughs	19
Tutorials	14

The documentation matrices were accepted through LE-M3.

LE-M5 documentation assessment

Zed SHALL:

Verify those accepted matrix baselines.
Identify new LE-M4 documentation obligations.
Identify any stale LE-M3 status.
Preserve EVIDENCE-PENDING generation statuses.
Recommend the minimum additive LE-M4 matrix updates.
Preserve the P1/P2/P3 backlog.
Distinguish documentation planning from completed documentation.
Restriction

LE-M5 SHALL NOT authorise general examples, walkthroughs or tutorial generation.

Any substantive matrix update requires a separately identified documentation authority if outside the existing maintenance grant.

10. FM-M9 Production-Surface Reconciliation

Every accepted language capability SHALL be classified as:

PRODUCTION-CONFORMANT.
INTERNAL-ONLY.
TEST-ONLY.
AUTHORISED DOWNSTREAM DEPENDENCY.
PRODUCTION GAP.
CONTRACT CONFLICT.
Mandatory evidence

Where applicable:

Intended user.
Production interface.
Authored source.
Expected result.
Actual result.
Governance disposition.
Error behaviour.
Journal/replay qualification.
Successor owner.

No internal fixture success may be misrepresented as end-user production conformance.

11. Mandatory Full-Unit Regression

Zed SHALL execute:

.venv/bin/python -m pytest tests/unit -q -p no:warnings

Accepted LE-M4 baseline
Metric	Result
Passed	11,869
Failed	3
Skipped	12
Subtests	400
Errors	0

The three failures are the accepted preservation qualifications:

M7 exempt-surface digest.
Persona M7 pin.
DS18 stale-manifest assertion.
Execution policy
Execute the complete suite once against the verified LE-M5 baseline.
Preserve the raw output.
Record exact node IDs.
Attribute every failure.
Do not silently skip, deselect or xfail.
Use targeted reruns for diagnosis only.
Require an identified material reason for a second full sweep.

A known preservation failure is not an unexplained functional regression.

12. XM8 and M7 Preservation
XM8 manifest

SHA-256:

43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b

Membership: 405
Version: X.M.8
Status: LOCKED

Starting drift ledger

32 attributed members, zero unexplained.

LE-M5 SHALL:

Verify manifest integrity.
Verify membership.
Recompute protected digests.
Reconcile all thirty-two attributed members.
Identify any additional discrepancy.
Preserve M7 pins.
Preserve DS18 historical assertions.
Avoid XM8 re-freeze.
Avoid historical evidence rewriting.

No unexplained protected drift is acceptable.

13. Residual Concern Register

LE-M5 SHALL explicitly disposition:

Concern	Required treatment
R-31	Branch-body goto/when/on_error exclusion; OPEN/DEFERRED
R-29	Attribution implemented; FCQR closure separately reserved
R-17/R-27/R-30	Preserve existing OPEN status
R-28	Preserve CLOSED status
Tool-stage journal/replay	EMR successor
Prompt-stage model attribution	Separate provider-path authority
Model-level authorisation	GOV successor
DX defaults	DX successor
Minor Chord → EffectiveIR defaults	DX successor
try/catch/finally	Future DX/RC
Recovery/restart	Separate Authority and Pause #12

No FCQR mutation is authorised by LE-M5.

14. Final Acceptance Criteria
LE-M5-AC01..AC28
Gate	Mandatory result
AC01	ENTRY01..ENTRY16 PASS
AC02	LE-M1..M4 acceptance records verified
AC03	WS-7 closure preserved
AC04	Grammar/parser integrity verified
AC05	D2 language contracts preserved
AC06	LE-M1 computed indexing preserved
AC07	LE-M2 immutable publication preserved
AC08	LE-M3 for each preserved
AC09	LE-M3 with preserved
AC10	LE-M4 ERROR-stage execution preserved
AC11	on_error normative contract preserved
AC12	Single evaluator/resolver/scheduler verified
AC13	Governance/refusal preserved
AC14	Canonical error taxonomy preserved
AC15	Provenance and model attribution preserved
AC16	Journal integrity preserved
AC17	Recorded replay preserved
AC18	Failed-but-complete outcome preserved
AC19	GOLD01..GOLD16 PASS
AC20	DARK01..DARK18 PASS
AC21	INT01..INT16 PASS
AC22	Full-unit regression executed
AC23	All failures attributed
AC24	XM8/M7/parser drift reconciled
AC25	FM-M9 production-surface register complete
AC26	Documentation backlog reconciled
AC27	Residual concerns successor-owned
AC28	Final WS-LE closure-readiness recommendation returned

28/28 evidenced assessments required.

An acceptance gate may PASS by correctly identifying a blocking condition, but that condition must still affect the final closure recommendation.

15. Closure Decision Rules
GREEN: Closure recommended

Permitted when:

All twenty-eight acceptance assessments are complete.
No unexplained functional regression exists.
No unexplained XM8 drift exists.
Governance and replay integrity remain intact.
Production-conformance gaps are closed or explicitly successor-owned.
Documentation obligations remain accurately classified.
Residual concerns have explicit dispositions.
Standing pauses remain binding.
Final preservation evidence is complete or ready for the separately mandated preservation checkpoint.
AMBER: Qualified closure or hold

Required when:

A material limitation lacks an accepted successor.
Production conformance is disputed.
Documentation coverage is materially inconsistent.
Preservation evidence is incomplete.
A required Authority determination remains unresolved.
RED: Closure not recommended

Required when:

Governance refusal is bypassed.
Replay integrity is compromised.
An unexplained functional regression exists.
XM8 drift is unexplained.
Evidence is fabricated or missing.
A standing pause is violated.

LE-M5 does not automatically close WS-LE.

16. Required Deliverables

LE-M5-D01: Opening Baseline and Entry Verification.

LE-M5-D02: Grammar/Parser Integrity.

LE-M5-D03: D2 and LE-M1..M4 Contract Reconciliation.

LE-M5-D04: Golden Fixture Evidence.

LE-M5-D05: Dark Fixture Evidence.

LE-M5-D06: Production Integration Evidence.

LE-M5-D07: WS-7 Governance/Error/Provenance Preservation.

LE-M5-D08: Journal and Replay Integrity.

LE-M5-D09: FM-M9 Production-Surface Register.

LE-M5-D10: Documentation-Matrix and Backlog Reconciliation.

LE-M5-D11: Residual Concern Dispositions.

LE-M5-D12: Full-Unit Regression Artifact.

LE-M5-D13: Failure Attribution Register.

LE-M5-D14: XM8/M7/Parser Drift Ledger.

LE-M5-D15: LE-M5-AC01..AC28 Matrix.

LE-M5-D16: Final WS-LE Closure-Readiness Recommendation.

17. Scope Restrictions

This commission authorises:

Read-only source inspection.
Existing fixture execution.
Deterministic regression probes.
Evidence reconciliation.
Documentation requirement assessment.
Additive reports and governance recording.

It SHALL NOT authorise:

Product-source changes.
Grammar/parser regeneration.
Test/fixture correction.
New language features.
New runtime semantics.
New recovery/restart behaviour.
New defaults implementation.
DX or GOV implementation.
FCQR mutation.
XM8 re-freeze.
M7 re-pin.
Standing-pause release.
Documentation-content generation.
Remote push.
Historical rewriting.

Any required behavioural remediation SHALL return for separate Authority.

18. Stop Conditions

Zed SHALL stop if:

A required predecessor acceptance record is missing.
Current HEAD cannot be attributed.
Grammar/parser artifacts are inconsistent.
A protected surface has unexplained drift.
Governance admission is weakened.
Replay reinvokes providers or tools.
A material functional regression is unexplained.
A production capability is misclassified.
Documentation status cannot be reconciled.
A standing pause prohibits further activity.
An excluded implementation becomes necessary.
A required evidence artifact is unavailable.
19. Recording Direction

Zed SHALL:

Record this commission verbatim.
Verify ENTRY01..ENTRY16.
Reconcile the accepted language contracts.
Execute GOLD01..GOLD16.
Execute DARK01..DARK18.
Execute INT01..INT16.
Verify WS-7 inherited contracts.
Verify production CLI and Sutarti compatibility.
Reconcile FM-M9.
Reconcile documentation requirements.
Execute the mandatory full-unit suite once.
Attribute every failure.
Reconcile XM8/M7/parser drift.
Complete AC01..AC28.
Produce D01..D16.
Append session log and active tranche additively.
Return GREEN / AMBER / RED.
Request CLOSE / HOLD / RETURN / STOP.
STOP before WS-LE closure or successor implementation.
20. Mandatory Pre-Closure Preservation

The previously reserved preservation commission remains binding:

AUTHORITY-CHORAIS-MVP-ER-01-WSLE-PRE-CLOSURE-FULL-REGRESSION-AND-PRESERVATION-RECONCILIATION-COMMISSION-01

Required sequence
Complete LE-M5.
Accept the LE-M5 evidence.
Issue the pre-closure preservation commission.
Reconcile the final baseline against the pre-M1 rollback anchor.
Reuse the LE-M5 full-unit sweep if the source baseline is unchanged and evidence is sufficient.
Return the preservation assessment.
Obtain separate Authority closure.

No automatic WS-LE closure is authorised.

21. Final Authority Determinations

D-1: LE-M5 final integration and closure-readiness assessment is COMMISSIONED.

D-2: LE-M1..M4 and D2 language contracts SHALL be reconciled.

D-3: WS-7 governance, provenance and replay contracts remain binding.

D-4: Golden, dark and production integration acceptance populations are mandatory.

D-5: The complete unit suite is mandatory.

D-6: FM-M9 production-surface reconciliation is mandatory.

D-7: Documentation matrices and backlog SHALL be reconciled.

D-8: R-31 and all residual concerns require explicit successor dispositions.

D-9: XM8 remains locked; M7 pins remain unchanged.

D-10: No behavioural implementation is authorised.

D-11: The separate pre-closure preservation commission remains mandatory.

D-12: LE-M5 does not itself close WS-LE.

D-13: All thirteen standing pauses remain binding.

D-14: FCQR statuses remain unchanged.

D-15: No remote push or publication authority is granted.

Authority Sign-off

Authority: figurativelycthulhu

Disposition: AUTHORISE LE-M5 FINAL INTEGRATION, FULL REGRESSION AND WS-LE CLOSURE-READINESS ASSESSMENT

LE-M5: COMMISSIONED
Full-unit regression: MANDATORY
Golden/dark/integration: MANDATORY
FM-M9: BINDING
Documentation reconciliation: REQUIRED
R-31: OPEN/DEFERRED
XM8: 405 MEMBERS, LOCKED
Final preservation: SEPARATE COMMISSION REQUIRED
WS-LE closure: RESERVED FOR AUTHORITY
Remote push: NOT AUTHORISED

End of Authority Instrument.

---

AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M5-FINAL-INTEGRATION-REGRESSION-AND-CLOSURE-READINESS-COMMISSION-01

Drafting rationale

LE-M5 is deliberately a verification milestone rather than another implementation milestone.

The accepted language features now span grammar, immutable binding, iteration, persona execution, error handling and replay. The final task is to establish that these contracts remain coherent across the production execution architecture.

The commission also preserves the separate final preservation checkpoint, ensuring that workstream closure follows independently verified evidence rather than merely the successful completion of individual milestones.
