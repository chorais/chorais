# B3.M1 Observability Tools Unified Design

Category: Tranches
Related: docs/design/tranches/release-v1.0-path-b-b3.1-runtime-debugger-v1-design.md | docs/design/tranches/release-v1.0-path-b-b3.3-debugger-cli-integration-design.md | docs/design/tranches/release-v1.0-path-b-b3.4.split-cli-boundary-audit-command-surface-split-design.md | docs/adr/0080-debugger-cli-integration.md | docs/adr/0081-cli-boundary-split.md | docs/audit/release-v1.0-path-b-sidas.md | docs/design/tranches/release-v1.0-path-b-overview.md | docs/design/diagrams/release-v1.0-path-b-architecture.mmd | ecosystem/runtime-contract-suite/replay-debug/contract.md | ecosystem/runtime-contract-suite/determinism/contract.md | ecosystem/runtime-contract-suite/error-handling/contract.md | ecosystem/runtime-contract-suite/scena-evaluator/contract.md | ecosystem/runtime-contract-suite/evaluator-runtime/contract.md | ecosystem/runtime-contract-suite/runtime-provider/contract.md | ecosystem/runtime-contract-suite/runtime-capability/contract.md | ecosystem/runtime-contract-suite/metadata/contract.md | ecosystem/runtime-contract-suite/governance/contract.md | ecosystem/runtime-contract-suite/persona-enforcement/contract.md
Status: Design Complete (Prompt A)
Lane: B3 - Runtime Tooling and Observability
Date: 2026-05-31
Scope: unified observability envelope model, CLI model, UX model, and macro-tranche design for Trace Viewer, Profiler, Distributed Execution Visualiser, Replay Inspector, Determinism Visualiser, and Lineage Debugger

## 0. Pre-Flight Integration Baseline (Mandatory)

B3.M1 is a macro-tranche design layer that consumes existing runtime and debugger contracts. It does not redefine runtime semantics.

Integrated runtime and debugger foundations:

- Runtime Debugger v1 semantics from B3.1/B3.2
- Debugger CLI integration and split boundary governance from B3.3/B3.4/B3.4.1/B3.4.SPLIT/B3.4.SPLIT-PATCH-v2/B3.4.FIX/B3.4.V-RERUN
- Runtime loop v2, error propagation and recovery v2, scena semantics v2, IR v2, EffectiveIR v2, and compiler pipeline v2 contracts
- replay/debug, determinism, distributed semantics, error-handling, persona enforcement, capability/provider, governance, and metadata contracts
- Sutarti reserved distributed runtime namespace

Governance baseline applied for this macro-tranche:

- Chorais is runtime and observability only.
- Sutarti is the distributed runtime namespace.
- Observability tools are contract-consumptive visualisers/debuggers; they do not mutate runtime semantics.
- No command crosses domain boundaries.
- All outputs must be deterministic and audit-ready.

## 1. Unified Observability Envelope Model

### 1.1 Base Envelope

All observability tools consume a shared base envelope with canonical sections:

- `envelope_type`
- `schema_version`
- `tool_id`
- `tool_version`
- `source_identity`
- `capture_context`
- `metadata`
- `determinism`
- `replay`
- `distributed`
- `lineage`
- `error`
- `extensions`

### 1.2 Trace Envelope

Trace envelopes carry event-stream material:

- `events`
- `cursor`
- `event_groups`
- `event_filters`
- `lane_markers`
- `envelope_inspections`

### 1.3 Profiling Envelope

Profiling envelopes carry execution-analysis material:

- `samples`
- `deterministic_spans`
- `hotspots`
- `call_graph`
- `resource_metrics`
- `sampling_profile`

### 1.4 Distributed Envelope

Distributed envelopes carry Sutarti runtime lineage material:

- `lanes`
- `lane_timeline`
- `lane_diffs`
- `lane_ordering`
- `reconcile_state`
- `partition_lease_commit_markers`

### 1.5 Replay Envelope

Replay envelopes carry alignment/drift material:

- `replay_chain`
- `alignment`
- `drift`
- `mismatch_domains`
- `blocked_boundaries`
- `equivalence_reports`

### 1.6 Determinism Envelope

Determinism envelopes carry canonical surface analysis:

- `ordering_digests`
- `metadata_digests`
- `semantic_digests`
- `transition_vector_digests`
- `drift_marks`
- `stability_matrix`

### 1.7 Lineage Envelope

Lineage envelopes carry graph and diff material:

- `lineage_graph`
- `lineage_edges`
- `lineage_nodes`
- `lineage_diffs`
- `distributed_projections`
- `replay_projections`

## 2. Unified Observability UX Model

### 2.1 Common UX Principles

- deterministic by default
- explicit source-of-truth mapping
- concise human view, complete machine view
- stable help and error contracts
- no hidden state transitions
- canonical ordering across equivalent inputs

### 2.2 Common Output Formats

Supported across all observability tools:

- `table`
- `json`
- `ndjson`

Formatting rules:

- keys sorted canonically
- rows ordered canonically
- null rendered consistently
- no non-deterministic timestamps unless provided by source envelope

### 2.3 Common Filtering Model

Shared filter categories:

- event kind
- stage id
- lane
- domain
- mismatch domain
- severity
- source identity
- metadata path/value

Filters must be composable and deterministic.

### 2.4 Common Navigation Model

Shared navigation actions:

- timeline cursoring
- lane cursoring
- graph expansion/collapse
- diff focus
- envelope drill-down
- replay alignment jump

Navigation must preserve canonical ordering and stable selection identity.

## 3. Unified CLI Model

Canonical observability roots under Chorais:

- `chorais trace`
- `chorais profile`
- `chorais distributed`
- `chorais replay`
- `chorais determinism`
- `chorais lineage`

Canonical command characteristics:

- each tool has `--format table|json|ndjson`
- each tool supports deterministic filtering
- each tool supports deterministic help and introspection surfaces
- each tool exposes stable machine-readable output contracts

## 4. Macro-Tranche Tool Map

### 4.1 Trace Viewer v1

- visualises execution traces emitted by Chorais runtime
- timeline, event stream, and envelope inspection
- trace envelope as source-of-truth

### 4.2 Profiler v1

- deterministic profiling across scena/evaluator/runtime execution
- hotspot and call graph analysis
- profiling envelope as source-of-truth

### 4.3 Distributed Execution Visualiser v1

- visualises distributed execution across Sutarti lanes
- lane timeline and lane diff analysis
- distributed envelope as source-of-truth

### 4.4 Replay Inspector v1

- inspects replay alignment, drift, and mismatch domains
- replay envelope as source-of-truth

### 4.5 Determinism Visualiser v1

- visualises determinism surfaces across scena/evaluator/runtime/distributed
- determinism envelope as source-of-truth

### 4.6 Lineage Debugger v1

- visualises lineage across distributed execution and replay
- lineage graph and lineage diff analysis
- lineage envelope as source-of-truth

## 5. Unified Architecture Diagram

```mermaid
flowchart TD
  subgraph INPUTS["Unified Observability Inputs"]
    T[Trace Envelope]
    P[Profiling Envelope]
    D[Distributed Envelope]
    R[Replay Envelope]
    M[Determinism Envelope]
    L[Lineage Envelope]
  end

  subgraph CORE["Observability Core"]
    B[Base Envelope Canonicaliser]
    F[Filter Engine]
    N[Navigation Engine]
    O[Output Renderer]
  end

  subgraph CLI["Chorais Observability CLI"]
    C1[chorais trace]
    C2[chorais profile]
    C3[chorais distributed]
    C4[chorais replay]
    C5[chorais determinism]
    C6[chorais lineage]
  end

  T --> B
  P --> B
  D --> B
  R --> B
  M --> B
  L --> B
  B --> F --> N --> O --> CLI
  CLI --> C1
  CLI --> C2
  CLI --> C3
  CLI --> C4
  CLI --> C5
  CLI --> C6
```

## 6. Macro-Tranche Governance Boundaries

- no tool mutates runtime state
- no tool bypasses contract-consumptive envelope inspection
- no tool crosses Chord/Chorais/Sutarti boundary lines
- all tools remain deterministic and audit-ready
- all tools align with SIDAS-B and runtime contract suite obligations

## 7. Design Summary

B3.M1 defines the unified observability architecture for six tools with a shared envelope model, shared UX model, shared CLI model, and shared governance constraints. Tool-specific design documents, ADRs, and SIDAS sections refine these rules per tool without introducing implementation code.
