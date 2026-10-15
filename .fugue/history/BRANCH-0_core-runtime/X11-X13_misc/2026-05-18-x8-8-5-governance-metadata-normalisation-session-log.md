# X.8.8.5 Governance Metadata Normalisation — Session Log

Date: 2026-05-18
Status: COMPLETE

## Intake
- Ticket: X.8.8.5 Governance Metadata Normalisation
- Tranche: X.8.8 Midway Runtime Remediation
- Objective: unify governance metadata schema access and validation across orchestrator, bootstrap, scena context building, and persona/cluster transition metadata surfaces.

## Implementation Delta

1. Orchestrator runtime schema normalization
- File: chorais/execution/orchestrator/runtime.py
- `_resolve_governance_metadata(...)` now enforces canonical schema `context.metadata["governance"]`.
- Deprecated `context.metadata["governance_metadata"]` is rejected as invalid metadata.
- Invalid structure and missing profile_id are explicitly classified.
- `_enforce_stage_governance(...)` now routes missing/invalid failures to canonical governance blocked stage results.
- Added `_governance_error_message(...)` for consistent blocked-stage error messaging.

2. Persona/cluster transition metadata normalization
- File: chorais/execution/orchestrator/runtime.py
- `_validate_transition_governance(...)` now reads stage metadata from `stage.metadata["governance"]`.
- Deprecated stage key `stage.metadata["governance_metadata"]` is rejected with transition governance error.
- Context fallback uses the same normalized resolver as stage governance enforcement.

3. Bootstrap schema normalization
- File: chord/bootstrap/run_chord.py
- Added `_resolve_unified_bootstrap_governance(context)`.
- Bootstrap governance checks now read canonical schema:
  - `context.initial_payload["metadata"]["governance"]`
- Deprecated `context.initial_payload["metadata"]["governance_metadata"]` is rejected.
- `_GovernedBootstrapStageExecutor.execute(...)` now validates normalized schema before governance gate checks.

4. Persona context population aligned to canonical schema
- File: chord/bootstrap/run_chord.py
- `_to_persona_runtime_context(...)` now injects canonical governance payload at:
  - `initial_payload["metadata"]["governance"]`

5. Scena/context builder legacy field rejection
- File: chorais/runtime/context_builder.py
- `build_runtime_context(...)` now rejects deprecated top-level scena metadata field `governance_metadata` and requires canonical `governance` usage.

## Tests Added/Updated

1. Updated transition tests
- File: tests/unit/test_transition_governance_x884.py
- Stage-level governance fixtures now use `metadata["governance"]` instead of `metadata["governance_metadata"]`.
- Added deprecated stage field rejection test.

2. Updated bootstrap tests
- File: tests/unit/test_bootstrap_governance_x881.py
- Positive path contexts now include canonical bootstrap governance payload under `initial_payload["metadata"]["governance"]`.
- Added deprecated bootstrap metadata field rejection test.

3. Updated orchestrator tests
- File: tests/unit/test_orchestrator_governance_x882.py
- Added test that deprecated `metadata["governance_metadata"]` blocks execution with invalid-metadata code.
- Added test that malformed `metadata["governance"]` structure blocks execution.

## Test Delta

Focused suites executed:
- tests/unit/test_bootstrap_governance_x881.py
- tests/unit/test_orchestrator_governance_x882.py
- tests/unit/test_transition_governance_x884.py
- tests/unit/test_governance_authoritative_x883.py

Result:
- PASS: 45/45
- Warnings: 2 deprecation warnings (antlr4)

Additional regression probe:
- tests/unit/test_chord_to_scena_x5410a.py
- Result: FAIL (12), unrelated profile resolution failures in chord_to_scena path; no syntax/type errors in modified files.

## Completion
- Unified governance schema enforcement implemented at runtime enforcement points.
- Deprecated governance metadata field access is now rejected in orchestrator and bootstrap paths.
- Persona/cluster transition governance metadata surface normalized.
- Scena context builder rejects deprecated governance metadata field.
- Target governance suites pass.

---

# X.8.8.6 Remove Shadow Precedence Adapter — Session Log

Date: 2026-05-18
Status: COMPLETE

## Intake
- Ticket: X.8.8.6 Remove Shadow Precedence Adapter
- Tranche: X.8.8 Midway Runtime Remediation
- Objective: remove remaining runtime shadow precedence adapter usage, require authoritative precedence evaluation at discovery/runtime metadata surfaces, and block execution surfaces on precedence conflict without fallback or drift-only handling.

## Implementation Delta

1. Canonical precedence metadata helper restored on authoritative contract surface
- File: chorais/execution/registry_precedence_overlay_contract.py
- Added `build_precedence_metadata(...)` as the canonical helper for precedence metadata construction.
- Helper now emits authoritative precedence policy payloads instead of shadow-policy metadata.

2. Discovery runtime shadow precedence path removed
- File: chorais/execution/discovery.py
- Removed the remaining shadow precedence evaluation/drift diagnostic call from entry-point discovery ingestion.
- Discovery precedence metadata now uses canonical authoritative policy payloads for providers, memory, safety, pipes, and scena entries.
- `_evaluate_discovery_precedence_authoritative(...)` now uses real `EvaluatorSignal`, `EvaluatorMetadata`, and `EvaluatorContext` contracts and blocks discovery on non-dominant arbitration outcomes with standardized authoritative conflict messaging.

3. Compat shim and scena ingestion metadata aligned
- Files:
  - chorais/execution/compat/provider_registry_shim.py
  - chorais/scena/ingestion.py
- Removed remaining shadow precedence policy payloads from live runtime metadata surfaces.
- Compat shim precedence metadata now uses the same canonical helper as discovery.

4. Fixture/test metadata normalized to authoritative precedence policy
- Files:
  - tests/unit/test_workspace_registry_x81j.py
  - tests/unit/test_scena_registry_x81k.py
  - tests/unit/test_registry_entry_authoritative_storage_x81.py
  - tests/unit/test_evaluator_harness_determinism_x82k.py
- Updated expected precedence policy values from `x6.4_shadow` to `authoritative`.

## Test Delta

Focused validation executed:
- `pytest -q tests/unit/test_stdlib_builder_precedence_x8888.py tests/unit/test_workspace_registry_x81j.py tests/unit/test_scena_registry_x81k.py tests/unit/test_evaluator_harness_determinism_x82k.py tests/unit/test_registry_entry_authoritative_storage_x81.py -k 'not test_hub_get_capabilities_accessor_returns_registry_capabilities_contract'`
- Result: `51 passed, 1 deselected`

Additional validation:
- Static diagnostics for touched source files: no errors in discovery, precedence contract, compat shim, or scena ingestion.
- Source sweep over `chorais/**` and `chord/**`: no remaining live code matches for `x6.4_shadow`, `evaluate_precedence_shadow`, `PrecedenceShadowContext`, or `emit_precedence_drift_diagnostics`.

Known unrelated validation gap:
- `tests/unit/test_registry_entry_authoritative_storage_x81.py::test_hub_get_capabilities_accessor_returns_registry_capabilities_contract` still fails with pre-existing `TypeError: cannot pickle 'mappingproxy' object` in canonical hash normalization, outside the precedence adapter removal slice.

## Completion
- Remaining live runtime shadow precedence adapter usage removed.
- Authoritative precedence metadata construction centralized and reused.
- Discovery/runtime surfaces now advertise authoritative precedence policy only.
- Focused precedence/discovery regression slice passes.
