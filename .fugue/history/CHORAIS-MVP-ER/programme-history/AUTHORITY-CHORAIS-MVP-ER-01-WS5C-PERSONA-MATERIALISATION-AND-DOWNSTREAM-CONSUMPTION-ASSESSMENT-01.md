# AUTHORITY-CHORAIS-MVP-ER-01-WS5C-PERSONA-MATERIALISATION-AND-DOWNSTREAM-CONSUMPTION-ASSESSMENT-01

Recorded VERBATIM from the Authority (figurativelycthulhu), 2026-12-16.
Accompanying Authority direction (recorded in the tranche session log):
the final WS5-C closure confirmation SHALL NOT be issued until Zed returns
on PMR-D1..D15. The crucial deliverable is a persona-by-persona,
field-by-field matrix showing what an author can actually retrieve from a
materialised persona result. The field-level addressability check is
applicable to ALL personas under standard/library_personas. WS5-C closure
remains AUTHORITY-RESERVED; WS-6 NOT OPENED.

---

AUTHORITY-CHORAIS-MVP-ER-01-WS5C-PERSONA-MATERIALISATION-AND-DOWNSTREAM-CONSUMPTION-ASSESSMENT-01
Authority Commission: Complete Persona Output Inventory, Structured Materialisation and Scena Reference Conformance

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: CHORAIS-MVP-ER-01-WS-5
Phase: WS5-C
Classification: Architecture audit, exhaustive persona conformance and closure-readiness assessment
Status: DRAFT FOR AUTHORITY ISSUE

Implementation authority: Read-only investigation, additive tests and evidence only.

Parent: AUTHORITY-CHORAIS-MVP-ER-01-WS5C-NATIVE-STRUCTURED-OUTPUT-IMPLEMENTATION-01

1. Purpose

The Authority commissions Zed to establish the actual materialisation and downstream-consumption capabilities of every existing materialisable persona.

The commission SHALL answer:

For each existing Chorais persona, which outputs can be authored, generated, parsed, validated, materialised, referenced through Chord dotted notation and consumed by a subsequent Scena stage?

The investigation SHALL distinguish declared capability from demonstrated execution.

No WS5-C closure is authorised until this assessment has been returned and dispositioned.

2. Exhaustive Persona Inventory

Zed SHALL inspect all existing persona definitions, including:

Chord persona fixtures.
Standard-library personas.
Persona templates and examples.
Registry-addressable personas.
Runtime persona definitions.
Existing persona materialisation tests.
Accepted persona schemas and ADR contracts.

The inventory SHALL not be limited to Researcher, Ethicist and Red-Team Operator.

For every persona, record:

Field	Requirement
Persona identifier	Exact authoritative identity
Source	Repository path and locator
Version	Authored or registered version
Definition type	Chord, standard library, registry or runtime
Cognition contract	Accepted authored fields
Output contract	Exact io_schema or equivalent
Materialisation status	Demonstrated, component-only, declared or absent
Provider route	Mock, live or unavailable
Downstream reference	Supported dotted-reference path
Evidence	Test and execution locator
Limitation	Exact unresolved behaviour

Zed SHALL distinguish unique personas from aliases, versions, duplicates and test-only definitions.

3. Required Persona Investigations
3.1 Researcher

Zed SHALL locate the authoritative researcher.chord definition.

The investigation SHALL determine whether the persona declares or produces:

dissent
risk_scores
Any additional assessment fields.
Supporting findings.
Evidence or references.
Structured recommendations.

These names are investigation targets, not assertions that the current schema supports them.

Required demonstration

Where contractually supported, demonstrate references equivalent to:

${stages.Research.output.dissent}
${stages.Research.output.risk_scores}


Zed SHALL verify the actual accepted reference structure and field names.

If a field is nested differently, the report SHALL provide the correct authorable expression.

3.2 Ethicist

Zed SHALL identify the authoritative Ethicist persona and determine its actual fairness-assessment contract.

Investigate:

Fairness assessment.
Identified concerns.
Relevant criteria.
Supporting reasoning.
Recommendations.
Any declared score or classification.

Required demonstration

Where supported, show that a subsequent stage can consume the fairness assessment through an accepted dotted reference.

The test SHALL establish that the downstream value is the materialised field, not the entire provider response serialised as text.

3.3 Red-Team Operator

Zed SHALL determine what the existing Red-Team Operator persona actually declares and materialises.

The investigation SHALL identify whether its contract exposes structured outputs beyond a general answer.

Potential subjects to investigate include:

Findings.
Risks.
Severity classifications.
Test outcomes.
Evidence.
Recommendations.
Unresolved concerns.

No such field SHALL be claimed as supported without source evidence.

The report SHALL distinguish:

Declared output → Actual provider response → Validated materialised value → Authorable downstream reference.

4. Persona Output Classification

Every identified field SHALL receive one classification.

Classification	Meaning
M1: AUTHORABLE AND DEMONSTRATED	Declared, validated and consumed end to end
M2: MATERIALISED ONLY	Available in runtime output but downstream consumption unproven
M3: COMPONENT-REALISED	Supported by internal tests, not canonical execution
M4: DECLARED ONLY	Present in schema but not demonstrated
M5: OPAQUE OUTPUT	Available only as schema-less text
M6: UNSUPPORTED	Cannot currently be represented or consumed
M7: GOVERNANCE-BLOCKED	Requires separate Authority

These are assessment labels, not new Fugue lifecycle states.

5. Materialisation Contract Verification

For each persona with structured output, Zed SHALL establish:

Exact authored schema.
Required fields.
Optional fields.
Field types.
Nested structures.
Provider-facing schema translation.
Actual response shape.
Parsing outcome.
CIET validation outcome.
Materialised runtime representation.
WS-3 binding representation.
CLI output representation.

Mandatory principle

A successful LLM response does not prove that its individual fields are accessible to Chord authors.

Each field must be tested through the accepted reference model.

6. System Probe Echo Conformance

The Authority directs Zed to investigate whether the existing System Probe echo capability can demonstrate downstream field consumption.

Preferred test pattern
Execute an authored persona.
Materialise its structured response.
Reference a specific field using dotted notation.
Pass that field to an existing System Probe echo operation.
Capture the echoed value.
Compare the echoed value with the original materialised field.
Confirm type and provenance integrity.

Mandatory restriction

The Executor SHALL inspect the existing System Probe operation names and argument contracts before constructing fixtures.

No new System Probe operation or modification is authorised.

If the existing echo capability cannot accept the required typed value, Zed SHALL record that limitation and use a separately identified, already-authorised downstream-consumption test.

It SHALL NOT substitute a mock for System Probe evidence while describing the result as System Probe conformance.

7. Downstream Reference Acceptance Tests

For every supported structured field, the following requirements apply.

ID	Requirement
PMR-01	Persona definition identified
PMR-02	Output schema identified
PMR-03	Field authorability established
PMR-04	Provider response captured
PMR-05	Strict parsing demonstrated
PMR-06	CIET validation demonstrated
PMR-07	Materialised field type preserved
PMR-08	Correct dotted-reference path identified
PMR-09	Downstream stage consumes the field
PMR-10	System Probe echo demonstrated where supported
PMR-11	Declared composition output publishes the field
PMR-12	CLI JSON preserves the value and type
PMR-13	Missing field fails explicitly
PMR-14	Invalid field type fails validation
PMR-15	Governance refusal prevents consumption
PMR-16	Persona/provider provenance remains attributable
PMR-17	No second resolver or namespace introduced
PMR-18	No unauthorised grammar or parser change

Acceptance rule

Each requirement SHALL be classified individually for each persona.

A single successful Researcher fixture does not establish conformance for Ethicist or Red-Team Operator.

8. End-to-End Evidence

Zed SHALL prepare actual .chord fixtures for every persona that has a supported materialisation contract.

At minimum, investigate these scenario families:

E2E-M1: Researcher structured fields and downstream consumption.

E2E-M2: Ethicist fairness-assessment field consumption.

E2E-M3: Red-Team Operator structured findings and downstream consumption.

E2E-M4: Additional existing personas, individually enumerated.

E2E-M5: Missing-field and invalid-schema failures.

E2E-M6: System Probe echo and typed-value preservation.

Evidence quality

The Executor SHALL distinguish:

Literal canonical CLI execution.
Actual live LLM execution.
Deterministic mock-provider execution.
Component-level execution.
Static schema inspection.

No weaker evidence class may be presented as stronger evidence.

9. Live LLM Verification

The existing WS5-C live-provider authority remains binding.

Where live execution is authorised and applicable, Zed SHALL verify:

Actual provider and model identity.
Native structured-output request.
Response schema compliance.
Materialised field values.
Downstream reference resolution.
System Probe echo consumption where available.

Safety and governance
LIVE-G0 must pass.
Only authorised providers and models may be used.
Synthetic, non-sensitive inputs only.
No silent model substitution.
No automatic response repair.
Existing CIET validation remains binding.
Provider failure remains fail-closed.

Live testing SHALL not be used to bypass an unresolved authoring or binding limitation.

10. Existing Binding and Absence Semantics

The Authority confirms:

WS-3 generic bindings remain authoritative.
Persona-specific binding namespaces are not authorised.
Existing stages. and joins. reference contracts remain binding.
The literal-None versus missing-field qualification remains recorded.
Existing default and exists semantics are not redefined.

The Executor SHALL identify whether each persona field is available as:

A scalar.
A list.
A mapping.
A nested object.
An opaque string.

The report SHALL distinguish the value's materialised type from its CLI presentation.

11. Exhaustiveness and Coverage

The assessment SHALL produce:

A complete persona inventory.
A complete declared-output inventory.
A field-by-field materialisation matrix.
A field-by-field downstream-reference matrix.
An evidence-classification matrix.
A list of unsupported or untested fields.
A list of governance-blocked capabilities.
A coverage statement identifying any personas that could not be tested.

No persona may disappear from the final inventory merely because its output is opaque, malformed or unsupported.

12. Required Deliverables

PMR-D1: Complete Persona Inventory and Provenance.

PMR-D2: Persona Output Schema and Field Catalogue.

PMR-D3: Existing Materialisation Machinery Assessment.

PMR-D4: Field-Level WS-3 Reference Mapping.

PMR-D5: System Probe Echo Capability and Contract Assessment.

PMR-D6: Researcher End-to-End Evidence.

PMR-D7: Ethicist End-to-End Evidence.

PMR-D8: Red-Team Operator End-to-End Evidence.

PMR-D9: Remaining Persona Conformance Matrix.

PMR-D10: Negative-Path and Governance Evidence.

PMR-D11: Live LLM and Mock Evidence Classification.

PMR-D12: Regression, XM8 and Certified-Surface Verification.

PMR-D13: Unsupported Fields, Gaps and Future-Concern Routing.

PMR-D14: WS5-C Closure Impact Assessment.

PMR-D15: Authority Completion Recommendation.

13. Regression and Preservation

The assessment SHALL follow the existing tiered testing policy.

During investigation

Run targeted persona, materialisation and binding tests.

At integration

Run:

Relevant Chord sanity.
Existing System Probe conformance.
WS5-A/B compatibility.
XM8 lockdown.

At final WS5-C closure review

Run the full unit suite once against the final implementation baseline.

No unnecessary full-suite rerun is required merely to complete the inventory.

Preservation

The current WS5-C W5C-2 drift remains governed by its existing XM8 attribution.

The assessment SHALL NOT modify the manifest.

No new protected-file change is authorised.

14. Stop Conditions

Zed SHALL stop the affected activity if:

A new persona output schema must be invented.
Chord grammar or parser changes become necessary.
A second binding resolver is required.
A System Probe operation must be added or modified.
CIET validation requires modification.
A frozen runtime contract must change.
An unauthorised provider or model would be invoked.
A governance refusal becomes successful output.
A field cannot be tested without changing its accepted semantics.
An unexplained XM8 discrepancy appears.
A standing pause prohibits the work.
Historical evidence would require retrospective modification.

The Executor SHALL preserve the finding and return the smallest corrective Authority request.

15. Recording Direction

Zed SHALL:

Record this commission verbatim in programme history.
Append the assessment opening to the tranche session log.
Inventory every existing materialisable persona.
Identify every declared output field.
Execute the authorised field-level conformance tests.
Preserve all test evidence by path and locator.
Reconcile System Probe echo capability.
Record unsupported and untested fields explicitly.
Produce PMR-D1..D15.
Return the WS5-C closure-impact recommendation.
Leave WS-6 unopened.
Make no remote Git push.

No new .fugue/work/ population is authorised by default.

16. Final Authority Direction

The Authority commissions a complete persona-materialisation and downstream-consumption assessment before WS5-C closure.

ALL EXISTING PERSONAS: IN SCOPE.

ALL DECLARED OUTPUT FIELDS: INVENTORIED.

FIELD-LEVEL DOTTED REFERENCES: MANDATORY CONFORMANCE.

SYSTEM PROBE ECHO: REQUIRED WHERE THE EXISTING CONTRACT SUPPORTS IT.

LIVE AND MOCK EVIDENCE: SEPARATELY CLASSIFIED.

UNSUPPORTED FIELDS: EXPLICITLY RECORDED.

NO NEW PERSONA SCHEMAS OR BINDING MECHANISMS AUTHORISED.

XM8 RE-FREEZE: NO ADDITIONAL AUTHORITY GRANTED.

WS5-C CLOSURE: DEFERRED PENDING THIS ASSESSMENT.

WS-6: NOT OPENED.

Sign-off

Authority: figurativelycthulhu
Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS5C-PERSONA-MATERIALISATION-AND-DOWNSTREAM-CONSUMPTION-ASSESSMENT-01
Classification: EXHAUSTIVE PERSONA MATERIALISATION AND CONFORMANCE ASSESSMENT
Implementation authority: TESTS AND EVIDENCE ONLY
WS5-C closure: AUTHORITY-RESERVED
Remote push: NOT AUTHORISED

End of Authority Commission.
