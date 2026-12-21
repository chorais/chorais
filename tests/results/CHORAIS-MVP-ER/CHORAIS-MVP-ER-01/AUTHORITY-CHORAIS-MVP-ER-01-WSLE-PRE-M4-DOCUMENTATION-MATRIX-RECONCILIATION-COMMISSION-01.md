# AUTHORITY-CHORAIS-MVP-ER-01-WSLE-PRE-M4-DOCUMENTATION-MATRIX-RECONCILIATION-COMMISSION-01

Recorded verbatim from the Authority direction (figurativelycthulhu), Executor Zed (FM-M7 Fugue-Fast), recorded 2026-12-21.

---

The documentation matrices should be reconciled before LE-M4 begins. Since WS-LE has now delivered computed indexing, immutable define, bounded for each and persona-scoped with, there is a risk that the documentation-planning corpus no longer reflects the capabilities available through production Chord.

I recommend a bounded documentation-matrix reconciliation commission, covering all accepted work since the last verified update to the three matrices. This should update documentation requirements and coverage status, not automatically rewrite examples, walkthroughs or tutorials.

The last authoritative update to each matrix must be established by Zed from repository history. It should not be assumed to coincide with a particular workstream.

AUTHORITY-CHORAIS-MVP-ER-01-WSLE-PRE-M4-DOCUMENTATION-MATRIX-RECONCILIATION-COMMISSION-01
Examples, Walkthroughs and Tutorials: Historical Coverage, MVP-to-WS-LE Capability Reconciliation and Documentation Requirements

Authority: figurativelycthulhu
Executor: Zed (FM-M7 Fugue-Fast)
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS-LE, Language Evolution
Checkpoint: Pre-LE-M4
Classification: Documentation inventory, coverage reconciliation and additive matrix maintenance
Methodology: FM-M7 and FM-M9
Status: DRAFT FOR AUTHORITY ISSUE

Governing instruments
WS-7 Final Workstream Closure and Successor Handover.
WS-LE Workstream Opening and LE-M0 Acceptance.
LE-M1 Computed Indexing Acceptance.
LE-M2 Immutable define Acceptance.
LE-M3 Bounded Iteration and with Acceptance.
MVP-R1/R2 and RC-WS5A Production-Conformance Acceptances.
Applicable XM8, M7, FCQR and standing-pause instruments.

1. Purpose

The Authority commissions Zed to reconcile the three documentation-planning matrices against the capabilities accepted through WS-LE LE-M3.

The required matrices are:

docs/examples-matrix
docs/walkthrough-matrix
docs/tutorials-matrix

Zed SHALL resolve their exact repository filenames and paths before editing.

The assessment SHALL:

Establish the last authoritative update to each matrix.
Identify the workstream, tranche and commit responsible.
Determine the capability baseline represented by that update.
Inventory accepted work since that baseline.
Identify missing documentation coverage.
Update all three matrices.
Preserve historical coverage records.
Distinguish implemented capabilities from deferred features.
Identify production-conformance requirements.
Return a documentation implementation backlog.

This commission authorises matrix maintenance, not general documentation implementation.

2. Historical Baseline Investigation
DOC-HIST01..HIST10

Zed SHALL independently investigate each matrix.

Gate	Required determination
HIST01	Exact matrix path and filename
HIST02	Current HEAD and file digest
HIST03	Last modifying commit
HIST04	Last substantive capability update
HIST05	Responsible workstream or tranche
HIST06	Authority or documentation instrument
HIST07	Last capability baseline covered
HIST08	Existing unresolved documentation obligations
HIST09	Historical rows requiring preservation
HIST10	Missing or ambiguous provenance

Mandatory method

Use repository history and the actual matrix contents.

A recent formatting change SHALL NOT automatically count as the last substantive capability update.

Where a matrix has different dates for its last edit and last capability reconciliation, both SHALL be recorded.

No historical workstream attribution may be invented.

3. Reconciliation Window

The reconciliation SHALL cover:

The last verified substantive capability baseline of each matrix → accepted WS-LE LE-M3.

The three matrices may have different starting points.

Zed SHALL not assume they were last updated together.

Required workstream inventory

Inspect accepted work across the intervening period, including where applicable:

WS-1 semantic fidelity and conformance.
WS-2 canonical execution and lowering.
WS-3 reference binding.
WS-4 parallelism and coordination.
WS-5 provider/persona execution.
WS-6 collective execution and language development.
WS-7 governance, errors, provenance and replay.
MVP-R1 production execution and replay.
MVP-R2 anchored tool-stage examples.
RC-WS5A provider-binding remediation.
WS-LE LE-M1 computed indexing.
WS-LE LE-M2 immutable publication.
WS-LE LE-M3 bounded iteration and persona-scoped with.

This is an inventory scope, not an instruction to create new documentation for every historical workstream.

Only genuinely missing or stale requirements SHALL be added.

4. Capability-to-Documentation Classification

Every material capability SHALL be classified against the three matrices.

Required categories
COVERED: Existing documentation adequately addresses the accepted capability.
PARTIAL: Documentation exists but omits material behaviour.
MISSING: No adequate documentation requirement exists.
STALE: Existing documentation contradicts accepted behaviour.
DEFERRED: Capability is not yet implemented or authorised.
INTERNAL-ONLY: Not intended for direct end-user documentation.
GOVERNED/RESTRICTED: Documentation must explain admission or security limitations.

Required metadata

Each new or amended matrix row SHALL identify:

Capability.
Originating workstream/milestone.
Governing acceptance reference.
Intended audience.
Documentation type.
Existing document/example reference, if any.
Required coverage.
Current status.
Production interface.
Required test or evidence.
Successor owner.
Priority.

No row may claim implementation solely because a feature was proposed or assessed.

5. Examples Matrix Requirements

The examples matrix SHALL identify concise, executable examples for accepted capabilities.

Mandatory LE-M1 coverage
Literal versus computed indexing.
Non-negative integer indices.
Nested computed indexing.
Indexing in conditions.
Indexing in tool arguments.
Typed invalid-index failures.

Mandatory LE-M2 coverage
let versus define.
Execution-scoped publication.
${definitions.name} consumption.
Duplicate-publication rejection.
Forward-reference rejection.
No mutable global state.

Mandatory LE-M3 coverage

for each:

Single-item collection.
Multiple-item collection.
Empty collection.
Current-item references.
Optional ordinal binding.
Deterministic ordering.
Iteration ceiling.
Nested iteration.
Invalid collection handling.

with:

Explicit persona target.
with all.
Persona identity.
Authored invocation ordering.
Unknown persona rejection.
Supported versus unsupported stage kinds.

Production rule

Examples described as executable SHALL use the accepted production Chord pathway.

Parser-only examples must be labelled accordingly.

6. Walkthrough Matrix Requirements

Walkthroughs SHALL demonstrate complete user workflows rather than isolated syntax.

Required candidate journeys

WALK-01: Typed collection processing

Stage output → computed index → typed downstream result.

WALK-02: Immutable publication

Stage output → define → downstream ${definitions.name} consumption.

WALK-03: Bounded collection iteration

Returned collection → for each → immutable current-item binding → governed tool invocation → evidence.

WALK-04: Persona-scoped fan-out

Declared persona roster → with → deterministic invocation ordering → typed outputs.

WALK-05: Governance and failure handling

Invalid binding or unauthorised invocation → canonical error/refusal → observable production result.

WALK-06: Recorded evidence

Execution → journal evidence → supported recorded replay, with limitations identified.

These are documentation requirements, not authorisation to implement new runtime capabilities.

7. Tutorials Matrix Requirements

Tutorials SHALL support progressive learning.

Recommended progression
Level	Tutorial subject
T1	Basic Chord execution and stage outputs
T2	WS-3 references and typed values
T3	Immutable let
T4	Conditional execution
T5	Literal and computed indexing
T6	Immutable define publication
T7	Bounded for each
T8	Persona-scoped with
T9	Governance, errors and evidence
T10	Production CLI execution and replay boundaries

Zed SHALL reconcile this proposed sequence against existing tutorial coverage.

Do not duplicate tutorials that already satisfy the accepted contracts.

8. Deferred and Restricted Features

The matrices SHALL explicitly distinguish accepted capabilities from deferred work.

Not yet implemented under WS-LE
LE-M4 authored on error Model A′.
Block-scoped handlers.
try/catch/finally.
Automatic recovery/restart.
General arithmetic.
Other deferred architecture
General provider/model defaults.
Minor Chord → EffectiveIR default materialisation.
GOV profile/posture enforcement.
Model-level authorisation.
General tool-stage journalling/replay completion.
Language exclusions
Mutable variables.
Unbounded loops.

No deferred feature may be documented as production-executable.

LE-M4 requirements may be recorded as future documentation placeholders, clearly marked NOT IMPLEMENTED.

9. FM-M9 Documentation Conformance

The matrices SHALL distinguish:

Production-executable examples.
Deterministic test-only examples.
Internal architecture examples.
Governance-refusal examples.
Deferred syntax.
Historical examples.

Required evidence

For each executable documentation requirement:

Intended user.
Production interface.
Authored source.
Expected result.
Governance conditions.
Required configuration.
Test reference.
Production-conformance status.

A test fixture passing internally does not automatically establish end-user reachability.

10. Matrix Update Rules

Zed SHALL:

Preserve existing row identifiers.
Preserve historical completion evidence.
Preserve accepted source references.
Add new rows rather than overwrite historical obligations.
Correct stale descriptions additively where practical.
Mark superseded requirements explicitly.
Avoid duplicate capability rows.
Maintain each matrix's established schema.
Preserve sorting and grouping conventions.
Record the reconciliation baseline and date.

Critical restriction

The matrices are planning and coverage instruments, not implementation evidence.

A matrix update SHALL NOT be represented as completion of the underlying documentation.

11. Acceptance Gates
DOC-AC01..AC20

Gate	Required result
AC01	All three matrix files located
AC02	Current digests and HEAD recorded
AC03	Last substantive update identified for each
AC04	Last responsible workstream/tranche established
AC05	Intervening accepted work inventoried
AC06	Existing coverage assessed
AC07	Missing requirements identified
AC08	Stale requirements identified
AC09	Examples matrix reconciled
AC10	Walkthrough matrix reconciled
AC11	Tutorials matrix reconciled
AC12	LE-M1 coverage complete
AC13	LE-M2 coverage complete
AC14	LE-M3 for each coverage complete
AC15	LE-M3 with coverage complete
AC16	Deferred features correctly classified
AC17	FM-M9 production classifications preserved
AC18	Historical rows and identifiers preserved
AC19	No unauthorised documentation implementation
AC20	Documentation backlog and recommendation returned

20/20 PASS required.

A gate may PASS by demonstrating that a particular requirement is already adequately covered.

12. Required Deliverables

DOC-D01: Opening Baseline and Matrix Inventory.

DOC-D02: Historical Last-Update Attribution.

DOC-D03: Intervening Workstream/Milestone Register.

DOC-D04: Existing Documentation Coverage Assessment.

DOC-D05: Updated Examples Matrix.

DOC-D06: Updated Walkthrough Matrix.

DOC-D07: Updated Tutorials Matrix.

DOC-D08: LE-M1..M3 Coverage Register.

DOC-D09: Deferred and Restricted Feature Register.

DOC-D10: FM-M9 Documentation-Conformance Register.

DOC-D11: DOC-AC01..AC20 Acceptance Matrix.

DOC-D12: Prioritised Documentation Implementation Backlog.

13. Certified-Surface Authority

The only authorised substantive edits are to the three existing matrix files.

Zed MAY additionally create:

The reconciliation report.
Evidence inventories.
Additive governance records.
Session-log and active-tranche appends.

Prohibited changes
Chord grammar/parser.
AST/IR/runtime.
Provider transports.
Governance admission.
Existing executable examples.
Walkthrough content.
Tutorial content.
Golden fixtures.
Test assertions.
XM8 manifest.
M7 pins.
FCQR statuses.
Standing pauses.

Any requirement to modify another substantive documentation file SHALL be returned for separate Authority approval.

14. Preservation
XM8

Manifest SHA-256:

43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b

Membership: 405
Version: X.M.8
Status: LOCKED

The accepted LE-M3 drift ledger contains 31 attributed members, zero unexplained.

No re-freeze or M7 re-pin is authorised.

All thirteen standing pauses remain binding.

FCQR remains:

R-17: OPEN
R-27: OPEN
R-28: CLOSED
R-29: OPEN
R-30: OPEN

15. Stop Conditions

Zed SHALL stop if:

A matrix cannot be located.
Its history cannot be attributed sufficiently.
A matrix requires destructive restructuring.
Historical rows would need deletion.
Existing completion evidence would be overwritten.
A substantive documentation rewrite becomes necessary.
A product-source or test change becomes necessary.
An unexplained XM8 discrepancy appears.
A standing pause prohibits the proposed activity.
The assessment expands into LE-M4 implementation.

16. Recording Direction

Zed SHALL:

Record this commission verbatim.
Verify the current baseline.
Locate the three matrix files.
Establish each matrix's last substantive update.
Inventory accepted work since each baseline.
Reconcile existing coverage.
Update the three matrices.
Complete DOC-AC01..AC20.
Produce DOC-D01..D12.
Commit only authorised matrix/evidence/governance changes locally.
Append the session log and active tranche additively.
Return GREEN / AMBER / RED.
Request ACCEPT / HOLD / RETURN / STOP.
STOP before LE-M4 implementation.

17. Final Authority Determinations

D-1: Pre-LE-M4 documentation-matrix reconciliation is COMMISSIONED.

D-2: The three documentation matrices SHALL be reconciled through accepted LE-M3.

D-3: Each matrix's last substantive update SHALL be independently established.

D-4: Intervening workstreams and milestones SHALL be inventoried.

D-5: Historical rows and evidence SHALL be preserved.

D-6: LE-M1 computed indexing, LE-M2 immutable publication and LE-M3 iteration/with coverage are mandatory.

D-7: Deferred LE-M4 and DX/GOV capabilities SHALL remain correctly classified.

D-8: FM-M9 production-surface distinctions remain binding.

D-9: No executable example, walkthrough or tutorial implementation is authorised.

D-10: No product-source, test, XM8, M7, FCQR or standing-pause modification is authorised.

D-11: LE-M4 remains NOT RELEASED.

D-12: No remote push or publication authority is granted.

Authority Sign-off

Authority: figurativelycthulhu

Disposition: AUTHORISE PRE-LE-M4 EXAMPLES, WALKTHROUGHS AND TUTORIALS MATRIX RECONCILIATION THROUGH LE-M3

Documentation matrices: UPDATE AUTHORISED
Historical attribution: MANDATORY
LE-M1..M3 coverage: MANDATORY
Documentation implementation: NOT AUTHORISED
LE-M4: NOT RELEASED
XM8: LOCKED
Remote push: NOT AUTHORISED

End of Authority Instrument.

AUTHORITY-CHORAIS-MVP-ER-01-WSLE-PRE-M4-DOCUMENTATION-MATRIX-RECONCILIATION-COMMISSION-01

Drafting rationale

This commission closes a documentation-planning gap before the final language milestone.

It requires Zed to establish what the three matrices last covered, what has been implemented since, and which documentation obligations remain outstanding.

The scope is deliberately limited to matrix maintenance. It prevents a documentation audit from becoming an unplanned tutorial-writing or product-remediation exercise while ensuring that the completed MVP and WS-LE capabilities are not lost from the documentation backlog.

The recommended sequence is: reconcile the three matrices → accept the documentation baseline → commission LE-M4.
