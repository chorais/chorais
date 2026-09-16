"""
Test Suite for Latency and Throughput Certification (CEIT-2.8.10)

Tests latency percentiles, throughput metrics, performance profiles,
and performance scoring.
"""

import pytest
from chorais.performance.certification_models import (
    PerformanceMetrics,
    PerformanceCategory,
    LatencyPercentiles,
    ThroughputMetrics,
    get_default_slos,
    get_baseline_profile,
)
from chorais.performance.latency_throughput_certification import (
    LatencyCertification,
    ThroughputCertification,
    PerformanceProfileManager,
    get_latency_certification,
    get_throughput_certification,
    get_profile_manager,
)


class TestLatencyCertification:
    """Tests for latency certification."""

    def test_latency_percentile_calculation(self):
        """Test latency percentile calculation from measurements."""
        measurements = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
        percentiles = LatencyPercentiles.from_measurements(measurements)

        assert percentiles.p50 == 5.0 or percentiles.p50 == 6.0  # Around median
        assert percentiles.p90 > percentiles.p50
        assert percentiles.p99 >= percentiles.p90
        assert percentiles.min == 1.0
        assert percentiles.max == 10.0

    def test_latency_certification_pass(self):
        """Test latency certification passes when within SLO."""
        latency_cert = get_latency_certification()

        metric = PerformanceMetrics(
            category=PerformanceCategory.ROUTING,
            latency=LatencyPercentiles(p50=20.0, p90=30.0, p95=40.0, p99=45.0, p999=50.0),
            throughput=ThroughputMetrics(ops_per_sec=1000.0),
            error_rate_percent=0.1,
        )

        is_certified, details = latency_cert.certify_latency(metric)
        assert is_certified is True
        assert details["meets_slo"] is True

    def test_latency_certification_fail(self):
        """Test latency certification fails when exceeding SLO."""
        latency_cert = get_latency_certification()

        metric = PerformanceMetrics(
            category=PerformanceCategory.ROUTING,
            latency=LatencyPercentiles(p50=100.0, p90=200.0, p95=250.0, p99=500.0, p999=1000.0),
            throughput=ThroughputMetrics(ops_per_sec=1000.0),
            error_rate_percent=0.1,
        )

        is_certified, details = latency_cert.certify_latency(metric)
        assert is_certified is False
        assert details["meets_slo"] is False

    def test_latency_percentile_score(self):
        """Test latency scoring."""
        latency_cert = get_latency_certification()
        profile = get_baseline_profile()

        # Good latency
        metric_good = PerformanceMetrics(
            category=PerformanceCategory.ROUTING,
            latency=LatencyPercentiles(p50=25.0, p90=40.0, p95=50.0, p99=50.0, p999=60.0),
            throughput=ThroughputMetrics(ops_per_sec=1000.0),
            error_rate_percent=0.1,
        )

        score_good = latency_cert.get_latency_percentile_score(metric_good, profile)
        assert score_good > 70.0

        # Poor latency
        metric_poor = PerformanceMetrics(
            category=PerformanceCategory.ROUTING,
            latency=LatencyPercentiles(p50=500.0, p90=1000.0, p95=1500.0, p99=2000.0, p999=3000.0),
            throughput=ThroughputMetrics(ops_per_sec=1000.0),
            error_rate_percent=0.1,
        )

        score_poor = latency_cert.get_latency_percentile_score(metric_poor, profile)
        assert score_poor < 50.0

    def test_percentile_distribution_retrieval(self):
        """Test getting percentile distribution."""
        latency_cert = get_latency_certification()

        percentiles = LatencyPercentiles(p50=10.0, p90=20.0, p95=25.0, p99=50.0, p999=100.0, min=5.0, max=150.0)
        distribution = latency_cert.get_percentile_distribution(percentiles)

        assert distribution["p50"] == 10.0
        assert distribution["p90"] == 20.0
        assert distribution["p99"] == 50.0
        assert distribution["min"] == 5.0
        assert distribution["max"] == 150.0


class TestThroughputCertification:
    """Tests for throughput certification."""

    def test_throughput_calculation(self):
        """Test throughput calculation from operations and duration."""
        throughput = ThroughputMetrics.from_operations(10000, 10.0)

        assert throughput.ops_per_sec == 1000.0
        assert throughput.ops_per_min == 60000.0
        assert throughput.ops_per_hour == 3600000.0

    def test_throughput_certification_pass(self):
        """Test throughput certification passes when above SLO."""
        throughput_cert = get_throughput_certification()

        metric = PerformanceMetrics(
            category=PerformanceCategory.ROUTING,
            latency=LatencyPercentiles(p50=10.0, p90=20.0, p95=25.0, p99=50.0, p999=100.0),
            throughput=ThroughputMetrics(ops_per_sec=2000.0),
            error_rate_percent=0.1,
        )

        is_certified, details = throughput_cert.certify_throughput(metric)
        assert is_certified is True
        assert details["meets_slo"] is True

    def test_throughput_certification_fail(self):
        """Test throughput certification fails when below SLO."""
        throughput_cert = get_throughput_certification()

        metric = PerformanceMetrics(
            category=PerformanceCategory.ROUTING,
            latency=LatencyPercentiles(p50=10.0, p90=20.0, p95=25.0, p99=50.0, p999=100.0),
            throughput=ThroughputMetrics(ops_per_sec=100.0),  # Below SLO
            error_rate_percent=0.1,
        )

        is_certified, details = throughput_cert.certify_throughput(metric)
        assert is_certified is False
        assert details["meets_slo"] is False

    def test_throughput_score(self):
        """Test throughput scoring."""
        throughput_cert = get_throughput_certification()
        profile = get_baseline_profile()

        # High throughput
        metric_high = PerformanceMetrics(
            category=PerformanceCategory.ROUTING,
            latency=LatencyPercentiles(p50=10.0, p90=20.0, p95=25.0, p99=50.0, p999=100.0),
            throughput=ThroughputMetrics(ops_per_sec=2000.0),
            error_rate_percent=0.1,
        )

        score_high = throughput_cert.get_throughput_score(metric_high, profile)
        assert score_high > 70.0

        # Low throughput
        metric_low = PerformanceMetrics(
            category=PerformanceCategory.ROUTING,
            latency=LatencyPercentiles(p50=10.0, p90=20.0, p95=25.0, p99=50.0, p999=100.0),
            throughput=ThroughputMetrics(ops_per_sec=100.0),
            error_rate_percent=0.1,
        )

        score_low = throughput_cert.get_throughput_score(metric_low, profile)
        assert score_low < 50.0

    def test_sustained_vs_burst_ratio(self):
        """Test sustained to burst throughput ratio."""
        throughput_cert = get_throughput_certification()

        # Consistent throughput (ratio close to 1.0)
        throughput_consistent = ThroughputMetrics(
            ops_per_sec=1000.0,
            sustained_throughput=950.0,
            burst_throughput=1000.0,
        )

        ratio = throughput_cert.get_sustained_vs_burst_ratio(throughput_consistent)
        assert ratio > 0.9

        # Bursty throughput (ratio lower)
        throughput_bursty = ThroughputMetrics(
            ops_per_sec=1000.0,
            sustained_throughput=500.0,
            burst_throughput=1000.0,
        )

        ratio = throughput_cert.get_sustained_vs_burst_ratio(throughput_bursty)
        assert ratio < 0.6

    def test_sustained_throughput_calculation(self):
        """Test sustained throughput calculation."""
        throughput_cert = get_throughput_certification()

        measurements = [100, 150, 200, 180, 190, 210, 200, 195, 205, 200]
        sustained = throughput_cert.calculate_sustained_throughput(measurements)

        assert sustained > 0.0
        assert sustained < max(measurements)


class TestPerformanceProfileManager:
    """Tests for performance profile management."""

    def test_profile_manager_singleton(self):
        """Test that profile manager is a singleton."""
        manager1 = get_profile_manager()
        manager2 = get_profile_manager()
        assert manager1 is manager2

    def test_list_profiles(self):
        """Test listing available profiles."""
        manager = get_profile_manager()

        profiles = manager.list_profiles()
        assert len(profiles) >= 3
        assert "baseline" in profiles
        assert "optimized" in profiles
        assert "enterprise" in profiles

    def test_get_profile(self):
        """Test retrieving a profile."""
        manager = get_profile_manager()

        baseline = manager.get_profile("baseline")
        assert baseline is not None
        assert baseline.profile_name == "baseline"

        optimized = manager.get_profile("optimized")
        assert optimized is not None
        assert optimized.profile_name == "optimized"

    def test_activate_profile(self):
        """Test activating a profile."""
        manager = get_profile_manager()

        assert manager.set_active_profile("optimized")
        assert manager.active_profile_name == "optimized"

        assert manager.set_active_profile("baseline")
        assert manager.active_profile_name == "baseline"

        # Invalid profile
        assert not manager.set_active_profile("nonexistent")
        assert manager.active_profile_name == "baseline"

    def test_profile_targets(self):
        """Test profile targets are correctly defined."""
        manager = get_profile_manager()

        baseline = manager.get_profile("baseline")
        optimized = manager.get_profile("optimized")

        # Optimized should have stricter (lower) latency targets
        for category in baseline.latency_targets:
            if category in optimized.latency_targets:
                # Most categories should have lower latency targets in optimized
                assert optimized.latency_targets[category] <= baseline.latency_targets[category]

    def test_profile_serialization(self):
        """Test profile serialization."""
        manager = get_profile_manager()

        profile = manager.get_profile("baseline")
        profile_dict = profile.to_dict()

        assert isinstance(profile_dict, dict)
        assert profile_dict["profile_name"] == "baseline"
        assert "latency_targets" in profile_dict
        assert "throughput_targets" in profile_dict
        assert "error_rate_targets" in profile_dict
        assert "level_thresholds" in profile_dict


class TestPerformanceCertificationIntegration:
    """Integration tests for latency and throughput certification."""

    def test_comprehensive_metric_scoring(self):
        """Test comprehensive scoring of a metric."""
        latency_cert = get_latency_certification()
        throughput_cert = get_throughput_certification()
        profile = get_baseline_profile()

        metric = PerformanceMetrics(
            category=PerformanceCategory.ROUTING,
            latency=LatencyPercentiles(p50=20.0, p90=30.0, p95=40.0, p99=50.0, p999=100.0),
            throughput=ThroughputMetrics(ops_per_sec=1500.0),
            error_rate_percent=0.1,
            cache_hit_rate=0.9,
        )

        latency_score = latency_cert.get_latency_percentile_score(metric, profile)
        throughput_score = throughput_cert.get_throughput_score(metric, profile)

        assert latency_score > 0.0
        assert throughput_score > 0.0
        assert latency_score <= 100.0
        assert throughput_score <= 100.0

    def test_determinism_in_certification(self):
        """Test that certification results are deterministic."""
        metric = PerformanceMetrics(
            category=PerformanceCategory.ROUTING,
            latency=LatencyPercentiles(p50=20.0, p90=30.0, p95=40.0, p99=50.0, p999=100.0),
            throughput=ThroughputMetrics(ops_per_sec=1500.0),
            error_rate_percent=0.1,
        )

        latency_cert = get_latency_certification()

        result1 = latency_cert.certify_latency(metric)
        result2 = latency_cert.certify_latency(metric)

        assert result1 == result2
