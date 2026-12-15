# WS3-A D10: Regression and XM8 Interim Ledger Report

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-BINDING-REALISATION-01
Executor: Zed · Date: 2026-12-14

## 1. Chord sanity

`scripts/chord-sanity-all` (invoked via `.venv/bin/python scripts/chord-sanity-all`):
**106/106 green** (gate 1 and gate 2; baseline unchanged — no new corpus fixtures).

## 2. WS3-A conformance

- `tests/unit/test_ws3a_binding_realisation.py` — **27 passed** (C8A-01..10, GOV1,
  filter deferral, vocabulary-only roots, `error.` root, `stages.` root,
  prompt-stage surfaces, loudness).
- `tests/unit/test_ws3a_system_probe_sp_a.py` — **4 passed** (SP-A1..A4 real
  subprocess execution).

## 3. Targeted regression (gate 1)

All passed: WS-1 fidelity/probe/phase-4/phase-5 families; WS-4
(parallel/probe/wait); C-7a / aggregate-strategy conformance; stage_executor
`x542a` families; bootstrap governance; `run_chord`; query propagation; tool
invocation convergence (batches of 190, 94, 90 tests).

## 4. Full unit regression (gate 2, final)

`pytest tests/unit -q` → **10,293 passed, 12 skipped, 301 subtests passed, 0 failed**
(runtime ≈ 5:25).

Three gate-1 failures were caused by trace-schema drift
(`runtime.determinism.schema_drift`, 42 vs 40) and were resolved by the **additive
companion** of authorised Row 11: `binding_resolved` + `binding_refused` added to the
`event_kind` enum of both `chorais/runtime/runtime_trace_schema.json` and the
validator-preferred mirror `docs/spec/runtime/runtime_trace_schema.json` (identical
content, digest `c5ffab48…`). Recorded in the interim ledger's unpinned table.
No assertion was weakened; no validator was edited.

## 5. XM8 lockdown (gate 2, final)

`pytest tests/mvp/test_xm8_lockdown.py -q` → **12 failed, 3 passed, 391 subtests
passed** — identical population to gate 1.

| # | Pinned surface | Ledger row | Reconciled |
|---|---|---|---|
| 1 | `chorais/runtime/runtime_loop.py` | Row 1–4 population | ✓ |
| 2 | `chord/ir/builder.py` | Row 1–4 population | ✓ |
| 3 | `chord/parser/ast.py` | Row 1–4 population | ✓ |
| 4 | `chord/parser/generated/ChordParser.py` | Row 1–4 population | ✓ |
| 5 | `tests/fixtures/mvp/golden_artifact_fingerprints.json` | Row 5–9 population | ✓ |
| 6 | `tests/golden/errors/ir_error.chord` | Row 5–9 population | ✓ |
| 7 | `tests/golden/errors/ir_error.json` | Row 5–9 population | ✓ |
| 8 | `tests/golden/errors/validation_error.chord` | Row 5–9 population | ✓ |
| 9 | `tests/golden/errors/validation_error.json` | Row 5–9 population | ✓ |
| 10 | `chorais/runtime/stage_executor.py` | Row 10 (WS3-A) — `cb760218…` | ✓ |
| 11 | `chorais/runtime/runtime_classes.py` | Row 11 (WS3-A) — `050f1b1c…` | ✓ |
| 12 | `chord/bootstrap/run_chord.py` | Row 12 (WS3-A) — `a13d3e7e…` | ✓ |

Exact path-and-digest reconciliation against
`.fugue/preservation/INTERIM-XM8-DRIFT-LEDGER-WS3-TRANSITION-01.md` — **zero
unexplained failures**.

## 6. Manifest integrity

`tests/fixtures/mvp/lockdown_manifest.json` digest verified:
`c29c6aebd0158d61f069e45f0f0faae811dee7a0e6a959158dad7ab7587894ad` — **unchanged**.
The re-freeze remains deferred (disposition §5; ratification §14).

## 7. Unpinned surfaces recorded

| File | Resulting digest | Purpose |
|---|---|---|
| `chorais/runtime/hydration.py` | `b0a5397f…` | Serialisation mirror (AD-2) |
| `chorais/runtime/runtime_trace_schema.json` | `c5ffab48…` | Additive enum companion of Row 11 |
| `docs/spec/runtime/runtime_trace_schema.json` | `c5ffab48…` | Validator-preferred mirror of the same |
| `tests/unit/test_ws3a_binding_realisation.py` | (new) | C8A + GOV1 suite |
| `tests/unit/test_ws3a_system_probe_sp_a.py` | (new) | SP-A evidence suite |

Neither schema copy is pinned; both correctly produce **no** lockdown failure
(verified at gate 2).
