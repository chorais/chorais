# ECOS-D:4 — Plugin-Injected Registry Intake & Fallback Census

```text
Work unit:      ECOS-D:4 (canonical identifier, FM-M2)
Friendly name:  Plugin-Injected Registry Intake & Fallback Census
Tranche:        ECOS-D — Plugin Formalisation & Architecture — 1st Pass (DECOR-ECOS.4, ACTIVE)
Branch:         ECOS (programme: ECOS-ecosystem-expansion)
Date:           2026-10-21
Session:        ECOS-D-OPEN-01 (session-log.md)
Mode:           ECOS Evidence-First Governance, Plugin Formalisation
Executor:       Current Fugue Executor
Tech Lead:      figurativelycthulhu
Status:         COMPLETE
```

**Constraints honored:** architecture-led (**D-R2**) — census + formalisation; no runtime change (the fallback mechanism is recorded, not modified); ADR-0097 consumed as binding (H1 = the category-registry composition layer incl. plugin-injected categories; the hub hosts no registration); **P-S5** real-wired discipline — the U-C4-2 fallback shape is validated against a genuinely installed distribution, not mocks; **P-S6** no commits; **P-S7** no speculative implementation; **D-R6/DP-7** — U-C4-2 recorded with recommendation, not closed here; protected areas untouched; ECOS-C findings consumed, not reopened.

---

## 0. Governance Links (five-link chain, `fugue-governance/work-model.md` §4)

| Link | Reference |
|---|---|
| **Charter** | `ECOS-C/SUCCESSOR_TRANCHE_CHARTER.md` §6 item 5 (plugin-injected registry intake; fallback population), §10 stream R-4; approved under AD-ECOS-D-CHARTER-01. |
| **DECOR** | `DECOR.md` — anchor DECOR-ECOS.4; unit frame row ECOS-D:4 ("`extra_registries` + `get_entry` fallback population (U-C4-2) and H1 intake path"); D-R1…D-R6 binding; DESIGN-05 consumption block row 1 (plugin-injected category mechanism incl. the `get_entry` fallback population question). |
| **Work unit** | This record. FM-M2 canonical ID `ECOS-D:4`. |
| **Evidence** | §4 (census), §6 (gap register), §7 (real-wired validation). Locators throughout; KNOWN / INFERRED / UNKNOWN labels. |
| **Reconciliation** | **PENDING.** |

## 1. Purpose of This Work Unit

ECOS-D:4 censuses and formalises the two plugin-injected registry intake paths — direct `extra_registries` construction and builder-path category injection — and the hub `get_entry` **fallback** that serves registries which have not migrated to the entry contract (**U-C4-2**: which registries are populated only through the fallback, and with what consequences). It explains H1 (hub composition responsibility, ECOS-C:4) as the structural intake point for new domains. It modifies nothing.

## 2. Method — Survey Performed (with locators)

1. **Intake-path census:** `execution/hub.py` `extra_registries` intake (L236; guard L280–284); immutability (L314–318); `__getattr__` (L327–331); `categories()` (L2408–2411); `list_entries` (L2417–2431); `get_entry` (L377–417); `get_registry` (L2344–2370); `_coerce_category`/`_canonical_category` (L1747–1765). Builder injection: `execution/discovery.py` L2705–2720.
2. **Fallback-population census:** repo-wide survey for category registries lacking `get_entry`: `governor/registry.py` (L21–72), `ingress/registry.py` (L23–85); `iter_entries` ownership check (`registry/base_registry.py` L248–250 — the only `iter_entries` provider).
3. **Contract-side census:** `construct_registry_entry` behaviour with `BoundaryContext` (`registry_entry_boundary_adapter.py` L105–119); `RuntimeRegistry` protocol (`execution/runtime_registry.py` L9–49).
4. **Real-wired validation:** `tests/unit/test_ecosd_plugin_substrate_real_wired.py` (shared with ECOS-D:1) executed real (§7); evidence `tests/results/ECOS/ECOS-D/ECOS-D-1-4-real-wired-plugin-substrate-testrun.{log,xml}`.

## 3. Recorded Baseline Expectations (verbatim basis)

> "Category-registry composition incl. plugin-injected categories … Composition surface." — ECOS-C:4 §4.1 (H1 responsibility statement, L113–117), consumed via ADR-0097 §Evidence H1.

> "Fallback for plugin-injected registries that have not migrated yet." — `execution/hub.py` L395 (in-code contract statement of the fallback's purpose).

> DESIGN-05 consumption block: ECOS-D consumes the plugin-injected category mechanism **including the `get_entry` fallback population question** (H1; U-C4-2).

## 4. Evidence

### 4.1 Intake paths (KNOWN)

| Path | Mechanism | Guards | Evidence |
|---|---|---|---|
| **Direct construction** | `RuntimeRegistryHub.__init__(extra_registries=…)` | Non-string names → `TypeError` (L280–284); `RuntimeRegistry` protocol guard → `RegistryProtocolError`; **no core-key collision guard** | `hub.py` L236, L280–284 |
| **Builder injection** | `RuntimeRegistryHubBuilder.discover()` → category loader → `extra_categories` (all discovered categories minus the eight core keys; `pipe_chains` force-added) | Core keys filtered (L2715–2719); loader-side `RegistryProvider` + X.9 gates | `discovery.py` L2705–2720; L683–843 |

The hub is immutable after construction (L314–318); plugin categories become first-class keys (`categories()` L2408–2411) resolvable via `__getattr__` (L327–331) and `get_registry` (L2344–2370).

### 4.2 The `get_entry` fallback (KNOWN)

`hub.get_entry(category, name)` (L377–417): if the category registry implements `get_entry`, the primary identity-then-validate path runs (L380–393). Otherwise the **fallback** executes (L395–417): `registry.get(name)` → synthetic `construct_registry_entry({"name", "version": "1.0.0", "adapter"}, BoundaryContext(boundary="runtime_hub_resolution", namespace="workspace", source="runtime_hub_fallback"))` → entry validation + canonical evaluators + enforcement hooks. The fallback **bypasses registry-carried metadata** — the synthetic entry's `metadata_extensions` start empty.

### 4.3 U-C4-2 — fallback-only population (KNOWN)

- `iter_entries` exists **only** on `BaseCategoryRegistry` (`registry/base_registry.py` L248–250). The nine BaseCategoryRegistry-backed categories therefore expose full entry enumeration and avoid the fallback.
- **Fallback-only registries:** the governor registry (`governor/registry.py` L21–72) and the ingress registry (`ingress/registry.py` L23–85) implement the `RuntimeRegistry` verb set (get/list/capabilities) but **no `get_entry`** — their entries resolve exclusively through the fallback.
- **`list_entries` three-stage contract** (L2417–2431): `iter_entries()` → else (`list()` AND `get_entry()` both callable) → else `[]`. A registry without `get_entry` therefore returns **`[]` from `list_entries` regardless of its contents** — governors, ingress, and any plugin category shaped likewise are structurally **invisible to entry enumeration** while remaining individually resolvable via `get_entry`.
- Any plugin-injected category whose registry lacks `get_entry` joins the fallback-only population automatically (real-wired confirmation, §7).

### 4.4 Observability consequences (KNOWN — real-wired)

- The synthesised entry carries hardcoded `version (1,0,0)` (PG-3) and hardcoded namespace `"workspace"` — even for plugin-injected categories.
- **The fallback source marker is dropped:** `BoundaryContext(source="runtime_hub_fallback")` is consumed at construction and never carried onto the entry (`construct_registry_entry`, `registry_entry_boundary_adapter.py` L105–119, reads only `entry_id`/`category`/`namespace`/`version`/payload). A fallback-synthesised entry is **indistinguishable from a registry-carried entry** by inspection of the returned artefact.
- Existing golden tests only assert the fallback's **absence** on scena paths (`tests/mvp/hub/test_snapshot_authority_golden_x1222.py` L166–174; `tests/mvp/scena/test_scena_large_graph_golden_x1233.py` L56–64) — no test asserted the fallback's positive contract before this unit's real-wired validation.

## 5. Formalisation — H1 Intake & Fallback Architecture (ASSESSED)

**P-1 — Intake surface.** New domains enter the hub through exactly two intake paths (§4.1). The builder path is the governed path (core-key protection, loader gates); the direct path is the expedient path (protocol guard only, no collision protection). H1 (category-registry composition) is the responsibility that hosts both; consistent with ADR-0097, the hub hosts composition — not registration.

**P-2 — Fallback contract (as found).** A registry may satisfy `RuntimeRegistry` without `get_entry`; the hub then synthesises entries on demand with: identity `name`, hardcoded `1.0.0` version, `workspace` namespace, empty metadata, and **no observable marker** of fallback provenance. The fallback is a compatibility shim for un-migrated registries — including every plugin category that arrives minimal.

**P-3 — Population contract.** Entry enumeration (`list_entries`) is available only to registries exposing `iter_entries` (BaseCategoryRegistry) or a `list`+`get_entry` pair. Fallback-only registries are individually addressable but collectively unenumerable. For the plugin architecture this means: **a plugin category that does not adopt the entry contract gets invisible enumeration as its default posture.**

**P-4 — Successor obligation (stated, not designed).** A ratifying plugin-architecture ADR must decide: (a) whether plugin intake requires `get_entry`-capable registries (closing the fallback for plugins), or (b) whether the fallback becomes a first-class plugin path with carried provenance and metadata carriage. Both are authority acts (DESIGN-05 L57); this record neither designs nor recommends between them beyond noting that P-S5-validated substrate work would be required for either.

## 6. Contract-Gap Register (FB-1…FB-5)

| # | Gap | Evidence |
|---|---|---|
| FB-1 | **Collision-guard asymmetry.** Direct `extra_registries` intake accepts a plugin category named `providers` and silently replaces the core registry; only the builder path filters core keys. | `hub.py` L236/L280–284 vs `discovery.py` L2715–2719 |
| FB-2 | **Fallback provenance is dropped.** The `runtime_hub_fallback` source marker exists only in code; the synthesised entry carries no marker, empty metadata — consumers cannot distinguish fallback synthesis from registry-carried resolution. | `hub.py` L395–417; `registry_entry_boundary_adapter.py` L105–119; real-wired §7 |
| FB-3 | **Synthesis hardcodes identity fields.** Version `(1,0,0)` and namespace `"workspace"` regardless of plugin category. | `hub.py` L397–405; real-wired §7 |
| FB-4 | **Structural enumeration blindness.** Fallback-only registries (governors, ingress, minimal plugin categories) always return `[]` from `list_entries`; discovery over the hub cannot see their populations. | `hub.py` L2417–2431; `registry/base_registry.py` L248–250 |
| FB-5 | **Whole-category intake bypasses precedence accounting.** Plugin-injected categories record no precedence metadata (cross-ref ECOS-D:1 PG-4); the intake architecture has no precedence story for new domains. | `discovery.py` L2174–2176 |

## 7. Real-Wired Validation (shared artefact with ECOS-D:1)

`tests/unit/test_ecosd_plugin_substrate_real_wired.py` — a genuine distribution (on-disk `.dist-info`, real `importlib.metadata`) provides two plugin categories: `tools` (RuntimeRegistry-compliant with `list`, no `get_entry`) and `ledgers` (RuntimeRegistry-compliant, minimal). **Result: 4 passed** (Python 3.12.13, 0.24s); 29 passed including the neighbouring registry suites. Evidence: `tests/results/ECOS/ECOS-D/ECOS-D-1-4-real-wired-plugin-substrate-testrun.{log,xml}`.

ECOS-D:4 slice validated for real:

- `hub.get_entry("ledgers", …)` synthesises through the fallback with `id`, `(1,0,0)` version, `workspace` namespace, and **empty `metadata_extensions`** — FB-2/FB-3 characterised as executable assertions (`test_get_entry_fallback_synthesises_entry_for_registry_without_get_entry`).
- `hub.list_entries` returns `[]` for **both** plugin shapes (with and without `list`) — FB-4 confirmed beyond the static census (`test_list_entries_empty_for_fallback_only_plugin_registries`).
- A real draft fixture with a `get`-only registry was rejected by `assert_runtime_registry` — confirming the intake protocol guard operates for real (the fallback-only population must still satisfy the full `RuntimeRegistry` verb set).

## 8. Unknowns & Dispositions (recommendation only — closure is an authority act)

**U-C4-2 (fallback-only population).** Evidence status: **KNOWN — RESOLVED BY CENSUS** (§4.3): the fallback-only population is the governor registry, the ingress registry, and any plugin category shaped without `get_entry`; their `list_entries` is structurally empty; their entries carry no fallback provenance (§4.4).

**Recommendation (for authority disposition; not closed here):** close U-C4-2 as *resolved-by-evidence* citing §4.3–§4.4 and the real-wired validation, carrying FB-1…FB-5 as recorded gaps attached to the plugin-architecture ADR (P-4 names the decision the ADR must take). Rationale: the population census is complete; the two intake paths and the fallback contract are fully characterised with executable evidence.

## 9. Exit-Expectation Contribution

- Feeds *Capability Success*: recorded intake/fallback architecture aligned to ADR-0097 H1/F9 and DESIGN-05 row 1 (this record); direct input to the plugin-architecture ADR's intake decisions (P-4) and to ECOS-D:7's provenance-boundary work (FB-2 is a provenance-carriage gap).
- AC4 posture: no new intake mechanism created; the existing composition surface formalised; ADR-0097 baseline consumed.

## 10. Reconciliation

**PENDING** — to be dispositioned at ECOS-D tranche reconciliation with the evidence listed in §0/§7.

---

*Filed: ECOS-D:4 (ECOS-D — Plugin Formalisation & Architecture — 1st Pass), 2026-10-21. Status COMPLETE as a census/formalisation record; the §5 architecture is ASSESSED (not ratified); ADR promotion remains an authority act (interview Q11).*