# ADDENDUM WS5-A2-P

Authority Addendum: Provider Injection, Cognition Configuration and Persona Response Materialisation

Parent commission: AUTHORITY-CHORAIS-MVP-ER-01-WS5-A-PERSONA-EXECUTION-REALISATION-01
Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS5-A
Classification: Binding architecture investigation and implementation acceptance addendum
Status: DRAFT FOR ISSUE

> Recording provenance (additive note, recorded 2026-12-15): recorded verbatim in programme history on delivery to the Executor, under the governing commission AUTHORITY-CHORAIS-MVP-ER-01-WS5-A-PERSONA-EXECUTION-REALISATION-01 and the recorded certified-surface disposition AUTHORITY-CHORAIS-MVP-ER-01-WS5A-CERTIFIED-SURFACE-AND-DREQ1-DISPOSITION-01. Effective upon issue per session precedent; recorded as issued with this recording. Binding architecture investigation and implementation acceptance addendum to WS5-A: provider injection explicit and governed (Part A); persona response materialisation mandatory acceptance area with common envelope objective and persona-specific schemas (Part B); end-to-end conformance E2E-P1..P6 (Part C); separated authority boundaries — existing WS5-A surfaces only, no new language, provider or frozen-contract change (Part D). WS5-B and WS-6 NOT OPENED; System Probe unchanged; remote push NOT AUTHORISED.

Implementation authority: Existing WS5-A surfaces only. New language, provider and frozen-contract changes remain Authority-reserved.

1. Purpose

The Authority extends WS5-A's acceptance requirements to establish:

- Provider selection independent of persona execution logic.
- Explicit provider injection into the cognition engine.
- Governed default-provider resolution.
- Faithful Chord authoring-to-runtime configuration carriage.
- Predictable LLM response materialisation.
- Common structured response semantics.
- Persona-specific output-schema support.
- Validation, provenance and replay.
- Compatibility with WS-3 binding and composition output.

The Executor SHALL first determine which capabilities already exist.

No duplicate provider resolver or response-materialisation engine is authorised.

PART A: PROVIDER INJECTION

2. Architectural Principle

The Authority determines:

A persona SHALL receive its cognition provider through an explicit, governed execution contract. The cognition engine SHALL NOT assume a particular provider implementation.

A default provider MAY be selected through an accepted configuration or default-resolution mechanism.

However, that selection must be explicit, attributable and governed.

Required separation

| Responsibility | Owner |
| --- | --- |
| Chord provider declaration | Accepted Chord authoring contract |
| Provider configuration | Existing provider/configuration machinery |
| Default selection | Accepted default-resolution policy |
| Provider admission | Existing governance |
| Provider instance resolution | Existing provider machinery |
| Cognition execution | Existing PersonaExecutor |
| Result materialisation | Accepted response contract |

Provider selection must not be hard-coded into persona execution.

3. Mandatory Cognition Engine Audit

Before behavioural modification, Zed SHALL inspect:

| Path | Purpose |
| --- | --- |
| chorais/runtime/persona_executor.py | Existing provider resolution and invocation |
| chorais/cognition/ | Cognition engine interfaces |
| chorais/providers/ | Provider machinery |
| Existing provider-resolution and injection interfaces | Contract inventory |
| Existing mock-provider implementations | Determinism support |
| Persona runtime context construction | Injection surface |
| Cognition request construction | Request carriage |
| Response parsing and validation | Materialisation inventory |
| Existing persona and cognition tests | Regression baseline |

For each relevant execution pathway, record:

- Provider origin.
- Provider selection precedence.
- Provider identity.
- Provider configuration.
- Admission decision.
- Engine invocation.
- Returned response type.
- Response parsing.
- Result materialisation.
- Error and provenance behaviour.

The audit SHALL identify any hard-coded provider assumptions.

4. Provider Resolution Precedence

Zed SHALL evaluate the following proposed precedence:

1. Explicit, authorised Chord-authored provider binding.
2. Explicit execution-context provider override.
3. Accepted persona configuration.
4. Accepted system default.
5. Explicit failure where no eligible provider exists.

This is a proposed precedence model, not an assertion that the current runtime implements it.

The Executor SHALL reconcile it with existing accepted provider and governance contracts.

No implicit fallback may bypass admission or silently substitute a different provider.

5. WS5-A2-P Acceptance Checklist

| ID | Requirement | Evidence |
| --- | --- | --- |
| PA-P01 | Existing provider machinery inventoried | Source and test matrix |
| PA-P02 | Accepted Chord provider fields identified | Parser/IR evidence |
| PA-P03 | Provider configuration survives carriage | Source-to-runtime trace |
| PA-P04 | Provider supplied explicitly to cognition execution | Invocation evidence |
| PA-P05 | No provider implementation hard-coded | Source audit |
| PA-P06 | Accepted default selection demonstrated | Default-resolution test |
| PA-P07 | Explicit provider takes precedence where authorised | Precedence test |
| PA-P08 | Unknown provider fails explicitly | Negative test |
| PA-P09 | Prohibited provider fails before execution | Governance test |
| PA-P10 | Mock/injectable provider works | End-to-end test |
| PA-P11 | Real transport remains default OFF | Configuration test |
| PA-P12 | Provider identity appears in provenance | Attribution test |
| PA-P13 | Provider failure is not silently replaced | Failure test |
| PA-P14 | Existing provider tests remain green | Regression |
| PA-P15 | No second provider resolver introduced | Architecture review |
| PA-P16 | Any authoring gap is recorded | Residual concern |

Gate PA-P

All requirements SHALL be assessed.

A requirement may be recorded as BLOCKED BY AUTHORING CONTRACT only where the Executor demonstrates that satisfying it requires separately reserved language authority.

Such a result does not constitute PASS.

PART B: PERSONA RESPONSE MATERIALISATION

6. Architectural Objective

The Authority requires a predictable distinction between:

- Raw provider response.
- Parsed response.
- Schema-validated response.
- Persona-specific result.
- Canonical runtime result.
- Published composition output.

These are separate stages of interpretation.

A provider returning syntactically valid JSON does not establish that the response satisfies the persona's intended schema.

7. Common Persona Result Contract

Zed SHALL investigate whether an existing accepted result contract already supports the following conceptual structure:

```json
{
  "persona": {
    "name": "Researcher",
    "version": "1.0.0"
  },
  "status": "success",
  "content": {
    "summary": "Example result",
    "findings": []
  },
  "schema": {
    "id": "research-result",
    "version": "1.0"
  }
}
```

This is a proposed conceptual envelope, not an authorised new runtime schema.

The design SHALL favour reuse of existing runtime result and provenance structures.

The common envelope should establish predictable metadata and status semantics while allowing the content field to vary by persona.

Core principle

The result envelope should be consistent; the persona's content schema may be different.

A researcher, reviewer, planner or analyst should not be forced into identical domain-specific fields.

8. Persona-Specific Schema Support

The design SHALL determine how a persona declares or receives its expected response schema.

Potential sources include:

- Existing PersonaIR configuration.
- Existing cognition configuration.
- Existing output contracts.
- An accepted schema reference.
- A governed execution-context contract.

Zed SHALL not introduce a new Chord schema declaration without Authority approval.

Required capabilities

Where a schema is supplied:

- Validate the returned JSON.
- Preserve supported types.
- Identify missing required fields.
- Reject invalid field types.
- Apply accepted optional-field semantics.
- Preserve additional fields only where permitted.
- Attribute validation failures.
- Prevent invalid responses from being published as successful persona results.

9. Materialisation Failure Semantics

The Executor SHALL distinguish:

| Condition | Required treatment |
| --- | --- |
| Valid JSON, valid schema | Materialise successfully |
| Valid JSON, wrong schema | Explicit validation failure |
| Invalid JSON | Explicit parsing failure |
| Missing required field | Explicit validation failure |
| Wrong field type | Explicit validation failure |
| Provider refusal | Preserve refusal |
| Governance refusal | Preserve governance decision |
| Provider timeout | Preserve execution failure |
| No declared schema | Apply the accepted unschematized-response contract |

No automatic JSON repair, retry or coercion is authorised unless already permitted by an accepted contract.

10. Persona Materialisation Acceptance Matrix

| ID | Scenario | Required outcome |
| --- | --- | --- |
| PM-01 | Existing materialisation machinery | Fully inventoried |
| PM-02 | Valid structured response | Accepted |
| PM-03 | Invalid JSON | Explicit failure |
| PM-04 | Missing required field | Explicit failure |
| PM-05 | Incorrect field type | Explicit failure |
| PM-06 | Optional field absent | Contract-defined outcome |
| PM-07 | Persona-specific fields | Preserved |
| PM-08 | Two personas with different schemas | Both supported independently |
| PM-09 | Common result metadata | Consistent |
| PM-10 | Authored persona identity | Preserved |
| PM-11 | Provider identity | Attributable |
| PM-12 | Schema identity/version | Attributable |
| PM-13 | Governance refusal | Not materialised as success |
| PM-14 | Provider failure | Not materialised as success |
| PM-15 | WS-3 binding | Structured result consumable |
| PM-16 | CLI JSON output | Structure and types preserved |
| PM-17 | Replay | Validation decision reproducible |
| PM-18 | No schema declared | Explicit accepted fallback |
| PM-19 | No competing result engine | Verified |
| PM-20 | Existing persona tests | Remain green |

Gate PM

The Executor SHALL establish an accepted response-materialisation contract before claiming complete structured persona output.

Where a new frozen result shape or Chord authoring construct is required, implementation SHALL stop for Authority determination.

PART C: END-TO-END CONFORMANCE

11. Required Execution Scenarios

E2E-P1: Explicit Provider Injection

A Chord-authored persona executes using an accepted provider binding.

The execution record SHALL identify the provider actually selected.

E2E-P2: Default Provider Resolution

A persona without an explicit provider uses the accepted system default.

The default's origin SHALL be attributable.

E2E-P3: Structured Persona Response

A deterministic mock provider returns valid JSON.

The response is validated and materialised into the accepted persona result contract.

E2E-P4: Persona-Specific Schema

Two different persona definitions use different content schemas.

Both SHALL produce results through the same common materialisation boundary.

This may be demonstrated through separate single-persona executions. It does not authorise WS5-B.

E2E-P5: Invalid Response

A provider returns malformed or schema-invalid output.

The runtime SHALL fail explicitly and SHALL NOT publish a successful result.

E2E-P6: WS-3 Output

A structured persona result is consumed through the existing WS-3 binding model and returned through the canonical CLI output contract.

12. Test Requirements

Zed SHALL:

- Reuse existing persona and cognition tests.
- Identify uncovered response-materialisation cases.
- Add deterministic mock-provider fixtures.
- Test actual Chord-to-PersonaExecutor execution.
- Verify both human-readable and JSON CLI output.
- Preserve authored persona identity.
- Preserve governance refusal.
- Verify replay and provenance.
- Avoid real-provider network dependencies.
- Maintain existing regression and XM8 controls.

The existing assessment reports that PersonaExecutor's component tests pass, but canonical Chord-authored persona execution remains disconnected.

PART D: AUTHORITY BOUNDARIES

13. Implementation Scope

Permitted

- Read-only cognition/provider/materialisation audit.
- Existing contract reconciliation.
- Provider-injection wiring within authorised WS5-A surfaces.
- Reuse of existing response validation.
- Additive tests and fixtures.
- Existing WS-3 output integration.
- Provenance and replay validation.

Separately reserved

- New Chord provider/model syntax.
- New response-schema authoring syntax.
- New frozen result envelope.
- New provider transports.
- New provider registry semantics.
- Automatic JSON repair.
- New materialisation engine.
- General parallel persona execution.

14. Stop Conditions

Zed SHALL stop and return to the Authority if:

- The engine cannot accept a provider without changing a frozen contract.
- The accepted authoring vocabulary cannot express mandatory provider selection.
- A second provider resolver becomes necessary.
- A new result schema conflicts with accepted runtime contracts.
- Persona-specific schema validation requires unauthorised language changes.
- Provider or governance refusal becomes successful output.
- Existing persona identity is lost.
- Materialisation changes WS-3 binding semantics.
- A protected surface requires unapproved modification.
- XM8 drift is unexplained.
- A standing pause prohibits implementation.

15. Required Deliverables

P-D1: Cognition Engine and Provider Machinery Audit.

P-D2: Provider Selection and Injection Contract.

P-D3: Chord Provider Authorability Matrix.

P-D4: Provider Precedence and Governance Test Report.

P-D5: Existing Persona Materialisation Audit.

P-D6: Common Persona Result Contract Recommendation.

P-D7: Persona-Specific Schema Design.

P-D8: PM-01..PM-20 Acceptance Matrix.

P-D9: PA-P01..PA-P16 Acceptance Matrix.

P-D10: End-to-End Provider and Materialisation Evidence.

P-D11: Regression, XM8 and Compatibility Report.

P-D12: Authority Decision Briefing and Residual Concerns.

16. Final Authority Direction

The Authority determines:

- PROVIDER INJECTION: EXPLICIT AND GOVERNED.
- HARDCODED PROVIDER ASSUMPTIONS: PROHIBITED.
- SYSTEM DEFAULTS: PERMITTED UNDER ACCEPTED PRECEDENCE.
- PERSONA RESPONSE MATERIALISATION: MANDATORY WS5-A ACCEPTANCE AREA.
- COMMON RESULT ENVELOPE: REQUIRED AS A DESIGN OBJECTIVE.
- PERSONA-SPECIFIC CONTENT SCHEMAS: SUPPORTED WHERE CONTRACTUALLY AUTHORISED.
- INVALID STRUCTURED RESPONSES: FAIL EXPLICITLY.
- WS-3 BINDING AND OUTPUT CONTRACTS: PRESERVED.
- NEW LANGUAGE OR FROZEN-CONTRACT CHANGES: AUTHORITY-RESERVED.

Sign-off

Authority: figurativelycthulhu
Addendum: WS5-A2-P-PROVIDER-AND-MATERIALISATION-01
Parent: AUTHORITY-CHORAIS-MVP-ER-01-WS5-A-PERSONA-EXECUTION-REALISATION-01
Classification: BINDING PROVIDER AND RESPONSE-MATERIALISATION ACCEPTANCE
WS5-A: EXISTING BOUNDED IMPLEMENTATION AUTHORITY
WS5-B: NOT OPENED
WS-6: NOT OPENED
System Probe: UNCHANGED
Remote push: NOT AUTHORISED

End of Addendum.
