# 2026-05-30 - Branch 0 - X13 T1 Intrinsic Tools Session Log

## Intake
- Task: Implement all T1 intrinsic tools with deterministic, governed, replay-safe behavior.
- Scope: Runtime implementation + dispatch integration + golden and dark tests.
- Constraints: Preserve existing provider/tool invoker architecture and canonical error semantics.

## Status
- State: Complete.
- Result: Intrinsic tool runtime integrated and validated through targeted regression suites.

## Progress
- Added intrinsic execution and workspace adapter implementation in chorais runtime.
- Wired intrinsic exports into runtime package surface.
- Added canonical error pass-through support in provider adapter for workspace-origin errors.
- Added new golden/dark integration tests that invoke through DefaultToolInvoker.
- Fixed validator bug in intrinsic argument schema checks (empty optional set type mismatch).
- Normalized one assertion to canonical tuple shape for deterministic payload representation.

## Test Delta
- Command:
  - /home/calum/dev/chorais/.venv/bin/python -m pytest -q tests/unit/test_intrinsic_tools_x1355.py tests/unit/test_provider_adapter_x544b.py tests/unit/test_tool_invoker_x544a.py
- Result:
  - 25 passed, 0 failed.
- Coverage intent:
  - Golden paths: file_search, file_read, file_write, json_validate, csv_parse, pdf_extract, docx_extract, sleep, retry, environment_query, process_info.
  - Dark paths: missing files/dirs, decode failure, malformed json, invalid csv, corrupted pdf, invalid retry/rate_limit arguments.
  - Replay checks: asserts tool_input/tool_output/tool_error presence in replay metadata.
