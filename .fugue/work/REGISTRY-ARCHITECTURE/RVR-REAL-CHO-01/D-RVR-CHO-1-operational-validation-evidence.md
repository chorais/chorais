# D-RVR-CHO-1 — Operational Realisation Validation Evidence (Track B / Chorais)

**Authority:** AD-REAL-CHO-01-SUBMISSION-01 §7 (programme REGISTRY-ARCHITECTURE)
**Executor:** operational realisation validation session, 2026-11-26
**Repo:** `/Users/calum.shaw-mackay/dev/chorais` (Python 3.12.16; package root `chorais/` at repo root; import-canonical app `sutarti/`)
**Scope:** executable instantiation of the 8 directed evidence items for PC-1 structural reconciliation (zero semantic migration: dormant `IngressRegistry` / `GovernorRegistry` subclasses of `BaseCategoryRegistry`; `RuntimeRegistryHub` pure-delegation facade; `DiscoveryIngestionBoundary` seam; deletion of orphan `chorais/execution/registry_entry_boundary_adapter.py`).
**Constraint compliance:** no file under `chorais/`, `sutarti/`, `tests/`, `contracts/`, or repo config was modified. All evidence gathered via CLI invocations and ephemeral scripts stored under this deliverable directory. Nothing committed.

---

## 1. Provisional CV mapping — FLAGGED EXECUTOR-SIDE

**GOVERNANCE NOTE:** RVR-REAL-01 was not included in the issued authority act; only the 8-item evidence list was supplied. The grouping below is **executor-side provisional** and is submitted for ratification by the RVR-REAL-CHO-01 Review. It does not assert authority; it proposes a defensible partition of the directed items onto CV-1..CV-5.

| CV | Provisional content (directed items) | Rationale (executor-side) |
|----|--------------------------------------|---------------------------|
| CV-1 | Item 1 (`chorais registry inspect` execution) + Item 7 (inspector consumes reconciled substrate) | Both are the inspector surface: one is the rendered execution, the other proves what substrate that execution resolves |
| CV-2 | Item 3 (registry creation) + Item 4 (registry admission) | Both are substrate-lifecycle write paths (construct; register through verbatim methods) |
| CV-3 | Item 5 (registry retrieval) | Read path through category registries + hub facade |
| CV-4 | Item 6 (runtime round-trip) | Full write→resolve→invoke→typed-failure cycle end to end |
| CV-5 | Item 2 (execution-path verification) + Item 8 (retired-adapter execution impossibility) | Both prove the *execution topology*: live callers route through the reconciled substrate; the retired path cannot execute at all |

---

## 2. Per-item evidence table

| # | Item | Evidence instrument | Command (run from repo root) | Result |
|---|------|--------------------|------------------------------|--------|
| 1 | `chorais registry inspect` executes and renders | CLI console script (entry point `chorais = "chorais.cli.main:main"`, `pyproject.toml [project.scripts]`); handler `chorais/cli/main.py:1312-1332`; output artifact saved | `.venv/bin/chorais registry inspect` | Exit 0; JSON: `registry_type: local`, 21 entries (16 personas, 5 clusters, namespace `stdlib`), full summary + namespace listing. Artifact: `artifact_cli_registry_inspect.json` (7,745 bytes). Also works via `.venv/bin/python -m chorais.cli.main registry inspect` (benign runpy RuntimeWarning) |
| 2 | Execution-path verification | `scripts/evidence_a_substrate_and_runtime.py` — exercises the resolution idiom of all 4 runtime callers + typed-error behaviour; corroborated by existing hub-integration tests | `.venv/bin/python .fugue/work/REGISTRY-ARCHITECTURE/RVR-REAL-CHO-01/scripts/evidence_a_substrate_and_runtime.py`; `.venv/bin/python -m pytest tests/unit/test_ingress_runtime_hub_integration_x454.py tests/unit/test_governor_runtime_hub_integration_x473.py -q -p no:cacheprovider` | All 4 caller paths resolved through the hub facade (`IngressRuntime`, `GovernorRuntime`, `GovernorOrchestrationRuntime` methods invoked directly; `IngressRoutingRuntime` facade-branch idiom). Unknown-name failures surface typed errors with the dormant registry error as `__cause__`. Tests: **13 passed in 0.23s** |
| 3 | Registry creation | `scripts/evidence_a_substrate_and_runtime.py` §ITEM 3 — production construction pattern mirroring `sutarti/cli/main.py:356-364` | same as item 2, script A | `RuntimeRegistryHub` constructed with `hub.ingress → chorais.ingress.registry.IngressRegistry`, `hub.governors → chorais.governor.registry.GovernorRegistry`; both `BaseCategoryRegistry` subclasses; neutralised accessors `None`; dormant `_entries` substrate `{}` |
| 4 | Registry admission | `scripts/evidence_a_substrate_and_runtime.py` §ITEM 4 — verbatim `register` / `register_backend` / `register_capabilities` | same as item 2, script A | Ingress: 2 names admitted via `register()`/`register_backend()` + capabilities. Governors: 2 names admitted via `register_backend()`/`register()` (conformance-asserted); non-conformant admission rejected with `GovernorBackendConformanceError`; Base machinery not invoked (`_entries` stayed `{}`) |
| 5 | Registry retrieval | `scripts/evidence_a_substrate_and_runtime.py` §ITEM 5 — `get` / `list` / `capabilities` / facade / identity | same as item 2, script A | `get`, `list`, `capabilities` all correct on both registries; facade identity holds: `hub.resolve_*_backend(name) is hub.<category>.get(name)` → `True`; `hub.ingress is hub.get_registry("ingress")` → `True` (same for governors) |
| 6 | Runtime round-trip | `scripts/evidence_a_substrate_and_runtime.py` §ITEM 6 — register → facade resolve → invoke → typed failure | same as item 2, script A | Ingress: resolve → `capabilities()` returns `IngressBackendCapabilities(...)`. Governor: resolve → `evaluate_token_budget(...)` → `GovernorDecision(is_allowed=True, reason='ephemeral-budget-check')`. Failure paths: facade raises `IngressBackendNotFoundError` / `GovernorBackendNotFoundError` (typed registry-error subclasses); duck-typed fallback branch (registry surface without facade) also resolves |
| 7 | Inspector consumes reconciled substrate | `scripts/evidence_b_inspector.py` — in-process instrumented replay of the CLI handler with `get_registry`/`build` recording; substrate assertions; direct `RegistryInspector` exercise | `.venv/bin/python .fugue/work/REGISTRY-ARCHITECTURE/RVR-REAL-CHO-01/scripts/evidence_b_inspector.py` | Loader built 1 `RuntimeRegistryHub`; `get_registry` invoked 18× across the 9 extraction categories, every resolved registry a `BaseCategoryRegistry` subclass; with dormant categories present (builder `with_registry` route) `hub.ingress`/`hub.governors` are instances of the reconciled classes with identity `get_registry(cat) is hub.<cat>` and facade resolution working; `RegistryInspector.inspect_local_registry` renders 2 partitions / 2 entries from substrate-derived state |
| 8 | Retired adapter execution impossible | `scripts/evidence_c_impossibility.py` + grep scans | `.venv/bin/python .fugue/work/REGISTRY-ARCHITECTURE/RVR-REAL-CHO-01/scripts/evidence_c_impossibility.py` | `importlib.import_module("chorais.execution.registry_entry_boundary_adapter")` → **ModuleNotFoundError** ("No module named 'chorais.execution.registry_entry_boundary_adapter'"); module absent on disk, no `.pyc` under `chorais/execution/__pycache__/`; **zero** live references to the retired dotted path under `chorais/`, `sutarti/`, `tests/`, `contracts/`, `pyproject.toml`; retained root adapter `chorais.registry_entry_boundary_adapter` imports cleanly (all 34 bare-name references point to the retained root module) |

---

## 3. Item detail

### Item 1 — `chorais registry inspect`

Invocation (console script is the canonical entry point; `python -m chorais.cli.main` also works):

```sh
.venv/bin/chorais registry inspect        # exit 0, stdout JSON, stderr empty
```

Code path executed: `pyproject.toml [project.scripts] chorais = "chorais.cli.main:main"` → `chorais/cli/main.py:592-606` (`registry` subparser + `inspect` sub-subparser) → handler `chorais/cli/main.py:1312-1332` → `chorais/cli/registry_loader.load_registry(workspace_roots=[Path.cwd()])` → JSON to stdout.

Rendered summary (from the saved artifact `artifact_cli_registry_inspect.json`):

```json
{
  "registry_type": "local",
  "total_entries": 21,
  "summary": {
    "by_category": {"clusters": 5, "personas": 16},
    "by_namespace": {"stdlib": 21},
    "by_type": {"Arbiter": 1, "DivergentExplorer": 1, "Mediator": 1,
                "OutcomeReviewer": 1, "Synthesiser": 1,
                "adversarial.AdversarialCritic": 1, "adversarial.ChaosMonkey": 1,
                "adversarial.DevilsAdvocate": 1, "adversarial.RedTeamOperator": 1,
                "core.Analyst": 1, "core.Creative": 1, "core.Ethicist": 1,
                "core.Researcher": 1, "core.SafetyOfficer": 1, "core.Strategist": 1,
                "specialists.Critic": 1, "specialists.Engineer": 1,
                "specialists.Historian": 1, "specialists.Librarian": 1,
                "specialists.Linguist": 1, "specialists.Optimiser": 1},
    "total_entries": 21
  },
  "entries_by_namespace": {"stdlib": [ ...21 entries, category personas/clusters... ]}
}
```

The working directory (repo root) provides the registry state the inspector renders (stdlib + hub path). No test fixture population was required for the CLI to render meaningfully.

### Item 2 — execution-path verification

Script A exercised the exact resolution idiom of the 4 directed runtime callers against a production-pattern hub:

- `chorais/execution/ingress/runtime.py:146-151` — `IngressRuntime._resolve_backend_from_registry(ctx, cfg)` → facade branch → `EphemeralIngressBackend`.
- `chorais/execution/governor/runtime.py:223-226` — `GovernorRuntime._resolve_backend_from_registry(ctx, cfg)` → facade branch → `EphemeralGovernorBackend`.
- `chorais/execution/governor/orchestration_runtime.py:124-127` — `GovernorOrchestrationRuntime._resolve_backend_from_registry(ctx, {"backend_name": ...})` → facade branch → `EphemeralGovernorBackend`.
- `chorais/execution/ingress/routing_runtime.py:188-192` — the `IngressRoutingRuntime` facade-branch idiom (`getattr(registry, "resolve_ingress_backend", None)` → callable → `resolver(name)`) resolved the backend.

Typed-error behaviour preserved through caller paths (unknown backend name):

```
IngressRuntime      -> chorais.ingress.models.IngressRouteError
                       (isinstance of IngressRegistryError: True, __cause__: IngressBackendNotFoundError)
GovernorRuntime     -> chorais.governor.models.GovernorEscalationError
                       (__cause__: GovernorBackendNotFoundError)
GovernorOrchestrationRuntime -> chorais.governor.models.GovernorEscalationError
                       (__cause__: GovernorBackendNotFoundError)
```

Corroborating existing test suite (read-only run): `tests/unit/test_ingress_runtime_hub_integration_x454.py` + `tests/unit/test_governor_runtime_hub_integration_x473.py` → **13 passed in 0.23s**.

### Item 3 — registry creation

Production construction pattern (mirrors `sutarti/cli/main.py:356-364`; the engine site `sutarti/engine/runtime/engine.py:996-997` uses the same `ingress=IngressRegistry(), governors=GovernorRegistry()` wiring):

```python
hub = RuntimeRegistryHub(
    providers=ProviderRegistry(), memory=MemoryRegistry(), safety=SafetyRegistry(),
    ingress=IngressRegistry(), governors=GovernorRegistry(),
    personas=PersonaRegistry(), clusters=ClusterRegistry(),
)
```

Observed: `hub.ingress` → `chorais.ingress.registry.IngressRegistry`; `hub.governors` → `chorais.governor.registry.GovernorRegistry`; `issubclass(IngressRegistry, BaseCategoryRegistry)` and `issubclass(GovernorRegistry, BaseCategoryRegistry)` both `True`; neutralised Base accessors `get_entry / iter_entries / get_metadata_extensions / get_capabilities / attach_diagnostic` are `None` at class level on both classes; dormant Base `_entries` substrate is `{}` on both instances; typed errors confirmed (`IngressBackendNotFoundError < IngressRegistryError` (canonical, `chorais/registry_errors.py:20`); `GovernorBackendNotFoundError < GovernorRegistryError`).

### Item 4 — registry admission

Through the verbatim register methods (zero semantic migration confirmed — Base registration machinery not invoked):

- Ingress: `register("ephemeral-ingress", backend)`, `register_backend(...)`, `register_capabilities(...)` → `list()` = `['ephemeral-ingress', 'ephemeral-ingress-alias']`; `_entries` remained `{}`.
- Governors: `register_backend("ephemeral-governor", backend)` (conformance-asserted), `register(...)` alias → `list()` = `['ephemeral-governor', 'ephemeral-governor-alias']`; `_entries` remained `{}`.
- Conformance guard live on the dormant registry: `governors.register_backend("nonconformant", object())` → rejected with `GovernorBackendConformanceError: 'object' does not conform to GovernorBackend protocol...`.

### Item 5 — registry retrieval

```
ingress.get('ephemeral-ingress')            -> EphemeralIngressBackend
ingress.list()                              -> ['ephemeral-ingress', 'ephemeral-ingress-alias']
ingress.capabilities('ephemeral-ingress')   -> IngressBackendCapabilities(supports_multi_route=False, supports_confidence_scores=True, metadata=mappingproxy({}))
governors.get('ephemeral-governor')         -> EphemeralGovernorBackend
governors.list()                            -> ['ephemeral-governor', 'ephemeral-governor-alias']
governors.capabilities('ephemeral-governor')-> GovernorBackendCapabilities(supports_token_tracking=True, supports_concurrency_tracking=True, supports_rate_limits=True, metadata=mappingproxy({}))
hub.resolve_ingress_backend('ephemeral-ingress')   -> EphemeralIngressBackend   (identity with category-registry get(): True)
hub.resolve_governor_backend('ephemeral-governor') -> EphemeralGovernorBackend  (identity with category-registry get(): True)
hub.ingress   is hub.get_registry('ingress')   -> True
hub.governors is hub.get_registry('governors') -> True
```

### Item 6 — runtime round-trip

Register → resolve via facade → invoke:

```
ingress:  register -> hub.resolve_ingress_backend -> backend.capabilities()
          -> IngressBackendCapabilities(supports_multi_route=False, supports_confidence_scores=True, ...)
governor: register -> hub.resolve_governor_backend -> backend.evaluate_token_budget(
             TokenUsage(10,5,15,'ephemeral'), TokenBudget(max_total_tokens=100))
          -> GovernorDecision(is_allowed=True, reason='ephemeral-budget-check')
```

Failure paths (typed errors preserved through the facade):

```
hub.resolve_ingress_backend('missing-backend')   -> chorais.ingress.registry.IngressBackendNotFoundError:
    "Ingress backend 'missing-backend' not found in registry"
hub.resolve_governor_backend('missing-backend')  -> chorais.governor.registry.GovernorBackendNotFoundError:
    "Governor backend 'missing-backend' not found in registry"
```

Duck-typed fallback branch (registry surface exposing only the category registry, no facade): `legacy.ingress.get('ephemeral-ingress')` → `EphemeralIngressBackend`.

### Item 7 — inspector execution consumes the reconciled substrate

Instrumented in-process replay (`scripts/evidence_b_inspector.py`): `RuntimeRegistryHub.get_registry` and `RuntimeRegistryHubBuilder.build` were monkeypatched in-process (restored in `finally`) and `chorais.cli.registry_loader.load_registry(workspace_roots=[repo root])` — the exact call the CLI inspect handler makes at `chorais/cli/main.py:1315` — was executed.

Recorded execution path:

- 1 `RuntimeRegistryHub` built via `RuntimeRegistryHubBuilder.build()` (`chorais/cli/registry_loader.py:180-195`).
- `hub.get_registry(category)` invoked 18× across the loader's 9 extraction categories (`registry_loader.py:245-255`): `clusters, memory, personas, pipe_chains, pipes, providers, safety, scenas, workspace`.
- Every resolved registry is a `BaseCategoryRegistry` subclass (printed per-category with module+class).

Substrate assertions (runtime, not static):

- `isinstance(hub.ingress, IngressRegistry)` and `isinstance(hub.governors, GovernorRegistry)` → `True` on a hub built through the inspector's own consumption surface (`RuntimeRegistryHubBuilder.with_registry("ingress", IngressRegistry()).with_registry("governors", GovernorRegistry()).build()` — the surface a populated runtime workspace uses).
- `issubclass(IngressRegistry, BaseCategoryRegistry)` / `issubclass(GovernorRegistry, BaseCategoryRegistry)` → `True`.
- Neutralised accessors (`get_entry`, `iter_entries`, `get_metadata_extensions`, `get_capabilities`, `attach_diagnostic`) are `None` at class level on both reconciled classes.
- Identity: `hub.get_registry("ingress") is hub.ingress` → `True`; same for governors — the inspector's `get_registry` route and the hub category properties (`chorais/execution/hub.py:2398-2403`) resolve the same objects, and the facade methods (`hub.py:2405-2411`) delegate to those properties.
- Facade resolution on the inspector hub: `resolve_ingress_backend("inspected-ingress")` / `resolve_governor_backend("inspected-governor")` returned the registered backends.
- `RegistryInspector.inspect_local_registry` (`chorais/cli/registry_inspector.py:133-162`) exercised directly with state derived from the reconciled categories (`partitions: ingress, governors`) → rendered `{"registry_type": "local", "partition_count": 2, "total_entries": 2, ...}`.

Additional corroboration via the documented fixture populator (`tests/full_pipeline/fixtures/registry.py:203-208`, read-only import):

```
fixture.ingress  : IngressRegistry  | BaseCategoryRegistry subclass: True | backends: ['mock-ingress']
fixture.governors: GovernorRegistry | BaseCategoryRegistry subclass: True | backends: ['mock-governor']
fixture hub: hub.ingress is fixture.ingress -> True
hub.resolve_ingress_backend('mock-ingress')   -> DeterministicIngressBackend
hub.resolve_governor_backend('mock-governor') -> DeterministicGovernorBackend
```

### Item 8 — retired adapter execution impossible

```
importlib.import_module("chorais.execution.registry_entry_boundary_adapter")
  -> ModuleNotFoundError: No module named 'chorais.execution.registry_entry_boundary_adapter'
```

Supporting facts (script C):

- `chorais/execution/registry_entry_boundary_adapter.py` does not exist on disk; no stale `__pycache__` artefact for it under `chorais/execution/__pycache__/` (the `.pyc` at `chorais/__pycache__/registry_entry_boundary_adapter.cpython-312.pyc` belongs to the **retained root adapter** and is expected).
- Live reference scan (`grep -rn --include=*.py|*.toml|*.cfg|*.ini "execution.registry_entry_boundary_adapter"` over `chorais/`, `sutarti/`, `tests/`, `contracts/`, `pyproject.toml`, excluding `__pycache__`): **zero matches**.
- Bare-name scan: all 34 references to `registry_entry_boundary_adapter` under the live trees import `chorais.registry_entry_boundary_adapter` (the retained root module — 17+ importers incl. `chorais/registry/base_registry.py:17`, `chorais/execution/hub.py:65`, `chorais/execution/discovery.py:70`, cluster/memory/persona/providers/safety/pipes/scena/workspace registries, and test files). Zero references to the retired `execution.` dotted path.
- Retained root adapter still importable: `importlib.import_module("chorais.registry_entry_boundary_adapter")` → module at `/Users/calum.shaw-mackay/dev/chorais/chorais/registry_entry_boundary_adapter.py`, public surface intact (`RegistryEntry`, `BoundaryDiagnostic`, `BoundaryContext`, `construct_registry_entry`, `attach_boundary_metadata`, `run_discovery_security_gate_authoritative`, `record_boundary_diagnostics`, ...).
- `archive/` (retired RET-1 estate copies) contains 0 files referencing the retired dotted path (out of scope regardless; recorded for completeness).
- `sys.modules` hygiene: nothing registered under the retired name after import attempts.

---

## 4. Deviations and notes

1. **RVR-REAL-01 not supplied** — the CV-1..CV-5 grouping in §1 is executor-side provisional and flagged for the RVR-REAL-CHO-01 Review. No authority act is asserted or implied by this document.
2. **Inspector wiring nuance (factual finding, not a defect):** the CLI `registry inspect` local path (`chorais/cli/main.py:1312-1332`) consumes registry state through `RegistryLoader` (stdlib extraction + hub extraction), not through the `RegistryInspector` class; the loader's hub extraction loop (`registry_loader.py:245-268`) iterates 9 categories and **excludes** `ingress`/`governors`, so the dormant registries' neutralised accessors are never reached by that loop (behaviour preserved by exclusion). `RegistryInspector.inspect_local_registry` / `inspect_distributed_registry` were additionally exercised directly (Part 3 of script B; the CLI `distributed-inspect` handler at `main.py:1342-1371` currently queries a runtime endpoint over HTTP rather than instantiating `RegistryInspector`).
3. **Inspector-built hub from repo cwd contains no `ingress`/`governors` categories** — `RuntimeRegistryHubBuilder` does not add them by default (they enter the hub only via `with_registry(...)`/`extra_registries`, or via the explicit construction sites in `sutarti/`). The dormant-categories-present demonstration therefore used the builder `with_registry` surface, which is the documented route a populated runtime workspace would take.
4. **Runtime-caller exercise depth:** the 4 callers were verified by invoking the real caller classes' `_resolve_backend_from_registry` methods (and, for `IngressRoutingRuntime`, its exact facade-branch idiom) with minimal duck-typed contexts, rather than full pipeline scaffolding (`route()`/`evaluate()` require complete `ExecutionContext`/`ScenaContext` graphs, which would add scaffolding without changing the resolution path under verification). The 13 existing hub-integration tests (x454, x473) corroborate the runtime paths end to end.
5. **`python -m` invocation note:** `python -m chorais.cli.main registry inspect` works (exit 0, identical output) but emits a benign `runpy` `RuntimeWarning` because `chorais.cli.main` is imported by `chorais.cli`. The console script `chorais` is the canonical entry point and was used for the recorded artifact.
6. **No semantic drift observed:** all typed-error surfaces, conformance guards, and lookup semantics behaved identically through the reconciled dormant-subclass substrate; the Base `_entries` substrate stayed empty through admission in every run.
7. **Bytecode note:** a compiled artefact for the retained root adapter exists at `chorais/__pycache__/registry_entry_boundary_adapter.cpython-312.pyc` (expected; pre-existing, not created by this validation). No bytecode for the retired module exists anywhere.
8. **Immutability of evidence:** the three scripts and the CLI artifact are stored under `.fugue/work/REGISTRY-ARCHITECTURE/RVR-REAL-CHO-01/` and are re-runnable from the repo root with the project venv (`.venv/bin/python`); every command in this document was executed on 2026-11-26 with Python 3.12.16. No code-tree or repo-config file was created, modified, or deleted; nothing was committed.

## 5. Evidence artefacts

```
.fugue/work/REGISTRY-ARCHITECTURE/RVR-REAL-CHO-01/
├── D-RVR-CHO-1-operational-validation-evidence.md      (this document)
├── artifact_cli_registry_inspect.json                  (Item 1: full CLI stdout, 7,745 bytes)
├── artifact_cli_registry_inspect.stderr.txt            (Item 1: empty, 0 bytes)
└── scripts/
    ├── evidence_a_substrate_and_runtime.py             (Items 2, 3, 4, 5, 6 + substrate invariants)
    ├── evidence_b_inspector.py                         (Items 1 replay, 7)
    └── evidence_c_impossibility.py                     (Item 8)
```
