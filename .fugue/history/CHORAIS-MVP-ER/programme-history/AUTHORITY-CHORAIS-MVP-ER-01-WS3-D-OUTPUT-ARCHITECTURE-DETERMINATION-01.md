# AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-OUTPUT-ARCHITECTURE-DETERMINATION-01
Authority Determination: Composition-Level Output, Parser Preservation and WS3-D Implementation Continuation

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS3-D
Classification: Architectural ratification and bounded implementation-scope amendment
Status: DRAFT FOR ISSUE

1. Opening acceptance

The Authority ACCEPTS WS3-D0 as PASS WITH CONDITIONS.

The accepted opening findings are:

Existing memory infrastructure is sufficient for WS3-D1–D4.
memory. is the remaining vocabulary-only reference root.
error. is already operational.
SQLite persistence may be enabled explicitly while in-memory storage remains the default.
Existing governance mechanisms remain authoritative.
Composition output requires a separate architectural determination.

WS3-D1–D4 MAY PROCEED within the existing commission.

2. Output architecture determination

The Authority SELECTS OPTION B: DECLARATIVE COMPOSITION-LEVEL OUTPUT.

The implementation SHALL extend the existing assembly-scoped output mechanism to Chord Scena compositions.

The following are authorised:

Reuse existing output and outputs language tokens.
Add the minimum Scena-level grammar production.
Add the corresponding parser AST representation.
Carry declarations through existing IR structures wherever possible.
Extend lowering to produce existing runtime output_bindings.
Consume the existing terminal-stage output-resolution pathway.
Present declared outputs through the existing CLI presentation boundary.

The implementation SHALL NOT introduce a competing output mechanism.

3. Output semantics

A declared composition output SHALL:

Resolve through the accepted WS3-A binding model.
Consume WS3-B eligible join results.
Support WS3-C transformation chains.
Support governed memory. references once WS3-D realises them.
Preserve underlying value types.
Fail explicitly on unresolved or prohibited references.
Preserve provenance and replay.

Output SHALL NOT imply persistence.

Memory persistence SHALL NOT imply output publication.

4. CLI presentation

The Authority authorises bounded presentation changes supporting:

Human-readable declared output.
Structured, machine-readable declared output.
Preservation of the existing full canonical execution envelope.

The existing CLI result contract SHALL remain available.

No frozen RuntimeResult shape change is authorised.

5. Parser-change controls

Because Option B introduces Scena-level authoring, the following sequence is mandatory:

Record a local rollback commit or verified immutable baseline.
Inspect scripts/rebuild_chord_parser.sh.
Preserve the current chord/parser/ast.py implementation independently.
Amend the authoritative G4 grammar source first.
Align spec/chord.ebnf to the resulting G4.
Execute the canonical rebuild script.
Reconcile generated parser changes.
Verify previous AST modifications remain present.
Complete minimal IR and lowering carriage.
Run the complete Chord fixture and regression corpus.

No remote push is authorised.

Any unexpected parser or AST change requires an implementation stop.

6. Acceptance tests
ID	Requirement
OUT-B01	Scena-level output declaration parses
OUT-B02	Output survives AST, IR and EffectiveIR
OUT-B03	Existing assembly output remains unchanged
OUT-B04	Literal output returned correctly
OUT-B05	inputs.* output resolves
OUT-B06	stages.* output resolves
OUT-B07	joins.* output exposes only eligible results
OUT-B08	memory.* output respects governance
OUT-B09	WS3-C transformation chain is honoured
OUT-B10	Missing reference fails explicitly
OUT-B11	Refused value is not disclosed
OUT-B12	Structured output preserves type
OUT-B13	Human-readable CLI output is correct
OUT-B14	Full canonical envelope remains available
OUT-B15	Output does not persist automatically
OUT-B16	Memory write does not publish automatically
OUT-B17	Provenance and replay remain attributable
OUT-B18	Existing Chord sanity and regression suites pass
7. System Probe acceptance

Zed SHALL demonstrate:

system_name → declared composition output.
greet → declared composition output.
QUORUM-selected delayed_echo results → declared output.
Memory retrieval → transformation → declared output.
Governance refusal → no prohibited output.

These must execute from actual Chord source through the canonical runtime.

8. Preservation

The existing interim XM8 deferral remains binding.

Every modified pinned surface SHALL receive an attributable ledger entry.

The Executor SHALL run lockdown validation and reconcile discrepancies by exact path and digest.

No XM8 manifest modification or re-freeze is authorised.

9. Stop conditions

Implementation SHALL stop if:

A frozen RuntimeResult or intrinsic tool contract must change.
New output semantics require a competing resolver.
Existing assembly output behaviour regresses.
Parser regeneration removes accepted AST behaviour.
Governance can be bypassed through output publication.
Structured values are silently stringified.
An excluded surface requires modification.
Unexplained XM8 drift appears.
10. Final determination

WS3-D0: ACCEPTED WITH CONDITIONS.

WS3-D1–D4: AUTHORISED TO CONTINUE.

WS3-D5: OPTION B RATIFIED.

COMPOSITION-LEVEL OUTPUT: BOUNDED LANGUAGE EXTENSION AUTHORISED.

CLI PRESENTATION: BOUNDED INTEGRATION AUTHORISED.

FROZEN RESULT CONTRACTS: PRESERVED.

XM8 RE-FREEZE: DEFERRED.

WS-5: NOT OPENED.

Authority: figurativelycthulhu
Disposition: OPTION B APPROVED; WS3-D IMPLEMENTATION MAY PROCEED UPON ISSUE

End of Authority Determination.

---

# ADDENDUM WS3-D-OUTPUT-01
Authority Addendum: Mandatory CLI Composition Output Block

Parent instrument: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-OUTPUT-ARCHITECTURE-DETERMINATION-01
Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS3-D, Memory, Persistence and Composition Output
Classification: Binding CLI presentation and acceptance addendum
Status: DRAFT FOR ISSUE

1. Purpose

The Authority directs that Chord-authored composition outputs SHALL be presented in a dedicated, expanded output block whenever a composition is executed using:

chord run
chorais run

The output block SHALL be independent of:

Trace level.
Verbosity level.
Debug settings.
Diagnostic logging.
Runtime telemetry configuration.

A declared output is part of the composition result, not optional diagnostic information.

2. Mandatory Output Behaviour

When a Chord composition declares one or more outputs, the CLI SHALL display a dedicated:

OUTPUTS

section.

The section SHALL:

Appear automatically.
Be expanded by default.
Display every successfully resolved declared output.
Preserve authored output names.
Preserve declared output ordering.
Distinguish successful, missing, failed and refused outputs.
Present structured values intelligibly.
Remain visible when trace and debug output are disabled.

No additional CLI flag shall be required to display declared outputs.

3. Proposed Presentation

For a composition declaring:

system_name
greeting
selected_results

The human-readable CLI presentation should resemble:

OUTPUTS
=======

system_name:
  Linux

greeting:
  Hello Calum

selected_results:
  - B
  - C


This is an illustrative presentation, not a prescribed byte-for-byte format.

The actual output values SHALL originate from the canonical resolved composition-output contract, and should be compliant with the output format provided by the --output parameter (for chord run) or JSON for chorais run

The CLI SHALL NOT independently resolve references.

4. Output Block Visibility
OUT-BLOCK-1: Always Visible

If a composition declares outputs, the output section SHALL appear regardless of trace level.

OUT-BLOCK-2: Expanded by Default

The output section SHALL display its contents without requiring user interaction.

OUT-BLOCK-3: Independent of Logging

The section SHALL not be suppressed by:

Quiet diagnostic settings.
Disabled tracing.
Reduced verbosity.
Disabled telemetry.
OUT-BLOCK-4: No Declared Outputs

Where a composition declares no outputs, the CLI SHALL preserve existing behaviour.

An empty output section is not required.

OUT-BLOCK-5: Failure Integrity

Where output resolution fails, the CLI SHALL display an explicit failure indication rather than an empty successful output.

OUT-BLOCK-6: Refusal Integrity

A governance-refused value SHALL NOT be displayed.

The output block may display the attributable refusal status and permitted diagnostic information.

5. Structured Output

Machine-readable execution modes SHALL preserve the canonical output values and types.

For example:

{
  "outputs": {
    "system_name": "Linux",
    "greeting": "Hello Calum",
    "selected_results": ["B", "C"]
  }
}


The example is illustrative.

Requirements
Numeric values remain numeric.
Boolean values remain Boolean.
Collections remain structured.
Explicit null values remain distinguishable from missing values.
Refused values are not disclosed.
Output names remain stable.
The canonical result envelope remains available.

Structured output SHALL NOT be converted into a human-readable text block.

Instead, the dedicated output section SHALL be represented as a structured field within the existing supported result presentation.

6. Output Versus Trace

The Authority establishes the following distinction.

Information	Visibility
Declared composition outputs	Always displayed
Output resolution failure	Always reported
Governance refusal affecting output	Always reported safely
Execution trace	Controlled by trace settings
Debug information	Controlled by debug settings
Internal runtime state	Not displayed by default
Provenance detail	Available through existing evidence mechanisms

Trace settings SHALL NOT determine whether declared outputs are published.

7. CLI Integration Boundary

The Executor SHALL reuse the existing CLI presentation pathway.

The accepted WS3-D architecture identifies the existing presentation point in:

chorais/cli/main.py

The implementation SHALL:

Consume the canonical resolved output values.
Preserve the existing result envelope.
Add the dedicated presentation section.
Avoid modifying the frozen RuntimeResult shape.
Avoid introducing a second output resolver.
Avoid printing directly from stage executors.
Preserve existing command exit behaviour.

The Executor SHALL verify that both CLI commands reach the same output contract.

If either command uses a separate presentation route, Zed SHALL identify the smallest conformant integration.

8. Acceptance Test Matrix
ID	Scenario	Required outcome
OB-01	chord run with declared output	OUTPUTS block visible
OB-02	chorais run with declared output	OUTPUTS block visible
OB-03	Trace disabled	Outputs still visible
OB-04	Minimum verbosity	Outputs still visible
OB-05	Debug disabled	Outputs still visible
OB-06	Multiple outputs	All displayed in declared order
OB-07	String output	Correct value
OB-08	Numeric output	Type preserved
OB-09	Boolean output	Type preserved
OB-10	Structured output	Structure preserved
OB-11	Join-selected output	Only eligible values displayed
OB-12	Memory output	Governed retrieved value displayed
OB-13	Missing reference	Explicit failure
OB-14	Governance refusal	No restricted value disclosed
OB-15	No declared outputs	Existing CLI behaviour preserved
OB-16	Structured CLI mode	Outputs represented as structured data
OB-17	Full canonical envelope	Remains accessible
OB-18	Repeated execution	Stable output ordering
OB-19	Output without memory write	No persistence side effect
OB-20	Memory write without output	No implicit publication
9. System Probe Conformance

The Executor SHALL demonstrate the output block using existing System Probe operations.

SP-OB-1: Simple output

Invoke system_name.

Declare its result as composition output.

Verify the OUTPUTS block appears through both CLI commands.

SP-OB-2: Transformed output

Invoke greet with a resolved and transformed value.

Verify the displayed output matches the actual subprocess result.

SP-OB-3: Join output

Execute three delayed_echo participants.

Apply quorum_2.

Declare the eligible selected results as composition output.

Verify the OUTPUTS block contains the selected population.

SP-OB-4: Memory output

Retrieve a persisted value.

Declare it as composition output.

Verify that retrieval does not create an additional memory write.

SP-OB-5: Refused output

Attempt to publish a governance-restricted value.

Verify refusal is visible without disclosing the value.

All five scenarios SHALL originate from actual Chord source.

10. Mandatory Acceptance Gates
OB-G1: Visibility

Declared outputs appear through both CLI commands, independently of trace settings.

OB-G2: Canonical Consumption

The output block consumes the existing canonical output result.

OB-G3: Type Integrity

Structured values retain their types.

OB-G4: Governance

Restricted values cannot be disclosed.

OB-G5: Failure Integrity

Missing or failed outputs cannot appear as successful values.

OB-G6: Compatibility

Existing CLI behaviour and canonical envelopes remain available.

OB-G7: End-to-End Evidence

System Probe demonstrates the complete Chord-to-CLI output pathway.

OB-G8: Regression

Existing CLI, runtime, Chord and System Probe tests remain green.

11. Fixture and Documentation Requirements

The Executor SHALL add or reuse .chord fixtures covering:

Single output.
Multiple outputs.
Structured output.
Join-selected output.
Memory output.
Missing output reference.
Governance-refused output.

Run:

scripts/chord-sanity-all


The Executor SHALL also update the existing documentation designators:

docs/examples-matrix.md
docs/walkthrough-matrix.md
docs/tutorials-matrix.md

No complete tutorial production is authorised.

12. Implementation Boundaries
Permitted
Bounded CLI presentation changes.
Additive output-block formatting.
Existing output-binding consumption.
Additive CLI and integration tests.
Chord fixtures.
Documentation-matrix updates.
Interim XM8 evidence.
Not authorised
New Chord output syntax beyond the parent determination.
Frozen RuntimeResult changes.
Intrinsic tool executor changes.
New output-resolution machinery.
New memory architecture.
System Probe modifications.
Governance bypass.
XM8 manifest re-freeze.
Remote Git push.

Any required change outside these boundaries SHALL return to the Authority.

13. Stop Conditions

The Executor SHALL stop if:

Either CLI cannot expose canonical outputs without changing a frozen contract.
The output block requires a second resolver.
Output visibility depends on trace settings.
Structured values require lossy conversion.
Governance-refused values become visible.
A failed output is reported as successful.
Existing CLI exit behaviour changes unexpectedly.
An excluded surface requires modification.
Parser regeneration loses accepted AST behaviour.
Unexplained XM8 drift appears.
14. Required Deliverables

OB-D1: CLI Output Presentation Design.

OB-D2: chord run and chorais run Integration Report.

OB-D3: OB-01..OB-20 Acceptance Matrix.

OB-D4: SP-OB-1..SP-OB-5 End-to-End Evidence.

OB-D5: Structured Output and Type Integrity Report.

OB-D6: Governance and Failure Presentation Report.

OB-D7: Chord Fixture and Sanity Report.

OB-D8: Regression and Interim XM8 Report.

OB-D9: Documentation Designator Updates.

OB-D10: Authority Completion Recommendation.

15. Final Authority Direction

The Authority determines:

DECLARED COMPOSITION OUTPUTS SHALL ALWAYS BE PRESENTED.

OUTPUTS SHALL APPEAR IN A DEDICATED, EXPANDED CLI BLOCK.

TRACE AND VERBOSITY SETTINGS SHALL NOT SUPPRESS DECLARED OUTPUTS.

STRUCTURED OUTPUT TYPES SHALL BE PRESERVED.

GOVERNANCE REFUSALS SHALL NOT DISCLOSE RESTRICTED VALUES.

THE EXISTING CANONICAL RESULT CONTRACT SHALL REMAIN AUTHORITATIVE.

This addendum supplements WS3-D5 and the existing OUT-01..OUT-18 acceptance requirements.

No additional runtime architecture is authorised.

Sign-off

Authority: figurativelycthulhu
Addendum: WS3-D-OUTPUT-01
Parent: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-OUTPUT-ARCHITECTURE-DETERMINATION-01
Classification: BINDING CLI OUTPUT PRESENTATION
Output visibility: ALWAYS ON FOR DECLARED OUTPUTS
Trace dependency: NONE
Additional implementation authority: BOUNDED PRESENTATION ONLY

End of Addendum.
