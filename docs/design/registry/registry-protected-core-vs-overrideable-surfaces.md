# Registry Design Note: Protected Core vs Overrideable Surfaces

Status: Authoritative, code-derived
Scope: Runtime registry surfaces across providers, memory, personas, clusters, pipes, workspace, discovery, hub enforcement, snapshots, and replay sealing.

## 1) Protected Core Surfaces

The strongest protected core is the mandatory runtime enforcement path, not static name immutability.

- Runtime hub retrieval always runs category canonicalization, entry validation, evaluator pipeline, and enforcement hooks before returning entries.
- Hub is immutable after construction.
- Canonical entry namespaces are constrained to stdlib/plugins/workspace/scena.
- Workspace registry category values are constrained to an allowlist.
- Pipe category has explicit hard enforcement hooks (governance/security/compatibility) with X7Bxx codes.

Key evidence:
- chorais/execution/hub.py:360-446
- chorais/execution/hub.py:297-301
- chorais/registry_entry_boundary_adapter.py:63-71
- chorais/registry_entry_boundary_adapter.py:437-447
- chorais/workspace/registry.py:57-68
- chorais/workspace/registry.py:220-226
- chorais/execution/hub.py:1405-1557

## 2) Overrideable Registry Surfaces

Most category registries are name-keyed maps and are overrideable by re-registering the same key.

- BaseCategoryRegistry.register assigns to _entries[name] and _adapters[name] directly.
- Provider backends are re-registerable by name.
- Memory backends are re-registerable by name.
- Persona provider mapping supports explicit mapping override.
- Cluster persona mapping supports explicit mapping override.
- Backward-compatible persona/cluster payload registration resolves to name@version keys.
- RuntimeRegistryHub accepts extra category registries via extra_registries.

Key evidence:
- chorais/registry/base_registry.py:44-80
- chorais/providers/registry.py:74-165
- chorais/memory/registry.py:75-136
- chorais/persona/registry.py:149-171
- chorais/cluster/registry.py:148-168
- chorais/persona/registry.py:259-265
- chorais/cluster/registry.py:256-262
- chorais/execution/hub.py:263-268
- tests/unit/test_registry_hub_x4registries.py:144-147
- tests/unit/test_persona_cluster_registry_runtime.py:49-89

## 3) Precedence Rules

Precedence behavior is explicit and policy-selected.

- RuntimeRegistryHubBuilder.discover default is override_precedence="static".
- static mode: discovered entries do not overwrite pre-registered names.
- dynamic mode: discovered entries may overwrite static names.
- stdlib and workspace pipe manifests have explicit ingest layers (stdlib_default, workspace_overlay).
- Build materialization order registers base pipe entries, then workspace materialized entries by category, so same-name workspace entries can override earlier registrations.
- Hub precedence enforcement blocks non-authoritative precedence_policy.

Key evidence:
- chorais/execution/discovery.py:1708-1838
- tests/unit/test_registry_autodiscovery.py:317-333
- tests/unit/test_registry_category_loader_x410.py:96-110
- chorais/execution/discovery.py:1243-1277
- chorais/execution/discovery.py:2173-2279
- tests/unit/test_pipe_discovery_x81h.py:121-146
- tests/unit/test_workspace_registry_x81j.py:147-175
- chorais/execution/hub.py:460-470

## 4) Governance/Security/Federation Enforcement (X7Bxx)

Important distinction: X7Bxx is pipe-focused. Other categories use generic governance/precedence/lifecycle/federation enforcement.

- Generic per-entry enforcement is always invoked from hub get_entry.
- Pipe-specific governance blocks: X7B20, X7B21, X7B22.
- Pipe-specific security blocks: X7B30, X7B31, X7B32.
- Pipe-specific compatibility blocks: X7B40, X7B41, X7B42.
- Pipe manifest/discovery diagnostics: X7B90-X7B93 and plugin-load failure X7B98.

Key evidence:
- chorais/execution/hub.py:402-446
- chorais/execution/hub.py:1405-1557
- chorais/execution/discovery.py:1279-1380
- chorais/execution/discovery.py:543-544
- tests/unit/test_pipe_enforcement_x81i.py:70-187
- tests/unit/test_pipe_discovery_x81h.py:186-195
- tests/unit/test_workspace_registry_x81j.py:177-204

## 5) Snapshot + Provenance Enforcement

Snapshot and provenance surfaces are explicit and validated.

- Runtime snapshot build validates shape and JSON-serializability and caches by snapshot_id.
- Snapshot retrieval validates presence/shape and raises typed errors when missing/malformed.
- Scena provenance chains are explicitly recorded and retrieved via dedicated APIs.
- Execution envelope computes deterministic registry hash and entry hashes over bound assets and stable metadata.

Key evidence:
- chorais/execution/hub.py:2032-2079
- chorais/execution/hub.py:2056-2066
- chorais/execution/hub.py:2081-2104
- chorais/scena/execution_envelope.py:1539-1583

## 6) Replay Guarantees and Why Overrides Are Dangerous

Replay guarantees are hash-sealed. Overrides become dangerous when they alter sealed surfaces without corresponding resealing.

- Replay sealing evaluator blocks on missing/malformed sealing contract and on hash mismatches.
- Blocks include scena hash mismatch (X7R10), registry hash mismatch (X7R20), envelope mismatch (X7R30), replay divergence (X7R40), tamper/mutation (X7R50), federated mismatch (X7R60+), and sealing provenance mismatch (X7R72).
- Scena execution envelope can enforce expected_registry_hash and fail on mismatch with X7C67.

Key evidence:
- chorais/execution/evaluators/replay_sealing.py:40-399
- tests/unit/test_replay_sealing_evaluator_x82h.py:121-282
- chorais/scena/execution_envelope.py:371-473
- tests/unit/test_scena_execution_envelope_x81n.py:505-543

## 7) Engine Primitives vs Registry Entries

Pipe execution has two distinct surfaces:

- Built-in pipe primitives (engine-defined operations like string.strip/json.loads/list.first).
- Registry-backed/adapted pipes resolved through hub.get_pipe and executed as callables.

Implication: Built-ins are execution primitives; registry pipes are policy-governed assets.

Key evidence:
- chorais/runtime/scena_executor.py:628-699
- chorais/runtime/scena_executor.py:1200-1385

## 8) Summary Table

| Surface | Protected Core | Overrideable | Enforcement Authority |
|---|---|---|---|
| Hub entry retrieval path | Yes | No | RuntimeRegistryHub get_entry + evaluators + hooks |
| Hub object mutability | Yes | No | RuntimeRegistryHub __setattr__ block |
| Provider name bindings | No | Yes | Name-key map replacement |
| Memory name bindings | No | Yes | Name-key map replacement |
| Persona provider mapping | No | Yes | Explicit mapping override |
| Cluster persona mapping | No | Yes | Explicit mapping override |
| Pipe runtime admissibility | Yes | Partially | X7B20-42 hub pipe hooks |
| Discovery precedence mode | Policy controlled | Yes | override_precedence static/dynamic |
| Workspace category domain | Yes | Limited | Workspace allowlist validation |
| Snapshot/provenance API shape | Yes | No | Snapshot/provenance validation |
| Replay sealing equivalence | Yes | No | ReplaySealingEvaluator + envelope hash checks |

## 9) Source Citations

Core registry and category registries:
- chorais/registry/base_registry.py:25-34
- chorais/registry/base_registry.py:44-84
- chorais/providers/registry.py:60-68
- chorais/providers/registry.py:74-165
- chorais/providers/registry.py:290-292
- chorais/memory/registry.py:75-136
- chorais/memory/registry.py:267-269
- chorais/persona/registry.py:149-171
- chorais/persona/registry.py:225-227
- chorais/persona/registry.py:259-265
- chorais/cluster/registry.py:148-168
- chorais/cluster/registry.py:222-224
- chorais/cluster/registry.py:256-262
- chorais/workspace/registry.py:57-68
- chorais/workspace/registry.py:70-92
- chorais/workspace/registry.py:202-233

Boundary/namespace and hub enforcement:
- chorais/registry_entry_boundary_adapter.py:63-71
- chorais/registry_entry_boundary_adapter.py:437-447
- chorais/execution/hub.py:132-160
- chorais/execution/hub.py:224-268
- chorais/execution/hub.py:297-301
- chorais/execution/hub.py:360-446
- chorais/execution/hub.py:460-470
- chorais/execution/hub.py:1405-1557
- chorais/execution/hub.py:2032-2104

Discovery and materialization:
- chorais/execution/discovery.py:1243-1380
- chorais/execution/discovery.py:1708-1838
- chorais/execution/discovery.py:2173-2279

Execution envelope and replay:
- chorais/scena/execution_envelope.py:371-473
- chorais/scena/execution_envelope.py:1539-1583
- chorais/execution/evaluators/replay_sealing.py:40-399

Runtime primitives and governance matrices:
- chorais/runtime/scena_executor.py:628-699
- chorais/runtime/scena_executor.py:1200-1385
- chorais/runtime/governance_matrices.py:25-104
- chorais/runtime/governance_provider_pipe_contract.py:91-169

Tests:
- tests/unit/test_registry_hub_x4registries.py:144-147
- tests/unit/test_registry_autodiscovery.py:317-333
- tests/unit/test_registry_category_loader_x410.py:96-110
- tests/unit/test_pipe_discovery_x81h.py:121-146
- tests/unit/test_pipe_discovery_x81h.py:186-195
- tests/unit/test_workspace_registry_x81j.py:147-204
- tests/unit/test_pipe_enforcement_x81i.py:70-187
- tests/unit/test_replay_sealing_evaluator_x82h.py:121-282
- tests/unit/test_scena_execution_envelope_x81n.py:505-543
- tests/unit/test_persona_cluster_registry_runtime.py:49-89
