# Release v1.0 sutarti.ir.implementation.bootstrap

Category: Sutarti Lane Macro-Tranche Design
Branch: sutarti
Tranche: sutarti.ir.implementation.bootstrap
Theme: implementation
Semantic Name: ir.implementation.bootstrap
Status: Authoritative Draft (Implementation Complete)
Date: 2026-06-01
Authority Order:
- Release v1.0 Governance Charter
- Sutarti Persona Implementation Bootstrap
- Sutarti Persona Implementation Memory
- Sutarti Scena Implementation Bootstrap
- Sutarti Scena Execution Graph Implementation
- Sutarti Engine Execution Contract
- Sutarti Engine Telemetry Contract
- Sutarti Engine Governance Contract
- Sutarti Persona Execution Adapter
- Sutarti Scena Execution Adapter
- Sutarti Telemetry + Exporters + Dashboards + Governance
- Sutarti Distributed + Local Service Execution

## 1. Scope and Non-Goals

This tranche implements deterministic Sutarti IR bootstrap: canonical schema, metadata, validation, registry, safety, verification, deterministic stub mappings, failure envelopes, adapter/engine integration, telemetry, and Golden/Dark/Fastlane validation.

This tranche implements:
- deterministic IR contract and metadata schema
- deterministic IR registry and hash validation
- deterministic IR safety and verification
- deterministic IR -> scena mapping stub
- deterministic IR -> persona mapping stub
- deterministic IR -> execution mapping stub
- deterministic IR failure envelopes
- IR-aware scena/persona/engine integration stubs
- IR telemetry events
- Golden/Dark/Fastlane IR tests

This tranche does not implement:
- nondeterministic IR execution
- parallel IR execution paths
- direct bypass of persona/scena safety or verification
- dynamic IR graph mutation during runtime

## 2. IR Contract Schema

Implemented in:
- sutarti/ir/schema.py

Behavior:
- defines immutable `IRSchema`
- requires `ir_id`, `ir_version`, `ir_type`, `ir_metadata`, `ir_nodes`, `ir_edges`, `ir_payload`, and `ir_visibility`
- canonicalizes and freezes payload, nodes, edges, and metadata
- validates deterministic node and transition shape
- rejects nondeterministic tokens in ids, types, transitions, and payload strings
- computes deterministic `ir_hash`

## 3. IR Metadata Schema

Implemented in:
- sutarti/ir/metadata.py

Behavior:
- defines immutable `IRMetadata`
- requires `ir_description`
- canonicalizes `ir_tags`, `ir_capabilities`, `ir_constraints`, and `ir_telemetry_metadata`
- freezes telemetry metadata into immutable nested mappings

## 4. IR Validation

Implemented in:
- sutarti/ir/validation.py

Behavior:
- validates IR contract integrity through schema + safety + verification
- validates IR execution requests deterministically
- emits stable IR verification errors for malformed requests

## 5. IR Registry

Implemented in:
- sutarti/ir/registry.py

Behavior:
- loads IR definitions from memory and disk
- validates IR contracts before registry admission
- stores deterministic lookup by `ir_id`
- rejects missing or conflicting `ir_id` entries fail-closed
- emits `ir_load` telemetry events

## 6. IR Safety

Implemented in:
- sutarti/ir/safety.py

Behavior:
- enforces deterministic visibility rules
- enforces payload and node token safety
- enforces transition self-loop safety
- enforces persona-call and scena-call compatibility
- fails closed on unsafe operations

## 7. IR Verification

Implemented in:
- sutarti/ir/verification.py

Behavior:
- validates contract hash presence
- validates execution request shape
- delegates safety checks for contract and request integrity
- emits deterministic IR verification errors

## 8. IR Mapping Stubs

Implemented in:
- sutarti/ir/mapping_scena.py
- sutarti/ir/mapping_persona.py
- sutarti/ir/mapping_execution.py

Behavior:
- deterministically converts IR nodes/transitions into scena stub definitions
- deterministically converts IR nodes into persona execution requests
- deterministically converts IR into engine execution payloads
- validates compatibility locally and fail-closed
- emits mapping telemetry events for each stub path

## 9. IR Failure Envelopes

Implemented in:
- sutarti/ir/errors.py

Failure envelopes provided:
- `IRContractError`
- `IRRegistryError`
- `IRSafetyError`
- `IRVerificationError`
- `IRMappingError`
- `IRExecutionError`

Behavior:
- deterministic code/message/details structure
- cross-instance stable because envelopes are derived only from canonical request and contract inputs

## 10. Adapter and Engine Integration

Integrated in:
- sutarti/scena/execution_adapter.py
- sutarti/persona/execution_adapter.py
- sutarti/engine/runtime/state.py
- sutarti/engine/runtime/engine.py
- sutarti/engine/telemetry/runtime.py

Behavior:
- scena execution accepts optional IR request stubs and injects IR metadata into envelopes
- persona execution accepts optional IR request stubs and injects IR metadata into envelopes
- engine bootstrap loads IR registry and IR mappers
- engine route table exposes `ir_to_execution`
- IR route payloads are routed through existing execution semantics rather than a parallel runtime
- telemetry runtime exposes `emit_ir_event`

## 11. IR Telemetry

Implemented through:
- sutarti/ir/registry.py
- sutarti/ir/mapping_scena.py
- sutarti/ir/mapping_persona.py
- sutarti/ir/mapping_execution.py
- sutarti/engine/telemetry/runtime.py

Telemetry events emitted:
- `ir loaded`
- `ir mapped to scena`
- `ir mapped to persona`
- `ir mapped to execution`

## 12. Tests

Implemented tests:
- tests/golden/test_sutarti_ir_bootstrap_golden.py
- tests/unit/test_sutarti_ir_bootstrap_dark.py
- tests/fastlane/test_sutarti_ir_bootstrap_fastlane.py

Golden coverage:
- IR load and hash stability
- IR registry lookup
- IR -> scena mapping stub
- IR -> persona mapping stub
- IR -> execution mapping stub
- scena/persona/engine IR-aware integration
- IR telemetry

Dark coverage:
- invalid IR schema
- invalid IR transitions
- invalid IR nodes
- unsafe IR visibility
- tampered IR hash
- unsafe persona-call execution compatibility

Fastlane coverage:
- minimal IR load
- minimal IR -> scena mapping
- minimal IR -> persona mapping

## 13. Verification

Validation performed:
- `PYTHONPATH=/home/calum/dev/chorais pytest -q tests/golden/test_sutarti_ir_bootstrap_golden.py tests/unit/test_sutarti_ir_bootstrap_dark.py tests/fastlane/test_sutarti_ir_bootstrap_fastlane.py`
- `PYTHONPATH=/home/calum/dev/chorais pytest -q tests/golden/test_sutarti_ir_bootstrap_golden.py tests/unit/test_sutarti_ir_bootstrap_dark.py tests/fastlane/test_sutarti_ir_bootstrap_fastlane.py tests/golden/test_sutarti_scena_execution_graph_golden.py tests/unit/test_sutarti_scena_execution_graph_dark.py tests/fastlane/test_sutarti_scena_execution_graph_fastlane.py tests/golden/test_sutarti_scena_bootstrap_golden.py tests/unit/test_sutarti_scena_bootstrap_dark.py tests/fastlane/test_sutarti_scena_bootstrap_fastlane.py`
- Result: 9 passed, then 34 passed combined with scena regressions

## 14. Determinism and Safety Notes

- IR mappings are stubbed and deterministic
- IR routes reuse the existing execution runtime instead of opening a parallel executor
- IR safety is fail-closed on visibility and compatibility violations
- IR execution metadata is injected into envelopes only after canonical reconstruction
- no random, time-based, or hidden-state IR behavior is introduced
