# B3.M3 — Observability Tools Unified Implementation

## Intake
- Request: execute B3.M3 full deterministic observability implementation for six tools.
- Scope: full tool logic, deterministic envelope processing, CLI integration, governance documentation updates.
- Constraints: no mutation of scena/IR/evaluator/runtime/debugger semantics, no nondeterminism, no external I/O in analyzers.

## Status
- Completed full implementations for Trace Viewer, Profiler, Distributed Execution Visualiser, Replay Inspector, Determinism Visualiser, and Lineage Debugger.
- Completed deterministic CLI integration for all six commands with envelope and filter support.
- Completed B3.M3 design/governance documentation set and audit updates.

## Progress
- Introduced shared deterministic observability core for normalization, classification, ordering, filtering, rendering, and error envelopes.
- Replaced placeholder tool modules with full envelope-driven logic (timeline/grouping, hotspots/call graph, lane timelines/diffs, replay drift/mismatch, determinism matrices, lineage graph/diff).
- Updated CLI dispatch to parse envelope JSON, optional reference envelopes, and deterministic filter flags.
- Added deterministic error envelopes for invalid observability envelope inputs.

## Test Delta
- Static diagnostics on updated observability and CLI modules returned no errors.
- Python compile checks for observability/CLI modules passed.
- Manual CLI smoke execution succeeded for trace/profile/distributed commands and produced deterministic outputs.

## Artifacts
- docs/design/tranches/release-v1.0-path-b-b3.m3-observability-tools-unified-implementation.md
- chorais/observability/_core.py
- chorais/observability/trace_viewer_v1.py
- chorais/observability/profiler_v1.py
- chorais/observability/distributed_visualiser_v1.py
- chorais/observability/replay_inspector_v1.py
- chorais/observability/determinism_visualiser_v1.py
- chorais/observability/lineage_debugger_v1.py
- chorais/cli/main.py
- docs/adr/0082-trace-viewer-v1.md
- docs/adr/0083-profiler-v1.md
- docs/adr/0084-distributed-execution-visualiser-v1.md
- docs/adr/0085-replay-inspector-v1.md
- docs/adr/0086-determinism-visualiser-v1.md
- docs/adr/0087-lineage-debugger-v1.md
- docs/audit/release-v1.0-path-b-sidas.md
- docs/design/tranches/release-v1.0-path-b-overview.md