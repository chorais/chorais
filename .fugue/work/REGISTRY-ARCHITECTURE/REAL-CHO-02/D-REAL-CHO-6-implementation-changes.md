# D-REAL-CHO-6 — Implementation Changes (PC-2)

Commission: AUTHORITY-REAL-CHO-02-COMMISSION-01 · Programme: REGISTRY-ARCHITECTURE · Track B Chorais
Scope: PC-2 Identity Fail-Closed And De-Aliasing. Design rationale in D-REAL-CHO-5; compatibility in
D-REAL-CHO-7; validation in D-REAL-CHO-8.

Working-tree note: the uncommitted tree also carries the accepted PC-1 structural reconciliation (e.g. the
`chorais/execution/registry_entry_boundary_adapter.py` → top-level move). Files marked **[PC-1 carried]**
were changed by PC-1 before this commission and were not modified under PC-2 beyond what is stated. This
document inventories PC-2 changes.

---

## 1. Core identity seam (`chorais/core_identity.py`)

- Added `resolve_identity_version(name, version)` — fail-closed identity-version resolution (name-carried
  `@version` or explicit declaration; inconsistency and absence raise `RegistryIdentityVersionError`).
- `split_name_and_version`: silent `"1.0"` fallbacks removed (`return raw, "1.0"`, `version.strip() or "1.0"`);
  versionless or empty-part references raise `RegistryIdentityVersionError`.
- `canonical_entry_identity`: gained `version` kwarg; resolves via `resolve_identity_version` instead of
  requiring `@` in the name.
- `is_protected_core_entry`: gained `version` kwarg; versionless names (no `@`, no declared version — e.g.
  scena run_ids) classify as non-protected without raising (ambiguity A1 conservative reading).
- `protection_class_for_entry`: gained `version` kwarg, threaded to `is_protected_core_entry`.
- `build_identity_contract`: gained `version` kwarg; payload now includes the explicit `"version"` field;
  schema bumped `x13.core.identity.v1` → `x13.core.identity.v2` (identity contract transition, mandate 5).
- `validate_declared_identity_hash`: `version` threaded through.

## 2. Registry base and error types

- `chorais/registry_errors.py`: new typed error `RegistryIdentityVersionError` (estate convention: registry
  errors module, narrow scope).
- `chorais/registry/base_registry.py`: registration resolves the identity version from (a) name-carried
  `@version`, (b) explicit `identity_version` kwarg, (c) category-declared version (e.g. `ScenaConfig.version`
  hook); absence raises `RegistryIdentityVersionError`; name-carried vs declared inconsistency raises.
  Guards/lookups use the stored `entry.version` (exact match); no normalisation.
- `chorais/registry_entry_boundary_adapter.py` **[PC-1 carried, PC-2 strictness]**: boundary adapter uses
  strict `split_name_and_version`; no fabricated versions.

## 3. Category registries (declarations and exact-match)

Version declaration plumbing and removal of aliasing/normalisation at lookups:

- `chorais/cluster/registry.py`
- `chorais/governor/registry.py`
- `chorais/ingress/registry.py`
- `chorais/memory/registry.py` (+ `chorais/memory/governance_surface.py`, `chorais/memory/runtime.py`:
  descriptors project the declared/stored version, no fabricated version strings)
- `chorais/persona/registry.py`
- `chorais/pipes/registry.py` (register-time identity contract now version-explicit; hash recomputed)
- `chorais/pipes/chains/registry.py`
- `chorais/providers/registry.py`
- `chorais/safety/registry.py`
- `chorais/scena/registry.py`: `ScenaConfig` requires an explicit non-empty `version` (`ScenaMetadataError`
  via `__post_init__`); registration keys stay versionless run_ids (A1)
- `chorais/workspace/registry.py`: `register(..., identity_version=...)`; versionless workspace registrations
  fail closed

## 4. Execution / runtime

- `chorais/execution/discovery.py`:
  - `RegistryExtensionLoader._load_entry_point` requires non-empty `ep.version` (all categories); absent →
    `RegistryIdentityVersionError`, collected as a discovery load error (scan continues). Declared version
    recorded in new `_entry_point_versions` map (property `entry_point_versions`), threaded into
    `_provider_versions` / `_memory_versions` / `_safety_versions`, used in gate payloads and
    `construct_and_attach` payloads. Removed `getattr(ep, "version", "1.0.0") or "1.0.0"` silent fallbacks
    and the hardcoded `"version": "1.0.0"` construct-site default (S-sites; D13).
  - `with_workspace_entry(..., identity_version=...)` threading into `WorkspaceRegistry.register`.
  - Ensemble loader (`with_ensemble_ecosystem_loaders`): provider registrations and `provider_bundle:<id>`
    workspace entries pass the bundle's declared `ProviderMetadata.version`; `scena_template:<id>` /
    `scena_macro:<id>` pass the enclosing library's declared version (D14).
  - `with_workspace_assets`: every workspace-asset registration (personas/providers/pipes/scena_templates/
    assemblies) reads the manifest entry's declared `version`; absent → unversioned registration fails
    closed at the registry (D14).
  - `_ingest_pipe_manifest`: manifest item versions are explicit; workspace-category pipe registrations pass
    the declared version; absent versions fail through X7B93.
  - Hub build materialization (`build()`): pipe/provider/persona/cluster re-registrations pass
    `identity_version` derived from the workspace entry's stored version.
- `chorais/execution/hub.py`: identity contracts built with explicit versions (schema v2);
  `_enforce_protected_core_identity` unchanged in function; `_chain_identity_hash` payloads carry versions.
- `chorais/execution/governor/runtime.py`, `chorais/execution/governor/orchestration_runtime.py`,
  `chorais/execution/ingress/runtime.py`, `chorais/execution/ingress/routing_runtime.py`: version-explicit
  reference resolution; no alias expansion.
- `chorais/execution/replay_engine.py`, `chorais/execution/mock_engine.py`,
  `chorais/execution/golden_regeneration_runner.py`: declared-version plumbing.
- `chorais/runtime/context_builder.py`: `_shadow_validate_registry_boundaries` revised (S22 final reading):
  keys carrying `@` probed via strict `split_name_and_version`; versionless keys (scena invocation targets —
  DSL grammar cannot express versions; addressability excluded) are skipped, not hard-failed (A4).
- `chorais/runtime/assembly_executor.py`: versionless `using` refs raise loudly ("expected Name@Version"
  convention); no alias resolution.
- `chorais/scena/ingestion.py`: scena manifests must declare versions (ingestion diagnostics path).
- `chorais/scena/execution_envelope.py`: envelope renders the declared version string directly (D12).

## 5. CLI / apps / transports

- `chorais/cli/provider_transport.py`: declares `identity_version="1.0"` for the Ollama production transport
  registration.
- `chorais/providers/ollama_runtime_transport.py`: `register_ollama_production_provider` now requires
  `identity_version: str` (fail-closed; previously silent default).
- `chorais/cli/runtime_cli.py`, `chorais/cli/exec_scena.py`, `chorais/cli/cognition_commands.py`,
  `chorais/cli/cognition_integration.py`: version-explicit registrations/references (S19/S20 class changes;
  HITL CLI persona default now `Analyst@1.0` — declared, not defaulted).
- `chord/cli_helpers/persona_resolver.py`: resolver de-aliasing — exact `Name@Version` matching only (D9).
- `cognition/registry/resolve.py`: same de-aliasing discipline.

## 6. Sutarti (import-canonical app)

- `sutarti/engine/registry/hub.py`, `loader.py`, `registry_projection.py`, `resolver.py`, `sync_adapter.py`:
  S25–S29 — absent `registry_version` fails closed (`E-SUT-REG-VERSION` / `RegistryVerificationError` /
  candidate exclusion per site); phantom `"0.0.0"` sort fallbacks → `""`; projection of versionless entries
  routes through the existing `_projection_failure` path (strict raises, delegation records-and-excludes).

## 7. Ensemble loader (declared-version propagation, D14)

- `ensemble/scena_library/loader.py`: records each template/macro's enclosing library declared version
  (`_template_identity_versions` / `_macro_identity_versions`, accessors `template_identity_version` /
  `macro_identity_version`); templates/macros have no version of their own — library version is propagated
  (declared, schema-validated), not fabricated.

## 8. Scripts and specs

- `scripts/regenerate_core_hashes.py`: `sha256` write and internal validation aligned from `canonical_hash`
  (replay-facing) to `compute_identity_hash` — the function every enforcement surface (wrapper script,
  fastlane tamper-detection, spec-drift tests) actually enforces. Pre-existing latent inconsistency; the
  committed spec was always a `compute_identity_hash` artifact (D15).
- `spec/core/core-artefact-hashes-v1.json`: regenerated post-fix; **byte-identical to the committed HEAD
  spec** (identity payloads unchanged, `generated_at` preserved) — no net spec change.
- `docs/adr/README.md` **[PC-1 carried]**: index updates only.

---

## 9. Tests — modified (and why)

Mandate authorises updating tests that encode the removed silent-default/aliasing behaviour; unrelated tests
untouched.

### 9.1 Deleted

- `tests/unit/test_semver_registry_compatibility.py` — **deleted**: the entire file (17 tests) encoded the
  removed semver aliasing/compatibility-shim behaviour (cross-matching `1.0` ↔ `1.0.0`). Mandate item 3
  removes that behaviour; the file has no fail-closed successor behaviour to test. Replaced in intent by the
  new exactness suite (9.2).

### 9.2 Added

- `tests/unit/test_registry_version_exactness.py` — **new** (10 tests): fail-closed versioning and exact
  match semantics — versionless registration raises; name-carried vs declared inconsistency raises; exact
  version matching (no `1.0` ↔ `1.0.0` cross-match); identity contract schema v2 shape.

### 9.3 Production-behaviour fixture/convention updates

Common reason A — *registration must now declare a version*: tests calling
`register_backend/register/register_durable_backend/with_provider/with_memory/with_safety/create_scena/...`
without a version now fail closed; the declared version is added explicitly (`identity_version="1.0"` or
`"1.0.0"` per the file's convention).

- `tests/unit/test_provider_registry.py`, `test_provider_adapter_layer.py`,
  `test_provider_backend_interface_x461.py`, `test_provider_execution_runtime_x462.py`,
  `test_provider_registry_compat_shim.py`, `test_provider_registry.py` — reason A.
- `tests/unit/test_memory_runtime_hub_x434.py`, `test_memory_runtime_orchestration_x435.py` — reason A
  (memory backend registrations).
- `tests/unit/test_persona_cluster_registry_runtime.py`, `test_persona_executor.py` — reason A.
- `tests/unit/test_scena_registry_x81k.py`, `test_scena_ingestion_x81l.py`,
  `test_scena_execution_envelope_x81n.py` — reason A + scena manifests carry declared versions.
- `tests/unit/test_workspace_registry_x81j.py` — reason A (manifest pipe entries declare `"version": "1.0"`).
- `tests/unit/test_pipe_registry_x81g.py` — reason A; also removed false-positive `identity_version` kwargs
  on the chord `FilterRegistry` (non-registry receiver) and declared the builder's
  `_provider/_memory/_safety_versions` maps for the discovery-fixture path.
- `tests/unit/test_pipe_discovery_x81h.py`, `test_pipe_enforcement_x81i.py` — reason A + EP fixture versions.
- `tests/unit/test_registry_autodiscovery.py`, `test_registry_hub_x4registries.py`,
  `test_registry_entry_authoritative_storage_x81.py` — reason A.
- `tests/unit/test_runtime_context.py`, `test_runtime_diagnostics_x837.py`,
  `test_runtime_errors_diagnostics.py`, `test_runtime_execution_engine.py`, `test_runtime_caching_x836.py`,
  `test_runtime_orchestrator_integration_x839.py`, `test_runtime_provider_x42.py`,
  `test_runtime_replay_engine_x8133.py`, `test_runtime_replay_semantics_x838.py`,
  `test_runtime_security_enforcement_x844.py`, `test_runtime_safety_memory_hooks.py`,
  `test_runtime_golden_regeneration_runner_x8132.py`,
  `test_runtime_registry_hub_evaluator_integration_x82i.py` — reason A + reference declarations.
- `tests/unit/test_boundary_diagnostics_x81f.py` — reason A; false-positive kwargs removed (persona/cluster
  hook declares `1.0.0`; kwarg said `1.0` → inconsistency error).
- `tests/unit/test_ingress_backend_interface_x451.py`, `test_safety_backend_interface_x441.py` — reason A.
- `tests/unit/test_assembly_executor.py`, `test_cluster_executor.py`, `test_node_executor.py` — reason A +
  versionless `using` refs now declare versions.
- `tests/unit/test_mock_execution_engine.py`, `test_sync_execution_engine.py` — reason A.
- `tests/unit/test_security_replay_enforcement_x849.py` — reason A.
- `tests/unit/test_x13_core_impl_enforcement.py` — expectations updated to identity schema v2 (payload
  `version` field); spec-matching test unchanged in semantics.
- `tests/unit/test_alpha_demo_02_congregation_endpoint.py`, `test_alpha_demo_02_operator_live.py` — persona
  reference constant `PERSONA = "Analyst@1.0"` (declared form).
- `tests/unit/test_hitl_3_batch_m_s7_cli_mode_b_unit.py` — `_PersonasRegistryStub` accepts
  `identity_version`; CLI default expectation `Analyst@1.0` (D9).
- `tests/test_hitl_3_batch_i_execution_envelope.py`, `test_hitl_3_batch_i_runtime_hydration.py`,
  `test_hitl_3_batch_i_runtime_validation.py`, `test_hitl_3_batch_k_runtime_hydration.py`,
  `test_hitl_3_batch_m_provider_contract.py`, `test_hitl_3_batch_n_n2_governance_ingress.py` — reason A +
  declared-version expectations.
- `tests/test_hitl_3_batch_n_n1_production_transport.py` — `register_ollama_production_provider` callers
  pass `identity_version="1.0"`; mangled transform fragments repaired.
- `tests/test_safety_escalation_runtime_x443.py`, `test_safety_pipeline_runtime_x442.py` — reason A.
- `tests/memory/test_capability_runtime.py` — `_file_registry` and resolver fixtures declare
  `identity_version="1.0.0"` (was silent default); descriptor assertions unchanged.
- `tests/memory/test_governance_surface.py` — projection test registrations declare `identity_version="1.0.0"`
  (file convention; assertion expects `1.0.0`).
- `tests/memory/test_trust_audit_alignment.py` — reason A.
- `tests/fastlane/test_x13_3_pipes_fastlane.py`, `tests/fastlane/test_x13_core_fastlane.py` — schema-v2
  expectations; spec integrity test unchanged (uses `compute_identity_hash`, which the generator now aligns
  with).
- `tests/fastlane/test_x13_4_pipe_chains_fastlane.py` — false-positive `identity_version` kwarg removed from
  `PipeChainRegistry.register` (not a fail-closed surface; chain version declared in `chain_contract`).
- `tests/fastlane/x1011/_helpers.py` — `ScenaConfig` fixture declares `version="1.0.0"`.
- `tests/fastlane/x1011/test_fastlane_x13_memory_minimal.py`, `test_fastlane_x13_provider_minimal.py` —
  reason A.
- `tests/admission/suite/test_x9_loader_discovery_enforcement.py` — `_FakeEntryPoint` gained
  `version: str = "1.0.0"` so the dark-governance X9.E003 path is still exercised past the new fail-closed
  EP version check (ordering: version check precedes security gate).
- `tests/admission/test_x9_enforcement_stability_sweep.py` — same `_FakeEntryPoint` version field.
- `tests/admission/suite/_admission_suite_helpers.py`, `test_admission_conformance_report.py`,
  `test_admission_replay_trace.py` — reason A.
- `tests/mvp/hub/test_hub_snapshot_golden_x117.py` — `ScenaConfig` declares `version="1.0.0"`; the scena
  registration's `identity_version` aligned to `"1.0.0"` (consistency check).
- `tests/mvp/scena/test_scena_e2e_golden_x1111.py` — `ScenaConfig` fixture declares `version="1.0.0"`.
- `tests/mvp/ensemble/test_workspace_cli_integration_x10n3.py` — fixture `chorais.workspace.json` assets
  declare `"version": "1.0.0"` (workspace manifests now fail closed on absent versions).
- `tests/mvp/providers/test_provider_llm_golden_x1311.py`, `test_provider_llm_dark_x1311.py`,
  `test_provider_embeddings_golden_x1311.py`, `test_provider_embeddings_dark_x1311.py` — reason A.
- `tests/mvp/memory/test_memory_read_write_golden_x1322.py`, `test_memory_failure_modes_dark_x1322.py`,
  `test_memory_vector_search_golden_x1322.py` — reason A.
- `tests/integration/test_hitl_3_batch_m_s3_delegation_integration.py`,
  `test_hitl_3_batch_m_s6_renderer_query_integration.py` — reason A.
- `tests/golden/test_hitl_3_batch_m_s3_delegation_golden.py`,
  `test_hitl_3_batch_m_s4_determinism_identity_golden.py` — declared-version expectations.
- `tests/golden/x69_asset_generators.py` — `_FakeEntryPoint` gained `self.version = "1.0.0"` (required by
  fail-closed EP discovery).
- `tests/fixtures/canonical_scenarios.py` — all 15 canonical scena dicts declare `"version": "1.0.0"`.
- `tests/full_pipeline/fixtures/registry.py` — `ScenaConfig` declares `version="1.0.0"`.
- `tests/results/ECOS/ECOS-E/fc003b-validation-live-consumption.py` — test caller declares
  `identity_version`.

### 9.4 Golden regeneration (identity contract transition — authorised)

- `tests/golden/governance/test_x710_contract_wiring_golden.py`: `EXPECTED_SNAPSHOT` regenerated from
  `render_x710_contract_wiring_snapshot()`. The diff is exactly the removal of the alias-ghost keys
  `clusters:Review@1.0.0` and `personas:Analyst@1.0.0` (aliasing resolution produced duplicate ghost
  entries alongside the declared `@1.0` keys) — direct evidence of mandate item 3 (de-aliasing). No other
  golden was regenerated; golden counts are unchanged (307 passed).

### 9.5 Tripwire manifests

- `tests/fixtures/mvp/lockdown_manifest.json`: re-froze 29 file hashes and dropped 1 deleted locked path
  (`chorais/execution/registry_entry_boundary_adapter.py`, moved by PC-1). Every changed hash corresponds to
  a file legitimately modified under PC-1/PC-2 (verified: the 30 mismatched/missing paths are exactly the
  files in the PC-1 working-tree reconciliation plus the two PC-2 test files). No unrelated drift.

---

## 10. Explicitly NOT changed (scope discipline)

- Addressability, consultation, trust, discovery-model doctrine, federation, replication, family constructs —
  no doctrinal changes (discovery *loader mechanics* changed only for version fail-closure, D13).
- ADR-0151 canonical-id string rendering (`category:name@version`) unchanged.
- `chorais/runtime/replay_contract.py` (replay `canonical_hash`, `_parse_semver`) untouched — replay-facing
  hashing/semver parsing is a separate surface; the core-hash-spec generator alignment (D15) stops at the
  spec tooling.
- `chorais/chord/stdlib/loader.py::_build_entry` still fabricates `"version": "1.0.0"` (pre-existing silent
  default in the chord stdlib loader, outside the inventoried S-sites and with no failing test) — flagged for
  authority follow-up rather than silently changed (see D-REAL-CHO-5 §6 / D-REAL-CHO-7 §5).
