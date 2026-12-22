# AUTHORITY COMMISSION — WS-2 W2-M3: STRATEGY AND WEIGHT METADATA REALISATION — ISSUED 01

**Instrument:** `AUTHORITY-CHORAIS-MVP-ER-01-WS2-M3-STRATEGY-AND-WEIGHT-METADATA-IMPLEMENTATION-COMMISSION-01`
**Programme:** `CHORAIS-MVP-ER-01` · **Workstream:** `WS-2, Cognitive Orchestration Realisation`
**Authority:** `figurativelycthulhu` · **Executor:** Zed (FM-M7 Fugue-Fast)
**Status:** ISSUED · **Disposition:** AUTHORISE W2-M3 IMPLEMENTATION ONLY / EXECUTE WITHOUT FURTHER ROUTINE AUTHORITY GATE / STOP AT MILESTONE RETURN
**Recorded verbatim by Zed:** 2026-12-22

---

The W2-M2 acceptance establishes the implementation baseline for W2-M3. The following is an issued, operative Authority commission, not a draft for later approval. Zed may record it and proceed directly into W2-M3 implementation, subject only to the entry checks and STOP conditions stated within it.

## 1. Authority determination and implementation release

The Authority hereby ISSUES AND RELEASES W2-M3 for bounded implementation.

This instrument is the operative implementation authority. It is not a proposal, draft, or request for a subsequent release decision.

Zed is authorised to:

- Record this commission verbatim under its official instrument identity.
- Verify the W2-M2 acceptance and current implementation baseline.
- Open W2-M3 execution through the governing Fugue recording procedure.
- Perform W2-M3.0 through W2-M3.3.
- Implement the authorised product changes.
- Execute the required acceptance and regression tests.
- Record the implementation and evidence in local commits.
- Return the milestone evidence for Authority acceptance.

No further Authority decision is required between successful entry verification and W2-M3 implementation.

The material-conflict STOP conditions in §9 remain binding.

### 1.1 Accepted predecessor

The governing predecessor is:

`AUTHORITY-CHORAIS-MVP-ER-01-WS2-M2-BOUNDED-MANAGED-FANOUT-IMPLEMENTATION-COMMISSION-01`

Relevant commits:

| Record | Commit |
|---|---|
| W2-M2 issuance | fae9bdb0 |
| W2-M2 implementation | e9df591b |
| W2-M2 evidence | dc93d325 |

W2-M2 was accepted GREEN with recorded qualifications.

Its regression evidence remains:

- 1,326 passed.
- 76 subtests passed.
- Three standing attributed failures.
- Zero new failures.
- Zero unexplained drift.

These are predecessor results, not W2-M3 acceptance evidence.

### 1.2 Binding qualifications

W2-M2-Q1 through Q4 remain carried.

In particular:

- The three standing regression failures are not waived.
- The managed path remains deadline-free unless separately authorised.
- Full-unit regression reconciliation remains required before WS-2 closure.
- Concurrent-abort attribution remains an explicitly recorded concern.

No qualification is silently discharged by this commission.

## 2. Governing purpose

W2-M3 shall establish reliable strategy and weight metadata preservation, propagation, validation and attribution across the managed cognitive-orchestration path.

W2-M1 established declared cognition preservation and real cluster execution.

W2-M2 established bounded concurrent execution through the existing WS-4 ParallelCoordinator.

W2-M3 shall now ensure that the managed path correctly understands and carries the strategy and weight declarations already supported by accepted contracts.

The milestone shall not create a new arbitration system.

**Governing distinction**

Metadata realisation is authorised. New decision semantics are not.

A declared strategy or weight must not silently become executable voting, ranking, consensus or override authority merely because its metadata is now available.

Existing WS6-C/D agreements and decision contracts remain authoritative wherever applicable.

## 3. Authorised implementation scope

### M3-A: Existing contract and declaration mapping

Zed shall inspect the current accepted implementation and identify:

- Existing strategy declarations and their IR representation.
- Existing weight declarations and their IR representation.
- Existing cluster-level and member-level metadata ownership.
- Existing Registry, PersonaIR, ClusterIR and managed execution carriage.
- Existing WS6-C/D agreement and decision semantics.
- Existing first_non_empty arbitration behaviour.
- Existing provenance, journal and replay contracts.

The implementation must use the existing authorised declaration and IR sources.

Do not invent strategy values, weights, defaults, or implied authority.

Where metadata is absent, preserve the accepted absence or existing default behaviour.

### M3-B: Strategy metadata preservation

Implement the smallest necessary changes to preserve declared strategy metadata across relevant managed-path reconstruction and execution boundaries.

Required properties:

- Source-grounded values.
- Stable declared identity.
- Version and provenance preservation.
- Existing collision and precedence rules.
- Deterministic projection.
- No silent strategy substitution.
- No change to existing arbitration merely because a strategy is declared.

Where the existing runtime already supports a particular strategy contract, preserve its accepted meaning.

Where a declaration is unsupported by the managed execution path, produce an explicit typed disposition rather than silently interpreting it as a different strategy.

### M3-C: Weight metadata preservation

Preserve declared member weights where those weights already exist in accepted declarations or IR.

Requirements:

- Maintain the declared member-to-weight association.
- Preserve exact supported numeric representation.
- Prevent accidental reassignment caused by concurrency or completion order.
- Preserve member identity and provenance.
- Do not silently normalise or redistribute weights.
- Do not fabricate equal weights where none were declared.
- Do not use weights to change arbitration unless an existing accepted contract explicitly requires that behaviour.

Malformed, unsupported or ambiguous weight declarations must follow existing validation and typed-error conventions.

No new weight syntax or numeric type is authorised.

### M3-D: Managed-path propagation

Trace metadata through the existing managed execution path, including relevant:

- Registry resolution.
- Persona and cluster IR reconstruction.
- Assembly execution.
- Scena dispatch.
- Cluster member allocation.
- Parallel participant construction.
- Post-join result projection.
- Arbitration and attribution.

Modify only the paths demonstrated to lose, misassociate or misinterpret metadata.

Do not duplicate metadata that is already correctly preserved.

### M3-E: Deterministic attribution

Strategy and weight metadata must remain attributable to the declaration and member from which they originated.

Acceptance evidence must demonstrate that:

- Member metadata is not swapped.
- Completion order cannot change metadata ownership.
- Post-join ordering remains deterministic.
- Strategy metadata does not override governance.
- Weight metadata does not create implicit voting authority.
- Existing result and error attribution remain intact.

### M3-F: Existing arbitration compatibility

The current managed-path first_non_empty arbitration contract remains binding.

W2-M3 shall not introduce:

- Weighted voting.
- Majority voting.
- New consensus.
- New tie-breaking rules.
- First-completed-wins selection.
- Strategy-dependent arbitration not already accepted.
- New Arbiter or Chairman authority.
- Implicit conversion between arbitration and consensus.

Any requirement for these behaviours must be recorded as a separate successor concern.

## 4. Implementation sequence

Zed may execute all four substages under this issued commission.

Routine substage completion does not require additional Authority approval.

### W2-M3.0: Entry and design

Objective: Establish the exact metadata contract and smallest implementation footprint.

Actions:

- Verify W2-M2 acceptance.
- Establish current HEAD and repository state.
- Inspect existing strategy and weight declarations.
- Trace metadata ownership and loss points.
- Confirm existing validation and precedence rules.
- Establish protected-surface membership.
- Identify required test populations.
- Record the entry and impact ledger.

Checkpoint: Proceed if the implementation is demonstrably within §3.

A material conflict with accepted semantics requires STOP.

### W2-M3.1: Metadata implementation

Objective: Implement bounded strategy and weight carriage.

Actions:

- Preserve declared strategy metadata.
- Preserve declared member weights.
- Maintain existing precedence and provenance.
- Preserve deterministic member association.
- Add explicit handling for unsupported declarations.
- Add focused unit tests.

Checkpoint: Verify that metadata propagation does not alter arbitration or introduce new execution authority.

### W2-M3.2: Integration and negative testing

Objective: Prove real managed-path behaviour.

Required coverage:

- Declared strategy propagation.
- Declared member weights.
- Mixed declared and absent metadata.
- Completion-order inversion.
- Deterministic post-join association.
- Unsupported strategy declarations.
- Invalid or ambiguous weight declarations.
- Governance refusal.
- Existing arbitration compatibility.
- Real Scena-to-cluster execution.

The flagship integration test must use the actual managed execution chain.

A fake ClusterExecutor cannot substitute for the real route.

### W2-M3.3: Regression and preservation

Objective: Establish milestone acceptance evidence.

Execute targeted populations covering:

- New W2-M3 tests.
- W2-M1 cognition preservation.
- W2-M2 bounded fan-out.
- WS-4 coordinator compatibility.
- WS6-C/D arbitration and agreement.
- WS-7 canonical errors, provenance and replay.
- Registry, assembly and Scena consumers.
- x140/x141 frozen API surfaces.
- Relevant WS3 and WS5 consumers.
- Protected-surface checks.

Record exact pass, failure, skip and subtest totals.

The full-unit sweep may be deferred only with an evidence-based justification consistent with the governing regression policy.

A cumulative full-unit reconciliation remains mandatory before WS-2 closure.

## 5. Explicit Acceptance Criteria: AC-01 through AC-14

All fourteen criteria are mandatory.

| Gate | Acceptance criterion | Required evidence |
|---|---|---|
| AC-01 | Existing strategy and weight contracts correctly identified | Source-grounded ownership and contract map |
| AC-02 | Declared strategy metadata preserved | Golden tests across relevant managed-path boundaries |
| AC-03 | Declared member weights preserved without fabrication | Member-to-weight mapping and absence tests |
| AC-04 | Identity, version and provenance preserved | Registry, assembly and Scena trace evidence |
| AC-05 | Deterministic metadata association under concurrency | Completion-order inversion and repeated-run tests |
| AC-06 | Existing arbitration semantics unchanged | first_non_empty compatibility and negative tests |
| AC-07 | Unsupported or malformed metadata handled explicitly | Canonical typed-error tests and fail-closed evidence |
| AC-08 | Governance and WS6-C/D contracts preserved | Regression and precedence tests |
| AC-09 | WS-7 error identity, attribution, journal and replay preserved | Relevant WS-7 regression and zero-call replay evidence |
| AC-10 | Real managed-path integration demonstrated | Actual Scena → Cluster → Persona → Registry → provider execution |
| AC-11 | No unauthorised runtime, grammar or protected-surface expansion | Exact product diff and protected-surface ledger |
| AC-12 | Regression evidence complete and attributable | Exact totals, baseline comparison and full-sweep decision |
| AC-13 | Repository and Fugue recording integrity preserved | Commits, changed paths, scratch status and no-push evidence |
| AC-14 | Milestone return complete with explicit STOP | GREEN/AMBER/RED report, qualifications and successor recommendations |

### 5.1 Gate-specific conditions

**AC-01: Contract correctness**

The evidence must distinguish:

- Declared strategy.
- Declared member weight.
- Runtime arbitration.
- Governed agreement.
- Consensus.
- Attribution metadata.

These concepts must not be conflated.

**AC-02 and AC-03: Preservation**

Tests must prove metadata survives actual reconstruction and execution.

Passing a value directly to a test helper is insufficient evidence of end-to-end preservation.

**AC-05: Determinism**

The same declarations must produce the same stable metadata association regardless of participant completion order.

Operational timing metadata may vary.

**AC-06: Arbitration**

A declared weight must not change the selected result under the existing first_non_empty contract.

A declared but unsupported strategy must not silently select a different arbitration policy.

**AC-07: Negative behaviour**

Unsupported declarations must be rejected or explicitly dispositioned using existing canonical facilities.

Do not weaken validation to make fixtures pass.

**AC-09: Replay**

No new external provider calls may occur during accepted zero-call recorded replay.

If a new metadata projection affects replay-visible records, demonstrate compatibility rather than assuming it.

**AC-11: Protected surfaces**

If a necessary implementation change touches a protected surface without existing authorisation, STOP before making that change.

**AC-12: Regression**

The three standing attributed failures remain visible.

No test may be silently skipped, weakened or repinned to obtain GREEN.

**AC-14: Acceptance**

GREEN requires all fourteen gates to pass with evidence and no unexplained regression or unauthorised change.

AMBER or RED requires an explicit explanation and Authority review.

## 6. Required test matrix

The following is the minimum W2-M3 test matrix. Zed may add cases where the actual contract mapping justifies them.

| ID | Type | Test requirement | Gates |
|---|---|---|---|
| G01 | Golden | Declared cluster strategy survives reconstruction | AC-02, AC-04 |
| G02 | Golden | Declared member weights retain member association | AC-03, AC-04 |
| G03 | Golden | Mixed weighted and unweighted members preserve declared absence | AC-03 |
| G04 | Golden | Strategy metadata survives Scena dispatch | AC-02, AC-10 |
| G05 | Golden | Versioned Registry declarations retain metadata provenance | AC-04 |
| G06 | Golden | Existing first_non_empty result unchanged by weights | AC-06 |
| D01 | Dark | Unsupported strategy fails explicitly | AC-07 |
| D02 | Dark | Invalid weight representation fails according to accepted contract | AC-07 |
| D03 | Dark | Missing declaration does not fabricate strategy or weight | AC-03, AC-07 |
| D04 | Dark | Ambiguous Registry target does not silently select metadata | AC-04, AC-07 |
| D05 | Dark | Governance refusal cannot be overridden by strategy | AC-08 |
| D06 | Dark | No implicit weighted voting or consensus | AC-06, AC-08 |
| C01 | Concurrency | Completion-order inversion preserves member-weight association | AC-05 |
| C02 | Concurrency | Repeated runs produce identical stable metadata projection | AC-05 |
| C03 | Concurrency | Worker isolation preserves metadata ownership | AC-05 |
| C04 | Concurrency | Existing bounded fan-out remains effective | AC-08, AC-11 |
| I01 | Integration | Real Scena → Cluster → Persona → Registry → provider metadata carriage | AC-02, AC-03, AC-10 |
| I02 | Integration | Existing arbitration unchanged under declared weights | AC-06, AC-10 |
| I03 | Integration | Typed failure and attribution through real managed route | AC-07, AC-09 |
| I04 | Integration | Recorded replay remains zero-call | AC-09 |
| R01 | Regression | W2-M1 cognition and declaration preservation | AC-04, AC-12 |
| R02 | Regression | W2-M2 concurrency and deterministic projection | AC-05, AC-12 |
| R03 | Regression | WS6-C/D and WS-7 contracts | AC-08, AC-09 |
| R04 | Regression | x140/x141 and protected-surface preservation | AC-11 |
| R05 | Regression | Registry, assembly, Scena and WS5 consumers | AC-10, AC-12 |
| R06 | Regression | Full-unit sweep execution or justified deferral | AC-12 |
| P01 | Preservation | Exact diff, commits, scratch and no remote push | AC-13 |
| P02 | Preservation | Milestone return and successor STOP | AC-14 |

**Minimum matrix: 28 cases.**

Every case must receive a recorded PASS, FAIL or justified alternative disposition.

Substitution is permissible only when equivalent existing evidence directly establishes the requirement.

## 7. Deliverables

Zed shall return the following seven deliverables.

| Deliverable | Required content |
|---|---|
| W2-M3-D1 | Entry baseline, contract map and implementation impact ledger |
| W2-M3-D2 | Implementation diff and strategy/weight carriage trace |
| W2-M3-D3 | Golden, dark, concurrency and integration evidence |
| W2-M3-D4 | Arbitration, governance, provenance and replay compatibility |
| W2-M3-D5 | Regression and protected-surface preservation ledger |
| W2-M3-D6 | AC-01..AC-14 acceptance report, qualifications and W2-M4 recommendation |
| W2-M3-D7 | Fugue recording evidence, commits, changed paths, scratch and no-push status |

All deliverables shall be recorded under the existing MVP programme evidence structure.

Historical records must be preserved.

## 8. Explicit exclusions and preserved boundaries

This commission does not authorise:

- W2-M4 final integration.
- INC-5 cluster communication.
- New weighted voting or consensus algorithms.
- New arbitration strategies.
- New Arbiter or Chairman authority.
- Changes to WS6-C/D accepted decision semantics.
- New runtime schedulers, engines or evaluators.
- New Chord grammar or language primitives.
- Plugin/tool execution remediation.
- ECOS-J opening.
- RC-WS5A-TOOL-BINDING-01 remediation.
- Post-WS-3 triage execution.
- CLE implementation or activation.
- WS-2 closure.
- MVP-ER-01 closure.

### 8.1 Preserved programme state

The following remain binding:

- WS-LE: CLOSED / GREEN WITH CARRIED QUALIFICATIONS.
- CLE CHORD-LANGUAGE-EXTENSIONS: OPEN / DESIGNED / RATIFIED / NOT STARTED.
- XM8: digest 43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b, 405 members, LOCKED.
- Existing parser pins: 8602cb31, ab94d675, f1bf628f.
- Reserved-word pin: 118.
- Existing M7 pins.
- FCQR R-31/R-32 standing dispositions.
- All thirteen standing pauses, including Pause #12.
- x140/x141 frozen API contracts.

No protected-surface movement is authorised by implication.

## 9. Material-conflict STOP conditions

Zed must STOP and return to Authority if any of the following occurs:

1. W2-M2 acceptance cannot be verified.
2. Existing strategy/weight contracts materially differ from the scope assumed here.
3. The required work necessarily changes accepted arbitration or consensus semantics.
4. A protected surface must be modified without existing authority.
5. New grammar, IR schema or public API changes become unavoidable.
6. Existing canonical error or replay guarantees cannot be preserved.
7. A new unexplained regression appears.
8. The implementation requires a second engine, scheduler or evaluator.
9. Plugin/tool or CLE work becomes an unavoidable dependency.
10. A material governance or provenance conflict cannot be resolved within accepted contracts.

Ordinary implementation choices within the authorised scope do not require further Authority approval.

Where the existing implementation already satisfies a requirement, Zed shall prove it through tests and record NO CHANGE REQUIRED, rather than creating unnecessary modifications.

## 10. Recording and execution instructions

Zed shall:

- Record this ISSUED instrument verbatim under its official identity.
- Preserve prior drafts and milestone histories.
- Record the W2-M3 release as a dated supersession of the previous WS-2 milestone state.
- Verify current HEAD, accepted predecessor evidence and protected surfaces.
- Execute W2-M3.0 through W2-M3.3 without another routine Authority gate.
- Record all fourteen acceptance-gate dispositions.
- Disposition all 28 minimum test-matrix cases.
- Produce W2-M3-D1 through D7.
- Use exact per-path Git staging, never blanket `git add -A`.
- Create local commits only.
- Perform no remote push.
- Preserve pre-existing untracked scratch.
- Return the implementation and recording evidence.
- STOP at Authority review.

No W2-M4 implementation may begin automatically.

## 11. Final operative disposition

- WS-2 W2-M3: ISSUED / IMPLEMENTATION AUTHORISED.
- W2-M1: ACCEPTED.
- W2-M2: ACCEPTED / GREEN WITH RECORDED QUALIFICATIONS.
- W2-M3: RELEASED FOR EXECUTION UNDER AC-01 THROUGH AC-14.
- W2-M4: NOT RELEASED.
- WS-2: OPEN.
- CHORAIS-MVP-ER-01: OPEN.

This commission provides all routine implementation authority necessary for Zed to proceed directly into W2-M3, while preserving the established milestone acceptance and programme-control boundaries.

Signed: figurativelycthulhu
Authority: CHORAIS-MVP-ER-01 / WS-2

Issuance note: This text is the operative Authority instruction for Zed. Repository recording and implementation remain to be performed by Zed. The commission deliberately separates metadata preservation from new decision semantics, so W2-M3 can proceed without inadvertently expanding WS6-C/D or CLE.

— COMMISSION-ISSUED-01 END —
