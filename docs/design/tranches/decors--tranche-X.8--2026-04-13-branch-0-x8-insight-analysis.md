# Durable Extraction

Category: [Tranches](README.md)
Related: [ADRs](../../adr/README.md) | [Specifications](../../spec/README.md) | [Governance](../../governance/README.md)

Extracted from archive/fugue_docs/decors/tranche-X.8/2026-04-13-branch-0-x8-insight-analysis.md.

# X.8.IA — Insight Analysis: Authoritative Enforcement Tranche
### DECOR-driven assessment of contract enforcement readiness, shim deprecation, precedence convergence, and governance unification.

**Date:** 2026-04-13  
**Branch:** branch-0  
**Tranche:** X.8  
**Baseline:** X.7.10 shadow conformance hash `3be9d826d4342bba2a68530c4d4cd8fb74804ca0958c41ef3d47d6ceb8e55fdb`  
**Drift baseline:** error=0, warning=8, info=0

---

## 1. DECOR Analysis

---

### D — Design

X.8 is the authoritative enforcement tranche. Its mission is to convert every contract surface that X.7 introduced in *shadow mode* into a *load-bearing runtime enforcer*. The intended design has seven pillars:

**D.1 — Authoritative Contract Enforcement**  
Every X.6 canonical evaluator must move from shadow-only invocation onto the live resolution path. "Shadow mode" meant the evaluator ran in parallel and emitted diagnostics; authoritative mode means the evaluator's outcome *is* the outcome — rejection, downgrade, or pass. X.8 removes the fallback to the procedural result.

**D.2 — Precedence Evaluator as Single Source of Truth**  
The procedural `_REGISTRY_LAYER_ORDER` constant in `chord/stdlib/loader.py`, the `merge_registry_overlay()` logic, and the `merged_registry_entries` dictionary are all replaced (or subordinated) by `evaluate_precedence_authoritative()` drawn from the X.6.4 `PrecedenceShadowAdapter`. The canonical `RegistryPrecedenceLayer` enum defines the hierarchy; no other representation is consulted.

**D.3 — Governance Metadata as Single Source of Truth**  
`RegistryGovernanceMetadata` (X.6.5) replaces the free-form IR governance envelope as the authoritative governance carrier on all construction and resolution paths. `EffectiveIRBuilder` reads and writes canonical objects, not raw `Mapping[str, Any]` dicts. The projection path `project_governance_metadata()` is promoted from diagnostic helper to mandatory ingestion transform.

**D.4 — Shim Lifecycle Escalation (Deprecated → Forbidden)**  
Shim lifecycle stages gain enforcement teeth. `hard_deprecation` moves from warning to error. `forbidden` moves from warning to runtime rejection at the resolution call-site. `removed` moves from error-emit to hard exception. `LegacyProviderAdapterShim` acquires a declared lifecycle stage and is treated as `deprecated` by default in X.8, with a migration timeline toward `forbidden` in X.9.

**D.5 — Federation Trust Boundary Enforcement**  
Trust levels attached by `project_federation_metadata()` are validated at resolution time, not merely recorded. Sources assessed as `untrusted` are rejected unless a permissive override is explicitly declared. `RegistryFederationConflictPolicy.FAIL_CLOSED` becomes the default for cross-namespace resolution.

**D.6 — Canonical RegistryEntry as the Only Runtime Registry Representation**  
`ProviderRegistry._adapters`, `PersonaRegistry`, `MemoryRegistry`, `SafetyRegistry`, and `ClusterRegistry` must store `RegistryEntry` objects paired with their adapters. `hub.get_provider()` unwraps via `entry.adapter_config["adapter"]` after validating the entry's contract payload. The sidecar construction at boundary diagnostics collection is replaced by first-class storage.

**D.7 — Scena Determinism and Replay Guarantees**  
Canonical objects introduced in X.8 participate in the scena replay hash. `RegistryEntry.canonical_hash()`, `RegistryGovernanceMetadata.canonical_serialization()`, and `RegistryPrecedenceRule.canonical_hash()` are fed into `chorais.runtime.replay_contract`. A deterministic replay contract for registry state is established such that changes to canonical objects invalidate the scena hash, preventing stale replay against changed contracts.

---

### E — Extensions

**E.1 — Loader/Discovery/Runtime Refactors**  
- `ProviderRegistry`, `PersonaRegistry`, `MemoryRegistry`, `SafetyRegistry`, `ClusterRegistry`: add `_entries: dict[str, RegistryEntry]` alongside (or replacing) the current `_adapters` dict. Registration methods: `register_entry(name, entry, adapter)`.  
- `RuntimeRegistryHub`: update `get_provider()`, `get_memory_backend()`, `get_safety_pipeline()`, `get_persona()`, `get_cluster()` to look up `RegistryEntry` first and return the resolved adapter.  
- `RuntimeRegistryHubBuilder` and `RegistryExtensionLoader`: wrap all discovered adapters in `construct_registry_entry()` before inserting into the category registry.  
- `StdlibRegistry.merged_registry_entries`: promote from shadow surface to the authoritative persona/cluster resolution store used by `hub.get_persona()` and `hub.get_cluster()`.

**E.2 — Governance Envelope → Canonical Metadata Migration**  
- `EffectiveIRBuilder._build_governance_envelope()` (or equivalent): project through `project_governance_metadata()` and store returned `RegistryGovernanceMetadata` in `RegistryEntry.metadata_extensions["governance_contract"]`.  
- Remove late-stage manual seeding pattern (the `effective_builder.governance_metadata["governor:registry_overlay"]` hack used in X.7.10 generator tests is a symptom of the missing projection call).  
- Establish bidirectional bridge: canonical object can be serialized back to a `Mapping[str, Any]` for legacy IR consumers that still expect envelope dicts.

**E.3 — Precedence Evaluator Integration into Runtime**  
- Promote `evaluate_precedence_shadow()` to `evaluate_precedence_authoritative()` in `precedence_shadow_adapter.py` (or a new `precedence_authoritative_adapter.py`).  
- Route loader's `merge_registry_overlay()` through the authoritative evaluator.  
- Retire `_REGISTRY_LAYER_ORDER` as a primary key — keep as a documentation constant but subordinate it to the canonical `RegistryPrecedenceRule.layer_order`.  
- `emit_precedence_drift_diagnostics()` in authoritative mode: replace warning-emit with rejection for lower-priority winner conflicts.

**E.4 — Compatibility/Security/Provenance Coupling**  
- Wire `evaluate_version_compatibility_contract` (X.6.2) into `EffectiveIRBuilder` at the resolution step where version constraints are checked. The existing `evaluate_compatibility_shadow()` wrapper in `chorais/compatibility_gate.py` either becomes the authoritative caller or is replaced by a direct invocation of the canonical X.6.2 function.  
- Wire `run_loader_discovery_security_gate` (X.6.3) into `RegistryExtensionLoader` discovery loop. Current `evaluate_security_shadow()` wrapper in `chorais/discovery_security_gate.py` is either promoted or replaced.  
- Connect provenance (`RegistryProvenance` / `chorais.registry_provenance_attacher`) to the security gate as a verification stage input.

**E.5 — Shim Lifecycle Enforcement Hooks**  
- `evaluate_shim_lifecycle_shadow()` → `evaluate_shim_lifecycle_authoritative()`: add a `reject_on_forbidden: bool = True` parameter.  
- Integration points (`hub.py`, `discovery.py`, `loader.py`, `compat/provider_registry_shim.py`, `effective_builder.py`): replace shadow call with authoritative call.  
- `LegacyProviderAdapterShim.__init__`: accept a `lifecycle_stage` parameter; default to `"deprecated"`.

**E.6 — Federation Metadata Enforcement Hooks**  
- `validate_federation_metadata_shadow()` → `validate_federation_metadata_authoritative()`: return a typed result that callers can act on.  
- Resolution path: check `trust_level` before returning adapter; reject `untrusted` sources.  
- Extend `_ALLOWED_SOURCE_TYPES` to a registry-backed set, allowing plugin registration of custom source types.  
- Wire `RegistryFederationConflictPolicy.FAIL_CLOSED` as the default conflict resolution policy.

**E.7 — Matrix Runner Extensions for Enforcement Mode**  
- Add `MatrixExecutionMode` enum: `DISCOVERY` (existing) and `BEHAVIORAL` (new).  
- `run_contract_matrix(mode=MatrixExecutionMode.BEHAVIORAL)`: invoke each bound test function (via `importlib` + `unittest.TestLoader` or `pytest` subprocess) and aggregate pass/fail.  
- Update `generate_conformance_summary()` to include behavioral pass/fail counts alongside discovery counts.  
- New hash `compute_conformance_hash()` with behavioral results produces a `BEHAVIORAL` conformance hash separate from the current `DISCOVERY` hash.

**E.8 — Golden Suite Expansions for Enforcement Mode**  
- New golden generators in `tests/golden/x69_asset_generators.py` for authoritative-mode snapshots: contract wiring under authoritative enforcement, matrix conformance under behavioral mode.  
- The current X.7.10 goldens are shadow-mode pins; X.8 adds parallel enforcement-mode pins.  
- New golden: `test_x810_authoritative_registry_resolution_golden.py`.  
- Updated X.8 conformance baseline: `docs/governance/x8-conformance-report-x69-baseline.md` with a new authoritative-mode hash.

---

### C — Considerations

**C.1 — Scena Backward Compatibility**  
`CanonicalScena`, `ExecutionPlan`, and `ExecutionStage` do not currently reference `RegistryEntry`. Runtime resolution wraps adapters in these structures before scena execution begins. Introducing `RegistryEntry` on the critical path must not change the interface that scena execution stages consume. A compatibility unwrap layer (`RegistryEntry.adapter_config["adapter"]`) must be transparent to scena.

**C.2 — Plugin Ecosystem Variability**  
`RegistryExtensionLoader` auto-discovers entry points via `importlib.metadata.entry_points`. Third-party plugins do not necessarily carry version metadata, provenance info, or security signatures. Making `evaluate_version_compatibility_contract` authoritative without a permissive fallback for unversioned plugins will break all third-party plugin discovery. A "best-effort" version inference path with a fallback to `"0.0.0"` + `soft_deprecation` must be specified.

**C.3 — Performance Constraints in EffectiveIRBuilder**  
`EffectiveIRBuilder` runs on every scena evaluation. The full `validate_registry_governance_metadata_contract()` path executes multiple dataclass construction calls and validation passes per entry. If X.8 routes this on the hot path, a benchmarking gate is required before merge. The builder should support a `governance_validation_mode: Literal["strict", "fast", "skip"]` parameter.

**C.4 — Import-Cycle Hazards in chorais.execution**  
X.7 already required lazy-import guards in `hub.py` and `compat/provider_registry_shim.py` to prevent cycles with `cluster.registry`, `persona.registry`, and governance modules. Adding more canonical contract types to live resolution paths increases coupling. Any X.8 extension must be audited for cycles before integration: follow the established lazy-import pattern (deferred `from X import Y` inside method bodies).

**C.5 — Legacy Governance Envelope Semantics**  
`EffectiveIRBuilder` produces IR-native governance envelopes at chord parse time. These envelopes encode structural metadata including behavioral constraints, ethics, lifecycle, and forensics — fields that flow from the chord source file, not runtime registry metadata. The migration path must preserve the chord-source provenance of these fields when they are projected into `RegistryGovernanceMetadata`. Loss of source provenance would break downstream governance assertions.

**C.6 — Shim-Dependent Runtime Paths**  
`LegacyProviderAdapterShim` is in production use for any provider registered before the `ProviderAdapter` protocol was introduced. The runtime has no global inventory of which providers are shim-wrapped. Escalating shim lifecycle without first building this inventory will cause unpredictable resolution failures. An inventory scan at hub construction time (producing `hub.shim_inventory`) is a prerequisite for safe escalation.

**C.7 — Precedence Drift Patterns**  
The baseline conformance hash records 8 warnings. These warnings represent actual behavioral disagreements between procedural and canonical precedence evaluation — cases where the procedural winner differs from what the canonical `RegistryPrecedenceLayer` hierarchy selects. Making canonical authoritative will flip winners for those 8 cases. Each case must be manually reviewed: is the preceding procedural behavior correct (in which case the canonical rule must be corrected), or is the canonical behavior correct (in which case the procedural behavior was a latent bug)?

**C.8 — Federation Trust Boundary Inconsistencies**  
`_ALLOWED_SOURCE_TYPES = {"stdlib", "plugin", "workspace", "scena", "shim"}` in `federation_metadata_bridge.py` is a closed set. Any source type that doesn't appear in this set is normalized to `"unknown"`, which maps to `trust_level="unknown"`. Plugin ecosystems may introduce new source type names. Enforcement must not reject unknown source types unconditionally — it should emit a warning and apply the lowest trust level rather than hard-rejecting.

**C.9 — Deterministic Replay Stability**  
`chorais.runtime.replay_contract` is already used by several X.6 contract objects (`RegistryVersion`, `RegistrySecurityMetadata`, `RegistryGovernanceMetadata`). Introducing canonical objects into the scena replay hash requires careful ordering: the hash must be computed in a deterministic sequence independent of Python dict insertion order. The existing `canonical_json()` + `canonical_hash()` pattern handles this, but the wiring must be designed so that registry state changes do not silently invalidate in-flight scena replays.

---

### O — Opportunities

**O.1 — Unified Governance Semantics**  
A single `RegistryGovernanceMetadata` canonical object, stored in `RegistryEntry.metadata_extensions["governance_contract"]` and consumed by EffectiveIRBuilder, eliminates the current three-way split: IR governance envelope (chord-parse time), `hub.governance_metadata` (runtime collection), and `GovernanceBridgeContext` (per-entry projection). One object, one path, one validation contract.

**O.2 — Unified Precedence Semantics**  
A single `evaluate_precedence_authoritative()` invocation, driven by `RegistryPrecedenceRule.layer_order`, produces the canonical winner across all layers. The existing `_REGISTRY_LAYER_ORDER`, `merge_registry_overlay`, and `merged_registry_entries` surface in the loader can be retired or reduced to thin wrappers. Precedence disputes become deterministic and auditable via the diagnostic codes X7500–X7599.

**O.3 — Unified Metadata Semantics**  
`RegistryEntry.metadata_extensions` becomes the single carrier for provenance (`provenance_contract`), security (`security_contract`), governance (`governance_contract`), shim (`shim_contract`), and federation (`federation_contract`) payloads. Instead of five parallel diagnostic collections on `hub` (boundary, precedence, governance, shim, federation diagnostics), a single `hub.get_entry(name)` yields the full canonical object with all metadata domains populated.

**O.4 — Deterministic Replay Guarantees**  
With canonical objects as authoritative values and their hashes participating in the scena replay contract, the system gains a first-class registry-state seal for replay. Any change to a provider's version, governance constraints, or security classification will produce a hash mismatch on replay, surfacing the discrepancy before execution resumes.

**O.5 — Simplified Runtime Registry Hub**  
Once category registries store `RegistryEntry` objects, `RuntimeRegistryHub` can expose a single generic `get_entry(category, name) -> RegistryEntry` accessor. The typed accessors (`get_provider`, `get_persona`, etc.) become thin unwrappers: `get_entry("providers", name).adapter_config["adapter"]`. The hub's `__slots__` diagnostic collections collapse into a single `entry_diagnostics: list[BoundaryDiagnostic]`.

**O.6 — Reduced Shim Surface Area**  
Escalating `hard_deprecation` shims to error and `forbidden` shims to rejection removes the need for the `LegacyProviderAdapterShim` to exist on the happy path. Over time, as providers migrate to native `ProviderAdapter` implementations, the compat module surface shrinks. By X.9, the shim module may be removed entirely.

**O.7 — Improved Security Posture**  
Canonical security gate on authoritative paths means `untrusted` and `guest` sources cannot silently enter the runtime registry. Current shadow mode merely records that a source is untrusted; X.8 makes that classification actionable. This is the first point at which the system actively enforces a trust perimeter on registry content.

**O.8 — Improved Provenance Lineage**  
`RegistryProvenance` + `federation_metadata["source_lineage"]` forms a complete call-chain trace from original chord source file through loader, discovery, runtime hub, and effective IR build. X.8 makes this trace authoritative input to security and governance decisions rather than an audit side-channel.

**O.9 — Improved Federation Readiness**  
Enforcing local trust levels now establishes the behavioral contract that remote federation (X.9) will extend. `RegistryFederationConflictPolicy`, `RegistryFederationTrustLevel`, and `RegistryFederationPrecedencePolicy` — currently defined in X.6.8 but not used in resolution — become active resolution inputs in X.8, making the jump to distributed federation in X.9 a narrower scope.

**O.10 — Improved Developer Experience and Debugging Clarity**  
Authoritative enforcement with deterministic diagnostic codes produces actionable error messages. Instead of `ProviderNotFoundError: "openai"`, execution can produce `X7401: untrusted source type "custom_plugin" rejected at loader boundary for entry "openai"`. The matrix runner in behavioral mode allows CI to detect contract regressions before deployment.

---

### R — Risks

**R.1 — Scena Breakage from Strict Enforcement**  
If a scena-registered provider was previously accepted under shadow mode (because violations only emitted diagnostics), making enforcement authoritative will reject it. Every scena that references an entry whose version is missing, whose security classification is `untrusted`, or whose governance validation fails will fail to load. The full extent of this population is unknown until the authoritative path is activated. *Mitigation: run enforcement in "warn-before-reject" mode for one tranche before full rejection.*

**R.2 — Plugin Breakage from Strict Enforcement**  
Third-party plugins auto-discovered via entry points have no guaranteed version metadata. `evaluate_version_compatibility_contract` in authoritative mode with no unversioned-fallback will reject all unversioned plugins. *Mitigation: define an unversioned fallback policy (`"0.0.0"` + `soft_deprecation`) as a compatibility affordance, gated by a separate X.8 configuration flag.*

**R.3 — Shim Removal Regressions**  
Any provider still wrapped in `LegacyProviderAdapterShim` that is classified as `hard_deprecation` or `forbidden` will fail at resolution. There is currently no global inventory of shim-wrapped providers; the first run of authoritative shim enforcement may silently fail for untracked providers. *Mitigation: build `hub.shim_inventory` at construction time as a prerequisite ticket before shim escalation.*

**R.4 — Precedence Enforcement Regressions**  
The 8 existing drift warnings represent real behavioral disagreements. Flipping canonical authoritative for those 8 cases will change which entry wins for those categories. If any scena depends on the procedural winner (which it likely does, since that is what actually ran), it will break. *Mitigation: produce a per-case analysis of all 8 drift warnings before authoritative mode is activated; categorize each as "fix canonical rule" or "accept canonical flip".*

**R.5 — Governance Metadata Migration Regressions**  
IR governance envelopes are free-form dicts produced at chord parse time and may include fields that `project_governance_metadata()` does not consume. If fields are silently dropped during projection, downstream governance assertions that reference those fields will fail. *Mitigation: add a projection completeness validator that emits X.8-specific diagnostic codes for unmapped governance fields.*

**R.6 — Performance Regressions in EffectiveIRBuilder**  
`validate_registry_governance_metadata_contract()` constructs multiple nested frozen dataclasses per entry. `EffectiveIRBuilder` runs on every scena evaluation. Without profiling, routing canonical governance validation on the hot path risks visible latency regression. *Mitigation: add a `governance_validation_mode` parameter; default to `"fast"` (structure-check only) in production; `"strict"` (full contract validation) in test/CI.*

**R.7 — Golden Suite Instability**  
All current X.7.10 golden snapshots are pinned against shadow-mode outputs. Authoritative enforcement changes the structure of what `render_x710_contract_wiring_snapshot()` and peers produce: `hub.get_provider()` now returns via RegistryEntry, not raw adapter; evaluator outputs are authoritative, not advisory. All 11 currently-passing goldens will need regeneration. *Mitigation: the golden generator pattern in `tests/golden/x69_asset_generators.py` makes this straightforward — regenerate before pinning X.8 goldens.*

**R.8 — Matrix Runner False Positives**  
When the matrix runner upgrades to behavioral execution mode, it will encounter tests that were previously recorded as `fail` in discovery-only mode (because the file existed but symbolically indicated an incomplete path). Some of these tests may pass in behavioral mode, producing unexpected pass counts that shift the conformance hash. *Mitigation: clearly separate the DISCOVERY hash (existing) from the BEHAVIORAL hash (new) in `generate_conformance_summary()`; do not replace the existing hash with the behavioral one until behavioral mode is stable.*

**R.9 — Federation Enforcement Inconsistencies**  
`_ALLOWED_SOURCE_TYPES` is a closed set. Plugins with custom source type strings will be normalized to `"unknown"` and assessed as `untrusted`. If federation enforcement becomes authoritative before this set is made extensible, all non-standard plugins will be silently rejected. *Mitigation: make `_ALLOWED_SOURCE_TYPES` a registry-backed frozenset with a plugin registration hook before activating federation enforcement.*

---

## 2. Contract-by-Contract Enforcement Readiness

| Contract | Boundary Wired? | Shadow Mode? | Canonical Evaluator on Live Path? | Enforcement Readiness | Blocker Summary |
|---|---|---|---|---|---|
| **X.6.0** RegistryEntry | ✓ All 5 boundaries | ✓ Diagnostics active | ✗ Not stored, sidecar only | **PARTIAL** | RegistryEntry not stored as authoritative value in category registries |
| **X.6.1** Provenance | ✓ Loader-first | ✓ Diagnostics active | ✗ Not propagated through hub resolution | **PARTIAL** | Provenance not available at `hub.get_*()` call-sites; no provenance in RegistryEntry.metadata_extensions at runtime |
| **X.6.2** Version Compatibility | ✓ X.7 wrapper (`compatibility_gate.py`) | ✓ Shadow wrapper only | ✗ `evaluate_version_compatibility_contract` not on live path | **LOW** | Canonical X.6.2 evaluator only in contract file and unit tests; not wired into EffectiveIRBuilder or hub |
| **X.6.3** Security Gate | ✓ X.7 wrapper (`discovery_security_gate.py`) | ✓ Shadow wrapper only | ✗ `run_loader_discovery_security_gate` not on live path | **LOW** | Canonical X.6.3 evaluator only in contract file and unit tests; not wired into RegistryExtensionLoader |
| **X.6.4** Precedence | ✓ All 4 surfaces (loader/discovery/hub/effective builder) | ✓ Diagnostics and drift detection | ✗ Procedural `_REGISTRY_LAYER_ORDER` + `merge_registry_overlay` still authoritative | **MEDIUM** | 8 recorded drift warnings; canonical not yet deciding the winner |
| **X.6.5** Governance Metadata | ✓ Bridge at hub construction | ✓ Projection + validation diagnostics | ✗ IR governance envelope remains primary; canonical is a derived projection | **MEDIUM** | EffectiveIRBuilder still reads from `ir_governance_map`; canonical object has no authority at EffectiveIR evaluation time |
| **X.6.6** Shim Lifecycle | ✓ All 5 integration points | ✓ Stage diagnostics active | ✗ `hard_deprecation` warns; `forbidden` only warns; no rejection | **MEDIUM** | Stage escalation enforcement hooks missing; no rejection at `hard_deprecation` or `forbidden`; shim inventory not built |
| **X.6.7** Matrix | ✓ All X.6.0–X.6.9 contract groups | ✓ Conformance hash deterministic | ✗ Executor: file/symbol presence only, not behavioral | **LOW-MEDIUM** | Matrix is a binding/discovery inventory only; behavioral execution mode not implemented |
| **X.6.8** Federation | ✓ All 5 local sources | ✓ Trust/conflict metadata attached | ✗ Trust level not validated at resolution; conflict policy not enforced | **LOW** | `_ALLOWED_SOURCE_TYPES` closed; all federation is local-only metadata; no enforcement action taken |
| **X.6.9** Golden | ✓ 11 goldens passing | N/A | N/A — conformance validation, not enforcement | **STABLE** | Will require regeneration after X.8 enforcement changes; not a blocker for X.8 start |

---

## 3. Precedence Convergence Report

### Current Architecture

The precedence decision is currently made by two independent mechanisms that are tracked for drift but are not unified:

**Procedural path (authoritative):**
- `_REGISTRY_LAYER_ORDER: tuple[str, ...]` in `chord/stdlib/loader.py` defines the ordered list of layer keys.
- `merge_registry_overlay()` applies overlays in descending priority order.
- `StdlibRegistry.merged_registry_entries` holds the winner for each persona/cluster key.
- For runtime categories: `ProviderRegistry._adapters` last-write-wins; no explicit precedence.

**Canonical path (shadow):**
- `RegistryPrecedenceLayer` enum (RUNTIME_HUB > WORKSPACE_OVERLAY > SCENA_OVERLAY > PLUGIN_OVERRIDE > LOADER_DISCOVERY > STDLIB_DEFAULT).
- `evaluate_precedence_shadow()` in `precedence_shadow_adapter.py` computes the canonical winner from `candidate_entries`.
- `emit_precedence_drift_diagnostics()` emits warnings when procedural and canonical winners disagree.
- Result: 8 drift warnings in the baseline conformance run.

### Layer Mapping Status

The `_LAYER_ALIAS` dict in `precedence_shadow_adapter.py` maps string boundary names to `RegistryPrecedenceLayer` enum values. Coverage:

| String Alias | Canonical Layer | Notes |
|---|---|---|
| `"runtime_registry_hub"` / `"runtime_hub"` | `RUNTIME_HUB` | ✓ Covered |
| `"workspace"` / `"workspace_overlay"` | `WORKSPACE_OVERLAY` | ✓ Covered |
| `"scena"` / `"scena_overlay"` | `SCENA_OVERLAY` | ✓ Covered |
| `"plugins"` / `"plugin"` / `"plugin_override"` | `PLUGIN_OVERRIDE` | ✓ Covered |
| `"loader"` / `"loader_discovery"` | `LOADER_DISCOVERY` | ✓ Covered |
| `"standard_library"` / `"stdlib"` / `"stdlib_default"` | `STDLIB_DEFAULT` | ✓ Covered |
| `"shim"` | `LOADER_DISCOVERY` | ⚠ Shim mapped to loader layer — may be incorrect for hub-registered shims |
| Custom plugin source types | None | ✗ Unmapped → drift warning |

### Drift Warning Analysis (8 warnings in baseline)

The drift warnings arise from cases where:
1. The procedural winner was the last-write override (no ordering enforcement), while canonical selects the highest-priority layer that has a candidate.
2. Shim sources are mapped to `LOADER_DISCOVERY` but are registered at the `RUNTIME_HUB` layer in some paths, producing a layer mismatch.
3. Workspace overlay entries that overwrite stdlib entries procedurally sometimes lose canonically when the boundary_context annotates them as `stdlib` source type.

### Blockers for Precedence Convergence

| Blocker | Description | Required Fix |
|---|---|---|
| B-P.1 | `ProviderRegistry._adapters` has no ordering semantics; last-write wins | Add `_precedence_map: dict[str, PrecedenceLayer]` to registry; populate at registration |
| B-P.2 | 8 drift warning cases must be reviewed per-case before canonical is made authoritative | Manual per-case analysis required |
| B-P.3 | Shim layer mapping (`_LAYER_ALIAS["shim"] = LOADER_DISCOVERY`) may be wrong for hub-registered shims | Audit shim registration paths; correct alias |
| B-P.4 | No rejection semantics defined for lower-priority-wins cases in authoritative mode | Define `PrecedenceEnforcementPolicy` (warn / downgrade / reject) |

---

## 4. Governance Metadata Unification Report

### Current Architecture

Governance metadata exists in three parallel forms:

**Form 1 — IR Governance Envelope (authoritative at chord parse time):**  
`EffectiveIRBuilder` produces `Mapping[str, Any]` dicts with keys: `behavioral_constraints`, `ethics`, `lifecycle`, `governance`, `forensics`, `compatibility`, `identity`. These are the canonical outputs after chord file parsing and validation.

**Form 2 — Projected Canonical Object (shadow at runtime):**  
`project_governance_metadata(ir_governance_map, context)` converts Form 1 to `RegistryGovernanceMetadata`. Called at hub construction time in `_collect_boundary_diagnostics()`. Result stored in `hub.governance_metadata[entry_key]`.

**Form 3 — Metadata Extension in RegistryEntry (shadow at boundary):**  
`attach_governance_metadata(entry, metadata)` attempts to store the canonical object in `entry.metadata_extensions["governance_contract"]`. This works only when `entry` is a mutable `RegistryEntry`; for frozen/immutable adapters, the call silently fails.

### Unification Gap

Forms 1 and 3 are disconnected. The IR envelope at chord parse time is not the same object that ends up in `hub.governance_metadata` — the hub's version is constructed from a `GovernanceBridgeContext` with default values for fields not available at hub construction time (e.g., `risk_class`, `trust_boundary`). This means:

- Governance assertions at EffectiveIR evaluation time read from Form 1.
- Governance diagnostics at runtime read from Form 2.
- `RegistryEntry` metadata at resolution time may carry Form 3 (if attachment succeeded) or nothing.

### Blockers for Governance Unification

| Blocker | Description | Required Fix |
|---|---|---|
| B-G.1 | `project_governance_metadata()` is one-directional; IR → canonical but not canonical → IR | Implement `canonical_to_ir_envelope()` for backward-compatible consumers |
| B-G.2 | Hub governance metadata is keyed by ad-hoc string keys (`"governor:registry_overlay"`, etc.), not by canonical entry ID | Standardize to `entry.id` as the canonical key |
| B-G.3 | `attach_governance_metadata()` silently fails on frozen adapter objects | Either require `RegistryEntry` as the stored type (after E.1) or use `metadata_extensions` dict mutation gate |
| B-G.4 | Late-stage manual seeding in tests (the X.7.10 generator KeyError fix) reveals that the bridge call is not guaranteed to run before hub inspection | Enforce bridge call order in `_collect_boundary_diagnostics()` |
| B-G.5 | `validate_registry_governance_metadata_contract()` is not called on any live path | Must be called at hub construction (or lazily at first resolution) in authoritative mode |

---

## 5. Shim Lifecycle Escalation Report

### Current Lifecycle Stage Distribution

Based on X.7.7 implementation and runtime survey:

| Shim Path | Current Stage | Current Enforcement | X.8 Target Stage | X.8 Target Enforcement |
|---|---|---|---|---|
| `LegacyProviderAdapterShim` | `active` (default) | info: X7701 | `deprecated` | warning: X7702 |
| Shim entry points via discovery | `active` (default) | info: X7701 | `deprecated` | warning: X7702 |
| Hub-registered shims | `active` (default) | info: X7701 | `deprecated` | warning: X7702 |
| Loader overlay shims | `active` (default) | info: X7701 | `deprecated` | warning: X7702 |
| Hard-deprecated shims (declared) | `deprecated` (declared) | warning: X7702 | `hard_deprecation` | error: X7703 |
| Forbidden shims (declared) | `forbidden` (declared) | warning: X7705 | `forbidden` | **rejection** |
| Removed shims (declared) | `removed` (declared) | error: X7706 | `removed` | **hard exception** |

### Blockers for Lifecycle Escalation

| Blocker | Description | Required Fix |
|---|---|---|
| B-S.1 | No global shim inventory; hub cannot audit which providers are shim-wrapped before escalation | Build `hub.shim_inventory: dict[str, RegistryShimMetadata]` at construction time |
| B-S.2 | `LegacyProviderAdapterShim` has no `lifecycle_stage` attribute; defaults to `active` | Add `lifecycle_stage: str = "deprecated"` to `LegacyProviderAdapterShim.__init__` in X.8 |
| B-S.3 | `forbidden` stage emits warning but does not raise or reject | Add `raise RegistryShimForbiddenError` in `evaluate_shim_lifecycle_authoritative()` for `forbidden` stage |
| B-S.4 | `RegistryShimRemovalCriteria.all_met()` has no live wiring; criteria fields are all `False` by default | Wire `all_met()` into the hub builder; gate removal on actual runtime state |
| B-S.5 | No migration from `RegistryShimBoundaryRule` to actual enforcement; rule objects are constructed but consulted only in unit tests | Route boundary rule checks into the shim lifecycle evaluation path |

### X.6.6 Removal Criteria Status

```
all_registry_entries_migrated:          False  (RegistryEntry not yet authoritative)
governance_metadata_unified:            False  (IR envelope still primary)
precedence_rules_consolidated:          False  (procedural path still authoritative)
provenance_metadata_attached:           Partial (loader-first only)
version_compatibility_metadata_present: Partial (shadow wrapper, not canonical)
security_metadata_present:              Partial (shadow wrapper, not canonical)
golden_tests_updated:                   False  (will need X.8 regeneration)
effective_ir_paths_updated:             False  (envelope still primary)
scena_paths_updated:                    False  (scena does not consume RegistryEntry)
```

All 9 criteria are not met. X.9 full removal remains blocked by X.8 completing all 9.

---

## 6. Federation Enforcement Readiness

### Current State

Federation metadata is attached to all 5 local source types (stdlib, plugin, workspace, scena, shim). The bridge module (`federation_metadata_bridge.py`) is integrated at all 5 boundaries. Metadata tracks:
- `source_id`, `source_type`, `source_uri`
- `trust_level` (locally set based on source type)
- `precedence_policy`: always `"local-default"`
- `conflict_policy`: always `"local-default"`
- `federation_boundary`: always `"local"`
- `source_lineage`: cumulative list of source IDs through merges

### Enforcement Gaps

| Gap | Description | Severity |
|---|---|---|
| F.1 | Trust level is attached but never checked at resolution time | Critical for enforcement |
| F.2 | `RegistryFederationConflictPolicy.FAIL_CLOSED` is defined in X.6.8 but never used | High |
| F.3 | `_ALLOWED_SOURCE_TYPES` is a closed set; custom plugins → `trust_level="unknown"` → untrusted | High |
| F.4 | `RegistryFederationPrecedencePolicy` objects are tested in unit tests but not used in runtime merge | Medium |
| F.5 | `federation_boundary` is always `"local"`; no mechanism for boundary evolution | Low (X.9 scope) |
| F.6 | `RegistryFederationTrustLevel.ANCHORED` and `REMOTE` are defined but unreachable | Low (X.9 scope) |

### Blockers for Federation Enforcement

| Blocker | Description | Required Fix |
|---|---|---|
| B-F.1 | `validate_federation_metadata_shadow()` returns diagnostics but callers do not act on them | Promote to `validate_federation_metadata_authoritative()` with typed return (`accept/warn/reject`) |
| B-F.2 | `_ALLOWED_SOURCE_TYPES` is not plugin-extensible | Replace with a registered frozenset; add `register_source_type(name, default_trust)` hook |
| B-F.3 | `resolve_federation_entry()` function does not exist; resolution path has no federation gate | Implement federation gate in hub resolution path |
| B-F.4 | `merge_federation_metadata()` does not enforce conflict policy | Add conflict policy evaluation in `merge_federation_metadata()` |

---

## 7. Runtime Registry Hub Canonicalization Report

### Current Resolution Path

For `hub.get_provider("openai")`:
```
hub.get_provider(name)
  → hub.get_registry("providers")
    → self._registries["providers"]         # returns ProviderRegistry
  → registry.get(name)
    → self._adapters.get(name)              # returns raw ProviderBackend
```

`RegistryEntry` is not in this call chain. Entries are constructed at `_collect_boundary_diagnostics()` time and stored only via `attach_boundary_metadata()` calls that attempt side-channel mutation of the adapter object (which silently fails for frozen/immutable adapters). The `hub.boundary_diagnostics` list carries the evidence of what RegistryEntry *would* have been, but the entry itself is ephemeral.

### Required Changes

**Change 1 — Category Registry Storage**  
`ProviderRegistry`, `PersonaRegistry`, `MemoryRegistry`, `SafetyRegistry`, `ClusterRegistry` each acquire:
```python
_entries: dict[str, RegistryEntry]          # canonical entry objects
_adapters: dict[str, Adapter]               # adapter instances (existing)
```
`register(name, adapter)` builds a `RegistryEntry` via `construct_registry_entry` and stores both. `get(name)` returns the adapter (backward compat). `get_entry(name)` returns the `RegistryEntry`.

**Change 2 — Hub Resolution via Entry**  
`hub.get_provider(name)` validates `entry.validate_invariants()` before returning the adapter. Security gate evaluation is called here in authoritative mode.

**Change 3 — Hub Generic Entry Access**  
`hub.get_entry(category, name) -> RegistryEntry` added as the canonical resolution method. `get_provider()`, `get_persona()`, etc. become thin wrappers: `self.get_entry("providers", name).adapter_config["adapter"]`.

**Change 4 — Builder Wiring**  
`RuntimeRegistryHubBuilder.build()` calls `construct_registry_entry()` for each registered adapter at build time, storing the RegistryEntry. Diagnotics from construction are attached to `hub.boundary_diagnostics`.

**Change 5 — StdlibRegistry Convergence**  
`StdlibRegistry.merged_registry_entries` (currently a `dict[str, Any]`) becomes `dict[str, RegistryEntry]` and is used as the authoritative source for `hub.get_persona()` and `hub.get_cluster()`.

---

## 8. Deterministic Replay Assessment

### Current Replay Contract Surface

`chorais.runtime.replay_contract` provides `canonical_json()` and `canonical_hash()`. These are called by:
- `RegistryVersion.canonical_hash()` (X.6.2)
- `RegistryGovernanceMetadata.canonical_serialization()` (X.6.5)
- `RegistryFederationReadinessContract.canonical_hash()` (X.6.8)
- `RegistryPrecedenceRule.canonical_hash()` (X.6.4)

None of these hash calls are currently wired into the scena execution replay path. The scena execution pipeline (`ScenaAST → CanonicalScena → ExecutionPlan`) uses its own replay contract for stage/transition ordering and does not reference `RegistryEntry` or any canonical governance objects.

### Replay Gap Analysis

| Object | Has `canonical_hash()`? | Wired into Replay? | Gap |
|---|---|---|---|
| `RegistryEntry` | ✗ No method | ✗ No | No hash method; no wiring |
| `RegistryVersion` | ✓ Yes | ✗ No | Hash exists but not consumed by replay contract |
| `RegistryGovernanceMetadata` | ✓ `canonical_serialization()` | ✗ No | Serialization method exists; not consumed |
| `RegistryPrecedenceRule` | ✓ Yes | ✗ No | Hash exists but not consumed |
| `RegistrySecurityMetadata` | ✓ Yes | ✗ No | Hash exists but not consumed |
| `RegistryFederationReadinessContract` | ✓ Yes | ✗ No | Hash exists but not consumed |
| `ExecutionPlan` | ✓ Implied (existing replay) | ✓ Yes | Covered; registry state not included |

### Replay Stability Assessment

Current scena determinism is stable because the replay hash is computed only from `ExecutionPlan` structure — stage ordering, transition rules, halting conditions. Registry state (which provider is registered, what version, what governance constraints) does not affect the replay hash. This is the existing behavior. X.8 must not change this for currently-passing scenas.

Adding registry state to the replay hash is the *opportunity* (O.4), not a requirement. The risk (R.9) is that hash computation order must be deterministic. The recommended approach: add registry state as an *optional* replay envelope field — scenas that do not require registry-state sealing continue to work with the existing hash. Scenas that declare `registry_seal: true` in their metadata include the canonical registry hash.

### Deterministic Replay Blockers

| Blocker | Description | Required Fix |
|---|---|---|
| B-R.1 | `RegistryEntry` has no `canonical_hash()` method | Add `canonical_hash()` using `canonical_json(asdict(self))` pattern |
| B-R.2 | No aggregate registry hash (across all loaded entries) | Add `registry_canonical_hash(hub: RuntimeRegistryHub) -> str` utility |
| B-R.3 | `ExecutionPlan` has no slot for a registry seal | Add optional `registry_seal: str | None` field to `ExecutionMetadataContract` |
| B-R.4 | `CanonicalScena` pipeline does not call hub at scena compile time | Define registry-seal injection point in scena compilation pipeline |

---

## 9. X.8 Enforcement Sequencing Recommendations

The following sequencing respects dependency order:

```
X.8.1  RegistryEntry Authoritative Storage
  └─ required by: X.8.2, X.8.3, X.8.4, X.8.5, X.8.6, X.8.7, X.8.8

X.8.2  Canonical Compatibility Evaluator Enforcement
  └─ depends on: X.8.1
  └─ required by: X.8.9

X.8.3  Evaluator Runtime & Execution Semantics
  └─ depends on: X.8.2
  └─ required by: X.8.9, X.8.10

X.8.4  Canonical Security Gate Enforcement
  └─ depends on: X.8.1
  └─ required by: X.8.8, X.8.9

X.8.5  Governance Metadata Authoritative Convergence
  └─ depends on: X.8.1
  └─ required by: X.8.6, X.8.9

X.8.6  Precedence Evaluator Authoritative Mode
  └─ depends on: X.8.5
  └─ required by: X.8.9

X.8.7  Shim Lifecycle Escalation (Phase 2)
  └─ depends on: X.8.1 (shim inventory), X.8.4 (security gate on shims)
  └─ parallel with: X.8.5

X.8.8  Federation Trust Boundary Enforcement
  └─ depends on: X.8.4, X.8.1
  └─ parallel with: X.8.6, X.8.7

X.8.9  Matrix Runner Behavioral Execution Mode
  └─ depends on: X.8.2, X.8.4, X.8.5, X.8.6

X.8.10 Replay Contract Integration
  └─ depends on: X.8.1 (RegistryEntry.canonical_hash)
  └─ parallel with: X.8.6, X.8.7, X.8.8

X.8.11 Golden Suite Regeneration for Enforcement Mode
  └─ depends on: X.8.1–X.8.10 all complete
```

**Rationale for X.8.1 first:**  
All evaluator enforcement paths presuppose that the stored value is a `RegistryEntry`. The evaluators consume the entry's metadata fields. Wiring them to authoritative before the entry is the stored value means the evaluators still operate against sidecar constructions — no real enforcement gain.

**Rationale for X.8.10 parallel:**  
Replay contract integration (`RegistryEntry.canonical_hash()`, `registry_canonical_hash()`) does not depend on the evaluators being authoritative — it only depends on `RegistryEntry` being the stored value. It can proceed in parallel with X.8.6–X.8.8 once X.8.1 is complete.

**Constraint: Precedence case-by-case review must precede X.8.6.**


---
Archival remainder: archive/fugue_docs/decors/tranche-X.8/2026-04-13-branch-0-x8-insight-analysis.md
