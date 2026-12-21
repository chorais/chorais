# AUTHORITY-CHORAIS-MVP-ER-01-RC-WS5A-OPTION-C-PROVIDER-IDENTITY-BINDING-IMPLEMENTATION-COMMISSION-01

Canonical Bootstrap Provider-Identity Integration, Production CLI Conformance and Governance Preservation

Authority: figurativelycthulhu
Executor: Zed (FM-M7 Fugue-Fast)
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Concern: RC-WS5A-TOOL-BINDING-01
Classification: Narrow behavioural implementation commission
Execution model: FM-M7 Fugue-Fast
Methodology: FM-M9
Status: DRAFT FOR AUTHORITY ISSUE

Governing instruments
AUTHORITY-CHORAIS-MVP-ER-01-RC-WS5A-DEFAULT-RESOLUTION-AND-GOV-FORWARD-COMPATIBILITY-ASSESSMENT-02
AUTHORITY-CHORAIS-MVP-ER-01-RC-WS5A-MINOR-CHORD-EFFECTIVEIR-DEFAULT-LOWERING-ADDENDUM-01
W7-M6 Authority Acceptance.
MVP-R2 Authority Acceptance.
Applicable XM8, M7, FCQR and standing-pause instruments.
Accepted evidence

RC-WS5A-DEFAULT-RESOLUTION-AND-GOV-FORWARD-COMPATIBILITY-ASSESSMENT-REPORT-01.md

The accepted assessment identifies Option C as the minimum correction and establishes that the plain-CLI failure is caused by a provider-identity namespace split, not by parsing dotted string values.

## 1. Purpose

The Authority commissions the minimum provider-identity integration necessary to close RC-WS5A-TOOL-BINDING-01.

The implementation SHALL:

Join authored provider identities to runtime provider discovery.
Reuse existing EBC-1B validation.
Preserve the canonical bootstrap execution chain.
Preserve explicit provider selection.
Preserve governance admission and refusal.
Preserve capability restrictions.
Preserve model attribution and recorded replay.
Demonstrate production CLI conformance.
Verify Sutarti delegation compatibility.
Avoid introducing general defaults, interpolation or GOV semantics.

This commission fixes provider identity formation, not provider-default policy.

## 2. Canonical Execution Boundary

The Authority accepts the reported execution topology:

Chord source → AST → FileIR → EffectiveIR → ScenaAST → canonical Scena → governed runtime.

The production bootstrap entry is:

chord/bootstrap/run_chord.py

Authoritative consumers
Plain Chord CLI.
chorais CLI.
Runtime executor.
Chord test runner and fixtures.
Sutarti web execution delegation.

The Sutarti pathway is:

sutarti/web/api.py → sutarti/runtime/core.py → _execute_via_chorais → chord.bootstrap.run_chord.run_chord_file

The correction SHALL operate at the shared bootstrap boundary.

No separate Sutarti or web-specific provider-binding implementation is authorised.

## 3. Authorised Change
Primary surface

chord/bootstrap/run_chord.py

Function:

_to_persona_runtime_context

Existing SHA-256:

1280925bce7d5a9b1a60fb3b716cd5d67474cf239f3cdf638f74b404a7446555

Conditional companion surface

chorais/runtime/context_builder.py

Existing SHA-256:

ca1725124b239ae77cf7134affc2356e5b41badcef46b79b7b1c0f684549f068

The companion surface MAY be modified only if required to expose or reuse the existing EBC-1B provider-value collection without duplicating validation logic.

Both are XM8 members.

Authorised behaviour

The runtime provider identity population SHALL include eligible, explicitly declared inner provider_id values already accepted by EBC-1B.

The implementation SHALL ensure:

Declared values become discoverable.
Existing provider-map key semantics remain intact.
Provider membership validation remains effective.
Actual provider binding uses the existing registered identity.
Disabled providers remain disabled.
Capability mismatches remain rejected.
Undeclared providers remain rejected.
Existing governance preflight remains binding.
Critical restriction

Do not globally register every built-in provider as an authorised candidate.

The join must remain constrained by authored declarations and existing accepted validation semantics.

## 4. Synthetic Default Handling

The investigation established that unauthored tool stages can receive:

provider_id = "default"

That synthetic identity is not registered in the existing bound-tool provider registry.

This commission SHALL NOT automatically reinterpret "default" as "provider.default".

Zed SHALL:

Preserve existing fail-closed behaviour.
Verify that the Option C join does not introduce silent substitution.
Record the synthetic-default limitation.
Reserve genuine default-provider selection for the DX defaults contract.

A missing authored provider is not permission to choose one.

## 5. Mandatory Negative-Path Preservation
RC-IMP-N01..N10
Gate	Required result
N01	Undeclared provider rejected
N02	Disabled provider rejected
N03	Capability-incompatible provider rejected
N04	Governance-refused invocation produces zero execution calls
N05	Missing provider fails explicitly
N06	Synthetic "default" is not silently substituted
N07	Unknown provider remains rejected
N08	No unauthorised provider fallback
N09	No model-level authorisation claim introduced
N10	Replay does not re-resolve provider configuration

10/10 PASS required.

## 6. Production Acceptance
RC-IMP-F01..F16
Fixture	Required demonstration
F01	Authored dotted provider value parses
F02	EBC-1B accepts declared provider identity
F03	Bootstrap carries declared value identity
F04	Runtime capability profile contains eligible identity
F05	Provider discovery returns matching record
F06	Binding selects the intended provider
F07	llm_generate reaches existing bound execution
F08	Typed result materialises
F09	Governance admission preserved
F10	Governance refusal preserved
F11	Disabled provider rejected
F12	Capability mismatch rejected
F13	Shipped basic example executes through plain CLI
F14	Shipped provider-selection workflow executes through plain CLI
F15	Sutarti delegation uses the same corrected bootstrap path
F16	Recorded replay preserves effective provider identity
F15 qualification

The Sutarti verification MAY use a deterministic delegated execution fixture.

It need not start a live web server or invoke a real provider merely to demonstrate delegation.

16/16 PASS required.

## 7. FM-M9 Production-Conformance Gate

The Authority requires evidence that the corrected examples execute through the ordinary documented CLI, not only through a plugin or test harness.

Mandatory evidence:

Exact Chord source.
Exact CLI command.
Provider declaration.
Effective provider identity.
Governance disposition.
Exit status.
Typed result.
Journal/provenance evidence where applicable.
Error classification.
PASS/FAIL.

The following SHALL be demonstrated:

Basic llm_generate example.
Provider-selection workflow.
Representative corrected onboarding examples.
Representative corrected ensemble examples.
Negative-path provider admission.
Sutarti delegation compatibility.

A plugin-only success SHALL NOT satisfy the ordinary CLI acceptance gate.

## 8. Regression Policy

Mandatory targeted populations:

EBC-1B provider validation.
Provider binding V1.
x142 provider Scena suite.
MVP-R2 fixture runner.
MVP-R1 replay runner.
W7-M5 R-29 attribution.
W7-M6 replay.
Governance/refusal.
WS-3 binding.
WS5-A/B/C.
Relevant CLI production tests.
XM8 lockdown.
M7 preservation.
Full suite

The full-unit suite remains scheduled for W7-M7.

No parser regeneration is authorised or expected.

## 9. Acceptance Gates
RC-IMP-AC01..AC14
Gate	Requirement
AC01	Baseline and certified surfaces verified
AC02	Only authorised identity-join surfaces modified
AC03	EBC-1B semantics reused
AC04	Declared provider identities discoverable
AC05	Existing key-based semantics preserved
AC06	No implicit fallback introduced
AC07	Governance admission preserved
AC08	Capability restrictions preserved
AC09	Plain CLI bound-tool execution demonstrated
AC10	Sutarti delegation compatibility demonstrated
AC11	W7-M5 provenance preserved
AC12	W7-M6 replay preserved
AC13	RC-IMP-F01..F16 and N01..N10 PASS
AC14	XM8/M7 drift fully attributed

14/14 PASS required.

## 10. Deliverables

RC-IMP-D01: Opening Baseline and Certified-Surface Register.

RC-IMP-D02: Provider Identity Namespace Join.

RC-IMP-D03: EBC-1B Compatibility.

RC-IMP-D04: Production CLI Conformance.

RC-IMP-D05: Sutarti Delegation Compatibility.

RC-IMP-D06: Governance and Negative Paths.

RC-IMP-D07: Provenance and Replay Preservation.

RC-IMP-D08: RC-IMP-F01..F16 Evidence.

RC-IMP-D09: RC-IMP-N01..N10 Evidence.

RC-IMP-D10: RC-IMP-AC01..AC14 Matrix.

RC-IMP-D11: Targeted Regression and XM8 Drift.

RC-IMP-D12: FM-M9 Closure Recommendation.

## 11. Stop Conditions

Zed SHALL stop if:

A grammar/parser change becomes necessary.
A new defaults engine is required.
A provider transport requires modification.
Governance admission would change.
A provider is silently substituted.
An undeclared identity becomes eligible.
Model-level admission must be introduced.
Replay requires configuration rediscovery.
An excluded certified surface requires modification.
Unexplained XM8 drift appears.
A standing pause requires an ungranted exception.
The implementation expands into DX or GOV.

## 12. Milestone-End Direction

Zed SHALL:

Record the commission verbatim.
Verify the current baseline.
Implement the minimum join.
Execute RC-IMP-F01..F16.
Execute RC-IMP-N01..N10.
Complete RC-IMP-AC01..AC14.
Run targeted regression.
Reconcile XM8/M7 drift.
Produce RC-IMP-D01..D12.
Record the result additively.
Return GREEN / AMBER / RED.
Request ACCEPT / HOLD / RETURN / STOP.
STOP before W7-M7.
