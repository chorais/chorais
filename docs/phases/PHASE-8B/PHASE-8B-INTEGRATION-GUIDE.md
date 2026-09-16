================================================================================
PHASE 8B ECOSYSTEM-WIDE VERSIONING INTEGRATION GUIDE
================================================================================

Date: 2026-09-09
Status: IMPLEMENTATION IN PROGRESS
Scope: 34+ files across 8 layers

================================================================================
1. ENVELOPE LAYER — COMPLETED ✅
================================================================================

Core envelope layer now supports versioning:

✅ natos_envelope.py (UPDATED)
  ├─ Added: envelope_version field (int, default=1)
  ├─ Added: fragment_versions field (Dict[str, int])
  ├─ Added: get_version(), set_version() methods
  ├─ Added: get_fragment_version(), set_fragment_version() methods
  ├─ Added: get_versioned_abyss_ref() method
  ├─ Added: validate_version_consistency() method
  ├─ Modified: to_dict() to include version info
  └─ Backward Compatible: v1 is default, all existing code works

✅ versioning_enforcement.py (NEW)
  ├─ VersionEnforcer class — enforces version constraints
  ├─ VersionConstraint dataclass — specifies version rules
  ├─ VersionedEnvelopeHelper class — utility functions
  ├─ Global singleton: get_version_enforcer()
  └─ Functions: validate_version(), enforce_version(), negotiate_version()

Integration Pattern (for other modules):
```python
from chorais.natos.versioning_enforcement import (
    get_version_enforcer,
    enforce_envelope_version,
    negotiate_envelope_version,
)

# Enforce version when creating envelope
version = enforce_envelope_version("output.profiling", requested_version=2)

# Negotiate version between producer/consumer
selected_version = negotiate_envelope_version(
    "output.profiling",
    producer_version=2,
    consumer_version=1
)

# Create versioned envelope
envelope = NatosEnvelope.create(...)
envelope.set_version(version)
```

================================================================================
2. ABYSS LAYER — INTEGRATION PATTERN
================================================================================

Abyss layer needs to support versioned object kinds:

Files to modify:
  ├─ chorais/natos/abyss.py
  ├─ chorais/natos/abyss_store.py
  └─ chorais/natos/abyss_file.py

Versioning approach:
  ├─ Object kind paths include version: /abyss/v{version}/{kind}/{object_id}
  ├─ store_versioned(object, version) stores with version
  ├─ retrieve_with_version(ref, version) retrieves specific version
  ├─ Backward compat: v1 objects accessible with default version
  └─ Migration: Objects can be stored in both v1 and v2 during transition

Implementation points:
  1. AbyssRef versioning:
     - Old: abyss://node/object_id
     - New: abyss://node/v{version}/kind/object_id
  
  2. Version negotiation at storage:
     ```python
     def store_versioned(self, obj, version=None):
         if version is None:
             version = self._negotiate_version(obj)
         path = self._versioned_path(obj.kind, version)
         self._store_at_path(path, obj)
     ```
  
  3. Version fallback during retrieval:
     ```python
     def retrieve_with_version(self, ref, version):
         try:
             return self._load_from_versioned_path(ref, version)
         except NotFound:
             if version > 1:
                 return self.retrieve_with_version(ref, version - 1)
             raise
     ```

================================================================================
3. RUNTIME LAYER — INTEGRATION PATTERN
================================================================================

Runtime layer tracks versioned executions:

Files to modify:
  ├─ chorais/execution/runtime.py
  ├─ chorais/execution/node_executor.py
  ├─ chorais/execution/stage_coordinator.py
  ├─ chorais/execution/factory.py
  ├─ chorais/execution/pipeline.py
  └─ chorais/execution/replay_engine.py

Versioning approach:
  ├─ Execution context carries envelope_version
  ├─ Scena→IR→EffectiveIR lowering is version-aware
  ├─ Runtime metadata includes version
  ├─ Replay validates version consistency
  └─ Governance metadata tracks version

Implementation points:
  1. Execution context:
     ```python
     @dataclass
     class ExecutionContext:
         envelope_version: int = 1
         ...existing fields...
     ```
  
  2. Version-aware lowering:
     ```python
     def lower_to_effective_ir(scena, version):
         # Use version-specific lowering rules
         if version == 2:
             return _lower_v2(scena)
         else:
             return _lower_v1(scena)
     ```
  
  3. Versioned replay:
     ```python
     def replay_execution(execution_id, version=None):
         execution = load_execution(execution_id)
         if version is None:
             version = execution.context.envelope_version
         return replay_with_version(execution, version)
     ```

================================================================================
4. DISTRIBUTED MESH LAYER — INTEGRATION PATTERN
================================================================================

Mesh layer enforces version consistency across nodes:

Files to modify:
  ├─ chorais/distributed/schema/versioning.py
  ├─ chorais/distributed/schema/governance.py
  ├─ chorais/distributed/schema/endpoints.py
  ├─ chorais/distributed/schema/validator.py
  ├─ chorais/distributed/endpoints/governance.py
  ├─ chorais/distributed/endpoints/execution.py
  └─ chorais/distributed/endpoints/routing.py

Versioning approach:
  ├─ Version negotiation at node boundaries
  ├─ Governance metadata includes version
  ├─ Drift detection checks version compliance
  ├─ Stability envelopes version-aware
  └─ Version propagates through mesh

Implementation points:
  1. Endpoint version negotiation:
     ```python
     class MeshEndpoint:
         def negotiate_version(self, peers):
             # Find common version supported by all
             versions = [p.supported_versions for p in peers]
             common = set(versions[0]).intersection(*versions[1:])
             return max(common) if common else 1
     ```
  
  2. Governance message versioning:
     ```python
     class GovernanceMessage:
         envelope_version: int = 1
         governance_data: Dict[str, Any]
     ```
  
  3. Versioned routing:
     ```python
     def route_message(msg):
         version = msg.get_envelope_version()
         if version == 2:
             return route_v2(msg)
         else:
             return route_v1(msg)
     ```

================================================================================
5. SDK LAYER — INTEGRATION PATTERN
================================================================================

SDK provides user-facing versioning APIs:

Files to modify:
  ├─ chorais/sdk/envelopes.py
  ├─ chorais/sdk/hydration.py
  ├─ chorais/sdk/determinism.py
  └─ chorais/sdk/formatters.py

Versioning approach:
  ├─ Factory methods for v1 and v2 (create_profiling_v1, create_profiling_v2)
  ├─ Version negotiation in hydration
  ├─ Determinism checks are version-aware
  ├─ Formatters support v1 and v2
  └─ Migration helpers (migrate_envelope)

Implementation points:
  1. Versioned factory methods:
     ```python
     def create_profiling_v1(data):
         env = NatosEnvelope.create(...)
         env.set_version(1)
         return env
     
     def create_profiling_v2(data):
         env = NatosEnvelope.create(...)
         env.set_version(2)
         # Add v2-specific fields
         env.payload["v2_fields"] = {...}
         return env
     ```
  
  2. Migration helper:
     ```python
     def migrate_envelope(v1_env, target_version=2):
         v2_env = NatosEnvelope.create(
             ...v1_env fields...
         )
         v2_env.set_version(target_version)
         # Migrate fragments
         for name, frag in v1_env.fragments.items():
             v2_env.add_fragment(name, frag)
         return v2_env
     ```
  
  3. Versioned determinism check:
     ```python
     def verify_determinism(envelope, version=None):
         if version is None:
             version = envelope.get_version()
         
         if version == 2:
             return verify_determinism_v2(envelope)
         else:
             return verify_determinism_v1(envelope)
     ```

================================================================================
6. CLI LAYER — INTEGRATION PATTERN
================================================================================

CLI provides command-line versioning flags:

Files to modify:
  ├─ chorais/cli/main.py
  ├─ chorais/cli/output.py
  ├─ chorais/cli/text_formatters.py
  └─ chorais/cli/governance_utils.py

Versioning approach:
  ├─ --envelope-version flag (default=1)
  ├─ Version info shown in output
  ├─ Versioned formatting
  ├─ CLI hydration is version-aware
  └─ Governance commands support versioning

Implementation points:
  1. CLI flag:
     ```python
     @click.command()
     @click.option(
         '--envelope-version',
         type=int,
         default=1,
         help='Envelope version (1 or 2)'
     )
     def run(envelope_version):
         ctx = ExecutionContext(envelope_version=envelope_version)
         ...
     ```
  
  2. Versioned output formatting:
     ```python
     def format_output(envelope, format='json', version=None):
         if version is None:
             version = envelope.get_version()
         
         formatter = get_formatter(format, version)
         return formatter.format(envelope)
     ```
  
  3. CLI version display:
     ```python
     # Output includes version info
     {
         "envelope": {...},
         "metadata": {
             "version": 2,
             "version_info": "Envelope v2"
         }
     }
     ```

================================================================================
7. GOVERNANCE LAYER — INTEGRATION PATTERN
================================================================================

Governance enforces version-aware policies:

Files to modify:
  ├─ chorais/governance/drift.py
  ├─ chorais/governance/slo.py
  ├─ chorais/governance/compliance_report.py
  └─ chorais/governance/dashboard.py

Versioning approach:
  ├─ Drift detection includes version checks
  ├─ SLO rules are version-specific
  ├─ Compliance scoring includes version
  ├─ Dashboard shows version distribution
  └─ Nightly jobs track version status

Implementation points:
  1. Version compliance check:
     ```python
     def check_governance_version_compliance(envelope):
         version = envelope.get_version()
         
         # Check if version is deprecated
         deprecation = check_deprecation(envelope.envelope_type, version)
         if deprecation:
             return {
                 "compliant": False,
                 "reason": f"Version deprecated: {deprecation.reason}"
             }
         
         return {"compliant": True}
     ```
  
  2. Version-specific SLO:
     ```python
     class VersionedSLO:
         def check(self, envelope):
             version = envelope.get_version()
             rules = self.rules_for_version(version)
             return evaluate_rules(envelope, rules)
     ```
  
  3. Version compliance report:
     ```python
     def build_compliance_report():
         return {
             "total_envelopes": 1000,
             "v1_envelopes": 850,
             "v2_envelopes": 150,
             "v1_percentage": 85.0,
             "v2_percentage": 15.0,
             "migration_progress": "15% migrated to v2"
         }
     ```

================================================================================
8. OBSERVABILITY LAYER — INTEGRATION PATTERN
================================================================================

Observability visualizes version information:

Module to modify:
  └─ chorais/observability/* (all files)

Versioning approach:
  ├─ Determinism viz includes version info
  ├─ Lineage debugging shows versions
  ├─ Replay inspection tracks versions
  ├─ Distributed viz shows version mesh
  └─ Traces include version metadata

Implementation points:
  1. Version-aware determinism visualization:
     ```python
     def visualize_determinism(envelope):
         version = envelope.get_version()
         
         # Color code by version
         color = "green" if version == 2 else "gray"
         
         return {
             "envelope": envelope,
             "version": version,
             "version_color": color,
             "version_label": f"Envelope v{version}"
         }
     ```
  
  2. Lineage with versions:
     ```python
     def trace_lineage(execution):
         lineage = []
         for step in execution.steps:
             lineage.append({
                 "step": step.name,
                 "version": step.envelope.get_version(),
                 "version_label": f"v{step.envelope.get_version()}"
             })
         return lineage
     ```
  
  3. Distributed mesh visualization:
     ```python
     def visualize_mesh():
         return {
             "nodes": [
                 {
                     "node_id": "node_001",
                     "supported_versions": [1, 2],
                     "current_version": 1
                 },
                 ...
             ],
             "version_distribution": "85% v1, 15% v2"
         }
     ```

================================================================================
9. BACKWARD COMPATIBILITY GUARANTEE
================================================================================

All integrations maintain 100% backward compatibility:

✓ Default envelope_version = 1 everywhere
✓ All existing APIs still work unchanged
✓ v1 envelopes load/save normally
✓ v1 is still marked CURRENT (not deprecated)
✓ Version parameters optional (default to v1)
✓ Graceful fallback to v1 if v2 unavailable
✓ No breaking changes to any public API

Example:
```python
# Old code (still works)
envelope = create_profiling_envelope(data)
# Implicitly uses v1

# New code (with versioning)
envelope = create_profiling_envelope(data, version=2)
# Explicitly uses v2

# Both work seamlessly
```

================================================================================
10. TESTING STRATEGY
================================================================================

For each layer, implement:

Unit Tests:
  ├─ Version creation and tracking
  ├─ Version negotiation
  ├─ v1 vs v2 handling
  ├─ Backward compatibility
  └─ Version consistency validation

Integration Tests:
  ├─ Envelope layer with versioning
  ├─ Abyss storage versioning
  ├─ Runtime with versioned execution
  ├─ Mesh with version negotiation
  ├─ SDK with versioned APIs
  ├─ CLI with --envelope-version flag
  ├─ Governance with version checks
  └─ Observability with version display

End-to-End Tests:
  ├─ Full v1 flow unchanged
  ├─ Full v2 flow working
  ├─ Mixed v1/v2 operations
  ├─ Version fallback
  └─ Determinism verification

Determinism Tests:
  ├─ v1 determinism preserved
  ├─ v2 determinism verified
  ├─ Version negotiation deterministic
  ├─ Migration reproducible
  └─ Replay consistency

================================================================================
11. IMPLEMENTATION ROADMAP
================================================================================

Day 1: Envelope & Abyss Layers
  ├─ ✅ Modify natos_envelope.py (versioning fields/methods)
  ├─ ✅ Create versioning_enforcement.py
  ├─ ⏳ Update envelope_converters.py (3 files)
  ├─ ⏳ Update Abyss layer (3 files)
  └─ ⏳ Run envelope layer tests

Day 2: Runtime & Mesh Layers
  ├─ ⏳ Modify runtime layer (6 files)
  ├─ ⏳ Modify distributed mesh layer (7 files)
  └─ ⏳ Run runtime + mesh tests

Day 3: SDK, CLI, Governance
  ├─ ⏳ Modify SDK layer (4 files)
  ├─ ⏳ Modify CLI layer (4 files)
  ├─ ⏳ Modify governance layer (4 files)
  └─ ⏳ Run SDK/CLI/governance tests

Day 4: Observability & Final
  ├─ ⏳ Modify observability layer (N files)
  ├─ ⏳ Run comprehensive test suite
  ├─ ⏳ Generate diffs and summary
  └─ ⏳ Update session log

================================================================================
12. KEY FILES & INTEGRATION POINTS
================================================================================

Layer-by-layer file listing:

Envelope Layer (6 files):
  1. ✅ natos_envelope.py — Version fields/methods
  2. ✅ versioning_enforcement.py — Core enforcement
  3. ⏳ envelope_converters.py — Versioned conversion
  4. ⏳ envelope_converters_abyss.py — Versioned Abyss conversion
  5. ⏳ hydration.py — Versioned hydration
  6. ⏳ streaming.py — Versioned streaming

Abyss Layer (3 files):
  1. ⏳ abyss.py — Versioned interface
  2. ⏳ abyss_store.py — Versioned storage
  3. ⏳ abyss_file.py — Versioned paths

Runtime Layer (6 files):
  1. ⏳ runtime.py — Versioned execution
  2. ⏳ node_executor.py — Versioned nodes
  3. ⏳ stage_coordinator.py — Versioned stages
  4. ⏳ factory.py — Versioned factories
  5. ⏳ pipeline.py — Versioned pipelines
  6. ⏳ replay_engine.py — Versioned replay

Distributed Mesh (7 files):
  1. ⏳ schema/versioning.py — Mesh versioning
  2. ⏳ schema/governance.py — Governance versioning
  3. ⏳ schema/endpoints.py — Endpoint versioning
  4. ⏳ schema/validator.py — Versioned validation
  5. ⏳ endpoints/governance.py — Governance endpoints
  6. ⏳ endpoints/execution.py — Execution endpoints
  7. ⏳ endpoints/routing.py — Versioned routing

SDK Layer (4 files):
  1. ⏳ sdk/envelopes.py — Versioned envelopes
  2. ⏳ sdk/hydration.py — Versioned hydration
  3. ⏳ sdk/determinism.py — Versioned determinism
  4. ⏳ sdk/formatters.py — Versioned formatters

CLI Layer (4 files):
  1. ⏳ cli/main.py — --envelope-version flag
  2. ⏳ cli/output.py — Versioned output
  3. ⏳ cli/text_formatters.py — Versioned formatting
  4. ⏳ cli/governance_utils.py — Versioned governance

Governance Layer (4 files):
  1. ⏳ governance/drift.py — Versioned drift
  2. ⏳ governance/slo.py — Versioned SLO
  3. ⏳ governance/compliance_report.py — Versioned compliance
  4. ⏳ governance/dashboard.py — Versioned dashboard

Observability Layer (N files):
  1. ⏳ observability/* — All visualization updates

Total: 34+ files, strategic integration patterns documented

================================================================================
END OF INTEGRATION GUIDE
================================================================================
