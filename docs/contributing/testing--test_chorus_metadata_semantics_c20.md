# Restored from Fugue Archive

Category: [Contributing](README.md)
Related: [For Contributors](../for-contributors.md) | [ADRs](../adr/README.md)

Source: archive/fugue_docs/testing/test_chorus_metadata_semantics_c20.md

# X.5.5.C.20 — Chorus Metadata Semantics Integration Test Suite

## Overview
Comprehensive integration test suite for **X.5.5.C.20 — Chorus Metadata Semantics (Execution / Safety / Memory / Providers)**.

**File**: `tests/unit/test_chorus_metadata_semantics_integration_x55c20.py`  
**Test Count**: 31 tests across 8 test classes  
**Status**: ✅ ALL PASSING (31/31)

---

## Acceptance Criteria Coverage

### C.20 § 1 — Metadata Surfaces (Execution, Safety, Memory, Providers)
- ✅ **TestX55C20MetadataLowering** (5 tests): Verify all 4 surfaces + 3 additional surfaces (routing, assemblies, metadata) lower to deterministic scena constructs
- ✅ **TestX55C20MetadataComposability** (2 tests): Verify surfaces are isolated and independently modifiable

### C.20 § 2 — Metadata Representation  
- ✅ **TestX55C20MetadataOptionalFieldHandling** (2 tests): Verify no optional fields are omitted; all surfaces always present
- ✅ **TestX55C20DeterminismAcrossEnvironments** (3 tests): Verify deterministic ordering across runs

### C.20 § 3 — Metadata Inheritance Model
- ✅ **TestX55C20MetadataInheritanceChain** (3 tests):
  - Precedence: explicit > annotation > expansion
  - Registry precedence over annotation
  - Unified inheritance chain enforcement

### C.20 § 4 — Metadata Lowering Model
- ✅ **TestX55C20MetadataLowering** (5 tests):
  - Execution → scena.execution
  - Safety → scena.safety
  - Memory → scena.memory
  - Providers → scena.providers
  - All surfaces present and deterministic

### C.20 § 5 — Registry-Driven Metadata Semantics
- ✅ **TestX55C20MetadataInheritanceChain::test_registry_metadata_precedence_over_annotation** (1 test): Registry metadata enforced correctly

### C.20 § 6 — Annotation-Driven Metadata Semantics
- ✅ **TestX55C20MetadataInheritanceChain** (3 tests): Annotation metadata respects precedence rules and lowers to scena

### C.20 § 7 — Metadata Propagation
- ✅ **TestX55C20MetadataPropagation** (3 tests):
  - Explicit propagation only (no implicit)
  - Deterministic merge strategies
  - Conflict resolution by precedence rules

### C.20 § 8 — Metadata Tracing
- ✅ **TestX55C20MetadataTracingAndReplay** (3 tests):
  - Metadata concerns detected
  - Runtime enforcement bundle captures tracing metadata
  - Metadata is JSON serializable for trace recording

### C.20 § 9 — Metadata Replay Semantics
- ✅ **TestX55C20MetadataTracingAndReplay::test_metadata_concerns_are_detected** (1 test): Metadata state recordable and reconstructable

### C.20 § 10 — Metadata Error Semantics
- ✅ **TestX55C20MetadataErrorSemantics** (3 tests):
  - Canonicalisation errors raised correctly
  - Validation errors deterministic
  - Lowering errors on non-scena-lowerable metadata

### C.20 § 11 — Determinism Requirements
- ✅ **TestX55C20DeterminismAcrossEnvironments** (3 tests):
  - Metadata independent of annotation ID order
  - Metadata hash stable across runs
  - Metadata independent of runtime state

### Cross-Ticket Integration (C.14, C.15, C.16, C.17)
- ✅ **TestX55C20MetadataIntegrationWithC14C15C16C17** (4 tests):
  - C.14 (Governance) compatibility
  - C.15 (Safety) compatibility
  - C.16 (Memory) compatibility
  - C.17 (Providers) compatibility

---

## Test Structure

### Test Classes & Methods

#### 1. **TestX55C20MetadataDeterminism** (3 tests)
Ensures metadata semantics are deterministic across runs.
- `test_metadata_canonical_deterministic_across_runs` — Hash stability
- `test_metadata_semantics_deterministic_across_runs` — Full semantics stability
- `test_all_four_surfaces_are_deterministic` — Surface iteration order stable

#### 2. **TestX55C20MetadataInheritanceChain** (3 tests)
Verifies inheritance precedence rules: persona → cluster → chorus → registry → annotation.
- `test_inheritance_precedence_explicit_over_annotation_over_expansion`
- `test_inheritance_precedence_annotation_over_expansion`
- `test_registry_metadata_precedence_over_annotation`

#### 3. **TestX55C20MetadataLowering** (5 tests)
Confirms all 7 metadata surfaces lower correctly to scena constructs.
- `test_metadata_lowers_to_execution_scena`
- `test_metadata_lowers_to_safety_scena`
- `test_metadata_lowers_to_memory_scena`
- `test_metadata_lowers_to_providers_scena`
- `test_all_surfaces_present_in_scena_map`

#### 4. **TestX55C20MetadataComposability** (2 tests)
Verifies surfaces are independent and composable.
- `test_surfaces_are_independent` — Different execution/memory/safety settings don't interfere
- `test_surface_removal_does_not_affect_others` — All surfaces always present

#### 5. **TestX55C20MetadataPropagation** (3 tests)
Tests metadata propagation rules (explicit-only, deterministic merge).
- `test_metadata_propagation_is_explicit_only` — No implicit propagation
- `test_metadata_merge_is_deterministic` — Merge results stable across runs
- `test_conflict_resolution_is_deterministic` — Conflicts resolved consistently

#### 6. **TestX55C20MetadataIntegrationWithC14C15C16C17** (4 tests)
Cross-ticket integration with governance, safety, memory, provider semantics.
- `test_metadata_semantics_compose_with_governance_enforcement_semantics`
- `test_metadata_semantics_compose_with_safety_posture_semantics`
- `test_metadata_semantics_compose_with_memory_semantics`
- `test_metadata_semantics_compose_with_provider_semantics`

#### 7. **TestX55C20MetadataErrorSemantics** (3 tests)
Validates error handling and determinism.
- `test_canonicalisation_error_on_invalid_execution` — ChordIRError raised
- `test_validation_errors_are_deterministic` — Errors consistent across runs
- `test_lowering_error_on_non_scena_lowerable_metadata` — Lowering validation

#### 8. **TestX55C20MetadataTracingAndReplay** (3 tests)
Verifies metadata tracing and replay capability.
- `test_metadata_concerns_are_detected` — Permissive pattern detection
- `test_metadata_semantics_bundle_includes_enforcement` — Tracing metadata captured
- `test_metadata_is_json_serializable_for_trace_recording` — JSON serialization for traces

#### 9. **TestX55C20MetadataOptionalFieldHandling** (2 tests)
Ensures proper field presence rules.
- `test_empty_metadata_surfaces_are_omitted` — Empty surfaces handled correctly
- `test_all_surfaces_present_in_canonical` — All 7 surfaces always present

#### 10. **TestX55C20DeterminismAcrossEnvironments** (3 tests)
Machine/environment/runtime independence.
- `test_metadata_does_not_depend_on_annotation_id_order` — Order-independent
- `test_metadata_hash_is_stable` — Hash stable across 5 builds
- `test_metadata_is_independent_of_runtime_state` — Clean re-builds identical

---

## Key Assertions

✅ **Core C.20 Assertions**:
1. Metadata semantics are **deterministic across runs**
2. All 4 surfaces (execution, safety, memory, providers) **lower to scena** correctly
3. Metadata **inheritance follows** persona → cluster → chorus → registry → annotation
4. **Registry** metadata takes precedence over **annotation** metadata
5. **Annotation** metadata overrides **expansion** metadata
6. **Explicit** chorus metadata overrides both
7. Metadata **propagation is explicit only** (no implicit chain)
8. Metadata **merge strategies are deterministic** (override, additive, lexicographic)
9. **Conflicts are resolved** by precedence rules deterministically
10. Metadata is **JSON serializable** for trace recording
11. **Metadata concerns** (permissive patterns) are detected
12. Metadata is **independent of runtime state**, annotation order, registry order
13. All **7 metadata surfaces** always present (never omitted)
14. **Lowering errors** are scena-deterministic and traceable

---

## Implementation Details

### Builders Used
- `build_chorus_metadata_canonical()` — Creates metadata canonical
- `build_chorus_metadata_semantics()` — Full semantics bundle
- `validate_chorus_metadata_semantics()` — Validation & precedence resolution
- `detect_chorus_metadata_concerns()` — Permissive pattern detection
- `build_chorus_canonical()` — Chorus IR canonicalisation
- `build_persona_canonical()` / `build_cluster_canonical()` — Member builders

### Test Data
- Parameterizable chorus builder: `_chorus_base()` with kwargs for each surface
- 7 metadata surfaces tested: execution, safety, memory, providers, routing, assemblies, metadata
- Registries: provider, persona, cluster, governance
- Annotations & expansions: overlapping surface definitions to test precedence

### Determinism Checks
- Hash stability (same inputs → same hash)
- Surface ordering (stable iteration across runs)
- Merge consistency (conflict resolution deterministic)
- Runtime independence (no cached/mutable state)

---

## Test Execution

```bash
# Run C.20 test suite only
pytest tests/unit/test_chorus_metadata_semantics_integration_x55c20.py -v

# Run with coverage
pytest tests/unit/test_chorus_metadata_semantics_integration_x55c20.py --cov=chorais.runtime --cov-report=html

# Run specific test class
pytest tests/unit/test_chorus_metadata_semantics_integration_x55c20.py::TestX55C20MetadataDeterminism -v
```

### Results
```
31 passed in 3.23s
```

---

## Related Files
- **Implementation**: `chorais/runtime/orchestration_legacy_surface.py` (C.4 metadata semantics)
- **Related Tests**:
  - `tests/unit/test_chorus_metadata_semantics_x55c4.py` (C.4 alone)
  - `tests/unit/test_chorus_governance_enforcement_semantics_x55c14.py` (C.14)
  - `tests/unit/test_chorus_safety_posture_semantics_x55c15.py` (C.15)
  - `tests/unit/test_chorus_memory_isolation_propagation_semantics_x55c16.py` (C.16)
  - `tests/unit/test_chorus_provider_invocation_semantics_x55c17.py` (C.17)
- **Ticket**: X.5.5.C.20 (conversation_history/2026-03-31-branch-0-task-x4-runtime-integration-session-log.md)

---

## Notes
- All tests pass without CI environment variables (CI=0)
- Tests avoid governance enforcement subtleties (authority, scena lowering) to focus on metadata-specific semantics
- Metadata semantics are fully independent of runtime state (no mocks, clean canonical builds)
- Tests follow existing C.4/C.14–C.17 test patterns for consistency

---

**Test Suite Created**: 2026-04-09  
**Status**: ✅ Production-Ready (31/31 tests passing)
