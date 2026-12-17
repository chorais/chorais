# AUTHORITY-CHORAIS-MVP-ER-01-WS5C-NATIVE-STRUCTURED-OUTPUT-IMPLEMENTATION-01

Recorded VERBATIM from the Authority (figurativelycthulhu), 2026-12-16.
Accompanying Authority review determination (recorded additively in the
tranche session log): WS5-C generation-robustness diagnostic package ACCEPTED
AS COMPLETE (GR-D1..D10, GR-01..GR-20); TEMPERATURE NOT THE STRUCTURED-OUTPUT
BLOCKER; OPTION B ADOPTED FOR CORRECTIVE IMPLEMENTATION; OPTION A RETAINED AS
SECONDARY, UNAUTHORISED; STRICT PARSING AND CIET VALIDATION PRESERVED; EMD
REPLAY-REUSE GAP SEPARATED INTO ITS OWN ASSESSMENT; XM8 RE-FREEZE DEFERRED;
WS5-C CLOSURE NOT AUTHORISED; WS-6 NOT OPENED.

---

DOCUMENT 1
AUTHORITY-CHORAIS-MVP-ER-01-WS5C-NATIVE-STRUCTURED-OUTPUT-IMPLEMENTATION-01
Authority Commission: Provider-Native Structured Output, Schema Translation and Live LLM Conformance

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: CHORAIS-MVP-ER-01-WS-5
Phase: WS5-C
Classification: Bounded corrective implementation and live conformance commission
Status: DRAFT FOR AUTHORITY ISSUE

Governing instruments:

AUTHORITY-CHORAIS-MVP-ER-01-WS5C-OPENING-ACCEPTANCE-AND-IMPLEMENTATION-DIRECTION-01
AUTHORITY-CHORAIS-MVP-ER-01-WS5C-LIVE-STRUCTURED-OUTPUT-CORRECTIVE-ASSESSMENT-01
WS5-C-LIVE-GENERATION-ROBUSTNESS-01
WS5-C-EXECUTION-MEMORY-DETERMINISM-01
AUTHORITY-CHORAIS-MVP-ER-01-WS5C-D1-MODEL-SET-AMENDMENT-01

Evidence baseline: WS5-C live execution, GR-D1..D10, SC-C01..C08 and EMD-01..EMD-10.

1. Purpose

The Authority commissions implementation of Option B: provider-native structured output.

The objective is:

A Chord-authored persona declaring io_schema SHALL be able to invoke an authorised live LLM using the provider's supported structured-output mechanism, receive a conforming response, validate it through existing CIET machinery and publish the accepted result through the existing WS-3 binding contract.

The implementation SHALL address both observed failure classes:

Markdown-fenced JSON.
Schema-wrapper mirroring.

The commission SHALL NOT implement execution-memory replay or recovery.

2. Diagnostic Evidence Acceptance

The Authority ACCEPTS GR-D1..D10 AS COMPLETED DIAGNOSTIC EVIDENCE.

The reported results are:

Population	Result
Diagnostic checks	60/60 PASS
Mock corruption tests	8/8 PASS
Live invocations	16
Structured materialisations	0/16
Transport failures	0
Effective temperatures	0.0 and 0.7

The Authority accepts the finding that temperature adjustment did not resolve structured-output compliance.

Model observations
gemma4:12b: Markdown-fenced JSON in 8/8 invocations.
qwen2.5-coder:14b: Two fenced responses at temperature 0 and two schema-wrapper responses at temperature 0.7.
llama3.1:8b: Schema-wrapper mirroring in 4/4 invocations.

These results justify a provider-native structured-output correction.

They do not justify weakening validation or accepting malformed responses.

3. Architectural Determination
Option B: ADOPTED

The Authority adopts the following execution chain:

Authored io_schema → existing PersonaIR carriage → schema translation → existing provider request → native structured-output facility → strict parser → CIET validator → canonical persona result → WS-3 binding → CLI output.

The provider-native format mechanism SHALL improve generation fidelity.

CIET remains the authoritative validator.

A provider returning JSON does not itself establish schema compliance.

4. Authorised Implementation Scope

The Executor MAY implement the minimum necessary changes to:

Translate the accepted io_schema into the native provider schema representation.
Carry the translated schema through existing open request mappings.
Supply the native structured-output request option to the existing Ollama adapter or transport.
Preserve the original schema for post-response validation.
Preserve provider and model attribution.
Return the response to the existing strict parsing and CIET validation path.
Candidate implementation surfaces
Surface	Permitted purpose
chorais/runtime/persona_executor.py	Existing schema carriage and native-format translation
Existing Ollama adapter	Native structured-output request mapping
Existing Ollama transport	Forward the authorised native format option
Additive tests and fixtures	Conformance evidence

This is a candidate schedule, not blanket modification authority.

Before changing an adapter or transport, Zed SHALL verify its exact file, function, digest, certified status and applicable frozen-contract restrictions.

Mandatory certified-surface gate

The previously issued WS5-C authority does not automatically extend to new adapter or transport modifications.

If an additional certified or frozen surface requires modification, Zed SHALL return the exact surface for a narrow Authority determination before editing it.

No unrelated provider implementation may be changed.

5. Native Schema Translation

The Executor SHALL establish a bounded translation from the accepted io_schema representation into the native structured-output format.

Requirements
Preserve declared field names.
Preserve supported field types.
Preserve required-field semantics.
Preserve optional-field semantics.
Preserve nested structures where already supported.
Reject unsupported schema constructs explicitly.
Avoid silently weakening constraints.
Preserve the original schema for CIET validation.
Important restriction

The translation SHALL NOT invent authoring semantics that Chord does not possess.

If the accepted schema cannot be represented faithfully, the implementation SHALL fail explicitly or return for Authority adjudication.

6. Frozen Provider Contracts

The Authority directs Zed to preserve:

Existing ProviderRequest and ProviderSignal field structures.
Existing provider identity semantics.
Existing governance admission.
Existing error classifications.
Existing request provenance.
Existing transport activation defaults.

The preferred implementation SHALL use the existing open metadata or configuration mappings where permitted.

No frozen contract amendment is authorised.

If the native structured-output facility cannot be invoked without changing a frozen contract, Zed SHALL stop and return the smallest required Authority decision.

7. Native Structured-Output Acceptance Tests

The following tests are mandatory.

ID	Requirement	Acceptance
NSO-01	Authored schema carriage	io_schema reaches the provider boundary
NSO-02	Schema translation	Supported fields translated faithfully
NSO-03	Required fields	Required-field semantics preserved
NSO-04	Optional fields	Optional-field semantics preserved
NSO-05	Type preservation	String, number, boolean and supported structures preserved
NSO-06	Native request option	Provider request carries the translated schema
NSO-07	Existing request contract	No unauthorised frozen-field change
NSO-08	Provider identity	Actual provider and model attributable
NSO-09	Valid response	Strict parsing succeeds
NSO-10	Schema validation	Existing CIET validator accepts conformant output
NSO-11	Missing required field	Explicit validation failure
NSO-12	Incorrect field type	Explicit validation failure
NSO-13	Malformed JSON	Explicit parsing failure
NSO-14	Markdown-fenced response	Existing strict rejection preserved
NSO-15	Schema-wrapper mirroring	Nonconforming wrapper rejected
NSO-16	Governance refusal	No provider invocation or successful output
NSO-17	Schema-less persona	Existing opaque_text behaviour unchanged
NSO-18	WS-3 binding	Validated structured result consumable downstream
NSO-19	CLI JSON output	Types and field names preserved
NSO-20	Provenance	Schema, provider and model attributable
NSO-21	Replay boundary	No new replay mechanism introduced
NSO-22	Regression	Existing WS5-A/B behaviour preserved
NSO-23	XM8	All modified protected surfaces attributed
NSO-24	No competing machinery	Existing parser and validator reused
Gate NSO-G1

All twenty-four tests SHALL be individually assessed.

A test requiring reserved architectural authority SHALL be marked BLOCKED rather than PASS.

8. Live LLM Conformance

The Authority requires live-model verification after implementation.

Mandatory baseline

gemma4:12b

Supplementary models

The existing D-1 model-set amendment permits additional available models as supplementary targets.

For the current corrective assessment, the relevant previously tested models are:

qwen2.5-coder:14b
llama3.1:8b

Their availability SHALL be verified at execution time.

No model may silently substitute for the mandatory baseline.

Live acceptance scenarios
ID	Scenario	Required result
LIVE-NSO-01	Native-format request	Actual Ollama request carries the schema
LIVE-NSO-02	Baseline model	gemma4:12b returns a conformant structured result
LIVE-NSO-03	Research persona	Declared research fields validated
LIVE-NSO-04	Review persona	Different schema validated independently
LIVE-NSO-05	Schema-wrapper regression	Wrapper mirroring prevented or rejected
LIVE-NSO-06	Markdown-fence regression	No false successful materialisation
LIVE-NSO-07	Downstream consumption	Validated field consumed through WS-3
LIVE-NSO-08	CLI output	Structured result published correctly
LIVE-NSO-09	Governance refusal	No prohibited live invocation
LIVE-NSO-10	Provider failure	Explicit attributable failure
LIVE-NSO-11	Timeout	Existing timeout contract preserved
LIVE-NSO-12	Mock/live parity	Same result contract demonstrated
LIVE-NSO-13	Model attribution	Actual model recorded
LIVE-NSO-14	No fallback	No silent provider or model substitution
LIVE-NSO-15	Validation integrity	CIET remains authoritative

A mock response cannot satisfy LIVE-NSO-01..04.

9. Live Invocation Safeguards

Before each live batch, Zed SHALL confirm:

LIVE-G0 remains satisfied.
CHORAIS_OLLAMA_ENDPOINT is explicitly configured.
The endpoint is reachable.
The authorised model is available.
The existing transport is explicitly enabled.
Governance admission succeeds.
Test inputs are synthetic and non-sensitive.
Timeout and resource limits are recorded.
Request count is bounded.
Raw responses follow existing redaction requirements.
No credentials or endpoint values are written into evidence.
No automatic retry or response repair is enabled.
No silent fallback to a mock provider occurs.
Generation settings are attributable.
No standing pause prohibits the invocation.

A failed or unknown safeguard blocks the affected live test.

10. Response Parsing and Materialisation

The Authority confirms:

STRICT JSON PARSING REMAINS BINDING.

The existing CIET validation remains binding.

The implementation SHALL NOT:

Automatically strip Markdown fences.
Repair malformed JSON.
Coerce invalid field types.
Invent missing required fields.
Accept schema-wrapper objects as conformant content.
Convert governance refusal into successful output.
Schema-less behaviour

The existing opaque_text fallback remains unchanged.

11. Temperature and Determinism

The Authority confirms:

Temperature 0 is not mandatory for ordinary cognition.
Sampling settings must remain attributable.
Provider-native schema generation is independent of temperature selection.
Accepted results remain subject to existing execution-record contracts.
No new replay or recovery implementation is authorised.

The observed 0/16 materialisation result is a diagnostic baseline, not a requirement that all future live responses be byte-identical.

12. Regression and XM8 Preservation

The accepted WS5-B manifest remains the baseline:

73988a1d900d65d918e2f1342a68ba97e49d11c8d01a5a69624966b29c3e5255

Membership: 398.

The existing WS5-C W5C-1 drift remains attributable.

Required preservation

Zed SHALL:

Record pre-change digests for all affected files.
Add attributable drift entries before modifying pinned files.
Reconcile existing W5C-1 changes.
Run targeted provider and materialisation tests.
Run Chord sanity at integration.
Run XM8 lockdown.
Stop on unexplained drift.
Prepare the final consolidated re-freeze request.
Obtain separate Authority before modifying the manifest.
Efficient regression

The complete unit suite SHALL run once at final WS5-C closure review, unless an unexplained regression or broad contract change requires an earlier run.

13. Required Deliverables

NSO-D1: Opening Baseline and Certified-Surface Schedule.

NSO-D2: Native Schema Translation Contract.

NSO-D3: Provider Request and Adapter Implementation.

NSO-D4: Transport Compatibility and Frozen-Contract Report.

NSO-D5: NSO-01..NSO-24 Acceptance Matrix.

NSO-D6: LIVE-NSO-01..15 Execution Evidence.

NSO-D7: Schema-Specific Persona Conformance.

NSO-D8: Negative-Path and Governance Regression.

NSO-D9: WS-3 Binding and CLI Output Evidence.

NSO-D10: Temperature and Generation-Setting Attribution.

NSO-D11: Regression and XM8 Preservation Report.

NSO-D12: Residual Concerns and Authority Completion Recommendation.

14. Stop Conditions

Zed SHALL stop the affected implementation if:

A frozen provider contract must change.
A certified surface outside the approved schedule requires modification.
Existing governance admission cannot be preserved.
Native schema translation loses accepted constraints.
CIET validation requires modification.
Strict parsing must be weakened.
A new provider transport is required.
An unauthorised model or endpoint would be used.
A governance refusal becomes successful output.
A second parser or materialisation engine becomes necessary.
An unexplained XM8 discrepancy appears.
A standing pause prohibits the work.
The accepted WS5-A/B runtime contracts would be weakened.

The smallest corrective Authority decision SHALL be returned.

15. Recording Direction

Zed SHALL:

Record this commission verbatim in programme history.
Append the implementation opening to the tranche session log.
Update active-tranche Working State additively.
Verify the certified-surface schedule.
Implement only authorised changes.
Execute deterministic and live conformance.
Preserve all existing concerns.
Return NSO-D1..D12.
Prepare the separate XM8 re-freeze request.
Leave WS-6 unopened.
Make no remote Git push.

No new .fugue/work/ population is authorised by default.

16. Final Authority Direction

The Authority determines:

OPTION B: ADOPTED FOR CORRECTIVE IMPLEMENTATION.

PROVIDER-NATIVE STRUCTURED OUTPUT: REQUIRED.

NATIVE SCHEMA TRANSLATION: REQUIRED.

FROZEN PROVIDER CONTRACTS: PRESERVED.

STRICT PARSING AND CIET VALIDATION: PRESERVED.

LIVE MODEL CONFORMANCE: MANDATORY.

AUTOMATIC FENCE EXTRACTION: NOT AUTHORISED.

SCHEMA-LESS opaque_text: UNCHANGED.

XM8 RE-FREEZE: SEPARATE AUTHORITY REQUIRED.

WS5-C CLOSURE: AUTHORITY-RESERVED.

WS-6: NOT OPENED.

Sign-off

Authority: figurativelycthulhu
Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS5C-NATIVE-STRUCTURED-OUTPUT-IMPLEMENTATION-01
Classification: BOUNDED CORRECTIVE IMPLEMENTATION
Implementation: SUBJECT TO CERTIFIED-SURFACE VERIFICATION
Live testing: AUTHORISED SUBJECT TO LIVE-G0
Remote push: NOT AUTHORISED

End of Authority Commission.
