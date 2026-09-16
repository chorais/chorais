# 2026-05-30 - Branch 0 - X13 T6 Full Test Consolidation & Regression Sweep Session Log

## Intake
- Task: Validate and correct the full X.13.5 Tools Pack v1 tranche through a consolidation and regression sweep.
- Scope: T1 intrinsic tools, T2 provider-backed tools, T3 Tool Invoker, T4 Provider Binding v1, T5 replay sealing integration.
- Constraints: Validation-first only; no implementation unless conformance gaps are found.

## Status
- State: Complete.
- Result: X.13.5 T1-T5 surfaces are validated and green with no further corrective changes required beyond the T5 fixes already applied.
- Full-repo note: capped full-suite sweep exposed unrelated failures outside X.13.5; no T6-scope regressions were found.

## Progress
- Confirmed T1-T5 consolidated regression suite passes end to end, including legacy x544a/x544b coverage.
- Audited envelope stability coverage:
  - intrinsic deterministic metadata assertions
  - provider binding envelope determinism
  - tool invocation envelope determinism
  - binding error typing and canonical error codes
- Audited replay sealing coverage:
  - tool_input/tool_output/tool_error presence
  - provider_name/provider_version capture for provider-backed tools
  - strict replay missing metadata failure
  - strict replay malformed envelope failure
- Audited deterministic ordering coverage:
  - file_search ordering
  - retrieval/hybrid_search/rerank ordering
  - provider selection ordering
  - canonical metadata ordering via canonical JSON assertions
- Audited dark-path coverage:
  - schema errors
  - binding errors
  - malformed provider output
  - replay errors
  - execution errors
  - unknown tool and invalid envelope errors
- No missing T6-scope golden/dark coverage gaps remained after T5 remediation.

## Test Delta
- Targeted consolidated X.13.5 command:
  - /home/calum/dev/chorais/.venv/bin/python -m pytest -q tests/unit/test_intrinsic_tools_x1355.py tests/unit/test_provider_backed_tools_x1355.py tests/unit/test_tool_invoker_x1355.py tests/unit/test_provider_binding_v1_x1355.py tests/unit/test_provider_adapter_x544b.py tests/unit/test_tool_invoker_x544a.py
- Result:
  - 61 passed, 0 failed.
- Runtime suite command:
  - /home/calum/dev/chorais/.venv/bin/python -m pytest -q tests/runtime
- Result:
  - 1 passed, 0 failed.
- Full capped repo sweep provided by user:
  - /home/calum/dev/chorais/.venv/bin/python -m pytest -q tests/unit tests/runtime -p pytest_skip_after_seconds --max-test-seconds=2
- Result:
  - 4595 passed, 83 skipped, 21 failed in 335.93s.
- Failure classification for capped full sweep:
  - All 21 failures were outside X.13.5 T1-T5 surfaces.
  - Affected areas included chorus replay governance, evaluator/scena persistence, pipe discovery/registry identity hashing, workspace registry materialization, registry capability typing, and runtime replay canonicalization.
  - No failures were reported in:
    - tests/unit/test_intrinsic_tools_x1355.py
    - tests/unit/test_provider_backed_tools_x1355.py
    - tests/unit/test_tool_invoker_x1355.py
    - tests/unit/test_provider_binding_v1_x1355.py
    - tests/unit/test_provider_adapter_x544b.py
    - tests/unit/test_tool_invoker_x544a.py
    - tests/runtime
