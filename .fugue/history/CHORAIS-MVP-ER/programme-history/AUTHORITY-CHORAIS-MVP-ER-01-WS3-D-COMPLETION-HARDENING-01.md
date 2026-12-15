# AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01
Authority Commission: CLI Alignment, Integrated Execution Proof, Documentation and Recovery Architecture Assessment

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS3-D
Classification: Bounded conformance, corrective implementation and recovery-design commission
Status: DRAFT FOR ISSUE
Implementation authority: Conditional, subject to opening assessment and existing protected-surface restrictions

## Recording provenance (Executor note, 2026-12-15)

This parent commission and its three addenda (WS3-D-H1, WS3-D-H2, WS3-D-H3) were issued to
the Executor and executed to completion (commit `052dce63`, deliverables in
`.fugue/work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01/`), but the verbatim
programme-history record was not created at issue time. This record completes the authority
chain additively at the direction-recording session for the subsequent acceptance disposition
(AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-HARDENING-ACCEPTANCE-AND-CLI-RATIFICATION-01). No existing
historical record has been rewritten. The text below is verbatim as issued.

## 1. Purpose

The Authority commissions four activities before final WS3-D acceptance:

Align output-related options across relevant CLI commands.
Establish a repeatable, integrated WS3-D execution-proof suite.
Complete documentation and example coverage for memory and output semantics.
Investigate suspension, restart, rehydration and failure recovery.

The commission SHALL distinguish implemented behaviour from architectural proposals.

No general recovery engine is authorised.

## 2. Work Unit A: CLI Option Alignment

### A.1 Required investigation

Zed SHALL inventory all relevant Chord and Chorais CLI commands and subcommands.

For each command, identify:

Supported output formats.
Existing --output behaviour.
Existing --output-format behaviour.
Trace and verbosity options.
Human-readable presentation.
JSON/YAML presentation.
Error and refusal presentation.
Whether the command returns composition results or operational diagnostics.

The investigation SHALL cover the complete applicable CLI command tree, not only chord run and chorais run.

### A.2 Architectural principle

Equivalent CLI operations SHALL expose equivalent output semantics.

This does not require every command to accept identical flags where their purposes differ.

For example, a command that lists installed plugins need not support composition-output publication.

However, equivalent execution commands should share a coherent option vocabulary.

### A.3 Proposed output convention

Zed SHALL evaluate adopting:

--output text|json|yaml

as the common presentation option.

Existing aliases may remain for compatibility.

The Authority does not yet ratify this convention.

### A.4 Acceptance matrix

| ID | Requirement |
|---|---|
| CLI-01 | Complete command and subcommand inventory |
| CLI-02 | Existing output options documented |
| CLI-03 | Equivalent execution commands identified |
| CLI-04 | Proposed canonical option vocabulary |
| CLI-05 | Backwards compatibility assessed |
| CLI-06 | Human-readable output consistent |
| CLI-07 | Structured output preserves types |
| CLI-08 | Declared outputs remain trace-independent |
| CLI-09 | Refused values never disclosed |
| CLI-10 | Existing exit codes preserved |
| CLI-11 | No-output compositions retain accepted behaviour |
| CLI-12 | Regression and documentation evidence complete |

### Gate A

Zed SHALL recommend the smallest consistent CLI contract.

Any change to frozen or excluded CLI surfaces requires a separate Authority amendment.

## 3. Work Unit B: Integrated WS3-D Execution Proof

### B.1 Decision required

Zed SHALL compare two approaches.

Option B1: Composed evidence suite

A single repeatable test suite executes the existing memory, absence, output, governance and System Probe tests.

Option B2: Integrated journey fixture

One end-to-end scenario demonstrates:

Chord execution.
System Probe invocation.
Memory write.
Execution termination.
Independent execution restart.
Memory retrieval.
Transformation.
Declared composition output.
CLI presentation.
Governance and provenance.

### B.2 Authority preference

Use both where proportionate.

The composed suite provides broad regression coverage.

The integrated journey demonstrates that the capabilities actually work together.

However, Zed SHALL recommend the best approach after assessing test cost, reproducibility and evidence quality.

### B.3 Acceptance matrix

| ID | Requirement |
|---|---|
| E2E-01 | Repeatable invocation |
| E2E-02 | Actual Chord source |
| E2E-03 | Real System Probe execution |
| E2E-04 | Independent persistence boundary |
| E2E-05 | Retrieved value consumed |
| E2E-06 | Transformation applied |
| E2E-07 | Declared output returned |
| E2E-08 | CLI output verified |
| E2E-09 | Structured result verified |
| E2E-10 | Governance refusal tested |
| E2E-11 | Provenance retained |
| E2E-12 | Failure produces non-zero test outcome |
| E2E-13 | No hidden dependence on test order |
| E2E-14 | Evidence reproducible from a clean environment |

### Gate B

The Executor SHALL return an evidence-backed recommendation and, where existing authority permits, an additive integrated conformance suite.

No new System Probe operation is authorised.

## 4. Work Unit C: Documentation and Examples

The Authority directs updates to:

- docs/examples-matrix.md
- docs/walkthrough-matrix.md
- docs/tutorials-matrix.md

### C.1 Mandatory coverage

The documentation designators SHALL explain:

Composition outputs versus memory persistence.
Slot-paired output and memory-write behaviour.
In-memory versus SQLite storage.
Cross-execution retrieval.
Missing, null and empty values.
default and exists.
Governance refusal versus absence.
Human-readable and structured CLI output.
Result provenance.
Recovery limitations.

### C.2 Developer experience

At least one future walkthrough designator SHALL describe:

Build a Chord composition that collects information, persists a result and retrieves it in a later execution.

The designator must include prerequisites, complete Chord fixtures, expected results and failure cases.

### Gate C

All relevant designators are updated additively and linked to accepted evidence.

No complete tutorial generation is authorised.

## 5. Work Unit D: Execution Suspension and Failure Recovery

This is an architecture and feasibility assessment only.

### D.1 Questions to investigate

Zed SHALL determine whether the existing runtime supports:

D1: Stage-boundary suspension — Can a Scena stop safely after a completed stage and later continue?

D2: Mid-stage interruption — What happens if execution terminates during a stage?

D3: Execution checkpoint — Can the runtime preserve: Current stage. Completed stages. Pending stages. Accumulated outputs. Join evidence. Execution identity. Memory references. Governance context. Replay information?

D4: Rehydration — Can a new runtime process reconstruct the necessary execution state?

D5: Restart semantics — Should a partially completed stage: Restart from its beginning? Resume from a recorded operation boundary? Fail pending manual intervention?

D6: Side-effect safety — How are repeated tool invocations prevented from duplicating writes or external actions?

D7: Concurrent execution — How are pending, completed, abandoned and cancelled participants restored?

D8: Governance — Must a resumed execution be reauthorised under current policy? (Authority recommendation: yes — restored state must never bypass current governance.)

### D.2 Recovery classifications

Zed SHALL classify each capability: Already implemented. Component-supported. Contract-supported. Requires bounded extension. Requires new architecture. Unsupported.

### D.3 Recovery acceptance-design matrix

| ID | Proposed requirement |
|---|---|
| REC-01 | Suspend after completed stage |
| REC-02 | Persist checkpoint |
| REC-03 | Start a new process |
| REC-04 | Rehydrate execution state |
| REC-05 | Continue from correct stage |
| REC-06 | Preserve completed results |
| REC-07 | Detect interrupted stage |
| REC-08 | Avoid duplicate side effects |
| REC-09 | Preserve join evidence |
| REC-10 | Re-evaluate governance |
| REC-11 | Preserve execution identity |
| REC-12 | Reject incompatible checkpoints |
| REC-13 | Preserve replay attribution |
| REC-14 | Fail explicitly when recovery is unsafe |

These are future acceptance requirements, not claims that the capabilities currently exist.

### Gate D

Produce a recovery architecture recommendation identifying: Existing reusable machinery. Missing contracts. Minimum viable checkpoint model. Required implementation surfaces. Freeze implications. Security and governance risks. Proposed commissioning destination.

## 6. Critical Recovery Distinctions

The Authority establishes three principles for future consideration.

REC-P1: Persistence is not checkpointing — A stored value does not establish that an execution can resume.

REC-P2: Replay is not necessarily recovery — Reproducing an execution trace does not establish safe continuation after interruption.

REC-P3: Restart is not automatically idempotent — Repeating a stage may repeat external side effects.

No recovery implementation may claim safe restart without addressing these distinctions.

## 7. Required Deliverables

- D1: CLI Command and Option Inventory.
- D2: CLI Alignment Recommendation.
- D3: CLI Conformance Matrix.
- D4: Integrated Evidence Strategy Comparison.
- D5: Repeatable WS3-D Conformance Suite.
- D6: Integrated Journey Evidence, if authorised and feasible.
- D7: Documentation Matrix Updates.
- D8: Recovery Architecture Inventory.
- D9: Checkpoint and Rehydration Feasibility Assessment.
- D10: Recovery Risks and Future Acceptance Contract.
- D11: Interim XM8 and Regression Assessment.
- D12: Authority Completion Recommendation.

## 8. Stop Conditions

The Executor SHALL stop and return to the Authority if:

CLI alignment requires frozen-contract modification.
A new output resolver is required.
Existing result semantics would change.
System Probe requires modification.
An integrated test requires unauthorised runtime changes.
Recovery investigation requires production implementation.
A checkpoint would expose restricted state.
Existing governance would be bypassed.
Unexplained XM8 drift appears.
A standing pause prohibits the work.

## 9. WS3-D Closure Boundary

The Authority determines:

WS3-D implementation acceptance may proceed separately from recovery implementation.

The CLI alignment and integrated evidence activities should be completed before final WS3-D closure.

The recovery assessment SHALL establish whether execution recovery belongs: In a narrowly scoped WS-3 successor. In WS-5 or WS-6. In a separate runtime resilience tranche.

General execution recovery is not automatically added to WS3-D implementation scope.

This avoids turning the final WS-3 stage into an unbounded runtime-resilience project.

## 10. Final Authority Direction

The Authority directs Zed to:

Assess CLI output-option alignment across the relevant command estate.
Establish a repeatable, integrated WS3-D proof strategy.
Update the documentation designator matrices.
Investigate suspension, checkpointing, rehydration and failure recovery.
Return the required architectural decisions and any narrow corrective proposals.
Preserve the current XM8 deferral and governance restrictions.

WS3-D CLOSURE: WITHHELD PENDING HARDENING REVIEW.

GENERAL FAILURE RECOVERY: INVESTIGATION ONLY.

WS-5: NOT OPENED.

Sign-off

Authority: figurativelycthulhu
Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01
Scope: CLI ALIGNMENT, INTEGRATED EVIDENCE, DOCUMENTATION AND RECOVERY ASSESSMENT
Additional runtime authority: NONE WITHOUT SEPARATE APPROVAL
XM8: INTERIM LEDGER CONTINUES
WS3-D closure: RESERVED

End of Commission.

---

# ADDENDUM WS3-D-H1
Failure Recovery Architecture, ADR Candidate Allocation and Future-Concern Preservation

Parent commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01
Authority: figurativelycthulhu
Executor: Zed
Classification: Binding architectural investigation and ADR preparation
Priority: HIGH
Status: DRAFT FOR ISSUE
Implementation authority: Investigation and records only

## 1. Purpose

The Authority directs the failure-recovery investigation to produce a formal Architecture Decision Record candidate.

The candidate SHALL address: Execution suspension. Checkpoint creation. Runtime-state preservation. Execution-memory rehydration. Stage restart. Mid-stage interruption. Concurrent participant recovery. Side-effect safety. Governance reauthorisation. Replay and provenance continuity.

The investigation SHALL produce a decision-ready architectural proposal rather than an informal recommendation.

No recovery implementation is authorised.

## 2. ADR Allocation

The Executor SHALL inspect the authoritative ADR allocation and recording conventions.

The Executor SHALL: Identify the current ADR numbering authority. Inspect the accepted ADR corpus. Inspect existing proposed and reserved ADR identifiers. Search for an equivalent recovery ADR. Determine whether an existing candidate should be extended. Allocate or reserve the next valid candidate identifier through the established process. Record the allocation evidence. Preserve the distinction between proposed and accepted ADRs.

### Required candidate

Working title: Execution Suspension, Checkpointing, Rehydration and Failure Recovery

Provisional reference: ADR-CANDIDATE-WS3D-RECOVERY-01 (temporary; to be replaced with the correctly allocated identifier once the authoritative allocation procedure is verified).

### Mandatory restriction

ADR allocation does not constitute ADR ratification. The Executor SHALL NOT insert the candidate into the accepted ADR corpus or represent it as adopted.

## 3. Required Architectural Decisions

The ADR candidate SHALL address the following questions.

| ID | Architectural question |
|---|---|
| REC-AD-01 | What constitutes a resumable execution boundary? |
| REC-AD-02 | What state must a checkpoint contain? |
| REC-AD-03 | Where are checkpoints persisted? |
| REC-AD-04 | How is execution identity preserved? |
| REC-AD-05 | How are completed stages distinguished from interrupted stages? |
| REC-AD-06 | What is the restart policy for interrupted operations? |
| REC-AD-07 | How are duplicate external side effects prevented or detected? |
| REC-AD-08 | How are parallel participants and joins reconstructed? |
| REC-AD-09 | How is execution memory rehydrated? |
| REC-AD-10 | How is governance re-evaluated on resumption? |
| REC-AD-11 | How are incompatible checkpoints rejected? |
| REC-AD-12 | How do recovery, replay and provenance interact? |

Each question SHALL have an evidence-backed proposed answer or an explicitly unresolved decision.

## 4. Recovery Model Comparison

The ADR SHALL compare at least three approaches.

Option A: Stage-boundary checkpointing — Persist execution state after completed stages. Resume from the next eligible stage.

Option B: Operation-boundary checkpointing — Persist finer-grained progress within a stage. Resume from an identified operation boundary.

Option C: Replay-assisted reconstruction — Reconstruct execution state from accepted execution evidence, subject to explicit side-effect and governance controls.

The Executor SHALL compare: Complexity. Reliability. Determinism. Recovery granularity. Storage requirements. Governance. Compatibility. Implementation cost. Failure modes.

### Preferred initial direction

The Authority expresses a preference for stage-boundary checkpointing as the minimum viable recovery model, subject to investigation. This is not an adopted architectural decision.

## 5. Mandatory Safety Principles

The ADR candidate SHALL preserve:

- REC-P1: Persistence is not checkpointing.
- REC-P2: Replay is not automatically recovery.
- REC-P3: Restart does not imply idempotence.
- REC-P4: Rehydrated state does not confer execution authority.
- REC-P5: A completed external side effect must not be repeated without an accepted retry or reconciliation contract.
- REC-P6: Incompatible or unverifiable checkpoints fail closed.
- REC-P7: Recovered execution must preserve attributable provenance.
- REC-P8: Concurrent recovery must preserve join eligibility and participant identity.

## 6. Future-Concern Registration

The Executor SHALL establish an authoritative Fugue future concern for the proposed recovery architecture.

### Proposed concern

Title: Execution Checkpointing, Rehydration and Failure Recovery
Priority: HIGH
Origin: WS3-D Completion Hardening
Proposed destination: Chorais Runtime Resilience successor workstream or tranche (exact owner and destination SHALL be reconciled with existing programme records).

The concern SHALL include: Allocated ADR candidate reference. Originating investigation. Proposed architectural options. Outstanding decisions. Implementation prerequisites. Security and governance requirements. Reconsideration trigger. Acceptance criteria. Ratification dependency.

No duplicate concern may be created where an authoritative equivalent already exists.

## 7. ADR Candidate Structure

The candidate SHALL include: Title and allocated identifier. Status: PROPOSED. Context and problem statement. Existing runtime evidence. Relevant accepted ADRs. Decision drivers. Architectural options. Recommended option. Consequences and trade-offs. Governance and security implications. Replay and provenance implications. Compatibility and migration. Implementation boundaries. Acceptance requirements. Open questions. Future commissioning destination. Ratification requirements.

The candidate must be understandable independently of the original WS3-D investigation.

## 8. Recovery Acceptance Specification

The ADR candidate SHALL include a future conformance matrix (REC-01..REC-14: suspend after completed stage; persist a checkpoint; restart in a new process; rehydrate execution state; resume from the correct stage; preserve completed outputs; identify interrupted stages; prevent or detect duplicate side effects; preserve join evidence; re-evaluate governance; preserve execution identity; reject incompatible checkpoints; preserve replay attribution; fail explicitly when recovery is unsafe). These are future acceptance requirements, not implementation claims.

## 9. Required Deliverables

- H1-D1: Existing Recovery Capability Inventory.
- H1-D2: Checkpoint and Rehydration Boundary Assessment.
- H1-D3: Recovery Architecture Options Matrix.
- H1-D4: ADR Allocation and Precedent Report.
- H1-D5: Allocated ADR Candidate.
- H1-D6: Recovery Future-Concern Record.
- H1-D7: REC-01..REC-14 Acceptance Specification.
- H1-D8: Authority Ratification and Commissioning Brief.

## 10. Acceptance Gates

- H1-AC-01: ADR allocation conventions verified.
- H1-AC-02: No duplicate ADR created.
- H1-AC-03: Candidate identifier allocated or validly reserved.
- H1-AC-04: Candidate remains PROPOSED.
- H1-AC-05: Recovery options compared.
- H1-AC-06: Execution-memory rehydration addressed.
- H1-AC-07: Side-effect safety addressed.
- H1-AC-08: Governance reauthorisation addressed.
- H1-AC-09: Parallel recovery addressed.
- H1-AC-10: Future-concern ownership recorded.
- H1-AC-11: Future acceptance tests specified.
- H1-AC-12: No recovery implementation performed.

## 11. Final Direction

The Authority directs Zed to produce an allocated, decision-ready recovery ADR candidate and preserve its future commissioning route.

ADR STATUS: PROPOSED ONLY.
RECOVERY IMPLEMENTATION: NOT AUTHORISED.
WS3-D CLOSURE: NOT BLOCKED BY FUTURE RECOVERY IMPLEMENTATION.

Authority: figurativelycthulhu

End of Addendum WS3-D-H1.

---

# ADDENDUM WS3-D-H2
Integrated Memory, Binding and Composition Output Evidence Test Plan

Parent commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01
Authority: figurativelycthulhu
Executor: Zed
Classification: Binding conformance and integrated-evidence addendum
Status: DRAFT FOR ISSUE

## 1. Purpose

The Authority requires one repeatable evidence mechanism demonstrating that the accepted WS3-D capabilities work together.

The mechanism SHALL combine: Chord-authored execution. Canonical System Probe invocation. Governed memory persistence. Independent execution restart. Memory retrieval. Reference resolution. Typed transformation. Declared composition output. CLI presentation. Governance refusal. Provenance and replay evidence.

The test plan SHALL establish whether a composed suite, an integrated journey or both provide the strongest conformance evidence.

## 2. Evidence Architecture

The Authority prefers a two-part approach.

H2-A: Repeatable conformance suite — A single test command invokes the existing WS3-D acceptance families. It SHALL preserve individual test identities and failure attribution.

H2-B: Integrated execution journey — A dedicated test scenario demonstrates the complete capability chain across independent executions. The journey SHALL not substitute mocked memory or direct Python invocation for the required runtime pathway.

### Decision rule

Zed SHALL evaluate both approaches and recommend the smallest combination that provides: Complete acceptance coverage. Reproducibility. Independent failure attribution. Actual runtime execution. Reasonable execution cost. The Executor SHALL record its choice and supporting evidence.

## 3. Integrated Journey

Execution A: Produce and persist — Start an isolated Chord execution. Invoke System Probe greet. Capture the actual subprocess result. Resolve the result through the accepted binding contract. Persist it using the governed memory pathway. Record execution identity and provenance. Terminate the execution.

Execution B: Retrieve and publish — Start a separate execution process. Reopen the same authorised SQLite store. Retrieve the stored value through memory.. Apply a declared WS3-C transformation. Publish the transformed value through a Scena output declaration. Verify the CLI OUTPUTS block. Verify the structured output representation. Confirm retrieval did not cause a memory write.

Execution C: Negative governance control — Start an execution with memory access prohibited by the accepted governance configuration. Request the stored value. Verify refusal before value return. Verify no restricted value reaches System Probe. Verify no restricted value appears in composition output. Verify default does not convert the refusal into success.

## 4. Integrated Evidence Matrix

| ID | Test | Acceptance |
|---|---|---|
| IE-01 | Chord source | Complete accepted .chord fixtures |
| IE-02 | System Probe | Actual independent subprocess execution |
| IE-03 | Persistence | Value stored through governed memory |
| IE-04 | Process boundary | Retrieval occurs in a separate execution |
| IE-05 | Rehydrated value | Exact stored value retrieved |
| IE-06 | Transformation | Declared filter applied correctly |
| IE-07 | Output | Declared value returned |
| IE-08 | CLI | OUTPUTS block visible |
| IE-09 | Structured mode | Type and structure preserved |
| IE-10 | Governance | Refusal prevents disclosure |
| IE-11 | Absence | Missing and refused remain distinct |
| IE-12 | Provenance | Source and consumer attributable |
| IE-13 | Replay | Deterministic decision evidence |
| IE-14 | Isolation | Test uses isolated temporary storage |
| IE-15 | Repeatability | Repeated clean runs succeed |
| IE-16 | Failure integrity | Any failed mandatory step fails the suite |

## 5. Execution Requirements

The Executor SHALL: Use the existing System Probe distribution. Use accepted Chord syntax. Use the canonical runtime. Use the existing SQLite backend. Avoid fixed machine-specific paths. Isolate test data. Preserve actual process boundaries. Capture stdout, stderr and exit status. Record relevant execution identities. Avoid reliance on test ordering. Clean up temporary test state.

No System Probe extension is authorised.

## 6. Evidence Classification

Every acceptance claim SHALL be classified: DIRECT: Observed within the integrated journey. COMPOSED: Established through multiple linked tests. COMPONENT: Established through isolated component tests. STRUCTURAL: Established through implementation inspection.

The Executor SHALL NOT represent composed or component evidence as direct end-to-end observation.

### Mandatory result

The final report SHALL identify whether all IE-01..IE-16 requirements are directly demonstrated or require supplementary evidence.

## 7. Required Test Artefacts

- H2-D1: Evidence Strategy Comparison.
- H2-D2: Integrated Chord Fixtures.
- H2-D3: Repeatable Conformance Suite.
- H2-D4: Integrated Journey Execution Record.
- H2-D5: Governance Negative-Path Record.
- H2-D6: Evidence Coverage and Classification Matrix.
- H2-D7: Regression and Preservation Report.
- H2-D8: Authority Completion Recommendation.

## 8. Acceptance Gates

- H2-G1: All mandatory IE tests have executable evidence.
- H2-G2: At least one complete journey crosses an independent process boundary.
- H2-G3: Actual System Probe execution is observed.
- H2-G4: Governance refusal cannot be converted into a successful output.
- H2-G5: Structured outputs preserve types.
- H2-G6: Repeatable suite passes from a clean environment.
- H2-G7: Existing WS3-A/B/C/D regressions remain green.
- H2-G8: No unexplained XM8 drift occurs.

## 9. Final Direction

The Authority directs Zed to establish a repeatable WS3-D evidence suite and an integrated execution journey wherever feasible within existing authority.

The preferred outcome is both breadth and depth: comprehensive regression coverage plus one directly observable end-to-end demonstration.

Authority: figurativelycthulhu

End of Addendum WS3-D-H2.

---

# ADDENDUM WS3-D-H3
CLI Output-Option Alignment and Acceptance Criteria

Parent commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01
Authority: figurativelycthulhu
Executor: Zed
Classification: CLI contract assessment and bounded conformance addendum
Status: DRAFT FOR ISSUE

## 1. Purpose

The Authority directs alignment of output-related CLI options across the applicable Chord and Chorais command estate.

The objective is to provide developers with predictable output controls without changing the underlying execution result.

## 2. Command Inventory

Zed SHALL inspect: Top-level commands. Execution subcommands. Inspection commands. Validation commands. Plugin commands. Memory-related commands. Relevant diagnostic commands.

For each, record: Command identity. Existing output options. Accepted output formats. Default presentation. Trace and verbosity options. Exit-code behaviour. Structured output support. Whether the command produces composition outputs. Backwards-compatibility requirements.

## 3. Canonical Option Proposal

The Executor SHALL assess adopting: --output text|json|yaml as the preferred presentation option for applicable commands.

Existing --output-format behaviour SHALL be preserved until a compatibility decision is made.

### Mandatory distinction

Equivalent commands should expose equivalent semantics. This does not require every command to accept every format. Where a format is unsupported, the command must reject it explicitly rather than silently substitute another format.

## 4. CLI Alignment Matrix

| ID | Requirement | Acceptance |
|---|---|---|
| CLI-01 | Complete command inventory | Every relevant command classified |
| CLI-02 | Existing options | Flags, aliases and defaults recorded |
| CLI-03 | Equivalent operations | Execution-equivalent commands identified |
| CLI-04 | Canonical option | One recommended presentation vocabulary |
| CLI-05 | Compatibility | Existing supported invocations preserved |
| CLI-06 | Text output | Human-readable declared outputs |
| CLI-07 | JSON output | Valid structured JSON |
| CLI-08 | YAML output | Valid structured YAML |
| CLI-09 | Type integrity | Native values preserved |
| CLI-10 | Output visibility | Declared outputs independent of trace |
| CLI-11 | Refusal integrity | Restricted values not disclosed |
| CLI-12 | Failure integrity | Failed output not represented as success |
| CLI-13 | Exit codes | Existing exit semantics preserved |
| CLI-14 | No declared outputs | Existing behaviour preserved |
| CLI-15 | Invalid format | Explicit diagnostic and non-success exit |
| CLI-16 | Help text | Options accurately documented |
| CLI-17 | Automation | Structured output free of diagnostic contamination |
| CLI-18 | Regression | Existing CLI tests remain green |

## 5. Cross-Command Conformance

For each pair of execution-equivalent commands, Zed SHALL test: Same Chord source. Same declared outputs. Same selected values. Same underlying types. Same governance outcome. Equivalent failure classification. Consistent presentation format. Compatible exit behaviour.

Presentation envelopes may differ where existing contracts require them. Such differences must be explicitly documented.

### Required test family

CLI-PARITY-01..CLI-PARITY-08: Text success. JSON success. YAML success. Multiple declared outputs. Structured output. Governance refusal. Missing output reference. No declared outputs.

## 6. Scope Boundary

The Executor MAY: Inspect CLI implementations. Add conformance tests. Update help text within existing authorised surfaces. Prepare compatibility proposals. Record command matrices. Update documentation designators.

The Executor SHALL NOT assume authority to: Change frozen CLI contracts. Remove existing flags. Change exit codes. Introduce new result shapes. Modify the canonical output resolver. Change runtime execution semantics. Add new CLI subcommands. Modify XM8 manifest entries.

Any required behavioural CLI change outside existing authority SHALL be returned as a narrow amendment request.

## 7. Required Deliverables

- H3-D1: CLI Command Inventory.
- H3-D2: Output-Option Compatibility Matrix.
- H3-D3: Canonical CLI Option Recommendation.
- H3-D4: CLI-PARITY-01..08 Test Specification.
- H3-D5: Existing CLI Regression Results.
- H3-D6: Documentation and Help-Text Alignment Plan.
- H3-D7: Authority Decision Briefing.

## 8. Acceptance Gates

- H3-G1: All relevant commands classified.
- H3-G2: Existing compatibility preserved.
- H3-G3: Equivalent execution commands have a documented common output contract.
- H3-G4: Unsupported formats fail explicitly.
- H3-G5: Declared outputs remain trace-independent.
- H3-G6: Structured modes preserve machine-readable output.
- H3-G7: Governance and failure semantics remain intact.
- H3-G8: Required implementation changes are precisely identified and authorised separately where necessary.

## 9. Final Direction

The Authority directs Zed to establish a consistent CLI output-option model across the relevant command estate.

The intended outcome is: ONE UNDERSTANDABLE OUTPUT-OPTION CONVENTION. PRESERVED BACKWARDS COMPATIBILITY. CONSISTENT DECLARED-OUTPUT BEHAVIOUR. NO LOSS OF GOVERNANCE OR RESULT INTEGRITY.

Authority: figurativelycthulhu

End of Addendum WS3-D-H3.
