# D-REAL-CHO-1 — Verification Findings (PC-1, Structural Reconciliation)

Commission: AUTHORITY-REAL-CHO-01-COMMISSION-01 · Programme: REGISTRY-ARCHITECTURE
Migration item: M-C0 (PC-1 structural reconciliation only, zero semantic/behavioural change)

## 1. PC-0 / Stage-0 verification context carried forward

- **V-C1 / V-C2 (registry-generation and boundary-adapter divergence):** confirmed by direct inspection during PC-1. Two registry generations were live: `chorais/registry/base_registry.py::BaseCategoryRegistry` (mechanical substrate with `register` machinery: protection defaults, registration guards, identity contract + hash, semver variant aliasing, validation diagnostics) versus the dormant `chorais/ingress/registry.py::IngressRegistry` and `chorais/governor/registry.py::GovernorRegistry`, which kept independent `_backends` stores and typed error surfaces. Two boundary-adapter modules existed: root-level `chorais/registry_entry_boundary_adapter.py` (imported by `base_registry.py`, `discovery.py`, `provider_registry_shim.py` and others) and the orphan `chorais/execution/registry_entry_boundary_adapter.py`.
- **V-C3 (registry-hub intent finding):** treated per authority determination — `RuntimeRegistryHub` is legacy bootstrap surface, not a target for redesign in PC-1. `get_registry`, the category properties, `get_entry`, `list_entries`, `__getattr__`, `_collect_boundary_diagnostics`, `RuntimeRegistryHubBuilder.build()` and `discover()` were left untouched.
- **V-C4 (provenance-attacher evidence correction):** acknowledged. Status: **U-3 REDUCED, not disposed.** PC-1 made no provenance-attacher changes and takes no position beyond recording the reduction.
- **Path correction recorded:** the commission located the hub at `chorais/execution/registry/hub.py`; the actual `RuntimeRegistryHub` lives at `chorais/execution/hub.py`. All hub edits were applied there. No other commissioned path required correction.

## 2. Targeted-subset baseline derivation discrepancy

The commission's frozen targeted-subset figure (223 passed) could not be reproduced on this tree with the commissioned command. Measured, before any edits:

- Literal commissioned command (including `x27` in `-k`): **1325 passed, 8292 deselected**.
- Keyword decomposition: `x27` alone matches 1110 unit tests; the remaining keywords together match 213 unit tests; the golden file `test_x710_contract_wiring_golden.py` contributes 2 tests (both match `x71`); the pipeline-pair tests match no `-k` keyword and are deselected (10 deselected).
- Closest reconstruction: 213 (unit) + 10 (pipeline pair) = 223 requires the golden file's 2 tests to have been excluded at baseline measurement; no command variant tried produced exactly 223 (215 without `x27`; 225 with pipeline pair and golden included).

Resolution: PC-1 treats the **measured pre-edit value (1325 passed / 8292 deselected)** as the working tripwire and enforces exact before/after equality per step. The absolute-count discrepancy is reported here for authority adjudication; it does not affect the zero-behavioural-change gate, which is evidenced by the four unambiguous frozen suites (unit, golden, pipeline pair) matching their baselines exactly.

## 3. Orphan dead-behaviour findings (Step 4, `chorais/execution/registry_entry_boundary_adapter.py`, 573 lines, deleted)

Verified zero importers of `execution.registry_entry_boundary_adapter` across `*.py`, `*.toml`, `*.cfg` (grep re-run after deletion: zero live hits). Unique dead behaviours recorded, **not ported anywhere**:

1. **`provenance.source_url` backfill** (`attach_boundary_metadata`, orphan L166–168): when `context.source_uri` is truthy and `entry.provenance.source_url` is empty, the orphan backfills `provenance.source_url` from the boundary context. The live root-level `attach_boundary_metadata` does not perform this backfill.
2. **`provenance.contract_violation` diagnostics** (`validate_registry_entry_canonical`, orphan L209–223): when `extensions["provenance_contract"]` is a `ContractProvenance` and `validate_registry_provenance` fails, the orphan emits one warning `BoundaryDiagnostic` per issue with `code="provenance.contract_violation"`, `boundary="shadow_validation"`. The root-level module's canonical validation does not emit this diagnostic family.

Other dead surface in the orphan (for the record): `validate_registry_entry_canonical` invariant/version/governance/security/federation violation diagnostics, `run_discovery_security_gate_shadow` / `run_discovery_security_gate_canonical` with permissive shadow verifiers, and a distinct `record_boundary_diagnostics` sorting key. All dead with the module.

## 4. New verification facts observed during PC-1

1. **Duck-typed registry surfaces in production code.** `chord/bootstrap/run_chord.py` (~L127) constructs bootstrap runtime contexts with `registry=SimpleNamespace(governors={"bootstrap_permissive": _BootstrapPermissiveGovernorBackend()})` — the "registry" is a namespace whose `governors` attribute is a plain dict, consumed via duck-typed `.get()`. Any caller migration from `registry.governors.get(...)` to a hub-only facade method breaks this surface (observed as 14 unit-test failures on the first full-unit run). Resolution: capability-based fallback at the call sites (see D-REAL-CHO-2 §3). This is a durable constraint for any future full migration: `registry.<category>.get(name)` duck-typing is a live contract, not an internal detail.
2. **Source-pinning architecture tests.** `tests/unit/test_governor_runtime_hub_integration_x473.py` (asserts literal `registry.governors.get(backend_name)` in `governor/runtime.py`) and `tests/unit/test_ingress_runtime_hub_integration_x454.py` (asserts literal `context.registry.ingress.get` in `routing_runtime.py`) pin call-site source text. With the capability-based fallback both literals remain present in the production source, so both tests pass **unmodified** (tests/ directory has zero diff). Note: the x454 literal also occurs in module docstrings, so that assertion alone would not have detected the call-site change.
3. **Guarded accessor reads.** Every hub/evaluator read of `get_entry` / `iter_entries` on category registries is of the form `getattr(registry, "<name>", None)` + `callable(...)` (hub `get_entry` ~L383, `list_entries` ~L2417, `get_scena_snapshot`, `_collect_boundary_diagnostics`, `orchestrator/runtime._safe_get_entry`, `cli/governance_utils.py`). Class-level `None` neutralisation on the dormant subclasses therefore preserves, not changes, these paths.
4. **Governance-convergence ordering divergence (Step 3).** The two discovery callers ordered `record_boundary_diagnostics` vs the G3-T2 governanceMetadata convergence step differently (`_load_entry_point`: converge → record; `scan_entry_points`: record → converge). Unification (converge → record in the seam) is behaviour-neutral because in the scan flow `construct_registry_entry` never attaches `governanceMetadata` and nothing else does either, so the convergence step is a no-op there; in the load flow the unified order matches the original. Diagnostics are computed by `validate_registry_entry` before either step and are not touched by convergence.
5. **Golden generator keys on runtime behaviour, not source text.** `tests/golden/x69_asset_generators.py` builds the `discovery_ingestion` snapshot section from `discovery_loader.providers` and emitted diagnostic codes; the byte-identity constraint therefore applies to emitted label strings and diagnostic dict shapes, which were preserved verbatim through the seam.
