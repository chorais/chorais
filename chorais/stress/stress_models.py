"""
Mesh Stress Testing Models — CEIT-2.8.5.4

Defines stress test scenarios, metrics, and configuration for:
- Load stress (routing, schema, certification, fastlane, provenance)
- Latency stress (routing latency, distributed latency, serialization, validation)
- Resource stress (CPU, memory, cache exhaustion)

All models are frozen dataclasses for deterministic serialization.
"""

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Dict, List, Optional
from uuid import uuid4


class StressTestType(Enum):
    """Stress test categories."""
    LOAD_ROUTING = "load_routing"
    LOAD_SCHEMA = "load_schema"
    LOAD_CERTIFICATION = "load_certification"
    LOAD_FASTLANE = "load_fastlane"
    LOAD_PROVENANCE = "load_provenance"
    LATENCY_ROUTING = "latency_routing"
    LATENCY_DISTRIBUTED = "latency_distributed"
    LATENCY_SERIALIZATION = "latency_serialization"
    LATENCY_VALIDATION = "latency_validation"
    RESOURCE_CPU = "resource_cpu"
    RESOURCE_MEMORY = "resource_memory"
    RESOURCE_CACHE = "resource_cache"


class StressSeverity(Enum):
    """Stress test severity levels."""
    LIGHT = "light"          # <50% load
    MODERATE = "moderate"    # 50-75% load
    HEAVY = "heavy"          # 75-90% load
    CRITICAL = "critical"    # >90% load


class StressStatus(Enum):
    """Stress test execution status."""
    CREATED = "created"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"


@dataclass(frozen=True)
class StressMetric:
    """Single stress test metric snapshot."""
    metric_name: str
    value: float
    unit: str
    timestamp_utc: datetime = field(default_factory=datetime.utcnow)
    subsystem: str = ""
    node_id: Optional[str] = None


@dataclass(frozen=True)
class LoadStressConfig:
    """Configuration for load stress testing."""
    requests_per_second: int = 100
    concurrent_connections: int = 10
    duration_seconds: int = 60
    target_subsystem: str = "routing"  # routing, schema, certification, fastlane, provenance
    payload_size_bytes: int = 1024


@dataclass(frozen=True)
class LatencyStressConfig:
    """Configuration for latency stress testing."""
    baseline_latency_ms: float = 10.0
    spike_latency_ms: float = 500.0
    spike_duration_seconds: int = 30
    spike_frequency_hz: float = 0.5  # Spike every 2 seconds
    affected_nodes: List[str] = field(default_factory=list)
    affected_subsystem: str = "routing"  # routing, serialization, validation


@dataclass(frozen=True)
class ResourceStressConfig:
    """Configuration for resource stress testing."""
    target_resource: str = "memory"  # cpu, memory, cache
    saturation_percent: int = 90
    duration_seconds: int = 60
    affected_subsystem: str = "fastlane"  # fastlane has cache, schema has CPU
    ramp_up_seconds: int = 10


@dataclass(frozen=True)
class StressScenario:
    """Complete stress test scenario with configuration."""
    scenario_id: str = field(default_factory=lambda: str(uuid4()))
    name: str = ""
    description: str = ""
    test_type: StressTestType = StressTestType.LOAD_ROUTING
    severity: StressSeverity = StressSeverity.MODERATE
    
    # Configuration (one of: load, latency, resource)
    load_config: Optional[LoadStressConfig] = None
    latency_config: Optional[LatencyStressConfig] = None
    resource_config: Optional[ResourceStressConfig] = None
    
    # Timing
    created_at_utc: datetime = field(default_factory=datetime.utcnow)
    started_at_utc: Optional[datetime] = None
    completed_at_utc: Optional[datetime] = None
    
    # Execution state
    status: StressStatus = StressStatus.CREATED
    iteration_count: int = 0
    metrics: List[StressMetric] = field(default_factory=list)
    
    # Metadata
    correlation_id: str = ""
    tags: Dict[str, str] = field(default_factory=dict)


@dataclass(frozen=True)
class StressTestResult:
    """Result of a completed stress test."""
    scenario_id: str
    test_type: StressTestType
    severity: StressSeverity
    
    duration_seconds: float
    total_iterations: int
    successful_iterations: int
    failed_iterations: int
    
    # Metrics
    min_latency_ms: float = 0.0
    max_latency_ms: float = 0.0
    mean_latency_ms: float = 0.0
    p50_latency_ms: float = 0.0
    p99_latency_ms: float = 0.0
    
    throughput_ops_per_sec: float = 0.0
    error_rate_percent: float = 0.0
    resource_saturation_percent: float = 0.0
    
    # Outcome
    success: bool = False
    failure_reason: str = ""
    affected_nodes: List[str] = field(default_factory=list)
    affected_subsystems: List[str] = field(default_factory=list)
    
    completed_at_utc: datetime = field(default_factory=datetime.utcnow)


@dataclass(frozen=True)
class StressTestStats:
    """Aggregate statistics for stress testing."""
    total_scenarios: int = 0
    completed_scenarios: int = 0
    failed_scenarios: int = 0
    
    total_iterations: int = 0
    successful_iterations: int = 0
    failed_iterations: int = 0
    
    avg_latency_ms: float = 0.0
    max_latency_ms: float = 0.0
    avg_throughput_ops_per_sec: float = 0.0
    avg_error_rate_percent: float = 0.0
    
    subsystem_failures: Dict[str, int] = field(default_factory=dict)
