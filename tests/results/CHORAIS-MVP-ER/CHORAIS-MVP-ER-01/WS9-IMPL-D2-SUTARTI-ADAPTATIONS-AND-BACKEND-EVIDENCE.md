# WS9-IMPL-D2 — Sutarti A-1/A-2 Implementation and Backend Evidence

Programme: CHORAIS-MVP-ER-01
Workstream: WS-9
Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS9-BROWSER-DEMONSTRATION-IMPLEMENTATION-COMMISSION-01
Executor: Zed (FM-M7 Fugue-Fast)
Date: 2026-12-22

## 1. A-1 — Fixture discovery (authorised per Instrument A §A3)

Implementation in `sutarti/web/api.py` (additive; +100 lines):

- `DEMO_CHORD_FIXTURE_ALLOWLIST` — server-side constant of 5 approved demonstration Chord fixtures (existing tracked fixtures only: golden/cluster/dark/refusal fixtures; no upload; no client-supplied filesystem paths).
- `list_demo_chord_fixtures()` — read-only enumeration; a record is emitted only when the fixture file exists on disk (`test_missing_fixture_entries_are_omitted_not_fabricated` verifies absence ⇒ omission, never fabrication).
- Additive route `GET /api/demo/chord-fixtures` (READ-only; `test_endpoint_is_get_only` verifies 405 on other methods).
- `sutarti/web/authorisation.py`: additive permission mapping `("GET", "/api/demo/chord-fixtures"): Permission.READ`, placed adjacent to the existing clusters-catalog READ entry.
- Record shape: `{id, name, path, description, category}` where `id == path == allow-listed relative path` (by design — the client can only ever reference allow-listed paths).
- Existing path validation, admission and CSRF untouched (`test_execute_admission_contract_unchanged`; `test_route_classified_read_in_published_map`).

## 2. A-2 — Canonical-error carriage (authorised per Instrument A §A3)

Implementation in `sutarti/runtime/core.py` (additive; +43 lines):

- `_canonical_error_payload()`:
  - `TypedRuntimeError` → existing `to_payload()` projection (no new taxonomy).
  - Chord ingestion family (incl. `ChordIRError`) → `{error_code, error_type, message, filename?}` projected from the exception's own fields.
  - Any other exception → `None` (string fallback preserved).
- Wired ONLY into the `_execute_via_chorais` except-branch, as an additive `canonical_error` field on failed execution responses.
- The two early string-only returns (no chord file supplied / file not found) intentionally carry NO `canonical_error` key — they are pre-admission request-shape failures, not execution failures (`test_missing_chord_file_remains_string_only`, `test_nonexistent_chord_file_remains_string_only`).
- `test_completed_run_has_no_canonical_error_key` verifies successful runs carry no `canonical_error` key at all.
- `test_string_fallback_is_preserved_alongside_canonical_error` verifies existing string error fields are unchanged; `test_untyped_exception_projects_none` verifies untyped exceptions add nothing.

No new error taxonomy, no invented canonical fields, no change to governance refusal semantics.

## 3. Backend test evidence

Command (from repo root, hermetic env per fixture): `.venv/bin/python -m pytest <file> -q`

| File | Tests | Result |
|---|---|---|
| `tests/unit/test_ws9_a1_demo_fixture_endpoint.py` | 8 | 8 passed |
| `tests/unit/test_ws9_a2_canonical_error_carriage.py` | 10 | 10 passed |
| `tests/unit/test_ws9_cross_boundary_dark.py` | 6 | 6 passed |
| **Total WS-9 backend** | **24** | **24 passed** |

Full suite (WS-9 + all touched-area baselines): **173 passed, 0 failed** (see WS9-IMPL-D6).

ADD-AC-01-TEST..ADD-AC-06-TEST disposition (cross-boundary and A-1/A-2 mapping):

| Spec | Test(s) | Result |
|---|---|---|
| ADD-AC-01-TEST Presence→Sutarti→Chorais request path mapped and exercised | `test_golden_chord_executes_through_http_boundary` (real HTTP POST `/api/execute` through FastAPI → `SutartiRuntime.execute` → `run_chord_file`) | PASS |
| ADD-AC-02-TEST fixture endpoint contract | all 8 `test_ws9_a1_*` tests (incl. map-snapshot, registration, exact allow-list, record shape) | PASS |
| ADD-AC-03-TEST minimal adaptation footprint | footprint ledger (WS9-IMPL-D1 §2.1) + `test_execute_admission_contract_unchanged` | PASS |
| ADD-AC-04-TEST governance/error/provenance/replay boundaries preserved | `test_d01_ingestion_failure_carries_canonical_error`, `test_governance_fail_closed_failure_carries_canonical_error`, `test_execution_identity_and_provenance_carriage`, `test_failed_execution_identity_is_stable`, `test_trace_artefact_persisted` assertions within `test_execution_identity_and_provenance_carriage` | PASS |
| ADD-AC-05-TEST end-to-end tests across all three components | `test_ws9_cross_boundary_dark.py` (6 HTTP-boundary tests) + browser suite BT-01..BT-12 (see WS9-IMPL-D4) | PASS |
| ADD-AC-06-TEST no independent Sutarti expansion / unauthorised protected change | footprint ledger + `git diff --stat` audit (WS9-IMPL-D6 §2) | PASS |

## 4. Live deterministic refusal contract (real backend, endpoint unset)

Live harness: hermetic Sutarti runtime (`SUTARTI_ADMIN_PASSWORD_FILE` / `SUTARTI_ROLES_FILE` / `SUTARTI_SECURITY_POLICY` pointed at `/tmp/ws9-browser-estate/`), started WITHOUT `CHORAIS_OLLAMA_ENDPOINT` for deterministic fail-closed refusal, healthy on `127.0.0.1:8080` (`/api/health` → 200).

Authenticated `POST /api/execute` for `tests/fixtures/breakthrough/sky_blue.chord` returned `status: failed` with `canonical_error` **verbatim**:

```json
{
  "error_code": "chord.runtime_error",
  "error_type": "ChordRuntimeError",
  "message": "Provider 'ollama' is declared but CHORAIS_OLLAMA_ENDPOINT is not set; fail-closed activation requires an explicit endpoint (no provider substitution is permitted)",
  "filename": "tests/fixtures/breakthrough/sky_blue.chord"
}
```

This is the exact canonical payload rendered by BT-07/BT-08 in the browser (see WS9-IMPL-D4).

## 5. Verification notes

- All backend tests use the hermetic environment (`SUTARTI_ADMIN_PASSWORD_FILE`, `SUTARTI_ROLES_FILE`, `SUTARTI_SECURITY_POLICY`) and `monkeypatch.delenv("CHORAIS_OLLAMA_ENDPOINT")` where determinism requires it (dev shell exports the variable).
- Evidence-dir redirection: unit tests redirect `chord.test_runner.evidence.DEFAULT_EVIDENCE_DIR` to temp dirs; the live harness wrote real persisted evidence under `outputs/traces/` (gitignored; see WS9-IMPL-D4 §4).
- No runtime engine, admission pathway, evidence model or authorisation control was modified. A-1 and A-2 remained strictly additive.
