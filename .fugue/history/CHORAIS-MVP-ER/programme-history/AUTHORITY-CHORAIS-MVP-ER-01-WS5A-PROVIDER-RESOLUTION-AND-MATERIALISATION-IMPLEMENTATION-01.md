# AUTHORITY-CHORAIS-MVP-ER-01-WS5A-PROVIDER-RESOLUTION-AND-MATERIALISATION-IMPLEMENTATION-01

Authority Supplementary Implementation Commission
Governed Provider Injection, Cognition Response Materialisation and Structured Persona Results

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: CHORAIS-MVP-ER-01-WS-5
Phase: WS5-A
Classification: Bounded supplementary implementation and acceptance commission
Status: DRAFT FOR AUTHORITY ISSUE

Parent commission: AUTHORITY-CHORAIS-MVP-ER-01-WS5-A-PERSONA-EXECUTION-REALISATION-01

Binding instruments:

WS5-A2-P-PROVIDER-AND-MATERIALISATION-01
AUTHORITY-CHORAIS-MVP-ER-01-WS5A-CERTIFIED-SURFACE-AND-DREQ1-DISPOSITION-01
AUTHORITY-CHORAIS-MVP-ER-01-WS5-SCOPE-AND-PHASE-BOUNDARY-01

Additional authority: Limited to implementation within previously authorised surfaces and contracts.

1. Purpose

The Authority commissions Zed to complete the WS5-A provider-resolution and persona-response-materialisation requirements.

The implementation SHALL establish:

Provider injection independent of a specific provider implementation.
Governed provider resolution and default selection.
Preservation of authored persona and cognition configuration.
Accurate provider identity and provenance.
Predictable structured cognition responses.
Persona-specific content validation.
Compatibility with existing runtime result structures.
Reuse of WS-3 binding and output contracts.
Explicit failure semantics.
Repeatable end-to-end conformance evidence.

No new provider framework, cognition engine or result-binding mechanism is authorised.

2. Opening Gate: Existing Machinery and Contract Reconciliation

Before modifying code, Zed SHALL inspect the current implementation and tests for:

PersonaExecutor
Cognition engine and delegation interfaces
Provider resolution and injection
Provider defaults
Existing mock providers
Response parsing and validation
IOValidator
Persona result materialisation
Runtime result and output contracts
Provenance and replay

The Executor SHALL identify the exact boundary between existing functionality and missing integration.

Required findings
ID	Requirement
PR-G01	Existing provider injection contract identified
PR-G02	Existing default-resolution behaviour identified
PR-G03	Existing provider tests inventoried
PR-G04	Existing cognition response types inventoried
PR-G05	Existing materialisation machinery identified
PR-G06	IOValidator ownership and integration boundary verified
PR-G07	Existing schema-validation contracts identified
PR-G08	Permitted implementation surfaces confirmed

Gate PR-G0 must PASS before behavioural modification.

3. Provider Resolution Contract
3.1 Binding architectural principle

The Authority determines:

The cognition engine SHALL receive an explicitly resolved provider through an accepted execution interface. It SHALL NOT select a specific provider merely because its implementation contains a hard-coded provider name.

A provider may originate from:

An accepted authored binding.
An authorised execution-context override.
An accepted persona configuration.
An accepted system default.

The precise precedence SHALL follow existing ratified provider contracts.

The Executor SHALL not invent a competing precedence mechanism.

3.2 Provider identity

The resolved provider SHALL be:

Identifiable.
Authorised.
Available.
Compatible with the requested cognition operation.
Attributable in execution evidence.

A literal "default" string SHALL NOT itself constitute proof of provider resolution.

If "default" is an accepted alias, the actual selected provider must be resolved and recorded.

3.3 Missing provider

Where no eligible provider exists, execution SHALL fail explicitly.

No silent fallback to another provider is authorised.

4. Provider Resolution Acceptance Tests
ID	Test	Required result
PR-01	Explicit provider injection	Engine receives selected provider
PR-02	Provider independence	Engine works with two compatible injected mock providers
PR-03	Accepted default resolution	Configured default resolves to actual provider
PR-04	Literal "default" alias	Alias resolved or explicitly rejected
PR-05	Missing default	Explicit failure
PR-06	Unknown provider	Explicit failure
PR-07	Unavailable provider	Explicit attributable failure
PR-08	Unauthorised provider	Refusal before execution
PR-09	Provider precedence	Existing precedence preserved
PR-10	Provider identity	Actual provider recorded in provenance
PR-11	Provider failure	No silent substitution
PR-12	Mock provider	Deterministic conformance
PR-13	Real transport	Default OFF preserved
PR-14	Authored configuration	Only accepted authoring fields claimed
PR-15	No second resolver	Architecture verified
PR-16	Existing provider tests	Regression green
Gate PR-G1

All PR-01..PR-16 SHALL be assessed individually.

Any blocked requirement must identify the exact missing contract and Authority decision needed.

A blocked authoring capability cannot be reported as PASS.

5. Provider Authorability

The Authority confirms that runtime configuration and Chord authorability are distinct.

Zed SHALL:

Inventory accepted persona-cognition syntax.
Identify provider-related values expressible through that syntax.
Trace supported values through IR and runtime context.
Distinguish execution-context injection from authored configuration.
Reject unsupported authoring claims.
Preserve the existing language-evolution boundary.
Existing residuals

The Executor SHALL individually assess:

RC-WS5A-P-1..4

These include the reported provider/model authorability, IOValidator integration and literal-default concerns.

Their exact authoritative descriptions SHALL be preserved.

No concern may be closed or reassigned through this commission.

6. Persona Response Materialisation
6.1 Architectural principle

The Authority determines:

Persona response materialisation SHALL provide a consistent result boundary while allowing different personas to return different domain-specific content.

The implementation SHALL distinguish:

Raw provider response.
Parsed response.
Validated response.
Persona-specific content.
Canonical runtime result.
Published WS-3 composition output.

These distinctions SHALL be represented using existing accepted contracts wherever possible.

6.2 Common response envelope

Zed SHALL investigate whether the existing runtime result structure already provides:

Persona identity.
Execution status.
Content.
Schema identity or reference.
Validation outcome.
Provider attribution.
Provenance.
Failure information.

The Authority prefers reuse of the existing result structure.

No new frozen result envelope is authorised.

6.3 Persona-specific content

Different personas MAY have different accepted content schemas.

For example:

A researcher may produce findings and references.
A reviewer may produce assessments and recommendations.
A planner may produce tasks and dependencies.

These examples are conceptual and do not establish new mandatory fields.

A common result boundary SHALL NOT force every persona to return identical domain-specific content.

7. Materialisation Acceptance Tests
ID	Test	Required result
PM-01	Existing result contract	Reused or gap identified
PM-02	Valid JSON response	Parsed successfully
PM-03	Invalid JSON	Explicit parsing failure
PM-04	Missing required field	Explicit validation failure
PM-05	Incorrect field type	Explicit validation failure
PM-06	Optional field absent	Accepted contract followed
PM-07	Persona-specific fields	Preserved without loss
PM-08	Different persona schemas	Independently supported
PM-09	Common metadata	Consistent
PM-10	Authored persona identity	Preserved
PM-11	Provider attribution	Preserved
PM-12	Schema identity/version	Preserved where supplied
PM-13	Governance refusal	Cannot materialise as success
PM-14	Provider failure	Cannot materialise as success
PM-15	WS-3 binding	Structured result consumable
PM-16	CLI JSON output	Types preserved
PM-17	Replay	Validation decision reproducible
PM-18	No schema supplied	Accepted fallback demonstrated
PM-19	No competing materialiser	Architecture verified
PM-20	Existing persona tests	Regression green
Gate PM-G1

The Executor SHALL demonstrate a coherent structured-response contract.

Where schema validation requires new Chord syntax, frozen-result changes or modifications to a separately governed CIET surface, the affected implementation SHALL stop.

8. IOValidator Governance Boundary

The Authority recognises the reported finding that IOValidator integration within cognition/ may belong to the CIET domain.

Zed SHALL determine:

Whether an existing validator is already available.
Whether its invocation is permitted within WS5-A.
Whether the validator can be used without changing its contract.
Whether the cognition boundary already performs equivalent validation.
Whether a separate CIET Authority act is required.
Mandatory restriction

WS5-A SHALL NOT implement a second validator merely to avoid a governance dependency.

If validation requires a CIET-owned modification, Zed SHALL return the exact dependency and proposed Authority decision.

Existing validation behaviour must remain intact.

9. End-to-End Acceptance Tests

The following tests SHALL use deterministic providers.

ID	Scenario	Required evidence
E2E-P1	Explicit provider injection	Correct provider actually invoked
E2E-P2	Configured default provider	Actual resolved identity recorded
E2E-P3	Valid structured response	Parsed and validated result
E2E-P4	Two persona schemas	Different content schemas supported
E2E-P5	Invalid JSON	Explicit failure
E2E-P6	Schema mismatch	Explicit failure
E2E-P7	Governance refusal	No provider invocation
E2E-P8	WS-3 output binding	Structured result consumed downstream
E2E-P9	CLI JSON presentation	Valid typed output
E2E-P10	Provenance and replay	Attributable and reproducible

At least E2E-P1, P3, P7, P8 and P9 SHALL exercise actual Chord execution through the canonical CLI.

Component-only tests are insufficient.

10. Relationship to Existing WS5-A Gates

This supplementary commission extends, but does not replace:

WS5-A1..A11.
PA-01..PA-22.
T1..T13.
CS5-01..CS5-12.
PA-P01..PA-P16.
PM-01..PM-20.

Where identifiers overlap, the Executor SHALL use the complete identifier with its governing instrument to avoid ambiguity.

The final acceptance report SHALL contain a consolidated matrix showing:

Requirement.
Governing instrument.
Evidence locator.
Result.
Qualification.
Residual concern.

No previously accepted gate may be weakened.

11. Implementation Sequence

Zed SHALL execute:

Phase P0: Baseline and audit
Inspect existing provider and materialisation machinery.
Confirm permitted surfaces.
Verify protected-file digests.
Reconcile the four new residuals.
Phase P1: Provider resolution
Implement only missing authorised provider-injection wiring.
Preserve existing precedence and admission.
Test default and explicit resolution.
Phase P2: Response materialisation
Reuse existing parsing and validation.
Establish consistent response semantics.
Support persona-specific content where already authorised.
Phase P3: End-to-end conformance
Execute canonical Chord fixtures.
Verify provider attribution.
Verify structured results and refusal.
Phase P4: Regression and preservation
Run persona and cognition tests.
Run WS-3 output tests.
Run relevant governance and replay tests.
Reconcile XM8 drift.
Prepare the separate re-freeze request.
Phase P5: Authority return
Produce the completed acceptance matrix.
Individually disposition the four residuals.
Return any reserved architectural decisions.
12. XM8 and Regression

The accepted WS-3 manifest remains the baseline.

Zed SHALL:

Record pre-change digests.
Identify all pinned surfaces.
Maintain an attributable interim drift ledger.
Run lockdown checks.
Stop on unexplained drift.
Preserve the grammar and parser chain.
Run existing persona and cognition tests.
Run full regression against a verified current baseline.
Prepare a separate re-freeze request.

No manifest modification is authorised.

The existing pre-WS5-A assessment reported passing PersonaExecutor tests but incomplete canonical dispatch. That distinction must remain visible until end-to-end conformance is demonstrated.

13. Documentation and Future Concerns

Zed SHALL:

Preserve R-17 as OPEN.
Preserve C-7b for WS5-B.
Preserve C-8a/C-8b qualifications.
Preserve the D-REQ-1 closure.
Preserve DOC-WT-006 and DOC-TUT-009 as EVIDENCE-PENDING until acceptance.
Preserve CIET ownership where applicable.
Preserve unrelated FCQR destinations.
Record RC-WS5A-P-1..4 individually.

No concern is closed, merged or reassigned by this commission.

14. Required Deliverables
ID	Deliverable
PRM-D1	Opening Baseline and Permitted-Surface Assessment
PRM-D2	Cognition Engine and Provider Machinery Audit
PRM-D3	Provider Injection and Resolution Implementation
PRM-D4	Provider Authorability and Precedence Matrix
PRM-D5	Existing Materialisation and IOValidator Assessment
PRM-D6	Common Persona Result Contract
PRM-D7	Persona-Specific Schema Conformance
PRM-D8	PR-01..PR-16 Acceptance Results
PRM-D9	PM-01..PM-20 Acceptance Results
PRM-D10	E2E-P1..P10 Execution Evidence
PRM-D11	Regression, XM8 and Preservation Report
PRM-D12	RC-WS5A-P-1..4 Disposition Matrix
PRM-D13	Consolidated WS5-A Gate Reconciliation
PRM-D14	Authority Completion Recommendation
15. Stop Conditions

The Executor SHALL stop the affected work if:

A frozen contract must change.
New Chord syntax is required.
A certified surface outside the existing exception requires modification.
A second provider resolver is necessary.
A second response validator or materialiser would be introduced.
CIET-owned functionality requires unauthorised modification.
A default provider cannot be resolved safely.
A governance refusal becomes successful output.
Structured output loses types.
WS-3 binding semantics change.
An unexplained XM8 discrepancy appears.
A standing pause prohibits implementation.
Cluster cognition or WS5-B functionality becomes necessary.

The Executor SHALL return the smallest corrective Authority request.

16. Completion Classification

Zed SHALL recommend:

PASS
PASS WITH RESIDUAL CONCERNS
RETURN FOR CORRECTION
BLOCKED

The report SHALL distinguish:

Provider injection completeness.
Provider authorability.
Default resolution.
Cognition execution.
Structured response materialisation.
Persona-specific schema support.
Governance and refusal.
WS-3 binding and CLI output.
Regression and preservation.
Residual concerns and successor ownership.

A feature may be classified as component-realised without being represented as Chord-authorable or end-user-realised.

17. Recording Direction

Zed SHALL:

Record this commission verbatim in programme history.
Append its issue and execution milestones to the tranche session log.
Use existing FM-M8 evidence locations.
Cite evidence by path and stable locator.
Preserve current active-tranche state.
Avoid a new .fugue/work/ population.
Record all residual concerns.
Return PRM-D1..D14 for Authority acceptance.
Make no remote push.
18. Final Authority Direction

The Authority commissions bounded WS5-A provider-resolution and persona-materialisation implementation.

PROVIDER INJECTION: REQUIRED.

PROVIDER DEFAULTS: GOVERNED AND ATTRIBUTABLE.

HARDCODED PROVIDER SELECTION: PROHIBITED.

PERSONA-SPECIFIC RESPONSE CONTENT: SUPPORTED WITHIN ACCEPTED CONTRACTS.

COMMON RESULT SEMANTICS: REQUIRED.

WS-3 BINDING: REUSED.

NEW LANGUAGE, FROZEN RESULT SHAPES AND CIET MODIFICATIONS: NOT AUTHORISED.

XM8 RE-FREEZE: SEPARATE AUTHORITY.

WS5-B: NOT OPENED.

WS-6: NOT OPENED.

Sign-off

Authority: figurativelycthulhu
Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS5A-PROVIDER-RESOLUTION-AND-MATERIALISATION-IMPLEMENTATION-01
Classification: BOUNDED SUPPLEMENTARY IMPLEMENTATION
Implementation: AUTHORISED WITHIN EXISTING SURFACES
Provider and materialisation acceptance: MANDATORY
Remote push: NOT AUTHORISED

End of Authority Commission.
