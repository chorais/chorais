"""
Performance Certification Package for CEIT-2.8.10

Runtime Performance Certification Engine with load testing, stress testing,
latency/throughput certification, and presence UI.
"""

from chorais.performance.certification_models import (
    CertificationLevel,
    CertificationScore,
    PerformanceCategory,
    PerformanceMetrics,
    PerformanceSLO,
    PerformanceProfile,
    LatencyPercentiles,
    ThroughputMetrics,
    LoadTestScenario,
    LoadTestResult,
    StressTestResult,
    StressType,
    DistributedPerformanceMetrics,
    get_default_slos,
    get_baseline_profile,
)

from chorais.performance.certification_engine import (
    PerformanceCertificationEngine,
    get_certification_engine,
    reset_certification_engine,
)

from chorais.performance.load_engine import (
    LoadTestingEngine,
    get_load_engine,
    reset_load_engine,
)

from chorais.performance.stress_engine import (
    StressTestingEngine,
    get_stress_engine,
    reset_stress_engine,
)

from chorais.performance.latency_throughput_certification import (
    LatencyCertification,
    ThroughputCertification,
    PerformanceProfileManager,
    get_latency_certification,
    get_throughput_certification,
    get_profile_manager,
)

__all__ = [
    # Models
    "CertificationLevel",
    "CertificationScore",
    "PerformanceCategory",
    "PerformanceMetrics",
    "PerformanceSLO",
    "PerformanceProfile",
    "LatencyPercentiles",
    "ThroughputMetrics",
    "LoadTestScenario",
    "LoadTestResult",
    "StressTestResult",
    "StressType",
    "DistributedPerformanceMetrics",
    "get_default_slos",
    "get_baseline_profile",
    # Engines
    "PerformanceCertificationEngine",
    "get_certification_engine",
    "reset_certification_engine",
    "LoadTestingEngine",
    "get_load_engine",
    "reset_load_engine",
    "StressTestingEngine",
    "get_stress_engine",
    "reset_stress_engine",
    # Certification
    "LatencyCertification",
    "ThroughputCertification",
    "PerformanceProfileManager",
    "get_latency_certification",
    "get_throughput_certification",
    "get_profile_manager",
]
