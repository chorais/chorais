# 2026-05-30 - Branch 0 - X13 T5 Provider Binding v1 + Replay Sealing Integration Validation Session Log

## Intake
- Task: Validate and correct conformance for Provider Binding v1 + Replay Sealing integration.
- Mode: Validation-first audit with minimal corrective patching only if concrete gaps are found.
- Scope: T5.1-T5.10 checks for binding/governance determinism, replay metadata contracts, and dark-path behavior.
- Constraints: No scena changes, no protected-core changes, no replay schema redesign.

## Status
- State: Complete.
- Result: Conformance validated with minimal corrective changes applied for three concrete gaps.

## Progress
- Audited runtime and test surfaces for:
  - binding error taxonomy and deterministic binding envelope behavior
  - replay metadata sealing behavior and strict enforcement dark paths
  - malformed provider output governance behavior
- Identified and corrected concrete gaps:
  - Renamed disabled-provider binding error to runtime.binding.provider_disabled.
  - Added strict replay malformed-envelope validation in Tool Invoker (schema_error on malformed replay_metadata when strict mode is enabled).
  - Added malformed provider output governance check for provider-backed Tools Pack IDs (provider_error).
- Preserved legacy generic Tool Invoker behavior by scoping malformed-provider-output enforcement to provider-backed mapped tool IDs only.

## Code Delta
- Updated:
  - chorais/runtime/provider_binding_v1.py
  - chorais/runtime/tool_invoker.py
  - tests/unit/test_provider_backed_tools_x1355.py
  - tests/unit/test_provider_binding_v1_x1355.py
  - tests/unit/test_tool_invoker_x1355.py

## Test Delta
- Command:
  - /home/calum/dev/chorais/.venv/bin/python -m pytest -q tests/unit/test_provider_binding_v1_x1355.py tests/unit/test_tool_invoker_x1355.py tests/unit/test_provider_backed_tools_x1355.py tests/unit/test_intrinsic_tools_x1355.py tests/unit/test_provider_adapter_x544b.py tests/unit/test_tool_invoker_x544a.py
- Result:
  - 61 passed, 0 failed.
- Added dark coverage:
  - provider disabled binding error code contract (runtime.binding.provider_disabled)
  - malformed replay envelope strict-mode schema_error path
  - malformed provider output provider_error path
