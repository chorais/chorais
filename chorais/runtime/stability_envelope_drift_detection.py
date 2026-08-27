"""Stability Envelope Drift Detection Integration.

This module integrates stability envelopes with drift detection for:

- Schema version drift (version skew, semantic drift)
- Routing drift (plan consistency, loops, edge weight divergence)
- Certification drift (timeline validation, revocation consistency)
- Provenance drift (event ordering, chain consistency)
- Fastlane drift (cache coherence, hit rate variance)
- Distributed drift (consistency skew, convergence time)

Follows specifications:
- docs/spec/runtime/drift-detection-framework.md
- docs/spec/runtime/distributed-consistency-spec.md

Architecture:
- DriftDetector: Base detector interface
- SchemaVersionDriftDetector: Detect schema version skew
- RoutingPlanDriftDetector: Detect routing plan divergence
- CertificationDriftDetector: Detect cert state divergence
- ProvenanceDriftDetector: Detect event ordering drift
- FastlaneDriftDetector: Detect cache coherence drift
- DistributedConsistencyDriftDetector: Detect distributed skew
"""

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Dict, List, Optional, Set, Any
from enum import Enum
import json


# ============================================================================
# DRIFT DETECTION TYPES
# ============================================================================

class DriftType(Enum):
    """Classification of detected drift."""
    VERSION_SKEW = "version_skew"
    VALUE_DIVERGENCE = "value_divergence"
    ORDERING_DIVERGENCE = "ordering_divergence"
    TEMPORAL_DIVERGENCE = "temporal_divergence"
    CONSISTENCY_SKEW = "consistency_skew"
    PROPAGATION_LATENCY = "propagation_latency"


class DriftSeverity(Enum):
    """Severity of detected drift."""
    INFO = "info"  # Informational, no impact
    WARNING = "warning"  # Requires attention
    ERROR = "error"  # Requires investigation
    CRITICAL = "critical"  # Blocks operations


@dataclass
class DriftDetectionResult:
    """Result of drift detection for one subsystem."""
    detection_id: str = ""
    timestamp: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    
    subsystem: str = ""
    drift_type: DriftType = DriftType.VERSION_SKEW
    severity: DriftSeverity = DriftSeverity.INFO
    
    # Drift specifics
    metric_name: str = ""  # Which metric shows drift
    expected_value: Optional[Any] = None
    observed_values: Dict[str, Any] = field(default_factory=dict)  # node_id -> value
    variance: float = 0.0  # Measured drift amount
    
    # Threshold comparison
    envelope_tolerance: float = 0.0
    tolerance_exceeded: bool = False
    
    # Recovery status
    self_healing: bool = False  # Can resolve automatically
    requires_governance: bool = False  # Needs governance intervention
    
    def to_dict(self) -> dict:
        """Return dict for logging."""
        return {
            "detection_id": self.detection_id,
            "timestamp": self.timestamp,
            "subsystem": self.subsystem,
            "drift_type": self.drift_type.value,
            "severity": self.severity.value,
            "metric_name": self.metric_name,
            "expected_value": self.expected_value,
            "observed_values": self.observed_values,
            "variance": self.variance,
            "envelope_tolerance": self.envelope_tolerance,
            "tolerance_exceeded": self.tolerance_exceeded,
            "self_healing": self.self_healing,
            "requires_governance": self.requires_governance,
        }


# ============================================================================
# DRIFT DETECTOR BASE & IMPLEMENTATIONS
# ============================================================================

class DriftDetector:
    """Base drift detector."""
    
    def __init__(self, subsystem: str):
        """Initialize detector.
        
        Args:
            subsystem: Subsystem name
        """
        self.subsystem = subsystem
        self.detection_history: List[DriftDetectionResult] = []
    
    def detect(self, observations: Dict[str, Any]) -> List[DriftDetectionResult]:
        """Detect drift from observations.
        
        Args:
            observations: Metric observations from nodes
        
        Returns:
            List of detected drifts
        """
        raise NotImplementedError
    
    def record_detection(self, result: DriftDetectionResult):
        """Record drift detection."""
        self.detection_history.append(result)
    
    def get_recent_drifts(self, limit: int = 10) -> List[DriftDetectionResult]:
        """Get recent drift detections."""
        return self.detection_history[-limit:]
    
    def get_drift_stats(self) -> dict:
        """Get drift statistics."""
        if not self.detection_history:
            return {}
        
        critical_count = sum(1 for d in self.detection_history if d.severity == DriftSeverity.CRITICAL)
        error_count = sum(1 for d in self.detection_history if d.severity == DriftSeverity.ERROR)
        warning_count = sum(1 for d in self.detection_history if d.severity == DriftSeverity.WARNING)
        
        return {
            "total_detections": len(self.detection_history),
            "critical": critical_count,
            "error": error_count,
            "warning": warning_count,
            "self_healing": sum(1 for d in self.detection_history if d.self_healing),
            "requires_governance": sum(1 for d in self.detection_history if d.requires_governance),
        }


class SchemaVersionDriftDetector(DriftDetector):
    """Detect schema version skew across nodes."""
    
    def __init__(self):
        """Initialize schema drift detector."""
        super().__init__("schema")
    
    def detect(self, observations: Dict[str, str]) -> List[DriftDetectionResult]:
        """Detect schema version skew.
        
        Args:
            observations: Dict of node_id -> schema_version
        
        Returns:
            List of detected drifts
        """
        drifts = []
        
        if not observations or len(observations) <= 1:
            return drifts
        
        # Check for version skew
        versions = set(observations.values())
        
        if len(versions) > 1:
            # Multiple versions detected
            expected_version = max(versions)  # Assume highest is correct
            
            nodes_by_version = {}
            for node_id, version in observations.items():
                if version not in nodes_by_version:
                    nodes_by_version[version] = []
                nodes_by_version[version].append(node_id)
            
            drift = DriftDetectionResult(
                subsystem="schema",
                drift_type=DriftType.VERSION_SKEW,
                severity=DriftSeverity.ERROR if len(versions) > 2 else DriftSeverity.WARNING,
                metric_name="schema_version",
                expected_value=expected_version,
                observed_values=observations,
                variance=float(len(versions) - 1),
                envelope_tolerance=1.0,  # Allow only 1 version
                tolerance_exceeded=True,
                self_healing=True,  # Can resolve by rolling forward
                requires_governance=len(versions) > 2,
            )
            
            drifts.append(drift)
            self.record_detection(drift)
        
        return drifts


class RoutingPlanDriftDetector(DriftDetector):
    """Detect routing plan divergence."""
    
    def __init__(self):
        """Initialize routing drift detector."""
        super().__init__("routing")
    
    def detect(self, observations: Dict[str, str]) -> List[DriftDetectionResult]:
        """Detect routing plan divergence.
        
        Args:
            observations: Dict of node_id -> plan_hash
        
        Returns:
            List of detected drifts
        """
        drifts = []
        
        if not observations or len(observations) <= 1:
            return drifts
        
        # Check for plan hash divergence
        plan_hashes = set(observations.values())
        
        if len(plan_hashes) > 1:
            # Multiple plans detected
            expected_plan = max(plan_hashes)  # Assume highest is correct
            
            mismatched_nodes = [
                node_id for node_id, plan_hash in observations.items()
                if plan_hash != expected_plan
            ]
            
            drift = DriftDetectionResult(
                subsystem="routing",
                drift_type=DriftType.VALUE_DIVERGENCE,
                severity=DriftSeverity.CRITICAL,  # Routing divergence is critical
                metric_name="routing_plan_hash",
                expected_value=expected_plan,
                observed_values=observations,
                variance=float(len(mismatched_nodes)),
                envelope_tolerance=0.0,  # No tolerance for routing divergence
                tolerance_exceeded=True,
                self_healing=True,  # Can resolve by re-propagating plan
                requires_governance=len(mismatched_nodes) > len(observations) // 2,
            )
            
            drifts.append(drift)
            self.record_detection(drift)
        
        return drifts


class CertificationDriftDetector(DriftDetector):
    """Detect certification state divergence."""
    
    def __init__(self):
        """Initialize certification drift detector."""
        super().__init__("certification")
    
    def detect(self, observations: Dict[str, Dict]) -> List[DriftDetectionResult]:
        """Detect certification state divergence.
        
        Args:
            observations: Dict of node_id -> {cert_hash, revocation_status}
        
        Returns:
            List of detected drifts
        """
        drifts = []
        
        if not observations:
            return drifts
        
        # Check revocation status consistency
        revocation_statuses = {}
        for node_id, cert_state in observations.items():
            status = cert_state.get("revocation_status", "active")
            if status not in revocation_statuses:
                revocation_statuses[status] = []
            revocation_statuses[status].append(node_id)
        
        # If revocation status differs, that's a critical issue
        if len(revocation_statuses) > 1:
            drift = DriftDetectionResult(
                subsystem="certification",
                drift_type=DriftType.VALUE_DIVERGENCE,
                severity=DriftSeverity.CRITICAL,  # Cert divergence is critical
                metric_name="cert_revocation_status",
                observed_values={
                    node_id: state.get("revocation_status", "active")
                    for node_id, state in observations.items()
                },
                variance=float(len(revocation_statuses) - 1),
                envelope_tolerance=0.0,
                tolerance_exceeded=True,
                self_healing=False,  # Requires manual intervention
                requires_governance=True,
            )
            
            drifts.append(drift)
            self.record_detection(drift)
        
        return drifts


class ProvenanceDriftDetector(DriftDetector):
    """Detect provenance chain ordering drift."""
    
    def __init__(self):
        """Initialize provenance drift detector."""
        super().__init__("provenance")
    
    def detect(self, observations: Dict[str, List[str]]) -> List[DriftDetectionResult]:
        """Detect provenance event ordering drift.
        
        Args:
            observations: Dict of node_id -> [event_ids in order]
        
        Returns:
            List of detected drifts
        """
        drifts = []
        
        if not observations or len(observations) <= 1:
            return drifts
        
        # Check for event ordering consistency
        reference_order = None
        ordering_mismatches = []
        
        for node_id, event_ids in observations.items():
            if reference_order is None:
                reference_order = event_ids
            elif event_ids != reference_order:
                ordering_mismatches.append(node_id)
        
        if ordering_mismatches:
            drift = DriftDetectionResult(
                subsystem="provenance",
                drift_type=DriftType.ORDERING_DIVERGENCE,
                severity=DriftSeverity.ERROR,  # Provenance ordering is important
                metric_name="provenance_event_order",
                variance=float(len(ordering_mismatches)),
                envelope_tolerance=0.0,
                tolerance_exceeded=True,
                self_healing=True,  # Can resolve by replaying from reference
                requires_governance=len(ordering_mismatches) > len(observations) // 2,
            )
            
            drifts.append(drift)
            self.record_detection(drift)
        
        return drifts


class FastlaneDriftDetector(DriftDetector):
    """Detect fastlane cache coherence drift."""
    
    def __init__(self):
        """Initialize fastlane drift detector."""
        super().__init__("fastlane")
    
    def detect(self, observations: Dict[str, Dict]) -> List[DriftDetectionResult]:
        """Detect cache coherence drift.
        
        Args:
            observations: Dict of node_id -> {hit_rate, entry_hashes}
        
        Returns:
            List of detected drifts
        """
        drifts = []
        
        if not observations:
            return drifts
        
        # Check hit rate variance
        hit_rates = {node_id: obs.get("hit_rate", 0) for node_id, obs in observations.items()}
        
        if hit_rates:
            avg_hit_rate = sum(hit_rates.values()) / len(hit_rates)
            variance = max(abs(hr - avg_hit_rate) for hr in hit_rates.values())
            
            # If variance exceeds tolerance (5%), flag as drift
            if variance > 5.0:
                drift = DriftDetectionResult(
                    subsystem="fastlane",
                    drift_type=DriftType.VALUE_DIVERGENCE,
                    severity=DriftSeverity.WARNING,
                    metric_name="fastlane_hit_rate_variance",
                    expected_value=avg_hit_rate,
                    observed_values=hit_rates,
                    variance=variance,
                    envelope_tolerance=5.0,
                    tolerance_exceeded=variance > 5.0,
                    self_healing=True,  # Can resolve by cache invalidation
                    requires_governance=False,
                )
                
                drifts.append(drift)
                self.record_detection(drift)
        
        return drifts


class DistributedConsistencyDriftDetector(DriftDetector):
    """Detect distributed consistency skew."""
    
    def __init__(self):
        """Initialize distributed consistency drift detector."""
        super().__init__("distributed_consistency")
    
    def detect(self, observations: Dict[str, Dict]) -> List[DriftDetectionResult]:
        """Detect consistency skew.
        
        Args:
            observations: Dict of node_id -> {clock_offset, state_hash}
        
        Returns:
            List of detected drifts
        """
        drifts = []
        
        if not observations:
            return drifts
        
        # Check clock offset skew
        offsets = {node_id: obs.get("clock_offset_ms", 0) for node_id, obs in observations.items()}
        
        if offsets:
            max_offset = max(offsets.values())
            min_offset = min(offsets.values())
            clock_skew = max_offset - min_offset
            
            # If skew exceeds tolerance (100ms), flag as drift
            if clock_skew > 100.0:
                drift = DriftDetectionResult(
                    subsystem="distributed_consistency",
                    drift_type=DriftType.TEMPORAL_DIVERGENCE,
                    severity=DriftSeverity.WARNING if clock_skew < 500 else DriftSeverity.ERROR,
                    metric_name="clock_offset_skew",
                    observed_values=offsets,
                    variance=clock_skew,
                    envelope_tolerance=100.0,
                    tolerance_exceeded=clock_skew > 100.0,
                    self_healing=False,  # Requires NTP sync or similar
                    requires_governance=clock_skew > 500.0,
                )
                
                drifts.append(drift)
                self.record_detection(drift)
        
        return drifts


# ============================================================================
# DRIFT DETECTION COORDINATOR
# ============================================================================

class DriftDetectionCoordinator:
    """Coordinates all drift detectors."""
    
    def __init__(self):
        """Initialize coordinator."""
        self.detectors: Dict[str, DriftDetector] = {
            "schema": SchemaVersionDriftDetector(),
            "routing": RoutingPlanDriftDetector(),
            "certification": CertificationDriftDetector(),
            "provenance": ProvenanceDriftDetector(),
            "fastlane": FastlaneDriftDetector(),
            "distributed_consistency": DistributedConsistencyDriftDetector(),
        }
        
        # All detections
        self.all_detections: List[DriftDetectionResult] = []
    
    def detect_all(self, subsystem_observations: Dict[str, Dict]) -> List[DriftDetectionResult]:
        """Run all drift detectors.
        
        Args:
            subsystem_observations: Dict of subsystem -> observations
        
        Returns:
            List of all detected drifts
        """
        all_drifts = []
        
        for subsystem, observations in subsystem_observations.items():
            if subsystem in self.detectors:
                detector = self.detectors[subsystem]
                drifts = detector.detect(observations)
                all_drifts.extend(drifts)
                self.all_detections.extend(drifts)
        
        return all_drifts
    
    def get_detector(self, subsystem: str) -> Optional[DriftDetector]:
        """Get specific detector."""
        return self.detectors.get(subsystem)
    
    def get_total_drift_stats(self) -> dict:
        """Get overall drift statistics."""
        if not self.all_detections:
            return {}
        
        critical = sum(1 for d in self.all_detections if d.severity == DriftSeverity.CRITICAL)
        error = sum(1 for d in self.all_detections if d.severity == DriftSeverity.ERROR)
        warning = sum(1 for d in self.all_detections if d.severity == DriftSeverity.WARNING)
        
        return {
            "total_drifts": len(self.all_detections),
            "critical": critical,
            "error": error,
            "warning": warning,
            "self_healing": sum(1 for d in self.all_detections if d.self_healing),
            "requires_governance": sum(1 for d in self.all_detections if d.requires_governance),
        }
