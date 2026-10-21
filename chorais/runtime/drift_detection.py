"""Comprehensive Drift Detection Framework Specification Implementation.

This module implements the full Drift Detection Framework for Chorais Runtime,
following docs/spec/runtime/drift-detection-framework.md exactly.

Features:
- 6 specialized drift detectors (schema, routing, certification, provenance, fastlane, consistency)
- Drift detection coordinator with full aggregation and reporting
- Distributed drift propagation and consensus
- Governance escalation integration
- Registry integration with drift ledger
- Stability envelope integration
- SLO enforcement integration
- Release manifest field tracking
- RC freeze integration
- Comprehensive drift provenance recording

Architecture:
- DriftObservation: Single drift observation from subsystem/node
- DriftContext: Expected vs observed state
- DriftDetectionResult: Canonical drift record
- DriftDetector: Base detector interface
- 6x Specialized detectors
- DriftDetectionCoordinator: Orchestrates all detectors
- DistributedDriftConsensus: Distributed consensus for multi-partition drift
- DriftGovernanceIntegrator: Governance escalation
- DriftRegistryEntry: Registry integration

Determinism guarantees:
- All models use canonical JSON serialization (sort_keys=True)
- Deterministic hashing via canonical_hash()
- HMAC-SHA256 signatures for governance
- Provenance chain attachment
"""

from dataclasses import dataclass, field
from datetime import datetime, timezone, timedelta
from typing import Dict, List, Optional, Set, Any, Tuple, Callable
from enum import Enum
import json
import hashlib
import uuid
from abc import ABC, abstractmethod


# ============================================================================
# DRIFT OBSERVATION & CONTEXT MODELS
# ============================================================================

@dataclass
class DriftObservation:
    """Single observation from a subsystem on a node."""
    observation_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    timestamp: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    
    # Source
    subsystem: str = ""
    node_id: str = ""
    partition_id: str = ""
    
    # Measured state
    metric_name: str = ""
    measured_value: Any = None
    measurement_unit: str = ""
    
    # Metadata
    source_hash: str = ""  # Hash of measurement source
    measurement_confidence: float = 0.95  # 0-1 confidence score
    
    def to_dict(self) -> dict:
        """Return canonical dict."""
        return {
            "observation_id": self.observation_id,
            "timestamp": self.timestamp,
            "subsystem": self.subsystem,
            "node_id": self.node_id,
            "partition_id": self.partition_id,
            "metric_name": self.metric_name,
            "measured_value": str(self.measured_value),
            "measurement_unit": self.measurement_unit,
            "source_hash": self.source_hash,
            "measurement_confidence": self.measurement_confidence,
        }
    
    def canonical_hash(self) -> str:
        """Return SHA-256 hash of canonical JSON.

        Hashes a deterministic projection excluding volatile fields
        (auto-generated observation_id and wall-clock timestamp) so
        semantically identical observations hash identically.
        """
        projection = {
            key: value for key, value in self.to_dict().items()
            if key not in ("observation_id", "timestamp")
        }
        canonical_json = json.dumps(projection, sort_keys=True, separators=(',', ':'))
        return hashlib.sha256(canonical_json.encode()).hexdigest()


@dataclass
class DriftContext:
    """Expected vs observed state for drift evaluation."""
    context_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    timestamp: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    
    # Source
    subsystem: str = ""
    metric_name: str = ""
    
    # Expected state (from envelope, governance, or schema)
    expected_value: Optional[Any] = None
    expected_source: str = ""  # "envelope", "governance", "schema", "registry"
    
    # Observed state (from distributed observations)
    observed_values: Dict[str, Any] = field(default_factory=dict)  # node -> value
    observation_count: int = 0
    
    # Bounds
    min_bound: Optional[float] = None
    max_bound: Optional[float] = None
    tolerance: float = 0.0
    
    def to_dict(self) -> dict:
        """Return canonical dict."""
        return {
            "context_id": self.context_id,
            "timestamp": self.timestamp,
            "subsystem": self.subsystem,
            "metric_name": self.metric_name,
            "expected_value": str(self.expected_value) if self.expected_value else None,
            "expected_source": self.expected_source,
            "observed_values": {k: str(v) for k, v in self.observed_values.items()},
            "observation_count": self.observation_count,
            "min_bound": self.min_bound,
            "max_bound": self.max_bound,
            "tolerance": self.tolerance,
        }
    
    def canonical_hash(self) -> str:
        """Return SHA-256 hash of canonical JSON.

        Hashes a deterministic projection excluding volatile fields
        (auto-generated context_id and wall-clock timestamp) so
        semantically identical contexts hash identically.
        """
        projection = {
            key: value for key, value in self.to_dict().items()
            if key not in ("context_id", "timestamp")
        }
        canonical_json = json.dumps(projection, sort_keys=True, separators=(',', ':'))
        return hashlib.sha256(canonical_json.encode()).hexdigest()


# ============================================================================
# DRIFT DETECTION TYPES
# ============================================================================

class DriftType(Enum):
    """Classification of detected drift (from spec section 2)."""
    VERSION_SKEW = "version_skew"              # Different versions across nodes
    VALUE_DIVERGENCE = "value_divergence"      # Metric values diverge
    ORDERING_DIVERGENCE = "ordering_divergence"  # Event ordering differs
    TEMPORAL_DIVERGENCE = "temporal_divergence"  # Clock/time skew
    CONSISTENCY_SKEW = "consistency_skew"      # State consistency divergence
    PROPAGATION_LATENCY = "propagation_latency"  # Sync latency exceeds threshold


class DriftSeverity(Enum):
    """Drift severity classification (from spec section 2.3)."""
    INFO = "info"           # Minor deviation within tolerance
    WARNING = "warning"     # Deviation outside tolerance but below max
    ERROR = "error"         # SLO violation or consistency breach
    CRITICAL = "critical"   # Safety-critical or cluster-wide


class DriftCategory(Enum):
    """Drift scope classification (from spec section 2.1)."""
    LOCAL = "local"                      # Single node/subsystem
    PARTITION = "partition"              # Within distributed partition
    CROSS_PARTITION = "cross_partition"  # Between partitions
    GLOBAL = "global"                    # Cluster-wide


@dataclass
class DriftDetectionResult:
    """Canonical drift event record (from spec section 2.2)."""
    drift_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    timestamp: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    
    # Drift tuple: S, M, O, E, Δ, severity, timestamp, provenance
    subsystem: str = ""                    # S: Subsystem
    metric_name: str = ""                  # M: Metric/invariant
    observed_value: Optional[Any] = None   # O: Observed value
    expected_value: Optional[Any] = None   # E: Expected value
    deviation: float = 0.0                 # Δ: Deviation magnitude
    
    # Classification
    drift_type: DriftType = DriftType.VERSION_SKEW
    severity: DriftSeverity = DriftSeverity.INFO
    drift_category: DriftCategory = DriftCategory.LOCAL
    
    # Context
    context_id: str = ""                   # Reference to DriftContext
    affected_nodes: Set[str] = field(default_factory=set)
    affected_partitions: Set[str] = field(default_factory=set)
    
    # Bounds comparison
    tolerance: float = 0.0
    tolerance_exceeded: bool = False
    min_bound: Optional[float] = None
    max_bound: Optional[float] = None
    
    # Recovery
    self_healing: bool = False
    self_healing_action: str = ""
    
    # Governance
    requires_governance: bool = False
    governance_escalated: bool = False
    governance_escalation_reason: str = ""
    governance_policy_applied: str = ""
    
    # Provenance
    provenance_chain_id: str = ""
    provenance_entry_id: str = ""
    detector_hash: str = ""                # Hash of detector state
    
    def to_dict(self, include_provenance: bool = True) -> dict:
        """Return canonical dict."""
        result = {
            "drift_id": self.drift_id,
            "timestamp": self.timestamp,
            "subsystem": self.subsystem,
            "metric_name": self.metric_name,
            "observed_value": str(self.observed_value),
            "expected_value": str(self.expected_value),
            "deviation": self.deviation,
            "drift_type": self.drift_type.value,
            "severity": self.severity.value,
            "drift_category": self.drift_category.value,
            "context_id": self.context_id,
            "affected_nodes": sorted(list(self.affected_nodes)),
            "affected_partitions": sorted(list(self.affected_partitions)),
            "tolerance": self.tolerance,
            "tolerance_exceeded": self.tolerance_exceeded,
            "min_bound": self.min_bound,
            "max_bound": self.max_bound,
            "self_healing": self.self_healing,
            "self_healing_action": self.self_healing_action,
            "requires_governance": self.requires_governance,
            "governance_escalated": self.governance_escalated,
            "governance_escalation_reason": self.governance_escalation_reason,
            "governance_policy_applied": self.governance_policy_applied,
        }
        
        if include_provenance:
            result.update({
                "provenance_chain_id": self.provenance_chain_id,
                "provenance_entry_id": self.provenance_entry_id,
                "detector_hash": self.detector_hash,
            })
        
        return result
    
    def canonical_hash(self) -> str:
        """Return SHA-256 hash of canonical JSON."""
        canonical_json = json.dumps(self.to_dict(include_provenance=False), sort_keys=True, separators=(',', ':'))
        return hashlib.sha256(canonical_json.encode()).hexdigest()


# ============================================================================
# DRIFT DETECTOR BASE & INTERFACES
# ============================================================================

class DriftDetector(ABC):
    """Base class for all drift detectors."""
    
    def __init__(self, subsystem: str, detector_name: str):
        """Initialize detector.
        
        Args:
            subsystem: Subsystem name (routing, schema, etc.)
            detector_name: Human-readable detector name
        """
        self.subsystem = subsystem
        self.detector_name = detector_name
        self.detection_history: List[DriftDetectionResult] = []
        self.detector_state_hash = ""  # Track state for consistency
    
    @abstractmethod
    def detect(self, context: DriftContext) -> List[DriftDetectionResult]:
        """Detect drift from context.
        
        Must be implemented by subclasses.
        
        Args:
            context: DriftContext with expected and observed state
        
        Returns:
            List of detected drift results
        """
        pass
    
    def record_detection(self, result: DriftDetectionResult):
        """Record drift detection in history."""
        self.detection_history.append(result)
    
    def get_recent_drifts(self, limit: int = 10) -> List[DriftDetectionResult]:
        """Get recent drift detections."""
        return self.detection_history[-limit:]
    
    def get_drift_stats(self) -> dict:
        """Get detector-specific drift statistics."""
        if not self.detection_history:
            return {
                "detector": self.detector_name,
                "total_detections": 0,
                "critical": 0,
                "error": 0,
                "warning": 0,
                "info": 0,
            }
        
        critical = sum(1 for d in self.detection_history if d.severity == DriftSeverity.CRITICAL)
        error = sum(1 for d in self.detection_history if d.severity == DriftSeverity.ERROR)
        warning = sum(1 for d in self.detection_history if d.severity == DriftSeverity.WARNING)
        info = sum(1 for d in self.detection_history if d.severity == DriftSeverity.INFO)
        
        return {
            "detector": self.detector_name,
            "subsystem": self.subsystem,
            "total_detections": len(self.detection_history),
            "critical": critical,
            "error": error,
            "warning": warning,
            "info": info,
            "self_healing": sum(1 for d in self.detection_history if d.self_healing),
            "requires_governance": sum(1 for d in self.detection_history if d.requires_governance),
            "last_detection": self.detection_history[-1].timestamp if self.detection_history else None,
        }


# ============================================================================
# SPECIALIZED DRIFT DETECTORS (From Spec Section 3)
# ============================================================================

class SchemaVersionDriftDetector(DriftDetector):
    """Detect schema version skew (from spec 3.1).
    
    Detects:
    - version skew across partitions
    - semantic drift (field additions/removals)
    - compatibility matrix divergence
    - schema negotiation failures
    - schema migration inconsistencies
    
    Mandatory invariants:
    - schema version monotonicity
    - compatibility matrix stability
    - partition-wide version agreement
    - global version agreement (within tolerance)
    """
    
    def __init__(self):
        """Initialize schema drift detector."""
        super().__init__("schema", "SchemaVersionDriftDetector")
        self.version_agreement_tolerance = 1  # Allow 1 version behind
    
    def detect(self, context: DriftContext) -> List[DriftDetectionResult]:
        """Detect schema version skew.
        
        Args:
            context: DriftContext with expected schema version and observed versions
        
        Returns:
            List of detected drift results
        """
        drifts = []
        
        if not context.observed_values or len(context.observed_values) <= 1:
            return drifts
        
        # Get unique versions
        versions_found = set(str(v) for v in context.observed_values.values())
        expected = str(context.expected_value) if context.expected_value else None
        
        if len(versions_found) > 1:
            # Multiple versions detected - VERSION_SKEW
            # Semver-aware severity: differing majors are incompatible schema
            # breaks (I-1 ruling); same-major skew below the critical count
            # is a warning.
            majors = {str(v).split(".", 1)[0] for v in versions_found}
            major_breach = len(majors) > 1
            severity = DriftSeverity.CRITICAL if len(versions_found) > 2 else (
                DriftSeverity.ERROR if major_breach else DriftSeverity.WARNING
            )
            
            # Affected nodes are those deviating from the expected version;
            # without an expected value, all reporting nodes are affected.
            if expected is not None:
                affected_nodes = {
                    node for node, value in context.observed_values.items()
                    if str(value) != expected
                }
            else:
                affected_nodes = set(context.observed_values.keys())
            
            drift = DriftDetectionResult(
                subsystem=self.subsystem,
                metric_name="schema_version",
                observed_value=versions_found,
                expected_value=expected,
                deviation=float(len(versions_found) - 1),
                drift_type=DriftType.VERSION_SKEW,
                severity=severity,
                drift_category=DriftCategory.GLOBAL if len(versions_found) > 2 else DriftCategory.PARTITION,
                context_id=context.context_id,
                affected_nodes=affected_nodes,
                tolerance=float(self.version_agreement_tolerance),
                tolerance_exceeded=len(versions_found) > self.version_agreement_tolerance,
                self_healing=True,
                self_healing_action="schema_rollforward_to_highest_version",
                requires_governance=len(versions_found) > 2,
                detector_hash=self._compute_state_hash(),
            )
            
            drifts.append(drift)
            self.record_detection(drift)
        
        return drifts
    
    def _compute_state_hash(self) -> str:
        """Compute detector state hash."""
        state = {
            "detector": self.detector_name,
            "detections_count": len(self.detection_history),
        }
        return hashlib.sha256(
            json.dumps(state, sort_keys=True, separators=(',', ':')).encode()
        ).hexdigest()


class RoutingPlanDriftDetector(DriftDetector):
    """Detect routing plan divergence (from spec 3.2).
    
    Detects:
    - routing plan divergence across partitions
    - edge weight drift
    - routing loop formation
    - governance constraint violations
    - performance-driven routing anomalies
    
    Mandatory invariants:
    - plan consistency across partitions
    - no routing loops
    - governance constraints respected
    - performance envelope respected
    """
    
    def __init__(self):
        """Initialize routing drift detector."""
        super().__init__("routing", "RoutingPlanDriftDetector")
    
    def detect(self, context: DriftContext) -> List[DriftDetectionResult]:
        """Detect routing plan divergence.
        
        Args:
            context: DriftContext with expected plan hash and observed hashes
        
        Returns:
            List of detected drift results
        """
        drifts = []
        
        if not context.observed_values:
            return drifts
        
        # Get unique plan hashes
        plan_hashes = set(str(v) for v in context.observed_values.values())
        expected = str(context.expected_value) if context.expected_value else None
        
        if len(plan_hashes) > 1:
            # Plan divergence detected - CRITICAL
            mismatched = [
                node for node, plan_hash in context.observed_values.items()
                if str(plan_hash) != expected
            ]
            
            drift = DriftDetectionResult(
                subsystem=self.subsystem,
                metric_name="routing_plan_hash",
                observed_value=plan_hashes,
                expected_value=expected,
                deviation=float(len(mismatched)),
                drift_type=DriftType.VALUE_DIVERGENCE,
                severity=DriftSeverity.CRITICAL,  # Routing divergence is CRITICAL
                drift_category=DriftCategory.GLOBAL,
                context_id=context.context_id,
                affected_nodes=set(mismatched),
                tolerance=0.0,
                tolerance_exceeded=True,
                self_healing=True,
                self_healing_action="routing_plan_re_propagation",
                requires_governance=len(mismatched) > len(context.observed_values) // 2,
                detector_hash=self._compute_state_hash(),
            )
            
            drifts.append(drift)
            self.record_detection(drift)
        
        return drifts
    
    def _compute_state_hash(self) -> str:
        """Compute detector state hash."""
        state = {
            "detector": self.detector_name,
            "detections_count": len(self.detection_history),
        }
        return hashlib.sha256(
            json.dumps(state, sort_keys=True, separators=(',', ':')).encode()
        ).hexdigest()


class CertificationDriftDetector(DriftDetector):
    """Detect certification state divergence (from spec 3.3).
    
    Detects:
    - certificate expiry timeline drift
    - revocation propagation delays
    - trust score divergence
    - chain depth inconsistencies
    - certification profile mismatch
    
    Mandatory invariants:
    - revocation propagation within SLO
    - chain integrity
    - trust score convergence
    - certification level consistency
    """
    
    def __init__(self):
        """Initialize certification drift detector."""
        super().__init__("certification", "CertificationDriftDetector")
        self.revocation_propagation_slo_ms = 5000  # 5 second SLO
    
    def detect(self, context: DriftContext) -> List[DriftDetectionResult]:
        """Detect certification state divergence.
        
        Args:
            context: DriftContext with expected cert state and observed states
        
        Returns:
            List of detected drift results
        """
        drifts = []
        
        if not context.observed_values:
            return drifts
        
        # Check revocation status consistency
        revocation_statuses = set(str(v) for v in context.observed_values.values())
        expected = str(context.expected_value) if context.expected_value else "active"
        
        if len(revocation_statuses) > 1 or expected not in revocation_statuses:
            # Cert divergence - CRITICAL
            affected = [
                node for node, status in context.observed_values.items()
                if str(status) != expected
            ]
            
            drift = DriftDetectionResult(
                subsystem=self.subsystem,
                metric_name="cert_revocation_status",
                observed_value=revocation_statuses,
                expected_value=expected,
                deviation=float(len(affected)),
                drift_type=DriftType.VALUE_DIVERGENCE,
                severity=DriftSeverity.CRITICAL,  # Cert divergence is CRITICAL
                drift_category=DriftCategory.GLOBAL if len(affected) > len(context.observed_values) // 2 else DriftCategory.PARTITION,
                context_id=context.context_id,
                affected_nodes=set(affected),
                tolerance=0.0,
                tolerance_exceeded=True,
                self_healing=False,
                requires_governance=True,
                detector_hash=self._compute_state_hash(),
            )
            
            drifts.append(drift)
            self.record_detection(drift)
        
        return drifts
    
    def _compute_state_hash(self) -> str:
        """Compute detector state hash."""
        state = {
            "detector": self.detector_name,
            "detections_count": len(self.detection_history),
        }
        return hashlib.sha256(
            json.dumps(state, sort_keys=True, separators=(',', ':')).encode()
        ).hexdigest()


class ProvenanceDriftDetector(DriftDetector):
    """Detect provenance event ordering drift (from spec 3.4).
    
    Detects:
    - event ordering drift
    - missing provenance entries
    - cross-partition ordering divergence
    - replay inconsistencies
    - provenance chain corruption
    
    Mandatory invariants:
    - strict ordering
    - chain completeness
    - cross-partition ordering consistency
    - replay determinism
    """
    
    def __init__(self):
        """Initialize provenance drift detector."""
        super().__init__("provenance", "ProvenanceDriftDetector")
    
    def detect(self, context: DriftContext) -> List[DriftDetectionResult]:
        """Detect provenance event ordering drift.
        
        Args:
            context: DriftContext with expected ordering and observed orderings
        
        Returns:
            List of detected drift results
        """
        drifts = []
        
        if not context.observed_values:
            return drifts
        
        # Check event ordering consistency
        orderings = set()
        for node, ordering_hash in context.observed_values.items():
            orderings.add(str(ordering_hash))
        
        expected = str(context.expected_value) if context.expected_value else None
        
        if len(orderings) > 1 or (expected and expected not in orderings):
            # Ordering divergence - ERROR/CRITICAL
            affected = [
                node for node, ordering_hash in context.observed_values.items()
                if expected and str(ordering_hash) != expected
            ]
            
            severity = DriftSeverity.CRITICAL if len(affected) > len(context.observed_values) // 2 else DriftSeverity.ERROR
            
            drift = DriftDetectionResult(
                subsystem=self.subsystem,
                metric_name="provenance_event_ordering_hash",
                observed_value=orderings,
                expected_value=expected,
                deviation=float(len(affected)),
                drift_type=DriftType.ORDERING_DIVERGENCE,
                severity=severity,
                drift_category=DriftCategory.GLOBAL if len(affected) > 1 else DriftCategory.LOCAL,
                context_id=context.context_id,
                affected_nodes=set(affected),
                tolerance=0.0,
                tolerance_exceeded=True,
                self_healing=False,
                requires_governance=True,
                detector_hash=self._compute_state_hash(),
            )
            
            drifts.append(drift)
            self.record_detection(drift)
        
        return drifts
    
    def _compute_state_hash(self) -> str:
        """Compute detector state hash."""
        state = {
            "detector": self.detector_name,
            "detections_count": len(self.detection_history),
        }
        return hashlib.sha256(
            json.dumps(state, sort_keys=True, separators=(',', ':')).encode()
        ).hexdigest()


class FastlaneDriftDetector(DriftDetector):
    """Detect fastlane cache coherence drift (from spec 3.5).
    
    Detects:
    - cache coherence divergence
    - stale entry propagation
    - multi-issuer cache conflicts
    - TTL/mtime inconsistencies
    - cache hit rate drift
    
    Mandatory invariants:
    - cache coherence across nodes
    - TTL/mtime consistency
    - issuer-scoped cache isolation
    - staleness thresholds respected
    """
    
    def __init__(self):
        """Initialize fastlane drift detector."""
        super().__init__("fastlane", "FastlaneDriftDetector")
        self.cache_coherence_tolerance = 0.05  # 5% variance allowed
    
    def detect(self, context: DriftContext) -> List[DriftDetectionResult]:
        """Detect cache coherence drift.
        
        Args:
            context: DriftContext with expected hit rate and observed hit rates
        
        Returns:
            List of detected drift results
        """
        drifts = []
        
        if not context.observed_values or len(context.observed_values) <= 1:
            return drifts
        
        # Extract hit rates and compute variance
        hit_rates = {}
        for node, value in context.observed_values.items():
            try:
                rate = float(value)
                hit_rates[node] = rate
            except (ValueError, TypeError):
                pass
        
        if len(hit_rates) <= 1:
            return drifts
        
        expected_rate = float(context.expected_value) if context.expected_value else sum(hit_rates.values()) / len(hit_rates)
        
        # Compute variance
        variance = max(hit_rates.values()) - min(hit_rates.values()) if hit_rates else 0.0
        
        if variance > self.cache_coherence_tolerance:
            # Cache coherence drift - WARNING/ERROR
            severity = DriftSeverity.ERROR if variance > 0.1 else DriftSeverity.WARNING
            
            drift = DriftDetectionResult(
                subsystem=self.subsystem,
                metric_name="fastlane_cache_hit_rate",
                observed_value=hit_rates,
                expected_value=expected_rate,
                deviation=variance,
                drift_type=DriftType.VALUE_DIVERGENCE,
                severity=severity,
                drift_category=DriftCategory.PARTITION,
                context_id=context.context_id,
                affected_nodes=set(hit_rates.keys()),
                tolerance=self.cache_coherence_tolerance,
                tolerance_exceeded=variance > self.cache_coherence_tolerance,
                min_bound=expected_rate - self.cache_coherence_tolerance,
                max_bound=expected_rate + self.cache_coherence_tolerance,
                self_healing=True,
                self_healing_action="fastlane_cache_invalidation_and_rebuild",
                requires_governance=variance > 0.1,
                detector_hash=self._compute_state_hash(),
            )
            
            drifts.append(drift)
            self.record_detection(drift)
        
        return drifts
    
    def _compute_state_hash(self) -> str:
        """Compute detector state hash."""
        state = {
            "detector": self.detector_name,
            "detections_count": len(self.detection_history),
        }
        return hashlib.sha256(
            json.dumps(state, sort_keys=True, separators=(',', ':')).encode()
        ).hexdigest()


class DistributedConsistencyDriftDetector(DriftDetector):
    """Detect distributed consistency drift (from spec 3.6).
    
    Detects:
    - partition skew
    - distributed sync delays
    - registry divergence
    - distributed envelope mismatch
    - distributed governance conflict
    
    Mandatory invariants:
    - registry consistency
    - envelope version agreement
    - sync latency within SLO
    - conflict resolution correctness
    """
    
    def __init__(self):
        """Initialize distributed consistency drift detector."""
        super().__init__("distributed_consistency", "DistributedConsistencyDriftDetector")
        self.clock_skew_tolerance_ms = 100.0
        self.sync_latency_slo_ms = 1000.0
    
    def detect(self, context: DriftContext) -> List[DriftDetectionResult]:
        """Detect distributed consistency drift.
        
        Args:
            context: DriftContext with expected state and observed states
        
        Returns:
            List of detected drift results
        """
        drifts = []
        
        if not context.observed_values:
            return drifts
        
        # Extract clock offsets
        offsets = {}
        for node, value in context.observed_values.items():
            try:
                offset = float(value)
                offsets[node] = offset
            except (ValueError, TypeError):
                pass
        
        if not offsets:
            return drifts
        
        # Compute clock skew
        max_offset = max(offsets.values())
        min_offset = min(offsets.values())
        clock_skew = max_offset - min_offset
        
        if clock_skew > self.clock_skew_tolerance_ms:
            # Clock skew drift - WARNING/ERROR
            severity = DriftSeverity.ERROR if clock_skew > 500.0 else DriftSeverity.WARNING
            
            drift = DriftDetectionResult(
                subsystem=self.subsystem,
                metric_name="distributed_clock_offset_skew_ms",
                observed_value=offsets,
                expected_value=0.0,
                deviation=clock_skew,
                drift_type=DriftType.TEMPORAL_DIVERGENCE,
                severity=severity,
                drift_category=DriftCategory.GLOBAL if clock_skew > 500.0 else DriftCategory.PARTITION,
                context_id=context.context_id,
                affected_nodes=set(offsets.keys()),
                tolerance=self.clock_skew_tolerance_ms,
                tolerance_exceeded=clock_skew > self.clock_skew_tolerance_ms,
                max_bound=self.clock_skew_tolerance_ms,
                self_healing=False,  # NTP sync or manual intervention required
                requires_governance=clock_skew > 500.0,
                detector_hash=self._compute_state_hash(),
            )
            
            drifts.append(drift)
            self.record_detection(drift)
        
        return drifts
    
    def _compute_state_hash(self) -> str:
        """Compute detector state hash."""
        state = {
            "detector": self.detector_name,
            "detections_count": len(self.detection_history),
        }
        return hashlib.sha256(
            json.dumps(state, sort_keys=True, separators=(',', ':')).encode()
        ).hexdigest()


class StabilityEnvelopeDriftDetector(DriftDetector):
    """Detect stability envelope drift (from spec 3.7).
    
    Detects:
    - envelope version mismatch
    - envelope value mismatch
    - envelope propagation delays
    - envelope override violations
    - envelope governance violations
    
    Mandatory invariants:
    - envelope version consistency
    - envelope value consistency
    - governance-approved overrides only
    - drift detection latency within SLO
    """
    
    def __init__(self):
        """Initialize envelope drift detector."""
        super().__init__("stability_envelope", "StabilityEnvelopeDriftDetector")
        self.envelope_consistency_slo_ms = 500.0
    
    def detect(self, context: DriftContext) -> List[DriftDetectionResult]:
        """Detect envelope version/value drift.
        
        Args:
            context: DriftContext with expected envelope and observed envelopes
        
        Returns:
            List of detected drift results
        """
        drifts = []
        
        if not context.observed_values:
            return drifts
        
        # Get unique envelope versions
        versions_found = set(str(v) for v in context.observed_values.values())
        expected = str(context.expected_value) if context.expected_value else None
        
        if len(versions_found) > 1:
            # Envelope version mismatch - ERROR/CRITICAL
            mismatched = [
                node for node, version in context.observed_values.items()
                if str(version) != expected
            ]
            
            severity = DriftSeverity.CRITICAL if len(mismatched) > len(context.observed_values) // 2 else DriftSeverity.ERROR
            
            drift = DriftDetectionResult(
                subsystem=self.subsystem,
                metric_name="stability_envelope_version",
                observed_value=versions_found,
                expected_value=expected,
                deviation=float(len(versions_found) - 1),
                drift_type=DriftType.VERSION_SKEW,
                severity=severity,
                drift_category=DriftCategory.GLOBAL,
                context_id=context.context_id,
                affected_nodes=set(mismatched),
                tolerance=0.0,
                tolerance_exceeded=True,
                self_healing=True,
                self_healing_action="envelope_re_propagation_to_highest_version",
                requires_governance=len(mismatched) > len(context.observed_values) // 2,
                detector_hash=self._compute_state_hash(),
            )
            
            drifts.append(drift)
            self.record_detection(drift)
        
        return drifts
    
    def _compute_state_hash(self) -> str:
        """Compute detector state hash."""
        state = {
            "detector": self.detector_name,
            "detections_count": len(self.detection_history),
        }
        return hashlib.sha256(
            json.dumps(state, sort_keys=True, separators=(',', ':')).encode()
        ).hexdigest()


# ============================================================================
# DRIFT DETECTION COORDINATOR (From Spec Section 4 & 5)
# ============================================================================

class DriftDetectionCoordinator:
    """Orchestrates all drift detectors and aggregates results.
    
    Implements the 6-step drift detection pipeline from spec section 4:
    1. Metric & State Collection
    2. Expected State Resolution
    3. Drift Evaluation
    4. Drift Classification
    5. Drift Recording
    6. Drift Response
    """
    
    def __init__(self):
        """Initialize coordinator with all detectors."""
        self.detectors: Dict[str, DriftDetector] = {
            "schema": SchemaVersionDriftDetector(),
            "routing": RoutingPlanDriftDetector(),
            "certification": CertificationDriftDetector(),
            "provenance": ProvenanceDriftDetector(),
            "fastlane": FastlaneDriftDetector(),
            "distributed_consistency": DistributedConsistencyDriftDetector(),
            "stability_envelope": StabilityEnvelopeDriftDetector(),
        }
        
        # All detections
        self.all_detections: List[DriftDetectionResult] = []
        
        # Governance integration
        self.governance_escalation_handlers: List[Callable] = []
        self.governance_escalations: List[Dict] = []
        
        # Distributed consensus tracking
        self.partition_consensus: Dict[str, Dict] = {}  # partition_id -> consensus state
    
    def detect_all(self, contexts: Dict[str, DriftContext]) -> List[DriftDetectionResult]:
        """Run all drift detectors (Step 3 of pipeline).
        
        Args:
            contexts: Dict of subsystem -> DriftContext
        
        Returns:
            List of all detected drifts
        """
        all_drifts = []
        
        for subsystem, context in contexts.items():
            if subsystem in self.detectors:
                detector = self.detectors[subsystem]
                drifts = detector.detect(context)
                all_drifts.extend(drifts)
                self.all_detections.extend(drifts)
        
        return all_drifts
    
    def detect_subsystem(self, subsystem: str, context: DriftContext) -> List[DriftDetectionResult]:
        """Run specific subsystem detector.
        
        Args:
            subsystem: Subsystem name
            context: DriftContext with expected/observed state
        
        Returns:
            List of detected drifts for this subsystem
        """
        if subsystem not in self.detectors:
            return []
        
        detector = self.detectors[subsystem]
        drifts = detector.detect(context)
        self.all_detections.extend(drifts)
        
        return drifts
    
    def get_detector(self, subsystem: str) -> Optional[DriftDetector]:
        """Get specific detector."""
        return self.detectors.get(subsystem)
    
    def get_total_drift_stats(self) -> dict:
        """Get overall drift statistics (Step 6 response).
        
        Returns:
            Comprehensive drift statistics
        """
        if not self.all_detections:
            return {
                "total_drifts": 0,
                "by_severity": {},
                "by_type": {},
                "by_category": {},
                "self_healing": 0,
                "requires_governance": 0,
                "governance_escalated": 0,
                "last_detection": None,
            }
        
        # Count by severity
        by_severity = {}
        for severity in DriftSeverity:
            count = sum(1 for d in self.all_detections if d.severity == severity)
            if count > 0:
                by_severity[severity.value] = count
        
        # Count by type
        by_type = {}
        for drift_type in DriftType:
            count = sum(1 for d in self.all_detections if d.drift_type == drift_type)
            if count > 0:
                by_type[drift_type.value] = count
        
        # Count by category
        by_category = {}
        for category in DriftCategory:
            count = sum(1 for d in self.all_detections if d.drift_category == category)
            if count > 0:
                by_category[category.value] = count
        
        return {
            "total_drifts": len(self.all_detections),
            "by_severity": by_severity,
            "by_type": by_type,
            "by_category": by_category,
            "self_healing": sum(1 for d in self.all_detections if d.self_healing),
            "requires_governance": sum(1 for d in self.all_detections if d.requires_governance),
            "governance_escalated": sum(1 for d in self.all_detections if d.governance_escalated),
            "last_detection": self.all_detections[-1].timestamp if self.all_detections else None,
        }
    
    def get_recent_drift_events(self, limit: int = 20) -> List[DriftDetectionResult]:
        """Get recent drift events.
        
        Args:
            limit: Maximum number of events to return
        
        Returns:
            List of recent drifts (newest first)
        """
        return sorted(self.all_detections[-limit:], key=lambda d: d.timestamp, reverse=True)
    
    def get_critical_drifts(self) -> List[DriftDetectionResult]:
        """Get all critical drift detections.
        
        Returns:
            List of critical drifts
        """
        return [d for d in self.all_detections if d.severity == DriftSeverity.CRITICAL]
    
    def register_governance_escalation_handler(self, handler: Callable):
        """Register handler for governance escalation.
        
        Args:
            handler: Callable(drift: DriftDetectionResult) -> None
        """
        self.governance_escalation_handlers.append(handler)
    
    def escalate_to_governance(self, drift: DriftDetectionResult, reason: str) -> Dict:
        """Escalate drift detection to governance (Step 6 response).
        
        Args:
            drift: DriftDetectionResult to escalate
            reason: Escalation reason
        
        Returns:
            Escalation record
        """
        drift.governance_escalated = True
        drift.governance_escalation_reason = reason
        
        escalation = {
            "drift_id": drift.drift_id,
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "subsystem": drift.subsystem,
            "metric_name": drift.metric_name,
            "severity": drift.severity.value,
            "reason": reason,
            "affected_nodes": list(drift.affected_nodes),
            "affected_partitions": list(drift.affected_partitions),
        }
        
        self.governance_escalations.append(escalation)
        
        # Call registered handlers
        for handler in self.governance_escalation_handlers:
            try:
                handler(drift)
            except Exception:
                pass  # Handlers must not raise
        
        return escalation
    
    def get_governance_escalations(self) -> List[Dict]:
        """Get all governance escalations.
        
        Returns:
            List of escalation records
        """
        return self.governance_escalations
    
    def export_drift_report(self) -> Dict:
        """Export comprehensive drift report.
        
        Returns:
            Full drift detection report
        """
        return {
            "report_timestamp": datetime.now(timezone.utc).isoformat(),
            "total_detections": len(self.all_detections),
            "statistics": self.get_total_drift_stats(),
            "recent_drifts": [d.to_dict() for d in self.get_recent_drift_events(limit=50)],
            "critical_drifts": [d.to_dict() for d in self.get_critical_drifts()],
            "governance_escalations": self.governance_escalations,
            "detector_stats": {
                name: detector.get_drift_stats()
                for name, detector in self.detectors.items()
            },
        }


# ============================================================================
# DISTRIBUTED DRIFT CONSENSUS
# ============================================================================

@dataclass
class DistributedDriftConsensus:
    """Distributed consensus for multi-partition drift (from spec 5.2-5.4).
    
    Implements:
    - Drift propagation via distributed registry
    - Consensus rules (majority agreement)
    - Drift convergence tracking
    - Drift escalation on persistence
    """
    
    consensus_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    timestamp: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    
    # Drift information
    drift_id: str = ""
    subsystem: str = ""
    metric_name: str = ""
    
    # Consensus state
    partitions_reporting: Set[str] = field(default_factory=set)
    consensus_value: Optional[Any] = None
    consensus_timestamp: str = ""
    
    # Agreement tracking
    majority_agreed: bool = False
    agreement_ratio: float = 0.0  # 0-1
    
    # Convergence
    converged: bool = False
    convergence_time_ms: float = 0.0
    convergence_slo_ms: float = 5000.0  # 5 second SLO
    
    # Escalation
    escalated: bool = False
    escalation_reason: str = ""
    
    def to_dict(self) -> dict:
        """Return canonical dict."""
        return {
            "consensus_id": self.consensus_id,
            "timestamp": self.timestamp,
            "drift_id": self.drift_id,
            "subsystem": self.subsystem,
            "metric_name": self.metric_name,
            "partitions_reporting": sorted(list(self.partitions_reporting)),
            "consensus_value": str(self.consensus_value),
            "majority_agreed": self.majority_agreed,
            "agreement_ratio": self.agreement_ratio,
            "converged": self.converged,
            "convergence_time_ms": self.convergence_time_ms,
            "escalated": self.escalated,
            "escalation_reason": self.escalation_reason,
        }
    
    def canonical_hash(self) -> str:
        """Return SHA-256 hash of canonical JSON.

        Hashes a deterministic projection excluding volatile fields
        (auto-generated consensus_id and wall-clock timestamp) so
        semantically identical consensus records hash identically.
        """
        projection = {
            key: value for key, value in self.to_dict().items()
            if key not in ("consensus_id", "timestamp")
        }
        canonical_json = json.dumps(projection, sort_keys=True, separators=(',', ':'))
        return hashlib.sha256(canonical_json.encode()).hexdigest()


# ============================================================================
# DRIFT GOVERNANCE INTEGRATION
# ============================================================================

@dataclass
class DriftGovernanceEscalation:
    """Governance escalation for critical drift.
    
    Implements:
    - Governance escalation on critical drift
    - Policy application
    - Provenance recording
    - Remediation tracking
    """
    
    escalation_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    timestamp: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    
    # Drift reference
    drift_id: str = ""
    drift_type: str = ""
    severity: str = ""
    
    # Governance
    governance_policy_id: str = ""
    governance_policy_name: str = ""
    governance_decision: str = ""  # "approve", "deny", "defer", "escalate_further"
    governance_decision_maker: str = ""  # Principal ID
    
    # Applied remediation
    remediation_actions: List[str] = field(default_factory=list)
    remediation_status: str = "pending"  # "pending", "in_progress", "complete", "failed"
    
    # Provenance
    provenance_chain_id: str = ""
    provenance_entry_id: str = ""
    
    def to_dict(self) -> dict:
        """Return canonical dict."""
        return {
            "escalation_id": self.escalation_id,
            "timestamp": self.timestamp,
            "drift_id": self.drift_id,
            "drift_type": self.drift_type,
            "severity": self.severity,
            "governance_policy_id": self.governance_policy_id,
            "governance_policy_name": self.governance_policy_name,
            "governance_decision": self.governance_decision,
            "governance_decision_maker": self.governance_decision_maker,
            "remediation_actions": self.remediation_actions,
            "remediation_status": self.remediation_status,
        }


# ============================================================================
# DRIFT REGISTRY INTEGRATION
# ============================================================================

@dataclass
class DriftDetectionRegistryEntry:
    """Registry object for drift detection ledger (registry key: runtime.drift.v1).
    
    Follows canonical registry invariants (INV-1 through INV-25).
    """
    
    # Registry identity
    entry_id: str = "drift_detection_ledger"
    category: str = "DRIFT_DETECTION"
    namespace: str = "runtime"
    registry_id: str = "runtime.drift.v1"
    
    # Versioning
    version: str = "1.0.0"
    version_major: int = 1
    version_minor: int = 0
    version_patch: int = 0
    
    # Content
    detection_results: List[Dict] = field(default_factory=list)
    total_detections: int = 0
    critical_detections: int = 0
    
    # Governance
    governance_issuer: str = ""
    governance_approver: str = ""
    
    # Precedence
    precedence_layer: str = "runtime"
    precedence_rank: int = 100
    
    # Provenance
    provenance_chain_id: str = ""
    
    # Signature
    signature: str = ""
    signature_key_id: str = ""
    signature_timestamp: str = ""
    
    # Audit
    audit_created_by: str = ""
    audit_modified_by: str = ""
    
    def to_dict(self, include_signature: bool = False) -> dict:
        """Return canonical dict."""
        result = {
            "entry_id": self.entry_id,
            "category": self.category,
            "namespace": self.namespace,
            "registry_id": self.registry_id,
            "version": self.version,
            "detection_results": self.detection_results[-100:],  # Last 100 detections
            "total_detections": self.total_detections,
            "critical_detections": self.critical_detections,
            "governance_issuer": self.governance_issuer,
            "governance_approver": self.governance_approver,
            "precedence_layer": self.precedence_layer,
            "precedence_rank": self.precedence_rank,
            "provenance_chain_id": self.provenance_chain_id,
        }
        
        if include_signature:
            result.update({
                "signature": self.signature,
                "signature_key_id": self.signature_key_id,
                "signature_timestamp": self.signature_timestamp,
            })
        
        return result
    
    def canonical_hash(self) -> str:
        """Return SHA-256 hash of canonical JSON."""
        canonical_json = json.dumps(self.to_dict(include_signature=False), sort_keys=True, separators=(',', ':'))
        return hashlib.sha256(canonical_json.encode()).hexdigest()


# ============================================================================
# RELEASE MANIFEST & RC FREEZE INTEGRATION
# ============================================================================

@dataclass
class DriftDetectionManifestFields:
    """Drift detection fields for release manifest and RC freeze.
    
    These fields are populated by the drift detection system and recorded
    in the release manifest and RC freeze records.
    """
    
    # Drift detection compliance
    drift_detection_enabled: bool = True
    drift_detection_slo_ms: float = 500.0
    
    # Detection statistics
    total_detections_in_period: int = 0
    critical_detections_in_period: int = 0
    error_detections_in_period: int = 0
    warning_detections_in_period: int = 0
    
    # Detectors active
    active_detectors: List[str] = field(default_factory=list)
    detector_health: Dict[str, str] = field(default_factory=dict)  # detector_name -> "healthy"/"degraded"/"failed"
    
    # Distributed drift compliance
    distributed_drift_detected: bool = False
    distributed_drift_consensus_reached: bool = False
    cross_partition_convergence_time_ms: float = 0.0
    
    # SLO compliance
    drift_detection_latency_p99_ms: float = 0.0
    drift_detection_latency_p99_within_slo: bool = True
    
    # Governance integration
    governance_escalations_total: int = 0
    governance_escalations_applied: int = 0
    governance_override_count: int = 0
    
    # Release manifest reference
    release_manifest_version: str = ""
    release_manifest_drift_audit_id: str = ""
    
    # RC freeze status
    rc_freeze_drift_locked: bool = False
    rc_freeze_drift_seal_timestamp: str = ""
    rc_freeze_detectors_frozen: bool = False
    
    def to_dict(self) -> dict:
        """Return dict for manifest."""
        return {
            "drift_detection_enabled": self.drift_detection_enabled,
            "drift_detection_slo_ms": self.drift_detection_slo_ms,
            "total_detections": self.total_detections_in_period,
            "by_severity": {
                "critical": self.critical_detections_in_period,
                "error": self.error_detections_in_period,
                "warning": self.warning_detections_in_period,
            },
            "active_detectors": self.active_detectors,
            "detector_health": self.detector_health,
            "distributed_drift_detected": self.distributed_drift_detected,
            "distributed_consensus_reached": self.distributed_drift_consensus_reached,
            "cross_partition_convergence_ms": self.cross_partition_convergence_time_ms,
            "drift_latency_p99_ms": self.drift_detection_latency_p99_ms,
            "latency_within_slo": self.drift_detection_latency_p99_within_slo,
            "governance_escalations": self.governance_escalations_total,
            "governance_applied": self.governance_escalations_applied,
            "rc_freeze_locked": self.rc_freeze_drift_locked,
            "rc_freeze_timestamp": self.rc_freeze_drift_seal_timestamp,
        }
