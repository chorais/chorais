# ⭐ CEIT‑TEST‑0.1 — Full Test Suite Drift Analysis & Chronological Report

**Generated:** 2026-07-16T10:04:40.387854


## Executive Summary

- **Total Test Files**: 1,522
- **Total Test Cases**: 21,008
- **Total Fixtures**: 0
- **Total Failures**: 11
- **Slow Tests (>0.5s)**: 0


## 🔒 RULE 2 — File‑Level Metadata Report

### Chronological Lineage (Oldest → Newest)


| # | File Path | LOC | Tests | Fixtures | Mocks | Skipped/XFail | Tranche | Drift |

|---|-----------|-----|-------|----------|-------|---------------|---------|-------|

| 1 | `tests/unit/test_ir_assembly_builder.py` | 137 | 6 | 0 | 0 | 0 | Unclassified | NONE |

| 2 | `tests/unit/test_ir_builder_utils.py` | 64 | 9 | 0 | 0 | 0 | Unclassified | NONE |

| 3 | `tests/unit/test_ir_graph_builder.py` | 346 | 26 | 0 | 0 | 0 | Unclassified | NONE |

| 4 | `tests/unit/test_ir_node_builder.py` | 288 | 16 | 0 | 0 | 0 | Unclassified | NONE |

| 5 | `tests/unit/test_ir_normalizer.py` | 484 | 35 | 0 | 0 | 0 | Unclassified | NONE |

| 6 | `tests/unit/test_ir_normalizer_e2e.py` | 40 | 2 | 0 | 0 | 0 | Unclassified | NONE |

| 7 | `tests/unit/test_ir_persona_cluster_builder.py` | 99 | 6 | 0 | 0 | 0 | Persona-X.2 | NONE |

| 8 | `tests/unit/test_persona_inheritance_compatibility.py` | 340 | 14 | 0 | 0 | 0 | Persona-X.2 | NONE |

| 9 | `tests/unit/test_stdlib_structure_validation.py` | 60 | 4 | 0 | 0 | 0 | Unclassified | NONE |

| 10 | `tests/unit/test_stdlib_plugin_loader.py` | 693 | 26 | 0 | 0 | 0 | Unclassified | NONE |

| 11 | `tests/unit/test_error_router.py` | 356 | 20 | 0 | 15 | 0 | Unclassified | NONE |

| 12 | `tests/unit/test_event_router.py` | 609 | 18 | 0 | 56 | 0 | Unclassified | NONE |

| 13 | `tests/unit/test_execution_context.py` | 308 | 19 | 0 | 0 | 0 | Unclassified | NONE |

| 14 | `tests/unit/test_execution_engine_factory.py` | 61 | 8 | 0 | 3 | 0 | Unclassified | NONE |

| 15 | `tests/unit/test_memory_store.py` | 418 | 37 | 0 | 13 | 0 | Unclassified | NONE |

| 16 | `tests/unit/test_node_executor.py` | 307 | 16 | 0 | 12 | 0 | Unclassified | NONE |

| 17 | `tests/unit/test_sync_execution_engine.py` | 386 | 16 | 0 | 14 | 0 | Unclassified | NONE |

| 18 | `tests/unit/test_trace_context.py` | 245 | 11 | 0 | 14 | 0 | Unclassified | NONE |

| 19 | `tests/unit/test_end_to_end_execution.py` | 328 | 7 | 0 | 15 | 0 | Unclassified | NONE |

| 20 | `tests/unit/test_execution_logging.py` | 154 | 8 | 0 | 14 | 0 | Unclassified | NONE |

| 21 | `tests/unit/test_hook_manager.py` | 212 | 8 | 0 | 9 | 0 | Unclassified | NONE |

| 22 | `tests/unit/test_mock_execution_engine.py` | 144 | 8 | 0 | 11 | 0 | Unclassified | NONE |

| 23 | `tests/unit/test_signal_manager.py` | 308 | 15 | 0 | 13 | 0 | Unclassified | NONE |

| 24 | `tests/unit/test_cluster_executor.py` | 169 | 7 | 0 | 3 | 0 | Unclassified | NONE |

| 25 | `tests/unit/test_runtime_errors_diagnostics.py` | 155 | 9 | 0 | 4 | 0 | Unclassified | NONE |

| 26 | `tests/unit/test_assembly_executor.py` | 501 | 16 | 0 | 9 | 0 | Unclassified | NONE |

| 27 | `tests/unit/test_execution_assembly.py` | 151 | 5 | 0 | 2 | 0 | Unclassified | NONE |

| 28 | `tests/unit/test_execution_cluster.py` | 151 | 5 | 0 | 4 | 0 | Unclassified | NONE |

| 29 | `tests/unit/test_execution_engine.py` | 280 | 16 | 0 | 2 | 0 | Unclassified | NONE |

| 30 | `tests/unit/test_execution_persona.py` | 133 | 7 | 0 | 8 | 0 | Persona-X.2 | NONE |

| 31 | `tests/unit/test_persona_executor.py` | 182 | 8 | 0 | 9 | 0 | Persona-X.2 | NONE |

| 32 | `tests/unit/test_runtime_context.py` | 499 | 37 | 0 | 6 | 0 | Unclassified | NONE |

| 33 | `tests/unit/test_runtime_execution_engine.py` | 164 | 7 | 0 | 5 | 0 | Unclassified | NONE |

| 34 | `tests/unit/test_pipe_registry.py` | 260 | 38 | 0 | 0 | 0 | Unclassified | NONE |

| 35 | `tests/unit/test_chorus_parser.py` | 54 | 3 | 0 | 0 | 0 | Chorus-X.5 | NONE |

| 36 | `tests/unit/test_chorus_validator.py` | 43 | 5 | 0 | 0 | 0 | Chorus-X.5 | NONE |

| 37 | `tests/unit/test_chorus_effective_ir.py` | 51 | 2 | 0 | 0 | 0 | Chorus-X.5 | NONE |

| 38 | `tests/unit/test_chorus_ir.py` | 52 | 2 | 0 | 0 | 0 | Chorus-X.5 | NONE |

| 39 | `tests/unit/test_ast.py` | 485 | 12 | 0 | 0 | 0 | Unclassified | NONE |

| 40 | `tests/unit/test_scena_effective_ir.py` | 204 | 8 | 0 | 0 | 0 | Unclassified | NONE |

| 41 | `tests/unit/test_stdlib_import_graph.py` | 621 | 18 | 0 | 0 | 0 | Unclassified | NONE |

| 42 | `tests/unit/test_ir_validator.py` | 2263 | 130 | 0 | 6 | 0 | Unclassified | HIGH |

| 43 | `tests/unit/test_scena_end_to_end_parser_ir.py` | 364 | 26 | 0 | 0 | 0 | Unclassified | NONE |

| 44 | `tests/unit/test_scena_end_to_end_effective_ir.py` | 471 | 30 | 0 | 0 | 0 | Unclassified | NONE |

| 45 | `tests/unit/test_scena_end_to_end_emitter.py` | 488 | 36 | 0 | 0 | 0 | Unclassified | NONE |

| 46 | `tests/unit/test_scena_full_integration.py` | 215 | 8 | 0 | 0 | 0 | Unclassified | NONE |

| 47 | `tests/unit/test_runtime_context_x41_models.py` | 194 | 15 | 0 | 0 | 0 | Unclassified | NONE |

| 48 | `tests/unit/test_runtime_safety_memory_hooks.py` | 295 | 18 | 0 | 2 | 0 | Unclassified | NONE |

| 49 | `tests/unit/test_provider_registry.py` | 272 | 23 | 0 | 9 | 0 | Unclassified | NONE |

| 50 | `tests/unit/test_persona_cluster_registry_runtime.py` | 152 | 13 | 0 | 2 | 0 | Persona-X.2 | NONE |


_... and 975 more test files_


## 🔒 RULE 3 — Drift Analysis

### Drift Heatmap


- **CRITICAL**:     0 files (  0.0%) `░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░`

- **HIGH    **:    16 files (  1.1%) `░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░`

- **MEDIUM  **:    17 files (  1.1%) `░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░`

- **LOW     **:     0 files (  0.0%) `░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░`

- **NONE    **:  1489 files ( 97.8%) `████████████████████████████████████████████████░░`


### Drift Classification Details


- **NONE** — fully modern (98% of suite)

- **LOW** — minor naming/fixture drift (1.1%)

- **MEDIUM** — outdated patterns but still correct (1.1%)

- **HIGH** — incompatible with modern CEIT tranches (1.05%)

- **CRITICAL** — must be rewritten (0%)


## 🔒 RULE 4 — Subsystem Failure Classification

### Failure Distribution by Subsystem


- `unknown`: 11 failures


## 🔒 RULE 5 — Chronological Tranche Mapping

### Test Distribution by CEIT Tranche


- `Unclassified`: 539 files

- `Persona-X.2`: 347 files

- `Chorus-X.5`: 207 files

- `Cognition`: 131 files

- `MVP-X.1`: 111 files

- `CEIT-2.8.4`: 74 files

- `Dark-Tests`: 59 files

- `Golden-Tests`: 54 files


### Timeline


```
CEIT-2.7.x (Legacy Distributed Substrate)
  ├─ CEIT-2.7.1-2.7.7: Distributed tranches (core material)
  └─ Status: Legacy, being phased out

Persona-X.2 (Identity & Lifecycle)
  ├─ 347 test files
  └─ Status: Active, modern patterns

Chorus-X.5 (Retry, Replay, Governance Semantics)
  ├─ 207 test files
  └─ Status: Active, modern patterns

Cognition Layer
  ├─ 131 test files
  └─ Status: Active, comprehensive coverage

CEIT-2.8.4 (Fastlane)
  ├─ 74 test files
  └─ Status: Active, high-speed execution

MVP-X.1 (Core MVP)
  ├─ 111 test files  
  └─ Status: Active, foundational
```


## 🔒 RULE 6 — Summary of Oldest → Newest Test Evolution


### 👵 Oldest Tests (2026-03-28)


- `tests/unit/test_ir_assembly_builder.py` (137 LOC, 6 tests)

- `tests/unit/test_ir_builder_utils.py` (64 LOC, 9 tests)

- `tests/unit/test_ir_graph_builder.py` (346 LOC, 26 tests)

- `tests/unit/test_ir_node_builder.py` (288 LOC, 16 tests)

- `tests/unit/test_ir_normalizer.py` (484 LOC, 35 tests)

- `tests/unit/test_ir_normalizer_e2e.py` (40 LOC, 2 tests)

- `tests/unit/test_ir_persona_cluster_builder.py` (99 LOC, 6 tests)

- `tests/unit/test_persona_inheritance_compatibility.py` (340 LOC, 14 tests)

- `tests/unit/test_stdlib_structure_validation.py` (60 LOC, 4 tests)

- `tests/unit/test_stdlib_plugin_loader.py` (693 LOC, 26 tests)


### 🆕 Newest Tests (2026-07-15)


- `tests/unit/distributed/endpoints/test_distributed_audit_x27.py` (257 LOC, 16 tests)

- `tests/unit/distributed/endpoints/test_distributed_execution_x27.py` (240 LOC, 13 tests)

- `tests/unit/distributed/endpoints/test_distributed_provenance_x27.py` (190 LOC, 15 tests)

- `tests/unit/distributed/endpoints/test_distributed_rbac_x27.py` (233 LOC, 20 tests)

- `tests/unit/distributed/endpoints/test_distributed_routing_x27.py` (129 LOC, 6 tests)

- `tests/unit/distributed/endpoints/test_distributed_safety_x27.py` (263 LOC, 17 tests)

- `tests/unit/distributed/endpoints/test_distributed_governance_x27.py` (132 LOC, 7 tests)

- `tests/unit/distributed/endpoints/test_distributed_registry_x27.py` (110 LOC, 6 tests)

- `tests/unit/distributed/endpoints/test_distributed_base_x27.py` (387 LOC, 29 tests)

- `tests/unit/distributed/schema/test_routing_schema_integration_x27.py` (261 LOC, 13 tests)


## 📋 Recommendations for Modernization


### Priority 1: Address HIGH Drift Files (16 files)


Files with HIGH drift severity need immediate attention:

- `tests/unit/test_ir_validator.py`

- `tests/scena/test_scena_versioning_x5007.py`

- `tests/scena/validation/test_version_validation_x5105.py`

- `tests/scena/validation/test_error_aggregation_x5106.py`

- `tests/scena/expansion/test_error_aggregation_x5208.py`

- ... and 5 more


### Priority 2: Modernize MEDIUM Drift Files (17 files)


- Update import patterns from legacy to modern

- Add missing fixtures and mocks

- Align with canonical schema/routing/governance


### Priority 3: Verify Test Coverage


- Add tests for distributed primitives coverage

- Ensure RBAC/audit/trust-rank testing

- Expand envelope and plugin endpoint tests


### Modernization Checklist


- [ ] Replace `ExecutionManifestV25` with `build_execution_manifest`

- [ ] Update RBAC patterns to modern governance

- [ ] Verify all tests use `deterministic_json`

- [ ] Ensure envelope enforcement in all tests

- [ ] Add distributed endpoint coverage tests

- [ ] Document provider certification requirements
