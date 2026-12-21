# AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M4-AUTHORED-ERROR-STAGE-AND-ON-ERROR-INTEGRATION-COMMISSION-01

> Recorded verbatim by Zed (FM-M7 Fugue-Fast) at HEAD 53c85b47, 2026-12-21. Drafted-for-authority text below transcribed without amendment.

---

INSTRUMENT 2
AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M4-AUTHORED-ERROR-STAGE-AND-ON-ERROR-INTEGRATION-COMMISSION-01
Model A′ Error-Stage Authoring, Canonical Error Handling, Graceful Failed Completion and Strict Parser Regeneration

Authority: figurativelycthulhu
Executor: Zed (FM-M7 Fugue-Fast)
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS-LE, Language Evolution
Milestone: LE-M4
Classification: Bounded language/runtime implementation commission
Execution model: FM-M7 Fugue-Fast
Production-conformance methodology: FM-M9
Status: DRAFT FOR AUTHORITY ISSUE

Governing instruments
WS-7 Final Workstream Closure.
WS-7 → WS-LE Dependency and Acceptance Gate Map.
LE-M0 Error-Handling Scope, Recovery and Termination Assessment Addendum.
LE-M0 Acceptance and Milestone Ratification.
LE-M1 Computed Indexing Acceptance.
LE-M2 Immutable Publication Acceptance.
LE-M3 Bounded Iteration and with Acceptance.
Pre-M4 Documentation Matrix Acceptance.
Applicable XM8, M7, FCQR, EMR and standing-pause instruments.
11. Purpose

The Authority commissions LE-M4 to make the existing runtime ERROR stage type author-reachable through Chord.

The implementation SHALL:

Introduce authored : error stage anchoring.
Preserve existing ON_ERROR transition semantics.
Reuse the existing runtime error-stage executor.
Preserve canonical error classification.
Preserve original diagnostic identity.
Preserve error.* binding.
Preserve governance refusal precedence.
Support accepted handled-error outcomes.
Support graceful failed-but-complete termination.
Preserve transition-selection evidence.
Preserve journal and replay integrity.
Complete strict parser regeneration.
Demonstrate production CLI conformance.
Return LE-M4 acceptance evidence.

LE-M4 SHALL NOT introduce a new exception-handling engine.

12. Entry Gates
LE-M4-ENTRY01..ENTRY16
Gate	Required condition
ENTRY01	LE-M3 Authority acceptance recorded
ENTRY02	Documentation reconciliation acceptance recorded
ENTRY03	LE-M0 Model A′ determination verified
ENTRY04	WS-7 inherited gates verified
ENTRY05	Current HEAD and working tree attributed
ENTRY06	XM8 manifest verified
ENTRY07	Thirty-one attributed drift members reconciled
ENTRY08	M7 pins and DS18 qualifications verified
ENTRY09	Existing ON_ERROR transition contract verified
ENTRY10	Existing runtime ERROR stage contract verified
ENTRY11	Existing error.* binding verified
ENTRY12	Governance-refusal precedence verified
ENTRY13	Pause #12 applicability verified
ENTRY14	Exact certified surfaces identified
ENTRY15	FCQR and thirteen standing pauses verified
ENTRY16	No excluded implementation required

16/16 PASS before behavioural edits.

13. Authored ERROR Stage
13.1 Intended syntax

The commissioned target is an explicit stage anchor:

stage HandleFailure: error {
    // Error-stage configuration
}


The exact accepted body syntax SHALL be determined from the existing runtime ERROR-stage configuration contract.

No new handler language is authorised.

Existing transition

An authored error transition SHALL continue to use the accepted ON_ERROR mechanism.

Conceptually:

stage Execute: tool {
    // Invocation
    on_error HandleFailure
}


These examples are illustrative until the grammar and IR contract are reconciled.

14. Model A′ Implementation Contract

The implementation SHALL reuse:

Existing ExecutableStageType.ERROR.
Existing _execute_error_stage.
Existing ON_ERROR routing.
Existing error.* binding.
Existing canonical taxonomy.
Existing error-termination evidence.
Required properties
Authored stage type preserved through AST.
FileIR carries the ERROR anchor.
EffectiveIR preserves the stage type.
Canonical Scena materialises an ERROR stage.
Runtime dispatches through the existing executor.
Existing error payload is available to the handler.
Existing governance gate remains authoritative.
Existing termination semantics remain unchanged.
Journal evidence remains deterministic.
Recorded replay remains compatible.
15. Error Matching and Precedence

LE-M4 SHALL preserve existing WS-7 routing semantics.

Mandatory precedence
Governance refusal.
Applicable canonical error transition.
Existing transition priority.
Explicit termination where no valid transition exists.
Error matching

The initial implementation SHALL use existing canonical error classification and handler eligibility.

Exact-code and family-based authored catch clauses are not commissioned.

Restriction

No new lexical handler precedence or nested catch semantics are authorised.

16. error.* Binding and Diagnostic Visibility

The existing error.* root SHALL remain the accepted handler-visible diagnostic interface.

Required evidence

Zed SHALL verify:

Canonical error code.
Original diagnostic identity where available.
Error message/classification.
Originating stage identity.
Applicable metadata.
Absence classification.
Governance disposition.
Security

Handler-visible diagnostics SHALL NOT expose:

Secrets.
Provider credentials.
Restricted payloads.
Unredacted internal stack traces.
Privileged governance details.

If existing error metadata cannot be safely exposed through the authored handler, Zed SHALL stop and return the minimum redaction/visibility amendment.

No unrestricted diagnostic exposure is authorised.

17. Handled Error and Termination

LE-M4 SHALL distinguish:

A. Handled and continued

Existing runtime handling permits continuation under its accepted contract.

B. Handled and terminated

The handler may perform authorised finalisation and terminate.

The final execution may remain FAILED.

C. Unhandled and terminated

The error propagates to the existing terminal error boundary.

Mandatory rule

A failed execution may be terminally complete without being restartable.

No automatic freeze-on-error or restart eligibility is authorised.

18. Recovery and Pause #12

Pause #12 remains binding.

LE-M4 SHALL NOT implement:

Snapshotting.
Checkpoint/resume.
Execution restart.
Recovery orchestration.
Automatic retry.
Compensation.
Suspended lifecycle states.

The existing ERROR-stage recovery_strategy vocabulary SHALL be assessed and used only within already accepted non-recovery semantics.

Any implementation that crosses into preservation/snapshot/recovery machinery requires a separate Pause #12 exception.

No exception is granted by this commission.

19. Existing Half-Wired Surfaces

LE-M0 identified:

error_handling.route_to_error_stage produces an error_stage_id without a demonstrated consumer.
A handled-error stage can bypass router error transitions.
A dormant bootstrap on_error attribute read exists.

These SHALL be assessed for compatibility.

They SHALL NOT be silently repaired or expanded under LE-M4.

If any becomes necessary for the commissioned Model A′ path, Zed SHALL return the smallest certified-surface amendment.

20. Certified-Surface Authority

Candidate surfaces:

Surface	Permitted purpose
spec/chord.ebnf	ERROR stage anchor
scripts/generate_chord_g4_from_spec.py	Grammar reconciliation
chord/grammar/Chord.g4	Generated/reconciled grammar
chord/parser/generated/*	Parser regeneration
chord/parser/ast.py	ERROR anchor carriage
chord/ir/builder.py	FileIR ERROR stage
chord/ir/types.py	Minimum typed carriage
chord/ir/validator.py	ERROR-stage validation
chord/ir/effective_builder.py	EffectiveIR preservation
chorais/scena/ast.py	Canonical materialisation
chorais/runtime/stage_executor.py	Existing ERROR-stage dispatch compatibility
chorais/runtime/executable_plan.py	Existing stage-type compatibility
chorais/runtime/transition_router.py	Assessment only
chorais/runtime/accepted_output_journal.py	Assessment only
Restrictions
No second error executor.
No new recovery engine.
No provider transport modification.
No new routing architecture.
No journal schema mutation without separate authority.
No unlisted certified-surface edit.

All candidate surfaces require exact digest and XM8/M7 verification before editing.

21. Strict Parser Regeneration

LE-M4 SHALL use the accepted regeneration process.

Mandatory sequence
Verify current grammar baseline.
Update canonical EBNF.
Reconcile generator grammar text.
Regenerate Chord.g4.
Run grammar reconciliation.
Regenerate parser with ANTLR 4.13.2.
Verify generated artifacts.
Verify no manual generated-file edits.
Verify existing grammar contracts.
Execute grammar fixtures.
Execute full-unit regression.
Reconcile XM8/M7 drift.
Commands
python scripts/reconcile_grammar.py --check

bash scripts/rebuild_chord_parser.sh

.venv/bin/python -m pytest tests/unit -q -p no:warnings


Any required locked grammar-epoch change remains separately approval-gated.

22. Golden Acceptance
LE-M4-GOLD01..GOLD16
Fixture	Required result
GOLD01	Authored ERROR stage parses
GOLD02	ERROR anchor survives AST/IR
GOLD03	EffectiveIR preserves ERROR stage
GOLD04	Canonical Scena materialises ERROR stage
GOLD05	Existing ON_ERROR transition preserved
GOLD06	Canonical error available through error.*
GOLD07	Original diagnostic identity preserved
GOLD08	Handled-and-continued path
GOLD09	Handled-and-terminated path
GOLD10	Unhandled terminal failure
GOLD11	Failed-but-complete execution
GOLD12	Deterministic handler selection
GOLD13	Deterministic double-run evidence
GOLD14	Journalled error disposition
GOLD15	Recorded replay preserves outcome
GOLD16	Existing WS-7 and LE-M1..M3 golden behaviour preserved

16/16 PASS required.

23. Dark Acceptance
LE-M4-DARK01..DARK20
Fixture	Required rejection
DARK01	Governance refusal cannot be intercepted
DARK02	Critical policy error cannot be handled as success
DARK03	Unknown ERROR stage target
DARK04	Invalid ERROR-stage configuration
DARK05	Missing error context
DARK06	Invalid canonical error identity
DARK07	Unsupported handler syntax
DARK08	Block-scoped catch remains rejected
DARK09	try/catch/finally remains rejected
DARK10	Automatic retry remains prohibited
DARK11	Automatic restart remains prohibited
DARK12	Recovery/snapshot invocation prohibited
DARK13	Error evidence cannot be fabricated
DARK14	Original diagnostic identity cannot be overwritten
DARK15	Ambiguous transition selection fails explicitly
DARK16	Missing journal record rejected
DARK17	Tampered journal record rejected
DARK18	Cross-execution replay substitution rejected
DARK19	Provider/tool reinvocation during replay prohibited
DARK20	Registry/CSP rediscovery during replay prohibited

20/20 PASS required.

24. Integration Acceptance
LE-M4-INT01..INT18
Fixture	Required integration
INT01	Chord source parses
INT02	AST carries ERROR anchor
INT03	FileIR carries ERROR stage
INT04	EffectiveIR preserves stage type
INT05	Canonical Scena materialises ERROR stage
INT06	Runtime dispatches existing ERROR executor
INT07	Existing ON_ERROR transition selects handler
INT08	error.* binding resolves
INT09	Governance refusal precedence preserved
INT10	Canonical taxonomy preserved
INT11	Original diagnostic identity preserved
INT12	Failed-but-complete termination
INT13	Journal integrity
INT14	Replay reconstructs error disposition
INT15	Zero provider/tool reinvocation
INT16	Zero Registry/CSP rediscovery
INT17	Sutarti delegated execution compatibility
INT18	Production CLI end-to-end error-handling execution

18/18 PASS required.

At least one INT18 fixture SHALL exercise a real authored Chord through the ordinary production bootstrap pathway.

25. Error-Handling Acceptance
LE-M4-EH01..EH12
Gate	Required result
EH01	Existing ERROR executor reused
EH02	Existing ON_ERROR semantics preserved
EH03	Governance refusal uninterceptable
EH04	Handler eligibility preserved
EH05	Canonical error identity preserved
EH06	Original diagnostic identity preserved
EH07	error.* visibility bounded
EH08	Handled-and-continued behaviour preserved
EH09	Handled-and-terminated behaviour preserved
EH10	Failed-but-complete outcome supported
EH11	No automatic restart/recovery
EH12	Journal/replay evidence deterministic

12/12 PASS required.

26. Final LE-M4 Acceptance Criteria
LE-M4-AC01..AC26
Gate	Mandatory result
AC01	ENTRY01..ENTRY16 PASS
AC02	Certified surfaces verified
AC03	Strict parser regeneration complete
AC04	ERROR stage author-reachable
AC05	Existing ERROR executor reused
AC06	ON_ERROR transition preserved
AC07	error.* binding preserved
AC08	Governance refusal preserved
AC09	Canonical error taxonomy preserved
AC10	Original diagnostic identity preserved
AC11	Handler eligibility preserved
AC12	Handled-and-continued path preserved
AC13	Handled-and-terminated path preserved
AC14	Failed-but-complete termination demonstrated
AC15	No automatic restart/recovery
AC16	Pause #12 compliance verified
AC17	Journal integrity preserved
AC18	Recorded replay preserved
AC19	GOLD01..GOLD16 PASS
AC20	DARK01..DARK20 PASS
AC21	INT01..INT18 PASS
AC22	EH01..EH12 PASS
AC23	Full-unit and targeted regression reconciled
AC24	XM8/M7/parser drift fully attributed
AC25	FM-M9 production conformance demonstrated
AC26	Final milestone recommendation returned

26/26 PASS required.

27. Regression Requirements

Mandatory targeted populations:

WS-7 W7-M2 taxonomy.
W7-M3 error propagation.
W7-M4 transition routing.
W7-M6 error-termination replay.
WS6-D D2 conditionals.
LE-M1 computed indexing.
LE-M2 immutable publication.
LE-M3 for each and with.
WS-1 golden fidelity.
WS-3 binding.
MVP-R1/R2.
RC-WS5A provider binding.
Sutarti delegation.
CLI integration.
XM8 lockdown.
M7 preservation.
Full-unit regression

Mandatory once after the consolidated parser-regeneration cycle.

Accepted LE-M3 baseline:

11,774 passed / 4 attributed failures / 12 skipped / 400 subtests / 0 errors.

Three failures are historical preservation qualifications.

The fourth was the subsequently graduated EMJ-W12 fixture assertion.

Any new failure must be individually attributed.

28. Required Deliverables

LE-M4-D01: Opening Baseline and Certified-Surface Register.

LE-M4-D02: Authored ERROR Stage Contract.

LE-M4-D03: Grammar/Parser Regeneration Evidence.

LE-M4-D04: AST/FileIR/EffectiveIR Carriage.

LE-M4-D05: Canonical Scena Materialisation.

LE-M4-D06: ERROR Executor and ON_ERROR Compatibility.

LE-M4-D07: Error Binding and Diagnostic Visibility.

LE-M4-D08: Governance and Refusal.

LE-M4-D09: Termination and Failed-Complete Evidence.

LE-M4-D10: Journal and Replay.

LE-M4-D11: Golden/Dark/Integration Fixtures.

LE-M4-D12: EH01..EH12 and AC01..AC26 Matrices.

LE-M4-D13: Targeted Regression.

LE-M4-D14: Full-Unit Regression Artifact.

LE-M4-D15: XM8/M7/Parser Drift Ledger.

LE-M4-D16: Final Milestone Recommendation.

29. Stop Conditions

Zed SHALL stop if:

A second error executor is required.
Governance refusal would become interceptable.
Existing ON_ERROR precedence changes.
Error evidence would be fabricated.
Handler-visible diagnostics expose restricted information.
Journal integrity is weakened.
Replay requires reinvocation.
Recovery/restart machinery becomes necessary.
Pause #12 requires an ungranted exception.
Parser regeneration cannot be reconciled.
A locked grammar epoch requires separate authority.
An excluded certified surface requires modification.
Unexplained XM8 drift appears.
Historical golden evidence would require rewriting.
LE-M5 implementation becomes necessary.
30. Milestone-End Direction

Zed SHALL:

Record both instruments verbatim.
Verify LE-M4 entry conditions.
Certify minimum changed surfaces.
Implement authored ERROR-stage reachability.
Complete strict parser regeneration.
Execute GOLD01..GOLD16.
Execute DARK01..DARK20.
Execute INT01..INT18.
Complete EH01..EH12.
Run targeted regression.
Run mandatory full-unit suite.
Reconcile XM8/M7/parser drift.
Complete AC01..AC26.
Produce D01..D16.
Append session log and active tranche additively.
Return GREEN / AMBER / RED.
Request ACCEPT / HOLD / RETURN / STOP.
STOP before LE-M5.
FINAL AUTHORITY DETERMINATIONS

D-1: LE-M3 is ACCEPTED GREEN.

D-2: Pre-M4 documentation reconciliation is ACCEPTED GREEN.

D-3: LE-M4 Model A′ implementation is COMMISSIONED SUBJECT TO ENTRY GATES.

D-4: Existing ERROR-stage runtime semantics SHALL be reused.

D-5: Existing ON_ERROR transition semantics remain binding.

D-6: Governance refusal remains uninterceptable.

D-7: Failed-but-complete termination SHALL remain distinct from restart/recovery.

D-8: No block-scoped handlers or try/catch/finally are authorised.

D-9: Pause #12 remains binding.

D-10: Strict parser regeneration and full-unit regression are mandatory.

D-11: Golden, dark, integration and error-handling acceptance populations are mandatory.

D-12: FM-M9 production conformance is mandatory.

D-13: XM8, M7, FCQR and all thirteen standing pauses remain binding.

D-14: LE-M5 requires separate Authority release.

D-15: Final WS-LE preservation remains mandatory.

D-16: No remote push is authorised.

Authority Sign-off

Authority: figurativelycthulhu

Disposition: ACCEPT LE-M3 AND DOCUMENTATION RECONCILIATION; AUTHORISE LE-M4 MODEL A′ IMPLEMENTATION

LE-M3: ACCEPTED
Documentation matrices: ACCEPTED
LE-M4: AUTHORISED SUBJECT TO ENTRY GATES
ERROR stage: AUTHOR-REACHABILITY IMPLEMENTATION
ON_ERROR: EXISTING CONTRACT PRESERVED
Pause #12: BINDING
LE-M5: NOT RELEASED
XM8: LOCKED
Remote push: NOT AUTHORISED

End of Authority Instruments.
