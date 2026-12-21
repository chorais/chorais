# WS-7 X7T Stage-Identity Fixture Correction — Evidence Record 01

Instrument: AUTHORITY-CHORAIS-MVP-ER-01-WS7-X7T-STAGE-IDENTITY-FIXTURE-CORRECTION-01
Authority: figurativelycthulhu · Executor: Zed · Date: 2026-12-21
Scope: single-fixture correction authority; NO product-source change.

## Starting baseline

- HEAD `f74e5b1e` (pre-W7-M6 regression appends). Working tree: instruments untracked; scratch excluded.
- Original failure reproduced immediately before correction (AC01):
  `pytest tests/unit/test_tool_invocation_convergence_x7t.py::TestT2FailureProjection -q` → **1 failed, 3 passed**;
  failure = `ValueError: error-termination record field 'stage_id' must be a non-empty string, got ''`
  at `chorais/runtime/accepted_output_journal.py:406` — the W7-M3 non-fabrication guard firing correctly.
- Prior baseline evidence: `WS7-PRE-M6-REGRESSION/full-unit-sweep-pytest.txt` (failing node id recorded), pre-existence verified at `83c86853`/`8cf74647` during the MVP-R2 session.

## Correction applied (exactly per instrument §17)

- File: `tests/unit/test_tool_invocation_convergence_x7t.py`
- Location: `TestT2FailureProjection._invoke` helper (request construction, line 224)
- Change: `ToolInvocationRequest(tool_id="t1", provider_id="provider.alpha", call_kind="tool", persona_id="persona-1")` → same arguments **plus `stage_id="s1"`** — the canonical stage identity already supplied positionally to `executor._invoke_tool(request, context, state, "s1")` and via `RuntimeState(current_stage_id="s1")`.
- No other argument, assertion, skip, deselection, or file touched.

## Changed test digest (§19 recording direction)

- `tests/unit/test_tool_invocation_convergence_x7t.py` SHA-256 **after** correction:
  `397738facda10328ae43ec7fd416ad5909a1a62d52b0a501336460379756f219`

## X7T-AC01..AC08 — 8/8 PASS

| Gate | Evidence |
|---|---|
| AC01 | Original failure reproduced pre-correction (above); baseline artifact preserved |
| AC02 | Exact fixture location verified: `TestT2FailureProjection._invoke`, line 224 |
| AC03 | Canonical `"s1"` verified: positional arg to `_invoke_tool` + `RuntimeState.current_stage_id="s1"` |
| AC04 | Request stage identity corrected: `stage_id="s1"` added |
| AC05 | Original assertions preserved: single-argument diff only (`git diff` shows one line) |
| AC06 | Targeted x7t suite: **48 passed** (`tests/unit/test_tool_invocation_convergence_x7t.py`) |
| AC07 | W7-M3 population: **52 passed** (`tests/unit/test_ws7_m3_error_propagation.py`), incl. 6 negative-path tests via `-k` selection; mandatory safeguard `test_f23_missing_required_identity_fails` (line 857) asserts `assertRaises(ValueError)` for empty `stage_id` — genuinely missing mandatory identity still fails closed |
| AC08 | Zero product-source change (git status: only the fixture modified); XM8 manifest `tests/fixtures/mvp/lockdown_manifest.json` SHA-256 `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b` unchanged; lockdown re-run shows exactly the 16 previously attributed subfailures (14 WS-7 + persona_executor + institutional_provenance from W7-M5) — zero new drift |

## Boundaries honoured

- No product-source change; no `ErrorTerminationRecord` contract change; the non-empty stage-identity guard untouched and still exercised by AC07.
- No fabricated identity: `"s1"` is the fixture's own pre-existing canonical stage identity, per instrument §17.
- No test skip or deselection; no unrelated fixture modification; no XM8 manifest change; no M7 pin correction; no remote push.

## Residual

- The production-side identity-sourcing inconsistency at `stage_executor.py` (error-termination evidence sources `request.stage_id` at `:9727` while trace events `~:9635/9650` use the canonical positional stage_id; same pattern at `:9695` for `runtime.policy` governance evidence) REMAINS RECORDED as an evidence-carriage qualification for successor assessment (per checkpoint acceptance §2 and W7-M6 CQ-5). Any production correction requires a separate certified-surface grant.
