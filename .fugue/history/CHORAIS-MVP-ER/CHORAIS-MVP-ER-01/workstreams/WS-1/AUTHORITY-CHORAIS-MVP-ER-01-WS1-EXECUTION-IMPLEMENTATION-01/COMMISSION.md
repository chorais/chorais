# AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01
Authority Implementation Commission
Chord Execution Fidelity, Canonical Plugin Invocation and System Probe Realisation

Commissioning Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS-1, Chord and Chorais Execution Alignment
Classification: Bounded implementation and conformance commission
Status: DRAFT FOR AUTHORITY ISSUE
Implementation authority: Effective only upon formal issue and recording
Date: 12 December 2026

1. Purpose

The Authority commissions the controlled implementation of the first Chorais MVP Execution Realisation workstream.

The purpose is to establish a faithful, governed and observable execution pathway from Chord-authored declarations to executable Chorais runtime behaviour.

The commission SHALL:

Correct the authorised Chord-to-runtime semantic fidelity gaps.
Eliminate silent loss of executable behaviour within the approved WS-1 scope.
Establish canonical invocation of independently distributed plugin capabilities.
Implement the System Probe reference plugin.
Preserve existing governance, provenance and replay guarantees.
Demonstrate actual plugin execution through the intended Chord end-user pathways.
Establish reusable execution-conformance evidence for subsequent workstreams.

The commission SHALL NOT attempt complete realisation of all Chord language semantics.

Persona, cluster, scheduling, MCP and Lattice capabilities remain subject to subsequent commissions.

Primary outcome

A developer can declare a System Probe capability in Chord and have Chorais resolve, authorise, execute and report that capability through its canonical runtime, without silently discarding authored execution semantics.

2. Authority Basis

This commission consumes the following recorded Authority instruments.

2.1 Consolidated ratification

AUTHORITY-CHORAIS-MVP-ER-01-CONSOLIDATED-RATIFICATION-01

Including:

Audit acceptance.
R1–R5 realisation evidence model.
G-14 Option A′ + D.
EBC-1A..I.
Thirteen standing-pause dispositions.
R-17-6 preservation.
Plugin rulings D9, D10 and D11.

2.2 Tranche opening

AUTHORITY-CHORAIS-MVP-ER-01-TRANCHE-OPENING-AND-RECORD-PROMOTION-01

2.3 Certified-surface ratification

AUTHORITY-CHORAIS-MVP-ER-01-WS1-CERTIFIED-SURFACE-RATIFICATION-01

The CS-B bounded certified-surface grant remains binding.

2.4 Implementation readiness

AUTHORITY-CHORAIS-MVP-ER-01-WS1-IMPLEMENTATION-READINESS-01

The completed D1–D12 package, including:

Class-A permitted-surface schedule.
Class-B semantic-fidelity schedule.
Exclusion and stop-condition register.
C-1..C-6 condition matrix.
R-17-6 carriage record.
WS1-A..WS1-E acceptance framework.

2.5 Commissioning rule

This commission is issued under R-17-4 serial commissioning.

No other workstream is activated by this act.

3. Authority Determination A-1: Version Carriage

The Authority ADOPTS the three-source version-carrier interpretation of the ratified D9 ruling.

3.1 Authoritative declaration

The plugin entry-point name SHALL encode:

Name@Version

For System Probe:

probe@0.1.0

The entry-point declaration is the explicit version-bearing declaration.

3.2 Distribution cross-validation

The supplying distribution's EntryPoint.dist.version SHALL be independently obtained and compared against the declared version.

Comparison SHALL use exact string equality.

3.3 Manifest agreement

The plugin manifest's declared version SHALL match both:

The entry-point declaration.
The supplying distribution's version.

3.4 Failure behaviour

Any missing, empty or inconsistent version SHALL result in explicit fail-closed admission failure.

The implementation SHALL NOT:

Fabricate a version.
Default to 1.0.
Silently normalise 1.0 to 1.0.0.
Introduce identity aliases.
Substitute distribution metadata for an absent declaration.
Register a partially admitted plugin.

3.5 Implementation boundary

The authorised implementation is confined to the existing version-sourcing expressions in:

chorais/execution/admission.py

Including the corresponding extension-tier and category-tier expressions identified in the readiness package.

The change SHALL follow the authorised XM8 freeze/re-freeze process.

Existing tests using synthetic ep.version attributes SHALL be updated to exercise the canonical carrier, without introducing a production compatibility exception solely for test doubles.

A-1: RESOLVED AND AUTHORISED FOR IMPLEMENTATION.

4. Authority Determination A-2: Plugin Invocation Bridge

The Authority ADOPTS OPTION 1 from the readiness assessment.

4.1 Architectural determination

A new, unpinned plugin-invocation bridge SHALL be implemented at the existing workspace-adapter seam.

The bridge SHALL connect canonically admitted and resolved plugin capabilities to the existing governed Chord bootstrap execution pathway.

The canonical bootstrap runtime remains authoritative.

4.2 Permitted implementation

The Authority permits:

A new bridge module implementing the required workspace-adapter interface.
Narrow wiring or injection changes in chord/bootstrap/run_chord.py.
Consumption of existing canonical plugin admission and capability-resolution interfaces.
Delegation of plugin invocations through existing governed tool execution contracts.
Additive conformance tests.

4.3 run_chord.py authority

The Authority grants a narrow, additional certified-surface extension to the previously ratified CS-B scope.

The extension applies exclusively to:

chord/bootstrap/run_chord.py

And only to the workspace-adapter construction and injection points identified in the readiness package.

The modification SHALL:

Preserve the canonical bootstrap loop.
Preserve existing intrinsic tool execution.
Preserve existing provider selection where no plugin capability is declared.
Introduce no competing runtime.
Preserve governance and refusal behaviour.
Preserve trace and replay semantics.
Require an authorised XM8 re-freeze.

This additional permission does not extend the other CS-B permitted surfaces.

4.4 Registry and capability resolution

The bridge SHALL consume the canonical capability-resolution and plugin-registration mechanisms.

It SHALL NOT create:

A second plugin registry.
A parallel capability identity system.
A bespoke admission pathway.
A new governance enforcer.
An unrestricted shell execution facility.

Plugin admission SHALL NOT itself confer invocation authority.

4.5 Frozen tool vocabulary

The intrinsic tool vocabulary remains unchanged.

The bridge SHALL NOT modify:

_TOOL_CAPABILITY_IDS
capability_for_tool_id
Frozen runtime API exports.
Hard-coded intrinsic tool specifications.

Plugin-provided capabilities SHALL participate through the registry-mediated model ratified under D10.

4.6 Fail-closed requirements

An unknown, unadmitted, unresolved or unauthorised plugin capability SHALL fail explicitly.

The bridge SHALL NOT:

Fall back to an unrelated intrinsic tool.
Substitute the default provider.
Silently skip execution.
Report success without invoking the selected capability.
Bypass tool governance.
Invoke a subprocess before authorisation.

4.7 Bridge stop condition

If implementing Option 1 requires modification of:

provider_backed_tools.py
provider_adapter.py
tool_invoker.py
tool_governance.py
Any other excluded certified surface

the Executor SHALL stop and return to the Authority.

A-2: OPTION 1 RATIFIED AND NARROWLY AUTHORISED.

5. Mandatory Opening Gate A-3

Before behavioural implementation begins, the Executor SHALL complete the following verification activities.

These activities are authorised as read-only inspection and non-mutating testing.

A3-1: Unbound-target behaviour

Determine whether an unresolved or unbound tool target:

Fails explicitly.
Falls back.
Produces a synthetic result.
Silently reports success.

Any silent-success behaviour SHALL be recorded as a blocking defect.

No corrective modification outside the authorised surface list is permitted.

A3-2: Binding resolution

Inspect _resolve_bindings and the associated argument-resolution pathway.

Verify:

Authored argument preservation.
Typed value carriage.
Binding precedence.
Provider identity propagation.
Failure on unresolved required inputs.

A3-3: Custom-stage diagnostic compatibility

Establish the effect of introducing explicit diagnostics for invocation-bearing custom stages.

Verify the existing example and regression population.

Distinguish:

Intentionally declarative custom stages.
Custom stages containing executable invocations.
Previously accepted silent no-op behaviour.

Any material compatibility break must be recorded.

A3-4: Sutarti hub gate

Examine the existing Sutarti hub-availability gate.

Determine whether it prevents otherwise valid Chord-file execution.

Record the effect on SP-15 parity.

Do not modify Sutarti under this commission.

A3-5: Chord CLI pathway

Verify the chord run test-runner pipeline and fallback behaviour.

Confirm that System Probe conformance tests will exercise the intended production execution path.

A3-6: Opening determination

Produce:

WS1-OPENING-VERIFICATION-01

The record SHALL classify each item:

PASS.
PASS WITH RECORDED LIMITATION.
BLOCKED.
REQUIRES AUTHORITY.

Opening gate

No behavioural implementation SHALL begin until A3-1..A3-5 are completed and the opening determination records that the proposed changes remain within the issued authority envelope.

If an item requires modification of an excluded surface, implementation SHALL stop pending further Authority direction.

6. Implementation Scope

Implementation is divided into two separately controlled authority classes.

Class A: Certified-Surface Implementation
A1. System Probe distribution

Create an independently installable distribution:

chorais-probe

With:

Plugin identity probe@0.1.0.
Namespace family plugins.
Canonical chorus.providers entry-point participation.
Plugin manifest.
Provider adapter.
Shell execution implementation.
Fixed fixture.
Provenance metadata.

A2. Manifest loader

Implement the minimal YAML-to-PluginManifest loader.

The loader SHALL feed existing canonical admission mechanisms unchanged.

A3. Version carrier

Implement A-1 within the authorised admission.py expressions.

A4. Plugin invocation bridge

Implement the A-2 bridge through the new module and narrowly authorised run_chord.py wiring.

A5. Conformance tests

Implement the approved System Probe acceptance tests.

A6. Hub exclusion

chorais/execution/hub.py SHALL NOT be modified.

U-2 established that hub modification is unnecessary.

7. Class B: Chord Semantic-Fidelity Implementation

The Authority authorises the bounded changes enumerated in the readiness package's D6 schedule, subject to the opening gate and freeze requirements.

B1. Scena materialisation

Permitted:

chorais/scena/ast.py

Objectives:

Preserve or explicitly disposition L1 fields.
Carry authored provider and memory declarations into existing runtime-consumable structures where authorised.
Preserve authored provider selection.
Preserve entry_stage.
Prevent raw unresolved interpolation objects from silently leaking into runtime configuration.

B2. Canonicalisation

Permitted:

chorais/scena/canonicalisation/engine.py
chorais/scena/canonicalisation/drift_guard.py

Objective:

Honour valid authored entry-stage declarations and reject invalid references explicitly.

B3. Invocation argument consumption

Permitted:

chorais/runtime/stage_executor.py

Objectives:

Consume authored invocation arguments.
Preserve applicable input-binding precedence.
Prevent invocation-bearing custom stages from silently succeeding without execution.
Preserve existing supported stage behaviour.

B4. Provider validation

Conditionally permitted:

chorais/runtime/context_builder.py

The Executor SHALL modify this surface only if opening verification establishes that unknown authored provider identities can otherwise silently fall back or succeed.

The change SHALL be limited to explicit provider-reference validation.

B5. Scheduling diagnostics

Permitted:

chord/ir/builder.py

Objective:

Provide explicit diagnostics for scheduling constructs not yet operationally supported.

No parallel scheduler is authorised.

B6. Semantic disposition artefact

Create a machine-checkable conformance artefact, provisionally:

chord/conformance/dispositions.py

It SHALL classify executable constructs as:

CONSUMED.
DEFERRED-AUTHORISED.
REJECTED-LOUD.

Unlisted executable constructs SHALL constitute conformance failures.

B7. Tests and examples

Add or extend:

Chord-to-Scena materialisation tests.
Tool invocation tests.
Provider identity tests.
Argument carriage tests.
Unsupported-construct tests.
Golden execution tests.
System Probe examples.

Existing accepted fixtures SHALL not be silently rewritten to accommodate new behaviour.

8. System Probe Contract

The System Probe SHALL expose four operations.

Operation	Inputs	Required behaviour
system_name	None	Return system name derived from uname
greet	One string	Return Hello {value}
read_fixture	None	Return fixed packaged file content
delayed_echo	Identifier, delay	Wait for the bounded delay, then return the identifier

8.1 Process boundary

The operations SHALL execute through an independent shell subprocess.

The Python adapter SHALL not replace the shell implementation with equivalent in-process Python behaviour.

8.2 Safety and determinism

The plugin SHALL:

Expose only declared operations.
Validate argument types.
Bound delay values.
Use a fixed packaged file.
Reject arbitrary shell commands.
Reject caller-controlled file paths.
Preserve subprocess exit status.
Record invocation identity.
Preserve failure evidence.

8.3 Delayed execution

delayed_echo SHALL be implemented as a sequentially invocable capability in WS-1.

Its use for parallel fan-out, ALL/ANY/NAMED/QUORUM joins and cancellation belongs to WS-4.

No concurrency implementation is authorised here.

9. Acceptance Gates
WS1-A: Semantic Fidelity

Acceptance requires:

EBC-1 disposition coverage.
Authored provider identity preserved.
Authored arguments consumed.
Supported tool stages executed.
Unsupported constructs diagnosed explicitly.
No invocation-bearing stage silently succeeds without execution.
Existing sequential execution behaviour preserved.

WS1-B: Canonical Plugin Execution

Acceptance requires:

Independent distribution installed.
Canonical entry-point discovered.
Version validated.
Manifest admitted.
Capability registered and resolved.
Governance authorises invocation.
Shell subprocess executes.
Result returns through the canonical runtime.
No bespoke plugin bypass is used.

WS1-C: Governance and Evidence

Acceptance requires:

Refusal before subprocess start.
Evidence proving the refused subprocess was not started.
Explicit unknown-capability failure.
Plugin identity and version provenance.
Invocation trace.
Replay evidence.
Applicable deterministic-path byte identity.

WS1-D: Entry-Point Parity

SP-15 SHALL cover:

chord run.
chorais run in default mode.
run_chord_source.
run_chord_file.
Sutarti POST /api/execute.

Equivalent canonical execution semantics must be demonstrated.

Transport-specific response formatting may differ, provided the underlying cause and governance outcome remain equivalent and attributable.

WS1-E: Regression and Preservation

Acceptance requires:

Existing unit regression baseline preserved.
Additive conformance tests passing.
Required XM8 re-freeze events completed under authority.
Frozen API compatibility preserved.
All thirteen standing pauses respected.
R-17-6 ledger consumed.
M-1 maintenance population dispositioned before closure.
No unauthorised modifications.

10. System Probe Test Matrix
Test	Requirement	WS-1 obligation
SP-01	Independent shell execution	Implement and pass
SP-02	Zero-argument invocation	Implement and pass
SP-03	Exact argument fidelity	Implement and pass
SP-04	Fixed fixture retrieval	Implement and pass
SP-05	Provider identity fidelity	Implement and pass
SP-06	Canonical capability resolution	Implement and pass
SP-07	Output propagation	Partial, WS-3 successor
SP-08	Refusal before process start	Implement and pass
SP-09	Explicit unknown-capability failure	Implement and pass
SP-10	Plugin provenance	Implement and pass
SP-11	Replay evidence	Implement and pass
SP-12	Bounded delayed execution	Implement and pass
SP-13	Parallel readiness	Specify only
SP-14	Join semantics	Specify only
SP-15	Entry-point parity	Implement and pass

A direct Python invocation of the plugin is insufficient to establish WS1-B.

At least one complete Chord-source execution must reach the actual subprocess through the canonical runtime.

11. Freeze and Preservation Requirements

The Authority recognises the following potentially affected XM8-pinned surfaces:

chorais/execution/admission.py
chord/bootstrap/run_chord.py
chorais/scena/ast.py
chorais/runtime/stage_executor.py
chord/ir/builder.py
Conditionally chorais/runtime/context_builder.py

Every modification SHALL follow the existing authorised freeze/re-freeze process.

The Executor SHALL:

Record the original pinned state.
Identify the permitted change.
Execute the applicable regression tests.
Record the resulting digest.
Request or execute re-freeze only under the established Authority procedure.
Preserve evidence of the transition.

No hash manifest may be silently updated merely to restore a passing test.

12. Standing Pauses

All thirteen standing pauses remain in force.

In particular:

ADR-RX-01 remains paused.
Cluster execution and activation remain ungranted.
O-R10 remains binding.
XM8 integrity discipline remains binding.
Certified-surface authority remains bounded.
Reference-corpus sentinel requirements remain binding.

This commission grants no general pause lift.

13. R-17-6 Concern Preservation

The accepted sixteen-concern ledger is incorporated by reference from the preimplementation decision package.

The Executor SHALL preserve:

CF-LRV2-1..3.
CF-WSG-1..5.
CF-WSS-1..2.
DP-1..6.

Existing closures, active constraints and future destinations remain unchanged.

The implementation report SHALL demonstrate that the applicable documentation and invocation guidance was consumed.

No concern may be silently absorbed into WS-1 or declared resolved merely because related implementation work has occurred.

14. Explicit Exclusions

The commission SHALL NOT authorise:

Persona stage-kind dispatch.
Cluster stage-kind dispatch.
Cluster execution or activation.
Parallel scheduling.
Advanced join semantics.
General runtime consolidation.
MCP transport development.
Lattice integration.
Frontend development.
New canonical execution engines.
Intrinsic tool-vocabulary extension.
Modification of existing tool governance.
Modification of excluded provider runtime interfaces.
Registry hub modification.
Unrestricted shell command execution.
General grammar redesign.
Unauthorised frozen API changes.
Historical acceptance reversal.

Any required work outside the approved scope must be referred to the Authority.

15. Stop Conditions

The Executor SHALL stop implementation and return to the Authority if:

ST-1: A required change falls outside the authorised Class-A, Class-B or A-2 bridge surfaces.

ST-2: The version carrier cannot be realised through the ratified three-source mechanism.

ST-3: Implementation requires hub.py modification.

ST-4: Canonical admission, registry or governance mechanisms must be changed beyond the granted scope.

ST-5: Deterministic-path byte identity cannot be preserved within the permitted changes.

ST-6: Frozen intrinsic tool vocabulary or hard-coded provider-backed tool specifications require modification.

ST-7: Unbound-target execution silently succeeds and the necessary correction exceeds the authorised Class-B provider-validation scope.

ST-8: Persona or cluster dispatch becomes necessary to complete System Probe.

ST-9: A standing pause prohibits a proposed activity.

ST-10: A frozen API or certified surface requires an unapproved modification.

ST-11: An existing regression failure is concealed, normalised or silently reclassified.

ST-12: The proposed bridge creates an alternative plugin admission, capability-resolution or governance pathway.

A stop condition SHALL be recorded with evidence and the smallest proposed corrective disposition.

16. Required Deliverables
D1: Opening Verification Report

A-3 findings, baseline verification and authority-envelope confirmation.

D2: Semantic Fidelity Implementation Report

Changes addressing L1/L2 carriage, provider identity, arguments and diagnostics.

D3: Plugin Version-Carrier Implementation Report

Three-source version validation, negative tests and freeze evidence.

D4: System Probe Distribution

The independently installable plugin and its four operations.

D5: Plugin Invocation Bridge Report

Canonical registration-to-invocation wiring, governance and failure behaviour.

D6: System Probe Conformance Report

SP-01..SP-15 status, with deferred tests explicitly identified.

D7: Governance and Provenance Evidence

Admission, refusal, process-non-start proof, trace and replay evidence.

D8: Entry-Point Parity Report

CLI, programmatic and HTTP execution comparisons.

D9: Regression and Freeze Report

Test results, pinned-surface changes and re-freeze records.

D10: Semantic Disposition Register

Machine-checkable EBC-1 construct inventory and dispositions.

D11: R-17-6 and Standing-Pause Compliance Record

Evidence of preserved concern status and applicable restrictions.

D12: Implementation Completion Assessment

A consolidated assessment against WS1-A..WS1-E.

D13: Authority Closure Recommendation

Recommend:

ACCEPT.
ACCEPT WITH RESIDUAL CONCERNS.
RETURN FOR CORRECTION.
BLOCKED.

The Executor SHALL NOT self-certify tranche closure.

17. Completion Criteria

WS-1 implementation may be recommended for acceptance only when:

Opening verification passes.
The authorised semantic-fidelity changes are complete.
System Probe executes through Chord.
Plugin identity and version are preserved.
Authored arguments reach the shell subprocess.
Results return through the canonical runtime.
Governance refusal occurs before execution.
Refusal evidence proves the process was not started.
Unsupported constructs fail explicitly.
SP-15 parity is demonstrated.
Replay and provenance requirements are satisfied.
Applicable regression tests pass.
Freeze/re-freeze obligations are complete.
R-17-6 concerns remain accounted for.
Standing pauses remain respected.
M-1 has received the required disposition.
No unauthorised implementation surface has been modified.

18. Realisation-Level Acceptance

The Authority requires System Probe to progress through the ratified R1–R5 evidence model.

Level	Required demonstration
R1	Accepted System Probe design
R2	Ratified plugin and invocation contracts
R3	Independently executable plugin component
R4	Canonical Chord-to-Chorais runtime execution
R5	End-user execution through the accepted CLI/API pathways

WS-1's target is R5: END-USER-REALISED.

R5 acceptance SHALL not be granted merely because the shell script works independently or because the plugin is importable.

The declared Chord capability must execute through Chorais's canonical runtime and produce attributable evidence.

19. Implementation Sequence

The Executor SHALL follow this dependency order.

Phase 0: Opening verification

Complete A-3 and establish the regression and authority baseline.

Phase 1: Semantic fidelity

Correct authorised materialisation, argument, provider and diagnostic behaviour.

Phase 2: Plugin admission

Implement the version carrier, manifest loader and canonical plugin distribution.

Phase 3: Plugin invocation bridge

Connect the admitted plugin capability to the canonical governed runtime.

Phase 4: System Probe

Implement and validate the four operations through the complete Chord execution pathway.

Phase 5: Parity and regression

Execute SP-15, negative-path tests, replay and regression suites.

Phase 6: Preservation and closure assessment

Complete freeze obligations, concern carriage, evidence packaging and the Authority-facing completion report.

The Executor may parallelise independent work within these phases where doing so does not violate authority or dependency requirements.

20. Authority Reservations

The following remain reserved to figurativelycthulhu:

Any widening of the implementation scope.
Any additional certified-surface grant.
Any standing-pause lift.
Any frozen API amendment.
Any plugin architecture amendment.
Any new execution-engine authority.
Any persona/cluster activation.
Any material change to EBC-1.
Acceptance of implementation results.
Closure of WS-1.
Opening of subsequent workstreams.

The Executor SHALL not infer authority from technical necessity.

21. Final Commissioning Determination

Upon formal issue and recording of this instrument, the Authority:

AUTHORISES the bounded WS-1 implementation described herein.
ADOPTS A-1 as the authoritative version-carrier interpretation.
ADOPTS A-2 OPTION 1 as the plugin-invocation bridge.
REQUIRES A-3 as a mandatory opening verification gate.
PRESERVES the canonical Chord bootstrap execution pathway.
PRESERVES the ratified CS-B exclusions, subject only to the explicitly enumerated A-2 bridge extension.
REQUIRES EBC-1 conformance.
REQUIRES System Probe execution through the canonical runtime.
PRESERVES all thirteen standing pauses.
PRESERVES all sixteen R-17-6 concerns.
REQUIRES the WS1-A..WS1-E acceptance gates.
RESERVES final acceptance and closure to the Authority.

Implementation authority is effective only upon formal issue and recording.

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01
Authority: figurativelycthulhu
Status: DRAFT FOR ISSUE

End of Commission.

---

ADDENDUM A: Concise Implementation Acceptance Checklist

Parent commission: AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01
Authority: figurativelycthulhu
Classification: Binding acceptance checklist
Status: Proposed for incorporation

A.1 Opening Gate
A-1 version-carrier determination recorded.
A-2 Option 1 bridge authority recorded.
A-3 opening verifications completed.
Repository and regression baseline recorded.
Class-A and Class-B permitted surfaces confirmed.
XM8 and frozen-API obligations identified.
No unresolved authority blocker remains.

Exit: Opening verification PASS. Behavioural implementation may commence.

A.2 WS1-A: Semantic Fidelity
Authored Chord fields carried or explicitly dispositioned.
Provider identity preserved.
Invocation arguments consumed.
Supported tool stages execute.
Invocation-bearing custom stages cannot silently succeed.
Unsupported constructs produce typed diagnostics.
Machine-checkable EBC-1 disposition register complete.

Exit: No silent executable-semantic loss within WS-1 scope.

A.3 WS1-B: Plugin Execution
chorais-probe@0.1.0 independently installed.
Canonical entry-point discovery succeeds.
Three-source version validation succeeds.
Manifest admission succeeds.
Capability resolution uses canonical registry mechanisms.
Plugin invocation uses the authorised bridge.
system_name passes.
greet preserves its argument.
read_fixture returns the correct content.
delayed_echo preserves identifier and delay.

Exit: SP-01..SP-06 and SP-12 PASS through Chord.

A.4 WS1-C: Governance and Evidence
Unauthorised invocation refused before subprocess start.
Process-non-start evidence retained.
Unknown capability fails explicitly.
Plugin identity, version and provenance preserved.
Execution trace complete.
Replay evidence validated.
Deterministic-path requirements preserved.

Exit: SP-08..SP-11 PASS.

A.5 WS1-D: Entry-Point Parity
chord run validated.
chorais run default mode validated.
run_chord_source / run_chord_file validated.
Sutarti /api/execute validated.
Equivalent execution and governance outcomes demonstrated.
Presentation differences explicitly recorded.

Exit: SP-15 PASS.

A.6 WS1-E: Regression and Preservation
Existing unit regression baseline preserved.
Additive conformance tests pass.
Required XM8 re-freeze events completed.
Frozen API compatibility preserved.
All thirteen standing pauses respected.
R-17-6 ledger consumed.
M-1 maintenance disposition recorded.
No unauthorised files modified.
SP-13/SP-14 specified for WS-4, not implemented.

Exit: WS-1 ready for Authority acceptance assessment.

A.7 Final Acceptance
D1–D13 delivered.
WS1-A..WS1-E PASS.
System Probe demonstrated at R5: END-USER-REALISED.
Residual concerns explicitly recorded.
Authority closure recommendation submitted.

No Executor self-closure is permitted.

ADDENDUM B: Scope Consistency and Authority Boundary Check

Parent commission: AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01
Authority: figurativelycthulhu
Classification: Binding preimplementation scope verification
Status: Proposed for incorporation

B.1 Purpose

Before implementation, the Executor SHALL verify consistency between:

Ratified CS-B certified-surface authority.
The A-2 Option 1 bridge extension.
Class-B semantic-fidelity permissions.
Existing exclusions.
XM8/frozen-API requirements.
EBC-1 obligations.

Technical necessity SHALL NOT create implementation authority.

B.2 Authority Classes
Class A: Certified-Surface Permissions

Permitted:

New chorais-probe distribution.
Canonical YAML manifest loader.
D9 version-carrier changes in chorais/execution/admission.py.
Additive System Probe tests.

CS-P4: hub.py modification remains excluded following U2-A.

Class A2: Additional Bridge Permission

Permitted:

New unpinned plugin-invocation bridge module.
Narrow workspace-adapter injection changes in chord/bootstrap/run_chord.py.
Associated additive tests.

Restriction: No changes to frozen intrinsic tool vocabulary or hard-coded provider-backed tool specifications.

Class B: Semantic-Fidelity Permissions

Permitted within the D6 schedule:

chorais/scena/ast.py
chorais/runtime/stage_executor.py
chord/ir/builder.py
chorais/scena/canonicalisation/engine.py
chorais/scena/canonicalisation/drift_guard.py
New semantic disposition artefact.
Conditional chorais/runtime/context_builder.py.
Associated tests and examples.

Each modification SHALL remain limited to its recorded purpose.

B.3 Mandatory Consistency Checks
Check	Required determination
SC-01	Every proposed modification belongs to Class A, A2 or B
SC-02	A2 does not widen the original CS-B grant beyond the named bridge
SC-03	No Class-B change implicitly modifies an excluded certified surface
SC-04	Existing intrinsic tool execution remains unchanged
SC-05	Plugin invocation consumes canonical admission, resolution and governance
SC-06	No competing plugin registry or runtime is introduced
SC-07	All XM8-pinned modifications have an authorised re-freeze pathway
SC-08	Frozen API symbols remain unchanged
SC-09	Persona, cluster and scheduler execution remain excluded
SC-10	Every EBC-1 requirement is implemented, explicitly deferred or rejected loudly
SC-11	U-1–U-3 resolutions are reflected in implementation boundaries
SC-12	All thirteen pauses and sixteen R-17-6 concerns remain protected

B.4 Explicitly Excluded Surfaces

Unless separately authorised, the Executor SHALL NOT modify:

provider_runtime.py
delegated_provider.py
cli/provider_transport.py
tool_invoker.py
tool_governance.py
provider_adapter.py
provider_backed_tools.py
providers/registry.py
provider/backend/interface.py
admission_security_gate.py
chorais/execution/hub.py
Core pyproject.toml
Frozen intrinsic tool-vocabulary symbols.

The A2 bridge authorisation does not override these exclusions.

B.5 Freeze Consistency

For each permitted pinned file, record:

Original digest.
Authorised modification.
Applicable tests.
Resulting digest.
Required re-freeze authority.
Re-freeze completion evidence.

No pinned-file change SHALL be treated as accepted merely because regression tests pass.

B.6 Stop Conditions

Implementation SHALL stop if:

A required modification falls outside the authorised surface list.
The bridge requires frozen intrinsic tool-vocabulary changes.
Canonical governance or admission must be bypassed.
An unknown capability silently succeeds.
A pinned surface requires modification without re-freeze authority.
An excluded persona, cluster or scheduling capability becomes necessary.
Existing deterministic or provenance guarantees cannot be preserved.

The Executor SHALL record the finding and return for Authority disposition.

B.7 Required Output

Before behavioural implementation, produce:

WS1-SCOPE-CONSISTENCY-RECORD-01

Containing:

SC-01..SC-12 PASS/FAIL results.
Complete proposed modification inventory.
Authority class for each modification.
Freeze requirements.
Exclusion verification.
Remaining blockers.
Final opening recommendation.

Opening determination

Select one:

PASS: Implementation may proceed within the issued authority.
PASS WITH CONDITIONS: Only explicitly unaffected work may proceed.
FAIL: Implementation stops pending Authority disposition.

A failed authority-boundary check cannot be waived by the Executor.
