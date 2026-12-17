AUTHORITY-CHORAIS-MVP-ER-01-WS5C-OPENING-ACCEPTANCE-AND-IMPLEMENTATION-DIRECTION-01
Authority Disposition: WS5-C Opening Acceptance, Structured Cognition Architecture, Live LLM Governance and Implementation Readiness

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: CHORAIS-MVP-ER-01-WS-5
Phase: WS5-C, Persona Response Materialisation and Structured Cognition Output Fidelity
Classification: Opening acceptance, architectural direction and conditional implementation authority
Status: DRAFT FOR AUTHORITY ISSUE

Parent commission:
AUTHORITY-CHORAIS-MVP-ER-01-WS5C-OPENING-AND-LIVE-LLM-READINESS-01

Evidence: C-D1..C-D12, WS5-C opening architecture and live LLM readiness assessment.

1. Purpose

The Authority considers the completed WS5-C opening assessment.

This disposition determines:

Acceptance of C-D1..C-D12.
The provider-facing schema-carriage architecture.
The approved live LLM testing boundary.
The treatment of Markdown-fenced JSON.
Schema-less persona behaviour.
Certified-surface and XM8 requirements.
WS5-C implementation acceptance gates.
The conditions for commencing behavioural implementation.

The Authority intends to establish genuine structured cognition execution without introducing another persona engine, materialisation mechanism or result resolver.

2. WS5-C Opening Acceptance

The Authority ACCEPTS C-D1..C-D12 AS THE COMPLETED OPENING ASSESSMENT.

The accepted Executor findings are:

Authored io_schema is already supported by the existing Chord grammar.
PersonaExecutor does not currently carry that schema into its provider request.
The existing WS5-A bridge performs response parsing, CIET validation and structured materialisation.
Markdown-fenced JSON currently fails explicitly.
The existing opaque_text fallback remains available for schema-less personas.
Provider-facing schema carriage and live LLM conformance remain unimplemented.

Determination

WS5-C0 ARCHITECTURAL ASSESSMENT: ACCEPTED.

Behavioural implementation remains subject to the opening controls below.

3. D-1: Live Provider Environment
Determination: CONDITIONALLY APPROVED

The Authority selects the existing DP-7-governed live-provider environment.

Provider: Remote Ollama
Model: gemma4:12b
Endpoint configuration: CHORAIS_OLLAMA_ENDPOINT

This approval is restricted to WS5-C conformance.

Mandatory restrictions
No additional model is authorised.
No alternative live provider is authorised.
No new transport implementation is authorised.
No credential or endpoint value may be embedded in source or evidence.
Live transport must remain disabled outside the authorised test.
Existing governance admission remains mandatory.
External network execution must be explicitly enabled for the test.
Test inputs must contain no unauthorised sensitive information.

The named environment is approved as the intended test target, not certified as currently reachable.

Actual invocation requires the live-testing gate in §9.

4. D-2: Markdown-Fenced JSON
Determination: STRICT PARSING RETAINED

The Authority determines that WS5-C SHALL initially preserve strict JSON parsing.

Where a persona declares a structured output schema, a provider response containing Markdown fences SHALL continue to fail explicitly under the existing contract.

Future option

Bounded strip_fences extraction MAY be evaluated as a separate corrective proposal.

The proposal must establish:

Exact permitted fence forms.
Preservation of JSON type integrity.
Rejection of surrounding non-JSON content.
No arbitrary response repair.
No governance or validation bypass.
Compatibility with existing CIET validation.

Fence-tolerant parsing is not authorised by this disposition.

5. D-3: Schema-Less Persona Behaviour
Determination: opaque_text RETAINED

The Authority confirms that personas without an authored io_schema SHALL retain the accepted schema-less response contract.

No default structured projection is authorised.

The Executor SHALL preserve the distinction between:

Structured responses governed by an authored schema.
Schema-less responses governed by the accepted opaque_text fallback.

A schema-less persona SHALL NOT be represented as having passed structured schema validation.

6. D-4: Certified-Surface Direction
Determination: NARROW SCHEMA-CARRIAGE DESIGN ADOPTED

The Authority accepts provider-facing io_schema carriage as the preferred implementation direction.

Primary candidate surface

chorais/runtime/persona_executor.py

Identified integration points
_normalize_request
_to_provider_request

Zed SHALL verify their current definitions and call chains before proposing changes.

Required behaviour

The implementation SHALL:

Receive the accepted authored io_schema.
Preserve its supported structure.
Carry the schema into the cognition request.
Supply an appropriate provider-facing output-format instruction.
Preserve provider identity and configuration.
Preserve governance admission.
Return the provider response to the existing parser.
Apply existing CIET validation.
Materialise the result through the existing WS5-A pathway.
Publish validated output through the accepted WS-3 binding contract.

Certified-surface restriction

persona_executor.py remains a protected, XM8-pinned surface.

This disposition approves the architectural direction but does not independently authorise modification of that protected file.

Zed SHALL return the exact certified-surface amendment for Authority issue.

No frozen delegated request contract may be changed without separate approval.

7. D-5: WS5-C Acceptance Architecture

The Authority adopts WS5-C0..C11 as the governing implementation acceptance structure.

Evidence Gate Matrix
Gate	Required evidence	Acceptance condition
WS5-C0	Opening architecture, provider governance and surface schedule	Authority-approved baseline
WS5-C1	Chord io_schema → IR → runtime carriage	Authored schema preserved
WS5-C2	Provider request capture	Schema instruction reaches provider
WS5-C3	Parsing and CIET validation tests	Invalid responses fail explicitly
WS5-C4	Two different persona schemas	Independent typed content preserved
WS5-C5	Canonical result comparison	Common metadata and failure semantics
WS5-C6	Actual authorised Ollama invocation	Live request and response evidenced
WS5-C7	WS-3 binding and CLI tests	Validated structured output published
WS5-C8	Governance, provenance and replay	Decisions attributable and preserved
WS5-C9	Malformed, refused and failed response tests	No false successful materialisation
WS5-C10	Targeted regression, sanity, XM8 and final full unit suite	No unexplained regression or drift
WS5-C11	Documentation and future-concern reconciliation	Accepted evidence linked; residuals owned

Gate interpretation

Each gate SHALL be classified:

PASS
PASS WITH QUALIFICATION
BLOCKED
NOT YET TESTED

No gate may be promoted to PASS merely because its implementation has been proposed.

WS5-C6 requires actual live-provider evidence. Mock-only execution cannot satisfy it.

8. Live LLM Test Safeguards

The Authority establishes the following mandatory checklist.

LIVE-G0: Pre-Invocation Authorisation

Before any live LLM request, Zed SHALL verify:

The live-provider Authority determination is recorded.
DP-7 permits the proposed execution.
CHORAIS_OLLAMA_ENDPOINT is explicitly configured.
The endpoint is reachable through the authorised transport.
The selected model is exactly gemma4:12b.
No alternative provider or model is selected by fallback.
Live transport is enabled only for the authorised test.
Existing provider admission succeeds.
No unauthorised credentials are required.
Test inputs contain no sensitive or restricted data.
Request and response logging follows existing redaction rules.
Timeout and cancellation limits are defined.
Request-count and resource limits are recorded.
Failure and retry behaviour is explicitly defined.
Test execution cannot silently fall back to a mock provider.
Repository HEAD and applicable configuration digests are recorded.
No standing pause prohibits the invocation.

All checklist items must PASS before live invocation.

A failed or unknown item blocks the live test.

9. Live LLM Acceptance Tests

The existing LIVE-01..LIVE-15 population remains binding.

ID	Required demonstration
LIVE-01	Authorised provider initialisation
LIVE-02	Actual provider and model identity
LIVE-03	Chord-authored persona execution
LIVE-04	Actual cognition request transmitted
LIVE-05	Actual model response received
LIVE-06	Response parsed and materialised
LIVE-07	Applicable schema validation performed
LIVE-08	Persona-specific fields preserved
LIVE-09	Structured result available through WS-3 binding
LIVE-10	CLI presents the validated result
LIVE-11	Governance and provenance attributable
LIVE-12	Provider failure explicit
LIVE-13	Timeout explicit
LIVE-14	Invalid structured response fails safely
LIVE-15	Mock/live contract compatibility assessed

Required evidence

Zed SHALL record:

The exact .chord fixture.
Provider and model identifiers.
Request schema or output instruction.
Invocation status.
Response classification.
Parsing result.
Validation result.
Materialised persona result.
WS-3 binding result.
CLI output.
Relevant provenance.
Failure details where applicable.

Sensitive configuration and credentials SHALL NOT be included.

10. Persona-Specific Schema Conformance

The Authority requires at least two independently defined persona schemas.

The tests SHALL establish:

Different required fields.
Different optional fields.
Correct field types.
Missing-field rejection.
Incorrect-type rejection.
Correct structured result publication.
Consistent common metadata.
No leakage between persona configurations.

The implementation SHALL reuse existing CIET validation.

No second validator or materialisation engine is authorised.

11. WS-3 Binding and Output Integrity

Validated persona results SHALL remain consumable through the accepted generic WS-3 binding contract.

The Executor SHALL demonstrate:

Structured result carriage.
Field-level downstream reference resolution.
Preservation of JSON-compatible types.
Declared composition output.
Equivalent underlying values through supported CLI entry points.
Governance refusal preventing successful publication.

No persona-specific binding namespace is authorised.

12. XM8 Preservation

The accepted WS5-B manifest is the starting baseline.

Manifest SHA-256:

73988a1d900d65d918e2f1342a68ba97e49d11c8d01a5a69624966b29c3e5255

Membership: 398.

Zed SHALL:

Record protected-file digests before modification.
Identify every proposed pinned-surface change.
Establish an attributable interim drift ledger.
Run XM8 lockdown at relevant integration gates.
Stop on unexplained drift.
Prepare a consolidated re-freeze request.
Obtain separate Authority before changing the manifest.

No automatic re-pin or membership change is authorised.

13. Efficient Regression Scheduling

WS5-C SHALL retain the established tiered testing model.

During implementation

Run targeted tests for:

Cognition request construction.
Provider schema carriage.
Response parsing.
CIET validation.
Persona materialisation.
WS-3 binding.
Governance refusal.

At integration gates

Run:

Chord sanity.
Mock/live contract tests.
Relevant WS5-A/B compatibility.
XM8 lockdown.

At final closure review

Run the full unit suite once against the final implementation baseline.

An earlier full run is required only if a broad shared contract changes, an unexplained regression appears or an Authority condition mandates it.

Live-provider tests SHALL remain separately identified from deterministic regression tests.

14. Future Concerns

The Authority preserves:

Concern	WS5-C treatment
RC-WS5A-P-1	Provider/model authorability remains OPEN
RC-WS5A-P-3	CIET IOValidator ownership preserved
RC-WS5A-P-2/P-4	Existing dispositions unchanged
R-17	Original Level-S tool-work obligation remains OPEN
C-7b	CLOSED with accepted qualification
RC-WS5A-TOOL-BINDING-01	OPEN, R-27
Literal-None limitation	Preserved
DOC-WT-006 / DOC-TUT-009	EVIDENCE-PENDING

No concern is closed or reassigned by this disposition.

15. Implementation Readiness Return

Before modifying persona_executor.py or invoking the live provider, Zed SHALL return a concise implementation-readiness package.

IR-D1: Exact Surface Schedule

Identify:

File and function.
Current digest.
Frozen or certified status.
Proposed modification.
Authorising instrument.
Required regression tests.

IR-D2: Request-Carriage Contract

Demonstrate the proposed mapping:

Authored io_schema → PersonaIR → cognition request → provider-facing instruction.

Identify any required changes to frozen request types.

IR-D3: CIET Boundary

Identify the existing parser and validator entry points.

Confirm no CIET-owned modification is required.

IR-D4: Live Environment Verification

Complete LIVE-G0 without disclosing secrets.

IR-D5: Test and Fixture Plan

Map:

WS5-C1..C11.
LIVE-01..LIVE-15.
SC-01..SC-10.
E2E-C1..C6.

Every test SHALL have a proposed fixture, execution route and evidence location.

IR-D6: Authority Decision Brief

Return:

Exact certified-surface exception required.
Any frozen-contract amendment.
Provider-governance limitations.
Proposed implementation sequence.
Remaining stop conditions.

Readiness outcome

Zed SHALL recommend:

READY FOR IMPLEMENTATION
READY WITH CONDITIONS
RETURN FOR CORRECTION
BLOCKED

16. Implementation Authority Boundary

The Authority determines:

Permitted immediately:

Recording this disposition.
Completing IR-D1..IR-D6.
Read-only architecture verification.
Additive test planning.
Live-environment readiness checks that do not invoke the model.

Not yet permitted:

Modifying persona_executor.py.
Changing frozen delegated request contracts.
Invoking the live LLM.
Changing CIET validation.
Adding new Chord syntax.
Implementing fence-tolerant parsing.
Changing opaque_text.
Modifying the XM8 manifest.

Subsequent implementation act

If IR-D1..IR-D6 establish a compliant bounded solution, the Authority SHALL consider issuing:

AUTHORITY-CHORAIS-MVP-ER-01-WS5C-CERTIFIED-SURFACE-AND-LIVE-EXECUTION-IMPLEMENTATION-01

That act should contain the exact permitted surfaces, provider-test authority and executable acceptance requirements.

17. Stop Conditions

Zed SHALL stop and return if:

A new Chord grammar construct is required.
A frozen request contract must change.
A certified surface lacks explicit modification authority.
CIET validation requires unauthorised modification.
A second materialisation mechanism becomes necessary.
Governance admission cannot be preserved.
Live provider identity cannot be verified.
An unauthorised model or endpoint would be used.
Structured output cannot preserve types.
Invalid responses become successful outputs.
An unexplained XM8 discrepancy appears.
A standing pause prohibits the activity.
Cluster cognition or WS-6 functionality becomes implicated.

No workaround or implicit authority expansion is permitted.

18. Recording Direction

Zed SHALL:

Record this disposition verbatim in programme history.
Record WS5-C0 as accepted.
Append the Authority decisions to the tranche session log.
Update active-tranche Working State additively.
Preserve C-D1..C-D12.
Prepare IR-D1..IR-D6.
Verify the live-provider environment without invoking the model.
Return the implementation-readiness recommendation.
Preserve all thirteen standing pauses.
Leave WS-6 unopened.
Make no remote Git push.

No new .fugue/work/ population is authorised.

19. Final Authority Determination

D-1: WS5-C opening assessment is ACCEPTED.

D-2: Remote Ollama gemma4:12b is CONDITIONALLY APPROVED AS THE LIVE TEST TARGET.

D-3: Strict JSON parsing is RETAINED.

D-4: Schema-less opaque_text behaviour is RETAINED.

D-5: Provider-facing io_schema carriage is the ADOPTED IMPLEMENTATION DIRECTION.

D-6: Existing CIET validation and WS-3 binding remain AUTHORITATIVE.

D-7: WS5-C0..C11 are ADOPTED AS EVIDENCE GATES.

D-8: LIVE-01..LIVE-15 remain MANDATORY FOR LIVE CONFORMANCE.

D-9: LIVE-G0 safeguards are MANDATORY BEFORE INVOCATION.

D-10: Certified-surface modification requires SEPARATE AUTHORITY.

D-11: XM8 re-freeze requires SEPARATE AUTHORITY.

D-12: IR-D1..IR-D6 are MANDATORY BEFORE IMPLEMENTATION.

D-13: WS5-C behavioural implementation is NOT YET AUTHORISED.

D-14: WS-6 remains UNOPENED.

Sign-off

Authority: figurativelycthulhu
Disposition: ACCEPT WS5-C OPENING AND DIRECT BOUNDED IMPLEMENTATION READINESS
Live LLM target: REMOTE OLLAMA / gemma4:12b
Schema carriage: ADOPTED, IMPLEMENTATION GATED
Strict parsing: RETAINED
Schema-less fallback: opaque_text RETAINED
Live invocation: NOT YET AUTHORISED
Certified-surface modification: NOT YET AUTHORISED
WS-6: NOT OPENED
Remote push: NOT AUTHORISED

End of Authority Disposition.
