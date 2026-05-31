# Observability Tools Guide

Category: User Guide
Related: docs/design/tranches/release-v1.0-path-b-b3.m1-observability-tools-unified-design.md | docs/design/tranches/release-v1.0-path-b-b3.m2-observability-tools-unified-implementation.md | docs/design/tranches/release-v1.0-path-b-b3.m3-observability-tools-unified-implementation.md | docs/adr/0082-trace-viewer-v1.md | docs/adr/0083-profiler-v1.md | docs/adr/0084-distributed-execution-visualiser-v1.md | docs/adr/0085-replay-inspector-v1.md | docs/adr/0086-determinism-visualiser-v1.md | docs/adr/0087-lineage-debugger-v1.md
Audience: Developers and operators using Chorais observability surfaces
Date: 2026-05-31

## 1. Overview of the Observability Suite

The Path B observability suite provides deterministic analysis surfaces for runtime envelopes under the `chorais` CLI root:

- `chorais trace`
- `chorais profile`
- `chorais distributed`
- `chorais replay`
- `chorais determinism`
- `chorais lineage`

The suite is contract-consumptive and non-mutating:

- no scena/IR/EffectiveIR mutation
- no evaluator/provider/runtime-loop mutation
- no debugger semantic mutation
- no external I/O in analyzers beyond stdout/stderr output

## 2. Unified Envelope Model

All tools consume JSON object envelopes.

Shared top-level output shape includes:

- `tool`
- `status`
- `version`
- `columns`
- `rows`
- `summary`

Optional comparison path:

- `--reference-envelope '<json-object>'`

Invalid envelope payloads (invalid JSON or non-object JSON) produce deterministic error envelopes with:

- `status = error`
- stable `details.error_code = chorais.observability.invalid_envelope`
- stable row ordering: tool, status, message, details

## 3. Unified UX Model

All tools support deterministic rendering modes:

- `--format json`
- `--format table`
- `--format ndjson`

All tools support deterministic filtering model (tool-relevant fields):

- `--domain`
- `--kind`
- `--name`
- `--lane`
- `--mismatch-domain`
- `--error`

## 4. Unified CLI Model

General usage pattern:

```bash
chorais <tool> '<envelope-json-object>' [--reference-envelope '<reference-json-object>'] [filters...] --format json|table|ndjson
```

Trace Viewer supports both direct-form and subcommand forms:

```bash
chorais trace '<trace-envelope-json-object>' [filters...] --format json|table|ndjson
```

```bash
chorais trace <timeline|stream|inspect|filter> '<trace-envelope-json-object>' [filters...] --format json|table|ndjson
```

Direct-form invocation defaults to `timeline`.

Trace subcommands:

```bash
chorais trace timeline
chorais trace stream
chorais trace inspect
chorais trace filter
```

Invalid flag behavior:

- argparse exits with code `2`
- deterministic error text includes `unrecognized arguments`

## 5. Trace Viewer v1

### Purpose

Deterministic event timeline and grouping analysis for trace-like envelopes.

### Input Envelope Schema (Practical)

- required envelope fields:
	- `envelope_type` (must be `trace`)
	- `schema_version`
	- `events`
	- `cursor`
	- `metadata`
	- `determinism`
	- `replay`
	- `distributed`
- `events` (or `trace_events` / `records`) array
- required event fields: `timestamp`, `domain`, `index`, `kind`, `message`
- optional event fields include: `name`, `error`, `stage_id`, `source_identity`, `severity`, `lane_marker`, `metadata`

### CLI Usage

```bash
chorais trace '{"envelope_type":"trace","schema_version":"1.0","events":[{"timestamp":1,"domain":"runtime","index":1,"kind":"tick","message":"ok"}],"cursor":{},"metadata":{},"determinism":{},"replay":{},"distributed":{}}' --format json
chorais trace timeline '{"envelope_type":"trace","schema_version":"1.0","events":[{"timestamp":1,"domain":"runtime","index":1,"kind":"tick","message":"ok"}],"cursor":{},"metadata":{},"determinism":{},"replay":{},"distributed":{}}' --format json
```

### Flags and Filtering

- `--domain runtime`
- `--kind tick`
- `--stage-id stage-a`
- `--source-identity runtime.loop`
- `--severity info`
- `--lane partition`
- `--metadata-path trace.segment`
- `--metadata-value alpha`
- `--error`

### Examples

```bash
chorais trace '{"envelope_type":"trace","schema_version":"1.0","events":[{"timestamp":1,"domain":"runtime","index":1,"kind":"tick","message":"ok"}],"cursor":{},"metadata":{},"determinism":{},"replay":{},"distributed":{}}' --format json
chorais trace timeline '{"envelope_type":"trace","schema_version":"1.0","events":[{"timestamp":1,"domain":"runtime","index":1,"kind":"tick","message":"ok"}],"cursor":{},"metadata":{},"determinism":{},"replay":{},"distributed":{}}' --format json
chorais trace stream '{"envelope_type":"trace","schema_version":"1.0","events":[{"timestamp":1,"domain":"runtime","index":1,"kind":"tick","message":"ok","stage_id":"stage-a","source_identity":"runtime.loop","severity":"info"}],"cursor":{},"metadata":{},"determinism":{},"replay":{},"distributed":{}}' --format table
chorais trace inspect '{"envelope_type":"trace","schema_version":"1.0","events":[{"timestamp":1,"domain":"runtime","index":1,"kind":"tick","message":"ok"}],"cursor":{},"metadata":{},"determinism":{},"replay":{},"distributed":{}}' --format json
chorais trace filter '{"envelope_type":"trace","schema_version":"1.0","events":[{"timestamp":1,"domain":"runtime","index":1,"kind":"tick","message":"ok","metadata":{"trace":{"segment":"alpha"}}}],"cursor":{},"metadata":{},"determinism":{},"replay":{},"distributed":{}}' --metadata-path trace.segment --metadata-value alpha --format ndjson
```

### Timeline and Classification

- deterministic ordering uses: timestamp asc, canonical domain rank, then index asc
- deterministic grouping by domain
- deterministic schema-aware envelope inspection block

### Required Envelope Fields

Each trace envelope must include all required fields:

- `envelope_type` (must be `trace`)
- `schema_version`
- `events`
- `cursor`
- `metadata`
- `determinism`
- `replay`
- `distributed`

Missing or invalid required envelope fields produce deterministic error envelopes.

### Required Event Fields

Each trace event must include all required fields:

- `timestamp`
- `domain`
- `index`
- `kind`
- `message`

Optional event fields include:

- `name`
- `error`
- `stage_id`
- `source_identity`
- `severity`
- `lane_marker`
- `metadata`

Missing required fields produce deterministic error envelopes.

### Deterministic Behavior Guarantees

- stable ordering across equivalent inputs
- stable grouping and inspection keys
- stable render outputs for each format

### Error/Recovery Workflow

- fix malformed JSON or pass an object payload
- re-run command with `--format json` for machine-readable diagnostics

## 6. Profiler v1

### Purpose

Deterministic hotspot, call-graph, and step aggregation analysis from profiling envelopes.

### Input Envelope Schema (Practical)

- `samples` (or `spans` / `steps` / `records` / `calls`) array
- each item may contain: `domain`, `name`, `cost`, `count`, `parent`, `kind`

### CLI Usage

```bash
chorais profile '{"samples":[{"domain":"runtime","name":"run","cost":3.0},{"domain":"evaluator","name":"eval","cost":5.0,"parent":"run"}]}' --format json
```

### Flags and Filtering

- `--domain evaluator`
- `--kind step`
- `--name eval`

### Examples

```bash
chorais profile '{"samples":[{"domain":"runtime","name":"run","cost":3.0}]}' --format json
chorais profile '{"samples":[{"domain":"runtime","name":"run","cost":3.0}]}' --format table
chorais profile '{"samples":[{"domain":"runtime","name":"run","cost":3.0}]}' --format ndjson
```

### Drift/Mismatch Interpretation

- hotspot cost drift is visible through changed sorted hotspot rows
- domain aggregation differences are visible in `step_aggregation`

### Deterministic Behavior Guarantees

- hotspot ordering: descending cost then deterministic lexical tie-breaks
- deterministic node/edge ordering in call graph

### Error/Recovery Workflow

- correct non-object or malformed JSON inputs
- normalize numeric cost fields when interoperating with external producers

## 7. Distributed Execution Visualiser v1

### Purpose

Deterministic lane timeline and lane-diff analysis for distributed envelope projections.

### Input Envelope Schema (Practical)

- `events` (or `lanes` / `records`) array
- each item may contain: `lane`, `event_id`, `timestamp`, `index`, `kind`, `message`

### CLI Usage

```bash
chorais distributed '{"events":[{"lane":"partition","event_id":"p1","timestamp":1},{"lane":"commit","event_id":"c1","timestamp":2}]}' --format json
```

### Flags and Filtering

- `--lane partition`
- `--kind event`
- `--name event-name`

### Examples

```bash
chorais distributed '{"events":[{"lane":"partition","event_id":"p1","timestamp":1}]}' --format json
chorais distributed '{"events":[{"lane":"partition","event_id":"p1","timestamp":1}]}' --format table
chorais distributed '{"events":[{"lane":"partition","event_id":"p1","timestamp":1}]}' --format ndjson
```

### Timeline and Lane Interpretation

- canonical lane ordering: partition, lease, commit, reconcile, replay_collector, distributed_error_reconcile
- deterministic event ordering within lane timeline
- optional reference envelope enables deterministic lane diffs

### Deterministic Behavior Guarantees

- stable lane ordering and lane diff row ordering
- stable summary counts and event-id sequence projections

### Error/Recovery Workflow

- validate lane/event payload shape
- use `--format json` to inspect lane diff details during drift triage

## 8. Replay Inspector v1

### Purpose

Deterministic replay alignment and drift/mismatch-domain analysis.

### Input Envelope Schema (Practical)

- `replay_chain` (or `events` / `records`) array
- each entry may contain: `position`, `domain`, `expected`, `actual`, `mismatch_domain`, `status`

### CLI Usage

```bash
chorais replay '{"replay_chain":[{"position":0,"domain":"runtime","expected":"a","actual":"a"},{"position":1,"domain":"runtime","expected":"b","actual":"c"}]}' --format json
```

### Flags and Filtering

- `--domain runtime`
- `--mismatch-domain metadata`
- `--name step-name`
- `--error`

### Examples

```bash
chorais replay '{"replay_chain":[{"position":0,"domain":"runtime","expected":"a","actual":"a"}]}' --format json
chorais replay '{"replay_chain":[{"position":0,"domain":"runtime","expected":"a","actual":"a"}]}' --format table
chorais replay '{"replay_chain":[{"position":0,"domain":"runtime","expected":"a","actual":"a"}]}' --format ndjson
```

### Drift and Mismatch Interpretation

- `status=aligned` means deterministic replay equivalence at entry scope
- `status=drift` means mismatch in expected/actual or reference comparison
- mismatch-domain ordering is deterministic in mismatch views

### Deterministic Behavior Guarantees

- stable row ordering for both alignment and mismatch paths
- stable mismatch classification surfaces across equivalent envelopes

### Error/Recovery Workflow

- correct malformed or non-object JSON first
- inspect mismatch domains in `json` mode, then narrow with `--mismatch-domain`

## 9. Determinism Visualiser v1

### Purpose

Deterministic visualization of domain stability/drift from determinism envelopes.

### Input Envelope Schema (Practical)

- `domains` (or `checks` / `comparisons` / `digests`) array
- each entry may contain: `domain`, `observed`, `reference`, `digest`, `status`

### CLI Usage

```bash
chorais determinism '{"domains":[{"domain":"runtime","observed":"x","reference":"x","digest":"d1"}]}' --format json
```

### Flags and Filtering

- `--domain runtime`
- `--name digest-check`
- `--error`

### Examples

```bash
chorais determinism '{"domains":[{"domain":"runtime","observed":"x","reference":"x","digest":"d1"}]}' --format json
chorais determinism '{"domains":[{"domain":"runtime","observed":"x","reference":"x","digest":"d1"}]}' --format table
chorais determinism '{"domains":[{"domain":"runtime","observed":"x","reference":"x","digest":"d1"}]}' --format ndjson
```

### Drift/Mismatch Interpretation

- `status=stable` and `stable=true` indicate deterministic equivalence
- `status=drift` and `stable=false` indicate deterministic mismatch at domain entry level

### Deterministic Behavior Guarantees

- canonical domain ordering and tie-breaks
- stable status derivation from observed/reference values

### Error/Recovery Workflow

- use reference envelope when baseline values are external
- use `--domain` to isolate drift domains for remediation

## 10. Lineage Debugger v1

### Purpose

Deterministic lineage graph and diff analysis over node/edge envelope projections.

### Input Envelope Schema (Practical)

- `nodes` array and `edges` array (or `lineage_graph.nodes` / `lineage_graph.edges`)
- node fields may include: `id`, `domain`, `name`, `kind`
- edge fields may include: `id`, `source`, `target`, `kind`

### CLI Usage

```bash
chorais lineage '{"nodes":[{"id":"n1","domain":"scena"},{"id":"n2","domain":"runtime"}],"edges":[{"id":"e1","source":"n1","target":"n2","kind":"flow"}]}' --format json
```

### Flags and Filtering

- `--domain scena`
- `--kind flow`
- `--name node-name`

### Examples

```bash
chorais lineage '{"nodes":[{"id":"n1","domain":"scena"}],"edges":[]}' --format json
chorais lineage '{"nodes":[{"id":"n1","domain":"scena"}],"edges":[]}' --format table
chorais lineage '{"nodes":[{"id":"n1","domain":"scena"}],"edges":[]}' --format ndjson
```

### Lineage/Graph Interpretation

- graph rows are deterministic and node-first
- optional reference envelope produces deterministic `missing_from_reference` diff rows

### Deterministic Behavior Guarantees

- deterministic node and edge ordering
- deterministic diff row ordering and states

### Error/Recovery Workflow

- ensure envelope is valid JSON object
- if diff is unexpectedly large, add a targeted `--reference-envelope` and narrow filters
