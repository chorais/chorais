# D-REAL-CHO-2 — Substrate Reconciliation Plan (as executed, PC-1)

Commission: AUTHORITY-REAL-CHO-01-COMMISSION-01 · Programme: REGISTRY-ARCHITECTURE
Migration item: M-C0 — structural reconciliation only; zero semantic/behavioural change; every test count matches its measured baseline.

## 1. Reconciliation objective

Collapse two known substrate divergences without changing behaviour:

- **Single registry generation:** `IngressRegistry` and `GovernorRegistry` join the `BaseCategoryRegistry` generation as **dormant subclasses**, while keeping their typed registration/lookup surfaces and error semantics verbatim.
- **Single boundary adapter:** the discovery ingestion sequence is extracted into one seam (`DiscoveryIngestionBoundary` in `chorais/execution/discovery.py`), and the orphan second boundary-adapter module is deleted, leaving the root-level `chorais/registry_entry_boundary_adapter.py` as the single adapter.
- **Facade carve:** `RuntimeRegistryHub` gains pure-delegation backend-resolution methods so category registries can later be reached through a named hub surface without routing through `get_entry` (which loudly forbids synthesis).

## 2. Steps (executed in order, targeted subset run after each)

1. **Dormant-subclass migration** — `IngressRegistry` / `GovernorRegistry` become `BaseCategoryRegistry` subclasses; all abstract hooks implemented as fail-closed inert overrides; inherited Base accessors neutralised; `category_name` set.
2. **Hub facade** — `resolve_ingress_backend` / `resolve_governor_backend` added to `RuntimeRegistryHub`; four runtime callers routed through the facade with capability-based fallback.
3. **Discovery ingestion-boundary seam** — one private seam class extracted; both `RegistryExtensionLoader._load_entry_point` and `RegistryCategoryLoader.scan_entry_points` delegate to it; labels and diagnostic dict shapes byte-identical.
4. **Orphan deletion** — `chorais/execution/registry_entry_boundary_adapter.py` deleted after recording its dead behaviours; root-level adapter retained.
5. **Full validation** — all four suites re-run; exact baseline match required.

## 3. Rationale per step

- **Dormant subclassing** makes the two legacy registries members of the single registry generation (S-C1) without adopting Base registration machinery. Base `register` (protection defaults, registration guards, identity contracts, semver variant aliasing, validation diagnostics) is **never invoked** — invoking it would inflate `list()` output and reject valid registrations, i.e. a behaviour change. The subclasses keep their own `_backends`/`_capabilities` stores, typed `IngressBackendNotFoundError` / `GovernorBackendNotFoundError` errors, capability derivation, and `assert_governor_backend_conformance` guard, all verbatim.
- **Accessor neutralisation** (`get_entry = None`, `iter_entries = None`, `get_metadata_extensions = None`, `get_capabilities = None`, `attach_diagnostic = None` as class attributes) is load-bearing: `RuntimeRegistryHub.get_entry` and `list_entries` read these via guarded `getattr(...)` + `callable(...)`. Without neutralisation the inherited Base accessors would be found callable and would read the empty Base `_entries` substrate — `get_entry` would raise `KeyError` instead of `RegistryEntrySynthesisForbiddenError`, and `list_entries` would return `[]` instead of falling through to the `list()`-based path. Neutralisation preserves both paths exactly.
- **Facade carve** gives the hub a named backend-resolution surface without touching `get_registry`, the category properties, `get_entry`, `list_entries`, `__getattr__`, `_collect_boundary_diagnostics`, `build()` or `discover()`, and without routing through `get_entry` (which would hit `RegistryEntrySynthesisForbiddenError`).
- **Capability-based fallback at the call sites** (deviation from the literal "pure facade call" instruction, adopted during validation): the four callers first try `getattr(registry, "resolve_*_backend", None)` + `callable(...)` and fall back to the pre-existing `registry.<category>.get(name)` expression. Reason: `chord/bootstrap/run_chord.py` passes `SimpleNamespace` contexts whose `governors`/`ingress` attributes are plain dicts — a live duck-typed contract that a hub-only call breaks (first full-unit run: 14 failures, all this root cause). The fallback keeps hub traffic on the facade (the carve) while preserving behaviour for every pre-existing registry-like object. Both source-pinning architecture tests (x473, x454) pass unmodified because the fallback lines retain the pinned literals.
- **Seam extraction** removes the duplicated gate → admit → construct → attach → validate → record sequence. Caller differences are explicit parameters (`payload`, `BoundaryContext`, shim metadata, `FederationContext`, admission-metadata computed by the caller, `load_error_category`, `elevate_primary_admission_diagnostic`, `run_entry_security_gate`, `boundary_metadata_context` optional); the seam never branches on caller identity. The two admission-rejection diagnostic shapes (with/without the elevated primary diagnostic under `details["admission_diagnostic"]`) are preserved byte-identically via the explicit flag. `attach_boundary_metadata` is parameterised as an optional step (load flow only). The governanceMetadata-convergence ordering difference between the callers is unobservable (no-op in the scan flow — see D-REAL-CHO-1 §4.4).
- **Orphan deletion** completes the single-adapter substrate. The orphan's two unique dead behaviours (`provenance.source_url` backfill; `provenance.contract_violation` diagnostics) were recorded in findings and deliberately **not ported** — porting them would be new behaviour.

## 4. Key constraints honoured

- **Label byte-identity:** the literal `"discovery_ingestion"` is emitted at every point it was emitted before (X8419 rejection, admission rejection, `BoundaryContext`s, `FederationContext`, `ShimLifecycleContext`, `security.gate_rejected` diagnostic). Golden `test_x710_contract_wiring_golden.py` passes unregenerated.
- **Diagnostic dict shapes byte-identical:** all three rejection shapes (security gate X8419, admission gate ×2 variants) reproduced field-for-field, including sort keys `(code, entry_id, message)`.
- **No `super().register()`:** Base registration machinery is never invoked from either dormant subclass; only `BaseCategoryRegistry.__init__` is called (via `super().__init__()`).
- **Exception handling preserved verbatim** at all four callers (`IngressRegistryError` + `(AttributeError, KeyError, TypeError)`; `except Exception` → `IngressRouteError` / `GovernorEscalationError`), including message strings.
- **Untouched surfaces:** hub `get_registry`, category properties, `get_entry`, `list_entries`, `__getattr__`, `_collect_boundary_diagnostics`, `RuntimeRegistryHubBuilder.build()`, `discover()`; everything under `.fugue/history/` and `.fugue/state/`; the lattice repo; all test files (zero diff under `tests/`); no golden regeneration; no snapshot updates.
- **Root-level adapter retained** with its 17+ importers; only the orphan execution-level module deleted.

## 5. Deviations log

1. Hub file path: `chorais/execution/hub.py` (commission said `chorais/execution/registry/hub.py`, which does not exist).
2. Facade call sites use capability-based fallback (see §3) rather than unconditional facade calls; adopted to satisfy the zero-behavioural-change mandate after the duck-typed bootstrap surface was discovered.
3. Targeted-subset working tripwire is the measured pre-edit count (1325 passed), not the commissioned 223 (see D-REAL-CHO-1 §2).
4. One intermediate test edit (x473/x454 assertions) was made and then fully reverted once the fallback design was adopted; `tests/` ends with zero diff.
