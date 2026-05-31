# Archival Remainder

Durable extraction restored to docs/design/tranches/decors--tranche-X.8--2026-04-13-branch-0-x8-insight-analysis.md.

Before X.8.6 is started, the 8 drift warning cases from the baseline must be reviewed and categorized. This is an analytical task with no code changes; it can be done as an intake step to X.8.6.

---

## 10. Ticket Seed List for X.8

---

### X.8.1 — RegistryEntry Authoritative Storage

**Objective:** Make `RegistryEntry` the stored value in all category registries. Hub resolution paths acquire awareness of the canonical entry.

**Scope:**
- `chorais/providers/registry.py` — add `_entries: dict[str, RegistryEntry]`; update `register()`, `register_backend()`; add `get_entry(name) -> RegistryEntry`
- `chorais/persona/registry.py`, `chorais/memory/registry.py`, `chorais/safety/registry.py`, `chorais/cluster/registry.py` — same pattern
- `chorais/execution/hub.py` — add `get_entry(category, name) -> RegistryEntry`; update `get_provider()` to validate entry before returning adapter
- `chorais/execution/discovery.py` (`RuntimeRegistryHubBuilder`) — produce and store RegistryEntry at build time
- `chord/stdlib/loader.py` — update `StdlibRegistry.merged_registry_entries` to `dict[str, RegistryEntry]`
- Tests: unit tests for all updated registry classes; integration test for hub entry resolution

**Acceptance criteria:** `hub.get_entry("providers", name)` returns a `RegistryEntry` whose `validate_invariants()` passes; `hub.get_provider(name)` returns the same adapter as before.

---

### X.8.2 — Canonical Compatibility Evaluator Enforcement

**Objective:** Route `evaluate_version_compatibility_contract` (X.6.2) into `EffectiveIRBuilder` and runtime resolution. Remove shadow-only posture for compatibility evaluation.

**Scope:**
- `chorais/execution/registry_version_compatibility_contract.py` — expose `evaluate_version_compatibility_contract()` with authoritative output type
- `chord/ir/effective_builder.py` — call canonical evaluator at version-constraint resolution step; surface `RegistryCompatibilityDecision.REJECT` as load error
- `chorais/compatibility_gate.py` — either become a thin wrapper around canonical evaluator, or document as deprecated
- Tests: unit tests for authoritative evaluation; integration test with unversioned entries (verify fallback behavior); golden update

**Acceptance criteria:** A `RegistryEntry` with a version that violates runtime constraints raises a `RegistryVersionCompatibilityError` (or equivalent) on authoritative evaluation; unversioned entries receive `"0.0.0"` + `soft_deprecation` in compatibility result.

---

### X.8.3 — Evaluator Runtime & Execution Semantics

**Objective:** Define and implement runtime evaluator invocation semantics during scena execution, including runtime metadata/context construction, deterministic diagnostic propagation, runtime posture enforcement, and replay-safe runtime behavior.

**Scope:**
- Runtime evaluator invocation model across pre-execution, envelope construction, execution, and post-execution phases
- Runtime metadata and context construction surfaces for evaluator pipeline execution
- Runtime posture/trust/federation/compatibility/replay sealing enforcement continuity with X.8.2 evaluator order
- Runtime-level determinism and cache-safety constraints for evaluator execution
- Integration with runtime execution and orchestration boundaries

**Acceptance criteria:** Runtime evaluator invocation executes in canonical X.8.2.B order during execution-time phases, preserves deterministic diagnostics and hashes, and does not weaken governance/security/precedence/federation/compatibility/replay sealing posture.

---

### X.8.4 — Canonical Security Gate Enforcement

**Objective:** Route `run_loader_discovery_security_gate` (X.6.3) into `RegistryExtensionLoader` discovery loop. Untrusted and guest sources are rejected unless overridden.

**Scope:**
- `chorais/execution/registry_security_gate_contract.py` — expose `run_loader_discovery_security_gate()` with authoritative output type
- `chorais/execution/discovery.py` — call canonical security gate per-entry in the discovery loop; gate insertion on gate result
- `chorais/discovery_security_gate.py` — either become a thin wrapper, or document as deprecated
- Shim path: `RegistrySecurityMetadata.trust_level = GUEST` for shim sources; wire rejection gating
- Tests: unit tests for gate rejection; integration test with entry point discovery; golden update

**Acceptance criteria:** An entry from a source with `trust_level=UNTRUSTED` is rejected at discovery; `GUEST` sources receive a warning; `TRUSTED`/`AUTHORIZED` sources are accepted without diagnostic.

---

### X.8.5 — Governance Metadata Authoritative Convergence

**Objective:** Replace dual governance representation (IR envelope + projected object) with a single `RegistryGovernanceMetadata` canonical object stored in `RegistryEntry.metadata_extensions["governance_contract"]`.

**Scope:**
- `chorais/execution/governance_metadata_bridge.py` — add `canonical_to_ir_envelope()` for backward-compatible consumers
- `chord/ir/effective_builder.py` — replace direct `ir_governance_map` dict reads with access to `entry.metadata_extensions["governance_contract"]`; call `validate_registry_governance_metadata_contract()` in `"fast"` mode
- Standardize hub governance metadata keys to canonical entry IDs (not ad-hoc string keys)
- Enforce bridge call order in `_collect_boundary_diagnostics()` (fix late-stage seeding pattern)
- Tests: unit tests for projection + round-trip; integration test for governance at EffectiveIR reconstruction; golden update

**Acceptance criteria:** `hub.get_entry("personas", name).metadata_extensions["governance_contract"]` returns a valid `RegistryGovernanceMetadata`; `effective_builder.governance_metadata` is populated from canonical objects, not raw dicts.

---

### X.8.6 — Precedence Evaluator Authoritative Mode

**Objective:** Promote `evaluate_precedence_shadow()` to authoritative mode; route loader's merge logic through the canonical evaluator; resolve all 8 drift warning cases.

**Prerequisites:** Per-case analysis of 8 drift warnings completed (analytical intake, no code change).

**Scope:**
- `chorais/execution/precedence_shadow_adapter.py` — add `evaluate_precedence_authoritative()` with `PrecedenceEnforcementPolicy` parameter (warn / downgrade / reject)
- `chord/stdlib/loader.py` — route `merge_registry_overlay()` through authoritative evaluator; retire `_REGISTRY_LAYER_ORDER` as primary
- `ProviderRegistry` et al. — add `_precedence_map: dict[str, RegistryPrecedenceLayer]`; populate at registration
- Correct `_LAYER_ALIAS["shim"]` mapping based on drift analysis
- Tests: unit tests for authoritative mode; regression tests for all 8 resolved drift cases; golden update

**Acceptance criteria:** `evaluate_precedence_authoritative()` produces the winner; procedural merge agrees; no drift warnings remaining; all 8 drift cases resolved or documented.

---

### X.8.7 — Shim Lifecycle Escalation (Phase 2)

**Objective:** Escalate shim lifecycle enforcement from phase 1 (shadow diagnostics) to phase 2 (authoritative escalation). `hard_deprecation` → error; `forbidden` → rejection; `removed` → hard exception.

**Prerequisites:** X.8.1 complete (shim inventory requires RegistryEntry storage).

**Scope:**
- `chorais/execution/shim_lifecycle_bridge.py` — add `evaluate_shim_lifecycle_authoritative()` with `reject_on_forbidden: bool = True`
- `chorais/execution/compat/provider_registry_shim.py` — set `LegacyProviderAdapterShim.lifecycle_stage = "deprecated"` by default in X.8
- Build `hub.shim_inventory: dict[str, RegistryShimMetadata]` at hub construction time
- Wire `RegistryShimRemovalCriteria` against actual runtime inventory state
- Update `RegistryShimRemovalTimeline` to reflect X.8 escalation (X.8 = hard_deprecation errors active)
- Tests: unit tests for escalation; integration test for forbidden rejection; shim inventory validation

**Acceptance criteria:** Hub construction with a `forbidden`-stage shim raises `RegistryShimForbiddenError`; `hard_deprecation` shims emit errors in the diagnostic log; `hub.shim_inventory` is populated with all detected shim entries.

---

### X.8.8 — Federation Trust Boundary Enforcement

**Objective:** Enforce federation trust levels at resolution time. Untrusted sources are rejected unless explicitly allowed. Conflict policy `FAIL_CLOSED` is the default.

**Prerequisites:** X.8.4 (security classification), X.8.1 (RegistryEntry storage).

**Scope:**
- `chorais/execution/federation_metadata_bridge.py` — add `validate_federation_metadata_authoritative()` returning `FederationValidationResult(accept|warn|reject)`
- Make `_ALLOWED_SOURCE_TYPES` a registry-backed mutable set with `register_federation_source_type(name, default_trust)` hook
- Add federation gate in `hub.get_entry()` path: check `trust_level` before returning
- Wire `RegistryFederationConflictPolicy.FAIL_CLOSED` as default in `merge_federation_metadata()`
- Tests: unit tests for trust level enforcement; integration test with custom source type registration; golden update

**Acceptance criteria:** Resolving an entry with `trust_level="untrusted"` raises `FederationTrustError`; custom plugin source types can be registered and receive an appropriate trust level; `FAIL_CLOSED` policy is applied to cross-namespace merges.

---

### X.8.9 — Matrix Runner Behavioral Execution Mode

**Objective:** Upgrade `registry_contract_matrix_runner.py` default executor from file/symbol presence to behavioral test execution. Produce a separate BEHAVIORAL conformance hash.

**Scope:**
- `chorais/execution/registry_contract_matrix_runner.py` — add `MatrixExecutionMode` enum (`DISCOVERY` / `BEHAVIORAL`); implement behavioral executor using `unittest.TestLoader` + `TestRunner` (no pytest subprocess dependency); add `run_contract_matrix(mode=MatrixExecutionMode.BEHAVIORAL)`
- Update `generate_conformance_summary()` to include `behavioral_pass_count`, `behavioral_fail_count`
- Add `compute_behavioral_conformance_hash()` separate from existing discovery hash
- Update `emit_matrix_diagnostics()` to report behavioral results
- Tests: unit tests for behavioral executor; golden test for behavioral summary shape; regression test confirming DISCOVERY hash is unchanged

**Acceptance criteria:** `run_contract_matrix(mode=BEHAVIORAL)` returns a summary with `behavioral_pass_count > 0`; DISCOVERY hash is unchanged; BEHAVIORAL hash is distinct and deterministic.

---

### X.8.10 — Replay Contract Integration

**Objective:** Register registry canonical hashes as optional scena execution replay components. Enable `registry_seal: true` mode in scena metadata.

**Prerequisites:** X.8.1 (RegistryEntry.canonical_hash requires entry storage).

**Scope:**
- `chorais/registry_entry_boundary_adapter.py` — add `canonical_hash()` method to `RegistryEntry`
- New utility: `chorais/execution/registry_seal.py` — `registry_canonical_hash(hub: RuntimeRegistryHub) -> str` (aggregate hash of all entries in all category registries)
- `chorais/scena/compiled.py` (`ExecutionMetadataContract`) — add `registry_seal: str | None = None` optional field
- Scena compiler: if scena metadata declares `registry_seal: true`, compute and embed registry seal at compile time
- Tests: unit tests for `RegistryEntry.canonical_hash()`; unit tests for `registry_canonical_hash()`; integration test for sealed scena

**Acceptance criteria:** Two scenas compiled against the same registry produce the same `registry_seal`; adding a new provider to the hub changes the seal; scenas without `registry_seal` metadata continue to compile and execute without change.

---

### X.8.11 — Golden Suite Regeneration for Enforcement Mode

**Objective:** Regenerate all X.7.10 golden snapshots against authoritative-mode outputs. Establish the X.8 conformance baseline with an enforcement-mode hash.

**Prerequisites:** X.8.1–X.8.10 all complete.

**Scope:**
- `tests/golden/x69_asset_generators.py` — update all `render_x710_*` functions to produce enforcement-mode outputs; add `render_x810_*` functions for new enforcement surfaces
- Regenerate and re-pin all 11 X.7.10 golden tests; add new X.8.11 goldens
- Update `docs/governance/x8-conformance-report-x69-baseline.md` with enforcement-mode conformance hash and updated behavioral matrix hash
- Update `docs/governance/x6-x7-contract-integration-summary.md` with X.8 enforcement posture notes
- Session log: add X.8 completion status and final conformance hash

**Acceptance criteria:** All golden tests pass with enforcement-mode outputs pinned; `docs/governance/x8-conformance-report-x69-baseline.md` reflects a new authoritative conformance hash; drift_totals: error=0, warning=0 (all 8 precedence warnings resolved).

---

## Appendix: Key File Reference

| Module | Role in X.8 |
|---|---|
| `chorais/execution/hub.py` | Primary target: canonical resolution path, shim inventory, entry-aware accessors |
| `chorais/providers/registry.py` | Add `_entries`; update `register()`, `get()` |
| `chorais/registry_entry_boundary_adapter.py` | Add `canonical_hash()`; RegistryEntry is the new authoritative carrier |
| `chorais/execution/discovery.py` | Security gate enforcement on discovery loop; hub builder RegistryEntry storage |
| `chord/stdlib/loader.py` | Precedence evaluator routing; `merged_registry_entries` → RegistryEntry; governance envelope migration |
| `chord/ir/effective_builder.py` | Governance canonical convergence; compatibility evaluator enforcement |
| `chorais/execution/precedence_shadow_adapter.py` | Promote to authoritative mode; add `PrecedenceEnforcementPolicy` |
| `chorais/execution/governance_metadata_bridge.py` | Add `canonical_to_ir_envelope()`; enforce projection order |
| `chorais/execution/shim_lifecycle_bridge.py` | Add `evaluate_shim_lifecycle_authoritative()`; add `RegistryShimForbiddenError` |
| `chorais/execution/federation_metadata_bridge.py` | Add `validate_federation_metadata_authoritative()`; extensible source type registry |
| `chorais/execution/registry_contract_matrix_runner.py` | Add behavioral execution mode; separate BEHAVIORAL hash |
| `chorais/execution/registry_version_compatibility_contract.py` | Expose authoritative evaluator |
| `chorais/execution/registry_security_gate_contract.py` | Expose authoritative gate |
| `chorais/compatibility_gate.py` | Document or deprecate as wrapper |
| `chorais/discovery_security_gate.py` | Document or deprecate as wrapper |
| `tests/golden/x69_asset_generators.py` | Regenerate and add enforcement-mode renderers |
| `docs/governance/x8-conformance-report-x69-baseline.md` | Final target: enforcement-mode baseline |

---

## X.8.1.H Completion Log — Pipe Discovery and Stdlib Integration

### Intake
- Ticket: X.8.1.H
- Objective: make pipes first-class discoverable runtime assets across stdlib/workspace/plugin sources, fully registry-backed through PipeRegistry + RegistryEntry metadata contracts.

### Status
- Completed on 2026-04-14.
- Non-negotiable path upheld: all ingested pipes flow through PipeRegistry.register and surface via RuntimeRegistryHub list/get entry APIs.

### Progress Delta
- Extended plugin discovery to include `chorus.pipes` entry point group in `RegistryExtensionLoader`.
- Added plugin pipe payload normalization for adapters + optional capabilities + metadata overlays.
- Added canonical plugin pipe metadata construction (`governance_contract`, `security_contract`, `provenance_contract`, `federation_contract`, `precedence_contract`).
- Added builder-level stdlib/workspace manifest ingestion APIs:
  - `with_stdlib_pipe_manifest(...)`
  - `with_workspace_pipe_manifest(...)`
- Added manifest ingestion diagnostics in X7B space for malformed/missing pipe definitions and import/factory failures.
- Added per-pipe metadata storage in builder and ensured `build()` registers pipes with full metadata through PipeRegistry.
- Added discovery precedence shadow evaluation coverage for `pipe` category.
- Added runtime-hub construction boundary diagnostics loop for discovered/built pipes.

### Test Delta
- New test suite: `tests/unit/test_pipe_discovery_x81h.py`.
- Coverage includes:
  - stdlib manifest ingestion and metadata contract attachment
  - workspace manifest ingestion and workspace provenance semantics
  - plugin pipe entry point discovery, capability coercion, metadata provenance
  - plugin discovery failure diagnostics (X7B98) + discovery_errors capture
  - hub visibility (`list_registries`, `list_entries("pipes")`, `get_pipe`, `collect_boundary_diagnostics`)
- Targeted validation: 91 passed (x81h + x81g + autodiscovery).
- Canonical regression bundle + X.8.1.H: 244 passed.

### Non-Weakening Notes
- Existing categories (providers/memory/safety/personas/clusters) remained green in canonical regression bundle.
- Pipe discovery path is registry-backed and contract-attached; no side-loading into hub maps.

---

## X.8.1.I Completion Log — Governance, Security, and Compatibility for Pipes

### Intake
- Ticket: X.8.1.I
- Objective: enforce pipe-specific governance, security, and compatibility rules on `hub.get_entry("pipes", name)` and preserve pipe category semantics + X7B diagnostics.

### Status
- Completed on 2026-04-14.
- `get_pipe(name)` remains enforcement-backed via `get_entry("pipes", name)` and does not bypass checks.

### Progress Delta
- Added pipe-specific enforcement errors in `chorais/pipes/adapter.py`:
  - `PipeGovernanceError`
  - `PipeSecurityError`
  - `PipeCompatibilityError`
- Exported new error classes from `chorais/pipes/__init__.py`.
- Implemented pipe-only enforcement spine in `RuntimeRegistryHub` (`chorais/execution/hub.py`):
  - governance checks (strict posture + network side effects, production + experimental tags, workspace usage scopes)
  - security checks (untrusted plugin in high-trust context, network pipe sandboxing in restricted envs, cross-workspace execution gate)
  - compatibility checks (upstream/output schema mismatches, required streaming mode mismatch)
- Added deterministic pipe-scoped diagnostics through `PipeRegistry.attach_diagnostic` with X7B codes:
  - governance: `X7B20`, `X7B21`, `X7B22`
  - security: `X7B30`, `X7B31`, `X7B32`
  - compatibility: `X7B40`, `X7B41`, `X7B42`
- Updated `PipeRegistry._build_entry` to preserve full metadata extensions so runtime compatibility/governance context is available at enforcement time.

### Test Delta
- New test suite: `tests/unit/test_pipe_enforcement_x81i.py`.
- Unit coverage includes:
  - governance blocking rules + X7B diagnostics
  - security blocking rules + X7B diagnostics
  - compatibility blocking rules + X7B diagnostics
- Integration coverage includes:
  - `hub.get_pipe(name)` failure on hard policy violations
  - diagnostics visible via `hub.collect_boundary_diagnostics()`
  - non-weakening check that other categories still resolve.
- Targeted validation: 65 passed (`x81i + x81h + x81g`).
- Canonical regression bundle + X.8.1.I: 252 passed.

### Non-Weakening Notes
- Enforcement is scoped to `pipes` category only; other categories are unchanged by hook behavior.
- Existing canonical regression suites remained green while adding pipe enforcement coverage.

---

## X.8.1.J Completion Log — WorkspaceRegistry Canonicalization

### Intake
- Ticket: X.8.1.J
- Objective: promote workspace scope from overlay-like behavior to a first-class registry layer backed by `RegistryEntry` objects and canonical metadata contracts.

### Status
- Completed on 2026-04-14.
- Workspace scope is now represented by a dedicated `WorkspaceRegistry` and exposed via hub category surface.

### Progress Delta
- Added new module:
  - `chorais/workspace/registry.py`
  - `chorais/workspace/__init__.py`
- Implemented `WorkspaceRegistry(BaseCategoryRegistry[Any, Any])` with:
  - `category_name = "workspace"`
  - canonical entry construction via `construct_registry_entry` / `attach_boundary_metadata`
  - structural metadata enforcement for required domains:
    - `governance_contract`, `security_contract`, `provenance_contract`, `federation_contract`, `precedence_contract`
  - workspace category tagging through `metadata_extensions["workspace_category"]`
  - workspace diagnostics code space `X7Wxx`
- Added `WorkspaceStoredAdapter` envelope so workspace entries retain original category + adapter payload.
- Updated `RuntimeRegistryHub` to include first-class `workspace` category:
  - `_KNOWN_CATEGORIES` and aliases now include workspace
  - constructor accepts `workspace` registry (defaults to `WorkspaceRegistry()`)
  - added `.workspace` property
- Updated `RuntimeRegistryHubBuilder` to canonicalize workspace ingestion:
  - added internal `_workspace_registry`
  - added `with_workspace_entry(...)` API
  - changed `with_workspace_pipe_manifest(...)` path to populate workspace registry only (no direct `_pipes` insertion)
  - in `build()`, materialized workspace entries into effective category registries (pipes/personas/clusters) for current resolution behavior while preserving workspace as authoritative source layer
  - merged workspace diagnostics into builder diagnostics and hub boundary surface

### Test Delta
- New suite: `tests/unit/test_workspace_registry_x81j.py`.
- Unit coverage:
  - workspace persona/cluster/pipe registration as `RegistryEntry`
  - adapter/capability storage behavior
  - metadata domain enforcement and workspace diagnostics
- Integration coverage:
  - workspace manifest populates `WorkspaceRegistry` only prior to build
  - `hub.list_entries("workspace")` exposes workspace entries
  - workspace overrides materialize into effective category view for `get_pipe`
  - workspace-scoped pipe security enforcement remains active after materialization
- Targeted impacted suites: 157 passed.
- Canonical regression bundle + X.8.1.J: 260 passed.

### Non-Weakening Notes
- Existing category registries remained green while adding the structural workspace registry layer.
- Diagnostics/governance/security posture stayed additive; no side-map bypass path introduced for workspace pipe manifests.

---

## X.8.1.K Completion Log — ScenaRegistry Canonicalization

### Intake
- Ticket: X.8.1.K
- Objective: make scenas first-class `RegistryEntry` objects with canonical registry mechanics, while delegating lifecycle/storage semantics to ADR-0058.

### Status
- Completed on 2026-04-14.
- Scenas are now represented by a dedicated `ScenaRegistry` and exposed through the runtime hub under the `scenas` category.

### Progress Delta
- Added new module:
  - `chorais/scena/registry.py`
- Extended exports:
  - `chorais/scena/__init__.py`
- Extended canonical category enums to recognize `scena`:
  - `chorais/registry_entry_boundary_adapter.py`
  - `chorais/execution/canonical_registry_contract.py`
- Implemented `ScenaRegistry(BaseCategoryRegistry[ScenaConfig, ScenaCapabilityContract])` with:
  - `category_name = "scenas"`
  - canonical entry construction via `construct_registry_entry` / `attach_boundary_metadata`
  - run-id keyed registration semantics with duplicate rejection
  - structured scena adapter payload via `ScenaConfig`
  - structured capability payload via `ScenaCapabilityContract`
  - required metadata domain checks for:
    - `governance_contract`, `security_contract`, `provenance_contract`, `federation_contract`, `precedence_contract`, `scena_lifecycle_contract`
  - scena diagnostics code space `X7Cxx`
  - lifecycle helpers aligned to ADR-0058:
    - `get_scena(run_id)`
    - `archive_scena(run_id)`
    - `purge_scena(run_id)`
    - `promote_scena(run_id)`
- Updated `RuntimeRegistryHub` to include first-class `scenas` category:
  - `_KNOWN_CATEGORIES` and aliases now include `scena` / `scenas`
  - constructor accepts `scenas` registry (defaults to `ScenaRegistry()`)
  - added `get_scena(run_id)` accessor
- Updated `RuntimeRegistryHubBuilder` to canonicalize scena ingestion:
  - added internal `_scena_registry` scaffolding and scena storage buckets
  - added `with_scena_entry(...)` API
  - in `build()`, materializes scena entries into `ScenaRegistry`
  - merges scena diagnostics into builder boundary diagnostics and hub surface
- Stored lifecycle semantics by reference to ADR-0058 rather than duplicating them in ticket-local logic.

### Test Delta
- New suite: `tests/unit/test_scena_registry_x81k.py`.
- Unit coverage:
  - scena registration creates canonical `RegistryEntry` objects
  - capability storage and lookup behavior
  - duplicate run-id rejection
  - required metadata diagnostics and lifecycle state validation
  - archive/purge/promotion lifecycle guardrails aligned to ADR-0058
- Integration coverage:
  - `RuntimeRegistryHubBuilder.with_scena_entry(...)` populates `ScenaRegistry`
  - `hub.get_scena(run_id)` returns the expected `ScenaConfig`
  - `hub.list_entries("scenas")` exposes scena entries through the hub category surface
- Targeted impacted suites: 66 passed.
- Canonical regression bundle + X.8.1.K: 268 passed.

### Non-Weakening Notes
- Existing hub/category registry behavior remained green while adding the new `scenas` registry surface.
- Lifecycle enforcement follows ADR-0058 transition rules rather than introducing ad-hoc scena mutation semantics.

---

## X.8.1.L Completion Log — Scena Creation, Ingestion, and Materialization

### Intake
- Ticket: X.8.1.L
- Objective: establish one canonical pathway for scena creation and ingestion across runtime/workspace/stdlib/plugin/distributed sources, and materialize scenas into HOT/WARM/COLD in alignment with ADR-0058.

### Status
- Completed on 2026-04-14.
- Scena creation and ingestion now converge through a single canonical pipeline surface and materialize through `ScenaRegistry.ingest_scena(...)`.

### Progress Delta
- Added new module:
  - `chorais/scena/ingestion.py`
- Extended scena exports:
  - `chorais/scena/__init__.py`
- Implemented canonical creation and ingestion APIs:
  - `create_scena(assembly_id, parameters, *, owner, workspace_id, governance_context) -> str`
  - `ingest_scena_payload(payload, *, governance_context, source_type, source_id, source_uri, boundary) -> str`
  - `GovernanceContext` policy/control surface for registration + diagnostics routing
- Extended `ScenaRegistry` with materialization and tier-aware ingestion:
  - `ingest_scena(...) -> ScenaStorageTier`
  - internal WARM/COLD stores (`ScenaStoredArtifact`)
  - deterministic tier resolution for HOT/WARM/COLD based on lifecycle + materialization contracts
  - promotion support from WARM/COLD back to HOT via `promote_scena(run_id)`
  - validation of capabilities + metadata for all ingestion tiers
- Extended plugin auto-discovery pipeline in `RegistryExtensionLoader`:
  - scans `chorus.scenas` entry point group
  - resolves plugin scena payloads into canonical `ScenaConfig` + `ScenaCapabilityContract` + metadata extensions
  - emits X7C diagnostics for plugin ingestion failures
- Extended `RuntimeRegistryHubBuilder` for canonical scena source convergence:
  - `create_scena(...)` (runtime creation API)
  - `with_workspace_scena_manifest(...)`
  - `with_stdlib_scena_manifest(...)`
  - `with_plugin_scena_manifest(...)`
  - `with_distributed_scena_manifest(...)`
  - shared `_ingest_scena_manifest(...)` and `_append_scena_diag(...)` plumbing
- Updated discovery merge/build flow:
  - discovered scena plugins now merge into builder state with precedence metadata
  - build stage now materializes scenas via `scena_reg.ingest_scena(...)` instead of direct register-only behavior

### Test Delta
- New suite: `tests/unit/test_scena_ingestion_x81l.py`.
- Unit/integration coverage includes:
  - runtime `create_scena(...)` produces unique run IDs and registers canonical entries
  - governance hard-block on creation with diagnostic emission
  - workspace/stdlib/plugin/distributed manifests all flow through one ingestion pipeline
  - metadata + capability construction checks during ingestion
  - HOT/WARM/COLD materialization rules and promotion behavior

---

## X.8.2.I Completion Log — Evaluator Integration with Runtime Registry Hub

### Intake
- Ticket: X.8.2.I
- Objective: make the X.8.2 evaluator pipeline authoritative on runtime hub resolution and scena lifecycle boundaries without weakening X.8.1 substrate semantics.

### Status
- Completed on 2026-04-15.
- RuntimeRegistryHub is now the authoritative evaluator orchestration surface for registry resolution and scoped scena lifecycle invocation contexts.

### Progress Delta
- Added canonical evaluator orchestration helpers to `chorais/execution/hub.py` for:
  - `registry_entry_resolution`
  - `scena_creation`
  - `scena_ingestion_materialization`
  - `scena_persistence_retrieval`
  - `scena_execution_envelope`
- Added authoritative fail-closed exception surface: `RuntimeRegistryHub.EvaluatorPipelineBlockedError`.
- Integrated evaluator execution into `RuntimeRegistryHub.get_entry(...)` for direct registry-entry resolution paths.
- Added deterministic metadata synthesis for governance, security, provenance, precedence, federation, compatibility, and replay sealing domains when callers provide partial metadata.
- Added evaluator trace recording on `hub.evaluator_traces` and propagated evaluator diagnostics into hub boundary diagnostics.
- Wired optional hub-mediated evaluator invocation into:
  - `chorais/scena/ingestion.py` creation path
  - `chorais/scena/ingestion.py` ingestion path
  - `chorais/scena/persistence.py` persistence path
  - `chorais/scena/persistence.py` retrieval/promotion path
  - `chorais/scena/execution_envelope.py` execution-envelope construction path
- Ensured replay sealing defaults align to caller-provided scena/registry/envelope payload hashes where available.

### Test Delta
- Added focused integration suite: `tests/unit/test_runtime_registry_hub_evaluator_integration_x82i.py`.
- Validated focused affected bundle:
  - `tests/unit/test_runtime_registry_hub_evaluator_integration_x82i.py`
  - `tests/unit/test_scena_execution_envelope_x81n.py`
  - `tests/unit/test_scena_ingestion_x81l.py`
  - `tests/unit/test_scena_persistence_x81m.py`
- Result: 92 passed in 0.46s.

### Non-Weakening Notes
- X.8.1.L / X.8.1.M / X.8.1.N substrate behaviors remain intact; integration is additive and hub-scoped.
- Registry-resolution enforcement remains compatible with existing pipe-specific enforcement hooks; X.8.2 pipeline now executes before category-specific pipe enforcement.

---

## X.8.2.J Completion Log — Evaluator Diagnostic Domain & Error Model

### Intake
- Ticket: X.8.2.J
- Objective: define and implement the canonical diagnostic language for all X.8.2 evaluators (domains, code structure, severities, provenance, propagation, determinism).

### Status
- Completed on 2026-04-15.
- Diagnostic namespaces, provenance model, deterministic normalization, and propagation coverage are now codified and tested.

### Progress Delta
- Implemented canonical diagnostic-domain enforcement in `chorais/execution/evaluators/contract.py`:
  - added `EvaluatorDiagnosticDomain`
  - added evaluator→domain mapping table `EVALUATOR_DIAGNOSTIC_DOMAIN_BY_EVALUATOR`
  - added strict code-format validation (`X7<Domain><NN>`)
  - enforced evaluator-prefix/domain consistency
  - normalized code/evaluator names deterministically
  - enforced non-empty deterministic message surface
- Implemented canonical provenance model:
  - added `DiagnosticProvenance` dataclass
  - added deterministic provenance defaults for workspace/scena/entry/federated node/posture/trust extraction
  - ensured provenance is serialized in `EvaluatorResult.canonical_payload()`
- Exported new diagnostic symbols through evaluator package surface (`chorais/execution/evaluators/__init__.py`).
- Updated evaluator foundation tests to canonical diagnostic namespaces:
  - `tests/unit/test_evaluator_contract_x82a.py`
  - `tests/unit/test_evaluator_pipeline_x82b.py`
- Added dedicated diagnostic-model suite:
  - `tests/unit/test_evaluator_diagnostics_x82j.py`
  - covers namespace validation, malformed-code rejection, severity/provenance behavior, deterministic payload/hash, and propagation ordering.
- Added governance specification artifact:
  - `docs/governance/x8-2-j-evaluator-diagnostic-domain-and-error-model.md`
- Added cross references from tranche framing/pipeline governance docs:
  - `docs/governance/x8-2-0-evaluator-framework-tranche-framing-mandate.md`
  - `docs/governance/x8-2-b-evaluator-invocation-pipeline-ordering-contract.md`
- Resolved circular-import risk discovered during regression by removing runtime package dependency from evaluator hashing paths:
  - local deterministic hash helper in `contract.py`
  - local deterministic hash helper in `replay_sealing.py`

### Test Delta
- Focused evaluator tranche regression executed:
  - `tests/unit/test_evaluator_contract_x82a.py`
  - `tests/unit/test_evaluator_pipeline_x82b.py`
  - `tests/unit/test_governance_evaluator_x82c.py`
  - `tests/unit/test_security_evaluator_x82d.py`
  - `tests/unit/test_precedence_evaluator_x82e.py`
  - `tests/unit/test_federation_evaluator_x82f.py`
  - `tests/unit/test_compatibility_evaluator_x82g.py`
  - `tests/unit/test_replay_sealing_evaluator_x82h.py`
  - `tests/unit/test_runtime_registry_hub_evaluator_integration_x82i.py`
  - `tests/unit/test_evaluator_diagnostics_x82j.py`
- Result: 129 passed in 0.58s.

### Non-Weakening Notes
- Existing evaluator blocking and propagation semantics remain intact under X.8.2.B ordering.
- Diagnostic enforcement is additive and posture-preserving for governance/security/precedence/federation/compatibility/replay sealing surfaces.

---

## X.8.2.K Completion Log — Evaluator Test Harness & Determinism Framework

### Intake
- Ticket: X.8.2.K
- Objective: implement a unified evaluator determinism harness and enforce reproducible behavior for evaluator outputs, diagnostics, provenance, pipeline ordering, and replay surfaces.

### Status
- Completed on 2026-04-16.
- Determinism harness, mutation guard, hash/diagnostic stability validators, and replay/pipeline determinism tests are implemented and passing.

### Progress Delta
- Added reusable harness module: `chorais/execution/evaluators/test_harness.py`.
- Harness capabilities implemented:
  - deterministic evaluator runner (`run_determinism_harness`)
  - deterministic pipeline replay runner (`run_pipeline_replay`)
  - deterministic context/input helper (`DeterministicInputFactory`)
  - mutation guard for subject/metadata/context (`MutationGuard`)
  - hash stability validator (`HashStabilityValidator`)
  - diagnostic stability validator (`DiagnosticStabilityValidator`)
  - canonical diagnostic signature utility (`diagnostic_signature`)
- Exported harness primitives through evaluator package surface (`chorais/execution/evaluators/__init__.py`).
- Added/expanded X.8.2.K suite: `tests/unit/test_evaluator_harness_determinism_x82k.py`.
- Implemented required harness-feature coverage:
  - evaluator determinism checks across all evaluators
  - pipeline replay determinism checks
  - scena ingest/persist/retrieve/execute replay-stability checks
  - federated determinism checks
  - snapshot stability checks (scena/registry/envelope payloads)
  - differential determinism checks (controlled semantic input change)
  - stress replay determinism checks (`runs=20`)
  - harness self-validation (`runs >= 2` guard)
- Fixed determinism leak in hub integration by removing `RegistryEntry` metadata mutation during registry-resolution evaluator execution.
  - Updated `tests/unit/test_runtime_registry_hub_evaluator_integration_x82i.py` assertions to validate hub-level traces/diagnostics instead of entry mutation.

### Test Delta
- Targeted K-adjacent suites: 21 passed in 0.40s.
- Full focused X.8.2 A-K regression bundle:
  - `test_evaluator_contract_x82a.py`
  - `test_evaluator_pipeline_x82b.py`
  - `test_governance_evaluator_x82c.py`
  - `test_security_evaluator_x82d.py`
  - `test_precedence_evaluator_x82e.py`
  - `test_federation_evaluator_x82f.py`
  - `test_compatibility_evaluator_x82g.py`
  - `test_replay_sealing_evaluator_x82h.py`
  - `test_runtime_registry_hub_evaluator_integration_x82i.py`
  - `test_evaluator_diagnostics_x82j.py`
  - `test_evaluator_harness_determinism_x82k.py`
- Result: 137 passed in 0.62s.

### Non-Weakening Notes
- Harness framework is additive and does not change evaluator policy logic.
- Determinism leak from entry-mutation was eliminated, strengthening replay stability guarantees for execution-envelope hashing.
- Targeted impacted suites: 108 passed.
- Canonical regression bundle + X.8.1.K + X.8.1.L: 276 passed.

### Non-Weakening Notes
- Governance/security diagnostics remain additive and enforced for scena creation/ingestion surfaces.
- Existing provider/memory/safety/persona/cluster/pipe/workspace behavior remained green while introducing scena ingestion/materialization.

## X.8.2.1.O Completion Log — X.8.1 Tranche Closure, Completeness Verification & Governance Validation

### Intake
- Ticket: X.8.2.1.O
- Objective: validate X.8.1.A through X.8.1.N for contract completeness, dependency correctness, evaluator hook coverage, metadata/capability conformance, diagnostic coverage, replay determinism, governance posture alignment, and forward-leakage safety.

### Status
- Status: Implemented.
- Completion date: 2026-04-14.
- Outcome: PASS (ready for X.8.2), with one non-blocking compatibility remediation tracked.

### Progress Delta
- Added X.8.1.N execution envelope implementation surface:
  - `chorais/scena/execution_envelope.py`
  - canonical immutable structures: `ExecutionContext`, `ExecutionProvenance`, `ExecutionEnvelopeSeal`, `ScenaExecutionEnvelope`
  - deterministic runtime binding API: `build_scena_execution_envelope(...)`
  - replay helpers: `seal_execution_envelope(...)`, `replay_equivalent(...)`
  - execution-time evaluator gates with diagnostics: governance/security/precedence/federation
- Updated scena public exports:
  - `chorais/scena/__init__.py`
- Stabilized X.8.1.N test harness to avoid unrelated runtime import-cycle contamination while preserving behavioral coverage:
  - `tests/unit/test_scena_execution_envelope_x81n.py`
- Produced tranche closure deliverables:
  - `docs/governance/x8-2-1-o-x81-tranche-validation-report.md`
  - `docs/governance/x8-2-1-o-x81-issues-remediation-plan.md`
  - `docs/governance/x8-2-1-o-x81-gc-signoff-statement.md`

### Test Delta
- New suite: `tests/unit/test_scena_execution_envelope_x81n.py`.
- New suite result: 17 passed.
- Closure evidence bundle result:
  - `tests/unit/test_scena_registry_x81k.py`
  - `tests/unit/test_scena_ingestion_x81l.py`
  - `tests/unit/test_scena_persistence_x81m.py`
  - `tests/unit/test_scena_execution_envelope_x81n.py`
  - `tests/unit/test_docs_scena_ingestion_stability_x81l.py`
  - Result: 106 passed.

### Non-Weakening Notes
- X.8.1 closure validation confirms no governance/security posture weakening in scena creation, ingestion, persistence, retrieval, or execution-envelope binding paths.
- No authoritative X.8.2+ evaluator logic was forward-implemented in X.8.1; only staged hook surfaces/choke-points are present.

## X.8.2.0 Completion Log — Evaluator Framework Tranche Framing & Governance Mandate

### Intake
- Ticket: X.8.2.0
- Objective: define X.8.2 scope, boundaries, sequencing, evaluator invariants, and governance mandate for canonical evaluator framework rollout.

### Status
- Status: Implemented.
- Completion date: 2026-04-14.
- Outcome: Mandate locked and referenced by tranche closure artifacts.

### Progress Delta
- Added authoritative X.8.2 framing document:
  - `docs/governance/x8-2-0-evaluator-framework-tranche-framing-mandate.md`
  - includes scope, out-of-scope boundaries, evaluator invariants, invocation-pipeline mandate, sequencing, deliverables, and acceptance criteria.
- Linked mandate into existing closure artifacts:
  - `docs/governance/x8-2-1-o-x81-tranche-validation-report.md`
  - `docs/governance/x8-2-1-o-x81-gc-signoff-statement.md`

### Test Delta
- Documentation framing ticket; no runtime logic changed.
- Existing closure evidence remains authoritative:
  - X.8.1 scena tranche bundle result: 106 passed.

### Non-Weakening Notes
- X.8.2.0 introduces no policy-content implementation, no evaluator side effects, and no substrate redefinition.
- Boundaries are explicit: ADR-0058 and X.8.1.L/M/N remain authoritative for lifecycle, ingestion, persistence, and execution-envelope substrate semantics.

## X.8.2.A Completion Log — Evaluator Canonical Interface Contract

### Intake
- Ticket: X.8.2.A
- Objective: define canonical evaluator interface, immutable input/output models, invariants, invocation semantics, and diagnostic model for all X.8.2 evaluators.

### Status
- Status: Implemented.
- Completion date: 2026-04-15.
- Outcome: Foundational evaluator contract locked in code, tests, and governance documentation.

### Progress Delta
- Added canonical evaluator contract module:
  - `chorais/execution/evaluators/contract.py`
  - includes `BaseEvaluator`, `EvaluatorMetadata`, `EvaluatorContext`, `EvaluatorResult`, `EvaluatorDiagnostic`, `EvaluatorSeverity`, and contract validator helper.
- Added evaluator package exports:
  - `chorais/execution/evaluators/__init__.py`
  - `chorais/execution/__init__.py` lazy-export map updated for X.8.2 evaluator contract symbols.
- Added governance contract document:
  - `docs/governance/x8-2-a-evaluator-canonical-interface-contract.md`
- Updated X.8.2 framing references:
  - `docs/governance/x8-2-0-evaluator-framework-tranche-framing-mandate.md`

### Test Delta
- New suite: `tests/unit/test_evaluator_contract_x82a.py`.
- X.8.2.A suite result: 10 passed.
- Focused cross-ticket regression:
  - `tests/unit/test_evaluator_contract_x82a.py`
  - `tests/unit/test_scena_execution_envelope_x81n.py`
  - `tests/unit/test_scena_persistence_x81m.py`
  - Result: 89 passed.

### Non-Weakening Notes
- X.8.2.A introduces framework contracts only and no evaluator policy-content implementation.
- Contract invariants explicitly prohibit side effects, storage/lifecycle mutation, and registry mutation, preserving X.8.1 substrate authority boundaries.

## X.8.2.B Completion Log — Evaluator Invocation Pipeline & Ordering Contract

### Intake
- Ticket: X.8.2.B
- Objective: define the canonical evaluator ordering, invocation semantics, blocking rules, diagnostic propagation rules, invocation contexts, and determinism guarantees for all evaluator pipeline executions.

### Status
- Status: Implemented.
- Completion date: 2026-04-15.
- Outcome: Canonical evaluator pipeline contract locked in code, tests, and governance documentation.

### Progress Delta
- Added canonical evaluator pipeline module:
  - `chorais/execution/evaluators/pipeline.py`
  - includes `EvaluatorPhase`, `EvaluatorInvocationContext`, `CANONICAL_EVALUATOR_ORDER`, `INVOCATION_CONTEXT_ORDER`, `EvaluatorPipelineTrace`, `EvaluatorPipelineContractError`, `expected_evaluator_order(...)`, and `run_evaluator_pipeline(...)`.
- Added pipeline exports:
  - `chorais/execution/evaluators/__init__.py`
  - `chorais/execution/__init__.py` lazy-export map updated for pipeline contract symbols.
- Added governance contract document:
  - `docs/governance/x8-2-b-evaluator-invocation-pipeline-ordering-contract.md`
- Updated cross-references:
  - `docs/governance/x8-2-0-evaluator-framework-tranche-framing-mandate.md`
  - `docs/governance/x8-2-a-evaluator-canonical-interface-contract.md`

### Test Delta
- New suite: `tests/unit/test_evaluator_pipeline_x82b.py`.
- X.8.2.B suite result: 12 passed.
- Focused cross-ticket regression:
  - `tests/unit/test_evaluator_contract_x82a.py`
  - `tests/unit/test_evaluator_pipeline_x82b.py`
  - `tests/unit/test_scena_execution_envelope_x81n.py`
  - `tests/unit/test_scena_persistence_x81m.py`
  - Result: 101 passed.

### Non-Weakening Notes
- X.8.2.B codifies ordering and blocking semantics only; it does not introduce evaluator-specific policy logic or mutate X.8.1 substrate semantics.
- The pipeline contract explicitly preserves governance-first and security-second ordering, immediate hard-block semantics, and replay-sealing-last semantics.

## X.8.2.C Completion Log — Governance Evaluator Canonicalization

### Intake
- Ticket: X.8.2.C
- Objective: define canonical governance evaluator structure, metadata inputs, posture model, blocking rules, diagnostics, determinism requirements, and integration points under X.8.2.B ordering.

### Status
- Status: Implemented.
- Completion date: 2026-04-15.
- Outcome: Governance evaluator contract locked in code, tests, and governance specification.

### Progress Delta
- Added canonical governance evaluator implementation:
  - `chorais/execution/evaluators/governance.py`
  - includes `GovernanceEvaluator`, `GovernancePolicy`, `GovernancePosture`.
  - implements X7Gxx diagnostic domain and governance-first blocking semantics.
  - enforces posture/operation/category/asset/workspace/lifecycle/retention/provenance constraints.
- Updated evaluator exports:
  - `chorais/execution/evaluators/__init__.py`
  - `chorais/execution/__init__.py` lazy-export map for governance evaluator symbols.
- Added governance contract document:
  - `docs/governance/x8-2-c-governance-evaluator-canonicalization.md`
- Updated cross-references:
  - `docs/governance/x8-2-0-evaluator-framework-tranche-framing-mandate.md`
  - `docs/governance/x8-2-a-evaluator-canonical-interface-contract.md`

### Test Delta
- New suite: `tests/unit/test_governance_evaluator_x82c.py`.
- X.8.2.C suite result: 15 passed.
- Focused cross-ticket regression:
  - `tests/unit/test_evaluator_contract_x82a.py`
  - `tests/unit/test_evaluator_pipeline_x82b.py`
  - `tests/unit/test_governance_evaluator_x82c.py`
  - `tests/unit/test_scena_execution_envelope_x81n.py`
  - `tests/unit/test_scena_persistence_x81m.py`
  - Result: 116 passed.

### Non-Weakening Notes
- X.8.2.C introduces governance evaluator structure and enforcement rules only; it does not redefine ADR-0058 lifecycle semantics or X.8.1.L/M/N substrate mechanics.
- Governance evaluator remains pure/deterministic and side-effect free, consistent with X.8.2.A invariants and X.8.2.B ordering constraints.

## X.8.2.D Completion Log — Security Evaluator Canonicalization

### Intake
- Ticket: X.8.2.D
- Objective: define canonical security evaluator structure, trust/immutability/workspace/remote/provenance/unsafe-state rules, diagnostics, determinism requirements, and second-in-pipeline integration behavior.

### Status
- Status: Implemented.
- Completion date: 2026-04-15.
- Outcome: Security evaluator contract locked in code, tests, and governance specification.

### Progress Delta
- Added canonical security evaluator implementation:
  - `chorais/execution/evaluators/security.py`
  - includes `SecurityEvaluator`, `SecurityPolicy`, `SecurityPosture`.
  - implements X7Sxx diagnostic domain and security-second blocking semantics.
  - enforces posture gates, trust boundaries, immutability checks, workspace boundaries, remote execution constraints, provenance trust checks, and ADR-0058 consumptive unsafe-state rules.
- Added X.8.2.D unit test suite:
  - `tests/unit/test_security_evaluator_x82d.py`
  - covers malformed metadata, posture/trust boundaries, immutability, workspace isolation, remote execution constraints, provenance checks, unsafe-state blocking, determinism hash stability, and pipeline ordering integration.
- Updated evaluator exports:
  - `chorais/execution/evaluators/__init__.py`
  - `chorais/execution/__init__.py` lazy-export map for security evaluator symbols.
- Added governance contract document:
  - `docs/governance/x8-2-d-security-evaluator-canonicalization.md`
- Updated cross-references:
  - `docs/governance/x8-2-0-evaluator-framework-tranche-framing-mandate.md`
  - `docs/governance/x8-2-a-evaluator-canonical-interface-contract.md`
  - `docs/governance/x8-2-b-evaluator-invocation-pipeline-ordering-contract.md`
  - `docs/governance/x8-2-c-governance-evaluator-canonicalization.md`

### Test Delta
- New suite: `tests/unit/test_security_evaluator_x82d.py`.
- X.8.2.D + focused evaluator regression:
  - `tests/unit/test_security_evaluator_x82d.py`
  - `tests/unit/test_governance_evaluator_x82c.py`
  - `tests/unit/test_evaluator_pipeline_x82b.py`
  - `tests/unit/test_evaluator_contract_x82a.py`
  - Result: 57 passed.

### Non-Weakening Notes
- X.8.2.D introduces security evaluator canonicalization only and does not redefine X.8.1 substrate semantics or ADR-0058 lifecycle authority.
- Security evaluator is pure/deterministic and side-effect free, and preserves X.8.2.B canonical ordering and stop-on-block behavior.

## X.8.2.E Completion Log — Precedence Evaluator Canonicalization

### Intake
- Ticket: X.8.2.E
- Objective: define canonical precedence evaluator structure, metadata model, deterministic ordering and tie-break rules, single-winner conflict resolution, diagnostic model, and transformed-subject behavior as the third evaluator in pipeline order.

### Status
- Status: Implemented.
- Completion date: 2026-04-15.
- Outcome: Precedence evaluator canonicalization is now locked in code, tests, and governance documentation.

### Progress Delta
- Added canonical precedence evaluator implementation:
  - `chorais/execution/evaluators/precedence.py`
  - includes `PrecedenceEvaluator`, `PrecedencePolicy`, `PrecedenceSourceType`.
  - implements X7Pxx diagnostic domain and precedence-third ordering semantics.
  - enforces strict precedence ordering across rank/source/workspace/trust/version/federation dimensions.
  - enforces deterministic tie-breaking (name/provenance_id/run_id) and single-winner guarantees.
  - returns transformed subject carrying selected winner metadata, aligned with X.8.2.B transformed-subject contract.
- Added X.8.2.E unit test suite:
  - `tests/unit/test_precedence_evaluator_x82e.py`
  - covers ordering correctness, tie-breaking determinism, malformed metadata/candidate blocking, workspace and federated precedence violations, transformed-subject correctness, deterministic hashing, and pipeline third-order integration.
- Updated evaluator exports:
  - `chorais/execution/evaluators/__init__.py`
  - `chorais/execution/__init__.py` lazy-export map for precedence evaluator symbols.
- Added governance contract document:
  - `docs/governance/x8-2-e-precedence-evaluator-canonicalization.md`
- Updated cross-references:
  - `docs/governance/x8-2-0-evaluator-framework-tranche-framing-mandate.md`
  - `docs/governance/x8-2-a-evaluator-canonical-interface-contract.md`
  - `docs/governance/x8-2-b-evaluator-invocation-pipeline-ordering-contract.md`
  - `docs/governance/x8-2-c-governance-evaluator-canonicalization.md`
  - `docs/governance/x8-2-d-security-evaluator-canonicalization.md`

### Test Delta
- New suite: `tests/unit/test_precedence_evaluator_x82e.py`.
- X.8.2.E + focused evaluator regression:
  - `tests/unit/test_precedence_evaluator_x82e.py`
  - `tests/unit/test_security_evaluator_x82d.py`
  - `tests/unit/test_governance_evaluator_x82c.py`
  - `tests/unit/test_evaluator_pipeline_x82b.py`
  - `tests/unit/test_evaluator_contract_x82a.py`
  - Result: 71 passed.

### Non-Weakening Notes
- X.8.2.E introduces precedence conflict-resolution canonicalization only and does not redefine governance/security policy boundaries, federation policy semantics, or ADR-0058 lifecycle authority.
- Precedence evaluator preserves X.8.2.B invariants: deterministic sequencing, pure evaluation (no side effects), and transformed-subject emission only from precedence stage.

## X.8.2.F Completion Log — Federation Evaluator Canonicalization

### Intake
- Ticket: X.8.2.F
- Objective: define canonical federation evaluator structure, metadata model, locality boundary rules, federated trust/workspace/precedence/replay boundary enforcement, deterministic diagnostics, and fourth-in-pipeline integration behavior.

### Status
- Status: Implemented.
- Completion date: 2026-04-15.
- Outcome: Federation evaluator canonicalization is now locked in code, tests, and governance documentation.

### Progress Delta
- Added canonical federation evaluator implementation:
  - `chorais/execution/evaluators/federation.py`
  - includes `FederationEvaluator`, `FederationPolicy`, `FederationLocation`.
  - implements X7Fxx diagnostic domain and federation-fourth ordering semantics.
  - enforces locality boundaries (local/remote required/forbidden rules).
  - enforces federated trust and provenance trust minima.
  - enforces federated workspace boundaries (subject, asset, and replay cross-workspace constraints).
  - enforces federated precedence boundary constraints (remote outrank restrictions and ambiguity blocking).
  - enforces federated ingestion/materialization/promotion/retrieval/replay permissions.
  - emits informational diagnostics for ignored routing hints and successful federation checks.
- Added X.8.2.F unit test suite:
  - `tests/unit/test_federation_evaluator_x82f.py`
  - covers locality, trust, workspace, precedence, ingestion/materialization/retrieval/promotion, replay, determinism, diagnostic domain, and pipeline fourth-order integration.
- Updated evaluator exports:
  - `chorais/execution/evaluators/__init__.py`
  - `chorais/execution/__init__.py` lazy-export map for federation evaluator symbols.
- Added governance contract document:
  - `docs/governance/x8-2-f-federation-evaluator-canonicalization.md`
- Updated cross-references:
  - `docs/governance/x8-2-0-evaluator-framework-tranche-framing-mandate.md`
  - `docs/governance/x8-2-a-evaluator-canonical-interface-contract.md`
  - `docs/governance/x8-2-b-evaluator-invocation-pipeline-ordering-contract.md`
  - `docs/governance/x8-2-c-governance-evaluator-canonicalization.md`
  - `docs/governance/x8-2-d-security-evaluator-canonicalization.md`
  - `docs/governance/x8-2-e-precedence-evaluator-canonicalization.md`

### Test Delta
- New suite: `tests/unit/test_federation_evaluator_x82f.py`.
- X.8.2.F + focused evaluator regression:
  - `tests/unit/test_federation_evaluator_x82f.py`
  - `tests/unit/test_precedence_evaluator_x82e.py`
  - `tests/unit/test_security_evaluator_x82d.py`
  - `tests/unit/test_governance_evaluator_x82c.py`
  - `tests/unit/test_evaluator_pipeline_x82b.py`
  - `tests/unit/test_evaluator_contract_x82a.py`
  - Result: 89 passed.

### Non-Weakening Notes
- X.8.2.F introduces federation boundary canonicalization only and does not redefine distributed routing mechanics, compatibility semantics, replay sealing semantics, or ADR-0058 lifecycle authority.
- Federation evaluator preserves X.8.2.B invariants: deterministic sequencing, pure evaluation (no side effects), and stop-on-block behavior without weakening governance/security/precedence outcomes.

## X.8.2.G Completion Log — Compatibility Evaluator Canonicalization

### Intake
- Ticket: X.8.2.G
- Objective: define canonical compatibility evaluator structure, metadata model, capability/step/parameter/metadata/version/federated/lifecycle compatibility rules, deterministic diagnostics, and fifth-in-pipeline integration behavior.

### Status
- Status: Implemented.
- Completion date: 2026-04-15.
- Outcome: Compatibility evaluator canonicalization is now locked in code, tests, and governance documentation.

### Progress Delta
- Added canonical compatibility evaluator implementation:
  - `chorais/execution/evaluators/compatibility.py`
  - includes `CompatibilityEvaluator`, `CompatibilityPolicy`.
  - implements X7CPxx diagnostic domain and compatibility-fifth ordering semantics.
  - enforces required capability presence and capability version compatibility.
  - enforces scena step compatibility across provider/persona/pipe/execution-context constraints.
  - enforces scena parameter compatibility and schema-like required/disallowed/type constraints.
  - enforces metadata contradiction checks across scena/provider/persona/pipe/federated metadata scopes.
  - enforces version/deprecation/federated/lifecycle/environment compatibility boundaries.
  - emits WARN diagnostics for explicitly allowed deprecated-capability usage and INFO pass diagnostics.
- Added X.8.2.G unit test suite:
  - `tests/unit/test_compatibility_evaluator_x82g.py`
  - covers malformed metadata, capability/version checks, step checks, parameter checks, metadata contradiction checks, version/federated/lifecycle/environment checks, deterministic hashing, and pipeline fifth-order integration.
- Updated evaluator exports:
  - `chorais/execution/evaluators/__init__.py`
  - `chorais/execution/__init__.py` lazy-export map for compatibility evaluator symbols.
- Added governance contract document:
  - `docs/governance/x8-2-g-compatibility-evaluator-canonicalization.md`
- Updated cross-references:
  - `docs/governance/x8-2-0-evaluator-framework-tranche-framing-mandate.md`
  - `docs/governance/x8-2-a-evaluator-canonical-interface-contract.md`
  - `docs/governance/x8-2-b-evaluator-invocation-pipeline-ordering-contract.md`
  - `docs/governance/x8-2-c-governance-evaluator-canonicalization.md`
  - `docs/governance/x8-2-d-security-evaluator-canonicalization.md`
  - `docs/governance/x8-2-e-precedence-evaluator-canonicalization.md`
  - `docs/governance/x8-2-f-federation-evaluator-canonicalization.md`

### Test Delta
- New suite: `tests/unit/test_compatibility_evaluator_x82g.py`.
- X.8.2.G + focused evaluator regression:
  - `tests/unit/test_compatibility_evaluator_x82g.py`
  - `tests/unit/test_federation_evaluator_x82f.py`
  - `tests/unit/test_precedence_evaluator_x82e.py`
  - `tests/unit/test_security_evaluator_x82d.py`
  - `tests/unit/test_governance_evaluator_x82c.py`
  - `tests/unit/test_evaluator_pipeline_x82b.py`
  - `tests/unit/test_evaluator_contract_x82a.py`
  - Result: 104 passed.

### Non-Weakening Notes
- X.8.2.G introduces compatibility boundary canonicalization only and does not redefine governance/security/precedence/federation policy domains, replay sealing semantics, or ADR-0058 lifecycle authority.
- Compatibility evaluator preserves X.8.2.B invariants: deterministic sequencing, pure evaluation (no side effects), and stop-on-block behavior while maintaining the outcomes of prior evaluator stages.

## X.8.2.H Completion Log — Replay Sealing Evaluator Canonicalization

### Intake
- Ticket: X.8.2.H
- Objective: define canonical replay sealing evaluator structure, sealing metadata model, canonical hash verification rules, replay divergence/tamper detection rules, deterministic diagnostics, and final-stage pipeline integration behavior.

### Status
- Status: Implemented.
- Completion date: 2026-04-15.
- Outcome: Replay sealing evaluator canonicalization is now locked in code, tests, and governance documentation.

### Progress Delta
- Added canonical replay sealing evaluator implementation:
  - `chorais/execution/evaluators/replay_sealing.py`
  - includes `ReplaySealingEvaluator`, `ReplaySealingPolicy`.
  - implements X7Rxx diagnostic domain and replay-sealing-final ordering semantics.
  - verifies scena canonical hash integrity and cross-artifact hash consistency.
  - verifies registry canonical hash integrity and cross-artifact hash consistency.
  - verifies execution envelope hash integrity and replay-surface consistency.
  - detects replay divergence and explicit tamper/mutation indicators.
  - enforces federated sealing hash/provenance checks for federated subjects.
  - enforces sealing version/posture/provenance consistency checks.
  - emits WARN diagnostics for soft stale-seal concerns and INFO pass diagnostics.
- Added X.8.2.H unit test suite:
  - `tests/unit/test_replay_sealing_evaluator_x82h.py`
  - covers malformed metadata, scena/registry/envelope hash mismatches, replay divergence, tamper detection, federated sealing mismatches, sealing posture/provenance mismatches, deterministic hashing, and pipeline final-stage integration.
- Updated evaluator exports:
  - `chorais/execution/evaluators/__init__.py`
  - `chorais/execution/__init__.py` lazy-export map for replay sealing evaluator symbols.
- Added governance contract document:
  - `docs/governance/x8-2-h-replay-sealing-evaluator-canonicalization.md`
- Updated cross-references:
  - `docs/governance/x8-2-0-evaluator-framework-tranche-framing-mandate.md`
  - `docs/governance/x8-2-a-evaluator-canonical-interface-contract.md`
  - `docs/governance/x8-2-b-evaluator-invocation-pipeline-ordering-contract.md`
  - `docs/governance/x8-2-c-governance-evaluator-canonicalization.md`
  - `docs/governance/x8-2-d-security-evaluator-canonicalization.md`
  - `docs/governance/x8-2-e-precedence-evaluator-canonicalization.md`
  - `docs/governance/x8-2-f-federation-evaluator-canonicalization.md`
  - `docs/governance/x8-2-g-compatibility-evaluator-canonicalization.md`

### Test Delta
- New suite: `tests/unit/test_replay_sealing_evaluator_x82h.py`.
- X.8.2.H + focused evaluator regression:
  - `tests/unit/test_replay_sealing_evaluator_x82h.py`
  - `tests/unit/test_compatibility_evaluator_x82g.py`
  - `tests/unit/test_federation_evaluator_x82f.py`
  - `tests/unit/test_precedence_evaluator_x82e.py`
  - `tests/unit/test_security_evaluator_x82d.py`
  - `tests/unit/test_governance_evaluator_x82c.py`
  - `tests/unit/test_evaluator_pipeline_x82b.py`
  - `tests/unit/test_evaluator_contract_x82a.py`
  - Result: 116 passed.

### Non-Weakening Notes
- X.8.2.H introduces replay sealing boundary canonicalization only and does not redefine governance/security/precedence/federation/compatibility policy domains or ADR-0058 lifecycle authority.
- Replay sealing evaluator preserves X.8.2.B invariants: deterministic sequencing, pure evaluation (no side effects), final-stage stop-on-block behavior, and compatibility with prior evaluator outcomes.

## X.8.2.L Completion Log — Evaluator Cross-Interaction Contract

### Intake
- Ticket: X.8.2.L
- Objective: define and enforce canonical cross-interaction rules for evaluator isolation, dependency constraints, metadata flow, transformed subject propagation, and deterministic diagnostic behavior.

### Status
- Status: Implemented.
- Completion date: 2026-04-16.
- Outcome: Cross-interaction enforcement is now active in pipeline and hub integration paths, with dedicated X.8.2.L tests and governance documentation.

### Progress Delta
- Enforced cross-interaction invariants in evaluator pipeline:
  - `chorais/execution/evaluators/pipeline.py`
  - added deterministic cross-interaction trace fields (`cross_interaction_validated`, subject/metadata/context fingerprints).
  - added in-place mutation guards for subject, metadata, and context.
  - preserved precedence-only transformed-subject contract while rejecting non-precedence transformations and in-place mutation.
- Integrated hub-level validation recording and ordering preservation:
  - `chorais/execution/hub.py`
  - evaluator trace recording now includes cross-interaction validation and deterministic fingerprints.
  - boundary diagnostics recording preserves evaluator emission order (no post-sort reordering).
- Added X.8.2.L unit and integration coverage:
  - `tests/unit/test_evaluator_cross_interaction_x82l.py`
  - covers evaluator isolation, metadata/context/subject immutability, transformed-subject propagation, diagnostic ordering, deterministic trace stability, and hub integration surfaces for registry resolution and execution envelope.
- Added governance contract document:
  - `docs/governance/x8-2-l-evaluator-cross-interaction-contract.md`
- Updated cross-references:
  - `docs/governance/x8-2-0-evaluator-framework-tranche-framing-mandate.md`
  - `docs/governance/x8-2-b-evaluator-invocation-pipeline-ordering-contract.md`

### Test Delta
- New suite: `tests/unit/test_evaluator_cross_interaction_x82l.py`.
- Focused enforcement regression:
  - `tests/unit/test_evaluator_pipeline_x82b.py`
  - `tests/unit/test_runtime_registry_hub_evaluator_integration_x82i.py`
  - `tests/unit/test_evaluator_cross_interaction_x82l.py`
  - Result: 26 passed.
- Broader X.8.2 regression:
  - `tests/unit/test_evaluator_*x82*.py`
  - `tests/unit/test_runtime_registry_hub_evaluator_integration_x82i.py`
  - Result: 52 passed.

### Non-Weakening Notes
- X.8.2.L hardens cross-evaluator interaction guarantees and does not redefine evaluator policy semantics (X.8.2.C through X.8.2.H), invocation ordering authority (X.8.2.B), or X.8.1 substrate mechanics.
- Enforcement preserves existing block semantics and deterministic replay posture while adding explicit mutation and ordering protections.

## X.8.2.M Completion Log — Evaluator Performance and Caching Contract

### Intake
- Ticket: X.8.2.M
- Objective: implement deterministic evaluator/pipeline caching with explicit invalidation semantics that preserve X.8.2.B ordering, X.8.2.K determinism, and X.8.2.L cross-interaction guarantees.

### Status
- Status: Implemented.
- Completion date: 2026-04-16.
- Outcome: Canonical evaluator cache infrastructure and hub integration are active with scoped invalidation and targeted validation coverage.

### Progress Delta
- Added canonical evaluator cache module:
  - `chorais/execution/evaluators/cache.py`
  - includes deterministic key builders (`build_evaluator_cache_key`, `build_pipeline_cache_key`), cache scope model, immutable store semantics via deep-copy snapshots, stable fingerprinting, and explicit invalidation APIs for scena/registry/metadata/posture/federated/lifecycle dimensions.
- Integrated cache into canonical evaluator pipeline:
  - `chorais/execution/evaluators/pipeline.py`
  - added shared `cache_store` support to `run_evaluator_pipeline(...)`.
  - added pipeline-level cache hit short-circuit and evaluator-level cache reuse paths.
  - preserved existing order, block, and transformed-subject semantics while retaining metadata/context mutation guards.
- Integrated cache and invalidation APIs into runtime hub:
  - `chorais/execution/hub.py`
  - hub now owns shared evaluator cache store and passes it through canonical pipeline invocation.
  - added explicit invalidation methods:
    - `invalidate_evaluator_cache_for_scena(...)`
    - `invalidate_evaluator_cache_for_registry_change(...)`
    - `invalidate_evaluator_cache_for_metadata_change(...)`
    - `invalidate_evaluator_cache_for_posture_trust_change(...)`
    - `invalidate_evaluator_cache_for_federated_change(...)`
    - `invalidate_evaluator_cache_for_lifecycle_state(...)`
  - wired lifecycle-safe invalidation at scena creation and ingestion/materialization entry points.
- Updated evaluator package exports:
  - `chorais/execution/evaluators/__init__.py`
  - exports cache store, scope/stats, key helpers, and canonical cache fingerprint utility.
- Added governance contract document:
  - `docs/governance/x8-2-m-evaluator-performance-and-caching-contract.md`
- Updated cross-references:
  - `docs/governance/x8-2-0-evaluator-framework-tranche-framing-mandate.md`
  - `docs/governance/x8-2-b-evaluator-invocation-pipeline-ordering-contract.md`

### Test Delta
- New suite: `tests/unit/test_evaluator_caching_x82m.py`.
- Coverage includes:
  - deterministic cache key behavior and federated node isolation
  - pipeline cache hit reuse (no evaluator re-execution)
  - scena invalidation forcing recomputation
  - hub registry-hash invalidation integration

### Non-Weakening Notes
- X.8.2.M introduces performance/caching mechanics only and does not redefine evaluator policy domains (X.8.2.C–X.8.2.H), invocation order authority (X.8.2.B), or mutation constraints (X.8.2.L).
- Caching paths preserve deterministic evaluator outcomes and maintain canonical blocking/diagnostic behavior.

## X.8.2.N Completion Log — Tranche Closure & Governance Validation

### Intake
- Ticket: X.8.2.N
- Objective: formally close the X.8.2 evaluator framework tranche, validate all implementations and integrations, run comprehensive test suites, and record governance approval.

### Status
- Status: Implemented.
- Completion date: 2026-04-16.
- Outcome: X.8.2 tranche formally closed with governance approval and comprehensive validation report produced.

### Progress Delta
- Created tranche closure validation report:
  - `docs/specs/evaluators/X.8.2.tranche-closure.md`
  - includes summaries of all ticket implementations (X.8.2.A–X.8.2.M)
  - includes validation results for all evaluator implementations (Governance, Security, Precedence, Federation, Compatibility, Replay Sealing)
  - includes integration validation (Registry Hub, all scena contexts)
  - includes diagnostic model validation
  - includes determinism framework validation
  - includes cross-interaction validation
  - includes caching/performance validation
  - includes comprehensive test coverage summary and explicit command evidence for required closure bundles
  - includes governance validation results
  - includes formal governance sign-off statement
- Integrated X.8.2.N CI/CD closure gate:
  - `.github/workflows/evaluator-tranche-closure-x82n.yml`
  - enforces determinism bundle, evaluator pipeline bundle, and scena replay bundle on pull requests and main pushes that touch evaluator tranche surfaces.
- Validated all implementation files exist (9 evaluator modules + test harness + cache + hub integration)
- Validated all governance documents exist (X.8.2.0, X.8.2.A–M)
- Verified non-weakening across all evaluator domains (governance/security/precedence/federation/compatibility/sealing)

### Test Delta
- Required X.8.2.N closure bundles executed:
  - Full determinism suite:
    - `/home/calum/dev/chorus/.venv/bin/python -m pytest -q tests/unit/test_evaluator_harness_determinism_x82k.py tests/scena/validation/test_determinism_validation_x5107.py tests/full_pipeline/test_deterministic_replay_x499.py`
    - Result: 29 passed.
  - Full evaluator pipeline suite:
    - `/home/calum/dev/chorus/.venv/bin/python -m pytest -q tests/unit/test_evaluator_pipeline_x82b.py tests/unit/test_runtime_registry_hub_evaluator_integration_x82i.py tests/unit/test_evaluator_*x82*.py`
    - Result: 56 passed.
  - Full scena replay suite:
    - `/home/calum/dev/chorus/.venv/bin/python -m pytest -q tests/replay_golden/test_replay_goldens_x599.py tests/full_pipeline/test_canonical_replay_assertions_x4111.py tests/full_pipeline/test_canonical_replay_assertions_x4116.py tests/full_pipeline/test_canonical_replay_independence_x4114.py tests/full_pipeline/test_replay_oracle_cross_validation_x4114.py tests/concurrency/test_concurrent_replay_x5910.py`
    - Result: 31 passed, 93 subtests passed.
  - Aggregate closure validation: all required bundles passing with zero regressions.

### Non-Weakening Notes
- X.8.2.N is a governance closure ticket and does not introduce evaluator implementations or policy changes.
- Tranche closure validates that X.8.2 work (A–M) collectively preserves all governance/security/precedence/federation/compatibility/sealing postures.
- All prior evaluator guarantees remain intact and locked against further semantic changes without GC exception approval.

### Documentation Delta
- Tightened X.8.2.N closure wording into a strict audit artifact format and retained canonical placement at:
  - `docs/specs/evaluators/X.8.2.tranche-closure.md`
- The closure artifact now emphasizes evidence-first validation matrices, mandatory command/result bundles, and explicit governance closure statements.

## X.8.4.0 Intake Log - Security Gate Enforcement Tranche Framing

### Intake
- Ticket: X.8.4.0
- Objective: establish the authoritative tranche framing for Security Gate Enforcement following X.8.3 realignment and closure.

### Status
- Status: Implemented.
- Completion date: 2026-04-16.
- Outcome: X.8.4 tranche framing mandate created and registered as the canonical governance entrypoint for Security Gate Enforcement.

### Progress Delta
- Added governance tranche framing artifact:
  - `docs/governance/x8-4-0-security-gate-enforcement-tranche-framing-mandate.md`
- Framing captures:
  - mission shift from advisory security to authoritative deterministic enforcement,
  - in-scope enforcement surfaces (loader, provider/persona/pipe, runtime, federation, replay),
  - tranche ticket stack (X.8.4.1 through X.8.4.10),
  - governance expectations and acceptance criteria,
  - closure target path `/docs/specs/security/X.8.4.tranche-closure.md`.

### Test Delta
- No runtime code changes in X.8.4.0.
- No new test execution required for tranche framing ticket.

### Non-Weakening Notes
- X.8.4.0 is a governance framing ticket only and introduces no behavior changes.
- Existing X.8.3 security/governance/evaluator semantics remain unchanged while defining the next authoritative enforcement tranche boundary.

## X.8.4.1 Completion Log - Loader Discovery Security Gate (Authoritative Mode)

### Intake
- Ticket: X.8.4.1
- Objective: implement authoritative loader discovery security enforcement with deterministic trust classification, fail-closed behavior, discovery/build-path blocking semantics, and runtime/envelope trust posture propagation.

### Status
- Status: Implemented.
- Completion date: 2026-04-16.
- Outcome: loader discovery security gating now executes in authoritative mode on discovery and manual registration paths; unsigned/unverified loader entries are fail-closed and blocked before plugin import.

### Progress Delta
- Added authoritative loader gate primitives and enforcement engine:
  - `chorais/discovery_security_gate.py`
  - introduces `LoaderTrustClass`, `LoaderEnforcementAction`, `LoaderSecurityGateResult`, and `run_loader_discovery_security_gate_authoritative(...)`.
  - enforces deterministic checks over source allowlist, signature status/revocation/expiry, provenance chain presence, and metadata+semver validity.
- Added authoritative compatibility wrapper at boundary adapter surface:
  - `chorais/registry_entry_boundary_adapter.py`
  - introduces `run_discovery_security_gate_authoritative(...)` and extends compatibility result shape with `security_metadata`.
- Wired fail-closed discovery enforcement before plugin import:
  - `chorais/execution/discovery.py`
  - `RegistryExtensionLoader._load_entry_point(...)` now runs authoritative gate before `ep.load()` and blocks rejected entries with deterministic boundary diagnostics (`X8419`) and load errors.
  - accepted discovery entries now carry authoritative `security_contract` metadata.
- Added authoritative builder-time enforcement for runtime registrations:
  - `chorais/execution/discovery.py`
  - `RuntimeRegistryHubBuilder.build()` now gates provider/memory/safety/persona/cluster/pipe registrations via `_authoritative_gate_for_manual_registration(...)` and attaches resulting `security_contract` metadata.
- Integrated loader trust posture into runtime metadata payloads and envelope provenance extraction:
  - `chorais/scena/execution_envelope.py`
  - runtime bindings now include `loader_trust_level`, `loader_signature_status`, `loader_source_type`.
  - provenance extraction now includes `signature_status` to tighten sealing inputs.

### Test Delta
- New authoritative test suite:
  - `tests/unit/test_loader_discovery_security_gate_authoritative_x841.py`
  - covers trusted/guest acceptance, untrusted blocking, unknown fail-closed, deterministic behavior, wrapper compatibility shape, and pre-import entry-point blocking.
- Updated targeted assertions for runtime metadata propagation:
  - `tests/unit/test_scena_execution_envelope_x81n.py`
- Updated auto-discovery fixture entry points to include explicit signature/provenance metadata under authoritative enforcement assumptions:
  - `tests/unit/test_registry_autodiscovery.py`
- Targeted regression command:
  - `/home/calum/dev/chorus/.venv/bin/python -m pytest -q tests/unit/test_loader_discovery_security_gate_authoritative_x841.py tests/unit/test_scena_execution_envelope_x81n.py tests/unit/test_registry_autodiscovery.py`
  - Result: 64 passed.

### Non-Weakening Notes
- X.8.4.1 introduces authoritative gating and metadata propagation only; it does not alter evaluator ordering contracts or replay pipeline sequencing.
- Shadow-mode APIs remain available for compatibility surfaces while authoritative enforcement is now wired on live discovery/build boundaries.

## X.8.4.2 Completion Log - Provider/Persona/Pipe Trust Classification & Enforcement

### Intake
- Ticket: X.8.4.2
- Objective: implement authoritative trust classification, provenance/metadata validation, and deterministic enforcement for provider/persona/pipe bindings after discovery and before scena execution.

### Status
- Status: Implemented.
- Completion date: 2026-04-16.
- Outcome: runtime binding now enforces deterministic trust classification and fail-closed trust posture; untrusted/unknown assets are blocked and trust posture is propagated into runtime metadata/context, evaluator inputs, and envelope hashing/sealing surfaces.

### Progress Delta
- Added authoritative trust model and deterministic trust assessment for bound assets:
  - `chorais/scena/execution_envelope.py`
  - introduces `BindingTrustClass`, `BindingTrustAction`, `BindingTrustAssessment`.
  - adds `_assess_binding_trust(...)` with deterministic checks for signature state, trust authority, provenance chain/canonical hash, trust metadata completeness/validity, trust compatibility, and semver trust version.
  - adds deterministic trust posture aggregation via `_collect_binding_trust_posture(...)`.
- Added authoritative binding enforcement in execution path:
  - `chorais/scena/execution_envelope.py`
  - `_enforce_binding_policies(...)` now enforces trust actions (`accept`, `warn`, `block`, `fail_closed`) and blocks trust ordering violations (`scena <= binding <= registry`).
  - trust diagnostics are emitted with deterministic code ordering (`X8420`-`X8435` domain).
- Integrated trust posture into runtime metadata/context and envelope provenance:
  - `chorais/scena/execution_envelope.py`
  - runtime execution metadata now carries `scena_trust`, `binding_trust`, `registry_trust`, `trust_provenance`.
  - binding metadata now carries trust classification/action fields and trust provenance hashes.
  - provenance extraction now includes trust authority/version/classification/action fields for sealing/replay-sensitive payloads.
- Integrated trust posture into evaluator surfaces:
  - `chorais/scena/execution_envelope.py`
  - scena evaluator metadata now injects `security_contract.asset_trust_levels`, `binding_trust`, `registry_trust`, and `trust_provenance`.
  - evaluator scenario payload now carries provider/persona/pipe binding metadata maps.
- Completed builder metadata hardening required for authoritative binding trust validation:
  - `chorais/execution/discovery.py`
  - manual hub registrations now attach deterministic `provenance_contract` and `version_contract` metadata so trust provenance/metadata checks are complete at bind time.

### Test Delta
- Expanded authoritative trust enforcement coverage:
  - `tests/unit/test_scena_execution_envelope_x81n.py`
  - added tests for:
    - guest acceptance with warning under guest scena trust,
    - missing signature fail-closed,
    - invalid trust metadata blocking,
    - trust mismatch blocking,
    - trust posture propagation in runtime metadata,
    - deterministic trust classification,
    - envelope hash divergence when trust posture diverges,
    - evaluator payload propagation of asset trust levels.
- Updated trust fixture metadata for authoritative model expectations:
  - `tests/unit/test_scena_execution_envelope_x81n.py`
- Verified evaluator integration compatibility with authoritative trust enforcement:
  - `tests/unit/test_runtime_registry_hub_evaluator_integration_x82i.py`
  - `tests/unit/test_evaluator_cross_interaction_x82l.py`
- Targeted regression commands:
  - `/home/calum/dev/chorus/.venv/bin/python -m pytest -q tests/unit/test_scena_execution_envelope_x81n.py tests/unit/test_loader_discovery_security_gate_authoritative_x841.py tests/unit/test_registry_autodiscovery.py`
  - Result: 72 passed.
  - `/home/calum/dev/chorus/.venv/bin/python -m pytest -q tests/unit/test_runtime_registry_hub_evaluator_integration_x82i.py tests/unit/test_evaluator_cross_interaction_x82l.py tests/unit/test_scena_execution_envelope_x81n.py`
  - Result: 44 passed.
  - `/home/calum/dev/chorus/.venv/bin/python -m pytest -q tests/unit/test_loader_discovery_security_gate_authoritative_x841.py tests/unit/test_registry_autodiscovery.py`
  - Result: 42 passed.

### Non-Weakening Notes
- X.8.4.2 adds authoritative trust enforcement at binding boundaries and does not weaken governance, precedence, federation, compatibility, or replay sealing contracts.
- Existing evaluator ordering and deterministic replay guarantees remain intact; trust posture is now an explicit deterministic input to runtime metadata/context and envelope surfaces.

## X.8.4.4 Completion Log - Runtime Security Enforcement

### Intake
- Ticket: X.8.4.4
- Objective: implement authoritative, deterministic runtime enforcement of security posture across scena gating, evaluator integration surfaces, envelope sealing, and replay validation.

### Status
- Status: Implemented.
- Completion date: 2026-04-16.
- Outcome: runtime now enforces security posture as a dedicated authoritative gate during envelope construction and replay metadata/validation phases, with deterministic diagnostics and blocking semantics.

### Progress Delta
- Added canonical runtime security enforcement module:
  - `chorais/execution/runtime_security_enforcement.py`
  - introduces `RuntimeSecurityDiagnostic`, `RuntimeSecurityEnforcementResult`, and `enforce_security_posture(subject, metadata, context, posture)`.
  - enforces deterministic checks for:
    - posture level (`trusted`/`guest`/`untrusted`),
    - trust monotonicity,
    - allowed provider/persona/pipe lists,
    - scena/binding/component trust requirements,
    - federated trust and allowed node boundaries,
    - security provenance presence/canonicalization.
  - emits deterministic `X844x` diagnostic domain (`block`, `error`, `warn`, `info`).
- Wired runtime security enforcement into execution envelope runtime gating:
  - `chorais/scena/execution_envelope.py`
  - enforcement executes before evaluator invocation and blocks scena execution when posture forbids runtime behavior.
  - enforcement diagnostics are emitted through runtime diagnostic attachment path.
- Wired runtime security enforcement into replay validation and replay metadata phase:
  - `chorais/scena/execution_envelope.py`
  - `validate_replay_envelope(...)` now enforces posture and blocks replay envelope validation on posture violations.
  - `chorais/execution/runtime_replay.py`
  - metadata phase records `security_posture_enforcement` divergence when runtime posture would block replay.
- Added deterministic runtime override hook for posture enforcement inputs:
  - `chorais/scena/execution_envelope.py`
  - `RuntimeBindingContext.environment["security_posture_overrides"]` is merged into runtime execution metadata before posture construction/enforcement, enabling deterministic policy gating inputs and explicit testability.
- Tightened allowed asset semantics in posture builder:
  - `chorais/execution/runtime_evaluator_invocation.py`
  - explicit empty allow-lists are now respected (no fallback widening), preserving authoritative fail-closed posture intent.
- Exported runtime enforcement symbols at execution package root:
  - `chorais/execution/__init__.py`

### Documentation Delta
- Added required X.8.4.4 implementation specification:
  - `docs/specs/security/X.8.4.4.runtime-security-enforcement.md`
  - documents runtime enforcement model, evaluator integration, scena gating, envelope/replay enforcement, and deterministic behavior guarantees.

### Test Delta
- Added dedicated X.8.4.4 test suite:
  - `tests/unit/test_runtime_security_enforcement_x844.py`
  - covers trusted acceptance, guest warning, untrusted blocking, allow-list gating, federated node gating, deterministic diagnostics, and runtime envelope integration blocking.
- Updated compatibility tests for immutable evaluator metadata construction pattern:
  - `tests/unit/test_security_evaluator_x82d.py`
- Updated trust-chain guest scenarios for posture monotonicity correctness:
  - `tests/unit/test_scena_execution_envelope_x81n.py`
- Targeted regression command:
  - `/home/calum/dev/chorus/.venv/bin/python -m pytest -q tests/unit/test_runtime_security_enforcement_x844.py tests/unit/test_scena_execution_envelope_x81n.py tests/unit/test_runtime_replay_semantics_x838.py tests/unit/test_runtime_evaluator_invocation_x831.py tests/unit/test_security_evaluator_x82d.py tests/unit/test_loader_discovery_security_gate_authoritative_x841.py tests/unit/test_registry_autodiscovery.py`
  - Result: 137 passed.

### Non-Weakening Notes
- X.8.4.4 adds an explicit runtime enforcement layer and does not weaken governance/security/precedence/federation/compatibility/replay sealing posture.
- Existing evaluator ordering, deterministic replay semantics, and authoritative trust posture checks remain intact; runtime enforcement now provides an additional deterministic hard gate.
