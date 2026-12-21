MVP-R2 / FM-M9: Authority Checkpoint Disposition

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01

Disposition: GREEN. ACCEPT FM-M9 ADOPTION. ACCEPT PB-2 ASSESSMENT. RATIFY S2. RELEASE W7-M5 FOR SEPARATE IMPLEMENTATION COMMISSION.

The PB-2 investigation establishes an important correction to the earlier MVP audit: authored tool execution already works through the production CLI when the accepted tool-stage anchor is used. The remaining issue is that onboarding and documentation examples teach an unsupported composite form and reference tools absent from the production registry.

The Authority should therefore preserve the accepted runtime contract rather than introduce a new stage-typing behaviour merely to accommodate incorrect examples.

1. FM-M9 Methodology Adoption

Determination: ACCEPTED AND COMPLETE.

The FM-M9-METHODOLOGY-ADOPTION-EVIDENCE-01.md confirms that the FM-M9 designation was available and has been allocated. The methodology instrument, adoption record and index have been recorded under .fugue/history/governance/FM-M9/.

Binding status

FM-M9 is now an adopted Fugue methodology requirement.

It establishes:

Role-appropriate production-surface conformance.
Tranche-level production acceptance.
Explicit security and governance exceptions.
No automatic exposure of internal functionality.
Successor-owned downstream dependencies.
Golden and dark tests retained as legitimate evidence.
Prospective application only.

The existing FM-M7 execution model remains unchanged.

No additional FM-M9 adoption cycle is required.

2. PB-2 Assessment Acceptance

The Authority accepts:

Population	Result
PB2-C01..C12	12/12 evidenced
PB2-D01..D10	10/10 delivered
Behavioural modifications	Zero
Unexplained XM8 drift	Zero

The assessment correctly distinguishes the two authored tool-stage forms.

Accepted executable form
stage Generate: tool {
    tool LlmGenerate(
        provider_id: "provider.default",
        prompt: "hello"
    )
}


This form produces stage_type="tool" and executes through the existing governed DefaultToolInvoker.

Accepted fail-closed form
stage Generate {
    tool LlmGenerate(
        provider_id: "provider.default",
        prompt: "hello"
    )
}


Without the explicit tool-stage anchor, the stage remains custom.

The existing runtime.stage.invocations_unexecuted refusal is intentional and contractually protected.

3. PB-2 Architectural Adjudication
S2: RATIFIED

The Authority selects S2: preserve runtime behaviour and correct authored examples.

Reasons
Tool execution is already production-reachable.
The existing syntax distinguishes stage type explicitly.
The current refusal preserves WS-1 EBC-1A/1F guarantees.
S1 would require changing XM8-locked builder behaviour.
S1 would require rewriting accepted WS-1 golden expectations.
The examples reference tools not registered in production.
S2 avoids unnecessary runtime and parser changes.
S1: NOT AUTHORISED

Automatic promotion of exclusively-tool composite stages to stage_type="tool" is rejected for this remediation.

No change is authorised to:

chord/ir/builder.py
chorais/runtime/stage_executor.py
WS-1 golden loudness assertions.

Explicit stage anchoring remains the accepted authoring contract.

4. PB-2 Production-Conformance Disposition

The Authority determines:

PB-2's original claim of complete tool-execution unavailability is superseded.

The actual position is:

Capability	Disposition
Anchored authored tool execution	PRODUCTION-REACHABLE
Existing ToolInvoker	ACCEPTED
Composite custom-stage tool execution	INTENTIONALLY REFUSED
Onboarding examples	REMEDIATION REQUIRED
Documentation examples	REMEDIATION REQUIRED
Tool-stage journal integration	RECORDED LIMITATION
Tool-stage recorded replay	RECORDED LIMITATION
Important distinction

Production reachability is established by the accepted runtime path, but final FM-M9 conformance still requires executable CLI acceptance evidence.

The PB2-F01..F16 fixtures remain future acceptance requirements. They were specified during the assessment, not executed as a passing population.

5. Required PB-2 Remediation

The Authority directs preparation of:

AUTHORITY-CHORAIS-MVP-ER-01-MVP-R2-ANCHORED-TOOL-STAGE-EXAMPLES-AND-PRODUCTION-CONFORMANCE-COMMISSION-01

Authorised scope to propose
Correct onboarding examples to use explicit : tool anchors.
Replace unavailable tool names with registered production capabilities.
Correct affected documentation examples.
Preserve the original examples as historical evidence.
Execute the corrected examples through the production CLI.
Preserve governance refusal.
Preserve existing WS-1 golden loudness tests.
Demonstrate typed tool output and downstream binding.
Reconcile tool-stage journal/replay limitations.
Return FM-M9 production-conformance evidence.
Scope boundary

This should be a docs/fixtures and production-acceptance commission, not a runtime implementation commission.

No product-source modification or golden-pin rewrite is justified by the S2 decision.

Replay qualification

The C10 findings remain outstanding:

Tool-stage accepted-output journalling is absent.
Tool-stage provider evidence is not included in the CLI envelope's provider-resolution hash.
Full tool-stage recorded replay remains unproven.

These SHALL be recorded as successor-owned obligations, not silently declared complete.

6. W7-M5 Release Decision

Determination: RELEASE WITH CONDITIONS.

The PB-2 architectural question is now resolved.

The remaining conditions are specific to W7-M5 implementation entry.

Gate	Status
M5-R01: MVP-R1 accepted	PASS
M5-R02: PB-2 scope adjudicated	PASS, S2
M5-R03: PB-2/M5 dependency determined	PASS, independent
M5-R04: Exact certified surfaces approved	PENDING M5 COMMISSION
M5-R05: XM8/M7 drift reconciled	PASS, attributed
M5-R06: Pause #6 reviewed	PENDING M5 ENTRY
M5-R07: R-29 contract preserved	PASS
M5-R08: Governance/provider conflicts	PASS WITH RECORDED LIMITATIONS
M5-R09: Separate M5 commission issued	PENDING
Release rule

PB-2 documentation remediation need not block W7-M5.

However, W7-M5 SHALL not begin behavioural edits until its certified-surface schedule and Pause #6 position are accepted.

The existing R29-AC01..AC12 and R29-F01..F16 requirements remain binding.

7. Preservation and Governance

The Authority confirms:

XM8 SHA-256:

43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b

Membership: 405
Version: X.M.8
Status: LOCKED

The fourteen previously attributed WS-7 discrepancies remain unresolved.

All thirteen standing pauses remain binding.

FCQR statuses remain:

R-17: OPEN
R-27: OPEN
R-28: CLOSED
R-29: OPEN
R-30: OPEN

No re-freeze, M7 re-pin, standing-pause change or remote push is authorised.

8. Recording Direction

Zed SHALL:

Record this disposition verbatim.
Mark FM-M9 ADOPTED.
Mark PB-2 assessment ACCEPTED.
Record S2 as the binding architectural decision.
Preserve the S1 alternative and its rejection.
Record anchored tool-stage execution as production-reachable.
Preserve composite-stage loudness.
Record the onboarding/docs remediation obligation.
Preserve the C10 journal/replay limitations.
Record W7-M5 RELEASED WITH CONDITIONS.
Append the checkpoint to the session log.
Update Working State additively.
Preserve XM8.
Make no remote push.
Await separate M5 and R2 implementation commissions.
9. Final Authority Determinations

D-1: FM-M9 methodology adoption is ACCEPTED.

D-2: PB-2 assessment is ACCEPTED.

D-3: S2 is RATIFIED.

D-4: S1 typing promotion is NOT AUTHORISED.

D-5: Anchored tool-stage execution is ACCEPTED AS PRODUCTION-REACHABLE.

D-6: Composite-stage refusal remains BINDING.

D-7: Onboarding and documentation correction is REQUIRED.

D-8: Tool-stage journal/replay gaps remain RECORDED.

D-9: W7-M5 is RELEASED WITH CONDITIONS.

D-10: W7-M5 behavioural implementation requires its own certified-surface commission.

D-11: No XM8 re-freeze, standing-pause change, FCQR mutation or remote push is authorised.

Authority Sign-off

Authority: figurativelycthulhu

Disposition: ACCEPT FM-M9 ADOPTION AND PB-2 ASSESSMENT; RATIFY S2; RELEASE W7-M5 WITH CONDITIONS

FM-M9: ADOPTED
PB-2: S2 SELECTED
Tool execution: ANCHORED FORM ACCEPTED
Composite form: FAIL-CLOSED
R2 examples: COMMISSION REQUIRED
W7-M5: RELEASED WITH CONDITIONS
XM8: 405 MEMBERS, LOCKED
Remote push: NOT AUTHORISED

End of Authority Checkpoint.

Recommended next step

Issue the W7-M5 implementation commission and the bounded R2 examples/conformance commission as separate instruments.

They can proceed independently because the certified surfaces are disjoint, while FM-M9 ensures both return honest production-surface acceptance evidence before the tranche is eventually declared complete.
