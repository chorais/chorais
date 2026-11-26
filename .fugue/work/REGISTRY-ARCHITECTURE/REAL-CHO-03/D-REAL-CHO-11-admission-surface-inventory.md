# D-REAL-CHO-11 — Admission Surface Inventory (PC-3, Discovery-To-Admission Relabel)

Commission: REAL-CHO-03 · Programme: REGISTRY-ARCHITECTURE · Track B Chorais · Doctrine: ADR-0154 (ingestion IS admission governance), D-CON-3 conformance pathway, CAND-0161 CPQ-3 PC-3, C-V3 exit gate.

---

## 1. Method

Full-text inventory over `chorais/`, `chord/`, `tests/`, `scripts/` (Python) and `docs/`, `spec/` (Markdown), plus configuration surfaces (`pyproject.toml`, `tests/fixtures/mvp/lockdown_manifest.json`, canon-check scripts). Frozen areas excluded from inventory action: `.fugue/history/`, `.fugue/state/`, `docs/adr/` (read for context only). Search terms: `discovery`, `Discovery`, `discovery_ingestion`, `DiscoveryIngestion`, `autodiscovery`, `discover`, `ingest`, `scan_entry_points`, `loader_discovery`, `discovery_mechanism`, `discovery_context`, `discovery_group`, `DiscoverySecurityMetadata`, `RegistryDiscoveryError`, `discovery_loader`.

**Discrimination rule applied (per commission):** a "discovery"-named surface is relabelled **only if its behaviour is the construct → ingest → validate → arbitrate → coerce admission pipeline** (loader ingestion of registry entries, boundary adapters, admission records/gates/diagnostics). Surfaces performing genuine discovery (locating, scanning, querying, or projecting existing knowledge without admitting anything into a runtime registry) are left unchanged and recorded in §4.

**Pre-change baselines captured before any edit** (working tree = accumulated PC-1/PC-2 state, intentionally uncommitted):

| Suite | Result |
|---|---|
| `tests/unit -q -m "not slow"` | **9022 passed / 12 skipped** (163.4s) — matches commission baseline |
| `tests/golden -q -m "not slow"` | **307 passed / 19 deselected** (18.8s) — matches commission baseline |
| `tests/full_pipeline -k "494 or 490"` | **10 passed** (note: the commission's `-k` command run against `tests/unit` selects 0 tests — the 494/490 pair lives in `tests/full_pipeline`; prior PC-2 used the same pair by path) |
| `.venv/bin/chorais registry inspect` | exit 0 |

---

## 2. Admission-class surfaces (RELABEL — behaviour is construct→ingest→validate→arbitrate→coerce)

### 2.1 Production modules

| # | Surface | Hits | Behaviour observed | Classification rationale |
|---|---|---|---|---|
| A1 | `chorais/execution/discovery.py` (3,540 lines) — `RegistryExtensionLoader`, `RegistryCategoryLoader`, `RuntimeRegistryHubBuilder`, `DiscoveryIngestionBoundary`, `RegistryDiscoveryError` | 80 | Entry-point scan → `ep.load()` → construct registry entry → security gate → admission gate → governance/federation/shim/precedence attachment → store in bucket; scena/pipe manifest ingestion (`_ingest_scena_manifest`, `_ingest_pipe_manifest`, `_ingest_pipe_chain_manifest`) | The loader ingestion pipeline itself — the recorded estate divergence (`discovery_ingestion` boundary label). ADR-0154: this IS admission governance. Relabel wholesale. |
| A2 | `chorais/discovery_security_gate.py` (1,211 lines) — X.7.4 gate, `DiscoverySecurityMetadata`, `LoaderSecurityGateResult`, `run_loader_discovery_security_gate_authoritative` | 50 | Shadow/authoritative security evaluation of entries being ingested by the loader; attaches security metadata to admitted entries | Runs **inside** the admission pipeline as its security-arbitration stage. Relabel (module, classes, field labels); trust classification semantics untouched (see §5 T1). |
| A3 | `chorais/registry_entry_boundary_adapter.py` — `run_discovery_security_gate_{shadow,canonical,authoritative}` | 11 | Boundary adapter delegating to the X.7.4 gate for entries at the ingestion boundary | Admission-boundary adapter. Relabel. |
| A4 | `chorais/execution/registry_security_gate_contract.py` — X.6.3 contract, `run_loader_discovery_security_gate`, `environment="loader_discovery"`, `discovery_group` field | 7 | Pure gate input contract at the loader/discovery boundary | Contract for the admission security stage. Relabel labels/fields. |
| A5 | `chorais/registry_provenance_attacher.py` — `ProvenanceContext.discovery_context` | 13 | Provenance metadata constructed **"for a registry entry at ingestion"** (own docstring) | Admission record construction. Relabel field label `discovery_context` → `admission_context`. |
| A6 | `chorais/execution/registry_provenance_contract.py` — `discovery_context` field (3 dataclasses) | 5 | Provenance contract record for admitted entries | Admission record field. Relabel. |
| A7 | `chorais/execution/admission_runtime.py` — `ADMISSION_DISCOVERY_DIAGNOSTIC_CODE`, `call_site == "discovery"` branch, message `"Discovery rejected due to governed metadata violation"` | 4 | Admission-gate decision routing and diagnostic emission for the loader call site | Already admission-named module; only its *discovery* labels are wrong. Relabel. |
| A8 | `chorais/execution/hub.py` — gate import, `"discovery_mechanism": "runtime_hub_construction"` payload key | 3+1 | Hub construction path feeding the same admission gate | Payload field label. Relabel key; keep value. |
| A9 | `chorais/execution/compat/provider_registry_shim.py` — gate import/use, `"discovery_mechanism": "shim_coercion"` | 4 | Shim coercion path feeding the same admission gate | Same. Relabel key; keep value. |
| A10 | `chorais/execution/__init__.py` — lazy map `(".discovery", ...)` ×4 | 4 | Re-export wiring for the loader module | Follows A1 module rename. |
| A11 | `chorais/execution/registry_precedence_overlay_contract.py` — `RegistryPrecedenceLayer.LOADER_DISCOVERY = "loader_discovery_source"` | 3 | Precedence layer for dynamically loaded (entry-point) entries | Precedence arbitration stage of the admission pipeline. Relabel enum + value. |
| A12 | `chorais/execution/registry_federation_readiness_contract.py` — semantics tag `"loader_discovery_contract_preserved"` | 1 | Federation readiness metadata label for the loader contract | Emitted governance-semantics label. Relabel. |
| A13 | `chorais/execution/registry_shim_boundary_migration_contract.py` — field `loader_discovery_interactions` | 1 | Recorded shim/lifecycle interactions at the loader boundary | Relabel. |
| A14 | `chorais/execution/registry_contract_matrix_runner.py` — X.6.3 group binds three gate test paths | 3 | Contract-matrix path binding (deterministic hashing of test paths) | Follows test-file renames (§3). |
| A15 | `chorais/execution/admission_conformance_report.py` — surface label `"discovery"` in expected-surface accounting | 1 | Conformance report counts admission decisions per call-site surface | The surface name follows the call-site relabel. Relabel. |
| A16 | `chorais/execution/replay_engine.py`, `chorais/execution/golden_regeneration_runner.py`, `chorais/cli/{main,governance_utils,registry_loader,cognition_integration}.py` | 1 each | `from chorais.execution.discovery import RuntimeRegistryHubBuilder` | Import-path only; follows A1. |
| A17 | `chorais/execution/canonical_registry_contract.py` L140 | 1 | Comment `stage_name: str  # e.g., "discovery", "validation", ...` | Comment alignment only. |

### 2.2 Emitted labels / values keyed by goldens and contracts (from PC-1 byte-identity record, D-REAL-CHO-1 §4 / D-REAL-CHO-2 §4)

| Label / value | Emitted at | Consumed by |
|---|---|---|
| `boundary="discovery_ingestion"` (×12 in A1) | X8419 rejection, admission rejection, `BoundaryContext`, `FederationContext`, `ShimLifecycleContext`, `security.gate_rejected` diagnostic | Golden X710 `EXPECTED_SNAPSHOT` (`"discovery_ingestion": {` key), golden X69 section key, X74/X76/X79 integration tests |
| `"discovery_mechanism"` payload key + field | `AdmissionSecurityMetadata.canonical_payload`, gate payloads (A2/A8/A9) | X74 gate tests + gate golden, X69 security section |
| `layer="loader_discovery"` | precedence diagnostics (A1 ×5) | X-precedence tests |
| `call_site="discovery"` → X9.E003 message `"Discovery rejected due to governed metadata violation"` | admission diagnostics (A7) | admission suite tests, conformance report |
| `runtime.discovery.unsupported_mode` diagnostic code | A1 L1310 | local test assertions |
| `environment="loader_discovery"` gate contract default | A4 | gate tests |
| `shim_path="execution.discovery.RegistryExtensionLoader._load_entry_point"`, `"...RegistryCategoryLoader.scan_entry_points"` | shim lifecycle contexts (A1) | X87/X8815 tests inspect module source/paths |
| `override_flags={"discovery_contract": True}` | shim lifecycle context (A1 L701) | `ShimLifecycleContext.shim_override_flags` payload |
| `governanceId: "autodiscovery:<name>"`, `context="registry_autodiscovery"`, message `"…not allowed in autodiscovery payload…"` | governance metadata synthesis (A1 L3525/3495/3492) | governance metadata bridge tests (no external assertion on the prefix found) |
| `"discovery"` surface label in conformance-report accounting | A15 | `tests/admission/test_admission_conformance_report.py` |
| Prose "Discovery Loaders / Loader and Discovery / Discovery ingestion / loader/discovery" | generated architecture assets (X69 prose blocks) | X69 golden snapshots |

---

## 3. Test surfaces (admission-class)

| # | File | Hits | Action |
|---|---|---|---|
| T-A1 | `tests/unit/test_registry_autodiscovery.py` | 43 | Rename file → `test_registry_autoload.py`; update imports, patch targets, `discover()`/`scan_entry_points()`/`discovery_errors` call sites, class names |
| T-A2 | `tests/unit/test_discovery_security_gate_x74.py` | 40 | Rename file → `test_admission_security_gate_x74.py`; update imports/symbols |
| T-A3 | `tests/unit/test_discovery_security_gate_integration_x74.py` | 30 | Rename file → `test_admission_security_gate_integration_x74.py`; update symbols incl. `boundary="discovery_ingestion"` and `discovery_mechanism=` kwargs |
| T-A4 | `tests/unit/test_discovery_security_gate_golden_x74.py` | 19 | Rename file → `test_admission_security_gate_golden_x74.py`; regenerate embedded golden payload (`discovery_mechanism` key) |
| T-A5 | `tests/unit/test_loader_discovery_security_gate_authoritative_x841.py` | 13 | Rename file → `test_loader_admission_security_gate_authoritative_x841.py`; update imports |
| T-A6 | `tests/unit/test_pipe_discovery_x81h.py` | 16 | Rename file → `test_pipe_admission_x81h.py`; update imports/patch targets (plugin **pipe loading** = ingestion; own gate id `x8.1h_pipe_ingestion` already admission-class) |
| T-A7 | `tests/fastlane/test_fastlane_loader_discovery.py` | 5 | Rename file → `test_fastlane_loader_admission.py` |
| T-A8 | `tests/admission/suite/test_x9_loader_discovery_enforcement.py` | 5 | Rename file → `test_x9_loader_admission_enforcement.py` |
| T-A9 | `tests/fastlane/_fastlane_helpers.py` | 3 | Import-path update only |
| T-A10 | Gate/pipeline/admission test files importing `run_loader_discovery_security_gate_authoritative` or `boundary="discovery_ingestion"` (X79 federation bridge, X76 governance bridge, X9 sweep, admission pipeline/diagnostics, stability sweep, ecosd substrate, ecos-hello consumer, category loader X410, shim lifecycle X87/X8815, precedence X8816, governance X883) | see grep totals | Symbol/import/label updates; embedded golden payloads regenerated where keyed on renamed labels |

---

## 4. Genuine-discovery surfaces (LEAVE UNCHANGED — recorded rationale)

| # | Surface | Behaviour | Why left |
|---|---|---|---|
| G1 | `chord/stdlib/loader.py` — `discover_standard_library()`, `DiscoveryRecord` | Filesystem scan **locating** stdlib modules and namespace roots; returns path records; loading/admission happens in a separate stage | Genuine discovery: finding files on disk before any admission act. No registry admission occurs in the scan. |
| G2 | `chord/ir/normalizer.py` L243 | Comment: "Prevent duplicate cycle discovery" | Graph-cycle detection prose; unrelated domain. |
| G3 | `chord/test_runner/loader.py` | "snapshot stdlib discovery state" | Refers to G1's scan state. |
| G4 | `chorais/web/auth/providers/google.py`, `microsoft.py` | OIDC/OAuth **provider discovery endpoints** (HTTP `.well-known` protocol) | Standard OAuth protocol terminology; unrelated to registry ingestion. |
| G5 | `chorais/memory/governance_surface.py`, `capability_runtime.py` | "Capability discovery, inspection and catalogue views" over an **already-admitted** snapshot; doctrine explicitly records "capability-driven discovery remains rejected" (ECOS-E:9) | Read/query projection over admitted state — genuine discovery semantics retained by doctrine. |
| G6 | `tests/ecos_hello/*` EH-02 | "Capability discovery" stage explicitly **after** admission over the hydrated plugin capability | Genuine discovery stage in the consumer flow. |
| G7 | `tests/unit/test_tool_invocation_convergence_x7t.py` — `_discovery()` adapter mappings | Provider capability discovery (tool/model enumeration) | Genuine capability discovery. |
| G8 | `chorais/natos/virtual_abyss.py`, `natos_envelope.py` | Mesh-wide object / presence discovery | Network discovery domain. |
| G9 | `chorais/runtime/ollama_workspace_bridge.py` | Model discovery via provider API | Genuine discovery. |
| G10 | `chorais/runtime/context_builder.py` L222 | "auto-discovery from stage invocations" of memory scopes | Inference over runtime behaviour, not registry admission. |
| G11 | `scripts/generate_canon_status.py`, `scripts/run_canon_check.py`, `tests/meta/*` | unittest/pytest **test discovery** and the `CHORUS_CANON_STATUS_DISCOVERY` env flag | Tooling discovery of tests; unrelated. |
| G12 | `chorais/execution/query_surface_contract.py` L151 `"Discovery": "ADR-0099"` | Query-surface → ADR mapping (doctrine record label) | Recorded doctrine reference label, not an ingestion surface. |
| G13 | `chorais/runtime/user_runtime/plugins/registry.py` L2, `chorais/runtime/operator_config.py` L113, `chorais/runtime/provider_adapter.py` L101 | Docstring/section labels in the **user-runtime** plugin registry (separate subsystem from the governed registry admission pipeline); provider capability discovery metadata | Not part of the governed construct→ingest→validate→arbitrate→coerce estate addressed by ADR-0154/C-7; conservative leave (see §5 Q2). |
| G14 | `tests/results/**`, `archive/`, `.pytest_cache/` | Historical recorded test outputs | Point-in-time records; not regenerated. |
| G15 | `docs/**` (audit/, design/, references/, spec/, governance/) | Historical audits (dated), tranche records, spec doctrine | PC-1/PC-2 precedent: no docs modified. Spec doctrine (X.6.3/X.7.4/X.8.4.1 "Loader/Discovery Security Gate") is recorded doctrine — renaming doctrine is excluded ("no new doctrine"); see §5 Q1. No doc outside frozen areas concretely references the renamed code symbols (verified: grep for `execution/discovery.py`, `discovery_security_gate`, `DiscoveryIngestionBoundary`, `discovery_ingestion`, `RegistryExtensionLoader` over `docs/**/*.md` = 0 hits outside frozen/audit records). |

---

## 5. Conservatism dispositions and Authority-routed questions

**T1 (implemented conservatively):** `source_type="discovery"` remains in the gate's `_AUTHORIZED_SOURCE_TYPES` / known-source-type sets, and `"discovery"`/`"loader"` remain accepted *values* there. Renaming an accepted trust input value would change trust classification for any caller passing `source_type="discovery"` — prohibited by the hard exclusion **AC-RCHO3-5 / "no trust behaviour changes"**. Verified: zero producers pass `source_type="discovery"` (grep across `chorais/`, `chord/`, `tests/`, `scripts/`); the value is a dormant legacy alias in the trust gate only. The gate's *module/class/field names* are relabelled (A2); its *trust input vocabulary* is not.

**Q1 (Authority-routed):** the recorded spec doctrine `docs/spec/security/X.8.4.1.loader-discovery-security-gate.md` and the X.6.3 contract title name the gate "Loader/Discovery Security Gate". Code docstrings are relabelled to "Loader/Admission" (documentation alignment of the implementation), but the spec documents themselves were left unchanged: they are recorded tranche doctrine and rewriting them edges into "new doctrine" (excluded). If Authority wants the spec corpus relabelled, that is a follow-up doctrine-edit commission. **Conservative option taken: code relabelled, recorded doctrine untouched.**

**Q2 (Authority-routed):** `chorais/runtime/user_runtime/plugins/registry.py` ("Plugin discovery, loading, and lifecycle management") is a plugin loader, but it sits in the separate user-runtime subsystem, outside the governed registry-admission estate addressed by C-7/ADR-0154. Conservative leave; if Authority classifies it as admission governance, a follow-up relabel is mechanical.

**Q3 (Authority-routed):** `chorais/runtime/operator_config.py` "Registry cache TTL for discovery results" — caches registry lookup results (post-admission reads). Conservative leave (cache of reads, not ingestion); noted for completeness.

---

## 6. Counts

- Production Python files containing loader-admission "discovery" terminology to be relabelled: **17 surfaces (A1–A17, ~20 files counting single-import files)**.
- Test files to be renamed: **8**; test files to be edited in place: **~25**.
- Genuine-discovery surfaces left unchanged: **15 groups (G1–G15)**.
- Emitted labels/values whose change forces golden/record regeneration: **11 (§2.2)**.
- Docs outside frozen areas concretely referencing renamed symbols: **0**.
