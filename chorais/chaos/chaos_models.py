"""
Mesh Chaos Models — CEIT-2.8.5.4

Defines chaos scenarios, events, and configurations for:
- Node chaos (failure, restart, partition, isolation, flapping, trust collapse, posture degradation)
- Routing chaos (edge removal, corruption, plan corruption, graph mutation, misdirection)
- Provenance chaos (chain corruption, replay failure, event storms, poisoning)
- Certification chaos (revocation storms, expiry cascades, invalid signatures)
- Fastlane chaos (cache poisoning, TTL collapse, mtime corruption, invalidation storms)

All models are frozen dataclasses for deterministic serialization.
"""

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Dict, List, Optional
from uuid import uuid4


class ChaosEventType(Enum):
    """Chaos event types."""
    # Node chaos
    NODE_FAILURE = "node_failure"
    NODE_RESTART = "node_restart"
    NODE_PARTITION = "node_partition"
    NODE_ISOLATION = "node_isolation"
    NODE_FLAPPING = "node_flapping"
    NODE_TRUST_COLLAPSE = "node_trust_collapse"
    NODE_POSTURE_DEGRADE = "node_posture_degrade"
    
    # Routing chaos
    EDGE_REMOVAL = "edge_removal"
    EDGE_CORRUPTION = "edge_corruption"
    ROUTING_PLAN_CORRUPTION = "routing_plan_corruption"
    ROUTING_GRAPH_MUTATION = "routing_graph_mutation"
    ROUTING_MISDIRECTION = "routing_misdirection"
    
    # Provenance chaos
    CHAIN_CORRUPTION = "chain_corruption"
    CHAIN_REPLAY_FAILURE = "chain_replay_failure"
    EVENT_STORM = "event_storm"
    PROVENANCE_POISONING = "provenance_poisoning"
    
    # Certification chaos
    CERT_REVOCATION_STORM = "cert_revocation_storm"
    CERT_EXPIRY_CASCADE = "cert_expiry_cascade"
    CERT_INVALID_SIGNATURE = "cert_invalid_signature"
    
    # Fastlane chaos
    CACHE_POISONING = "cache_poisoning"
    CACHE_TTL_COLLAPSE = "cache_ttl_collapse"
    CACHE_MTIME_CORRUPTION = "cache_mtime_corruption"
    CACHE_INVALIDATION_STORM = "cache_invalidation_storm"


class ChaosSeverity(Enum):
    """Chaos severity levels."""
    INFO = "info"
    WARN = "warn"
    CRITICAL = "critical"


class ChaosStatus(Enum):
    """Chaos scenario execution status."""
    CREATED = "created"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"


@dataclass(frozen=True)
class ChaosEvent:
    """Single chaos event."""
    event_id: str = field(default_factory=lambda: str(uuid4()))
    event_type: ChaosEventType = ChaosEventType.NODE_FAILURE
    severity: ChaosSeverity = ChaosSeverity.WARN
    timestamp_utc: datetime = field(default_factory=datetime.utcnow)
    
    affected_nodes: List[str] = field(default_factory=list)
    affected_edges: List[tuple] = field(default_factory=list)  # List of (from_node, to_node)
    affected_subsystems: List[str] = field(default_factory=list)
    
    duration_seconds: Optional[int] = None
    parameters: Dict[str, str] = field(default_factory=dict)
    description: str = ""


@dataclass(frozen=True)
class NodeChaosConfig:
    """Configuration for node chaos events."""
    chaos_type: str = "failure"  # failure, restart, partition, isolation, flapping, trust_collapse, posture_degrade
    affected_nodes: List[str] = field(default_factory=list)
    duration_seconds: int = 60
    failure_rate_percent: int = 100  # For flapping
    restart_interval_seconds: Optional[int] = None  # For restart
    partition_from_nodes: List[str] = field(default_factory=list)  # For partition


@dataclass(frozen=True)
class RoutingChaosConfig:
    """Configuration for routing chaos events."""
    chaos_type: str = "edge_removal"  # edge_removal, corruption, plan_corruption, graph_mutation, misdirection
    affected_edges: List[tuple] = field(default_factory=list)  # List of (from_node, to_node)
    corruption_rate_percent: int = 50  # For corruption
    latency_spike_ms: Optional[float] = None  # For misdirection
    misdirect_to_nodes: List[str] = field(default_factory=list)  # For misdirection
    duration_seconds: int = 60


@dataclass(frozen=True)
class ProvenanceChaosConfig:
    """Configuration for provenance chaos events."""
    chaos_type: str = "chain_corruption"  # chain_corruption, replay_failure, event_storm, poisoning
    affected_chains: List[str] = field(default_factory=list)
    corruption_rate_percent: int = 50
    event_storm_rate_eps: float = 1000.0  # For event_storm
    duration_seconds: int = 60


@dataclass(frozen=True)
class CertificationChaosConfig:
    """Configuration for certification chaos events."""
    chaos_type: str = "revocation_storm"  # revocation_storm, expiry_cascade, invalid_signature
    affected_nodes: List[str] = field(default_factory=list)
    revocation_rate_percent: int = 100
    expiry_advance_seconds: int = 3600  # For expiry_cascade
    duration_seconds: int = 60


@dataclass(frozen=True)
class FastlaneChaosConfig:
    """Configuration for fastlane chaos events."""
    chaos_type: str = "cache_poisoning"  # cache_poisoning, ttl_collapse, mtime_corruption, invalidation_storm
    poison_rate_percent: int = 50
    ttl_collapse_to_seconds: int = 1  # For ttl_collapse
    invalidation_storm_rate_hz: float = 100.0  # For invalidation_storm
    affected_nodes: List[str] = field(default_factory=list)
    duration_seconds: int = 60


@dataclass(frozen=True)
class ChaosScenario:
    """Complete chaos test scenario."""
    scenario_id: str = field(default_factory=lambda: str(uuid4()))
    name: str = ""
    description: str = ""
    
    # Configuration (one of: node, routing, provenance, certification, fastlane)
    node_config: Optional[NodeChaosConfig] = None
    routing_config: Optional[RoutingChaosConfig] = None
    provenance_config: Optional[ProvenanceChaosConfig] = None
    certification_config: Optional[CertificationChaosConfig] = None
    fastlane_config: Optional[FastlaneChaosConfig] = None
    
    # Timing
    created_at_utc: datetime = field(default_factory=datetime.utcnow)
    started_at_utc: Optional[datetime] = None
    completed_at_utc: Optional[datetime] = None
    
    # Execution state
    status: ChaosStatus = ChaosStatus.CREATED
    event_count: int = 0
    events: List[ChaosEvent] = field(default_factory=list)
    
    # Metadata
    correlation_id: str = ""
    tags: Dict[str, str] = field(default_factory=dict)


@dataclass(frozen=True)
class ChaosTestResult:
    """Result of a completed chaos test."""
    scenario_id: str
    name: str
    
    duration_seconds: float
    total_events: int
    successful_events: int
    failed_events: int
    
    # Impact metrics
    nodes_affected: int = 0
    edges_affected: int = 0
    chains_affected: int = 0
    certs_affected: int = 0
    
    # Subsystem impact
    subsystem_failure_rates: Dict[str, float] = field(default_factory=dict)
    
    # Outcome
    success: bool = False
    failure_reason: str = ""
    affected_nodes: List[str] = field(default_factory=list)
    affected_subsystems: List[str] = field(default_factory=list)
    
    completed_at_utc: datetime = field(default_factory=datetime.utcnow)


@dataclass(frozen=True)
class ChaosTestStats:
    """Aggregate statistics for chaos testing."""
    total_scenarios: int = 0
    completed_scenarios: int = 0
    failed_scenarios: int = 0
    
    total_events: int = 0
    successful_events: int = 0
    failed_events: int = 0
    
    total_nodes_affected: int = 0
    total_edges_affected: int = 0
    total_chains_affected: int = 0
    
    subsystem_failures: Dict[str, int] = field(default_factory=dict)
