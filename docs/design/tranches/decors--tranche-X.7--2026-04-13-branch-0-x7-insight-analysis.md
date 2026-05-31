# Durable Extraction

Category: [Tranches](README.md)
Related: [ADRs](../../adr/README.md) | [Specifications](../../spec/README.md) | [Governance](../../governance/README.md)

Extracted from archive/fugue_docs/decors/tranche-X.7/2026-04-13-branch-0-x7-insight-analysis.md.

# X.7 Insight Analysis — Registry Implementation Reality Check

Date: 2026-04-13
Tranche: X.7
Scope Baseline: X.6.0 through X.6.9

---

## 1. Current State Mapping

### X.6.0 Canonical Registry Contract

Implementation status:
- Contract definitions exist and are complete in chorais/execution/canonical_registry_contract.py.
- Runtime loading and execution paths are not yet built on this contract as authoritative runtime objects.

Relevant modules/classes/functions/tests:
- chorais/execution/canonical_registry_contract.py
  - RegistryEntry
  - RegistryMetadata and pillar metadata dataclasses
  - CompatibilityPolicy
  - RegistrySecurity
  - RegistryProvenance
  - validate_invariants on RegistryEntry
- tests/unit/test_canonical_registry_contract.py

Current end-to-end behavior:
- Loader path for personas/clusters/expansions is implemented in chord/stdlib/loader.py using StdlibRegistry and ChordFileIR/PersonaIR/ClusterIR objects.
- Runtime path for scena bootstrap is implemented through chord/bootstrap/chord_to_scena.py and chord/bootstrap/run_chord.py, using EffectiveIRBuilder + RuntimeContext.
- Runtime context registries (provider/tool/memory) are built from scena metadata and stage invocations in chorais/runtime/context_builder.py, not from canonical registry contract objects.

Implicit/accidental behavior now formalized by X.6:
- Namespace and precedence behaviors in StandardLibrary are encoded as procedural loader rules, not canonical contract instances.
- Governance and compatibility semantics are merged in EffectiveIRBuilder governance envelope logic rather than a unified registry contract object.

---

### X.6.1 Provenance Contract

Implementation status:
- Canonical provenance contract exists in chorais/execution/registry_provenance_contract.py with deterministic canonicalization/hash helpers.
- Not wired into loader/discovery/runtime admission path.

Relevant modules/classes/functions/tests:
- chorais/execution/registry_provenance_contract.py
  - RegistryProvenance
  - merge_registry_provenance
  - validate_registry_provenance
- tests/unit/test_registry_provenance_contract_x61.py

Current end-to-end behavior:
- Loader path tracks source and overlays via path-based and registry-layer logic in chord/stdlib/loader.py.
- Provenance evidence is represented across governance diagnostics and metadata fields in EffectiveIRBuilder and runtime governance code, but not as X.6.1 RegistryProvenance objects attached to runtime registry entries.

Implicit/accidental behavior:
- Provenance semantics are partially embedded in multiple places (loader namespace/source, governance diagnostics, replay hash utilities) without one attached canonical provenance object per registry entry.

---

### X.6.2 Version Compatibility Policy

Implementation status:
- Canonical compatibility contract exists in chorais/execution/registry_version_compatibility_contract.py.
- Runtime provider/persona/memory selection paths do not yet call evaluate_version_compatibility_contract.

Relevant modules/classes/functions/tests:
- chorais/execution/registry_version_compatibility_contract.py
  - RegistryVersion
  - evaluate_version_compatibility_contract
  - validate_registry_version_contract
- tests/unit/test_registry_version_compatibility_contract_x62.py

Current end-to-end behavior:
- Version resolution is largely key/name based (for example Name@Version keys in loader and persona/cluster registries).
- Context builder validates provider presence in declared provider map, not contract-level version compatibility semantics.

Implicit/accidental behavior:
- Version matching relies on key conventions and static declarations, not canonical compatibility policy enforcement.

---

### X.6.3 Loader/Discovery Security Gate

Implementation status:
- Canonical security gate contract exists in chorais/execution/registry_security_gate_contract.py.
- Discovery/hub build path currently does not call run_loader_discovery_security_gate.

Relevant modules/classes/functions/tests:
- chorais/execution/registry_security_gate_contract.py
  - RegistrySecurityMetadata
  - run_loader_discovery_security_gate
- chorais/execution/discovery.py
  - RegistryExtensionLoader
  - RegistryCategoryLoader
  - RuntimeRegistryHubBuilder.discover/build
- tests/unit/test_registry_security_gate_contract_x63.py
- tests/unit/test_registry_loader_governance_and_plugin_security_semantics_x55c27.py

Current end-to-end behavior:
- Plugin/entry-point discovery currently focuses on loading and isolation of load errors.
- Security/governance style checks exist in parallel governance semantics tests (x55c27), but not integrated with X.6.3 contract object path.

Implicit/accidental behavior:
- Discovery safety posture is defined by loader error isolation and external governance validation surfaces, not a single mandatory security gate pipeline execution per registry artifact.

---

### X.6.4 Precedence and Overlay Consolidation

Implementation status:
- Canonical precedence contract exists in chorais/execution/registry_precedence_overlay_contract.py.
- Active precedence in implementation is primarily in loader layer order and merge logic.

Relevant modules/classes/functions/tests:
- chorais/execution/registry_precedence_overlay_contract.py
- chord/stdlib/loader.py
  - _REGISTRY_LAYER_ORDER
  - merge_registry_overlay / merged_registry_entries
  - load_all/load_plugins/load_workspace/load_scena_registry
- chord/ir/effective_builder.py
  - _merged_registry_entries
- tests/unit/test_registry_precedence_overlay_contract_x64.py
- tests/unit/test_expansion_regression_suite.py

Current end-to-end behavior:
- Precedence order currently applied procedurally via layer ordering and merge order in StdlibRegistry and scena overlay merge in EffectiveIRBuilder.
- No unified precedence evaluator instance from X.6.4 is used at runtime.

Implicit/accidental behavior:
- Precedence behavior is deterministic but distributed across loader and effective builder.
- Governance/security/provenance-aware precedence checks are not consistently coupled to each overlay decision.

---

### X.6.5 Governance Metadata Unification

Implementation status:
- Canonical governance metadata contract exists in chorais/execution/registry_governance_metadata_contract.py.
- EffectiveIRBuilder governance envelope merging is active and rich, but uses IR-native metadata maps rather than X.6.5 dataclasses.

Relevant modules/classes/functions/tests:
- chorais/execution/registry_governance_metadata_contract.py
- chord/ir/effective_builder.py
  - _resolve_governance_envelope and posture validation helpers
  - build_effective_persona / build_effective_cluster / build_chorus_effective_ir / build_scena_effective_ir
- tests/unit/test_registry_governance_metadata_contract_x65.py
- tests/runtime_validation/test_runtime_governance_golden_x587.py

Current end-to-end behavior:
- Governance semantics are actively enforced during effective IR build and runtime admissibility.
- The canonical X.6.5 model is currently parallel to these existing implementations.

Implicit/accidental behavior:
- Multiple governance data shapes coexist (IR maps, runtime governance envelopes, contract dataclasses).
- Unified metadata contract exists but is not yet the single runtime representation.

---

### X.6.6 Shim Boundary and Migration Contract

Implementation status:
- Canonical shim migration contract exists in chorais/execution/registry_shim_boundary_migration_contract.py.
- Legacy shim path remains active in chorais/execution/compat/provider_registry_shim.py.

Relevant modules/classes/functions/tests:
- chorais/execution/registry_shim_boundary_migration_contract.py
- chorais/execution/compat/provider_registry_shim.py
  - LegacyProviderRegistryShim
  - LegacyPersonaRegistryShim
  - LegacyClusterRegistryShim
  - coerce_runtime_registry_hub
- tests/unit/test_registry_shim_boundary_migration_contract_x66.py
- tests/unit/test_provider_registry_compat_shim.py

Current end-to-end behavior:
- Runtime accepts legacy registry shapes and coerces into RuntimeRegistryHub.
- Shim behavior is validated in isolation tests, but lifecycle/removal criteria are not yet used to gate runtime paths.

Implicit/accidental behavior:
- Shim fallback is transparent and broadly permissive, allowing legacy surfaces to remain in the critical path.

---

### X.6.7 Registry Contract Test Matrix

Implementation status:
- Canonical matrix model exists in chorais/execution/registry_contract_test_matrix.py.
- Matrix is not yet integrated as orchestrating test runtime over real code paths.

Relevant modules/classes/functions/tests:
- chorais/execution/registry_contract_test_matrix.py
- tests/unit/test_registry_contract_test_matrix_x67.py

Current end-to-end behavior:
- X.6.x contract tests are targeted per-module unit tests.
- Matrix currently defines obligations but does not drive collection/execution across loader/discovery/runtime/scena integration surfaces.

Implicit/accidental behavior:
- Coverage remains test-file segmented; matrix is informative but not yet enforcement-driving.

---

### X.6.8 Federation Readiness Spec

Implementation status:
- Canonical federation metadata/policy contract exists in chorais/execution/registry_federation_readiness_contract.py.
- Runtime and loader do not yet consume federation metadata for composition/arbitration.

Relevant modules/classes/functions/tests:
- chorais/execution/registry_federation_readiness_contract.py
- tests/unit/test_registry_federation_readiness_contract_x68.py

Current end-to-end behavior:
- Non-federated local behavior continues.
- Federation readiness remains contract-only (as intended for X.6), with no active multi-source sync/arbitration implementation.

Implicit/accidental behavior:
- Existing source layering (stdlib/plugins/workspace/scena) approximates local federation-like composition, but without explicit trust/conflict policy objects.

---

### X.6.9 Architecture/Governance Golden Tests

Implementation status:
- Canonical docs and deterministic golden tests exist.
- Drift gates exist for diagram/policy regeneration and selected schema/invariant presence checks.

Relevant modules/classes/functions/tests:
- docs/architecture/x6-canonical-registry-architecture-governance-diagrams.md
- docs/governance/x6-*.md and x8/x9 revalidation scaffolds
- tests/golden/x69_asset_generators.py
- tests/golden/architecture/test_x69_architecture_diagrams_golden.py
- tests/golden/governance/test_x69_governance_policies_golden.py
- tests/golden/governance/test_x69_registry_schema_and_invariants_golden.py
- tests/golden/governance/test_x69_x8_revalidation_presence_golden.py

Current end-to-end behavior:
- CI-facing drift checks are now deterministic for X.6.9 assets.
- Golden checks currently validate documentation/policy/schema anchors, but not full runtime contract wiring.

Implicit/accidental behavior:
- Architectural documentation is now test-governed; implementation still has contract integration gaps that can pass docs goldens if not additionally covered.

---

## 2. Gaps and Misalignments

### Cross-cutting gap
- X.6 contract modules are mostly consumed by their own unit tests and X.6.9 schema golden checks, not by primary loader/discovery/runtime execution paths.

### Contract-by-contract gaps

X.6.0:
- Missing: canonical RegistryEntry object creation in loader/discovery/runtime registry paths.
- Divergent: loader and runtime maintain category-specific payload maps and ad hoc metadata shapes.
- Contradiction risk: contract invariants are not universally enforced before runtime usage.

X.6.1:
- Missing: provenance attachment and merge via RegistryProvenance in loader/discovery and overlay application.
- Divergent: provenance-like behavior distributed across diagnostics/logging/hash utilities.
- Bypass: shim and compatibility paths can execute without canonical provenance object lifecycle.

X.6.2:
- Missing: contract-level compatibility evaluator in runtime selection paths.
- Divergent: version behavior key-based and implicit in naming.
- Contradiction risk: deprecation/removal stages from X.6.2 are not global gate checks.

X.6.3:
- Missing: run_loader_discovery_security_gate invocation in discovery build pipeline.
- Divergent: plugin governance checks exist in separate semantics modules/tests.
- Bypass: discovery can load entry points without passing contract-stage verification chain.

X.6.4:
- Missing: registry precedence evaluator usage as contract object.
- Divergent: precedence implemented as ordered merge routines in StdlibRegistry and scena overlay merge.
- Contradiction risk: governance/security/compatibility-aware precedence flags not centrally enforced.

X.6.5:
- Missing: canonical RegistryGovernanceMetadata object as shared runtime representation.
- Divergent: effective builder uses IR-centric maps and governance envelopes.
- Contradiction risk: shape drift between X.6.5 contract and runtime-governance structures.

X.6.6:
- Missing: lifecycle stage enforcement for shim retirement in runtime paths.
- Divergent: shim contract says temporary; compatibility shim remains active entry path.
- Bypass: coerce_runtime_registry_hub allows broad legacy coercion without contract lifecycle gating.

X.6.7:
- Missing: matrix-driven orchestration over implementation surfaces.
- Divergent: test matrix is declarative; test execution remains file-by-file.
- Contradiction risk: matrix categories can drift from practical enforcement coverage.

X.6.8:
- Missing: trust/conflict precedence policy application in source composition.
- Divergent: local layering in loader is non-federated procedural merge.
- Bypass: no contract-level federation arbitration path currently exercised.

X.6.9:
- Missing: deeper drift coupling from docs/policies to runtime contract adoption milestones.
- Divergent: docs can remain in sync with generators while runtime integration lag persists.
- Contradiction risk: passing goldens may be mistaken for full contract conformance.

---

## 3. Technical Risks and Constraints

Performance constraints:
- EffectiveIRBuilder governance and metadata merge path is already complex and recursive; injecting additional contract object conversions at hot points may increase build latency.
- Loader scans recursively and performs parse/validate work on each file; adding extra contract-stage validation should preserve deterministic ordering and avoid repeated expensive conversions.

Coupling and entanglement:
- chord/ir/effective_builder.py contains substantial governance, metadata, and resolution logic; refactoring this to externalized canonical contract validators has high coupling risk.
- chord/stdlib/loader.py encapsulates precedence/order/protection semantics procedurally; replacing this with contract evaluators touches many helper paths and regression assumptions.
- chorais/runtime/orchestration_legacy_surface.py remains a very large legacy surface with registry-related behavior references and migration pressure.

Fragile tests or missing coverage:
- Contract module tests are strong in isolation but integration coverage from loader/discovery through runtime execution against canonical contract types is still limited.
- Discovery and shim integration behavior has targeted tests, but end-to-end conformance tests spanning X.6.1 through X.6.6 in one runtime flow are sparse.

Likely breakpoints when introducing X.6 models:
- RuntimeContext currently stores plain Mapping metadata from scena; replacing with strict contract objects could break bootstrap and existing tests expecting dict-like structures.
- PersonaExecutor provider/model resolution expects flexible field maps and context overrides; stricter compatibility/security/provenance gates may reject currently accepted payloads.
- StandardLibrary overlays and namespace/shadowing behavior rely on existing key conventions; introducing strict RegistryEntry schemas could expose latent malformed content.

Shim removal risks:
- coerce_runtime_registry_hub currently normalizes legacy registries broadly; reducing this surface can break legacy caller assumptions.
- Legacy provider/persona/cluster payload access patterns may still be depended upon by runtime paths not yet migrated to canonical registry entry structures.

---

## 4. End-to-End Path Narratives

### A. Provider/Tool registry entry narrative (current)

Scenario:
- A scena contains provider declarations in metadata and tool invocations in stage configs.

Step-by-step current flow:
1. Source to Scena:
- chord/bootstrap/chord_to_scena.py parses source and builds File IR.
- EffectiveIRBuilder builds ScenaEffectiveIR using a minimal _BootstrapRegistry that only resolves choruses; merged_registry_entries returns empty.

2. Runtime context extraction:
- chorais/runtime/context_builder.py build_runtime_context reads scena metadata.
- provider_registry is taken from scena_metadata.providers mapping.
- tool_registry is auto-built by scanning stage invocations where kind == tool.

3. Provider execution path:
- During persona execution, chorais/runtime/persona_executor.py resolves provider/model from context overrides, expansion config, or persona fields.
- It then calls registry_hub.get_provider(provider_name) and invoke_provider_backend.

4. Governance/security/compatibility/provenance behavior:
- Provider existence check at context build is map-membership based.
- No mandatory invocation of X.6.2 compatibility evaluator or X.6.3 security gate in this path.
- Provenance contract object (X.6.1) is not attached/propagated as canonical RegistryProvenance during lookup/invoke.

5. EffectiveIR/scena consumption:
- Scena effective IR carries providers as copied map values; there is no canonical RegistryEntry wrapping provider declarations.

Key implication:
- This path is deterministic and functional, but contract enforcement is mostly implicit and distributed rather than routed through X.6 canonical contract evaluators.

---

### B. Persona registry entry narrative (current)

Scenario:
- Persona entries are loaded from standard_library/personas and can be consumed in effective IR and runtime.

Step-by-step current flow:
1. Loader discovery and parse:
- chord/stdlib/loader.py StandardLibrary.load_all discovers persona chord files and calls _load_persona_file.
- _load_persona_file parses AST, builds file IR, validates category constraints, and registers PersonaIR in StdlibRegistry using namespace-qualified Name@Version keys.

2. Overlay/precedence interactions:
- Plugins/workspace/scena overlays are loaded through dedicated methods with ordering and protection checks.
- EffectiveIRBuilder._merged_registry_entries merges overlay scalar entries with scena registry entries.

3. Governance metadata behavior:
- EffectiveIRBuilder.build_effective_persona merges cognition/config + overrides and resolves governance envelope via posture/profile rules.
- Identity/governance/behavioral/lifecycle/forensics/ethics/compatibility metadata is emitted into PersonaEffectiveIR.

4. Runtime consumption:
- PersonaExecutor consumes PersonaIR/PersonaEffectiveIR fields directly for provider/model/memory behavior.
- PersonaRegistry exists in hub paths (chorais/persona/registry.py), but bootstrap path can execute without a populated hub persona registry.

5. Provenance/version/security current behavior:
- Persona loader checks structure and governance admissibility hooks, but does not instantiate X.6.1/X.6.2/X.6.3 contract dataclasses per entry.

Key implication:
- Persona pipeline has strong practical governance logic, but canonical contract models are not yet the runtime source of truth.

---

### C. Memory registry entry narrative (current)

Scenario:
- Memory backend declared and used during persona execution.

Step-by-step current flow:
1. Declaration and context:
- build_runtime_context reads scena metadata memory_scopes into memory_registry.
- If not declared, memory scopes are auto-discovered from stage invocations kind == memory.

2. Runtime backend resolution:
- PersonaExecutor memory_retrieve/memory_writeback call chorais/memory/runtime.py helpers.
- _resolve_memory_backend obtains backend name from context.memory_context.memory_backend and resolves via context.registry_hub.get_memory_backend.
- MemoryRuntime (chorais/memory/memory_runtime.py) similarly resolves backends through RuntimeRegistryHub.

3. Precedence and metadata behavior:
- Memory behavior uses persona fields + expansion metadata + defaults merge logic for enabled/writeback/mode/max_entries.
- Writes/reads can call backend methods; persistent mode is intentionally partial/stubbed in helper path.

4. Provenance/version/security/governance behavior:
- Memory operations are mediated by runtime rules and safety/governance context, but not through explicit X.6.1/X.6.2/X.6.3 contract objects for each memory registry entry.

5. EffectiveIR/scena consumption:
- ScenaEffectiveIR includes memory config values as copied map structures; canonical registry entry wrapping is not in the direct flow.

Key implication:
- Memory runtime wiring to hub is strong, but canonical metadata/provenance/security compatibility contract attachment remains an integration target for X.7.

---

## 5. Refactor and Implementation Opportunities

### X.6.0 opportunity
- Introduce an adapter layer that converts existing loader/discovery/runtime registry payloads into canonical RegistryEntry objects at boundary points.
- Start with non-breaking shadow objects plus validation warnings before hard enforcement.

### X.6.1 opportunity
- Attach RegistryProvenance to loader-produced and discovery-produced entries at ingestion time.
- Use merge_registry_provenance at overlay merge points in loader/effective-builder overlay fusion.

### X.6.2 opportunity
- Insert evaluate_version_compatibility_contract into provider/persona/memory resolution checks before execution.
- Add compatibility override wiring to existing governance override channels.

### X.6.3 opportunity
- Wrap RegistryExtensionLoader discoveries with run_loader_discovery_security_gate contract flow.
- Convert current discovery error list into categorized gate outcomes (signature/tamper/trust/provenance/version/governance/precedence/shim stages).

### X.6.4 opportunity
- Externalize precedence decision logic from loader merge procedures into a contract evaluator utility while preserving deterministic order.
- Keep existing merge behavior as baseline and compare evaluator result in shadow mode first.

### X.6.5 opportunity
- Add a translation layer from EffectiveIR governance envelope maps to RegistryGovernanceMetadata contract objects.
- Validate contract invariants in EffectiveIR build output as post-build gate.

### X.6.6 opportunity
- Route coerce_runtime_registry_hub through a shim lifecycle gate that checks allowed stages and emits deprecation diagnostics.
- Begin staged migration by collecting runtime usage telemetry for shim surfaces.

### X.6.7 opportunity
- Build a small matrix runner that maps contract IDs to integration test suites and reports matrix conformance hash.
- Use existing targeted tests as initial matrix bindings.

### X.6.8 opportunity
- Introduce federation metadata attachment for existing source layers (stdlib/plugins/workspace/scena) without remote mechanics.
- Apply conflict policy object selection to current overlay conflict points.

### X.6.9 opportunity
- Extend golden checks to include generated conformance summary from integration matrix runs, not only docs/policy text drift.

---

## 6. Ticket Seeds for X.7

### Seed 1: X.7.1 Canonical RegistryEntry Boundary Adapter
Description:
Create a boundary adapter that constructs RegistryEntry objects from existing loader/discovery/runtime payloads, preserving current behavior while enabling contract-level validation warnings. Start with provider/persona/memory categories and emit deterministic diagnostics for non-conforming payloads.
Modules/files to touch:
- chorais/execution/canonical_registry_contract.py
- chord/stdlib/loader.py
- chorais/execution/discovery.py
- chorais/execution/hub.py
- new integration adapter module under chorais/execution/
Risks/unknowns:
- Key-shape mismatches between IR payloads and canonical fields.
Dependencies:
- none (foundational)

### Seed 2: X.7.2 Provenance Attachment and Merge Integration
Description:
Integrate RegistryProvenance creation during loader/discovery ingestion and use contract merge semantics at overlay application points. Add deterministic provenance propagation into effective registry overlays consumed by scena effective build.
Modules/files to touch:
- chorais/execution/registry_provenance_contract.py
- chord/stdlib/loader.py
- chord/ir/effective_builder.py
Risks/unknowns:
- Existing overlay merge assumptions may conflict with strict source override rules.
Dependencies:
- Seed 1

### Seed 3: X.7.3 Compatibility Gate in Runtime Resolution
Description:
Apply version compatibility contract evaluation to provider/persona/memory resolution before execution. Wire compatibility rejections and override paths into existing runtime/governance error surfaces.
Modules/files to touch:
- chorais/execution/registry_version_compatibility_contract.py
- chorais/runtime/persona_executor.py
- chorais/runtime/context_builder.py
- chorais/persona/registry.py
- chorais/providers/registry.py
Risks/unknowns:
- Existing scenas may rely on implicit/default model/version behavior.
Dependencies:
- Seed 1

### Seed 4: X.7.4 Discovery Security Gate Integration
Description:
Embed X.6.3 security gate execution into entry-point discovery and category loader flows. Convert discovery diagnostics into stage-aware security gate outcomes and fail-closed modes controlled by governance configuration.
Modules/files to touch:
- chorais/execution/discovery.py
- chorais/execution/registry_security_gate_contract.py
- chorais/runtime/admissibility.py
Risks/unknowns:
- Entry-point ecosystem may include unsigned adapters requiring migration exceptions.
Dependencies:
- Seed 1, Seed 2, Seed 3

### Seed 5: X.7.5 Precedence Evaluator Extraction and Shadow Validation
Description:
Refactor loader precedence logic into reusable evaluator contract wrappers while keeping current behavior as source-of-truth initially. Run evaluator in shadow mode and report drift between procedural and contract outcomes.
Modules/files to touch:
- chord/stdlib/loader.py
- chorais/execution/registry_precedence_overlay_contract.py
- chord/ir/effective_builder.py
Risks/unknowns:
- Procedural edge cases in expansion layering and namespace protection may not map directly.
Dependencies:
- Seed 1, Seed 2

### Seed 6: X.7.6 Governance Metadata Contract Bridge
Description:
Bridge EffectiveIR governance envelopes into RegistryGovernanceMetadata contract objects and validate invariants post-build. Add deterministic error surfaces when envelope-to-contract projection is invalid.
Modules/files to touch:
- chord/ir/effective_builder.py
- chorais/execution/registry_governance_metadata_contract.py
- chorais/runtime/admissibility.py
Risks/unknowns:
- Divergent metadata field naming and optionality between IR and contract model.
Dependencies:
- Seed 1

### Seed 7: X.7.7 Shim Lifecycle Enforcement Phase 1
Description:
Introduce shim lifecycle checks for coerce_runtime_registry_hub and legacy shim entry points. Keep compatibility path operational but emit structured lifecycle and removal-criteria diagnostics with stage gating hooks.
Modules/files to touch:
- chorais/execution/compat/provider_registry_shim.py
- chorais/execution/registry_shim_boundary_migration_contract.py
- chorais/execution/hub.py
Risks/unknowns:
- Unknown external call sites still depending on broad coercion semantics.
Dependencies:
- Seed 1, Seed 4

### Seed 8: X.7.8 Registry Contract Matrix Runner
Description:
Implement a lightweight matrix runner that maps X.6 contract IDs to integration test groups and emits a deterministic matrix conformance result/hash, bridging X.6.7 model to actual test execution.
Modules/files to touch:
- chorais/execution/registry_contract_test_matrix.py
- tests/runtime_validation/
- tests/golden/governance/
Risks/unknowns:
- Mapping granularity and stable hash boundaries must be defined.
Dependencies:
- Seed 1 through Seed 7 (can start partial)

### Seed 9: X.7.9 Federation Metadata Injection for Local Sources
Description:
Attach X.6.8 federation metadata to existing local source layers (stdlib/plugins/workspace/scena) and enforce baseline trust/precedence policy checks in composition code paths without remote sync.
Modules/files to touch:
- chorais/execution/registry_federation_readiness_contract.py
- chord/stdlib/loader.py
- chord/ir/effective_builder.py
Risks/unknowns:
- Potential policy conflicts with existing local precedence assumptions.
Dependencies:
- Seed 1, Seed 5

### Seed 10: X.7.10 X.6.9 Golden Conformance Expansion
Description:
Expand X.6.9 golden suite to validate contract-wiring conformance summaries in addition to docs/policies, preparing direct X.8 end-of-tranche re-validation execution.
Modules/files to touch:
- tests/golden/x69_asset_generators.py
- tests/golden/governance/
- docs/governance/x8-conformance-report-x69-baseline.md
Risks/unknowns:
- Needs stable conformance schema and deterministic output rules.
Dependencies:
- Seed 8

---

## Summary Reality Check

The repository now has a strong X.6 contract layer and deterministic documentation/golden governance anchors, but primary runtime paths still execute through pre-existing loader/effective-runtime structures with only partial contract integration. X.7 should focus on boundary adapters and incremental shadow-validation gates first, then move to enforceable contract wiring in discovery, precedence, governance metadata, and shim lifecycle paths.

---

## X.7.5 Session Delta — Precedence Evaluator Extraction and Shadow Validation

Status:
- Complete in shadow mode.
- Procedural behavior remains authoritative.
- Canonical X.6.4 precedence comparison now runs at key merge boundaries.

Implemented modules and integration points:
- New adapter module: chorais/precedence_shadow_adapter.py
- Compatibility path module retained: chorais/execution/precedence_shadow_adapter.py
- Loader integration:
  - chord/stdlib/loader.py
  - merge_registry_overlay
  - replace_registry_overlay
  - merged_registry_entries
- Effective IR integration:
  - chord/ir/effective_builder.py
  - _merged_registry_entries (scena registry overlay merge)
- Discovery/runtime hub integration:
  - chorais/execution/discovery.py
  - RuntimeRegistryHubBuilder.discover merge decisions
  - chorais/execution/hub.py runtime hub construction diagnostics
- Shim integration:
  - chorais/execution/compat/provider_registry_shim.py
  - coerce_runtime_registry_hub shadow precedence evaluation

Precedence metadata attachment decisions:
- Attached precedence_contract metadata at boundary construction points using fields:
  - layer
  - source_type
  - overlay_depth
  - override_flags
  - precedence_policy
  - federation_precedence
- Metadata is attached in loader and effective builder boundary contexts and stored in precedence_metadata registries for downstream diagnostics.

Shadow drift diagnostics implemented:
- X7501 mismatched winners
- X7502 mismatched losers
- X7503 mismatched merge order
- X7505 shim-originated precedence anomalies
- X7506 provenance/precedence consistency gaps
- X7507 security/precedence inconsistencies
- X7508 compatibility/precedence inconsistencies
- Deterministic sort key:
  - category
  - entry_name
  - precedence_layer
  - code

Observed procedural vs canonical drift (expected in X.7 shadow mode):
- Loader layering (procedural stdlib -> plugins -> workspace -> scena) can select scena as winner where canonical X.6.4 ordering prefers workspace.
- Drift is surfaced as structured warnings without changing merge outputs.

Tests added for X.7.5:
- tests/unit/test_precedence_shadow_adapter_x75.py
- tests/unit/test_precedence_shadow_integration_x75.py
- tests/unit/test_precedence_shadow_golden_x75.py

Validation results:
- X.7.5 suite: 21 passed
- X.7.1 through X.7.5 targeted suite: 121 passed

Blockers and notes for X.7.6 to X.7.10:
- No hard implementation blockers for X.7.6.
- A pre-existing package import-cycle risk exists when importing through chorais.execution package initialization; X.7.5 avoids this by using a top-level adapter path.
- X.8 enforcement will require deciding whether procedural loader order is contract-compliant or must be migrated to canonical layer ranking.

### X.7.5 Addendum Delta — Import-Cycle Safety Requirement

Requirement outcome:
- Enforced direct submodule import path:
  - from chorais.execution.precedence_shadow_adapter import evaluate_precedence_shadow
- Removed alternate top-level adapter import path to avoid divergence.

Previously observed cycle chain:
- chorais.execution.precedence_shadow_adapter
- chorais.execution.registry_precedence_overlay_contract
- chorais.runtime.replay_contract
- chorais.runtime.__init__
- chorais.runtime.execution_engine
- chorais.execution.compat
- chorais.execution.compat.provider_registry_shim
- chorais.execution.hub
- chorais.execution.precedence_shadow_adapter (re-entry)

Refactors applied to break the cycle:
- Replaced eager import behavior in chorais/execution/__init__.py with lazy __getattr__ export resolution.
- Removed runtime package dependency from chorais/execution/registry_precedence_overlay_contract.py by inlining canonical JSON/hash helpers.
- Confirmed adapter remains a leaf relative to loader/discovery/effective-builder/hub.

Final adapter dependency graph:
- chorais.execution.precedence_shadow_adapter
  -> chorais.execution.registry_precedence_overlay_contract
  -> stdlib only (dataclasses/datetime/enum/json/hashlib/typing)

Import safety confirmations:
- All X.7.5 integrations now import directly from chorais.execution.precedence_shadow_adapter.
- Isolation test added and passing: test_adapter_importable_in_isolation_via_execution_submodule.
- No imports from:
  - chorais.execution.discovery
  - chorais.execution.hub
  - chord.ir.effective_builder
  - chord.stdlib.loader

Validation:
- X.7.5 suite: 22 passed
- X.7.1 through X.7.5 targeted suite: 122 passed

---

## X.7.6 Session Delta — Governance Metadata Contract Bridge

Status:
- Complete in shadow mode.
- IR-native governance envelope remains runtime source-of-truth.
- Canonical X.6.5 governance metadata now projected and validated across major boundaries.

New module:
- chorais/execution/governance_metadata_bridge.py
  - project_governance_metadata(ir_governance_map, context)
  - validate_governance_metadata_shadow(entry)
  - attach_governance_metadata(entry, metadata)
  - record_governance_diagnostics(target, diagnostics)

Import-cycle safety refactor required for bridge viability:
- Removed runtime replay dependency from chorais/execution/registry_governance_metadata_contract.py
- Added local canonical serialization/hash helpers in the contract module
- Result: governance bridge can import X.6.5 contract without triggering runtime/execution cycle chains

Governance projection decisions:
- Identity/governance/behavioral/lifecycle/ethics/forensics/compatibility fields are projected from IR maps/envelopes into canonical pillars.
- Bridge context supplies source_type/layer/overlay_depth/precedence_layer into metadata extensions.
- Risk/impact/trust defaults are conservative MEDIUM/MEDIUM/INTERNAL unless explicit context override provided.

Integration points wired:
- Effective IR:
  - chord/ir/effective_builder.py
  - build_effective_persona
  - build_effective_cluster
  - build_chorus_effective_ir
  - build_scena_effective_ir
  - _capture_boundary_diagnostics now carries governance_contract metadata
- Loader ingestion:
  - chord/stdlib/loader.py
  - _shadow_boundary_validate projects + attaches + validates governance metadata
- Discovery ingestion:
  - chorais/execution/discovery.py
  - RegistryExtensionLoader + RegistryCategoryLoader project/validate governance metadata
  - RuntimeRegistryHubBuilder aggregates governance diagnostics
- Runtime hub:
  - chorais/execution/hub.py
  - runtime entry collection projects + validates canonical governance metadata per category entry
- Shim path:
  - chorais/execution/compat/provider_registry_shim.py
  - coerce_runtime_registry_hub emits shim governance metadata and warnings

Shadow governance diagnostics implemented:
- X7600: missing governance metadata
- X7601: malformed/contract-invalid governance metadata (missing pillars, invalid semver, awareness flags false)
- X7602: compatibility override without governance override semantics
- X7603: lifecycle removal metadata without deprecation metadata
- X7604: ethics constraints present without forensics audit chain
- X7607: shim governance anomaly

Deterministic ordering:
- category
- entry_name
- severity rank (error, warning, info)
- code

Observed shadow anomalies during validation design:
- Serialized governance payloads can bypass dataclass-level invariant checks unless explicit mapping checks are applied.
- Added explicit schema/awareness validation for mapping payloads to keep diagnostics parity with dataclass validation.

Test suites added:
- tests/unit/test_governance_metadata_bridge_x76.py
- tests/unit/test_governance_metadata_bridge_integration_x76.py
- tests/unit/test_governance_metadata_bridge_golden_x76.py

Validation:
- X.7.6 suite: 20 passed
- X.7.1 through X.7.6 targeted suite: 142 passed

Blockers for X.7.7-X.7.10:
- No hard blockers from X.7.6 implementation.
- Authoritative enforcement in X.8 will need policy decisions on when IR-envelope and canonical metadata disagreement becomes hard-fail.


---
Archival remainder: archive/fugue_docs/decors/tranche-X.7/2026-04-13-branch-0-x7-insight-analysis.md
