# XM8-D3 — Regression and Lockdown Assessment

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-XM8-CONSOLIDATED-REFREEZE-PREPARATION-01 (§4, §6 XM8-D3).
Battery executed 2026-12-15 by a read-only validation sub-agent; key results independently cross-checked by the
Executor (ledger digest presence, manifest digest/membership, unpinned-surface digests).

## 1. Validation battery results (commission §4 mandatory items)

| Suite | Command | Result | Assessment |
|---|---|---|---|
| Full unit regression | `.venv/bin/python3 -m pytest tests/unit -q` | **10,541 passed / 12 skipped / 0 failed** | Exact match to the H4-accepted baseline (delta vs WS3-D-hardening baseline = rewritten CP parity families + new SP-H4 module). PASS |
| Chord sanity | `scripts/chord-sanity-all` | **141/141** | PASS |
| XM8 lockdown | `pytest tests/mvp/test_xm8_lockdown.py -q` | **18 failed / 3 passed / 385 subtests** | All 18 failing paths reconcile one-to-one to XM8-D2 rows; **zero unexplained drift**. PASS (expected attributed state) |
| H4 CLI parity | `pytest tests/unit/test_cli_output_parity_h3.py -q` | **18 passed** | PASS |
| H4 System Probe evidence | `pytest tests/unit/test_ws3d_h4_probe_output_evidence.py -q` | **6 passed** | PASS |
| WS3-A/B/C/D conformance | one invocation of all `tests/unit/test_ws3*.py` modules (13 modules) | **238 passed, 46 subtests** | PASS |
| Integrated journey | `tests/unit/test_ws3d_integrated_journey_h2.py` | **18 passed** | PASS (14 DIRECT / 2 COMPOSED classification preserved) |
| Golden suite | golden modules, one invocation | **731 passed / 1 failed** | The single failure (`tests/verification/test_registry_golden.py::test_persona_short_and_namespaced_forms_resolve_to_same_identity`, `ArtifactNotFoundError: persona reference not found in stdlib scope: core/analyst@1.0.0`) is item-for-item in the ledgered accepted-as-drift population (`chord-test-all-failures.json`, RC-WS3C-3 non-unit legacy red population, explicitly deferred) — **not a WS-3 regression** |
| Dark-pipeline suite | dark-pipeline modules, one invocation | **766 passed / 0 failed** | PASS |
| Protected API compatibility | frozen RuntimeResult / API-freeze checks inside the unit suite | green (incl. `test_runtime_api_freeze_x141` after the Q2-authorised snapshot update recorded at H4 close-out) | PASS |

## 2. Filtering-scope disclosure

When the golden/dark populations were approximated by pytest `-k` filtering, 18 + 6 additional failures appeared
in non-golden/non-dark-filename modules (HITL-3 batch M/N, `test_admission_pipeline.py`,
`test_roundtrip_validation_g26.py`). Every affected file belongs to the same ledgered accepted-as-drift
population (`RegistryIdentityVersionError` legacy registry code, stdlib-scope registry gaps, env-dependent
admission tests) recorded in `chord-test-all-failures.json` and owned by RC-WS3C-3. The binding full-unit
regression is clean; these legacy populations are outside the WS-3 preservation scope and are carried by the
concern inventory (CL-D5).

## 3. Lockdown reconciliation statement

- Manifest digest recomputed and verified UNCHANGED (`c29c6aeb…`); membership 397; **no manifest modification
  performed during the entire WS-3 implementation**.
- The 18 failing paths map exactly to XM8-D2 rows 1–18 (path-level and digest-level via the ledger's
  frozen-baseline → current-digest chains, including the two digests recorded via the 2026-12-15
  consolidation-reconciliation note).
- Stop conditions (commission §7): none triggered — no unreconcilable digest, no file lacking implementation
  authority, no unaccounted population (the 18-path population is exactly accounted), no frozen API change
  without authority.

**Overall: GREEN — XM8-P4 SATISFIED.**
