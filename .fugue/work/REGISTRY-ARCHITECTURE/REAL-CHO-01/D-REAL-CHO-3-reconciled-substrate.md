# D-REAL-CHO-3 — Reconciled Substrate (executed changes, PC-1)

Commission: AUTHORITY-REAL-CHO-01-COMMISSION-01 · Programme: REGISTRY-ARCHITECTURE

Change set: 7 files modified, 1 file deleted, 0 test files changed. `tests/` has zero diff; no golden files regenerated.

## 1. Per-file changes

### `chorais/ingress/registry.py` (modified)
- `IngressRegistry` now subclasses `BaseCategoryRegistry` (`category_name = "ingress"`); `BaseCategoryRegistry.__init__` invoked via `super().__init__()` before the registry's own `_backends`/`_capabilities` stores.
- Class-level accessor neutralisation: `get_entry = None`, `iter_entries = None`, `get_metadata_extensions = None`, `get_capabilities = None`, `attach_diagnostic = None`, with a comment stating the reason (hub `get_entry`/`list_entries` guarded reads).
- The four abstract hooks (`_build_entry`, `_validate_capabilities`, `_validate_metadata_extensions`, `_diagnostic_code`) implemented as fail-closed inert overrides (`raise NotImplementedError`) with docstrings marking them structurally-required for dormant-subclass conformance; never invoked in the dormant path.
- `register`, `register_backend`, `register_capabilities`, `get`, `list`, `capabilities` bodies unchanged (verbatim): typed `IngressBackendNotFoundError`, capability derivation from backend `.capabilities()`.
- Base `register` machinery is never invoked.

### `chorais/governor/registry.py` (modified)
- Same dormant-subclass pattern (`category_name = "governors"`) as above.
- `register` / `register_backend` (with `assert_governor_backend_conformance`), `register_capabilities`, `get`, `list`, `capabilities` bodies unchanged (verbatim); typed `GovernorBackendNotFoundError` preserved.

### `chorais/execution/hub.py` (modified)
- Two pure-delegation methods added immediately after the category properties block (`ingress` / `governors` properties end ~L2403):
  - `resolve_ingress_backend(self, name)` → `self.ingress.get(name)`
  - `resolve_governor_backend(self, name)` → `self.governors.get(name)`
- Nothing else touched: `get_registry`, category properties, `get_entry`, `list_entries`, `__getattr__`, `_collect_boundary_diagnostics`, `RuntimeRegistryHubBuilder.build()`, `discover()` unchanged. Facade deliberately does not route through `hub.get_entry`.

### `chorais/execution/ingress/routing_runtime.py` (modified)
- `_resolve_backend` (~L184): resolution now prefers `registry.resolve_ingress_backend(backend_name)` (hub facade) and falls back to `registry.ingress.get(backend_name)` when the facade attribute is absent — capability check via `getattr(..., None)` + `callable(...)`, preserving the duck-typed `SimpleNamespace`/dict registry surfaces (e.g. bootstrap contexts). Exception handling unchanged: `IngressRegistryError` and `(AttributeError, KeyError, TypeError)` catches with identical messages.

### `chorais/execution/ingress/runtime.py` (modified)
- Backend resolution (~L143): same facade-preferred / fallback pattern. `except Exception` → `IngressRouteError` block unchanged, including the message string.

### `chorais/execution/governor/runtime.py` (modified)
- `_resolve_backend_from_registry` (~L220): same facade-preferred / fallback pattern for `resolve_governor_backend` vs `registry.governors.get(backend_name)`. `except Exception` → `GovernorEscalationError` block unchanged, including the message string.

### `chorais/execution/governor/orchestration_runtime.py` (modified)
- `_resolve_backend_from_registry` (~L121): same pattern as `governor/runtime.py`; exception handling unchanged.

### `chorais/execution/discovery.py` (modified)
- New module-level class `DiscoveryIngestionBoundary` placed immediately before `RegistryExtensionLoader` (~L144–410). One seam encapsulating the ingestion-boundary sequence, bound to its host loader (`_boundary_diagnostics`, `_load_errors` recording, append+sort with key `(code, entry_id, message)`):
  - `run_security_gate(...)` — authoritative security gate; on rejection records the X8419 boundary diagnostic and load error (byte-identical shape).
  - `run_admission_gate(...)` — admission gate with decision log; on rejection records the admission boundary diagnostic and load error. `elevate_primary_admission_diagnostic` parameter preserves both pre-existing diagnostic shapes byte-identically.
  - `construct_and_attach(...)` — `construct_registry_entry` → optional `attach_boundary_metadata` → `attach_shim_metadata` → `attach_shim_coupling_metadata` → `attach_federation_metadata(project_federation_metadata(...))`.
  - `validate_and_record(...)` — `validate_registry_entry` → governanceMetadata convergence → optional post-validation security gate (`security.gate_rejected` append, `run_entry_security_gate=True` in the load flow only) → `record_boundary_diagnostics` → shim lifecycle evaluation + `record_shim_diagnostics` → `validate_federation_metadata` + `record_federation_diagnostics`.
- `RegistryExtensionLoader.__init__` gains `self._ingestion_boundary = DiscoveryIngestionBoundary(self)`.
- `_load_entry_point` delegates: security gate → `ep.load()` → admission gate (`elevate_primary_admission_diagnostic=True`, `load_error_category=category`) → pipes/scenas payload resolution (unchanged, early returns) → bare-type instantiation (unchanged) → `construct_and_attach` with the original payload/contexts/shim metadata verbatim → `validate_and_record(run_entry_security_gate=True)` → bucket store. Outer `except Exception` (X7B98/X7C98 diagnostics + load error) unchanged.
- `RegistryCategoryLoader.__init__` gains the seam instance; `scan_entry_points` delegates: provider load/validation (unchanged) → admission gate (`elevate_primary_admission_diagnostic=False`, `load_error_category="registry_providers"`) → `create_registry` + `assert_runtime_registry` (unchanged) → `construct_and_attach` → `validate_and_record` → registry store. Per-ep `except` (load error) unchanged.
- All `"discovery_ingestion"` label emissions and diagnostic dict shapes byte-identical to the pre-seam implementation.

### `chorais/execution/registry_entry_boundary_adapter.py` (DELETED, 573 lines)
- Orphan boundary-adapter module; verified zero importers across `*.py` / `*.toml` / `*.cfg` before and after deletion (grep for `execution.registry_entry_boundary_adapter`: zero live hits).
- Unique dead behaviours recorded in D-REAL-CHO-1 §3 (`provenance.source_url` backfill; `provenance.contract_violation` diagnostics), not ported.
- The root-level `chorais/registry_entry_boundary_adapter.py` (539 lines, 17+ importers, including `base_registry.py` and `discovery.py`) is retained unchanged and is now the single boundary adapter.

## 2. Seams that now exist

1. **Registry generation seam:** `IngressRegistry` / `GovernorRegistry` are structural members of the `BaseCategoryRegistry` generation while remaining dormant (no Base registration machinery). Future semantic migration can adopt Base `register` per category without structural re-parenting.
2. **Hub resolution seam:** `RuntimeRegistryHub.resolve_ingress_backend` / `resolve_governor_backend` — named pure-delegation surface, decoupled from `get_entry` synthesis policy.
3. **Ingestion-boundary seam:** `DiscoveryIngestionBoundary` — single implementation of the discovery gate/admit/construct/attach/validate/record sequence for both loaders.
4. **Single boundary adapter:** root-level `chorais/registry_entry_boundary_adapter.py`.

## 3. Explicitly not changed

- All test files (zero diff under `tests/`); golden files and snapshots untouched.
- `.fugue/history/` and `.fugue/state/` untouched; no commits made.
- The lattice repo untouched.
- Pre-existing working-tree modifications elsewhere (e.g. `chorais/web/static/*`) were present before PC-1 started and were not touched.
