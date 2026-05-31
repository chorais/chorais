# B3.2 Runtime Debugger v1 (Implementation)

Category: Tranches
Related: docs/design/tranches/release-v1.0-path-b-b3.1-runtime-debugger-v1-design.md | docs/design/diagrams/release-v1.0-path-b-b3.1-runtime-debugger-v1.mmd | docs/adr/0079-runtime-debugger-v1.md | docs/audit/release-v1.0-path-b-sidas.md | chorais/runtime/runtime_debugger_v1.py | tests/unit/test_runtime_debugger_v1_b32.py
Status: Implemented
Lane: B3 - Runtime Tooling and Observability
Date: 2026-05-31

## 1. Scope

B3.2 implements debugger-only Runtime Debugger v1 engines and models defined in B3.1, without modifying runtime loop semantics or compiler/runtime contract semantics.

Implemented code surface:
- chorais/runtime/runtime_debugger_v1.py

Implemented test surface:
- tests/unit/test_runtime_debugger_v1_b32.py

## 2. Debugger Core Implementation Notes

Implemented components:
- deterministic session coordinator (`RuntimeDebuggerSessionV1`)
- command dispatcher (`dispatch` with B3.1 command set)
- stepping orchestration
- breakpoint orchestration
- timeline cursor model and pane bundle projection

Behavior:
- debugger consumes timeline and envelope artifacts as immutable inputs
- debugger commands update internal cursor and debugger-only state
- replay mismatch boundaries can block stepping unless explicitly acknowledged

## 3. Stepping Implementation Notes

Implemented in:
- `SteppingEngine`

Implemented step operations:
- step-in
- step-out
- step-over
- step-to-next-evaluator-call
- step-to-next-runtime-transition
- step-to-next-distributed-event
- step-to-error

Determinism behavior:
- stepping resolution is pure over timeline, command, cursor, replay cursor, and mismatch boundary inputs
- equivalent trace inputs produce equivalent next cursor outputs

## 4. Breakpoint Implementation Notes

Implemented in:
- `BreakpointEngine`
- `Breakpoint`
- `BreakpointHit`

Implemented breakpoint families:
- scena, IR, EffectiveIR, evaluator, runtime, distributed
- conditional, metadata, error

Deterministic behavior:
- canonical priority order enforced (`error`, location classes, metadata, conditional)
- lexical breakpoint-id tie-break for equal priority

## 5. State Capture Implementation Notes

Implemented in:
- `StateCaptureEngine`
- `SnapshotRecord`

Implemented snapshot domains:
- evaluator snapshots
- runtime snapshots
- distributed snapshots
- replay snapshots

Deterministic behavior:
- checkpoint payloads canonicalized before digesting
- snapshot digests emitted using canonical hash profile
- equivalent checkpoint payloads produce equivalent snapshot digests

## 6. Replay Alignment Implementation Notes

Implemented in:
- `ReplayAlignmentEngine`
- `ReplayAlignmentReport`
- `EnvelopeDiffEntry`

Implemented behavior:
- replay -> debugger cursor alignment
- mismatch-domain detection
- digest surface extraction from evaluator-runtime envelope
- canonical envelope diffing with stable path ordering

## 7. Distributed Debugging Implementation Notes

Implemented in:
- `DistributedDebuggingEngine`
- `DistributedLaneEvent`

Implemented behavior:
- lineage lane model for partition/lease/commit/reconcile/replay collector
- deterministic lane ordering by logical time, event id, and event index
- distributed replay alignment comparison for lineage surfaces

## 8. Envelope Inspection Implementation Notes

Implemented in:
- `EnvelopeInspectionEngine`
- `EnvelopeInspectionReport`

Implemented schema-aware inspection for:
- scena-evaluator envelopes
- evaluator-runtime envelopes
- canonical error envelopes

Inspection behavior:
- checks required fields
- emits missing-field lists
- returns canonicalized section payloads for pane consumption

## 9. Developer-Facing Data Models

Implemented pane and command-facing models:
- command set in `DebuggerCommand`
- timeline pane model
- envelope pane model
- replay pane model
- distributed pane model
- error pane model
- snapshot pane model
- pane bundle aggregator (`DebuggerPaneBundle`)

## 10. Test Evidence

Executed:
- `pytest tests/unit/test_runtime_debugger_v1_b32.py -q` -> 20 passed

Coverage includes:
- stepping determinism and boundary semantics
- breakpoint families and deterministic resolution
- snapshot schema, canonical ordering, digest stability
- replay alignment and deterministic envelope diffing
- distributed lane ordering and replay alignment
- error/recovery stepping and inspection behavior

## 11. Governance Boundary Compliance Notes

Confirmed for B3.2 implementation:
- no runtime loop v2 semantic mutation
- no scena/IR/EffectiveIR mutation
- no evaluator/provider logic mutation
- no Path A surface mutation
- no network or external I/O introduced
- debugger consumes envelopes and trace artifacts without mutating source envelopes

## 12. B3.2.1 Golden, Dark, and User Documentation Completion

Date: 2026-05-31
Status: Implemented

### 12.1 Golden Test Coverage

Implemented in:
- `tests/unit/test_runtime_debugger_v1_b321_golden.py`

Coverage includes:
- deterministic stepping across scena/IR/EffectiveIR/evaluator/runtime boundaries
- deterministic breakpoint families and distributed/metadata/error hits
- canonical state snapshot capture and digest equivalence
- replay cursor alignment and digest equivalence surfaces
- distributed lineage lane ordering and distributed replay alignment

### 12.2 Dark Test Coverage

Implemented in:
- `tests/unit/test_runtime_debugger_v1_b321_dark.py`

Coverage includes:
- ordering and metadata drift detection
- replay mismatch-domain stability checks
- distributed divergence and lineage mismatch checks
- invalid scena-evaluator/evaluator-runtime/error envelope handling
- breakpoint conflict determinism and mismatch-gated cursor behavior

### 12.3 End-User Documentation

Implemented in:
- `docs/user/runtime-debugger-v1-guide.md`

Guide includes:
- session startup and command flow
- stepping and breakpoint semantics
- envelope inspection workflow
- distributed lineage and replay alignment workflows
- drift interpretation and error-chain inspection
- snapshot workflow, glossary, and golden/dark usage examples

### 12.4 Validation Evidence

- `pytest tests/unit/test_runtime_debugger_v1_b321_golden.py tests/unit/test_runtime_debugger_v1_b321_dark.py tests/unit/test_runtime_debugger_v1_b32.py -q` -> passing
