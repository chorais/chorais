# B3.M1 — Observability Tools Unified Design

## Intake
- Request: produce the B3.M1 observability tools tranche as design-only work.
- Scope: unified design for Trace Viewer v1, Profiler v1, Distributed Execution Visualiser v1, Replay Inspector v1, Determinism Visualiser v1, and Lineage Debugger v1.
- Constraint: no implementation code, only design, governance, and audit artifacts.

## Status
- Completed the unified observability tranche design package.
- Completed six tool-specific design docs.
- Completed six ADRs.
- Updated SIDAS-B and the Path B overview.
- Created the session log entry for the tranche.

## Progress
- Established a shared observability envelope model covering trace, profiling, distributed, replay, determinism, and lineage views.
- Defined a shared UX model with deterministic table/json/ndjson output and canonical filtering/navigation rules.
- Defined a shared CLI model rooted at `chorais trace`, `chorais profile`, `chorais distributed`, `chorais replay`, `chorais determinism`, and `chorais lineage`.
- Added Mermaid diagrams to the unified design doc and each tool design doc.
- Added governance alignment notes for contract-consumptive, non-mutating observability surfaces.

## Test Delta
- No code tests were run; this tranche is design-only.
- Validation is documentation/governance completeness only.

## Artifacts
- docs/design/tranches/release-v1.0-path-b-b3.m1-observability-tools-unified-design.md
- docs/design/tranches/release-v1.0-path-b-b3.m1-trace-viewer-v1-design.md
- docs/design/tranches/release-v1.0-path-b-b3.m1-profiler-v1-design.md
- docs/design/tranches/release-v1.0-path-b-b3.m1-distributed-execution-visualiser-v1-design.md
- docs/design/tranches/release-v1.0-path-b-b3.m1-replay-inspector-v1-design.md
- docs/design/tranches/release-v1.0-path-b-b3.m1-determinism-visualiser-v1-design.md
- docs/design/tranches/release-v1.0-path-b-b3.m1-lineage-debugger-v1-design.md
- docs/adr/0082-trace-viewer-v1.md
- docs/adr/0083-profiler-v1.md
- docs/adr/0084-distributed-execution-visualiser-v1.md
- docs/adr/0085-replay-inspector-v1.md
- docs/adr/0086-determinism-visualiser-v1.md
- docs/adr/0087-lineage-debugger-v1.md
- docs/audit/release-v1.0-path-b-sidas.md
- docs/design/tranches/release-v1.0-path-b-overview.md
