# AUTHORITY-CHORAIS-MVP-ER-01-WS5C-OPENING-AND-LIVE-LLM-READINESS-01

Authority Commission: Persona Materialisation, Structured Cognition Output and Live LLM End-to-End Validation

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: CHORAIS-MVP-ER-01-WS-5
Proposed phase: WS5-C
Classification: Future-phase opening assessment, architectural reconciliation and live-provider validation planning
Status: DRAFT FOR AUTHORITY ISSUE

Predecessors: WS5-A accepted; WS5-B closure pending.

Implementation authority: Assessment and test planning only until opening gates and provider-governance decisions are accepted.

1. Purpose

The Authority proposes WS5-C to establish reliable persona response materialisation and full live LLM execution conformance.

The phase SHALL investigate and, following separate implementation authority, realise:

Provider-facing io_schema carriage.
Structured-output instructions.
Persona-specific schema validation.
Common persona result semantics.
Reliable JSON materialisation.
Explicit malformed-response handling.
Provider and model selection integrity.
Live LLM execution.
End-to-end Chord-to-CLI output.
Governance, provenance and replay boundaries.
Primary objective

A Chord-authored persona should be able to execute against an authorised live LLM, receive a response matching its declared output contract, materialise that response into a validated structured result, and publish it through the accepted WS-3 output pathway.

2. Opening Boundary

WS5-C SHALL NOT commence behavioural implementation until WS5-B is formally accepted and closed.

Upon issue, this instrument authorises preparation and opening assessment only.

The Executor SHALL verify:

WS5-B closure status.
Current provider contracts.
Current materialisation behaviour.
Existing CIET validation ownership.
Applicable standing pauses.
Certified and frozen surfaces.
Available authorised live-provider configurations.

No provider transport or cognition contract change is authorised at opening.

3. Mandatory Architecture Audit

Zed SHALL inspect:

Existing PersonaExecutor.
Cognition request construction.
_normalize_request.
Provider injection and default resolution.
Existing io_schema carriage.
Response parsing and validation.
IOValidator.
Persona materialisation.
WS-3 binding and output.
Existing provider tests.
Live-provider transport configuration.

The audit SHALL identify the smallest implementation changes needed.

4. Live LLM Testing Scope

The Authority requires WS5-C to include actual live LLM execution, not only mock-provider tests.

Mandatory test classes

LIVE-01: Authorised live provider initialisation.

LIVE-02: Explicit provider/model identity.

LIVE-03: Chord-authored persona execution.

LIVE-04: Actual cognition request transmitted.

LIVE-05: Actual model response received.

LIVE-06: Response parsed and materialised.

LIVE-07: Schema validation performed.

LIVE-08: Persona-specific fields preserved.

LIVE-09: Structured result returned through WS-3 binding.

LIVE-10: CLI output presents the result.

LIVE-11: Governance and provenance attributable.

LIVE-12: Provider failure handled explicitly.

LIVE-13: Timeout handled explicitly.

LIVE-14: Invalid structured response fails safely.

LIVE-15: Mock and live execution contracts compared.

Mandatory evidence

A mocked provider response SHALL NOT satisfy LIVE-04 or LIVE-05.

The Executor SHALL capture actual provider invocation and response evidence, subject to governance and redaction requirements.

5. Live Provider Governance

The Authority requires Zed to identify the approved live-provider test environment before execution.

Opening checklist
Provider identity verified.
Model identity verified.
Existing transport explicitly enabled.
Required credentials or local runtime available.
Network and data-handling permissions verified.
Test inputs contain no unauthorised sensitive data.
Resource and cost limits established.
Timeout and cancellation behaviour defined.
Logging and provenance redaction established.
Test environment isolated where required.

Live testing SHALL NOT proceed without explicit provider-governance acceptance.

Existing restriction

Any standing DP-7 live-provider restriction remains binding.

No broader provider or model is authorised merely because it is technically available.

6. Structured Persona Result Contract

The Authority requires a common result boundary with persona-specific content.

Design objectives
Consistent persona identity.
Consistent execution status.
Consistent provider attribution.
Consistent schema identity where declared.
Consistent validation outcome.
Consistent failure semantics.
Persona-specific content fields.
Typed WS-3 result binding.

The Executor SHALL reuse existing accepted result structures.

No new frozen runtime envelope is authorised without a separate decision.

7. io_schema Carriage

Zed SHALL determine how authored io_schema reaches the provider request.

The proposed contract SHALL distinguish:

Authored schema declaration.
Runtime schema representation.
Provider-facing output-format instruction.
Returned response.
Parsed result.
Schema validation.
Canonical persona output.
Mandatory safeguard

A schema declaration SHALL NOT be represented as enforced merely because it exists in PersonaIR.

The runtime must demonstrate that the response was validated against the applicable schema.

8. Markdown-Fenced JSON

The Authority reserves the decision whether JSON enclosed in Markdown fences should be accepted.

Zed SHALL compare:

Strict JSON-only parsing.
Bounded fence extraction.
Provider-native structured-output mode.
Explicit rejection with diagnostics.

No automatic repair or permissive parsing is authorised by this opening commission.

9. Schema-Less Personas

The existing opaque_text fallback remains accepted.

WS5-C SHALL assess whether:

Schema-less personas should continue returning text.
An explicit structured-output mode is necessary.
A default structured projection is desirable.
Such projection would weaken existing semantics.

No default structured projection is authorised.

10. Provider Selection

The Executor SHALL preserve the distinction between:

Authored provider selection.
Execution-context injection.
Configured system defaults.
Actual resolved provider identity.

The current provider/model authorability concern remains OPEN.

WS5-C SHALL not claim that provider selection is Chord-authorable unless the accepted language contract supports it.

11. Persona-Specific Schema Conformance

The future implementation SHALL support independent persona content schemas.

Proposed tests:

ID	Requirement
SC-01	Research persona schema
SC-02	Review persona schema
SC-03	Different required fields
SC-04	Different optional fields
SC-05	Type validation
SC-06	Missing-field failure
SC-07	Additional-field policy
SC-08	Schema identity/version attribution
SC-09	WS-3 typed binding
SC-10	CLI JSON output integrity

The persona examples are illustrative. Actual schema fields SHALL be determined from accepted authoring and validation contracts.

12. End-to-End Scenarios
E2E-C1: Live structured persona

Chord source → live provider → structured response → validation → CLI output.

E2E-C2: Two persona schemas

Two independent persona executions return different validated content structures.

E2E-C3: Invalid response

Malformed or schema-invalid response produces an attributable failure.

E2E-C4: Governance refusal

Unauthorised provider invocation is refused before execution.

E2E-C5: Provider failure

Timeout or unavailable provider produces an explicit failure.

E2E-C6: Mock/live parity

The same accepted persona result contract is demonstrated using mock and live providers.

13. Acceptance Gates
Gate	Requirement
WS5-C0	Opening architecture and provider governance
WS5-C1	Authored io_schema carriage
WS5-C2	Provider-facing structured-output instruction
WS5-C3	Response parsing and validation
WS5-C4	Persona-specific schema support
WS5-C5	Common result contract
WS5-C6	Live LLM execution
WS5-C7	WS-3 binding and CLI output
WS5-C8	Governance, provenance and replay
WS5-C9	Negative-path conformance
WS5-C10	Regression and preservation
WS5-C11	Documentation and residual concerns

These are proposed future implementation gates.

They SHALL be ratified or amended after WS5-C0.

14. Regression Strategy

WS5-C SHALL use the same tiered testing discipline:

During implementation: Targeted cognition, provider, schema and materialisation tests.

At integration: Mock/live parity, Chord sanity, relevant WS5-A/B compatibility and XM8 lockdown.

At final closure: Full unit regression once against the final implementation baseline.

Live-provider tests SHALL be separately identified because their external dependencies and nondeterministic outputs differ from deterministic unit tests.

15. XM8 and Certified Surfaces

Zed SHALL inventory:

Pinned cognition surfaces.
Frozen provider contracts.
PersonaExecutor.
Response validators.
Materialisation functions.
Provider request construction.
CLI output boundaries.

No protected-file modification is authorised by this opening commission.

A separate certified-surface determination and XM8 preservation act SHALL be required where applicable.

16. Future Concerns

WS5-C SHALL assess:

RC-WS5A-P-1, provider/model authorability.
RC-WS5A-P-3, CIET IOValidator.
Existing materialisation limitations.
Literal None versus missing-field semantics.
Provider-facing schema carriage.
Markdown-fenced JSON handling.

R-17 and C-7b remain WS5-B closure matters unless separately carried forward.

Runtime Resilience and ECOS-J concerns retain their existing ownership.

No concern is closed or reassigned by this commission.

17. Required Deliverables

C-D1: Opening Architecture and Provider Inventory.

C-D2: Cognition Request and io_schema Carriage Assessment.

C-D3: Existing Materialisation and Validator Contract.

C-D4: Live Provider Governance and Test Environment Plan.

C-D5: Structured Persona Result Contract Proposal.

C-D6: Markdown-Fenced JSON and Schema-Less Response Options.

C-D7: Persona-Specific Schema Test Plan.

C-D8: LIVE-01..LIVE-15 Acceptance Specification.

C-D9: E2E-C1..C6 Test Plan.

C-D10: Certified-Surface and XM8 Impact Assessment.

C-D11: Residual Concerns and Ownership Matrix.

C-D12: Authority Implementation Recommendation.

18. Stop Conditions

Zed SHALL stop and return if:

WS5-B closure has not been confirmed before behavioural implementation.
Live provider governance is unresolved.
A frozen provider contract requires modification.
A CIET-owned validator requires unauthorised changes.
New Chord syntax becomes necessary.
A second materialisation engine is required.
Governance refusal could become successful output.
Structured output loses type integrity.
Live testing requires unauthorised network access or credentials.
An unexplained XM8 discrepancy appears.
A standing pause prohibits the work.
Cluster cognition or WS-6 functionality becomes implicated.
19. Recording Direction

Zed SHALL:

Record the WS5-C opening commission in programme history.
Preserve WS5-C as OPEN FOR ASSESSMENT ONLY.
Append the opening event to the tranche session log.
Update active-tranche Working State.
Complete C-D1..C-D12.
Return required architectural and provider-governance decisions.
Make no default .fugue/work/ population.
Leave WS-6 unopened.
Make no remote Git push.
20. Final Authority Direction

WS5-C: PROPOSED FOR OPENING AS AN ASSESSMENT PHASE.

LIVE LLM TESTING: MANDATORY FUTURE ACCEPTANCE OBJECTIVE.

MOCK-ONLY EVIDENCE: INSUFFICIENT FOR LIVE CONFORMANCE.

STRUCTURED PERSONA MATERIALISATION: CORE SCOPE.

PROVIDER-FACING SCHEMA CARRIAGE: CORE SCOPE.

CIET VALIDATION OWNERSHIP: PRESERVED.

WS5-B CLOSURE: PREREQUISITE TO BEHAVIOURAL IMPLEMENTATION.

CERTIFIED-SURFACE CHANGES: SEPARATE AUTHORITY.

WS-6: NOT OPENED.

Sign-off

Authority: figurativelycthulhu
Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS5C-OPENING-AND-LIVE-LLM-READINESS-01
Classification: OPENING ASSESSMENT AND LIVE-LLM READINESS
Live testing: REQUIRED AFTER GOVERNANCE APPROVAL
Behavioural implementation: NOT AUTHORISED
Remote push: NOT AUTHORISED

End of Authority Commission.
