# 2026-05-30 - Branch 0 - X13 T3 Tool Invoker Session Log

## Intake
- Task: Implement Tools Pack v1 Tool Invoker as governed, deterministic, replay-safe central tool execution engine.
- Scope: envelope validation, metadata injection, provider-binding integration, dispatch, deterministic output/error envelopes, replay sealing, golden/dark tests.
- Constraints: no scena/replay-schema/protected-core changes.

## Status
- State: Complete.
- Result: Tool Invoker upgraded with envelope entrypoint, schema validation, deterministic metadata injection, governed error typing, replay sealing enforcement hooks, and integrated regression-safe dispatch behavior.

## Progress
- Added mapping envelope entrypoint: invoke_envelope.
- Added envelope validation for required fields and shape errors before dispatch.
- Added request schema enforcement for registered tools and selected argument schemas.
- Added deterministic invocation metadata injection:
  - tool_name
  - tool_version
  - invocation_id (deterministic UUID5)
  - invocation_timestamp (deterministic ISO8601)
- Added replay metadata normalization and replay_sealing_contract population in successful outputs.
- Added governed error typing and metadata fields:
  - error_code
  - error_message
  - error_type (schema_error/provider_error/execution_error)
- Preserved existing runtime flow through ProviderAdapter + GovernanceEnforcer and maintained compatibility with prior T1/T2 test expectations.

## Test Delta
- Command:
  - /home/calum/dev/chorais/.venv/bin/python -m pytest -q tests/unit/test_tool_invoker_x1355.py tests/unit/test_tool_invoker_x544a.py tests/unit/test_provider_backed_tools_x1355.py tests/unit/test_intrinsic_tools_x1355.py tests/unit/test_provider_adapter_x544b.py
- Result:
  - 50 passed, 0 failed.
- Coverage achieved:
  - Golden: valid envelope acceptance, intrinsic dispatch, provider-backed dispatch with provider metadata, deterministic invocation metadata, replay capture.
  - Dark: missing tool_name, undeclared parameter, invalid parameter type, provider not found, capability mismatch, unknown tool, execution exception, replay metadata missing (strict mode).
