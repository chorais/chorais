"""Tests for mesh performance models and endpoints (CEIT-2.8.5.2)."""

from __future__ import annotations

import pytest
from datetime import datetime, timezone

from chorais.web.mesh.performance_models import (
    PerformanceMetric,
    PerformanceMetricType,
    NodePerformanceSummary,
    MeshPerformanceDashboard,
    add_performance_metric,
    get_node_performance_metrics,
    compute_node_summary,
    create_dashboard_from_topology,
    clear_performance_metrics,
)


class TestPerformanceMetric:
    """Test PerformanceMetric dataclass."""

    def test_metric_creation(self):
        """Test creating performance metric."""
        metric = PerformanceMetric(
            metric_type=PerformanceMetricType.LATENCY,
            node_id="node_0",
            subsystem="routing",
            value=42.5,
            unit="ms",
            timestamp_utc="2026-07-16T00:00:00Z",
        )
        assert metric.node_id == "node_0"
        assert metric.value == 42.5

    def test_metric_to_dict(self):
        """Test converting metric to dict."""
        metric = PerformanceMetric(
            metric_type=PerformanceMetricType.LATENCY,
            node_id="node_0",
            subsystem="routing",
            value=42.5,
            unit="ms",
            timestamp_utc="2026-07-16T00:00:00Z",
        )
        data = metric.to_dict()
        assert data["metric_type"] == "latency"
        assert data["value"] == 42.5

    def test_metric_with_min_max(self):
        """Test metric with min/max values."""
        metric = PerformanceMetric(
            metric_type=PerformanceMetricType.LATENCY,
            node_id="node_0",
            subsystem="routing",
            value=50.0,
            unit="ms",
            timestamp_utc="2026-07-16T00:00:00Z",
            min_value=10.0,
            max_value=100.0,
        )
        data = metric.to_dict()
        assert data["min_value"] == 10.0
        assert data["max_value"] == 100.0


class TestNodePerformanceSummary:
    """Test NodePerformanceSummary dataclass."""

    def test_summary_creation(self):
        """Test creating node performance summary."""
        summary = NodePerformanceSummary(
            node_id="node_0",
            node_name="Node 0",
            routing_latency_avg=50.0,
            fastlane_hit_rate=85.0,
        )
        assert summary.node_id == "node_0"
        assert summary.routing_latency_avg == 50.0

    def test_summary_to_dict(self):
        """Test converting summary to dict."""
        summary = NodePerformanceSummary(
            node_id="node_0",
            node_name="Node 0",
            routing_latency_avg=50.0,
        )
        data = summary.to_dict()
        assert data["node_id"] == "node_0"
        assert data["routing_latency_avg"] == 50.0


class TestMeshPerformanceDashboard:
    """Test MeshPerformanceDashboard dataclass."""

    def test_dashboard_creation(self):
        """Test creating performance dashboard."""
        dashboard = MeshPerformanceDashboard(
            topology_id="topo_1",
            total_nodes=3,
            avg_routing_latency=45.0,
        )
        assert dashboard.topology_id == "topo_1"
        assert dashboard.total_nodes == 3

    def test_dashboard_to_dict(self):
        """Test converting dashboard to dict."""
        dashboard = MeshPerformanceDashboard(
            topology_id="topo_1",
            total_nodes=3,
        )
        data = dashboard.to_dict()
        assert data["topology_id"] == "topo_1"
        assert data["total_nodes"] == 3


class TestMetricsStore:
    """Test metrics storage operations."""

    def setup_method(self):
        """Clear metrics before each test."""
        clear_performance_metrics()

    def teardown_method(self):
        """Clear metrics after each test."""
        clear_performance_metrics()

    def test_add_metric(self):
        """Test adding metric to store."""
        metric = PerformanceMetric(
            metric_type=PerformanceMetricType.LATENCY,
            node_id="node_0",
            subsystem="routing",
            value=42.5,
            unit="ms",
            timestamp_utc="2026-07-16T00:00:00Z",
        )
        add_performance_metric(metric)

        stored = get_node_performance_metrics("node_0")
        assert len(stored) == 1
        assert stored[0].value == 42.5

    def test_add_multiple_metrics(self):
        """Test adding multiple metrics."""
        for i in range(5):
            metric = PerformanceMetric(
                metric_type=PerformanceMetricType.LATENCY,
                node_id="node_0",
                subsystem="routing",
                value=float(40 + i),
                unit="ms",
                timestamp_utc="2026-07-16T00:00:00Z",
            )
            add_performance_metric(metric)

        stored = get_node_performance_metrics("node_0")
        assert len(stored) == 5

    def test_add_metrics_different_subsystems(self):
        """Test adding metrics from different subsystems."""
        metric1 = PerformanceMetric(
            metric_type=PerformanceMetricType.LATENCY,
            node_id="node_0",
            subsystem="routing",
            value=42.5,
            unit="ms",
            timestamp_utc="2026-07-16T00:00:00Z",
        )
        metric2 = PerformanceMetric(
            metric_type=PerformanceMetricType.VALIDATION_TIME,
            node_id="node_0",
            subsystem="schema",
            value=25.0,
            unit="ms",
            timestamp_utc="2026-07-16T00:00:00Z",
        )
        add_performance_metric(metric1)
        add_performance_metric(metric2)

        stored = get_node_performance_metrics("node_0")
        assert len(stored) == 2


class TestComputeNodeSummary:
    """Test computing node performance summaries."""

    def setup_method(self):
        """Clear metrics before each test."""
        clear_performance_metrics()

    def teardown_method(self):
        """Clear metrics after each test."""
        clear_performance_metrics()

    def test_compute_summary_no_metrics(self):
        """Test computing summary with no metrics."""
        summary = compute_node_summary("node_0", "Node 0")
        assert summary.node_id == "node_0"
        assert summary.routing_latency_avg == 0.0

    def test_compute_summary_single_metric(self):
        """Test computing summary with single metric."""
        metric = PerformanceMetric(
            metric_type=PerformanceMetricType.LATENCY,
            node_id="node_0",
            subsystem="routing",
            value=50.0,
            unit="ms",
            timestamp_utc="2026-07-16T00:00:00Z",
        )
        add_performance_metric(metric)

        summary = compute_node_summary("node_0", "Node 0")
        assert summary.routing_latency_avg == 50.0

    def test_compute_summary_multiple_metrics(self):
        """Test computing summary with multiple latency metrics."""
        for value in [40.0, 50.0, 60.0]:
            metric = PerformanceMetric(
                metric_type=PerformanceMetricType.LATENCY,
                node_id="node_0",
                subsystem="routing",
                value=value,
                unit="ms",
                timestamp_utc="2026-07-16T00:00:00Z",
            )
            add_performance_metric(metric)

        summary = compute_node_summary("node_0", "Node 0")
        assert summary.routing_latency_avg == 50.0  # (40+50+60)/3

    def test_compute_summary_mixed_metrics(self):
        """Test computing summary with mixed metric types."""
        # Latency
        metric1 = PerformanceMetric(
            metric_type=PerformanceMetricType.LATENCY,
            node_id="node_0",
            subsystem="routing",
            value=50.0,
            unit="ms",
            timestamp_utc="2026-07-16T00:00:00Z",
        )
        # Cache hit rate
        metric2 = PerformanceMetric(
            metric_type=PerformanceMetricType.CACHE_HIT_RATE,
            node_id="node_0",
            subsystem="fastlane",
            value=90.0,
            unit="%",
            timestamp_utc="2026-07-16T00:00:00Z",
        )
        add_performance_metric(metric1)
        add_performance_metric(metric2)

        summary = compute_node_summary("node_0", "Node 0")
        assert summary.routing_latency_avg == 50.0
        assert summary.fastlane_hit_rate == 90.0


class TestCreateDashboard:
    """Test creating performance dashboards."""

    def setup_method(self):
        """Clear metrics before each test."""
        clear_performance_metrics()

    def teardown_method(self):
        """Clear metrics after each test."""
        clear_performance_metrics()

    def test_create_dashboard_no_metrics(self):
        """Test creating dashboard with no metrics."""
        dashboard = create_dashboard_from_topology(
            topology_id="topo_1",
            node_ids=["node_0", "node_1"],
            node_names={"node_0": "Node 0", "node_1": "Node 1"},
        )
        assert dashboard.topology_id == "topo_1"
        assert dashboard.total_nodes == 2
        assert len(dashboard.node_summaries) == 2

    def test_create_dashboard_with_metrics(self):
        """Test creating dashboard with metrics."""
        # Add metrics for node_0
        metric1 = PerformanceMetric(
            metric_type=PerformanceMetricType.LATENCY,
            node_id="node_0",
            subsystem="routing",
            value=50.0,
            unit="ms",
            timestamp_utc="2026-07-16T00:00:00Z",
        )
        # Add metrics for node_1
        metric2 = PerformanceMetric(
            metric_type=PerformanceMetricType.LATENCY,
            node_id="node_1",
            subsystem="routing",
            value=60.0,
            unit="ms",
            timestamp_utc="2026-07-16T00:00:00Z",
        )
        add_performance_metric(metric1)
        add_performance_metric(metric2)

        dashboard = create_dashboard_from_topology(
            topology_id="topo_1",
            node_ids=["node_0", "node_1"],
            node_names={"node_0": "Node 0", "node_1": "Node 1"},
        )
        assert dashboard.total_nodes == 2
        assert dashboard.avg_routing_latency == 55.0  # (50+60)/2
        assert len(dashboard.metrics) == 2

    def test_create_dashboard_multiple_subsystems(self):
        """Test creating dashboard with multiple subsystems."""
        # Routing latencies
        add_performance_metric(PerformanceMetric(
            metric_type=PerformanceMetricType.LATENCY,
            node_id="node_0",
            subsystem="routing",
            value=50.0,
            unit="ms",
            timestamp_utc="2026-07-16T00:00:00Z",
        ))
        # Schema validation time
        add_performance_metric(PerformanceMetric(
            metric_type=PerformanceMetricType.VALIDATION_TIME,
            node_id="node_0",
            subsystem="schema",
            value=25.0,
            unit="ms",
            timestamp_utc="2026-07-16T00:00:00Z",
        ))
        # Cache hit rate
        add_performance_metric(PerformanceMetric(
            metric_type=PerformanceMetricType.CACHE_HIT_RATE,
            node_id="node_0",
            subsystem="fastlane",
            value=90.0,
            unit="%",
            timestamp_utc="2026-07-16T00:00:00Z",
        ))

        dashboard = create_dashboard_from_topology(
            topology_id="topo_1",
            node_ids=["node_0"],
            node_names={"node_0": "Node 0"},
        )
        assert len(dashboard.node_summaries) == 1
        summary = dashboard.node_summaries[0]
        assert summary.routing_latency_avg == 50.0
        assert summary.schema_validation_time == 25.0
        assert summary.fastlane_hit_rate == 90.0


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
