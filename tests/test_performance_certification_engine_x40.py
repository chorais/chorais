"""
Test Suite for Performance Certification Engine (CEIT-2.8.10)

Tests certification scoring, SLO compliance, metric management,
and integration with other subsystems.
"""

import pytest
import asyncio
from datetime import datetime, timezone
import json

from chorais.performance.certification_engine import (
    PerformanceCertificationEngine,
    get_certification_engine,
    reset_certification_engine,
)
from chorais.performance.certification_models import (
    PerformanceMetrics,
    PerformanceCategory,
    LatencyPercentiles,
    ThroughputMetrics,
    CertificationLevel,
    PerformanceSLO,
    get_default_slos,
    get_baseline_profile,
)


@pytest.fixture(autouse=True)
def reset_engine():
    """Reset engine before each test."""
    reset_certification_engine()
    yield
    reset_certification_engine()


class TestPerformanceCertificationEngine:
    """Tests for PerformanceCertificationEngine."""

    def test_engine_singleton(self):
        """Test that get_certification_engine returns singleton."""
        engine1 = get_certification_engine()
        engine2 = get_certification_engine()
        assert engine1 is engine2

    def test_add_and_retrieve_metric(self):
        """Test adding and retrieving performance metrics."""
        engine = get_certification_engine()

        metric = PerformanceMetrics(
            category=PerformanceCategory.ROUTING,
            latency=LatencyPercentiles(p50=10.0, p90=20.0, p95=25.0, p99=50.0, p999=100.0),
            throughput=ThroughputMetrics(ops_per_sec=1000.0),
            error_rate_percent=0.1,
            cache_hit_rate=0.9,
        )

        engine.add_performance_metric(metric)

        retrieved = engine.get_performance_metric(PerformanceCategory.ROUTING)
        assert retrieved is not None
        assert retrieved.category == PerformanceCategory.ROUTING
        assert retrieved.latency.p99 == 50.0
        assert retrieved.throughput.ops_per_sec == 1000.0

    def test_historical_metrics_tracking(self):
        """Test that historical metrics are tracked."""
        engine = get_certification_engine()

        for i in range(5):
            metric = PerformanceMetrics(
                category=PerformanceCategory.ROUTING,
                latency=LatencyPercentiles(
                    p50=10.0 + i,
                    p90=20.0 + i,
                    p95=25.0 + i,
                    p99=50.0 + i,
                    p999=100.0 + i,
                ),
                throughput=ThroughputMetrics(ops_per_sec=1000.0 - i * 10),
                error_rate_percent=0.1 * (1 + i),
            )
            engine.add_performance_metric(metric)

        history = engine.get_historical_metrics(PerformanceCategory.ROUTING)
        assert len(history) == 5
        assert history[0].latency.p99 == 50.0
        assert history[4].latency.p99 == 54.0

    def test_certify_performance_basic(self):
        """Test basic performance certification."""
        engine = get_certification_engine()

        # Add metrics for all categories
        for category in PerformanceCategory:
            metric = PerformanceMetrics(
                category=category,
                latency=LatencyPercentiles(p50=10.0, p90=20.0, p95=25.0, p99=50.0, p999=100.0),
                throughput=ThroughputMetrics(ops_per_sec=500.0),
                error_rate_percent=0.1,
                cache_hit_rate=0.9,
            )
            engine.add_performance_metric(metric)

        cert_score = engine.certify_performance()

        assert cert_score is not None
        assert cert_score.certification_level != CertificationLevel.LEVEL_0
        assert cert_score.overall_score > 0.0
        assert cert_score.routing_score > 0.0
        assert cert_score.slo_compliance_percent > 0.0

    def test_certification_level_assignment(self):
        """Test that certification levels are correctly assigned based on score."""
        engine = get_certification_engine()

        # Test LEVEL_0 (poor performance)
        for category in PerformanceCategory:
            metric = PerformanceMetrics(
                category=category,
                latency=LatencyPercentiles(p50=10000.0, p90=20000.0, p95=25000.0, p99=50000.0, p999=100000.0),
                throughput=ThroughputMetrics(ops_per_sec=0.1),
                error_rate_percent=100.0,
                cache_hit_rate=0.0,
            )
            engine.add_performance_metric(metric)

        score = engine.certify_performance()
        assert score.certification_level == CertificationLevel.LEVEL_0
        assert score.overall_score < 50.0

        # Reset for next test
        reset_certification_engine()
        engine = get_certification_engine()

        # Test LEVEL_5 (excellent performance)
        for category in PerformanceCategory:
            metric = PerformanceMetrics(
                category=category,
                latency=LatencyPercentiles(p50=1.0, p90=2.0, p95=3.0, p99=5.0, p999=10.0),
                throughput=ThroughputMetrics(ops_per_sec=10000.0),
                error_rate_percent=0.0,
                cache_hit_rate=0.99,
            )
            engine.add_performance_metric(metric)

        score = engine.certify_performance()
        # Excellent performance reaches at least LEVEL_4
        assert score.certification_level in [CertificationLevel.LEVEL_4, CertificationLevel.LEVEL_5]
        assert score.overall_score > 90.0

    def test_slo_compliance_calculation(self):
        """Test SLO compliance percentage calculation."""
        engine = get_certification_engine()

        # Add metrics that meet SLOs
        for category in PerformanceCategory:
            slo = engine.slos.get(category)
            if slo:
                metric = PerformanceMetrics(
                    category=category,
                    latency=LatencyPercentiles(
                        p50=slo.max_latency_p99 * 0.5,
                        p90=slo.max_latency_p99 * 0.7,
                        p95=slo.max_latency_p99 * 0.8,
                        p99=slo.max_latency_p99 * 0.9,
                        p999=slo.max_latency_p99,
                    ),
                    throughput=ThroughputMetrics(ops_per_sec=slo.min_throughput_ops_sec * 2),
                    error_rate_percent=slo.max_error_rate_percent * 0.5,
                    cache_hit_rate=slo.min_cache_hit_rate * 1.1,
                )
                engine.add_performance_metric(metric)

        score = engine.certify_performance()
        assert score.slo_compliance_percent == 100.0

    def test_performance_degradation_calculation(self):
        """Test performance degradation calculation."""
        engine = get_certification_engine()

        baseline_metrics = {
            "routing": PerformanceMetrics(
                category=PerformanceCategory.ROUTING,
                latency=LatencyPercentiles(p50=10.0, p90=20.0, p95=25.0, p99=50.0, p999=100.0),
                throughput=ThroughputMetrics(ops_per_sec=1000.0),
                error_rate_percent=0.1,
            ),
        }

        degraded_metrics = {
            "routing": PerformanceMetrics(
                category=PerformanceCategory.ROUTING,
                latency=LatencyPercentiles(p50=20.0, p90=40.0, p95=50.0, p99=100.0, p999=200.0),
                throughput=ThroughputMetrics(ops_per_sec=500.0),
                error_rate_percent=0.5,
            ),
        }

        degradation = engine.calculate_performance_degradation(baseline_metrics, degraded_metrics)

        assert "routing" in degradation
        assert degradation["routing"] > 0.0  # Performance degraded

    def test_cascade_to_routing_decision(self):
        """Test decision to cascade metrics to routing."""
        engine = get_certification_engine()

        # Metric with high error rate should cascade
        metric_high_error = PerformanceMetrics(
            category=PerformanceCategory.ROUTING,
            latency=LatencyPercentiles(p50=10.0, p90=20.0, p95=25.0, p99=50.0, p999=100.0),
            throughput=ThroughputMetrics(ops_per_sec=1000.0),
            error_rate_percent=2.0,
        )

        assert engine.should_cascade_metric_to_routing(metric_high_error) is True

        # Metric with high latency should cascade
        metric_high_latency = PerformanceMetrics(
            category=PerformanceCategory.ROUTING,
            latency=LatencyPercentiles(p50=100.0, p90=500.0, p95=600.0, p99=1500.0, p999=2000.0),
            throughput=ThroughputMetrics(ops_per_sec=1000.0),
            error_rate_percent=0.1,
        )

        assert engine.should_cascade_metric_to_routing(metric_high_latency) is True

        # Good metric should not cascade
        metric_good = PerformanceMetrics(
            category=PerformanceCategory.ROUTING,
            latency=LatencyPercentiles(p50=5.0, p90=10.0, p95=15.0, p99=20.0, p999=50.0),
            throughput=ThroughputMetrics(ops_per_sec=1000.0),
            error_rate_percent=0.01,
        )

        assert engine.should_cascade_metric_to_routing(metric_good) is False

    def test_cascade_to_governance_decision(self):
        """Test decision to cascade metrics to governance."""
        engine = get_certification_engine()

        # Metric violating SLO should cascade
        slo = engine.slos[PerformanceCategory.ROUTING]
        metric_violates_slo = PerformanceMetrics(
            category=PerformanceCategory.ROUTING,
            latency=LatencyPercentiles(
                p50=100.0,
                p90=200.0,
                p95=250.0,
                p99=slo.max_latency_p99 * 2,  # Violate SLO
                p999=5000.0,
            ),
            throughput=ThroughputMetrics(ops_per_sec=1000.0),
            error_rate_percent=0.1,
        )

        assert engine.should_cascade_metric_to_governance(metric_violates_slo) is True

    def test_fastlane_ttl_adjustment(self):
        """Test fastlane TTL adjustment suggestions."""
        engine = get_certification_engine()

        # Low cache hit rate should suggest longer TTL
        metric_low_hit = PerformanceMetrics(
            category=PerformanceCategory.FASTLANE_CACHE,
            latency=LatencyPercentiles(p50=1.0, p90=2.0, p95=3.0, p99=5.0, p999=10.0),
            throughput=ThroughputMetrics(ops_per_sec=5000.0),
            error_rate_percent=0.0,
            cache_hit_rate=0.6,
        )

        ttl = engine.adjust_fastlane_ttl(PerformanceCategory.FASTLANE_CACHE, metric_low_hit)
        assert ttl == 600  # Increase to 10 minutes

        # High cache hit rate should suggest shorter TTL
        metric_high_hit = PerformanceMetrics(
            category=PerformanceCategory.FASTLANE_CACHE,
            latency=LatencyPercentiles(p50=1.0, p90=2.0, p95=3.0, p99=5.0, p999=10.0),
            throughput=ThroughputMetrics(ops_per_sec=5000.0),
            error_rate_percent=0.0,
            cache_hit_rate=0.98,
        )

        ttl = engine.adjust_fastlane_ttl(PerformanceCategory.FASTLANE_CACHE, metric_high_hit)
        assert ttl == 150  # Reduce to 2.5 minutes

    def test_metric_serialization(self):
        """Test metric serialization and deserialization."""
        engine = get_certification_engine()

        metric = PerformanceMetrics(
            category=PerformanceCategory.ROUTING,
            latency=LatencyPercentiles(p50=10.0, p90=20.0, p95=25.0, p99=50.0, p999=100.0),
            throughput=ThroughputMetrics(ops_per_sec=1000.0),
            error_rate_percent=0.1,
            cache_hit_rate=0.9,
            node_id="node_1",
            provider_id="provider_1",
        )

        engine.add_performance_metric(metric)

        # Serialize to dict
        metric_dict = metric.to_dict()
        assert isinstance(metric_dict, dict)
        assert metric_dict["category"] == "routing"
        assert metric_dict["latency"]["p99"] == 50.0

        # Deserialize from dict
        restored_metric = PerformanceMetrics.from_dict(metric_dict)
        assert restored_metric.category == metric.category
        assert restored_metric.latency.p99 == metric.latency.p99
        assert restored_metric.node_id == metric.node_id

    def test_deterministic_json_serialization(self):
        """Test that JSON serialization is deterministic."""
        metric = PerformanceMetrics(
            category=PerformanceCategory.ROUTING,
            latency=LatencyPercentiles(p50=10.0, p90=20.0, p95=25.0, p99=50.0, p999=100.0),
            throughput=ThroughputMetrics(ops_per_sec=1000.0),
            error_rate_percent=0.1,
        )

        dict1 = metric.to_dict()
        dict2 = metric.to_dict()

        json1 = json.dumps(dict1, sort_keys=True)
        json2 = json.dumps(dict2, sort_keys=True)

        assert json1 == json2

    def test_multiple_nodes_certification(self):
        """Test certification for multiple nodes."""
        engine = get_certification_engine()

        # Add metrics for node_1
        metric_node1 = PerformanceMetrics(
            category=PerformanceCategory.ROUTING,
            latency=LatencyPercentiles(p50=10.0, p90=20.0, p95=25.0, p99=50.0, p999=100.0),
            throughput=ThroughputMetrics(ops_per_sec=1000.0),
            error_rate_percent=0.1,
            node_id="node_1",
        )
        engine.add_performance_metric(metric_node1)

        # Add metrics for node_2
        metric_node2 = PerformanceMetrics(
            category=PerformanceCategory.ROUTING,
            latency=LatencyPercentiles(p50=5.0, p90=10.0, p95=15.0, p99=20.0, p999=50.0),
            throughput=ThroughputMetrics(ops_per_sec=2000.0),
            error_rate_percent=0.05,
            node_id="node_2",
        )
        engine.add_performance_metric(metric_node2)

        # Get metrics by node
        retrieved_node1 = engine.get_performance_metric(PerformanceCategory.ROUTING, node_id="node_1")
        retrieved_node2 = engine.get_performance_metric(PerformanceCategory.ROUTING, node_id="node_2")

        assert retrieved_node1.node_id == "node_1"
        assert retrieved_node2.node_id == "node_2"
        assert retrieved_node1.latency.p99 > retrieved_node2.latency.p99
