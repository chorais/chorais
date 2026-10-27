# ECOS-D:1 — Plugin Contract & Registration-Surface Formalisation

```text
Work unit:      ECOS-D:1 (canonical identifier, FM-M2)
Friendly name:  Plugin Contract & Registration-Surface Formalisation
Tranche:        ECOS-D — Plugin Formalisation & Architecture — 1st Pass (DECOR-ECOS.4, ACTIVE)
Branch:         ECOS (programme: ECOS-ecosystem-expansion)
Date:           2026-10-21
Session:        ECOS-D-OPEN-01 (session-log.md)
Mode:           ECOS Evidence-First Governance, Plugin Formalisation
Executor:       Current Fugue Executor
Tech Lead:      figurativelycthulhu
Status:         COMPLETE
```

**Constraints honored:** architecture-led per **D-R2** — the formalisation is the deliverable; the single code artefact (a real-wired validation test, §7) is foundational plugin-substrate validation explicitly authorised by the adopted D-R2 clarification ("plugin discovery, plugin registration … where those capabilities are required to validate or realise the architecture"); no provider-feature delivery; **P-S4** suite discipline residual-aware (no full-suite regression introduced; new tests pass); **P-S5** real-wired discipline honored — the validation installs a genuine distribution and mocks nothing; **P-S6** no commits made; **P-S7** no speculative implementation beyond the approved stream (no runtime code changed); **P-S8** no impasse encountered; **D-R6/DP-7** claim boundaries held (§8 records recommendation only, closes nothing); protected areas (`docs/adr/`, `docs/design/`, `docs/architecture/`) untouched — no ADR drafted or approved by this record (interview Q11); ADR-0095–0100 consumed as binding baseline, never re-litigated; Blueprint domain untouched (U-C5-1); ECOS-C findings not reopened.

---

## 0. Governance Links (five-link chain, `fugue-governance/work-model.md` §4)

| Link | Reference |
|---|---|
| **Charter** | `ECOS-C/SUCCESSOR_TRANCHE_CHARTER.md` §6 items 1–2 (plugin contract formalisation; registration/manifest surface census), §10 stream R-1; approved `APPROVED WITH AMENDMENTS` under **AD-ECOS-D-CHARTER-01** (2026-10-21). |
| **DECOR** | `.fugue/history/ECOS-ecosystem-expansion/ECOS-D/DECOR.md` — anchor **DECOR-ECOS.4**; commissioned unit frame row ECOS-D:1 ("Plugin contract & registration-surface formalisation … U-C1-2 census"); rulings D-R1…D-R6 binding; DESIGN-05 consumption block row 1 (plugin-injected category mechanism incl. `get_entry` fallback population question; registration ingestion paths). |
| **Work unit** | This record. Commissioned through the DECOR-ECOS.4 unit frame accepted unamended by the ECOS-D Activation Grant (2026-10-21). FM-M2 canonical ID `ECOS-D:1`. |
| **Evidence** | §4 (as-found census), §6 (contract-gap register), §7 (real-wired validation). Every determination carries `<path> <locator>`. Labels: **KNOWN** (directly evidenced), **INFERRED** (reasoned, inference stated), **UNKNOWN** (not established). |
| **Reconciliation** | **PENDING** — disposition occurs at tranche reconciliation; no reconciliation claim is made here. |

## 1. Purpose of This Work Unit

ECOS-D:1 formalises the plugin contract and the plugin registration surfaces of the runtime: **what a plugin is**, **what it may inject**, **which boundaries it crosses**, and **how registration operates** (registry families, `extra_registries` intake, category entry points `{prefix}.registry_providers`). It executes the **U-C1-2 census** (plugin-category instance population) as contract input. Output feeds the tranche capability expectation — a recorded formalisation posture aligned against the ratified ECOS-C baseline (`DECOR.md` §Exit Expectations) — and downstream unit ECOS-D:4 (intake/fallback architecture). It classifies and formalises; it approves nothing (interview Q11) and closes no unknown unilaterally (§8).

**Baselines consumed (binding):** ADR-0095 (four-domain separation; participation without collapse), ADR-0097 (RegistryHub composite substrate; H1 category-registry composition incl. plugin-injected categories; **F9: the hub hosts no registration** — registration is registry-side), ADR-0098 (participation model; registration row: capability I, trait P, constraint E, identity P), ADR-0099 (canonical vocabulary: *Discovery*, *Resolution*, *Registration* context), ADR-0100 (identity model; Registry Identity category 1 — authority in the registration and contract layer, not the hub), DESIGN-02 (domain interaction model), DESIGN-05 (ECOS-D consumption block).

## 2. Method — Survey Performed (with locators)

1. **Loader census:** `execution/discovery.py` read at `RegistryExtensionLoader` L149–300 (constructor, read-only views, `scan_entry_points` L263–289) and `_load_entry_point` L301–430 (gate stack); `RegistryCategoryLoader` L683–843.
2. **Protocol census:** `execution/runtime_registry.py` read in full (57 lines).
3. **Hub intake census:** `execution/hub.py` — `extra_registries` intake L236/L280–284; immutability L314–318; `__getattr__` L327–331; `get_registry` L2344–2370; `categories()` L2408–2411; `list_registries` L2413–2415; `list_entries` L2417–2431; `get_entry` L377–417.
4. **Builder wiring census:** `discovery.py` `discover()` L2048–2180 (precedence), category injection L2705–2720, entry-validation loops L2722–2760.
5. **Precedence contract:** `registry_precedence_overlay_contract.py` L17–25 (canonical layer identifiers), L51–60 (six-layer rule order).
6. **Installed-population census (U-C1-2):** `chorus_runtime.egg-info/entry_points.txt`; `pyproject.toml` (entry-point tables); both virtualenvs' `*.dist-info/entry_points.txt` files (17 distributions each); filesystem scan for `plugin.yaml` / `plugins/` directories relevant to this mechanism; `chorais/web/plugins/schema.py` and `chorais/web/plugins/metadata.py` (the unrelated web-UI plugin system).
7. **Real-wired validation:** new test module `tests/unit/test_ecosd_plugin_substrate_real_wired.py` executed under `.venv/bin/python -B -m pytest` (Python 3.12.13); evidence captured to `tests/results/ECOS/ECOS-D/ECOS-D-1-4-real-wired-plugin-substrate-testrun.{log,xml}`.
8. **Baseline reads:** ADR-0095, ADR-0097, ADR-0100 read in full; ADR-0096/0098/0099, DESIGN-02, DESIGN-05 consumed as binding-constraint digests.

## 3. Recorded Baseline Expectations (verbatim basis)

> "The intent is to establish the discovery, registration, dependency, capability, categorisation, trust, and loading mechanisms that make those future capabilities operable. … Architecture remains primary. Implementation remains subordinate to architecture. Provider delivery is not the goal. Plugin substrate realisation is the goal." — Authority Context (FM-M3), `DECOR.md` §Authority Context.

> "ECOS-D is authorised to implement foundational plugin-substrate capabilities where those capabilities are required to validate or realise the architecture. Examples include: plugin discovery, plugin registration, plugin manifests, plugin dependency declarations, plugin capability declarations, plugin categorisation, plugin loading, plugin lifecycle infrastructure. This authority does not extend to provider-feature delivery." — D-R2 Authority Clarification, `DECOR.md` (verbatim).

> "RegistryHub is not: … a registration host. Absence of these is recorded evidence (F1–F9), not a deficiency finding." — ADR-0097 §Decision 2.

## 4. Evidence — The Registration Estate as Found

### 4.1 Two injection tiers over six entry-point groups (KNOWN)

All plugin discovery lives in `execution/discovery.py` (~3,300 lines):

- **Extension tier** — `RegistryExtensionLoader` (L149–680) scans five groups: `chorus.providers`, `chorus.memory`, `chorus.safety`, `chorus.pipes`, `chorus.scenas` (`scan_entry_points` L263–289; `_scan_group` L295–299). Loaded objects are instantiated if bare classes and stored per category bucket keyed by entry-point name.
- **Category tier** — `RegistryCategoryLoader` (L683–843) scans one group: `chorus.registry_providers` (group string L731). Each entry point must resolve to a `RegistryProvider` with `category_name` and `create_registry()`; the produced registry becomes a **whole new hub category**.
- Default namespace prefix `chorus` is hardcoded in three constructors (L169, L691) and the builder (L2050). No contract record defines the reserved namespace; group names exist by convention only.

### 4.2 Protocols and their enforcement shape (KNOWN)

`execution/runtime_registry.py` (57 lines):

- `RuntimeRegistry` protocol — `get`, `list`, `capabilities` (L9–20).
- `RegistryProvider` protocol — `category_name` property + `create_registry()` (L23–32).
- `assert_runtime_registry(registry, category)` — shape assertion (L46–49); failure raises `RegistryProtocolError` (L35–43).

Enforcement is **shape-only**: any object exposing the three verbs satisfies the protocol; no behavioural, metadata, or identity contract is checked at the loader boundary. `RegistryCategoryLoader` calls `assert_runtime_registry` at L780. Category names are validated only as non-empty strings (L740–741) — the 8-value `RegistryCategory` enum (`canonical_registry_contract.py` L39–49) is **not** enforced at intake; a plugin may declare a category outside the enum (real-wired confirmation §7). Entry version at category intake is hardcoded `"1.0.0"` (L783).

### 4.3 Gate stack — and its tier asymmetry (KNOWN)

- **Extension tier:** per entry point, a pre-load security gate X8419 (`run_discovery_security_gate_authoritative`, `_load_entry_point` L332–374; signature metadata defaults `missing` L327–330) → `ep.load()` (L376) → X.9 gate (`run_x9_gate_with_session_log` L378–385; rejection recorded L386–420). Pipe discovery deliberately keeps X7.4 shadow semantics (warning-first, L304–313; failure code X7B98).
- **Category tier:** X.9 gate only (L744–777). **No pre-load X8419 gate exists for `chorus.registry_providers`** — the tier that injects whole categories runs one gate fewer than the tier that injects objects into existing categories.

### 4.4 Hub intake paths (KNOWN)

- **Direct construction:** `RuntimeRegistryHub.__init__` accepts `extra_registries` (L236): non-string names raise `TypeError` (L280–284); registries are guarded against the `RuntimeRegistry` protocol (`RegistryProtocolError`). **No collision guard exists on this path** — a plugin-injected category named `providers` silently replaces the core category registry.
- **Builder path:** `RuntimeRegistryHubBuilder` — plugin categories from the category loader are injected under `extra_categories` after excluding the eight core keys `{providers, memory, safety, personas, clusters, pipes, workspace, scenas}` (`discovery.py` L2715–2719); `pipe_chains` is force-added (L2720). Builder-path discovered entries never override statically supplied core registries under default (static) precedence (L2705–2713).
- **Hub shape:** immutable after construction (L314–318); `__getattr__` resolves category attributes (L327–331); `categories()` returns all keys "including plugin-injected ones" (L2408–2411); `get_registry` raises `KeyError` for unknown categories (L2344–2370 — docstring still claims 'One of "providers", "memory", "safety"').

### 4.5 Precedence participation (KNOWN, with recorded drift)

- `discover(override_precedence=…)` (L2048–2180): under static (default) precedence, discovered registries fill only categories missing static entries (e.g. L2113); under dynamic precedence, discovered registries win.
- **Vocabulary drift:** emitted precedence `layer` values `"loader_discovery"` / `"runtime_registry_hub"` (L2115–2140) do not match the canonical layer identifiers `loader_discovery_source` etc. (`registry_precedence_overlay_contract.py` L17–25; six-layer rule order L51–60: RUNTIME_HUB > WORKSPACE_OVERLAY > SCENA_OVERLAY > PLUGIN_OVERRIDE > LOADER_DISCOVERY > STDLIB_DEFAULT).
- **Dynamic asymmetry:** pipes/scenas discoveries record `plugin_override` while providers/memory/safety record `loader_discovery` — same mechanism, different recorded layers.
- **Whole-category injection records no precedence metadata** (L2174–2176): a plugin-injected category enters the hub outside the six-layer precedence accounting.

### 4.6 Error surface (KNOWN)

Per-entry-point failures are swallowed and accumulated: `load_errors` plus six diagnostic families (boundary, governance, shim, federation, precedence, load errors) on both loaders; the scan continues. The sole raise path in the discovery flow is the precedence-arbitration `RuntimeError` (L2252–2256). **Zero logging occurs anywhere in the discovery path**; `discovery_errors` are consumed only by tests. An operator installing a broken plugin receives no signal by default.

### 4.7 U-C1-2 — installed plugin-category population (KNOWN for this workspace; UNKNOWN ecosystem-wide)

- `chorus_runtime.egg-info/entry_points.txt`: 9 `console_scripts` entries; **zero `chorus.*` group entries**.
- `pyproject.toml`: **no `[project.entry-points]` / `[project.entry-points."…"]` tables**.
- Both virtualenvs (`.venv`, `.venv_py312`): 17 distributions' `entry_points.txt` files each — **no `chorus.*` group declared by any installed distribution**.
- No `plugin.yaml` and no `plugins/` directory relevant to this mechanism exists in the tree. (The web-UI has an unrelated plugin system: `chorais/web/plugins/schema.py` `PluginManifest` L102–110 and `chorais/web/plugins/metadata.py` `PluginMetadataService` scanning `./plugins` — defined, zero instances, different mechanism.)
- The only concrete `RegistryProvider` implementation in the repo is a test double (`_ToolsRegistryProvider`, `tests/unit/test_registry_category_loader_x410.py` L24–30); all loader tests exercise the surface via **mocked** `entry_points` (e.g. x410 L44–45).
- Six production builder call sites never call `.discover()`: `execution/cognition_integration.py` L118, `execution/governance_utils.py` L23, `cli/main.py` L1123, `cli/registry_loader.py` L181, `execution/golden_regeneration_runner.py` L421, `runtime/replay_engine.py` L1054 (census locators). **U-C1-2: workspace population = EXECUTED-in-tests-only / installed ZERO. Ecosystem-wide population: UNKNOWN.**

### 4.8 Packaging recipe (KNOWN absence)

No documentation, example, template, or recipe anywhere in the tree describes how to author, package, and ship a plugin for this mechanism. A plugin author must reverse-engineer `execution/discovery.py` to learn the group names, object shapes, and gate expectations.

## 5. Formalisation — The Plugin Contract (ASSESSED — ratification is an authority act)

The following model is the evidence-derived formalisation produced by this unit. It records what the mechanism already does; it defines no new runtime mechanism. Per interview Q11 this record does **not** constitute ADR/design approval; promotion to `docs/adr/` remains an authority act.

**P-1 — Plugin (definition).** A plugin is an installed Python distribution that contributes entry points under the reserved `{prefix}` namespace (default `chorus`) in one of the six recognised groups. Discovery is *findability before identity commitment* (ADR-0099 *Discovery*); a discovered plugin is not yet resolved, selected, or frozen.

**P-2 — Injection tiers (what a plugin may inject).**

| Tier | Groups | Injects | Intake gate(s) | Realised by |
|---|---|---|---|---|
| Extension | `{prefix}.providers`, `.memory`, `.safety`, `.pipes`, `.scenas` | Adapter objects into **existing** category buckets, keyed by entry-point name | X8419 pre-load → X.9 (pipes: X7.4 shadow semantics) | `RegistryExtensionLoader` |
| Category | `{prefix}.registry_providers` | **Whole new category registries** via `RegistryProvider.category_name` + `create_registry()` | X.9 only (no pre-load gate) | `RegistryCategoryLoader` → builder `extra_categories` / direct `extra_registries` |

**P-3 — Boundaries a plugin crosses (and holds).**

1. **Process boundary** — registration requires `ep.load()` real import of plugin code into the runtime process; the X8419/X.9 gates are the declared trust checkpoints for that crossing (ADR-0098 registration row: constraint E at registration).
2. **Registry-side registration** — registration is hosted by the registry/loader side, never the hub (ADR-0097 F9/D2; `RuntimeRegistryHub` defines no registration verbs). Plugin categories compose into the hub through H1 (category-registry composition) as consumed substrate.
3. **Identity boundary** — a plugin's entries participate in Registry Identity (ADR-0100 category 1) whose authority is the registration and contract layer, not the hub; today the category tier assigns hardcoded `version="1.0.0"` and namespace `"plugins"` at loader boundary / `"workspace"` at hub fallback — identity authority is effectively assumed by the loader, not declared by the plugin.
4. **Precedence boundary** — plugin injections participate in precedence only where metadata is recorded; whole-category injection currently enters outside the six-layer accounting (§4.5). Precedence authority remains in the contract layer (ADR-0097 D3).
5. **Protocol boundary** — injected registries must satisfy `RuntimeRegistry` (get/list/capabilities); providers must satisfy `RegistryProvider`. Enforcement is shape-only.
6. **Scope boundary (tranche-level)** — provider-feature delivery remains outside ECOS-D's mission (D-R2); the contract governs substrate, not provider capability.

**P-4 — Registration-surface contract (formal statement).** The registration surface of the runtime is: six entry-point groups under the reserved prefix; two-tier intake with the gate stack of P-2; `RuntimeRegistry`/`RegistryProvider` shape enforcement; hub composition via builder `extra_categories` (eight core keys protected; `pipe_chains` always present) or direct `extra_registries` (unguarded against core-key collision); error contract = accumulate-and-continue with six diagnostic families and one arbitration raise.

**P-5 — Error-surfacing contract (as found).** All per-entry-point failures accumulate into `load_errors` + diagnostic families; nothing is raised except precedence arbitration; nothing is logged; no operator-facing surfacing exists. The contract is therefore *internally complete, externally silent*.

## 6. Contract-Gap Register (PG-1…PG-10)

Recorded as architecture findings — none is fixed by this record (P-S7 restraint; each would be a runtime change requiring its own authority disposition).

| # | Gap | Evidence |
|---|---|---|
| PG-1 | **Plugin namespace undefined.** Prefix `chorus` hardcoded at three sites; group names exist by convention; no contract record names the reserved namespace or its collision rules with future namespaces. | `discovery.py` L169, L691, L2050 |
| PG-2 | **No collision guard on direct hub construction.** `extra_registries` accepts a plugin category named `providers` and silently replaces the core registry; only the builder path filters core keys. | `hub.py` L236/L280–284 vs `discovery.py` L2715–2719 |
| PG-3 | **Shape-only, enum-bypassing intake.** `category_name` accepts any non-empty string (8-value `RegistryCategory` unenforced; `pipe_chains` has no enum member); entry version hardcoded `"1.0.0"`; fallback hardcodes namespace `"workspace"`. | `discovery.py` L740–741, L783; `canonical_registry_contract.py` L39–49; `hub.py` L397–405 |
| PG-4 | **Precedence vocabulary drift + asymmetry + whole-category blind spot.** Emitted layers `loader_discovery`/`runtime_registry_hub` ≠ canonical identifiers; pipes/scenas vs providers/memory/safety asymmetry; whole-category injection records no precedence metadata. | `discovery.py` L2115–2140, L2174–2176; `registry_precedence_overlay_contract.py` L17–25, L51–60 |
| PG-5 | **Operator error-surfacing absent.** Failures swallowed into six diagnostic families; sole raise is precedence arbitration; zero logging; no operator-facing signal for a broken install. | `discovery.py` L2252–2256 (sole raise); diagnostic families L183–188, L694–698 |
| PG-6 | **Documentation drift inside the discovery estate.** `RegistryExtensionLoader` docstring says "all three category entry point groups" / Args lists three groups while five are scanned; `get_registry` docstring claims three categories while the hub holds nine-plus. | `discovery.py` L264, L162–166; `hub.py` L2350–2356 |
| PG-7 | **Two unrelated "plugin" systems.** The runtime entry-point mechanism and the web-UI `PluginManifest`/`./plugins` scanner share a name and nothing else; zero instances of either; a reader cannot discover this from names alone. | `chorais/web/plugins/schema.py` L102–110; `chorais/web/plugins/metadata.py` |
| PG-8 | **No packaging recipe.** No doc/example/template teaches plugin authorship for this mechanism. | repo-wide absence (§4.8) |
| PG-9 | **Gate-stack asymmetry.** The category tier — the higher-authority injection (whole categories) — runs X.9 only; the extension tier runs X8419 + X.9. | `discovery.py` L332–420 vs L744–777 |
| PG-10 | **Surface never validated against a real installed distribution (pre-this-record).** All prior loader tests mocked `entry_points`; zero installed instances (U-C1-2); six production builder sites never call `.discover()`. Closed for the discovery/registration substrate by this unit's real-wired validation (§7). | `tests/unit/test_registry_category_loader_x410.py` L44–45; §4.7 |

## 7. Real-Wired Validation (foundational substrate validation under D-R2 clarification)

**Artefact:** `tests/unit/test_ecosd_plugin_substrate_real_wired.py` — installs a genuine distribution (on-disk `.dist-info` with `METADATA` + `entry_points.txt`, plus an importable fixture module) on `sys.path` and drives the production discovery path through the real `importlib.metadata.entry_points`. **No `entry_points` mocking anywhere** (P-S5; DP-7). This is the first execution of the registration surface against a really-installed distribution in the repo's recorded history (PG-10).

**Result: 4 passed** (`.venv/bin/python -B -m pytest`, Python 3.12.13, 0.24s). Evidence: `tests/results/ECOS/ECOS-D/ECOS-D-1-4-real-wired-plugin-substrate-testrun.log` (+ `.xml` junit). Neighbour regression check: 29 passed across `test_ecosd_plugin_substrate_real_wired.py` + `test_registry_category_loader_x410.py` + `test_unified_runtime_registry_x27.py` + `test_runtime_registry_hub_evaluator_integration_x82i.py`.

Validated for real (ECOS-D:1 slice):

- `chorus.registry_providers` entry points are discovered from a real installed distribution; X.9 accepts a benign provider; both declared categories register (`test_registry_provider_entry_points_discovered_from_real_dist_info`).
- `RuntimeRegistryHubBuilder().discover().build()` integrates plugin categories into the hub; `categories()` includes them (H1 intake, real) (`test_builder_integrates_real_plugin_categories_into_hub`).
- **Shape-only enforcement is real:** a first fixture draft with a `get`-only registry was rejected with a typed message — `RegistryDiscoveryError("Registry field 'ledgers' must satisfy RuntimeRegistry protocol")` — confirming `assert_runtime_registry` operates at the real boundary (P-3 item 5).

Characterisation findings recorded by the real-wired run (found architecture; captured as assertions, not defects):

- Fallback-synthesised entries carry the hardcoded `(1,0,0)` version (PG-3) and hardcoded namespace `"workspace"` even for plugin-injected categories.
- The hub `get_entry` fallback's `BoundaryContext(source="runtime_hub_fallback")` marker is **consumed at construction and dropped** — `construct_registry_entry` (`registry_entry_boundary_adapter.py` L105–119) never carries it onto the entry; the synthesised entry is indistinguishable from a registry-carried entry by inspection (`metadata_extensions == {}`). Recorded as an ECOS-D:4 contract gap in that unit's record.

## 8. Unknowns & Dispositions (recommendation only — closure is an authority act)

**U-C1-2 (plugin-category instance population).** Evidence status after this census:

- *This workspace:* **KNOWN — EXECUTED-in-tests-only; installed population ZERO** (§4.7). The mechanism is exercised exclusively by tests via mocked entry points; no distribution in this workspace declares any `chorus.*` group; no production builder site invokes discovery.
- *Ecosystem-wide:* **UNKNOWN** — the workspace census cannot observe distributions outside it.

**Recommendation (for authority disposition; not closed here):** close U-C1-2 at workspace scope as *executed-in-tests-only / installed zero*, and carry the ecosystem scope as a recorded unknown attached to the plugin-architecture ADR when ratified; the contract gaps PG-1…PG-10 are the natural successor obligations for any ratifying ADR. Rationale: the census basis is complete and reproducible for this workspace; an ecosystem claim would exceed the evidence (DP-7).

## 9. Exit-Expectation Contribution

- Feeds *Capability Success* (charter §11 / `DECOR.md` §Exit Expectations): recorded formalisation artefact for the plugin contract and registration surface, aligned to ADR-0095–0100 (consumed, not re-litigated) — this record.
- Feeds ECOS-D:4 (intake/fallback architecture) and ECOS-D:2 (dependency expression enters the same namespace/manifest conversation).
- AC4 posture: formalisation does **not** create a new first-class registry system; it formalises the existing registry-side surfaces (ADR-0097 alignment: registration is not a hub responsibility).

## 10. Reconciliation

**PENDING** — to be dispositioned at ECOS-D tranche reconciliation with the evidence listed in §0/§7.

---

*Filed: ECOS-D:1 (ECOS-D — Plugin Formalisation & Architecture — 1st Pass), 2026-10-21. Status COMPLETE as a formalisation record; the §5 contract model is ASSESSED (not ratified); ADR promotion remains an authority act (interview Q11).*