"""
Performance Certification Models for CEIT-2.8.10

Defines certification levels, metrics, SLOs, and performance profiles.
Integrates with observability, routing, schema, certification, provenance,
fastlane, providers, chaos, and distributed systems.
"""

from dataclasses import dataclass, field, asdict
from enum import Enum
from typing import Dict, List, Optional, Tuple
from datetime import datetime, timezone
from json import dumps


class CertificationLevel(Enum):
    """Performance certification levels (LEVEL_0 → LEVEL_5)."""
    LEVEL_0 = "uncertified"
    LEVEL_1 = "baseline"
    LEVEL_2 = "optimized"
    LEVEL_3 = "high_performance"
    LEVEL_4 = "enterprise_grade"
    LEVEL_5 = "mission_critical"


class PerformanceCategory(Enum):
    """Performance measurement categories."""
    ROUTING = "routing"
    SCHEMA_VALIDATION = "schema_validation"
    CERTIFICATION_VALIDATION = "certification_validation"
    PROVENANCE_REPLAY = "provenance_replay"
    FASTLANE_CACHE = "fastlane_cache"
    PROVIDER_RUNTIME = "provider_runtime"
    DISTRIBUTED_LATENCY = "distributed_latency"
    ENVELOPE_PROCESSING = "envelope_processing"
    GOVERNANCE_ENFORCEMENT = "governance_enforcement"
    OBSERVABILITY = "observability"


class StressType(Enum):
    """Stress test types."""
    CPU_SATURATION = "cpu_saturation"
    MEMORY_PRESSURE = "memory_pressure"
    CACHE_EXHAUSTION = "cache_exhaustion"
    ROUTING_OVERLOAD = "routing_overload"
    SCHEMA_OVERLOAD = "schema_overload"
    CERTIFICATION_OVERLOAD = "certification_overload"
    PROVENANCE_OVERLOAD = "provenance_overload"
    FASTLANE_OVERLOAD = "fastlane_overload"
    PROVIDER_OVERLOAD = "provider_overload"
    DISTRIBUTED_OVERLOAD = "distributed_overload"


@dataclass(frozen=True)
class LatencyPercentiles:
    """Latency percentile measurements in milliseconds."""
    p50: float  # 50th percentile (median)
    p90: float  # 90th percentile
    p95: float  # 95th percentile
    p99: float  # 99th percentile
    p999: float  # 99.9th percentile
    min: float = 0.0
    max: float = 0.0

    def to_dict(self) -> dict:
        return asdict(self)

    @staticmethod
    def from_measurements(measurements: List[float]) -> "LatencyPercentiles":
        """Calculate percentiles from raw measurements."""
        if not measurements:
            return LatencyPercentiles(p50=0.0, p90=0.0, p95=0.0, p99=0.0, p999=0.0)

        sorted_m = sorted(measurements)
        n = len(sorted_m)

        def percentile(p: float) -> float:
            idx = int((p / 100.0) * n)
            return sorted_m[min(idx, n - 1)]

        return LatencyPercentiles(
            p50=percentile(50),
            p90=percentile(90),
            p95=percentile(95),
            p99=percentile(99),
            p999=percentile(99.9),
            min=min(sorted_m),
            max=max(sorted_m),
        )


@dataclass(frozen=True)
class ThroughputMetrics:
    """Throughput measurements."""
    ops_per_sec: float
    ops_per_min: float = 0.0
    ops_per_hour: float = 0.0
    sustained_throughput: float = 0.0  # 95th percentile
    burst_throughput: float = 0.0  # 99th percentile

    def to_dict(self) -> dict:
        return asdict(self)

    @staticmethod
    def from_operations(total_ops: int, duration_secs: float) -> "ThroughputMetrics":
        """Calculate throughput from total operations and duration."""
        if duration_secs <= 0:
            return ThroughputMetrics(ops_per_sec=0.0)

        ops_sec = total_ops / duration_secs
        return ThroughputMetrics(
            ops_per_sec=ops_sec,
            ops_per_min=ops_sec * 60,
            ops_per_hour=ops_sec * 3600,
            sustained_throughput=ops_sec * 0.95,
            burst_throughput=ops_sec * 0.99,
        )


@dataclass(frozen=True)
class PerformanceMetrics:
    """Comprehensive performance metrics for a subsystem."""
    category: PerformanceCategory
    latency: LatencyPercentiles
    throughput: ThroughputMetrics
    error_rate_percent: float
    cache_hit_rate: float = 0.0
    measured_at: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat().replace('+00:00', 'Z'))
    node_id: Optional[str] = None
    provider_id: Optional[str] = None
    subsystem: Optional[str] = None

    def to_dict(self) -> dict:
        return {
            "category": self.category.value,
            "latency": self.latency.to_dict(),
            "throughput": self.throughput.to_dict(),
            "error_rate_percent": self.error_rate_percent,
            "cache_hit_rate": self.cache_hit_rate,
            "measured_at": self.measured_at,
            "node_id": self.node_id,
            "provider_id": self.provider_id,
            "subsystem": self.subsystem,
        }

    @staticmethod
    def from_dict(data: dict) -> "PerformanceMetrics":
        """Deserialize from dict."""
        return PerformanceMetrics(
            category=PerformanceCategory(data["category"]),
            latency=LatencyPercentiles(**data["latency"]),
            throughput=ThroughputMetrics(**data["throughput"]),
            error_rate_percent=data["error_rate_percent"],
            cache_hit_rate=data.get("cache_hit_rate", 0.0),
            measured_at=data.get("measured_at", datetime.now(timezone.utc).isoformat().replace('+00:00', 'Z')),
            node_id=data.get("node_id"),
            provider_id=data.get("provider_id"),
            subsystem=data.get("subsystem"),
        )


@dataclass(frozen=True)
class PerformanceSLO:
    """Service Level Objective for performance."""
    category: PerformanceCategory
    max_latency_p99: float  # ms
    min_throughput_ops_sec: float
    max_error_rate_percent: float
    min_cache_hit_rate: float = 0.8

    def meets_latency(self, latency: LatencyPercentiles) -> bool:
        return latency.p99 <= self.max_latency_p99

    def meets_throughput(self, throughput: ThroughputMetrics) -> bool:
        return throughput.ops_per_sec >= self.min_throughput_ops_sec

    def meets_error_rate(self, error_rate: float) -> bool:
        return error_rate <= self.max_error_rate_percent

    def meets_cache_hit(self, cache_hit_rate: float) -> bool:
        return cache_hit_rate >= self.min_cache_hit_rate

    def to_dict(self) -> dict:
        return {
            "category": self.category.value,
            "max_latency_p99": self.max_latency_p99,
            "min_throughput_ops_sec": self.min_throughput_ops_sec,
            "max_error_rate_percent": self.max_error_rate_percent,
            "min_cache_hit_rate": self.min_cache_hit_rate,
        }


@dataclass(frozen=True)
class CertificationScore:
    """Performance certification score."""
    certification_level: CertificationLevel
    overall_score: float  # 0.0 - 100.0
    routing_score: float
    schema_validation_score: float
    certification_validation_score: float
    provenance_replay_score: float
    fastlane_cache_score: float
    provider_runtime_score: float
    distributed_latency_score: float
    envelope_processing_score: float
    governance_enforcement_score: float
    observability_score: float
    slo_compliance_percent: float
    measured_at: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat().replace('+00:00', 'Z'))

    def to_dict(self) -> dict:
        return {
            "certification_level": self.certification_level.value,
            "overall_score": self.overall_score,
            "routing_score": self.routing_score,
            "schema_validation_score": self.schema_validation_score,
            "certification_validation_score": self.certification_validation_score,
            "provenance_replay_score": self.provenance_replay_score,
            "fastlane_cache_score": self.fastlane_cache_score,
            "provider_runtime_score": self.provider_runtime_score,
            "distributed_latency_score": self.distributed_latency_score,
            "envelope_processing_score": self.envelope_processing_score,
            "governance_enforcement_score": self.governance_enforcement_score,
            "observability_score": self.observability_score,
            "slo_compliance_percent": self.slo_compliance_percent,
            "measured_at": self.measured_at,
        }

    @staticmethod
    def from_dict(data: dict) -> "CertificationScore":
        """Deserialize from dict."""
        return CertificationScore(
            certification_level=CertificationLevel(data["certification_level"]),
            overall_score=data["overall_score"],
            routing_score=data["routing_score"],
            schema_validation_score=data["schema_validation_score"],
            certification_validation_score=data["certification_validation_score"],
            provenance_replay_score=data["provenance_replay_score"],
            fastlane_cache_score=data["fastlane_cache_score"],
            provider_runtime_score=data["provider_runtime_score"],
            distributed_latency_score=data["distributed_latency_score"],
            envelope_processing_score=data["envelope_processing_score"],
            governance_enforcement_score=data["governance_enforcement_score"],
            observability_score=data["observability_score"],
            slo_compliance_percent=data["slo_compliance_percent"],
            measured_at=data.get("measured_at", datetime.now(timezone.utc).isoformat().replace('+00:00', 'Z')),
        )


@dataclass(frozen=True)
class PerformanceProfile:
    """Performance profile defining thresholds for certification levels."""
    profile_name: str
    latency_targets: Dict[PerformanceCategory, float]  # max p99 latency in ms
    throughput_targets: Dict[PerformanceCategory, float]  # min ops/sec
    error_rate_targets: Dict[PerformanceCategory, float]  # max error rate %
    cache_hit_targets: Dict[PerformanceCategory, float]  # min cache hit rate
    level_thresholds: Dict[CertificationLevel, float]  # overall score threshold

    def to_dict(self) -> dict:
        return {
            "profile_name": self.profile_name,
            "latency_targets": {k.value: v for k, v in self.latency_targets.items()},
            "throughput_targets": {k.value: v for k, v in self.throughput_targets.items()},
            "error_rate_targets": {k.value: v for k, v in self.error_rate_targets.items()},
            "cache_hit_targets": {k.value: v for k, v in self.cache_hit_targets.items()},
            "level_thresholds": {k.value: v for k, v in self.level_thresholds.items()},
        }


@dataclass(frozen=True)
class LoadTestScenario:
    """Load testing scenario configuration."""
    scenario_id: str
    initial_concurrent_operations: int
    max_concurrent_operations: int
    ramp_up_seconds: int
    sustain_seconds: int
    ramp_down_seconds: int
    target_operations: List[str]  # operations to load test

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass(frozen=True)
class LoadTestResult:
    """Results from a load testing run."""
    test_id: str
    scenario_id: str
    duration_seconds: float
    total_operations: int
    total_errors: int
    metrics: Dict[str, PerformanceMetrics]
    peak_concurrent_operations: int
    started_at: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat().replace('+00:00', 'Z'))

    def to_dict(self) -> dict:
        return {
            "test_id": self.test_id,
            "scenario_id": self.scenario_id,
            "duration_seconds": self.duration_seconds,
            "total_operations": self.total_operations,
            "total_errors": self.total_errors,
            "metrics": {k: v.to_dict() for k, v in self.metrics.items()},
            "peak_concurrent_operations": self.peak_concurrent_operations,
            "started_at": self.started_at,
        }

    @staticmethod
    def from_dict(data: dict) -> "LoadTestResult":
        """Deserialize from dict."""
        return LoadTestResult(
            test_id=data["test_id"],
            scenario_id=data["scenario_id"],
            duration_seconds=data["duration_seconds"],
            total_operations=data["total_operations"],
            total_errors=data["total_errors"],
            metrics={k: PerformanceMetrics.from_dict(v) for k, v in data["metrics"].items()},
            peak_concurrent_operations=data["peak_concurrent_operations"],
            started_at=data.get("started_at", datetime.now(timezone.utc).isoformat().replace('+00:00', 'Z')),
        )


@dataclass(frozen=True)
class StressTestResult:
    """Results from a stress testing run."""
    test_id: str
    stress_types: List[StressType]
    duration_seconds: float
    total_operations: int
    total_errors: int
    metrics_before: Dict[str, PerformanceMetrics]
    metrics_after: Dict[str, PerformanceMetrics]
    degradation_percent: Dict[str, float]  # category → degradation %
    started_at: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat().replace('+00:00', 'Z'))

    def to_dict(self) -> dict:
        return {
            "test_id": self.test_id,
            "stress_types": [s.value for s in self.stress_types],
            "duration_seconds": self.duration_seconds,
            "total_operations": self.total_operations,
            "total_errors": self.total_errors,
            "metrics_before": {k: v.to_dict() for k, v in self.metrics_before.items()},
            "metrics_after": {k: v.to_dict() for k, v in self.metrics_after.items()},
            "degradation_percent": self.degradation_percent,
            "started_at": self.started_at,
        }


@dataclass(frozen=True)
class DistributedPerformanceMetrics:
    """Performance metrics aggregated across distributed nodes."""
    nodes: Dict[str, PerformanceMetrics]
    aggregated_latency: LatencyPercentiles
    aggregated_throughput: ThroughputMetrics
    distributed_routing_latency: float  # cross-node routing latency
    distributed_propagation_latency: float  # metric propagation latency
    measured_at: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat().replace('+00:00', 'Z'))

    def to_dict(self) -> dict:
        return {
            "nodes": {k: v.to_dict() for k, v in self.nodes.items()},
            "aggregated_latency": self.aggregated_latency.to_dict(),
            "aggregated_throughput": self.aggregated_throughput.to_dict(),
            "distributed_routing_latency": self.distributed_routing_latency,
            "distributed_propagation_latency": self.distributed_propagation_latency,
            "measured_at": self.measured_at,
        }


def get_default_slos() -> Dict[PerformanceCategory, PerformanceSLO]:
    """Get default SLOs for all performance categories."""
    return {
        PerformanceCategory.ROUTING: PerformanceSLO(
            category=PerformanceCategory.ROUTING,
            max_latency_p99=50.0,
            min_throughput_ops_sec=1000.0,
            max_error_rate_percent=0.1,
        ),
        PerformanceCategory.SCHEMA_VALIDATION: PerformanceSLO(
            category=PerformanceCategory.SCHEMA_VALIDATION,
            max_latency_p99=100.0,
            min_throughput_ops_sec=500.0,
            max_error_rate_percent=0.05,
        ),
        PerformanceCategory.CERTIFICATION_VALIDATION: PerformanceSLO(
            category=PerformanceCategory.CERTIFICATION_VALIDATION,
            max_latency_p99=200.0,
            min_throughput_ops_sec=100.0,
            max_error_rate_percent=0.01,
        ),
        PerformanceCategory.PROVENANCE_REPLAY: PerformanceSLO(
            category=PerformanceCategory.PROVENANCE_REPLAY,
            max_latency_p99=500.0,
            min_throughput_ops_sec=50.0,
            max_error_rate_percent=0.01,
        ),
        PerformanceCategory.FASTLANE_CACHE: PerformanceSLO(
            category=PerformanceCategory.FASTLANE_CACHE,
            max_latency_p99=10.0,
            min_throughput_ops_sec=10000.0,
            max_error_rate_percent=0.0,
            min_cache_hit_rate=0.85,
        ),
        PerformanceCategory.PROVIDER_RUNTIME: PerformanceSLO(
            category=PerformanceCategory.PROVIDER_RUNTIME,
            max_latency_p99=1000.0,
            min_throughput_ops_sec=10.0,
            max_error_rate_percent=0.1,
        ),
        PerformanceCategory.DISTRIBUTED_LATENCY: PerformanceSLO(
            category=PerformanceCategory.DISTRIBUTED_LATENCY,
            max_latency_p99=200.0,
            min_throughput_ops_sec=100.0,
            max_error_rate_percent=0.1,
        ),
        PerformanceCategory.ENVELOPE_PROCESSING: PerformanceSLO(
            category=PerformanceCategory.ENVELOPE_PROCESSING,
            max_latency_p99=50.0,
            min_throughput_ops_sec=500.0,
            max_error_rate_percent=0.05,
        ),
        PerformanceCategory.GOVERNANCE_ENFORCEMENT: PerformanceSLO(
            category=PerformanceCategory.GOVERNANCE_ENFORCEMENT,
            max_latency_p99=100.0,
            min_throughput_ops_sec=200.0,
            max_error_rate_percent=0.01,
        ),
        PerformanceCategory.OBSERVABILITY: PerformanceSLO(
            category=PerformanceCategory.OBSERVABILITY,
            max_latency_p99=50.0,
            min_throughput_ops_sec=1000.0,
            max_error_rate_percent=0.1,
        ),
    }


def get_baseline_profile() -> PerformanceProfile:
    """Get baseline performance profile."""
    return PerformanceProfile(
        profile_name="baseline",
        latency_targets={
            PerformanceCategory.ROUTING: 100.0,
            PerformanceCategory.SCHEMA_VALIDATION: 150.0,
            PerformanceCategory.CERTIFICATION_VALIDATION: 300.0,
            PerformanceCategory.PROVENANCE_REPLAY: 800.0,
            PerformanceCategory.FASTLANE_CACHE: 20.0,
            PerformanceCategory.PROVIDER_RUNTIME: 2000.0,
            PerformanceCategory.DISTRIBUTED_LATENCY: 300.0,
            PerformanceCategory.ENVELOPE_PROCESSING: 100.0,
            PerformanceCategory.GOVERNANCE_ENFORCEMENT: 200.0,
            PerformanceCategory.OBSERVABILITY: 100.0,
        },
        throughput_targets={
            PerformanceCategory.ROUTING: 500.0,
            PerformanceCategory.SCHEMA_VALIDATION: 250.0,
            PerformanceCategory.CERTIFICATION_VALIDATION: 50.0,
            PerformanceCategory.PROVENANCE_REPLAY: 25.0,
            PerformanceCategory.FASTLANE_CACHE: 5000.0,
            PerformanceCategory.PROVIDER_RUNTIME: 5.0,
            PerformanceCategory.DISTRIBUTED_LATENCY: 50.0,
            PerformanceCategory.ENVELOPE_PROCESSING: 250.0,
            PerformanceCategory.GOVERNANCE_ENFORCEMENT: 100.0,
            PerformanceCategory.OBSERVABILITY: 500.0,
        },
        error_rate_targets={
            PerformanceCategory.ROUTING: 0.5,
            PerformanceCategory.SCHEMA_VALIDATION: 0.1,
            PerformanceCategory.CERTIFICATION_VALIDATION: 0.05,
            PerformanceCategory.PROVENANCE_REPLAY: 0.05,
            PerformanceCategory.FASTLANE_CACHE: 0.0,
            PerformanceCategory.PROVIDER_RUNTIME: 0.5,
            PerformanceCategory.DISTRIBUTED_LATENCY: 0.5,
            PerformanceCategory.ENVELOPE_PROCESSING: 0.1,
            PerformanceCategory.GOVERNANCE_ENFORCEMENT: 0.05,
            PerformanceCategory.OBSERVABILITY: 0.5,
        },
        cache_hit_targets={
            PerformanceCategory.ROUTING: 0.8,
            PerformanceCategory.SCHEMA_VALIDATION: 0.85,
            PerformanceCategory.CERTIFICATION_VALIDATION: 0.8,
            PerformanceCategory.PROVENANCE_REPLAY: 0.7,
            PerformanceCategory.FASTLANE_CACHE: 0.9,
            PerformanceCategory.PROVIDER_RUNTIME: 0.0,
            PerformanceCategory.DISTRIBUTED_LATENCY: 0.7,
            PerformanceCategory.ENVELOPE_PROCESSING: 0.8,
            PerformanceCategory.GOVERNANCE_ENFORCEMENT: 0.8,
            PerformanceCategory.OBSERVABILITY: 0.8,
        },
        level_thresholds={
            CertificationLevel.LEVEL_0: 0.0,
            CertificationLevel.LEVEL_1: 50.0,
            CertificationLevel.LEVEL_2: 70.0,
            CertificationLevel.LEVEL_3: 85.0,
            CertificationLevel.LEVEL_4: 95.0,
            CertificationLevel.LEVEL_5: 99.0,
        },
    )
