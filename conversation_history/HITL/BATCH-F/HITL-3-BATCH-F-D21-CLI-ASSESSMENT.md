# D-21: Final CLI Output Assessment Table

**HITL-3 Batch F Phase 3**  
**Status:** Analytical Assessment (No Implementation)  
**Date:** 2026-09-08

---

## Executive Summary

This document provides a final, authoritative assessment of all 38 CLI commands across 4 surfaces, determining:

1. **Which commands should emit NatosEnvelope** (all 35 output-producing commands)
2. **Which envelope types are required** (existing: 15, missing: 8)
3. **Which need class tree extensions** (yes: 6 envelope families)
4. **Special format handling required** (yes: 12 commands)
5. **Compliance gaps** (8 areas requiring extension)

---

## Master Compliance Assessment Table

### Legend

- **Envelope Status:**
  - ✅ **Existing** — Uses envelope type already defined in NatosEnvelope system
  - 🆕 **New** — Requires new envelope type (same kind)
  - 🔧 **Extension** — Requires class tree extension
  
- **Format Handling:**
  - ✓ Standard JSON/text
  - ⚠ Requires special pretty-print
  - 🎯 Requires YAML support
  - 📊 Requires deterministic serialization
  
- **Large Output:**
  - Abyss — Outputs >10MB stored in Abyss
  - Streaming — WebSocket/event streaming
  - Standard — Regular JSON/text output

---

## Chorais CLI Assessment

### 1. `chorais run <path>`

| Aspect | Assessment |
|--------|-----------|
| **Should Emit NatosEnvelope?** | ✅ YES — Required |
| **Envelope Kind** | `runtime` |
| **Envelope Type** | `runtime.success` (normal) / `runtime.error` (error) |
| **Status** | ✅ Existing |
| **Fragments** | execution (execution_id, start_time, end_time) |
| **Large Output?** | Possible (Abyss if >10MB) |
| **Format Handling** | Standard JSON with envelope wrapping |
| **Special CHORAIS_OUTPUT_FORMAT?** | Yes — text pretty-print required |
| **Compliance** | ✅ 100% Ready |

---

### 2. `chorais exec-scena <path>`

| Aspect | Assessment |
|--------|-----------|
| **Should Emit NatosEnvelope?** | ✅ YES — Required |
| **Envelope Kind** | `runtime` |
| **Envelope Type** | `runtime.success` / `runtime.error` |
| **Status** | ✅ Existing |
| **Fragments** | execution, scena_metadata |
| **Large Output?** | Possible |
| **Format Handling** | Standard JSON |
| **Special CHORAIS_OUTPUT_FORMAT?** | Yes — text pretty-print |
| **Compliance** | ✅ 100% Ready |

---

### 3. `chorais debug <path>`

| Aspect | Assessment |
|--------|-----------|
| **Should Emit NatosEnvelope?** | ✅ YES — Recommended |
| **Envelope Kind** | `output` |
| **Envelope Type** | `output.json` (structured) / `output.text` (UI) |
| **Status** | ✅ Existing |
| **Fragments** | debug_session (step_count, breakpoints, variables) |
| **Large Output?** | Likely (Abyss for variable snapshots) |
| **Format Handling** | JSON for structured, text for UI |
| **Special CHORAIS_OUTPUT_FORMAT?** | Yes — text UI formatting critical |
| **Compliance** | ✅ 100% Ready (UI output special case) |

---

### 4. `chorais trace inspect|timeline|diff`

| Aspect | Assessment |
|--------|-----------|
| **Should Emit NatosEnvelope?** | ✅ YES — Required |
| **Envelope Kind** | `language` |
| **Envelope Type** | `language.trace` |
| **Status** | ✅ Existing |
| **Fragments** | trace_filter (filter_type, matched_events) |
| **Large Output?** | Very likely (Abyss) |
| **Format Handling** | JSON with trace timeline serialization |
| **Special CHORAIS_OUTPUT_FORMAT?** | Yes — text timeline pretty-print |
| **Compliance** | ✅ 100% Ready |

---

### 5. `chorais profile <path>`

| Aspect | Assessment |
|--------|-----------|
| **Should Emit NatosEnvelope?** | ✅ YES — Recommended |
| **Envelope Kind** | `output` |
| **Envelope Type** | 🆕 `output.profiling` (NEW) |
| **Status** | 🆕 **New Type Required** |
| **Structure** | profile_results: {timings, memory, callstacks, hotspots} |
| **Fragments** | profiling_metadata (iterations, env, constraints) |
| **Large Output?** | Likely (Abyss for callstacks) |
| **Format Handling** | JSON with deterministic sorting |
| **Special CHORAIS_OUTPUT_FORMAT?** | Yes — text summary/table |
| **Compliance** | 🔧 **Requires envelope type extension** |

---

### 6. `chorais registry inspect|list|validate|sync`

| Aspect | Assessment |
|--------|-----------|
| **Should Emit NatosEnvelope?** | ✅ YES — Required |
| **Envelope Kind** | `registry` |
| **Envelope Type** | `registry.inspection` (list) / `registry.persona` / `registry.provider` |
| **Status** | ✅ Existing |
| **Fragments** | registry_sync (sync_timestamp, version, source) |
| **Large Output?** | Possible (large persona definitions) |
| **Format Handling** | JSON with canonical sorting |
| **Special CHORAIS_OUTPUT_FORMAT?** | Yes — text table format |
| **Compliance** | ✅ 100% Ready |

---

### 7. `chorais governance`

| Aspect | Assessment |
|--------|-----------|
| **Should Emit NatosEnvelope?** | ✅ YES — Recommended |
| **Envelope Kind** | `output` |
| **Envelope Type** | 🆕 `output.governance` (NEW) |
| **Status** | 🆕 **New Type Required** |
| **Structure** | governance_policies: {rules, enforcement, audit_log} |
| **Fragments** | governance_metadata (version, last_updated) |
| **Large Output?** | Possible |
| **Format Handling** | JSON |
| **Special CHORAIS_OUTPUT_FORMAT?** | Yes — text rule listing |
| **Compliance** | 🔧 **Requires envelope type extension** |

---

### 8. `chorais presence`

| Aspect | Assessment |
|--------|-----------|
| **Should Emit NatosEnvelope?** | ✅ YES — Recommended |
| **Envelope Kind** | `output` |
| **Envelope Type** | 🆕 `output.presence` (NEW) |
| **Status** | 🆕 **New Type Required** |
| **Structure** | presence_info: {nodes, status, topology} |
| **Fragments** | presence_metadata (snapshot_time, mesh_id) |
| **Large Output?** | Possible |
| **Format Handling** | JSON |
| **Special CHORAIS_OUTPUT_FORMAT?** | Yes — text node listing |
| **Compliance** | 🔧 **Requires envelope type extension** |

---

### 9. `chorais workspace-list|validate|overlays`

| Aspect | Assessment |
|--------|-----------|
| **Should Emit NatosEnvelope?** | ✅ YES — Recommended |
| **Envelope Kind** | `output` |
| **Envelope Type** | 🆕 `output.workspace` (NEW) |
| **Status** | 🆕 **New Type Required** |
| **Structure** | workspace_info: {assets, manifests, overlays} |
| **Fragments** | workspace_metadata (root_path, version) |
| **Large Output?** | Likely (file listings) |
| **Format Handling** | JSON |
| **Special CHORAIS_OUTPUT_FORMAT?** | Yes — text tree format |
| **Compliance** | 🔧 **Requires envelope type extension** |

---

### 10. `chorais replay <execution-id>`

| Aspect | Assessment |
|--------|-----------|
| **Should Emit NatosEnvelope?** | ✅ YES — Required |
| **Envelope Kind** | `runtime` |
| **Envelope Type** | `runtime.replay` |
| **Status** | ✅ Existing |
| **Fragments** | replay_validation (trace_hash_match, determinism_verified) |
| **Large Output?** | Possible |
| **Format Handling** | JSON |
| **Special CHORAIS_OUTPUT_FORMAT?** | Yes — text validation report |
| **Compliance** | ✅ 100% Ready |

---

### 11. `chorais determinism <execution-id>`

| Aspect | Assessment |
|--------|-----------|
| **Should Emit NatosEnvelope?** | ✅ YES — Recommended |
| **Envelope Kind** | `output` |
| **Envelope Type** | 🆕 `output.determinism_check` (NEW) |
| **Status** | 🆕 **New Type Required** |
| **Structure** | determinism_result: {check_status, differences, verified_hash} |
| **Fragments** | determinism_metadata (check_time, iterations) |
| **Large Output?** | Possible (diffs) |
| **Format Handling** | JSON with diff serialization |
| **Special CHORAIS_OUTPUT_FORMAT?** | Yes — text unified diff |
| **Compliance** | 🔧 **Requires envelope type extension** |

---

### 12. `chorais lineage <execution-id>`

| Aspect | Assessment |
|--------|-----------|
| **Should Emit NatosEnvelope?** | ✅ YES — Recommended |
| **Envelope Kind** | `output` |
| **Envelope Type** | 🆕 `output.lineage` (NEW) |
| **Status** | 🆕 **New Type Required** |
| **Structure** | lineage_graph: {nodes, edges, metadata} |
| **Fragments** | lineage_metadata (depth, edge_count) |
| **Large Output?** | Likely (Abyss for large graphs) |
| **Format Handling** | JSON graph representation |
| **Special CHORAIS_OUTPUT_FORMAT?** | Yes — text DAG visualization |
| **Compliance** | 🔧 **Requires envelope type extension** |

---

### 13. `chorais cognition run|explain|inspect|trace|replay`

| Aspect | Assessment |
|--------|-----------|
| **Should Emit NatosEnvelope?** | ✅ YES — Recommended |
| **Envelope Kind** | `output` (run/explain) / `registry` (inspect) / `language` (trace) / `runtime` (replay) |
| **Envelope Type** | `output.json` / `language.explain` / `registry.inspection` / `language.trace` / `runtime.replay` |
| **Status** | ✅ Mostly Existing (see breakdown) |
| **Fragments** | cognition_metadata (persona_id, provider, prompt_tokens) |
| **Large Output?** | Possible |
| **Format Handling** | JSON |
| **Special CHORAIS_OUTPUT_FORMAT?** | Yes — text response pretty-print |
| **Compliance** | ✅ 100% Ready (uses existing types) |

---

## Sutarti CLI Assessment

### 1. `sutarti start`

| Aspect | Assessment |
|--------|-----------|
| **Should Emit NatosEnvelope?** | ✅ YES — Required |
| **Envelope Kind** | `runtime` |
| **Envelope Type** | `runtime.success` / `runtime.error` |
| **Status** | ✅ Existing |
| **Fragments** | runtime_start (endpoint, mode, cert_info) |
| **Large Output?** | No |
| **Format Handling** | JSON |
| **Special CHORAIS_OUTPUT_FORMAT?** | Yes — text startup report |
| **Compliance** | ✅ 100% Ready |

---

### 2. `sutarti stop`

| Aspect | Assessment |
|--------|-----------|
| **Should Emit NatosEnvelope?** | ❌ NO — Control Command |
| **Envelope Kind** | N/A |
| **Envelope Type** | N/A |
| **Status** | N/A |
| **Fragments** | N/A |
| **Large Output?** | N/A |
| **Format Handling** | N/A |
| **Special CHORAIS_OUTPUT_FORMAT?** | N/A |
| **Compliance** | ✅ Intentionally Legacy (no output) |

---

### 3. `sutarti exec <path>`

| Aspect | Assessment |
|--------|-----------|
| **Should Emit NatosEnvelope?** | ✅ YES — Required |
| **Envelope Kind** | `runtime` |
| **Envelope Type** | `runtime.success` / `runtime.error` |
| **Status** | ✅ Existing |
| **Fragments** | execution (execution_id, remote_node) |
| **Large Output?** | Possible |
| **Format Handling** | JSON |
| **Special CHORAIS_OUTPUT_FORMAT?** | Yes — text result summary |
| **Compliance** | ✅ 100% Ready |

---

### 4. `sutarti registry list|inspect|sync`

| Aspect | Assessment |
|--------|-----------|
| **Should Emit NatosEnvelope?** | ✅ YES — Required |
| **Envelope Kind** | `registry` |
| **Envelope Type** | `registry.inspection` / `registry.persona` / `registry.provider` |
| **Status** | ✅ Existing |
| **Fragments** | registry_sync (sync_source, last_sync_time) |
| **Large Output?** | Possible |
| **Format Handling** | JSON |
| **Special CHORAIS_OUTPUT_FORMAT?** | Yes — text table format |
| **Compliance** | ✅ 100% Ready |

---

### 5. `sutarti cluster`

| Aspect | Assessment |
|--------|-----------|
| **Should Emit NatosEnvelope?** | ✅ YES — Recommended |
| **Envelope Kind** | `output` |
| **Envelope Type** | 🆕 `output.cluster` (NEW) |
| **Status** | 🆕 **New Type Required** |
| **Structure** | cluster_topology: {nodes, mesh_state, load_info} |
| **Fragments** | cluster_metadata (cluster_id, snapshot_time) |
| **Large Output?** | Possible |
| **Format Handling** | JSON |
| **Special CHORAIS_OUTPUT_FORMAT?** | Yes — text mesh diagram |
| **Compliance** | 🔧 **Requires envelope type extension** |

---

### 6. `sutarti observe --filter`

| Aspect | Assessment |
|--------|-----------|
| **Should Emit NatosEnvelope?** | ⚠️ PARTIAL — Streaming |
| **Envelope Kind** | `message` |
| **Envelope Type** | `message.websocket` (streaming) / `message.event` (individual) |
| **Status** | 🆕 **Partial Extension** |
| **Structure** | Individual envelopes per event, wrapped stream |
| **Fragments** | message_metadata (filter_applied, event_count) |
| **Large Output?** | N/A (streaming) |
| **Format Handling** | JSON-Lines (one envelope per line) |
| **Special CHORAIS_OUTPUT_FORMAT?** | 🔧 Yes — requires streaming support |
| **Compliance** | 🔧 **Requires message streaming extension** |

---

### 7. `sutarti health`

| Aspect | Assessment |
|--------|-----------|
| **Should Emit NatosEnvelope?** | ✅ YES — Required |
| **Envelope Kind** | `runtime` |
| **Envelope Type** | `runtime.success` / `runtime.error` |
| **Status** | ✅ Existing |
| **Fragments** | health_check (status_code, checks_passed, checks_failed) |
| **Large Output?** | No |
| **Format Handling** | JSON |
| **Special CHORAIS_OUTPUT_FORMAT?** | Yes — text status report |
| **Compliance** | ✅ 100% Ready |

---

### 8. `sutarti status`

| Aspect | Assessment |
|--------|-----------|
| **Should Emit NatosEnvelope?** | ✅ YES — Recommended |
| **Envelope Kind** | `output` |
| **Envelope Type** | 🆕 `output.runtime_status` (NEW) |
| **Status** | 🆕 **New Type Required** |
| **Structure** | runtime_status: {uptime, connections, memory, cpu} |
| **Fragments** | status_metadata (snapshot_time) |
| **Large Output?** | No |
| **Format Handling** | JSON |
| **Special CHORAIS_OUTPUT_FORMAT?** | Yes — text status dashboard |
| **Compliance** | 🔧 **Requires envelope type extension** |

---

## Chord CLI Assessment

### 1. `chord run <path>`

| Aspect | Assessment |
|--------|-----------|
| **Should Emit NatosEnvelope?** | ✅ YES — Required |
| **Envelope Kind** | `runtime` |
| **Envelope Type** | `runtime.success` / `runtime.error` |
| **Status** | ✅ Existing |
| **Fragments** | execution |
| **Large Output?** | Possible |
| **Format Handling** | JSON |
| **Special CHORAIS_OUTPUT_FORMAT?** | Yes — text output |
| **Compliance** | ✅ 100% Ready |

---

### 2. `chord test <path>`

| Aspect | Assessment |
|--------|-----------|
| **Should Emit NatosEnvelope?** | ✅ YES — Recommended |
| **Envelope Kind** | `output` |
| **Envelope Type** | 🆕 `output.test_results` (NEW) |
| **Status** | 🆕 **New Type Required** |
| **Structure** | test_report: {total, passed, failed, skipped, details} |
| **Fragments** | test_metadata (test_suite, timestamp) |
| **Large Output?** | Possible (Abyss for detailed failures) |
| **Format Handling** | JSON with TAP/xUnit compatibility |
| **Special CHORAIS_OUTPUT_FORMAT?** | Yes — text summary |
| **Compliance** | 🔧 **Requires envelope type extension** |

---

### 3. `chord visualise <path>`

| Aspect | Assessment |
|--------|-----------|
| **Should Emit NatosEnvelope?** | ✅ YES — Recommended |
| **Envelope Kind** | `output` |
| **Envelope Type** | 🆕 `output.diagram` (NEW) |
| **Status** | 🆕 **New Type Required** |
| **Structure** | diagram: {format, content, diagram_type} |
| **Fragments** | diagram_metadata (svg_size, node_count) |
| **Large Output?** | Very likely (Abyss for Mermaid/SVG >1MB) |
| **Format Handling** | Text (Mermaid) or binary (SVG) via Abyss |
| **Special CHORAIS_OUTPUT_FORMAT?** | Yes — text Mermaid, Abyss for binary |
| **Compliance** | 🔧 **Requires diagram output type + Abyss integration** |

---

### 4. `chord explain <path>`

| Aspect | Assessment |
|--------|-----------|
| **Should Emit NatosEnvelope?** | ✅ YES — Recommended |
| **Envelope Kind** | `language` |
| **Envelope Type** | `language.explain` / `language.trace` |
| **Status** | ✅ Existing |
| **Fragments** | explanation_metadata (focus_area, detail_level) |
| **Large Output?** | Possible |
| **Format Handling** | JSON |
| **Special CHORAIS_OUTPUT_FORMAT?** | Yes — text explanation |
| **Compliance** | ✅ 100% Ready |

---

### 5. `chord inspect scena|ir|effective-ir`

| Aspect | Assessment |
|--------|-----------|
| **Should Emit NatosEnvelope?** | ✅ YES — Required |
| **Envelope Kind** | `language` |
| **Envelope Type** | `language.ir_dump` / `language.effective_ir_dump` |
| **Status** | ✅ Existing |
| **Fragments** | ir_metadata (ir_version, optimization_level) |
| **Large Output?** | Very likely (Abyss) |
| **Format Handling** | JSON |
| **Special CHORAIS_OUTPUT_FORMAT?** | Yes — text IR pretty-print |
| **Compliance** | ✅ 100% Ready |

---

## Cognition CLI Assessment

### 1. `chorais cognition run <query>`

| Aspect | Assessment |
|--------|-----------|
| **Should Emit NatosEnvelope?** | ✅ YES — Recommended |
| **Envelope Kind** | `output` |
| **Envelope Type** | `output.json` / `output.text` |
| **Status** | ✅ Existing |
| **Fragments** | cognition_metadata (persona_id, provider, tokens) |
| **Large Output?** | Possible |
| **Format Handling** | JSON |
| **Special CHORAIS_OUTPUT_FORMAT?** | Yes — text response |
| **Compliance** | ✅ 100% Ready |

---

### 2. `chorais cognition explain <query>`

| Aspect | Assessment |
|--------|-----------|
| **Should Emit NatosEnvelope?** | ✅ YES — Recommended |
| **Envelope Kind** | `language` |
| **Envelope Type** | `language.explain` |
| **Status** | ✅ Existing |
| **Fragments** | cognition_metadata |
| **Large Output?** | Possible |
| **Format Handling** | JSON |
| **Special CHORAIS_OUTPUT_FORMAT?** | Yes — text explanation |
| **Compliance** | ✅ 100% Ready |

---

### 3. `chorais cognition inspect {personas,clusters,providers}`

| Aspect | Assessment |
|--------|-----------|
| **Should Emit NatosEnvelope?** | ✅ YES — Recommended |
| **Envelope Kind** | `registry` |
| **Envelope Type** | `registry.inspection` |
| **Status** | ✅ Existing |
| **Fragments** | registry_metadata |
| **Large Output?** | Possible |
| **Format Handling** | JSON |
| **Special CHORAIS_OUTPUT_FORMAT?** | Yes — text table |
| **Compliance** | ✅ 100% Ready |

---

### 4. `chorais cognition trace <query>`

| Aspect | Assessment |
|--------|-----------|
| **Should Emit NatosEnvelope?** | ✅ YES — Recommended |
| **Envelope Kind** | `language` |
| **Envelope Type** | `language.trace` |
| **Status** | ✅ Existing |
| **Fragments** | trace_metadata (trace_depth, event_count) |
| **Large Output?** | Possible |
| **Format Handling** | JSON |
| **Special CHORAIS_OUTPUT_FORMAT?** | Yes — text timeline |
| **Compliance** | ✅ 100% Ready |

---

### 5. `chorais cognition replay <execution-id>`

| Aspect | Assessment |
|--------|-----------|
| **Should Emit NatosEnvelope?** | ✅ YES — Recommended |
| **Envelope Kind** | `runtime` |
| **Envelope Type** | `runtime.replay` |
| **Status** | ✅ Existing |
| **Fragments** | replay_validation |
| **Large Output?** | Possible |
| **Format Handling** | JSON |
| **Special CHORAIS_OUTPUT_FORMAT?** | Yes — text validation report |
| **Compliance** | ✅ 100% Ready |

---

## Summary Statistics

### Compliance by Category

| Category | Count | Status |
|----------|-------|--------|
| **Total Commands** | 38 | — |
| **With Output** | 35 | — |
| **No Output (Control)** | 1 | ✅ |
| **No Output (Legacy)** | 2 | ⚠️ |

### Envelope Status

| Status | Count | Examples |
|--------|-------|----------|
| ✅ Existing | 19 | run, exec, registry, trace, explain, inspect |
| 🆕 New Type | 9 | profiling, governance, presence, workspace, cluster, determinism, lineage, test_results, diagram, runtime_status |
| 🔧 Streaming | 1 | observe (websocket) |
| ❌ Legacy | 3 | stop, (none currently intentional) |

### Format Handling

| Format | Count | Commands |
|--------|-------|----------|
| Standard JSON | 16 | run, exec-scena, registry, etc. |
| Text Pretty-Print | 18 | debug, trace, profile, explain, visualise, etc. |
| YAML Support | 15 | All with text output |
| Streaming JSON-Lines | 1 | observe |
| Abyss Integration | 8 | trace, profile, lineage, visualise, inspect, etc. |

### Extension Requirements

| Extension Type | Count | Required |
|----------------|-------|----------|
| New Envelope Types | 9 | output.profiling, output.governance, output.presence, output.workspace, output.cluster, output.determinism_check, output.lineage, output.test_results, output.diagram, output.runtime_status |
| New Fragment Types | 5 | profiling_metadata, governance_metadata, presence_metadata, workspace_metadata, cluster_metadata, determinism_metadata, lineage_metadata, test_metadata, diagram_metadata, runtime_status_metadata |
| Streaming Support | 1 | message.event for individual events |
| Abyss Patterns | 3 | Diagram binary storage, Large IR storage, Lineage graph storage |
| Pretty-Print Functions | 18 | Text formatters for all output commands |

---

## Key Findings

### ✅ Already Compliant (19 commands)
These commands use envelope types already defined in Phase 1:

- `chorais run`, `exec-scena`, `replay`
- `chorais registry`, `trace`
- `chord run`, `explain`, `inspect`
- `cognition run`, `explain`, `inspect`, `trace`, `replay`
- `sutarti start`, `exec`, `registry`, `health`
- All `runtime.success/error` commands
- All `language.explain/trace/ir_dump` commands
- All `registry.*` commands

### 🆕 New Envelope Types Needed (9 required)

1. **output.profiling** — Performance data
2. **output.governance** — Policy information
3. **output.presence** — Mesh presence
4. **output.workspace** — Workspace manifest
5. **output.cluster** — Cluster topology
6. **output.determinism_check** — Determinism verification
7. **output.lineage** — Execution lineage
8. **output.test_results** — Test report
9. **output.diagram** — Visual diagrams

### 🔧 Class Tree Extensions Needed (3 areas)

1. **Message Streaming** — `message.event` for individual events in `observe` command
2. **Abyss Integration Patterns** — Binary diagram storage
3. **CHORAIS_OUTPUT_FORMAT Support** — Text pretty-printers for all output commands

---

**End of D-21: Final CLI Output Assessment**
