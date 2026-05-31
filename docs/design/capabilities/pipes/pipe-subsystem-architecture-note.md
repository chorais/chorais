# Chorais Pipe Subsystem: Architecture Note

Status: authoritative code-derived note  
Date: 2026-05-30  
Scope: runtime pipe registry, discovery/materialization, enforcement, execution semantics, diagnostics, and test contract

## 1) System Boundary

The pipe subsystem is split across three layers:

1. Category contract layer (adapter protocol, context, typed errors): [chorais/pipes/adapter.py](../../../chorais/pipes/adapter.py)
2. Category registry layer (registration, capability metadata, validation, diagnostics): [chorais/pipes/registry.py](../../../chorais/pipes/registry.py)
3. Runtime orchestration layer (discovery/build/hub enforcement + scena execution):
   - [chorais/execution/discovery.py](../../../chorais/execution/discovery.py)
   - [chorais/execution/hub.py](../../../chorais/execution/hub.py)
   - [chorais/runtime/scena_executor.py](../../../chorais/runtime/scena_executor.py)

## 2) Canonical Pipe Contract

### Adapter protocol

The adapter surface is callable input + optional execution context:

- Pipe callable base: [chorais/pipes/adapter.py](../../../chorais/pipes/adapter.py#L53)
- Context payload fields: session_id, trace_id, metadata in [chorais/pipes/adapter.py](../../../chorais/pipes/adapter.py#L45)

### Typed error model

Category-typed failures:

1. PipeNotFoundError
2. PipeGovernanceError
3. PipeSecurityError
4. PipeCompatibilityError

Defined in [chorais/pipes/adapter.py](../../../chorais/pipes/adapter.py#L26).

## 3) Registry Model

### Registry identity and shape

Pipe category registry is implemented by PipeRegistry with category_name pipes and entry category pipe:

- [chorais/pipes/registry.py](../../../chorais/pipes/registry.py#L37)

### Capability contract

PipeCapabilityContract fields:

1. input_schema
2. output_schema
3. supports_streaming
4. side_effects
5. tags

Defined in [chorais/pipes/registry.py](../../../chorais/pipes/registry.py#L23).

### Metadata requirements and diagnostics

PipeRegistry recommends metadata domains security_contract and provenance_contract, and emits X7Bxx-scoped diagnostics for category-local validation paths:

- required domains: [chorais/pipes/registry.py](../../../chorais/pipes/registry.py#L42)
- diagnostic namespace helper: [chorais/pipes/registry.py](../../../chorais/pipes/registry.py#L150)

## 4) Discovery and Ingestion

RuntimeRegistryHubBuilder provides three relevant ingestion modes for pipes:

1. Static manual registration (with_pipe/with_pipe_entry): [chorais/execution/discovery.py](../../../chorais/execution/discovery.py#L952)
2. Manifest ingestion:
   - stdlib manifest: [chorais/execution/discovery.py](../../../chorais/execution/discovery.py#L1243)
   - workspace manifest: [chorais/execution/discovery.py](../../../chorais/execution/discovery.py#L1260)
3. Plugin entry-point discovery via chorus.pipes group in discover()/loader path:
   - discover API: [chorais/execution/discovery.py](../../../chorais/execution/discovery.py#L1707)
   - plugin payload resolver: [chorais/execution/discovery.py](../../../chorais/execution/discovery.py#L578)

### Manifest validation/error codes

Pipe manifest ingestion rejects malformed payloads with explicit diagnostics:

1. X7B90: pipes list missing/invalid
2. X7B91: item not mapping
3. X7B92: missing name/module/factory
4. X7B93: module/factory load failure

See [chorais/execution/discovery.py](../../../chorais/execution/discovery.py#L1279).

### Plugin failure isolation

Plugin load failures are isolated and recorded as X7B98 without aborting full scan:

- [chorais/execution/discovery.py](../../../chorais/execution/discovery.py#L543)

## 5) Precedence and Overlay Semantics

### Default precedence

discover() defaults to static precedence, where existing manual/static registrations are not overridden by discovered entries of the same name:

- [chorais/execution/discovery.py](../../../chorais/execution/discovery.py#L1707)

### Optional dynamic override

override_precedence=dynamic allows discovered entries to override existing entries during discovery merge:

- merge logic: [chorais/execution/discovery.py](../../../chorais/execution/discovery.py#L1779)

### Workspace overlay materialization

Workspace-category pipe entries are materialized into the operational pipe registry during build:

- [chorais/execution/discovery.py](../../../chorais/execution/discovery.py#L2226)

Behavioral expectation for same-name workspace over stdlib override is covered by tests:

- [tests/unit/test_pipe_discovery_x81h.py](../../../tests/unit/test_pipe_discovery_x81h.py#L120)

## 6) Pipe Metadata Construction

Discovery-generated metadata_extensions for pipes includes:

1. governance_contract
2. security_contract
3. provenance_contract
4. federation_contract
5. precedence_contract
6. optional governanceMetadata

Constructed in [chorais/execution/discovery.py](../../../chorais/execution/discovery.py#L2482).

## 7) Hub Enforcement Model

Pipe retrieval through hub applies category-specific governance/security/compatibility checks and raises typed pipe errors.

Enforcement entry points:

1. governance: [chorais/execution/hub.py](../../../chorais/execution/hub.py#L1405)
2. security: [chorais/execution/hub.py](../../../chorais/execution/hub.py#L1466)
3. compatibility: [chorais/execution/hub.py](../../../chorais/execution/hub.py#L1518)

Representative diagnostic codes:

1. Governance: X7B20, X7B21, X7B22
2. Security: X7B30, X7B31, X7B32
3. Compatibility: X7B40, X7B41, X7B42

Validated in [tests/unit/test_pipe_enforcement_x81i.py](../../../tests/unit/test_pipe_enforcement_x81i.py).

## 8) Scena Execution Semantics for Pipes

### Resolution

Node pipe chains resolve each entry into one of:

1. provider-backed pipe
2. memory-backed pipe
3. builtin pipe
4. registered adapter pipe

Resolution path: [chorais/runtime/scena_executor.py](../../../chorais/runtime/scena_executor.py#L628).

### Execution

Pipe chain execution emits trace events pipe_chain_start, pipe_step, pipe_chain_end and records per-step outcomes:

- [chorais/runtime/scena_executor.py](../../../chorais/runtime/scena_executor.py#L1057)

Adapter invocation fallback order:

1. adapter(value, context=PipeContext, **resolved_args)
2. adapter(value, context=PipeContext)
3. adapter(value)

Implemented in [chorais/runtime/scena_executor.py](../../../chorais/runtime/scena_executor.py#L1211).

### Builtin runtime pipes

Builtins are runtime executor primitives, not registry entries:

1. string.strip
2. string.upper
3. string.lower
4. string.concat
5. json.loads
6. json.dumps
7. list.first
8. list.length
9. list.join
10. list.unique

Implementation: [chorais/runtime/scena_executor.py](../../../chorais/runtime/scena_executor.py#L1324) and [chorais/runtime/scena_executor.py](../../../chorais/runtime/scena_executor.py#L1380).

## 9) Snapshot and Provenance Behavior

### Hub snapshots

Runtime and category snapshots are built as stable JSON-serializable payloads and include metadata_extensions/capabilities_contract projection:

- runtime snapshot: [chorais/execution/hub.py](../../../chorais/execution/hub.py#L1893)
- category snapshot projection: [chorais/execution/hub.py](../../../chorais/execution/hub.py#L2004)

### Scena node provenance

Node execution includes pre/post node snapshot IDs and pipe chain provenance in the node provenance payload:

- provenance assembly: [chorais/runtime/scena_executor.py](../../../chorais/runtime/scena_executor.py#L968)
- snapshot refs attachment: [chorais/runtime/scena_executor.py](../../../chorais/runtime/scena_executor.py#L1019)

## 10) Contract Tests

Primary subsystem test suites:

1. Registry contract/integration: [tests/unit/test_pipe_registry_x81g.py](../../../tests/unit/test_pipe_registry_x81g.py)
2. Discovery/overlay/plugin semantics: [tests/unit/test_pipe_discovery_x81h.py](../../../tests/unit/test_pipe_discovery_x81h.py)
3. Governance/security/compatibility enforcement: [tests/unit/test_pipe_enforcement_x81i.py](../../../tests/unit/test_pipe_enforcement_x81i.py)
4. Scena engine golden: [tests/mvp/scena/test_scena_pipe_engine_golden_x114.py](../../../tests/mvp/scena/test_scena_pipe_engine_golden_x114.py)
5. Scena engine dark: [tests/mvp/scena/test_scena_pipe_engine_dark_x114.py](../../../tests/mvp/scena/test_scena_pipe_engine_dark_x114.py)
6. Scena integration golden/dark:
   - [tests/mvp/scena/test_scena_pipe_integration_golden_x114.py](../../../tests/mvp/scena/test_scena_pipe_integration_golden_x114.py)
   - [tests/mvp/scena/test_scena_pipe_integration_dark_x114.py](../../../tests/mvp/scena/test_scena_pipe_integration_dark_x114.py)

Fast-lane validates pipe-path behavior through execution/provenance scenarios in:

- [tests/fastlane/x1011/test_fastlane_x11_execution.py](../../../tests/fastlane/x1011/test_fastlane_x11_execution.py)

## 11) Notes on Checked-in Pipe Assets

Within this repository state, the concrete stdlib/workspace manifest pipe names directly evidenced in tests are fixture names such as text.normalize_whitespace and project.clean_markdown:

- [tests/unit/test_pipe_discovery_x81h.py](../../../tests/unit/test_pipe_discovery_x81h.py#L43)
- [tests/unit/test_pipe_discovery_x81h.py](../../../tests/unit/test_pipe_discovery_x81h.py#L97)

No committed production pipe manifest files were identified under standard_library in the current workspace scan.

## 12) Operational Summary

The pipe subsystem is architected as a category-specific contract and registry with strict typed failure semantics, authoritative metadata/diagnostic plumbing (X7Bxx), layered discovery/materialization, and explicit runtime execution semantics in scena chains. The enforcement boundary lives in hub resolution; transformation behavior lives in runtime execution; metadata provenance and snapshots are first-class outputs.
