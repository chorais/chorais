# 2026-05-30 - Branch 0 - X13 T2 Provider-Backed Tools Session Log

## Intake
- Task: Implement all Tools Pack v1 provider-backed tools with deterministic, governed, replay-safe runtime envelopes.
- Scope: llm_generate, llm_chat, embed, retrieve, hybrid_search, rerank, chunk, vector_store_query, vector_store_upsert, http_fetch, image_generate, audio_transcribe, calendar_create_event, slack_post_message, github_issue_create.
- Constraints: No scena/protected-core/replay schema drift; enforce provider binding v1 semantics and governed failures.

## Status
- State: Complete.
- Result: Full provider-backed runtime implementation merged with deterministic binding/invocation envelopes, governed error envelopes, and replay metadata coverage.

## Progress
- Added provider-backed runtime module with:
  - strict per-tool schema validation and undeclared argument rejection,
  - deterministic provider resolution behavior,
  - exact capability-class matching (no fallback/escalation),
  - deterministic provider binding envelope (provider_name, provider_version, capability, provider_parameters optional),
  - deterministic tool invocation envelope,
  - success/failure replay sealing payloads including tool_input/tool_output/tool_error and provider identity fields.
- Implemented all 15 provider-backed tools in one executor surface.
- Added provider-backed workspace adapter and registry entry contract (including disabled and capability-mismatch test fixtures).
- Exported new runtime surfaces from runtime package init.
- Added comprehensive golden/dark unit tests through DefaultToolInvoker + DefaultProviderAdapter integration path.

## Test Delta
- Command:
  - /home/calum/dev/chorais/.venv/bin/python -m pytest -q tests/unit/test_provider_backed_tools_x1355.py tests/unit/test_provider_adapter_x544b.py tests/unit/test_tool_invoker_x544a.py tests/unit/test_intrinsic_tools_x1355.py
- Result:
  - 39 passed, 0 failed.
- Verified acceptance focus:
  - deterministic provider binding envelope,
  - deterministic tool invocation envelope,
  - governed failures for provider-not-found, capability-mismatch, provider-disabled, schema errors, and non-200 http,
  - replay sealing metadata captures tool_input/tool_output/tool_error and provider_name/provider_version.
