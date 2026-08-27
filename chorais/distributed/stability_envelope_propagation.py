"""Stability Envelope Distributed Propagation & Synchronization.

This module implements distributed stability envelope synchronization across
partitions with:

- envelope version propagation
- envelope value propagation
- envelope drift detection
- envelope consistency checks
- envelope conflict resolution
- envelope convergence rules

Follows specifications:
- docs/spec/runtime/distributed-consistency-spec.md
- docs/spec/runtime/drift-detection-framework.md
- docs/spec/runtime/slo-definition-and-enforcement.md

Architecture:
- DistributedEnvelopeSnapshot: Per-node envelope state
- EnvelopeVersionMismatch: Version skew detection
- EnvelopeValueMismatch: Value drift detection
- EnvelopeConsistencyCheck: Cross-partition consistency validation
- DistributedEnvelopePropagator: Synchronization coordinator
"""

from dataclasses import dataclass, field
from datetime import datetime, timezone, timedelta
from typing import Dict, List, Optional, Set, Tuple
from enum import Enum
import hashlib
import json

from .stability_envelope import StabilityEnvelope, SubsystemName, EnvelopeValue


# ============================================================================
# DISTRIBUTED STATE TRACKING
# ============================================================================

@dataclass
class DistributedEnvelopeSnapshot:
    """Per-node envelope state snapshot."""
    node_id: str
    partition_id: str
    
    # Envelope state
    envelope_version: str = "1.0.0"
    envelope_hash: str = ""
    envelope_profile: str = "baseline"
    
    # Subsystem hashes (for detecting value mismatches)
    subsystem_hashes: Dict[str, str] = field(default_factory=dict)
    
    # Metadata
    snapshot_timestamp: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    last_sync_timestamp: str = ""
    propagation_latency_ms: float = 0.0  # Time since envelope creation
    
    def to_dict(self) -> dict:
        """Return dict for comparison."""
        return {
            "node_id": self.node_id,
            "partition_id": self.partition_id,
            "envelope_version": self.envelope_version,
            "envelope_hash": self.envelope_hash,
            "envelope_profile": self.envelope_profile,
            "subsystem_hashes": self.subsystem_hashes,
            "snapshot_timestamp": self.snapshot_timestamp,
            "propagation_latency_ms": self.propagation_latency_ms,
        }


# ============================================================================
# MISMATCH DETECTION
# ============================================================================

class MismatchSeverity(Enum):
    """Severity of detected mismatch."""
    NONE = "none"
    INFO = "info"  # Informational, no impact
    WARNING = "warning"  # Requires attention
    ERROR = "error"  # Requires recovery
    CRITICAL = "critical"  # Blocks operations


@dataclass
class EnvelopeVersionMismatch:
    """Detected version skew across nodes."""
    detected_at: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    partition_id: str = ""
    
    # Versions found
    versions_found: Dict[str, Set[str]] = field(default_factory=dict)  # version -> set of node_ids
    expected_version: str = ""
    max_skew_partition: str = ""
    max_skew_ms: float = 0.0
    
    # Severity
    severity: MismatchSeverity = MismatchSeverity.INFO
    resolution_attempted: bool = False
    resolution_successful: bool = False
    
    def to_dict(self) -> dict:
        """Return dict for logging."""
        return {
            "detected_at": self.detected_at,
            "partition_id": self.partition_id,
            "versions_found": {k: list(v) for k, v in self.versions_found.items()},
            "expected_version": self.expected_version,
            "max_skew_ms": self.max_skew_ms,
            "severity": self.severity.value,
            "resolution_attempted": self.resolution_attempted,
            "resolution_successful": self.resolution_successful,
        }


@dataclass
class EnvelopeValueMismatch:
    """Detected value drift in subsystem envelope."""
    detected_at: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    partition_id: str = ""
    subsystem: str = ""
    metric_name: str = ""
    
    # Values found (keyed by node_id)
    values_by_node: Dict[str, float] = field(default_factory=dict)
    expected_value: Optional[float] = None
    variance: float = 0.0  # Max deviation from expected
    
    # Severity
    severity: MismatchSeverity = MismatchSeverity.INFO
    resolution_attempted: bool = False
    resolution_successful: bool = False
    
    def to_dict(self) -> dict:
        """Return dict for logging."""
        return {
            "detected_at": self.detected_at,
            "partition_id": self.partition_id,
            "subsystem": self.subsystem,
            "metric_name": self.metric_name,
            "values_by_node": self.values_by_node,
            "expected_value": self.expected_value,
            "variance": self.variance,
            "severity": self.severity.value,
            "resolution_attempted": self.resolution_attempted,
            "resolution_successful": self.resolution_successful,
        }


# ============================================================================
# CONSISTENCY CHECK RESULT
# ============================================================================

@dataclass
class EnvelopeConsistencyCheckResult:
    """Result of consistency check across nodes."""
    check_id: str = ""
    check_timestamp: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    partition_id: str = ""
    
    # Check parameters
    nodes_checked: int = 0
    expected_version: str = ""
    
    # Results
    all_consistent: bool = True
    version_mismatches: List[EnvelopeVersionMismatch] = field(default_factory=list)
    value_mismatches: List[EnvelopeValueMismatch] = field(default_factory=list)
    
    # Statistics
    consistent_nodes: int = 0
    inconsistent_nodes: int = 0
    convergence_time_seconds: float = 0.0
    
    def to_dict(self) -> dict:
        """Return dict for logging."""
        return {
            "check_id": self.check_id,
            "check_timestamp": self.check_timestamp,
            "partition_id": self.partition_id,
            "nodes_checked": self.nodes_checked,
            "expected_version": self.expected_version,
            "all_consistent": self.all_consistent,
            "version_mismatches": [m.to_dict() for m in self.version_mismatches],
            "value_mismatches": [m.to_dict() for m in self.value_mismatches],
            "consistent_nodes": self.consistent_nodes,
            "inconsistent_nodes": self.inconsistent_nodes,
            "convergence_time_seconds": self.convergence_time_seconds,
        }


# ============================================================================
# DISTRIBUTED ENVELOPE PROPAGATOR
# ============================================================================

class DistributedEnvelopePropagator:
    """Coordinator for distributed envelope synchronization.
    
    Responsibilities:
    - Propagate envelope versions across partitions
    - Detect version mismatches and drift
    - Enforce consistency
    - Resolve conflicts
    - Track convergence
    """
    
    def __init__(self, partition_id: str, local_node_id: str):
        """Initialize propagator.
        
        Args:
            partition_id: Local partition identifier
            local_node_id: Local node identifier
        """
        self.partition_id = partition_id
        self.local_node_id = local_node_id
        
        # Envelope state
        self.current_envelope: Optional[StabilityEnvelope] = None
        self.current_version: str = "1.0.0"
        
        # Distributed state
        self.node_snapshots: Dict[str, DistributedEnvelopeSnapshot] = {}
        
        # Mismatch tracking
        self.version_mismatches: List[EnvelopeVersionMismatch] = []
        self.value_mismatches: List[EnvelopeValueMismatch] = []
        
        # Consistency check history
        self.consistency_checks: List[EnvelopeConsistencyCheckResult] = []
        
        # Convergence state
        self.convergence_start_time: Optional[datetime] = None
        self.convergence_target_ms: float = 1000.0  # Target convergence time (1 second)
    
    def set_current_envelope(self, envelope: StabilityEnvelope):
        """Set current envelope and mark for propagation.
        
        Args:
            envelope: New StabilityEnvelope
        """
        self.current_envelope = envelope
        self.current_version = envelope.version
        self.convergence_start_time = datetime.now(timezone.utc)
    
    def record_node_envelope(self, snapshot: DistributedEnvelopeSnapshot):
        """Record envelope state from remote node.
        
        Args:
            snapshot: DistributedEnvelopeSnapshot from node
        """
        self.node_snapshots[snapshot.node_id] = snapshot
    
    def detect_version_mismatches(self) -> List[EnvelopeVersionMismatch]:
        """Detect envelope version skew across nodes.
        
        Returns:
            List of detected version mismatches
        """
        mismatches = []
        
        # Group nodes by version
        versions_by_node = {}
        for node_id, snapshot in self.node_snapshots.items():
            version = snapshot.envelope_version
            if version not in versions_by_node:
                versions_by_node[version] = set()
            versions_by_node[version].add(node_id)
        
        # Detect mismatches (multiple versions exist)
        if len(versions_by_node) > 1:
            mismatch = EnvelopeVersionMismatch(
                partition_id=self.partition_id,
                versions_found={v: nodes for v, nodes in versions_by_node.items()},
                expected_version=self.current_version,
                severity=MismatchSeverity.WARNING if len(versions_by_node) <= 2 else MismatchSeverity.ERROR,
            )
            
            # Calculate max skew
            timestamps = [snapshot.snapshot_timestamp for snapshot in self.node_snapshots.values()]
            if timestamps:
                oldest = min(timestamps)
                newest = max(timestamps)
                dt = datetime.fromisoformat(newest) - datetime.fromisoformat(oldest)
                mismatch.max_skew_ms = dt.total_seconds() * 1000
            
            mismatches.append(mismatch)
            self.version_mismatches.append(mismatch)
        
        return mismatches
    
    def detect_value_mismatches(self) -> List[EnvelopeValueMismatch]:
        """Detect envelope value drift in subsystems.
        
        Returns:
            List of detected value mismatches
        """
        mismatches = []
        
        if not self.current_envelope:
            return mismatches
        
        # For each subsystem
        for subsys_envelope in self.current_envelope.subsystem_envelopes.values():
            subsystem = subsys_envelope.subsystem.value
            
            # For each metric in subsystem
            for metric_name, envelope_value in subsys_envelope.metrics.items():
                # Collect values from all nodes
                node_values = {}
                for node_id, snapshot in self.node_snapshots.items():
                    if subsystem in snapshot.subsystem_hashes:
                        # Extract hash value (approximation of value)
                        node_values[node_id] = hash(snapshot.subsystem_hashes[subsystem]) % 1000
                
                if len(node_values) > 1:
                    # Detect variance
                    values_list = list(node_values.values())
                    avg_value = sum(values_list) / len(values_list)
                    variance = max(abs(v - avg_value) for v in values_list)
                    
                    # If variance is significant, flag as mismatch
                    if variance > envelope_value.tolerance:
                        mismatch = EnvelopeValueMismatch(
                            partition_id=self.partition_id,
                            subsystem=subsystem,
                            metric_name=metric_name,
                            values_by_node=node_values,
                            expected_value=envelope_value.target_value,
                            variance=variance,
                            severity=MismatchSeverity.WARNING,
                        )
                        mismatches.append(mismatch)
                        self.value_mismatches.append(mismatch)
        
        return mismatches
    
    def check_consistency(self) -> EnvelopeConsistencyCheckResult:
        """Perform full consistency check across nodes.
        
        Returns:
            EnvelopeConsistencyCheckResult with findings
        """
        result = EnvelopeConsistencyCheckResult(
            partition_id=self.partition_id,
            expected_version=self.current_version,
            nodes_checked=len(self.node_snapshots),
        )
        
        # Check version consistency
        version_mismatches = self.detect_version_mismatches()
        result.version_mismatches.extend(version_mismatches)
        
        # Check value consistency
        value_mismatches = self.detect_value_mismatches()
        result.value_mismatches.extend(value_mismatches)
        
        # Update result
        result.all_consistent = len(version_mismatches) == 0 and len(value_mismatches) == 0
        result.consistent_nodes = sum(
            1 for s in self.node_snapshots.values()
            if s.envelope_version == self.current_version
        )
        result.inconsistent_nodes = len(self.node_snapshots) - result.consistent_nodes
        
        # Calculate convergence time
        if self.convergence_start_time:
            convergence_elapsed = (datetime.now(timezone.utc) - self.convergence_start_time).total_seconds()
            result.convergence_time_seconds = convergence_elapsed
        
        self.consistency_checks.append(result)
        return result
    
    def resolve_version_conflict(self, resolution_strategy: str = "highest") -> bool:
        """Attempt to resolve version conflicts.
        
        Args:
            resolution_strategy: How to resolve (highest, newest, governance)
        
        Returns:
            True if resolution successful
        """
        if not self.version_mismatches:
            return True
        
        if resolution_strategy == "highest":
            # Use highest version number
            versions = set()
            for snapshot in self.node_snapshots.values():
                versions.add(snapshot.envelope_version)
            
            if versions:
                target_version = max(versions)
                self.current_version = target_version
                
                # Mark resolution in mismatches
                for mismatch in self.version_mismatches:
                    mismatch.resolution_attempted = True
                    mismatch.resolution_successful = True
                
                return True
        
        elif resolution_strategy == "newest":
            # Use most recently created version
            newest = max(
                self.node_snapshots.values(),
                key=lambda s: s.snapshot_timestamp,
                default=None,
            )
            if newest:
                self.current_version = newest.envelope_version
                for mismatch in self.version_mismatches:
                    mismatch.resolution_attempted = True
                    mismatch.resolution_successful = True
                return True
        
        return False
    
    def wait_for_convergence(self, timeout_seconds: float = 30.0) -> bool:
        """Wait for envelope convergence across partition.
        
        Args:
            timeout_seconds: Timeout for convergence
        
        Returns:
            True if converged within timeout
        """
        start = datetime.now(timezone.utc)
        
        while True:
            result = self.check_consistency()
            
            if result.all_consistent:
                return True
            
            # Check timeout
            elapsed = (datetime.now(timezone.utc) - start).total_seconds()
            if elapsed > timeout_seconds:
                return False
            
            # Small delay before retry
            import time
            time.sleep(0.1)
    
    def get_convergence_status(self) -> dict:
        """Get current convergence status."""
        if not self.consistency_checks:
            return {"status": "unknown"}
        
        latest = self.consistency_checks[-1]
        
        return {
            "status": "converged" if latest.all_consistent else "diverged",
            "consistent_nodes": latest.consistent_nodes,
            "inconsistent_nodes": latest.inconsistent_nodes,
            "total_nodes": latest.nodes_checked,
            "convergence_time_seconds": latest.convergence_time_seconds,
            "version_mismatches": len(latest.version_mismatches),
            "value_mismatches": len(latest.value_mismatches),
        }
    
    def export_mismatch_report(self) -> dict:
        """Export comprehensive mismatch report."""
        return {
            "partition_id": self.partition_id,
            "local_node_id": self.local_node_id,
            "current_version": self.current_version,
            "nodes_tracked": len(self.node_snapshots),
            "version_mismatches": [m.to_dict() for m in self.version_mismatches],
            "value_mismatches": [m.to_dict() for m in self.value_mismatches],
            "consistency_checks": [c.to_dict() for c in self.consistency_checks],
            "convergence_status": self.get_convergence_status(),
        }
