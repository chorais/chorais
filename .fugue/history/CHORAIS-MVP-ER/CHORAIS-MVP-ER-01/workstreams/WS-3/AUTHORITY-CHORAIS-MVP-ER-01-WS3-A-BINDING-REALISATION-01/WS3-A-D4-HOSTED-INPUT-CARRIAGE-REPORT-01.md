# WS3-A D4: Hosted-Input Carriage Report (AD-16)

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-BINDING-REALISATION-01
Executor: Zed · Date: 2026-12-14 · XM8 Row 12 (`chord/bootstrap/run_chord.py`)

## 1. Carriage mechanism

`run_chord.py` accepts the caller-supplied `query` parameter and injects it into the
runtime context's `scena_metadata` after the default-stage rebuild block:

- Entry point: `inputs.query` through the canonical five-root vocabulary.
- Additive only: an authored `scena_metadata["query"]` key is **never silently
  overridden** — the injection is skipped when the key already exists.
- No other hosted/request parameter is reinterpreted as a composition input
  (AD-16 negative requirement).

## 2. Governance propagation

`_to_persona_runtime_context` copies an authored `binding_root_permissions` mapping
into effective governance metadata:

- Strictly additive — absent when undeclared (ungoverned contexts remain default-open
  per GOV1-10).
- Never synthesised; only real `Mapping` values are carried.
- Consumed by the existing resolution locus in `stage_executor.py` (no new governance
  authority — MVP-GOV1-01 §GOV1-09).

## 3. Verification

| Requirement | Evidence |
|---|---|
| `inputs.query` resolves to hosted value | SP-A1 (subprocess receives `Calum`); C8A-01 |
| Authored `scena_metadata["query"]` wins over hosted value | `test_query_propagation` family (existing) retained green |
| No unrelated parameter becomes an input | Only `query` is carried; full suite green |
| Governance propagation is additive | GOV1-09/GOV1-10 tests |

Existing run_chord unit coverage passed unchanged (Row 12 reconciled in interim ledger).
