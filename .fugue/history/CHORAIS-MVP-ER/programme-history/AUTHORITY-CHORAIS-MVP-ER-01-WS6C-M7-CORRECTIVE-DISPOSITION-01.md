# AUTHORITY-CHORAIS-MVP-ER-01-WS6C-M7-CORRECTIVE-DISPOSITION-01

WS6-C M7: Authority Review and Corrective Disposition

Authority: figurativelycthulhu
Milestone: M7, Live Conformance and Integration
Disposition: RETURN FOR BOUNDED CORRECTION

1. Authority Assessment

The Executor has correctly identified and respected a certified-surface boundary.

The M7 evidence demonstrates that the existing WS5-C native-output contract prevents live multiple-document materialisation, even though the WS6-C runtime supports it.

This is an integration-contract limitation, not evidence that the R-28 materialisation implementation is defective.

Accepted results
Area	Result
LIVE-G0	15/15 PASS per batch
Live invocations	35 across five bounded batches
M7 acceptance	13 PASS / 7 FAIL
Full unit regression	10,923 passed, 12 skipped
Chord sanity	175/175 PASS
XM8 unexplained drift	Zero
XM7 unexplained differences	Zero
Registry modifications	None
Consensus-engine wiring	None

The seven failed M7 gates remain outstanding.

WS6-C implementation acceptance is not yet complete.

2. R-28 Remediation Decision
Authority Determination: SELECT OPTION (A)

The Authority REJECTS options (B) and (C) as insufficient for the intended WS6-C acceptance contract.

Option B: Reclassification

Reclassifying live multiple-output requirements to component evidence would weaken the accepted live conformance standard.

NOT APPROVED.

Option C: Single-output live variant

Using min_outputs=1 would not demonstrate the required multiple-output capability or indexed access beyond output zero.

NOT APPROVED.

Option A: Narrow certified-surface amendment

APPROVED IN PRINCIPLE, SUBJECT TO THE CONTROLS BELOW.

The permitted correction is limited to the WS5-C native-output representation used for authored multiple-output personas.

No general provider redesign is authorised.

3. Certified-Surface Amendment
Newly authorised surface

chorais/runtime/persona_executor.py

Permitted region

_io_schema_to_native_format

And the minimum directly associated prompt-format construction required to honour authored multiple-output semantics.

Authorised behaviour

Zed MAY:

Detect an explicitly authored multiple-output declaration.
Preserve existing single-output native-format behaviour unchanged.
Select a bounded, provider-compatible representation for multiple-output materialisation.
Preserve strict downstream parsing and CIET validation.
Preserve authored minimum and maximum cardinality.
Preserve existing governance and invocation ceilings.
Fail explicitly where the provider cannot honour the required representation.
Preferred technical approach

Use an array-compatible native schema if the existing authorised provider contract supports it.

If not, Zed MAY use a narrowly scoped multiple-output prompt representation without the single-object native-format constraint, provided strict parsing and CIET validation remain mandatory.

No silent fallback between these approaches is permitted.

Prohibited modifications
Provider transport changes.
Registry modifications.
Consensus-engine wiring.
Governance bypass.
General prompt rewriting.
Single-output schema changes.
Unauthorised provider/model substitution.
Response repair.
New materialisation engine.
4. Mandatory Corrective Acceptance

Before resuming live testing, Zed SHALL demonstrate:

FIX-C01: Multiple-output declarations are correctly identified.

FIX-C02: Single-output native-format behaviour remains byte-compatible.

FIX-C03: Multiple-output native representation permits at least two documents.

FIX-C04: Authored cardinality remains enforced.

FIX-C05: Strict parsing and CIET validation remain effective.

FIX-C06: Invalid or malformed outputs fail explicitly.

FIX-C07: No response repair or silent fallback occurs.

FIX-C08: No provider transport or governance modification occurs.

FIX-C09: Targeted WS5-C/WS6-C regression passes.

FIX-C10: All new protected-file drift is recorded.

Mandatory design evidence

Zed SHALL record:

Existing single-output native schema.
Proposed multiple-output representation.
Provider compatibility evidence.
Exact code diff.
Any change to prompt-format behaviour.
Negative-path tests.
Resulting digest.
5. Live Conformance Resumption

Following FIX-C01..FIX-C10 PASS, Zed SHALL:

Re-run LIVE-G0.
Confirm the authorised remote Ollama endpoint.
Use gemma4:12b.
Execute the smallest bounded live batch covering the outstanding gates.
Demonstrate at least two materialised documents from an actual live invocation.
Demonstrate alias-indexed outputs.1 downstream binding.
Demonstrate strict parsing and CIET validation.
Demonstrate complete successful Scena execution.
Demonstrate recorded replay with zero additional provider calls.
Preserve all previous live failure evidence.
Outstanding gates
M7-A03
M7-A04
M7-A05
M7-A06
M7-A07
M7-A08
M7-A18

All seven SHALL PASS.

No mock or component evidence may substitute for these live requirements.

6. Regression Policy

The previously completed full unit suite is accepted as the pre-correction baseline:

10,923 passed / 12 skipped / zero failed.

Because the corrective change affects runtime behaviour, Zed SHALL:

Run targeted WS5-C and WS6-C tests.
Run relevant provider-format and materialisation tests.
Run the complete unit suite once against the corrected final behavioural baseline.
Remediate and rerun if failures occur.

No full-suite rerun is required solely for later manifest or golden-fixture preservation.

7. XM8 and XM7 Preservation
XM8

The Authority acknowledges:

Starting manifest: 7d4c4093….
Membership: 399.
Nine existing attributed pinned discrepancies.
Zero unexplained drift.

The newly authorised persona_executor.py change SHALL be recorded as an additional authorised drift entry.

No XM8 re-freeze is authorised yet.

XM7

The Authority accepts the reported attribution of the single Effective IR golden-fingerprint discrepancy to the authorised M2/M3 changes.

The correction remains:

PROPOSED, NOT AUTHORISED.

Zed SHALL preserve the original fixture until a separate preservation disposition.

8. Corrective Return Package

Zed SHALL produce:

WS6C-M7-FIX-D01: Certified-Surface Correction Report.

WS6C-M7-FIX-D02: FIX-C01..FIX-C10 Gate Matrix.

WS6C-M7-FIX-D03: Corrected Live Conformance Evidence.

WS6C-M7-FIX-D04: Final Regression Report.

WS6C-M7-FIX-D05: Updated XM8/XM7 Preservation Proposal.

WS6C-M7-FIX-D06: Updated M7 Acceptance Matrix.

WS6C-M7-FIX-D07: Remaining Qualifications and Authority Recommendation.

The Executor SHALL return one consolidated corrective package.

9. Continuing Governance

The Authority confirms:

WS6-A/B remain CLOSED.
WS6-C remains OPEN.
WS6-D remains COMMITTED BUT UNOPENED.
R-28 remains OPEN.
R-17/R-27/R-29/R-30 remain OPEN.
Pause #1's WS6-C exception remains bounded.
Pause #2 continuing-use permission remains bounded.
Pause #5 and O-R10 remain binding.
Consensus engine remains unwired.
No remote push is authorised.
10. Final Authority Determination

D-1: M7 is RETURNED FOR BOUNDED CORRECTION.

D-2: Remediation Option A is SELECTED.

D-3: persona_executor.py receives a NARROW CERTIFIED-SURFACE EXCEPTION.

D-4: FIX-C01..FIX-C10 are MANDATORY.

D-5: The seven outstanding M7 gates remain MANDATORY LIVE ACCEPTANCE.

D-6: Full unit regression SHALL be repeated against the corrected behavioural baseline.

D-7: XM8 and XM7 preservation remain SEPARATELY AUTHORISED.

D-8: WS6-C implementation acceptance and closure remain AUTHORITY-RESERVED.

D-9: No remote push or publication authority is granted.

Authority Sign-off

Authority: figurativelycthulhu

Disposition: AUTHORISE NARROW WS5-C NATIVE-FORMAT CORRECTION AND RETURN M7 FOR LIVE CONFORMANCE

M7: CORRECTION REQUIRED
R-28: OPEN
Certified surface: persona_executor.py, narrow exception
Live gates: Seven outstanding
XM8/XM7: Preservation pending
WS6-C closure: Not authorised
Remote push: Not authorised

End of Authority Corrective Disposition.
