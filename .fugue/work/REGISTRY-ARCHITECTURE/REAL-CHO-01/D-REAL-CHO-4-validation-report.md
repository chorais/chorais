# D-REAL-CHO-4 — Validation Report (PC-1)

Commission: AUTHORITY-REAL-CHO-01-COMMISSION-01 · Programme: REGISTRY-ARCHITECTURE

## 1. Commands run and exact counts

All commands executed from the repository root `/Users/calum.shaw-mackay/dev/chorais` with the project virtualenv.

### Final validation (Step 5)

| Suite | Command | Result | Baseline | Match |
|---|---|---|---|---|
| Unit | `python -m pytest tests/unit -q -m "not slow" -p no:cacheprovider` | **9028 passed, 12 skipped, 565 deselected, 236 subtests passed** (160.08s) | 9028 passed, 12 skipped, 236 subtests passed | ✅ exact |
| Golden | `python -m pytest tests/golden -q -m "not slow" -p no:cacheprovider` | **307 passed, 19 deselected** (18.33s; 14 subtests passed) | 307 passed, 19 deselected | ✅ exact |
| Full pipeline pair | `python -m pytest tests/full_pipeline/test_governor_blocked_pipeline_x494.py tests/full_pipeline/test_full_pipeline_harness_x490.py -q -p no:cacheprovider` | **10 passed** | 10 passed | ✅ exact |
| Targeted subset | `python -m pytest tests/unit -q -m "not slow" -p no:cacheprovider -k "x450 or x451 or x452 or x453 or x454 or x455 or x471 or x472 or x473 or x474 or x4registries or x71 or autodiscovery or x410 or x27 or semver" tests/golden/governance/test_x710_contract_wiring_golden.py tests/full_pipeline/test_governor_blocked_pipeline_x494.py tests/full_pipeline/test_full_pipeline_harness_x490.py` | **1325 passed, 8292 deselected** | commissioned figure "223 passed" not reproducible — see §4 | ⚠️ see §4 |

### Targeted subset after each step (tripwire, measured pre-edit value 1325 passed / 8292 deselected)

| Checkpoint | Result |
|---|---|
| Pre-edit baseline measurement | 1325 passed, 8292 deselected |
| After Step 1 (dormant subclasses) | 1325 passed, 8292 deselected |
| After Step 2 (hub facade + callers, first attempt) | 1 failed (x473 source-pin) → resolved, see §3 |
| After Step 2 (final, capability-based fallback) | 1325 passed, 8292 deselected |
| After Step 3 (discovery seam) | 1325 passed, 8292 deselected |
| After Step 4 (orphan deletion + grep) | 1325 passed, 8292 deselected |
| After Step 5 (final) | 1325 passed, 8292 deselected |

### Intermediate full-unit run (during Step 5, first attempt)

- `python -m pytest tests/unit -q -m "not slow" -p no:cacheprovider` → **14 failed, 9014 passed, 12 skipped, 236 subtests passed**. All 14 failures shared one root cause: `AttributeError: 'types.SimpleNamespace' object has no attribute 'resolve_governor_backend'` — `chord/bootstrap/run_chord.py` (~L127) passes bootstrap contexts whose `registry` is a `SimpleNamespace` whose `governors` attribute is a plain dict (duck-typed `registry.governors.get(...)`). The unconditional facade call broke this pre-existing surface. Resolution: capability-based fallback at the four call sites (`getattr(registry, "resolve_*_backend", None)` + `callable(...)` → facade; else the original `registry.<category>.get(name)` expression). After the fix: 9028 passed / 12 skipped / 236 subtests — exact baseline. Failure list (all resolved): 8× `test_run_chord_x5410c.py`, 2× `test_al5wp2_corrections.py`, 1× `test_cli_run_chord_x5410e.py`, 4× `test_query_propagation_x10.py`.

## 2. Golden byte-identity confirmation

- No golden files were regenerated and no snapshots updated: `git status` over `tests/golden/` is empty; the whole `tests/` tree has zero diff.
- `tests/golden/governance/test_x710_contract_wiring_golden.py` passes with the seam in place, confirming the `"discovery_ingestion"` label and all diagnostic dict shapes emitted by the discovery loaders are byte-identical to baseline (the golden generator keys on emitted runtime diagnostics and discovered names, per `tests/golden/x69_asset_generators.py`).

## 3. Deviations and notes

1. **Targeted-subset absolute count.** The commissioned baseline "223 passed" was not reproducible. Literal commissioned command measures 1325 passed / 8292 deselected (pre-edit and post-edit identical). Analysis: `-k "x27"` alone matches 1110 unit tests; without `x27` the expression matches 213 unit tests (+2 golden, pipeline pair deselected by `-k`). 213 + 10 (pipeline pair) = 223 suggests the baseline count combined the unit matches with the pipeline pair while excluding the golden file's 2 tests, but no command variant reproduced 223 exactly. Recorded in D-REAL-CHO-1 §2 for authority adjudication. The zero-change gate is carried by the four suites above plus exact before/after tripwire equality.
2. **Hub path.** `RuntimeRegistryHub` lives at `chorais/execution/hub.py`, not `chorais/execution/registry/hub.py` (path does not exist). Edits applied to the actual file.
3. **Facade call sites.** The commission specified pure facade calls at four callers; validation exposed a duck-typed registry surface (`SimpleNamespace` bootstrap contexts in `chord/bootstrap/run_chord.py`) that breaks under hub-only calls (14 failures). Callers now prefer the facade and fall back to the original category access when the facade attribute is absent. This preserves the carve (hub traffic uses the facade) with zero behavioural change, and both source-pinning architecture tests (x473, x454) pass with their original literals — `tests/` ends with zero diff.
4. **Intermediate test edit reverted.** During Step 2, the x473/x454 source-pin assertions were briefly updated to the facade literal; after adopting the fallback design both edits were reverted, restoring the test files to their exact pre-PC-1 content.
5. **Unit suite deselected count.** 565 deselected in the final run vs the commission's baseline line (which recorded only passed/skipped/subtests). Deselection is `-m "not slow"`; the passed/skipped/subtest figures match exactly.

## 4. Exit-gate evidence

- **G-4 behaviour equivalence:** exact test-count match on the unit suite (9028 passed / 12 skipped / 236 subtests), golden suite (307 passed / 19 deselected), and full pipeline pair (10 passed); targeted-subset tripwire byte-stable at 1325 passed / 8292 deselected after every step; goldens byte-identical (no regeneration, `tests/golden/` clean in git status).
- **S-C1 single substrate / single adapter / carved seams:**
  - Single registry generation: `IngressRegistry` and `GovernorRegistry` are `BaseCategoryRegistry` subclasses (dormant; Base `register` machinery never invoked; Base accessors neutralised).
  - Single boundary adapter: `chorais/execution/registry_entry_boundary_adapter.py` deleted (zero importers verified post-deletion across `*.py`, `*.toml`, `*.cfg`); root-level `chorais/registry_entry_boundary_adapter.py` retained.
  - Carved seams: `DiscoveryIngestionBoundary` (discovery ingestion), `RuntimeRegistryHub.resolve_ingress_backend` / `resolve_governor_backend` (hub facade).
