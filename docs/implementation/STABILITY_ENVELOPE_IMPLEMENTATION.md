"""Stability Envelope Specification - Implementation Guide

This document provides the complete implementation guide for the Stability Envelope
Specification V1.0.0 for Chorais Runtime CEIT-2.8.7.

## Overview

The Stability Envelope system ensures mesh-wide behavioral constraints across
all runtime subsystems by defining:

- Envelope bounds (min, target, max, tolerance) for each metric
- Performance profiles (Baseline, Optimized, Enterprise, Mission-Critical)
- Enforcement pipeline (collection → evaluation → classification → actions → provenance)
- Distributed synchronization and consistency
- SLO enforcement and violation handling
- Drift detection and recovery

## Architecture Components

### 1. Core Models (stability_envelope.py)

**EnvelopeValue**: Single metric with bounds and tolerance
- metric_name, unit, category
- min_bound, target_value, max_bound, tolerance
- evaluate(value) → (severity, explanation)

**SubsystemEnvelope**: Envelope for one subsystem
- subsystem, profile, metrics (dict of metric_name → EnvelopeValue)
- canonical_hash() for deterministic serialization

**StabilityEnvelope**: Complete runtime envelope
- version, profile, subsystem_envelopes
- sign(key) / verify_signature(key) for governance signing
- to_dict(include_signature) for deterministic JSON

**PerformanceProfile**: Named preset envelopes
- Baseline, Optimized, Enterprise, Mission-Critical
- Multipliers for latency, throughput, error rates

### 2. Enforcement Engine (stability_envelope_engine.py)

**EnvelopeBreach**: Documented breach record
- subsystem, metric_name, measured_value, severity
- envelope bounds at time of breach
- actions_triggered list

**EnvelopeEvaluationResult**: Evaluation outcome
- metrics_ok, metrics_warn, metrics_error, metrics_critical
- breaches list
- governance_escalated flag
- actions_triggered list

**StabilityEnvelopeEnforcementEngine**: Main enforcement coordinator
- 5-step pipeline:
  1. record_metric(subsystem, metric_name, value)
  2. evaluate_subsystem(subsystem, metrics) → EnvelopeEvaluationResult
  3. Automatic action triggering (emit_telemetry, escalate_to_governance, etc.)
  4. Breach history tracking
  5. Provenance recording

- register_action_handler(action_name, handler_fn) for custom actions
- enable_action() / disable_action() for action control

Example usage:
```python
from chorais.runtime import (
    create_default_stability_envelope,
    StabilityEnvelopeEnforcementEngine,
    SubsystemName,
)

# Create default envelope
envelope = create_default_stability_envelope()

# Create enforcement engine
engine = StabilityEnvelopeEnforcementEngine(envelope)

# Record metrics
engine.record_metrics(SubsystemName.ROUTING, {
    "routing_latency_p50": 25.0,
    "routing_latency_p99": 80.0,
    "routing_throughput": 1000.0,
})

# Evaluate against envelope
result = engine.evaluate_subsystem(
    SubsystemName.ROUTING,
    {
        "routing_latency_p50": 25.0,
        "routing_latency_p99": 80.0,
        "routing_throughput": 1000.0,
    }
)

# Check for breaches
if result.has_critical:
    print(f"Critical breach: {result.breaches[0].explanation}")
```

### 3. Registry Integration (stability_envelope_registry.py)

**StabilityEnvelopeRegistryEntry**: Registry object
- category="STABILITY_ENVELOPE", namespace="runtime", registry_id="stability_envelope"
- version (semver), envelope payload
- governance_issuer, governance_approver
- precedence_layer, precedence_rank (for override resolution)
- provenance_chain_id, provenance_modification_events
- Follows canonical registry invariants (INV-1 through INV-25)

**StabilityEnvelopeRegistryStore**: In-memory registry
- register_entry(entry) - with invariant validation
- get_current_entry() - returns highest precedence active version
- get_entry_by_version(version) - specific version lookup
- validate_consistency() - checks all invariants
- list_all_versions() - version history

Example usage:
```python
from chorais.runtime import (
    StabilityEnvelopeRegistryEntry,
    StabilityEnvelopeRegistryStore,
    create_default_stability_envelope,
)

# Create entry
entry = StabilityEnvelopeRegistryEntry(
    version="1.0.0",
    envelope=create_default_stability_envelope(),
    governance_issuer="governance/admin",
    audit_created_by="user@org",
)

# Sign entry
signing_key = "governance-signing-key"
signed_entry = entry.sign(signing_key, key_id="governance/key1")

# Register in store
store = StabilityEnvelopeRegistryStore()
store.register_entry(signed_entry)

# Retrieve current version
current = store.get_current_entry()
```

### 4. Distributed Propagation (stability_envelope_propagation.py)

**DistributedEnvelopeSnapshot**: Per-node envelope state
- node_id, partition_id
- envelope_version, envelope_hash
- subsystem_hashes (for value drift detection)
- propagation_latency_ms

**DistributedEnvelopePropagator**: Propagation coordinator
- set_current_envelope(envelope) - set target version
- record_node_envelope(snapshot) - receive node state
- detect_version_mismatches() → List[EnvelopeVersionMismatch]
- detect_value_mismatches() → List[EnvelopeValueMismatch]
- check_consistency() → EnvelopeConsistencyCheckResult
- resolve_version_conflict(strategy) - resolve conflicts ("highest", "newest", "governance")
- wait_for_convergence(timeout_seconds) → bool - block until converged

Example usage:
```python
from chorais.distributed import (
    DistributedEnvelopeSnapshot,
    DistributedEnvelopePropagator,
)

propagator = DistributedEnvelopePropagator(
    partition_id="partition-1",
    local_node_id="node-1",
)

# Set target envelope
from chorais.runtime import create_default_stability_envelope
propagator.set_current_envelope(create_default_stability_envelope())

# Record node states
propagator.record_node_envelope(
    DistributedEnvelopeSnapshot(
        node_id="node-2",
        partition_id="partition-1",
        envelope_version="1.0.0",
    )
)

# Check consistency
result = propagator.check_consistency()
print(f"All consistent: {result.all_consistent}")
print(f"Convergence time: {result.convergence_time_seconds}s")

# Wait for convergence
converged = propagator.wait_for_convergence(timeout_seconds=30.0)
```

### 5. Drift Detection (stability_envelope_drift_detection.py)

**DriftDetectionResult**: Detected drift record
- subsystem, drift_type, severity
- measured_value, observed_values (per node)
- variance, envelope_tolerance
- tolerance_exceeded, self_healing, requires_governance

**Detectors**:
- SchemaVersionDriftDetector - version skew across nodes
- RoutingPlanDriftDetector - routing plan divergence
- CertificationDriftDetector - cert state divergence
- ProvenanceDriftDetector - event ordering drift
- FastlaneDriftDetector - cache coherence drift
- DistributedConsistencyDriftDetector - clock skew and consistency

**DriftDetectionCoordinator**: Runs all detectors
- detect_all(subsystem_observations) → List[DriftDetectionResult]
- get_detector(subsystem) → DriftDetector
- get_total_drift_stats() - aggregated stats

Example usage:
```python
from chorais.runtime import (
    DriftDetectionCoordinator,
    DriftSeverity,
)

coordinator = DriftDetectionCoordinator()

# Detect all drifts
drifts = coordinator.detect_all({
    "schema": {
        "node-1": "1.0.0",
        "node-2": "1.0.1",  # Version skew!
    },
    "routing": {
        "node-1": "abc123hash",
        "node-2": "def456hash",  # Plan divergence!
    },
})

for drift in drifts:
    if drift.severity == DriftSeverity.CRITICAL:
        print(f"CRITICAL: {drift.subsystem} - {drift.metric_name}")
        if drift.requires_governance:
            print("  → Escalate to governance")
```

### 6. SLO Enforcement (stability_envelope_slo_enforcement.py)

**SLODefinition**: SLO target
- subsystem, metric_name
- threshold_type (PERCENTILE, AVERAGE, MAXIMUM, MINIMUM)
- threshold_value, unit
- window_seconds (measurement window)
- allowed_violation_rate (tolerance)
- violation_requires_escalation (governance flag)
- slo_tier (standard, premium, critical)

**SLOViolation**: Detected violation
- subsystem, metric_name
- measured_value, threshold_value, violation_amount
- severity (INFORMATIONAL, WARNING, ERROR, CRITICAL)
- violation_rate (violations in window)
- governance_escalated, escalation_reason
- resolved, resolution_timestamp

**SLOEnforcer**: Monitors and enforces SLOs
- register_slo(slo) - add SLO
- record_measurement(subsystem, metric_name, value) → Optional[SLOViolation]
- register_escalation_handler(handler) - custom escalation
- get_slo_compliance(subsystem) - compliance for subsystem
- get_overall_slo_compliance() - overall stats
- export_slo_report() - comprehensive report

Example usage:
```python
from chorais.runtime import (
    SLOEnforcer,
    SLODefinition,
    SLOThresholdType,
    create_default_slos,
)

enforcer = SLOEnforcer()

# Register default SLOs
for slo in create_default_slos():
    enforcer.register_slo(slo)

# Custom escalation handler
def handle_escalation(violation):
    print(f"ESCALATE: {violation.subsystem}.{violation.metric_name}")
    # Send alert, trigger incident, etc.

enforcer.register_escalation_handler(handle_escalation)

# Record measurements
for value in routing_latencies:
    violation = enforcer.record_measurement(
        "routing",
        "routing_latency_p99",
        value
    )
    if violation:
        print(f"SLO violation: {violation.severity.value}")

# Get compliance report
compliance = enforcer.get_overall_slo_compliance()
print(f"Overall compliance: {compliance['overall_compliance']:.1%}")
```

## Integration Patterns

### Pattern 1: Subsystem Integration

Integrate envelope enforcement into subsystem (e.g., routing):

```python
class RoutingSubsystem:
    def __init__(self):
        self.envelope_engine = StabilityEnvelopeEnforcementEngine(
            create_default_stability_envelope()
        )
        
        # Register action to adjust scorer when envelope violated
        self.envelope_engine.register_action_handler(
            "degrade_routing",
            self._degrade_routing_scorer,
        )
    
    def _degrade_routing_scorer(self, breach: EnvelopeBreach):
        """Degrade routing scorer on latency breach."""
        self.scorer.apply_latency_penalty(
            penalty_factor=0.5 + (breach.measured_value / breach.max_bound)
        )
    
    def execute_routing_decision(self, request):
        # Record latency metric
        start = time.time()
        plan = self.planner.create_plan(request)
        latency = (time.time() - start) * 1000
        
        self.envelope_engine.record_metric(
            SubsystemName.ROUTING,
            "routing_latency_p99",
            latency
        )
        
        # Evaluate envelope
        result = self.envelope_engine.evaluate_subsystem(
            SubsystemName.ROUTING,
            {"routing_latency_p99": latency}
        )
        
        if result.has_critical:
            self.logger.error(f"Routing envelope breach: {result.breaches[0]}")
            # Recovery action already triggered via action handlers
        
        return plan
```

### Pattern 2: Distributed Synchronization

Sync envelope across partitions:

```python
class MeshCoordinator:
    def __init__(self, partition_id, node_id):
        self.propagator = DistributedEnvelopePropagator(partition_id, node_id)
        self.slo_enforcer = SLOEnforcer()
        for slo in create_default_slos():
            self.slo_enforcer.register_slo(slo)
    
    async def sync_envelope(self, new_envelope):
        """Synchronize new envelope across partition."""
        self.propagator.set_current_envelope(new_envelope)
        
        # Broadcast to all nodes and collect snapshots
        snapshots = await self._collect_node_snapshots()
        for snapshot in snapshots:
            self.propagator.record_node_envelope(snapshot)
        
        # Wait for convergence
        if not self.propagator.wait_for_convergence(timeout_seconds=30.0):
            self.logger.warning("Envelope convergence timeout")
            return False
        
        # Check consistency
        result = self.propagator.check_consistency()
        if not result.all_consistent:
            for mismatch in result.version_mismatches:
                self.logger.error(f"Version mismatch: {mismatch}")
                # Trigger resolution
                self.propagator.resolve_version_conflict("highest")
        
        return True
    
    async def collect_node_snapshots(self):
        """Collect envelope snapshots from all nodes."""
        snapshots = []
        for node in self.mesh_nodes:
            snapshot = await node.get_envelope_snapshot()
            snapshots.append(snapshot)
        return snapshots
```

### Pattern 3: Governance Integration

Escalate critical breaches to governance:

```python
class GovernanceIntegration:
    def __init__(self, enforcer: StabilityEnvelopeEnforcementEngine):
        self.enforcer = enforcer
        self.enforcer.register_action_handler(
            "escalate_to_governance",
            self._escalate_breach,
        )
    
    def _escalate_breach(self, breach: EnvelopeBreach):
        """Escalate breach to governance."""
        policy_decision = self.governance.evaluate_policy(
            policy_name="stability_envelope_breach",
            context={
                "subsystem": breach.subsystem,
                "metric": breach.metric_name,
                "measured_value": breach.measured_value,
                "max_bound": breach.max_bound,
            }
        )
        
        if policy_decision.requires_escalation:
            self.governance.create_incident(
                title=f"Stability Envelope Breach: {breach.subsystem}.{breach.metric_name}",
                severity="high" if breach.severity == EnvelopeBreachSeverity.ERROR else "critical",
                auto_remediation=policy_decision.auto_remediate,
            )
```

## Testing

Run the comprehensive test suite:

```bash
pytest tests/unit/test_stability_envelope_x27.py -v

# Run specific test class
pytest tests/unit/test_stability_envelope_x27.py::TestEnforcementEngine -v

# Run with coverage
pytest tests/unit/test_stability_envelope_x27.py --cov=chorais.runtime --cov-report=html
```

## Observability & Monitoring

Export metrics and logs:

```python
# Get breach statistics
stats = engine.get_breach_stats()
logger.info(f"Breaches: {stats['total_breaches']} (critical={stats['critical']})")

# Get evaluation statistics
eval_stats = engine.get_evaluation_stats()
logger.info(f"Success rate: {eval_stats['success_rate']:.1%}")

# Export full report
report = engine.export_evaluation_results()
metrics.export_json("envelope_report.json", report)

# SLO compliance
compliance = slo_enforcer.get_overall_slo_compliance()
logger.info(f"SLO compliance: {compliance['overall_compliance']:.1%}")

# Drift statistics
drift_stats = coordinator.get_total_drift_stats()
logger.warning(f"Drifts detected: {drift_stats['total_drifts']}")
```

## Configuration & Customization

Override default envelopes:

```python
from chorais.runtime import PerformanceProfileType

# Create custom profile
optimized_profile = PerformanceProfileType.OPTIMIZED

# Create envelope with custom profile
env = create_default_stability_envelope(profile=optimized_profile)

# Customize individual envelope values
routing_env = env.get_subsystem_envelope(SubsystemName.ROUTING)
custom_metric = EnvelopeValue(
    metric_name="routing_latency_p99",
    unit="ms",
    category=MetricCategory.LATENCY,
    min_bound=20.0,
    target_value=100.0,  # Increased from 80.0
    max_bound=600.0,  # Increased from 500.0
    tolerance=75.0,
)
```

## References

- Specification: docs/spec/runtime/stability-envelope-spec.md
- Registry Invariants: docs/spec/registry/canonical-registry-invariants.md
- Distributed Consistency: docs/spec/runtime/distributed-consistency-spec.md
- Drift Detection: docs/spec/runtime/drift-detection-framework.md
- SLO Enforcement: docs/spec/runtime/slo-definition-and-enforcement.md

"""
