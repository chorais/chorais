================================================================================
PHASE 8B IMPLEMENTATION STRATEGY
Ecosystem-Wide Versioning Integration & Migration
================================================================================

Date: 2026-09-09
Status: PLANNING
Scope: 34 files across 8 layers

================================================================================
1. IMPLEMENTATION APPROACH
================================================================================

Phase 8B is a massive integration effort spanning the entire Chorais ecosystem.
Rather than attempting all changes at once, we will:

1. Work layer-by-layer from bottom up (foundation first)
2. Ensure each layer is backward compatible
3. Migrate systematically with version negotiation
4. Validate at each step
5. Update documentation continuously

Layers (in dependency order):
  1. Envelope Layer (foundation) — 6 files
  2. Abyss Layer (storage) — 3 files
  3. Runtime Layer (execution) — 6 files
  4. Distributed Mesh Layer — 7 files
  5. SDK Layer (user-facing) — 4 files
  6. CLI Layer (command line) — 4 files
  7. Governance Layer (policy) — 4 files
  8. Observability Layer (visualization) — N files

Total: 34 files (minimum) + observability module

================================================================================
2. KEY INTEGRATION POINTS
================================================================================

For each file, we need to integrate:

A. Version Tracking
   - Import versioning module
   - Track envelope version
   - Track fragment versions
   - Track object kind versions

B. Version Negotiation
   - When creating envelopes
   - When converting formats
   - When storing in Abyss
   - When communicating across mesh

C. Determinism Preservation
   - Canonical JSON per version
   - Fragment ordering per version
   - AbyssRef path stability per version
   - Deterministic version selection

D. Backward Compatibility
   - Support v1 envelopes during transition
   - Fall back to v1 if v2 unavailable
   - Graceful version negotiation
   - No breaking changes to APIs

================================================================================
3. VERSIONING CONSTANTS
================================================================================

Current State (Phase 8):
  ├─ All envelope types: v1 (CURRENT status)
  ├─ All fragments: v1
  ├─ All Abyss kinds: v1
  └─ Default version: 1

Phase 8B State (Target):
  ├─ Support for v1 and v2
  ├─ Default still v1 (backward compatibility)
  ├─ V2 can be opt-in or negotiated
  ├─ Full v1→v2 migration path documented

Migration Timeline:
  ├─ Phase 8B (NOW): Add v2 support, v1 still default
  ├─ Q4 2026: Mark v1 DEPRECATED_WARNING, make v2 default
  ├─ Q1 2027: Mark v1 DEPRECATED_SOFT, v2 required for new code
  ├─ Q2 2027: Mark v1 DEPRECATED_HARD, blocked in strict mode
  └─ Q3 2027: Mark v1 REMOVED, Abyss v1 archived

================================================================================
4. FILE-BY-FILE INTEGRATION STRATEGY
================================================================================

4.1 ENVELOPE LAYER (6 files)
═════════════════════════════

natos_envelope.py:
  ├─ Add `envelope_version: int = 1` field
  ├─ Add `fragment_versions: Dict[str, int]` field
  ├─ Add `version_negotiation: str = "default"` field
  ├─ Update to_dict() to include version info
  ├─ Maintain backward compatibility (v1 is default)
  └─ New methods:
      ├─ set_version(version: int)
      ├─ get_version() → int
      ├─ get_fragment_version(fragment_name: str) → int

envelope_converters.py:
  ├─ For each converter, add version parameter
  ├─ Use version negotiation when converting
  ├─ Support both v1 and v2 input/output
  ├─ Migrate fragments per version
  └─ New methods:
      ├─ convert_with_version(envelope, target_version)
      ├─ negotiate_version_for_conversion(from_type, to_type)

envelope_converters_abyss.py:
  ├─ Add version to AbyssRef paths
  ├─ Track versioned object kinds
  ├─ Migrate storage path per version
  └─ New methods:
      ├─ versioned_abyss_path(object_kind, version)

hydration.py:
  ├─ Use version negotiation when hydrating
  ├─ Support versioned fragment hydration
  ├─ Maintain determinism per version
  └─ New methods:
      ├─ hydrate_with_version(envelope, version)
      ├─ negotiate_hydration_version()

streaming.py:
  ├─ Add version to streaming metadata
  ├─ Track version per stream
  ├─ Negotiate version for stream creation
  └─ New methods:
      ├─ create_versioned_stream(version)

payload_routing.py:
  ├─ Route based on version
  ├─ Handle version mismatches
  ├─ Fallback to v1 if needed
  └─ New methods:
      ├─ route_by_version(envelope)

4.2 ABYSS LAYER (3 files)
═════════════════════════

abyss.py:
  ├─ Add version to AbyssRef interface
  ├─ Support versioned object kinds
  ├─ Track version metadata
  └─ New methods:
      ├─ store_versioned(object, version)
      ├─ retrieve_with_version(ref, version)
      ├─ get_object_version(ref) → int

abyss_store.py:
  ├─ Store versioned objects
  ├─ Create version-specific paths
  ├─ Migrate between versions
  └─ New methods:
      ├─ store_versioned_object(key, version, data)
      ├─ migrate_object_version(key, from_v, to_v)

abyss_file.py:
  ├─ Version-specific file paths
  ├─ Support multiple versions of same object
  ├─ Version directory structure
  └─ Directory structure:
      /abyss/
        ├─ v1/
        │  ├─ diagrams/
        │  ├─ traces/
        │  └─ ...
        └─ v2/
           ├─ diagrams/
           ├─ traces/
           └─ ...

4.3 RUNTIME LAYER (6 files)
═════════════════════════════

runtime.py:
  ├─ Track execution version
  ├─ Use versioned scena→IR→EffectiveIR lowering
  ├─ Maintain determinism per version
  └─ New methods:
      ├─ execute_with_version(scena, version)
      ├─ get_execution_version() → int

node_executor.py:
  ├─ Execute with version awareness
  ├─ Version-specific error handling
  ├─ Versioned governance metadata
  └─ New methods:
      ├─ execute_node_with_version(node, version)

stage_coordinator.py:
  ├─ Coordinate versioned stages
  ├─ Version negotiation between stages
  └─ New methods:
      ├─ coordinate_stages_with_version(stages, version)

factory.py:
  ├─ Create versioned components
  ├─ Version-specific factories
  └─ New methods:
      ├─ create_with_version(component_type, version)

pipeline.py:
  ├─ Versioned pipeline execution
  ├─ Version propagation through pipeline
  └─ New methods:
      ├─ execute_pipeline_with_version(pipeline, version)

replay_engine.py:
  ├─ Versioned replay determinism
  ├─ Version-specific replay validation
  └─ New methods:
      ├─ replay_with_version(execution_id, version)
      ├─ validate_replay_version_determinism()

4.4 DISTRIBUTED MESH LAYER (7 files)
═════════════════════════════════════

versioning.py:
  ├─ Core version negotiation for mesh
  ├─ Node version compatibility matrix
  ├─ Version-aware schema validation
  └─ Already partially implemented in Phase 8

governance.py:
  ├─ Version-aware governance rules
  ├─ Version compliance checks
  ├─ Versioned policy enforcement
  └─ New methods:
      ├─ check_governance_version_compliance()

endpoints.py:
  ├─ Versioned endpoint definitions
  ├─ Version negotiation at endpoints
  ├─ Versioned message routing
  └─ New methods:
      ├─ negotiate_endpoint_version()

validator.py:
  ├─ Version-specific validation
  ├─ Versioned schema enforcement
  ├─ Version compatibility checking
  └─ New methods:
      ├─ validate_with_version(data, version)

distributed/endpoints/governance.py:
  ├─ Versioned governance messaging
  ├─ Version metadata in messages
  ├─ Compliance version tracking
  └─ New methods:
      ├─ broadcast_versioned_governance()

distributed/endpoints/execution.py:
  ├─ Versioned execution events
  ├─ Version tracking in mesh
  ├─ Versioned error propagation
  └─ New methods:
      ├─ broadcast_versioned_execution()

distributed/endpoints/routing.py:
  ├─ Version-aware message routing
  ├─ Version compatibility routing
  ├─ Fallback routing for v1
  └─ New methods:
      ├─ route_by_version(message)

4.5 SDK LAYER (4 files)
═══════════════════════

envelopes.py:
  ├─ Typed versioned envelopes
  ├─ Version-aware type hints
  ├─ Versioned factory methods
  └─ New methods:
      ├─ create_profiling_v2()
      ├─ create_lineage_v2()
      ├─ migrate_envelope(v1_env) → v2_env
      ├─ get_envelope_version(env) → int

hydration.py:
  ├─ Versioned hydration API
  ├─ Version negotiation for SDK users
  ├─ Determinism preservation per version
  └─ New methods:
      ├─ hydrate_with_version(envelope, version)

determinism.py:
  ├─ Version-specific determinism checks
  ├─ Versioned hash validation
  ├─ Version compatibility verification
  └─ New methods:
      ├─ verify_determinism_for_version(envelope, version)

formatters.py:
  ├─ Version-aware output formatting
  ├─ Versioned JSON/YAML/text formatting
  ├─ Version information in output
  └─ New methods:
      ├─ format_with_version(envelope, format, version)

4.6 CLI LAYER (4 files)
═══════════════════════

main.py:
  ├─ Add `--envelope-version` flag (default=1)
  ├─ Support both v1 and v2 output
  ├─ Version flag documented in help
  └─ Usage:
      chorais run --envelope-version=2 task.py
      chorais --envelope-version=2 governance dashboard

output.py:
  ├─ Versioned output formatting
  ├─ Version-aware CLI output
  ├─ Display version in output
  └─ New methods:
      ├─ format_versioned_output(envelope, version)

text_formatters.py:
  ├─ Version-specific text formatting
  ├─ Versioned column layouts
  ├─ Version metadata in text output
  └─ New methods:
      ├─ format_text_with_version(data, version)

governance_utils.py:
  ├─ Versioned governance output
  ├─ Version compliance in CLI
  ├─ Version info in governance commands
  └─ New methods:
      ├─ format_governance_with_version()

4.7 GOVERNANCE LAYER (4 files)
═══════════════════════════════

drift.py:
  ├─ Detect drift across versions
  ├─ Version-specific drift rules
  ├─ Migrate drift detection for v2
  └─ New methods:
      ├─ detect_drift_for_version(envelope, version)

slo.py:
  ├─ Version-specific SLO rules
  ├─ SLO compliance per version
  ├─ Version-aware SLO checking
  └─ New methods:
      ├─ check_slo_for_version(envelope, version)

compliance_report.py:
  ├─ Version compliance tracking
  ├─ Versioned compliance scoring
  ├─ Migration compliance reporting
  └─ New methods:
      ├─ report_version_compliance()

dashboard.py:
  ├─ Versioned dashboard metrics
  ├─ Version distribution display
  ├─ Version compliance dashboard
  └─ New metrics:
      ├─ v1_vs_v2_envelope_ratio
      ├─ version_migration_progress

4.8 OBSERVABILITY LAYER (N files)
══════════════════════════════════

observability/:
  ├─ Version-aware determinism visualization
  ├─ Versioned lineage debugging
  ├─ Version info in traces
  ├─ Versioned replay inspection
  ├─ Distributed visualization with versions
  └─ All visualization overlays updated for v2

================================================================================
5. MIGRATION STRATEGY
================================================================================

Phase 1: Add v2 Support (Phase 8B - NOW)
  ├─ All layers support v2 envelopes
  ├─ v1 is still default and CURRENT
  ├─ Version negotiation works
  ├─ Both v1 and v2 work side-by-side
  ├─ Tests for v2 migration
  └─ Backward compatible with existing v1 code

Phase 2: Mark v1 Deprecated (Q4 2026)
  ├─ Mark v1 as DEPRECATED_WARNING
  ├─ Encourage v2 adoption
  ├─ Migration guides active
  ├─ Monitoring shows v1 vs v2 ratio
  └─ 12-month support window begins

Phase 3: Enforce v2 (Q1 2027)
  ├─ Mark v1 as DEPRECATED_SOFT
  ├─ New code must use v2
  ├─ Existing v1 code still works
  ├─ Strong discouragement
  └─ 3-month warning period

Phase 4: Hard Deprecation (Q2 2027)
  ├─ Mark v1 as DEPRECATED_HARD
  ├─ Blocked in strict mode (default production)
  ├─ Warnings on every v1 use
  ├─ Migration urgent
  └─ Final 3-month window

Phase 5: Removal (Q3 2027)
  ├─ Mark v1 as REMOVED
  ├─ No longer supported
  ├─ v1 Abyss objects archived
  ├─ Full ecosystem on v2
  └─ End of v1 support

================================================================================
6. TESTING STRATEGY
================================================================================

For each layer, we need:

Unit Tests:
  ├─ Version creation and tracking
  ├─ Version negotiation
  ├─ v1 vs v2 conversion
  ├─ Backward compatibility
  └─ Per-layer integration

Integration Tests:
  ├─ Full envelope flow v1
  ├─ Full envelope flow v2
  ├─ Mixed v1/v2 operations
  ├─ Version fallback
  └─ Determinism verification

End-to-End Tests:
  ├─ SDK to CLI flow
  ├─ Runtime to Abyss flow
  ├─ Governance checks v2
  ├─ Mesh propagation v2
  └─ Full compliance suite

Determinism Tests:
  ├─ v1 determinism unchanged
  ├─ v2 determinism maintained
  ├─ Version negotiation deterministic
  ├─ Migration deterministic
  └─ Replay consistency

================================================================================
7. BACKWARD COMPATIBILITY CHECKLIST
================================================================================

✓ API Compatibility:
  ├─ All existing functions still work with v1
  ├─ No function signatures changed
  ├─ Only new optional version parameters
  ├─ Default version = 1 everywhere
  └─ Graceful fallback to v1

✓ Data Compatibility:
  ├─ v1 envelopes load unchanged
  ├─ v1 fragments work as before
  ├─ v1 Abyss objects accessible
  ├─ v1→v2 migration transparent
  └─ v2→v1 fallback available

✓ Integration Compatibility:
  ├─ All Phase 7/7B code unchanged
  ├─ CLI flags optional
  ├─ SDK defaults to v1
  ├─ Governance defaults to v1
  └─ No breaking changes anywhere

================================================================================
8. IMPLEMENTATION PHASES
================================================================================

Phase 8B Execution (3-4 days estimated):

Day 1: Envelope & Abyss Layers
  ├─ Modify natos_envelope.py
  ├─ Modify envelope converters (3 files)
  ├─ Modify hydration.py, streaming.py, payload_routing.py
  ├─ Modify Abyss layer (3 files)
  ├─ Run envelope layer tests

Day 2: Runtime & Mesh Layers
  ├─ Modify runtime layer (6 files)
  ├─ Modify distributed mesh layer (7 files)
  ├─ Run runtime + mesh tests

Day 3: SDK, CLI, Governance
  ├─ Modify SDK layer (4 files)
  ├─ Modify CLI layer (4 files)
  ├─ Modify governance layer (4 files)
  ├─ Run SDK/CLI/governance tests

Day 4: Observability & Final Validation
  ├─ Modify observability layer (N files)
  ├─ Run comprehensive suite
  ├─ Generate diffs and summary
  ├─ Update session log

================================================================================
9. DOCUMENTATION UPDATES
================================================================================

Need to update or create:
  ├─ HITL-3-BATCH-F-SESSION-LOG.md (Phase 8B section)
  ├─ HITL-3-BATCH-F-PHASE8B-IMPLEMENTATION-SUMMARY.md (new)
  ├─ HITL-3-BATCH-F-PHASE8B-COMPLETION-REPORT.md (new)
  ├─ Updated migration guide with v2 examples
  ├─ Updated SDK documentation
  ├─ Updated CLI documentation
  └─ Version integration guide for each layer

================================================================================
10. RISK MITIGATION
================================================================================

Key Risks:
  ├─ Breaking existing code → Use default v1 everywhere
  ├─ Version mismatch across layers → Strict negotiation
  ├─ Determinism regression → Comprehensive tests
  ├─ Backward compatibility → API review before changes
  └─ Large scope → Layer-by-layer approach

Mitigation:
  ├─ Every change maintains v1 default
  ├─ Version negotiation is deterministic
  ├─ All existing tests still pass
  ├─ New v2 tests run in parallel
  ├─ Rollback possible at any point
  └─ Zero production impact during implementation

================================================================================
END OF STRATEGY DOCUMENT
================================================================================
