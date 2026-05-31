# Runtime Debugger v1 User Guide

Category: User Guide
Related: docs/design/tranches/release-v1.0-path-b-b3.1-runtime-debugger-v1-design.md | docs/design/tranches/release-v1.0-path-b-b3.2-runtime-debugger-v1-implementation.md | docs/adr/0079-runtime-debugger-v1.md
Audience: Developers using Runtime Debugger v1
Date: 2026-05-31

## 1. What Runtime Debugger v1 Does

Runtime Debugger v1 helps you inspect deterministic runtime execution for scena, IR, EffectiveIR, evaluator, and runtime transitions.

It is read-only for runtime semantics:
- it consumes timeline and envelope artifacts
- it does not mutate runtime contracts
- it preserves replay and determinism constraints

## 2. Starting a Debugging Session

Inputs you need:
- runtime timeline events
- scena-evaluator envelope
- evaluator-runtime envelope
- optional replay event chain and equivalence report

Typical command flow:
1. `debug.start`
2. add breakpoints with `debug.addBreakpoint`
3. navigate with stepping commands
4. capture snapshots with `debug.captureSnapshot`
5. compare replay with `debug.compareReplay`
6. inspect diffs with `debug.diffEnvelope`
7. end with `debug.stop`

## 3. Stepping Semantics (Simple Explanation)

- `stepIn`: move to the next event
- `stepOut`: leave current nested depth and stop at parent boundary
- `stepOver`: finish current nested work and stop at next sibling
- `stepToEvaluatorCall`: jump to next evaluator/tool-call boundary
- `stepToRuntimeTransition`: jump to next transition/routing boundary
- `stepToDistributedEvent`: jump to next distributed lineage event
- `stepToError`: jump to next raised/handled error

If replay mismatch boundaries are active, stepping may stop early unless you explicitly allow crossing mismatches.

## 4. Breakpoint Usage

Supported breakpoint families:
- scena
- IR
- EffectiveIR
- evaluator
- runtime
- distributed
- metadata
- conditional
- error

Resolution priority is deterministic:
1. error
2. location-based families (scena/IR/EffectiveIR/evaluator/runtime/distributed)
3. metadata
4. conditional

Equal-priority ties are resolved lexically by breakpoint id.

## 5. Envelope Inspection

The debugger inspects:
- scena-evaluator envelope metadata
- evaluator-runtime envelope metadata
- canonical error envelope fields

Inspection reports include:
- required field presence flag
- missing fields list
- canonicalized metadata sections

## 6. Distributed Lineage View

Distributed pane models lineage lanes for:
- partition
- lease
- commit
- reconcile
- replay collector
- distributed error reconcile

Lane ordering is deterministic by logical time, event id, and event index.

## 7. Replay Alignment Workflow

1. start session with timeline + replay chain
2. run `debug.compareReplay`
3. review alignment cursor and mismatch domains
4. inspect digest surfaces:
   - semantic digest
   - ordering digest
   - metadata digest
   - transition-vector digest
5. run `debug.diffEnvelope` for canonical envelope differences

## 8. Interpreting Drift

Common drift categories:
- ordering drift: event sequence changed
- metadata drift: required digest/metadata surfaces missing or changed
- replay cursor drift: external equivalence report indicates mismatch
- distributed drift: lineage lanes diverge between runtime and replay

Handle drift by:
- confirming deterministic inputs
- checking missing/invalid envelope fields
- checking distributed lineage markers
- re-running replay alignment after corrections

## 9. Inspecting Error Chains

Use error breakpoints (`error_family` or `error_code`) to stop on failures.

Inspect canonical error envelope fields:
- `code`
- `message`
- `origin_phase`
- `transition_id`
- `route_id`
- `determinism_profile_id`
- `metadata`

For recovery flows, step through `error_raised` and `error_handled` boundaries to verify deterministic progression.

## 10. Capturing Snapshots

Snapshots are emitted for domains:
- evaluator
- runtime
- distributed
- replay

Each snapshot has:
- deterministic checkpoint kind
- canonicalized payload
- canonical digest

Equivalent checkpoints should produce equivalent digests.

## 11. Examples

### 11.1 Golden Stepping Example

Use case: deterministic stepping from scena to runtime transition.

1. `debug.start`
2. `debug.stepIn` -> scena boundary
3. `debug.stepToEvaluatorCall` -> evaluator boundary
4. `debug.stepToRuntimeTransition` -> IR/runtime transition boundary
5. `debug.stepIn` -> EffectiveIR/runtime boundary

Expected: same cursor sequence for equivalent traces.

### 11.2 Golden Breakpoint Example

Use case: stop on a distributed partition event.

1. add metadata breakpoint:
   - `kind=metadata`
   - `metadata_path=partition_key`
   - `expected_value=partition.alpha`
2. run stepping
3. debugger pauses at partition routing event

Expected: deterministic hit ordering with other breakpoints.

### 11.3 Dark Replay Mismatch Example

Use case: replay event ordering drift.

1. run `debug.compareReplay`
2. mismatch includes `ordering`
3. stepping blocks at mismatch boundary
4. step past with explicit mismatch acknowledgement

Expected: deterministic mismatch domains and deterministic cursor behavior.

### 11.4 Distributed Lineage Example

Use case: inspect partition -> lease -> reconcile -> commit progression.

1. open distributed pane
2. verify lane events appear in deterministic order
3. run distributed replay alignment

Expected: aligned lineage for equivalent runs; deterministic divergence result otherwise.

### 11.5 Error/Recovery Example

Use case: inspect deterministic recovery progression.

1. add error breakpoint (`error_family=E-RUNTIME`)
2. `debug.stepToError`
3. inspect error envelope
4. `debug.stepIn` into recovery handling

Expected: deterministic error stop, deterministic recovery step progression.

## 12. Glossary

- timeline cursor: current event index in debugger session
- replay cursor: alignment cursor against replay chain
- mismatch domain: category of replay/debug divergence
- checkpoint: deterministic boundary where snapshot capture is allowed
- lineage lane: distributed event stream grouped by distributed marker kind
- envelope diff: canonicalized field-by-field comparison of two envelopes
