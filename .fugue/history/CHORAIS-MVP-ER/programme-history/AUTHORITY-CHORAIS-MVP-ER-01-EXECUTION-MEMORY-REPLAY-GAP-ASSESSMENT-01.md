# AUTHORITY-CHORAIS-MVP-ER-01-EXECUTION-MEMORY-REPLAY-GAP-ASSESSMENT-01

Authority Commission
Accepted LLM Output Preservation, Execution-Memory Replay and Deterministic Downstream Reuse

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Classification: Read-only architecture, lifecycle and implementation-gap assessment
Status: DRAFT FOR AUTHORITY ISSUE
Implementation authority: NONE

Recorded verbatim in programme history on 2026-12-16 by Zed (Executor) on receipt, before any execution act.

Originating obligation: EMD-04 / EMD-06
Relevant architecture: ADR-0113 Execution Memory; ADR-0162 Runtime Resilience
Predecessor: WS-5, ACCEPTED AND CLOSED WITH CARRIED CONCERNS

1. Purpose

The Authority commissions Zed to investigate the outstanding execution-memory replay-reuse gap.

The central question is:

Once an LLM has produced a successfully validated and accepted execution result, how should Chorais preserve that result so subsequent replay can reuse it without invoking the LLM again?

The assessment SHALL establish:

Existing execution-memory capabilities.
The lifecycle of accepted persona outputs.
Current replay behaviour.
Whether replay invokes providers again.
The required accepted-output identity contract.
Durable output-storage requirements.
Governance and provenance obligations.
Failure behaviour when a recorded output is unavailable.
Compatibility with ADR-0113 and ADR-0162.
The smallest separately commissionable implementation.

No execution-memory, replay or recovery modification is authorised.

2. Architectural Principle

The Authority confirms:

Generative nondeterminism is permitted.

Once an output is successfully accepted, deterministic downstream consumption should derive from the recorded value rather than requiring the model to reproduce its answer.

The assessment SHALL distinguish:

Concept	Required interpretation
Generation	Potentially nondeterministic provider execution
Accepted output	Validated result eligible for downstream consumption
Execution Memory	Governed record of accepted execution values
Replay	Reproduction using accepted execution evidence
Restart	Resumption following process interruption
Recovery	Separately governed resilience capability

Temperature zero or a fixed random seed SHALL NOT be treated as a substitute for accepted-output preservation.

3. Existing Architecture Investigation

Zed SHALL inspect:

replay_harness.py
Existing execution-memory facilities.
PersonaExecutor output handling.
Runtime output accumulation.
WS-3 result-binding storage.
WS-4 participant and join evidence.
WS-5 structured materialisation.
Provenance and trace records.
Existing durable-memory facilities.
Current replay tests.
ADR-0113 and ADR-0162.

For every relevant mechanism, record:

Source path and locator.
Governing contract.
Current behaviour.
Accepted evidence.
Persistence characteristics.
Replay compatibility.
Identified gap.

The assessment SHALL distinguish actual execution-memory persistence from provider conversation memory.

4. Accepted Output Lifecycle

Zed SHALL trace:

Provider invocation → raw response → parsing → CIET validation → accepted persona result → execution record → downstream binding → replay.

The assessment SHALL identify the precise point at which a generated response becomes an accepted execution value.

Required distinctions
Raw provider responses are not automatically accepted.
Malformed responses are not successful execution values.
Schema-invalid responses are not eligible for successful downstream binding.
Governance-refused executions cannot produce accepted successful outputs.
Accepted structured values must preserve their types.

The existing WS-5 materialisation evidence establishes typed downstream consumption through the WS-3 reference contract.

5. Proposed Replay-Reuse Contract

The Executor SHALL investigate the following requirements.

ID	Requirement
EMR-01	Accepted output has a stable identity
EMR-02	Typed output is preserved
EMR-03	Originating invocation is attributable
EMR-04	Replay retrieves the accepted output
EMR-05	Provider reinvocation is avoided
EMR-06	Missing recorded output fails explicitly
EMR-07	Incompatible schema or execution plan is detected
EMR-08	Governance requirements remain effective
EMR-09	Provenance distinguishes replay from generation
EMR-10	Failed outputs are excluded from reuse
EMR-11	Restart and recovery remain separately governed
EMR-12	Existing replay tests remain compatible

Each requirement SHALL be classified:

SATISFIED.
PARTIALLY SATISFIED.
ABSENT.
GOVERNANCE-BLOCKED.

No proposed requirement may be represented as implemented without supporting evidence.

6. Replay Identity and Compatibility

The assessment SHALL determine whether an accepted output requires association with:

Execution identifier.
Work-unit or stage identifier.
Authored persona identity and version.
Provider and model identity.
Input identity or digest.
Accepted schema identity.
Execution-plan identity.
Governance decision.
Output digest.
Acceptance status.

These are proposed identity dimensions, not an authorised new record schema.

Zed SHALL determine which already exist and which require additional authority.

7. Replay Failure Semantics

The assessment SHALL specify the expected treatment of:

Missing accepted output.
Corrupted execution record.
Output-digest mismatch.
Schema incompatibility.
Changed persona version.
Changed execution plan.
Governance incompatibility.
Previously failed provider invocation.
Partial execution evidence.
Duplicate or conflicting records.

Mandatory principle

Replay SHALL NOT silently regenerate a missing accepted output and present it as the original execution.

Any proposed regeneration mode must be explicitly distinguished from replay.

8. ADR-0113 and ADR-0162 Boundaries

Zed SHALL determine whether the proposed replay-reuse mechanism belongs to:

Existing Execution Memory.
Existing replay governance.
A separately commissioned execution-recording capability.
The Runtime Resilience successor programme.

Binding restrictions

The assessment SHALL NOT:

Implement checkpointing.
Implement recovery.
Modify ADR-0162.
Reopen WS-5.
Introduce a new memory backend.
Modify frozen execution-memory contracts.
Change existing replay behaviour.

Replay reuse and crash recovery SHALL remain separately classified.

9. Implementation Options

Zed SHALL compare at least:

Option A: Extend an existing execution-memory record.

Option B: Introduce accepted-output journalling through an existing governed record mechanism.

Option C: Extend the existing replay harness to consume previously recorded values.

Option D: Defer implementation to an established successor.

For each option, provide:

Existing governance compatibility.
Required implementation surfaces.
Frozen API implications.
Preservation requirements.
Provenance integrity.
Failure semantics.
Regression impact.
Implementation complexity.
Authority dependencies.

No option is preselected.

10. Required Deliverables

EMR-D1: Execution Memory and Replay Architecture Inventory.

EMR-D2: Accepted Persona Output Lifecycle.

EMR-D3: Output and Invocation Identity Assessment.

EMR-D4: Replay Lookup and Reuse Contract.

EMR-D5: Failure, Governance and Provenance Assessment.

EMR-D6: ADR-0113 / ADR-0162 Compatibility Matrix.

EMR-D7: Existing Test and Conformance Gap Matrix.

EMR-D8: Implementation Options Comparison.

EMR-D9: Future-Concern Ownership and Destination Assessment.

EMR-D10: Authority Decision Briefing.

EMR-D11: Proposed Implementation Acceptance Matrix.

EMR-D12: Completion Recommendation and Draft Successor Commission.

11. Acceptance Gates
Gate	Requirement
EMR-G01	Current replay behaviour verified
EMR-G02	Execution-memory ownership established
EMR-G03	Accepted-output lifecycle traced
EMR-G04	Stable output identity assessed
EMR-G05	Provider reinvocation behaviour established
EMR-G06	Replay failure semantics specified
EMR-G07	Governance and provenance preserved
EMR-G08	ADR-0162 boundary protected
EMR-G09	Existing tests inventoried
EMR-G10	Implementation options compared
EMR-G11	Future owner and destination recommended
EMR-G12	Decision-ready implementation proposal returned

12. Stop Conditions

Zed SHALL stop if:

An assessment requires runtime modification.
A frozen contract must be changed.
An accepted historical record would require rewriting.
Replay and recovery ownership cannot be distinguished.
A new record class becomes necessary.
An existing standing pause prohibits the work.
The assessment requires unauthorised provider invocation.
A concern must be reassigned without Authority approval.

Return the smallest required Authority decision.

13. Recording Direction

Zed SHALL:

Record this commission verbatim in programme history.
Record the assessment as a tranche work unit.
Use the existing FM-M8 session-log mechanism.
Produce EMR-D1..D12.
Cite findings by exact path and locator.
Preserve existing WS-5 closure records.
Record proposed successor ownership.
Make no runtime or XM8 modification.
Return the package for Authority review.
Leave WS-6 unopened.
Make no remote Git push.

14. Final Authority Direction

EXECUTION-MEMORY REPLAY GAP: ASSESSMENT COMMISSIONED.

ACCEPTED OUTPUT REUSE: REQUIRED DESIGN OBJECTIVE.

GENERATION NONDETERMINISM: PERMITTED.

SILENT PROVIDER REGENERATION DURING REPLAY: NOT ACCEPTABLE AS A FUTURE CONTRACT.

ADR-0162 RECOVERY: SEPARATELY GOVERNED.

IMPLEMENTATION: NOT AUTHORISED.

WS-5: REMAINS CLOSED.

WS-6: NOT OPENED.

Authority: figurativelycthulhu
Commission: AUTHORITY-CHORAIS-MVP-ER-01-EXECUTION-MEMORY-REPLAY-GAP-ASSESSMENT-01
Classification: READ-ONLY ARCHITECTURAL ASSESSMENT

End of Authority Commission.
