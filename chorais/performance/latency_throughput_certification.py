"""
Latency and Throughput Certification for CEIT-2.8.10

Specialized certification for latency percentiles and throughput metrics.
Compares against performance profiles and SLOs.
"""

from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass
from datetime import datetime, timezone

from chorais.performance.certification_models import (
    PerformanceCategory,
    PerformanceMetrics,
    LatencyPercentiles,
    ThroughputMetrics,
    PerformanceProfile,
    PerformanceSLO,
    get_default_slos,
    get_baseline_profile,
)


class LatencyCertification:
    """Certification for latency performance."""

    def __init__(self, slos: Optional[Dict[PerformanceCategory, PerformanceSLO]] = None):
        """Initialize latency certification."""
        self.slos = slos or get_default_slos()

    def certify_latency(self, metric: PerformanceMetrics) -> Tuple[bool, Dict[str, any]]:
        """
        Certify latency for a metric.

        Returns:
            Tuple of (is_certified, details)
        """
        slo = self.slos.get(metric.category)
        if not slo:
            return False, {"error": "No SLO defined for category"}

        details = {
            "category": metric.category.value,
            "p50": metric.latency.p50,
            "p90": metric.latency.p90,
            "p95": metric.latency.p95,
            "p99": metric.latency.p99,
            "p999": metric.latency.p999,
            "slo_p99": slo.max_latency_p99,
            "meets_slo": slo.meets_latency(metric.latency),
        }

        return slo.meets_latency(metric.latency), details

    def get_latency_percentile_score(self, metric: PerformanceMetrics, 
                                     profile: Optional[PerformanceProfile] = None) -> float:
        """
        Score latency performance based on percentiles.
        
        Returns score 0-100 where 100 is best.
        """
        if not profile:
            profile = get_baseline_profile()

        target_latency = profile.latency_targets.get(metric.category, 1000.0)
        if target_latency <= 0:
            return 0.0

        # Use p99 as primary metric
        latency_ratio = metric.latency.p99 / target_latency

        # Score based on deviation from target
        if latency_ratio <= 0.5:
            return 100.0  # Better than 50% of target
        elif latency_ratio <= 1.0:
            return 100.0 * (1.0 - (latency_ratio - 0.5) * 0.5)
        elif latency_ratio <= 2.0:
            return 50.0 * (1.0 - (latency_ratio - 1.0))
        else:
            return 0.0  # Worse than 2x target

    def get_cold_start_latency(self, measurements: List[float]) -> Optional[float]:
        """Get the cold start latency (first measurement typically)."""
        if measurements:
            return measurements[0]
        return None

    def get_percentile_distribution(self, percentiles: LatencyPercentiles) -> Dict[str, float]:
        """Get percentile distribution as dict."""
        return {
            "p50": percentiles.p50,
            "p90": percentiles.p90,
            "p95": percentiles.p95,
            "p99": percentiles.p99,
            "p999": percentiles.p999,
            "min": percentiles.min,
            "max": percentiles.max,
        }


class ThroughputCertification:
    """Certification for throughput performance."""

    def __init__(self, slos: Optional[Dict[PerformanceCategory, PerformanceSLO]] = None):
        """Initialize throughput certification."""
        self.slos = slos or get_default_slos()

    def certify_throughput(self, metric: PerformanceMetrics) -> Tuple[bool, Dict[str, any]]:
        """
        Certify throughput for a metric.

        Returns:
            Tuple of (is_certified, details)
        """
        slo = self.slos.get(metric.category)
        if not slo:
            return False, {"error": "No SLO defined for category"}

        details = {
            "category": metric.category.value,
            "ops_per_sec": metric.throughput.ops_per_sec,
            "ops_per_min": metric.throughput.ops_per_min,
            "ops_per_hour": metric.throughput.ops_per_hour,
            "slo_ops_per_sec": slo.min_throughput_ops_sec,
            "meets_slo": slo.meets_throughput(metric.throughput),
            "sustained_throughput": metric.throughput.sustained_throughput,
            "burst_throughput": metric.throughput.burst_throughput,
        }

        return slo.meets_throughput(metric.throughput), details

    def get_throughput_score(self, metric: PerformanceMetrics,
                            profile: Optional[PerformanceProfile] = None) -> float:
        """
        Score throughput performance.
        
        Returns score 0-100 where 100 is best.
        """
        if not profile:
            profile = get_baseline_profile()

        target_throughput = profile.throughput_targets.get(metric.category, 1.0)
        if target_throughput <= 0:
            return 0.0

        throughput_ratio = metric.throughput.ops_per_sec / target_throughput

        # Score based on achievement vs target
        if throughput_ratio >= 2.0:
            return 100.0  # Better than 200% of target
        elif throughput_ratio >= 1.0:
            return 50.0 + 50.0 * (throughput_ratio - 1.0)
        elif throughput_ratio >= 0.5:
            return 50.0 * throughput_ratio
        else:
            return 0.0  # Worse than 50% of target

    def get_sustained_vs_burst_ratio(self, throughput: ThroughputMetrics) -> float:
        """
        Get ratio of sustained to burst throughput.
        
        Closer to 1.0 means more consistent performance.
        """
        if throughput.burst_throughput <= 0:
            return 0.0
        return throughput.sustained_throughput / throughput.burst_throughput

    def calculate_sustained_throughput(self, measurements: List[int], window_size: int = 100) -> float:
        """
        Calculate sustained throughput using sliding window (p95).
        
        Args:
            measurements: List of per-second operation counts
            window_size: Size of sliding window in seconds
            
        Returns:
            Sustained throughput in ops/sec
        """
        if len(measurements) < window_size:
            return sum(measurements) / len(measurements)

        windows = []
        for i in range(len(measurements) - window_size + 1):
            window_sum = sum(measurements[i:i+window_size])
            windows.append(window_sum / window_size)

        # Return 95th percentile (sustained is not peak, but high-sustained)
        windows.sort()
        idx = int(0.95 * len(windows))
        return windows[min(idx, len(windows) - 1)]


class PerformanceProfileManager:
    """Manages and validates performance profiles."""

    def __init__(self):
        """Initialize profile manager."""
        self.profiles: Dict[str, PerformanceProfile] = {}
        self.active_profile_name = "baseline"
        self._init_default_profiles()

    def _init_default_profiles(self) -> None:
        """Initialize default performance profiles."""
        # Baseline profile
        self.profiles["baseline"] = get_baseline_profile()

        # Optimized profile (stricter targets)
        optimized = PerformanceProfile(
            profile_name="optimized",
            latency_targets={
                PerformanceCategory.ROUTING: 50.0,
                PerformanceCategory.SCHEMA_VALIDATION: 75.0,
                PerformanceCategory.CERTIFICATION_VALIDATION: 150.0,
                PerformanceCategory.PROVENANCE_REPLAY: 400.0,
                PerformanceCategory.FASTLANE_CACHE: 10.0,
                PerformanceCategory.PROVIDER_RUNTIME: 1000.0,
                PerformanceCategory.DISTRIBUTED_LATENCY: 150.0,
                PerformanceCategory.ENVELOPE_PROCESSING: 50.0,
                PerformanceCategory.GOVERNANCE_ENFORCEMENT: 100.0,
                PerformanceCategory.OBSERVABILITY: 50.0,
            },
            throughput_targets={
                PerformanceCategory.ROUTING: 1000.0,
                PerformanceCategory.SCHEMA_VALIDATION: 500.0,
                PerformanceCategory.CERTIFICATION_VALIDATION: 100.0,
                PerformanceCategory.PROVENANCE_REPLAY: 50.0,
                PerformanceCategory.FASTLANE_CACHE: 10000.0,
                PerformanceCategory.PROVIDER_RUNTIME: 10.0,
                PerformanceCategory.DISTRIBUTED_LATENCY: 100.0,
                PerformanceCategory.ENVELOPE_PROCESSING: 500.0,
                PerformanceCategory.GOVERNANCE_ENFORCEMENT: 200.0,
                PerformanceCategory.OBSERVABILITY: 1000.0,
            },
            error_rate_targets={
                PerformanceCategory.ROUTING: 0.1,
                PerformanceCategory.SCHEMA_VALIDATION: 0.05,
                PerformanceCategory.CERTIFICATION_VALIDATION: 0.01,
                PerformanceCategory.PROVENANCE_REPLAY: 0.01,
                PerformanceCategory.FASTLANE_CACHE: 0.0,
                PerformanceCategory.PROVIDER_RUNTIME: 0.1,
                PerformanceCategory.DISTRIBUTED_LATENCY: 0.1,
                PerformanceCategory.ENVELOPE_PROCESSING: 0.05,
                PerformanceCategory.GOVERNANCE_ENFORCEMENT: 0.01,
                PerformanceCategory.OBSERVABILITY: 0.1,
            },
            cache_hit_targets={
                PerformanceCategory.ROUTING: 0.9,
                PerformanceCategory.SCHEMA_VALIDATION: 0.95,
                PerformanceCategory.CERTIFICATION_VALIDATION: 0.9,
                PerformanceCategory.PROVENANCE_REPLAY: 0.8,
                PerformanceCategory.FASTLANE_CACHE: 0.95,
                PerformanceCategory.PROVIDER_RUNTIME: 0.0,
                PerformanceCategory.DISTRIBUTED_LATENCY: 0.8,
                PerformanceCategory.ENVELOPE_PROCESSING: 0.9,
                PerformanceCategory.GOVERNANCE_ENFORCEMENT: 0.9,
                PerformanceCategory.OBSERVABILITY: 0.9,
            },
            level_thresholds={
                "level_0": 0.0,
                "level_1": 60.0,
                "level_2": 80.0,
                "level_3": 90.0,
                "level_4": 97.0,
                "level_5": 99.5,
            },
        )
        self.profiles["optimized"] = optimized

        # Enterprise profile (more relaxed but still high standards)
        enterprise = PerformanceProfile(
            profile_name="enterprise",
            latency_targets={k: v * 1.5 for k, v in self.profiles["baseline"].latency_targets.items()},
            throughput_targets={k: v * 0.8 for k, v in self.profiles["baseline"].throughput_targets.items()},
            error_rate_targets={k: v * 2.0 for k, v in self.profiles["baseline"].error_rate_targets.items()},
            cache_hit_targets={k: v * 0.9 for k, v in self.profiles["baseline"].cache_hit_targets.items()},
            level_thresholds={k: v for k, v in self.profiles["baseline"].level_thresholds.items()},
        )
        self.profiles["enterprise"] = enterprise

    def set_active_profile(self, profile_name: str) -> bool:
        """Set the active performance profile."""
        if profile_name not in self.profiles:
            return False
        self.active_profile_name = profile_name
        return True

    def get_active_profile(self) -> PerformanceProfile:
        """Get the active performance profile."""
        return self.profiles[self.active_profile_name]

    def get_profile(self, name: str) -> Optional[PerformanceProfile]:
        """Get a profile by name."""
        return self.profiles.get(name)

    def list_profiles(self) -> List[str]:
        """List all available profile names."""
        return list(self.profiles.keys())


# Global singletons
_latency_cert: Optional[LatencyCertification] = None
_throughput_cert: Optional[ThroughputCertification] = None
_profile_manager: Optional[PerformanceProfileManager] = None


def get_latency_certification() -> LatencyCertification:
    """Get the global latency certification instance."""
    global _latency_cert
    if _latency_cert is None:
        _latency_cert = LatencyCertification()
    return _latency_cert


def get_throughput_certification() -> ThroughputCertification:
    """Get the global throughput certification instance."""
    global _throughput_cert
    if _throughput_cert is None:
        _throughput_cert = ThroughputCertification()
    return _throughput_cert


def get_profile_manager() -> PerformanceProfileManager:
    """Get the global performance profile manager."""
    global _profile_manager
    if _profile_manager is None:
        _profile_manager = PerformanceProfileManager()
    return _profile_manager
