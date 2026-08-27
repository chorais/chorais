"""
Runtime Performance Certification Engine for CEIT-2.8.10

Orchestrates performance certification across all subsystems.
Integrates with observability, routing, schema, certification, provenance,
fastlane, providers, chaos, and distributed systems.
"""

import uuid
from typing import Dict, List, Optional, Tuple
from datetime import datetime, timezone
from collections import defaultdict

from chorais.performance.certification_models import (
    CertificationLevel,
    CertificationScore,
    PerformanceCategory,
    PerformanceMetrics,
    PerformanceSLO,
    PerformanceProfile,
    LatencyPercentiles,
    ThroughputMetrics,
    get_default_slos,
    get_baseline_profile,
    DistributedPerformanceMetrics,
    LoadTestResult,
    StressTestResult,
)


class PerformanceCertificationEngine:
    """Certification engine for runtime performance."""

    def __init__(self):
        """Initialize the certification engine."""
        self.metrics_store: Dict[str, PerformanceMetrics] = {}
        self.historical_metrics: Dict[str, List[PerformanceMetrics]] = defaultdict(list)
        self.certification_scores: Dict[str, CertificationScore] = {}
        self.slos: Dict[PerformanceCategory, PerformanceSLO] = get_default_slos()
        self.profile: PerformanceProfile = get_baseline_profile()
        self.load_test_results: Dict[str, LoadTestResult] = {}
        self.stress_test_results: Dict[str, StressTestResult] = {}
        self.distributed_metrics: Dict[str, DistributedPerformanceMetrics] = {}

    def add_performance_metric(self, metric: PerformanceMetrics) -> None:
        """Add a performance metric measurement."""
        metric_key = self._metric_key(metric)
        self.metrics_store[metric_key] = metric
        self.historical_metrics[metric_key].append(metric)

    def get_performance_metric(self, category: PerformanceCategory, node_id: Optional[str] = None, 
                              provider_id: Optional[str] = None) -> Optional[PerformanceMetrics]:
        """Get the latest performance metric for a category."""
        metric_key = self._metric_key_from_params(category, node_id, provider_id)
        return self.metrics_store.get(metric_key)

    def get_historical_metrics(self, category: PerformanceCategory, node_id: Optional[str] = None,
                               provider_id: Optional[str] = None, limit: int = 100) -> List[PerformanceMetrics]:
        """Get historical metrics for a category."""
        metric_key = self._metric_key_from_params(category, node_id, provider_id)
        return self.historical_metrics[metric_key][-limit:]

    def certify_performance(self, node_id: Optional[str] = None) -> CertificationScore:
        """
        Calculate certification score for a node or system-wide.
        
        Returns certification level based on SLO compliance and performance profiles.
        """
        # Gather metrics for all categories
        metrics = self._gather_metrics(node_id)

        # Calculate individual category scores
        category_scores = {}
        slo_compliance_count = 0
        slo_total_count = 0

        for category in PerformanceCategory:
            metric = metrics.get(category)
            if metric:
                score = self._score_metric(metric, category)
                category_scores[category] = score
                
                # Check SLO compliance
                slo = self.slos.get(category)
                if slo:
                    slo_total_count += 1
                    if (slo.meets_latency(metric.latency) and
                        slo.meets_throughput(metric.throughput) and
                        slo.meets_error_rate(metric.error_rate_percent) and
                        slo.meets_cache_hit(metric.cache_hit_rate)):
                        slo_compliance_count += 1

        # Calculate overall score (weighted average)
        overall_score = self._calculate_weighted_score(category_scores)

        # Determine certification level
        certification_level = self._determine_certification_level(overall_score)

        # Calculate SLO compliance percentage
        slo_compliance_percent = (slo_compliance_count / slo_total_count * 100.0) if slo_total_count > 0 else 0.0

        cert_score = CertificationScore(
            certification_level=certification_level,
            overall_score=overall_score,
            routing_score=category_scores.get(PerformanceCategory.ROUTING, 0.0),
            schema_validation_score=category_scores.get(PerformanceCategory.SCHEMA_VALIDATION, 0.0),
            certification_validation_score=category_scores.get(PerformanceCategory.CERTIFICATION_VALIDATION, 0.0),
            provenance_replay_score=category_scores.get(PerformanceCategory.PROVENANCE_REPLAY, 0.0),
            fastlane_cache_score=category_scores.get(PerformanceCategory.FASTLANE_CACHE, 0.0),
            provider_runtime_score=category_scores.get(PerformanceCategory.PROVIDER_RUNTIME, 0.0),
            distributed_latency_score=category_scores.get(PerformanceCategory.DISTRIBUTED_LATENCY, 0.0),
            envelope_processing_score=category_scores.get(PerformanceCategory.ENVELOPE_PROCESSING, 0.0),
            governance_enforcement_score=category_scores.get(PerformanceCategory.GOVERNANCE_ENFORCEMENT, 0.0),
            observability_score=category_scores.get(PerformanceCategory.OBSERVABILITY, 0.0),
            slo_compliance_percent=slo_compliance_percent,
        )

        # Store certification score
        score_key = node_id or "system"
        self.certification_scores[score_key] = cert_score

        return cert_score

    def get_certification_score(self, node_id: Optional[str] = None) -> Optional[CertificationScore]:
        """Get the latest certification score."""
        score_key = node_id or "system"
        return self.certification_scores.get(score_key)

    def store_load_test_result(self, result: LoadTestResult) -> None:
        """Store results from a load testing run."""
        self.load_test_results[result.test_id] = result

    def get_load_test_result(self, test_id: str) -> Optional[LoadTestResult]:
        """Get a load test result."""
        return self.load_test_results.get(test_id)

    def store_stress_test_result(self, result: StressTestResult) -> None:
        """Store results from a stress testing run."""
        self.stress_test_results[result.test_id] = result

    def get_stress_test_result(self, test_id: str) -> Optional[StressTestResult]:
        """Get a stress test result."""
        return self.stress_test_results.get(test_id)

    def store_distributed_metrics(self, node_id: str, metrics: DistributedPerformanceMetrics) -> None:
        """Store distributed performance metrics."""
        self.distributed_metrics[node_id] = metrics

    def get_distributed_metrics(self, node_id: str) -> Optional[DistributedPerformanceMetrics]:
        """Get distributed performance metrics for a node."""
        return self.distributed_metrics.get(node_id)

    def calculate_performance_degradation(self, baseline_metrics: Dict[str, PerformanceMetrics],
                                         current_metrics: Dict[str, PerformanceMetrics]) -> Dict[str, float]:
        """
        Calculate performance degradation percentage between baseline and current metrics.
        
        Returns dict mapping category → degradation percentage (0-100).
        """
        degradation = {}
        for category_str, current_metric in current_metrics.items():
            baseline_metric = baseline_metrics.get(category_str)
            if not baseline_metric:
                continue

            # Calculate latency degradation (higher is worse)
            latency_degradation = ((current_metric.latency.p99 - baseline_metric.latency.p99) / 
                                  baseline_metric.latency.p99 * 100.0) if baseline_metric.latency.p99 > 0 else 0.0

            # Calculate throughput degradation (lower is worse, so negate)
            throughput_degradation = ((baseline_metric.throughput.ops_per_sec - current_metric.throughput.ops_per_sec) /
                                     baseline_metric.throughput.ops_per_sec * 100.0) if baseline_metric.throughput.ops_per_sec > 0 else 0.0

            # Calculate error rate degradation
            error_degradation = current_metric.error_rate_percent - baseline_metric.error_rate_percent

            # Combine into overall degradation (weighted average)
            overall_degradation = (latency_degradation * 0.4 + throughput_degradation * 0.4 + error_degradation * 0.2)
            degradation[category_str] = max(0.0, overall_degradation)  # Floor at 0

        return degradation

    def should_cascade_metric_to_routing(self, metric: PerformanceMetrics) -> bool:
        """Determine if a metric should update routing decisions."""
        # Cascade if performance has significantly degraded
        if metric.error_rate_percent > 1.0:
            return True
        if metric.latency.p99 > 1000.0:  # > 1 second
            return True
        return False

    def should_cascade_metric_to_governance(self, metric: PerformanceMetrics) -> bool:
        """Determine if a metric should trigger governance enforcement."""
        # Trigger if SLO violated
        slo = self.slos.get(metric.category)
        if slo:
            if not slo.meets_latency(metric.latency) or not slo.meets_error_rate(metric.error_rate_percent):
                return True
        return False

    def adjust_fastlane_ttl(self, category: PerformanceCategory, metric: PerformanceMetrics) -> Optional[int]:
        """
        Suggest TTL adjustment for fastlane caches based on performance metrics.
        
        Returns suggested TTL in seconds, or None if no adjustment needed.
        """
        if category != PerformanceCategory.FASTLANE_CACHE:
            return None

        # If cache hit rate is low, increase TTL (default 300s)
        if metric.cache_hit_rate < 0.7:
            return 600  # Increase to 10 minutes

        # If cache hit rate is high, can reduce TTL
        if metric.cache_hit_rate > 0.95:
            return 150  # Reduce to 2.5 minutes

        return None

    def reset_certification_engine(self) -> None:
        """Reset engine state (for testing)."""
        self.metrics_store.clear()
        self.historical_metrics.clear()
        self.certification_scores.clear()
        self.load_test_results.clear()
        self.stress_test_results.clear()
        self.distributed_metrics.clear()

    # Private methods

    def _metric_key(self, metric: PerformanceMetrics) -> str:
        """Generate a unique key for storing metrics."""
        parts = [metric.category.value]
        if metric.node_id:
            parts.append(f"node_{metric.node_id}")
        if metric.provider_id:
            parts.append(f"provider_{metric.provider_id}")
        if metric.subsystem:
            parts.append(f"subsystem_{metric.subsystem}")
        return ":".join(parts)

    def _metric_key_from_params(self, category: PerformanceCategory, node_id: Optional[str],
                               provider_id: Optional[str]) -> str:
        """Generate metric key from parameters."""
        parts = [category.value]
        if node_id:
            parts.append(f"node_{node_id}")
        if provider_id:
            parts.append(f"provider_{provider_id}")
        return ":".join(parts)

    def _gather_metrics(self, node_id: Optional[str]) -> Dict[PerformanceCategory, PerformanceMetrics]:
        """Gather latest metrics for all categories."""
        metrics = {}
        for category in PerformanceCategory:
            metric = self.get_performance_metric(category, node_id)
            if metric:
                metrics[category] = metric
        return metrics

    def _score_metric(self, metric: PerformanceMetrics, category: PerformanceCategory) -> float:
        """
        Score a single metric (0-100).
        
        Factors:
        - Latency: Lower is better, scaled to profile targets
        - Throughput: Higher is better, scaled to profile targets
        - Error rate: Lower is better
        - Cache hit rate: Higher is better
        """
        score = 100.0

        # Latency scoring (weight 40%)
        latency_target = self.profile.latency_targets.get(category, 1000.0)
        latency_ratio = metric.latency.p99 / latency_target
        latency_score = max(0.0, 100.0 * (1.0 - latency_ratio)) * 0.4
        score = latency_score

        # Throughput scoring (weight 30%)
        throughput_target = self.profile.throughput_targets.get(category, 1.0)
        if throughput_target > 0:
            throughput_ratio = min(1.0, metric.throughput.ops_per_sec / throughput_target)
            throughput_score = throughput_ratio * 100.0 * 0.3
            score += throughput_score

        # Error rate scoring (weight 20%)
        error_rate_target = self.profile.error_rate_targets.get(category, 1.0)
        error_ratio = metric.error_rate_percent / error_rate_target if error_rate_target > 0 else 0.0
        error_score = max(0.0, 100.0 * (1.0 - error_ratio)) * 0.2
        score += error_score

        # Cache hit rate scoring (weight 10%)
        cache_hit_target = self.profile.cache_hit_targets.get(category, 0.8)
        if cache_hit_target > 0:
            cache_ratio = min(1.0, metric.cache_hit_rate / cache_hit_target)
            cache_score = cache_ratio * 100.0 * 0.1
            score += cache_score

        return min(100.0, max(0.0, score))

    def _calculate_weighted_score(self, category_scores: Dict[PerformanceCategory, float]) -> float:
        """Calculate weighted overall score."""
        if not category_scores:
            return 0.0

        # Weight categories
        weights = {
            PerformanceCategory.ROUTING: 0.15,
            PerformanceCategory.SCHEMA_VALIDATION: 0.10,
            PerformanceCategory.CERTIFICATION_VALIDATION: 0.10,
            PerformanceCategory.PROVENANCE_REPLAY: 0.10,
            PerformanceCategory.FASTLANE_CACHE: 0.15,
            PerformanceCategory.PROVIDER_RUNTIME: 0.10,
            PerformanceCategory.DISTRIBUTED_LATENCY: 0.10,
            PerformanceCategory.ENVELOPE_PROCESSING: 0.08,
            PerformanceCategory.GOVERNANCE_ENFORCEMENT: 0.08,
            PerformanceCategory.OBSERVABILITY: 0.04,
        }

        weighted_sum = 0.0
        total_weight = 0.0
        for category, score in category_scores.items():
            weight = weights.get(category, 0.0)
            weighted_sum += score * weight
            total_weight += weight

        return weighted_sum / total_weight if total_weight > 0 else 0.0

    def _determine_certification_level(self, overall_score: float) -> CertificationLevel:
        """Determine certification level based on overall score."""
        thresholds = self.profile.level_thresholds

        if overall_score >= thresholds[CertificationLevel.LEVEL_5]:
            return CertificationLevel.LEVEL_5
        elif overall_score >= thresholds[CertificationLevel.LEVEL_4]:
            return CertificationLevel.LEVEL_4
        elif overall_score >= thresholds[CertificationLevel.LEVEL_3]:
            return CertificationLevel.LEVEL_3
        elif overall_score >= thresholds[CertificationLevel.LEVEL_2]:
            return CertificationLevel.LEVEL_2
        elif overall_score >= thresholds[CertificationLevel.LEVEL_1]:
            return CertificationLevel.LEVEL_1
        else:
            return CertificationLevel.LEVEL_0


# Global singleton
_certification_engine: Optional[PerformanceCertificationEngine] = None


def get_certification_engine() -> PerformanceCertificationEngine:
    """Get the global certification engine instance."""
    global _certification_engine
    if _certification_engine is None:
        _certification_engine = PerformanceCertificationEngine()
    return _certification_engine


def reset_certification_engine() -> None:
    """Reset the certification engine (for testing)."""
    global _certification_engine
    if _certification_engine:
        _certification_engine.reset_certification_engine()
