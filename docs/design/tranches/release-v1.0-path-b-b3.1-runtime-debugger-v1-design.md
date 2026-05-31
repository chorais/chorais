# B3.1 Runtime Debugger v1 (Design)

Category: Tranches
Related: docs/design/tranches/release-v1.0-path-b-b1.1-runtime-loop-v2-design.md | docs/design/tranches/release-v1.0-path-b-b1.3-error-propagation-recovery-v2-design.md | docs/design/tranches/release-v1.0-path-b-b2.2-ir-v2-design.md | docs/design/tranches/release-v1.0-path-b-b2.3-effective-ir-v2-design.md | docs/design/tranches/release-v1.0-path-b-b2.4-compiler-pipeline-v2-implementation.md | docs/spec/runtime/replay-contract.md | docs/spec/runtime/concurrency-determinism.md | ecosystem/runtime-contract-suite/replay-debug/contract.md | ecosystem/runtime-contract-suite/determinism/contract.md | ecosystem/runtime-contract-suite/error-handling/contract.md | ecosystem/runtime-contract-suite/scena-evaluator/contract.md | ecosystem/runtime-contract-suite/evaluator-runtime/contract.md | docs/audit/release-v1.0-path-b-sidas.md | docs/adr/0079-runtime-debugger-v1.md | docs/design/diagrams/release-v1.0-path-b-b3.1-runtime-debugger-v1.mmd
Status: Design Complete (Prompt A)
Lane: B3 - Runtime Tooling and Observability
Date: 2026-05-31
Scope: debugger architecture, deterministic stepping and breakpoints, state capture, replay alignment, distributed debugging, envelope inspection, SIDAS-B expansion, and test planning

## 0. Pre-Flight Integration Baseline (Mandatory)

B3.1 is a tooling and observability design that consumes existing semantic contracts. It does not redefine runtime semantics.

Integrated runtime loop v2 semantics from B1.1:
- deterministic state machine phase boundaries (`PREPARED -> PERSONA_GATED -> ROUTED -> PLANNED -> EXECUTING -> ACCUMULATING -> SEALED`)
- evaluator -> runtime transition boundaries and runtime terminal boundaries
- deterministic transition and invocation ordering constraints
- distributed hooks and reconcile semantics (partition, lease, commit, reconcile)

Integrated replay/debug contract surfaces:
- replay envelopes and replay mode semantics
- replay equivalence requirements and mismatch domains
- canonical serialization and digest surfaces for semantic and ordering evidence
- debugger replay alignment as a consumer of replay contract, not an alternative contract

Integrated determinism contract surfaces:
- ordering invariants for stage/invocation/transition vectors
- digest invariants and canonical metadata ordering
- replay equivalence invariants for equivalent traces
- distributed determinism invariants under concurrent/interleaved execution

Integrated error propagation and recovery v2 semantics:
- canonical error families and deterministic codes
- deterministic propagation chain tags (origin phase, transition id, route id, profile id)
- deterministic recovery stepping for retry/fallback/compensating action boundaries
- distributed error reconciliation and replay-safe error equivalence

Integrated distributed semantics surfaces:
- lineage vectors and partition/lease/commit/reconcile metadata
- distributed replay markers and distributed equivalence invariants
- deterministic distributed ordering and idempotent reconcile behavior

Integrated compiler pipeline v2 handoff outputs:
- scena-evaluator envelope metadata (`persona`, `capability`, `determinism_markers`, `distributed`, `replay`)
- evaluator-runtime envelope metadata (`determinism_profile`, `replay` digests, `distributed`, `execution_intent` vectors)
- debugger inspection model binds to these envelopes as normative input artifacts

## 1. B3.1 Runtime Debugger v1 Design Specification

### 1.1 Purpose

Define a deterministic runtime debugger for scena/IR/EffectiveIR/evaluator/runtime boundaries that is contract-aligned with replay, determinism, distributed semantics, and error propagation.

### 1.2 Non-Goals and Boundaries

- no runtime semantic redefinition
- no implementation code changes
- no Path A surface changes
- no external network integrations
- no provider behavior mutation

### 1.3 Design Principles

- contract-consumption first: debugger reads and validates existing envelopes
- determinism first: debugger actions are deterministic projections of trace and envelope state
- replay alignment first: debugger stepping model is replay-compatible
- distributed equivalence first: distributed views preserve local semantic meaning

## 2. Debugger Architecture

### 2.1 Components

1. Debugger Core
- command dispatcher
- deterministic session coordinator
- stepping and breakpoint orchestration

2. Runtime Integration Layer
- binds runtime loop phase events to debugger timeline
- derives step boundaries from canonical runtime transitions

3. Replay Integration Layer
- consumes replay envelopes and equivalence reports
- aligns debugger cursor with replay event chain and digest checkpoints

4. Distributed Integration Layer
- projects partition/lease/commit/reconcile lineage into timeline lanes
- computes deterministic distributed event ordering view

5. Envelope Inspection Layer
- schema-aware inspection for scena-evaluator and evaluator-runtime envelopes
- canonical diff surfaces for metadata, determinism, replay, and distributed markers

6. State Capture Layer
- captures evaluator/runtime/distributed snapshots at deterministic checkpoints
- emits snapshot digests for cross-run and replay alignment

7. Breakpoint Engine
- deterministic breakpoint resolution and prioritization
- conditional, metadata, and error breakpoints

## 3. Stepping Model

### 3.1 Deterministic Step Units

Step units are ordered by canonical event index and tie-broken by deterministic vector order:
1. runtime phase boundary
2. evaluator call boundary
3. runtime transition boundary
4. distributed event boundary
5. error boundary

### 3.2 Step Operations

- step-in: move to next nested semantic event in current boundary scope
- step-out: move to parent boundary completion event
- step-over: complete current boundary and stop at next sibling boundary
- step-to-next-evaluator-call: stop at next evaluator invocation boundary
- step-to-next-runtime-transition: stop at next state transition record
- step-to-next-distributed-event: stop at next partition/lease/commit/reconcile event
- step-to-error: stop at next canonical error envelope emission

### 3.3 Stepping Invariants

- stepping must be deterministic for equivalent traces
- stepping cannot skip mandatory persona or capability gates
- stepping in replay mode must preserve replay cursor alignment and digest consistency

## 4. Breakpoint Model

### 4.1 Breakpoint Families

- scena breakpoints: scena stage and metadata boundaries
- IR breakpoints: IR stage/invocation/transition boundaries
- EffectiveIR breakpoints: projected stage/invocation/transition boundaries
- evaluator breakpoints: evaluator call and return envelopes
- runtime breakpoints: runtime loop phase boundaries and transitions
- distributed breakpoints: partition/lease/commit/reconcile/replay-collector markers
- conditional breakpoints: deterministic predicate over canonical fields only
- metadata breakpoints: persona/capability/determinism/replay/distributed key matches
- error breakpoints: family/code/severity/recoverability matches

### 4.2 Deterministic Resolution Rules

- breakpoint scan order follows canonical timeline index
- when multiple breakpoints match same event, priority is:
  1. error
  2. explicit location
  3. metadata
  4. conditional
- equal-priority matches are ordered lexically by breakpoint id

## 5. State Capture Model

### 5.1 Snapshot Domains

- evaluator snapshot: request/response envelope, profile markers, stage vector position
- runtime snapshot: state machine phase, transition cursor, route context, observability counters
- distributed snapshot: partition/lease/commit/reconcile markers and lineage vector
- replay snapshot: replay mode, digest anchors, equivalence cursor

### 5.2 Snapshot Checkpoints

- phase entry and exit
- evaluator call and return
- transition commit point
- distributed reconcile point
- error emission and recovery decision point

### 5.3 Deterministic Snapshot Rules

- snapshots include only canonical, schema-stable fields
- metadata keys are canonicalized before digesting
- snapshot digest uses canonical hash profile from determinism contract
- equivalent semantic checkpoints produce equivalent snapshot digests

## 6. Replay Alignment Model

### 6.1 Replay -> Debugger Alignment

- debugger imports replay result and equivalence report
- debugger maps replay event chain to runtime timeline by canonical index and digest checkpoints
- mismatch domains are surfaced as debugger drift markers

### 6.2 Debugger -> Replay Stepping

- debugger step operations in replay mode are constrained by replay cursor progression
- stepping cannot cross unresolved mismatch boundaries without explicit user acknowledgement

### 6.3 Equivalence Visualization and Drift Detection

- show semantic digest, ordering digest, metadata digest, and transition-vector digest
- drift categories: ordering drift, metadata drift, error-chain drift, distributed drift
- envelope diffing is canonical and key-order stable

## 7. Distributed Debugging Model

### 7.1 Lineage Visualization

- render partition, lease, commit, reconcile, and replay-collector lineage as timeline lanes
- display deterministic ordering keys and reconcile priorities

### 7.2 Distributed Stepping

- step-to-next-distributed-event follows deterministic distributed ordering policy
- distributed step-over moves across same partition boundary before cross-partition merge

### 7.3 Distributed Replay Alignment

- distributed replay cursor aligns by lineage key and deterministic event index
- distributed mismatch is reported with local semantic equivalence status

### 7.4 Distributed Determinism Visualization

- highlight reconcile ordering keys and tie-break chain
- show idempotence status for repeated reconcile events

## 8. Error and Recovery Integration

### 8.1 Error Breakpoint Semantics

- debugger can stop on error family prefixes (`E-PERSONA-*`, `E-ROUTE-*`, `E-PROVIDER-*`, `E-DETERMINISM-*`, `E-RUNTIME-*`, `E-RECOVERY-*`, `E-REPLAY-*`, `E-DIST-*`)
- debugger can stop on exact code and deterministic tags

### 8.2 Recovery Stepping Semantics

- deterministic step-through for retry, fallback, and compensating action phases
- recovery stepping preserves canonical propagation chain order

### 8.3 Deterministic Error Envelope Inspection

- inspect canonical envelope fields and deterministic tags
- enforce metadata key-order canonicalization in UI presentation

### 8.4 Distributed Error Inspection

- inspect partition/lease/commit/reconcile markers in distributed error contexts
- compare distributed and local error equivalence verdicts

## 9. Developer-Facing Surfaces

### 9.1 Debugger Command Model

Required commands:
- debug.start
- debug.stop
- debug.stepIn
- debug.stepOut
- debug.stepOver
- debug.stepToEvaluatorCall
- debug.stepToRuntimeTransition
- debug.stepToDistributedEvent
- debug.stepToError
- debug.addBreakpoint
- debug.removeBreakpoint
- debug.toggleBreakpoint
- debug.captureSnapshot
- debug.compareReplay
- debug.diffEnvelope

### 9.2 UI/UX Model

Primary panes:
- timeline pane (runtime phases and transitions)
- envelope pane (scena-evaluator and evaluator-runtime metadata)
- replay pane (digest and equivalence surfaces)
- distributed pane (lineage lanes)
- error pane (canonical propagation chain)
- snapshot pane (checkpoint captures and digests)

### 9.3 Envelope Inspection UI

- schema-aware tree for persona/capability/determinism/replay/distributed metadata
- canonical key ordering and deterministic diff view

### 9.4 Distributed Lineage UI

- partition lane view
- lease/commit/reconcile markers and event cursor
- distributed replay alignment indicators

### 9.5 Replay/Determinism UI

- digest checkpoint cards
- equivalence verdict and mismatch domain panel
- drift heatmap by semantic domain

## 10. Diagrams (Mermaid)

Diagram source:
- docs/design/diagrams/release-v1.0-path-b-b3.1-runtime-debugger-v1.mmd

Included diagrams:
- debugger architecture
- stepping model
- breakpoint model
- state capture model
- replay alignment model
- distributed debugging model

## 11. ADR

Full ADR text:
- docs/adr/0079-runtime-debugger-v1.md

## 12. SIDAS-B Audit Expansion

B3.1 expands SIDAS-B with mandatory design-time and implementation-readiness audit surfaces for:
- stepping semantics
- breakpoint semantics
- state capture semantics
- replay alignment semantics
- distributed debugging semantics
- error/recovery debugging semantics

## 13. Test Plan

### 13.1 Stepping Tests

- deterministic step sequence tests across equivalent traces
- step-to-evaluator and step-to-runtime-transition boundary tests
- step-to-distributed-event boundary tests
- step-to-error deterministic stop tests

### 13.2 Breakpoint Tests

- location breakpoint resolution tests across scena/IR/EffectiveIR/evaluator/runtime layers
- conditional and metadata breakpoint determinism tests
- error breakpoint family/code matching tests

### 13.3 State Capture Tests

- evaluator/runtime/distributed/replay snapshot schema tests
- snapshot digest stability tests for equivalent checkpoints
- key canonicalization stability tests

### 13.4 Replay Alignment Tests

- replay cursor to debugger cursor alignment tests
- digest equivalence and mismatch-domain visualization tests
- deterministic envelope diff tests

### 13.5 Distributed Debugging Tests

- lineage lane ordering tests
- reconcile ordering and idempotence visualization tests
- distributed replay alignment tests

### 13.6 Error/Recovery Debugging Tests

- canonical error chain inspection tests
- deterministic recovery stepping tests
- distributed error inspection and local/distributed equivalence alignment tests

## 14. Final Summary

B3.1 defines Runtime Debugger v1 as a deterministic, contract-aligned tooling layer over existing runtime semantics, replay semantics, determinism rules, distributed semantics, and error/recovery semantics. The design specifies architecture, stepping, breakpoints, state capture, replay alignment, distributed debugging, developer-facing surfaces, audit expansion, and test planning without introducing runtime semantic changes or implementation code.
