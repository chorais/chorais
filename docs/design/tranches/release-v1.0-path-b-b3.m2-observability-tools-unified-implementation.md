# B3.M2 Observability Tools Unified Implementation Skeleton

Category: Tranches
Related: docs/design/tranches/release-v1.0-path-b-b3.m1-observability-tools-unified-design.md | docs/design/tranches/release-v1.0-path-b-b3.m1-trace-viewer-v1-design.md | docs/design/tranches/release-v1.0-path-b-b3.m1-profiler-v1-design.md | docs/design/tranches/release-v1.0-path-b-b3.m1-distributed-execution-visualiser-v1-design.md | docs/design/tranches/release-v1.0-path-b-b3.m1-replay-inspector-v1-design.md | docs/design/tranches/release-v1.0-path-b-b3.m1-determinism-visualiser-v1-design.md | docs/design/tranches/release-v1.0-path-b-b3.m1-lineage-debugger-v1-design.md | docs/adr/0082-trace-viewer-v1.md | docs/adr/0083-profiler-v1.md | docs/adr/0084-distributed-execution-visualiser-v1.md | docs/adr/0085-replay-inspector-v1.md | docs/adr/0086-determinism-visualiser-v1.md | docs/adr/0087-lineage-debugger-v1.md | docs/audit/release-v1.0-path-b-sidas.md | docs/design/tranches/release-v1.0-path-b-overview.md
Status: Implementation Skeleton Complete (Prompt B)
Lane: B3 - Runtime Tooling and Observability
Date: 2026-05-31
Scope: module scaffolding, deterministic placeholder implementations, CLI dispatcher wiring, documentation alignment, governance updates

## Purpose

B3.M2 implements the first code skeleton for the observability tool family defined in B3.M1. The tranche introduces importable tool classes, deterministic placeholder payloads, and CLI dispatcher wiring without adding any real observability logic.

## Scope

This tranche covers six tool skeletons:

- Trace Viewer v1
- Profiler v1
- Distributed Execution Visualiser v1
- Replay Inspector v1
- Determinism Visualiser v1
- Lineage Debugger v1

The tranche also covers:

- `chorais/observability/__init__.py`
- `chorais/observability/trace_viewer_v1.py`
- `chorais/observability/profiler_v1.py`
- `chorais/observability/distributed_visualiser_v1.py`
- `chorais/observability/replay_inspector_v1.py`
- `chorais/observability/determinism_visualiser_v1.py`
- `chorais/observability/lineage_debugger_v1.py`
- `chorais/cli/main.py` dispatcher wiring for the six observability commands

## Module Structure

Each module contains a single public class with deterministic placeholder behaviour:

- `TraceViewerV1`
- `ProfilerV1`
- `DistributedVisualiserV1`
- `ReplayInspectorV1`
- `DeterminismVisualiserV1`
- `LineageDebuggerV1`

Each class exposes deterministic placeholder payload rendering with the same fields:

- `tool`
- `status`
- `message`
- `version`

## CLI Integration Summary

The Chorais runtime CLI now accepts the following observability roots:

- `chorais trace`
- `chorais profile`
- `chorais distributed`
- `chorais replay`
- `chorais determinism`
- `chorais lineage`

Each command:

- instantiates the corresponding skeleton class
- returns a deterministic placeholder payload
- supports `--format json|table|ndjson`
- supports `--help`
- exits with code `0`

## Determinism Guarantees

- placeholder payload keys are fixed
- placeholder messages are fixed per tool
- JSON output uses canonical key ordering
- NDJSON output uses a single canonical line per payload
- table output uses a stable column order
- no runtime-randomized identifiers are generated
- no external services, filesystem reads, or nondeterministic inputs are used by the skeleton classes

## Non-Goals

- no scena/evaluator/runtime logic
- no distributed semantics implementation
- no replay, drift, or lineage computation
- no profiling or trace capture logic
- no external I/O beyond CLI presentation of placeholder output

## Acceptance Criteria

- all six modules are importable
- each module exposes the required class name
- each command prints deterministic placeholder output
- each command accepts `--format` and `--help`
- no implementation logic is introduced beyond scaffolding
- governance docs, SIDAS-B, and the Path B overview are updated
