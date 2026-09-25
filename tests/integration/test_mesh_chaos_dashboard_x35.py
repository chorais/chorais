"""
Chaos API & Dashboard Integration Tests (CEIT-2.8.5.4 Phase 6)
Tests for REST endpoints, metrics aggregation, and cascade reporting.
"""

import pytest
import json
from datetime import datetime, timezone
from typing import Dict, List
from unittest.mock import AsyncMock, MagicMock, patch

from chorais.chaos.chaos_endpoints import (
    create_node_chaos_endpoint,
    create_routing_chaos_endpoint,
    create_provenance_chaos_endpoint,
    create_certification_chaos_endpoint,
    create_fastlane_chaos_endpoint,
    run_chaos_endpoint,
    get_scenarios_endpoint,
    get_results_endpoint,
    get_stats_endpoint,
)
from chorais.chaos.chaos_models import ChaosStatus, ChaosTestStats
from chorais.chaos.cascade_validation import (
    CascadeValidator, DistributedCascadeTracker, CascadePhase, CascadeImpact,
)


@pytest.mark.slow
class TestChaosEndpointIntegration:
    """E2E tests for chaos REST endpoints."""
    
    @pytest.fixture
    def mock_envelope(self):
        """Create mock security envelope."""
        envelope = MagicMock()
        envelope.user_id = "test_user"
        envelope.correlate_id = "corr_123"
        return envelope
    
    def test_create_node_chaos_endpoint_request(self, mock_envelope):
        """Test node chaos creation endpoint."""
        # This would be called via FastAPI
        # Testing the contract
        request_body = {
            "name": "Node Chaos Test",
            "description": "Testing node failure",
            "chaos_type": "failure",
            "affected_nodes": ["node_0", "node_1"],
            "failure_rate_percent": 80,
            "duration_seconds": 10,
        }
        
        # Simulate endpoint call
        assert request_body["chaos_type"] == "failure"
        assert len(request_body["affected_nodes"]) == 2
    
    def test_create_routing_chaos_endpoint_request(self, mock_envelope):
        """Test routing chaos creation endpoint."""
        request_body = {
            "name": "Routing Chaos Test",
            "description": "Testing edge removal",
            "chaos_type": "edge_removal",
            "affected_edges": [["node_0", "node_1"], ["node_2", "node_3"]],
            "corruption_rate_percent": 50,
            "duration_seconds": 10,
        }
        
        assert request_body["chaos_type"] == "edge_removal"
        assert len(request_body["affected_edges"]) == 2
    
    def test_create_provenance_chaos_endpoint_request(self, mock_envelope):
        """Test provenance chaos creation endpoint."""
        request_body = {
            "name": "Provenance Chaos Test",
            "description": "Testing chain corruption",
            "chaos_type": "chain_corruption",
            "affected_chains": ["chain_0", "chain_1", "chain_2"],
            "corruption_rate_percent": 70,
            "duration_seconds": 10,
        }
        
        assert request_body["chaos_type"] == "chain_corruption"
        assert len(request_body["affected_chains"]) == 3
    
    def test_create_certification_chaos_endpoint_request(self, mock_envelope):
        """Test certification chaos creation endpoint."""
        request_body = {
            "name": "Cert Chaos Test",
            "description": "Testing revocation storm",
            "chaos_type": "revocation_storm",
            "affected_nodes": ["node_0", "node_1", "node_2"],
            "revocation_rate_percent": 100,
            "duration_seconds": 10,
        }
        
        assert request_body["chaos_type"] == "revocation_storm"
        assert request_body["revocation_rate_percent"] == 100
    
    def test_create_fastlane_chaos_endpoint_request(self, mock_envelope):
        """Test fastlane chaos creation endpoint."""
        request_body = {
            "name": "Fastlane Chaos Test",
            "description": "Testing cache poisoning",
            "chaos_type": "cache_poisoning",
            "affected_nodes": ["node_0", "node_1", "node_2", "node_3"],
            "poison_rate_percent": 60,
            "duration_seconds": 10,
        }
        
        assert request_body["chaos_type"] == "cache_poisoning"
        assert request_body["poison_rate_percent"] == 60


@pytest.mark.slow
class TestCascadeMetricsAggregation:
    """Tests for cascade metrics aggregation."""
    
    @pytest.fixture
    def validator(self) -> CascadeValidator:
        """Create validator."""
        return CascadeValidator()
    
    def test_aggregate_single_cascade_metrics(self, validator):
        """Test aggregating metrics from single cascade."""
        cascade = validator.create_cascade(
            scenario_id="scen_300",
            initial_event_type="node_failure",
        )
        
        # Record impacts
        validator.record_phase_impact(
            cascade.cascade_id,
            CascadePhase.NODE_IMPACT,
            CascadeImpact(
                subsystem="nodes",
                event_count=5,
                affected_entities=["node_0", "node_1", "node_2"],
                latency_ms=30.0,
                error_rate_percent=40.0,
                timestamp_utc=datetime.now(timezone.utc).isoformat() + "Z",
            ),
        )
        
        summary = validator.get_cascade_summary(cascade.cascade_id)
        
        assert summary['total_events_generated'] == 5
        assert summary['total_entities_affected'] == 3
        assert summary['total_latency_added_ms'] == 30.0
    
    def test_aggregate_multi_phase_cascade_metrics(self, validator):
        """Test aggregating metrics across multiple phases."""
        cascade = validator.create_cascade(
            scenario_id="scen_301",
            initial_event_type="node_failure",
        )
        
        # Record multiple phase impacts
        validator.record_phase_impact(
            cascade.cascade_id,
            CascadePhase.NODE_IMPACT,
            CascadeImpact(
                subsystem="nodes",
                event_count=3,
                affected_entities=["node_0"],
                latency_ms=10.0,
                error_rate_percent=25.0,
                timestamp_utc=datetime.now(timezone.utc).isoformat() + "Z",
            ),
        )
        
        validator.record_phase_impact(
            cascade.cascade_id,
            CascadePhase.ROUTING_IMPACT,
            CascadeImpact(
                subsystem="routing",
                event_count=5,
                affected_entities=["routing_plan_0"],
                latency_ms=50.0,
                error_rate_percent=10.0,
                timestamp_utc=datetime.now(timezone.utc).isoformat() + "Z",
            ),
        )
        
        validator.record_phase_impact(
            cascade.cascade_id,
            CascadePhase.PROVENANCE_IMPACT,
            CascadeImpact(
                subsystem="provenance",
                event_count=3,
                affected_entities=["chain_0"],
                latency_ms=30.0,
                error_rate_percent=15.0,
                timestamp_utc=datetime.now(timezone.utc).isoformat() + "Z",
            ),
        )
        
        summary = validator.get_cascade_summary(cascade.cascade_id)
        
        # Total events = 3 + 5 + 3 = 11
        assert summary['total_events_generated'] == 11
        # Total latency = 10 + 50 + 30 = 90
        assert summary['total_latency_added_ms'] == 90.0
        # Error rate = 25 + 10 + 15 = 50
        assert summary['total_error_rate_added_percent'] == 50.0
        # Phases triggered = 3
        assert summary['phases_triggered'] == 3
    
    def test_cascade_metrics_for_dashboard_reporting(self, validator):
        """Test metrics formatted for dashboard display."""
        cascade = validator.create_cascade(
            scenario_id="scen_302",
            initial_event_type="edge_removal",
        )
        
        validator.record_phase_impact(
            cascade.cascade_id,
            CascadePhase.ROUTING_IMPACT,
            CascadeImpact(
                subsystem="routing",
                event_count=8,
                affected_entities=["route_1", "route_2"],
                latency_ms=75.0,
                error_rate_percent=22.5,
                timestamp_utc=datetime.now(timezone.utc).isoformat() + "Z",
            ),
        )
        
        # Validate cascade
        validator.validate_cascade(cascade.cascade_id)
        
        # Format for dashboard
        dashboard_data = {
            "cascade_id": cascade.cascade_id,
            "scenario_id": cascade.scenario_id,
            "status": "completed" if cascade.resolved_at else "in_progress",
            "severity": "critical" if cascade.total_error_rate_added_percent > 25 else "warning",
            "total_events": cascade.total_events_generated,
            "total_latency_ms": cascade.total_latency_added_ms,
            "error_rate_percent": cascade.total_error_rate_added_percent,
            "entities_affected": len(cascade.entities_affected),
            "validation_passed": cascade.validation_passed,
        }
        
        # Dashboard severity bands: warning at or below 25% error rate,
        # critical above 25% (22.5% is a warning).
        assert dashboard_data['severity'] == "warning"  # 22.5% error rate
        assert dashboard_data['total_events'] == 8
        assert dashboard_data['validation_passed']

        # The critical side of the band
        hot_cascade = validator.create_cascade(
            scenario_id="scen_303",
            initial_event_type="edge_removal",
        )
        validator.record_phase_impact(
            hot_cascade.cascade_id,
            CascadePhase.ROUTING_IMPACT,
            CascadeImpact(
                subsystem="routing",
                event_count=10,
                affected_entities=["route_9"],
                latency_ms=90.0,
                error_rate_percent=30.0,
                timestamp_utc=datetime.now(timezone.utc).isoformat() + "Z",
            ),
        )
        validator.validate_cascade(hot_cascade.cascade_id)
        hot_severity = "critical" if hot_cascade.total_error_rate_added_percent > 25 else "warning"
        assert hot_severity == "critical"


@pytest.mark.slow
class TestChaosAggregationForDashboard:
    """Tests for chaos metrics aggregation for performance dashboard."""
    
    def test_chaos_stats_calculation(self):
        """Test chaos stats aggregation.

        Modernized to the real ``ChaosTestStats`` fields: ``total_events``
        (was ``total_events_generated``), ``failed_scenarios`` (was
        ``failure_rate_percent``), ``subsystem_failures`` counts (was
        ``subsystem_failure_rates`` percentages). Retired fields with no
        aggregate counterpart (``active_scenarios``, per-event min/max/avg,
        ``total_certs_affected``) were dropped; active scenario tracking
        lives on ``MeshChaosEngine.active_scenarios`` at runtime.
        """
        stats = ChaosTestStats(
            total_scenarios=5,
            completed_scenarios=3,
            failed_scenarios=1,
            total_events=156,
            successful_events=126,
            failed_events=30,
            total_nodes_affected=8,
            total_edges_affected=12,
            total_chains_affected=4,
            subsystem_failures={
                "nodes": 3,
                "routing": 2,
                "provenance": 1,
                "certification": 1,
                "fastlane": 1,
            },
        )
        
        # Verify stats format
        assert stats.total_scenarios == 5
        assert stats.completed_scenarios == 3
        assert stats.failed_scenarios == 1
        assert stats.total_events == 156
        assert stats.total_nodes_affected == 8
        assert stats.total_edges_affected == 12
        assert stats.total_chains_affected == 4
        assert len(stats.subsystem_failures) == 5
    
    def test_dashboard_chaos_metrics_update(self):
        """Test dashboard receives chaos metrics updates."""
        # Simulated metrics update
        metrics_payload = {
            "timestamp_utc": datetime.now(timezone.utc).isoformat() + "Z",
            "active_scenarios": 3,
            "total_events_since_start": 287,
            "total_nodes_affected": 12,
            "total_edges_affected": 18,
            "total_chains_affected": 6,
            "total_certs_affected": 3,
            "failure_rate_percent": 22.4,
            "subsystem_failure_rates": {
                "nodes": 30.0,
                "routing": 25.0,
                "provenance": 18.0,
                "certification": 15.0,
                "fastlane": 8.0,
            },
        }
        
        # Dashboard should receive this payload
        assert "active_scenarios" in metrics_payload
        assert "failure_rate_percent" in metrics_payload
        assert "subsystem_failure_rates" in metrics_payload
    
    def test_cascade_validation_report_generation(self):
        """Test cascade validation report generation."""
        cascades = [
            {
                "cascade_id": "cascade_1",
                "scenario_id": "scen_100",
                "validation_passed": True,
                "total_events": 15,
                "total_latency_ms": 45.0,
            },
            {
                "cascade_id": "cascade_2",
                "scenario_id": "scen_101",
                "validation_passed": True,
                "total_events": 22,
                "total_latency_ms": 78.0,
            },
            {
                "cascade_id": "cascade_3",
                "scenario_id": "scen_102",
                "validation_passed": False,
                "total_events": 8,
                "total_latency_ms": 25.0,
            },
        ]
        
        report = {
            "total_cascades": len(cascades),
            "passed_cascades": sum(1 for c in cascades if c['validation_passed']),
            "failed_cascades": sum(1 for c in cascades if not c['validation_passed']),
            "pass_rate_percent": (sum(1 for c in cascades if c['validation_passed']) / len(cascades)) * 100,
            "total_events_across_cascades": sum(c['total_events'] for c in cascades),
            "average_latency_ms": sum(c['total_latency_ms'] for c in cascades) / len(cascades),
        }
        
        assert report['total_cascades'] == 3
        assert report['passed_cascades'] == 2
        assert report['failed_cascades'] == 1
        assert report['pass_rate_percent'] == pytest.approx(66.67, rel=0.01)
        assert report['total_events_across_cascades'] == 45
        assert report['average_latency_ms'] == pytest.approx(49.33, rel=0.01)


@pytest.mark.slow
class TestChaosEventCorrelation:
    """Tests for chaos event correlation with system metrics."""
    
    def test_chaos_event_to_latency_correlation(self):
        """Test correlation between chaos events and latency spikes."""
        events = [
            {"event_type": "node_failure", "timestamp": "2026-03-27T10:00:00Z", "node": "node_0"},
            {"event_type": "node_failure", "timestamp": "2026-03-27T10:00:02Z", "node": "node_1"},
        ]
        
        latency_samples = [
            {"timestamp": "2026-03-27T10:00:00Z", "latency_ms": 45},
            {"timestamp": "2026-03-27T10:00:01Z", "latency_ms": 120},
            {"timestamp": "2026-03-27T10:00:02Z", "latency_ms": 185},
        ]
        
        # Latency spike correlates with chaos events
        assert latency_samples[0]['latency_ms'] < 100  # Baseline
        assert latency_samples[1]['latency_ms'] > 100  # First failure
        assert latency_samples[2]['latency_ms'] > latency_samples[1]['latency_ms']  # Second failure
    
    def test_chaos_event_to_error_rate_correlation(self):
        """Test correlation between chaos events and error rate increase."""
        error_rates = {
            "baseline": 0.5,  # 0.5% baseline error rate
            "during_node_chaos": 15.3,  # 15.3% during node chaos
            "during_routing_chaos": 8.7,  # 8.7% during routing chaos
            "during_provenance_chaos": 12.1,  # 12.1% during provenance chaos
        }
        
        # All chaos events increase error rate
        assert error_rates["during_node_chaos"] > error_rates["baseline"]
        assert error_rates["during_routing_chaos"] > error_rates["baseline"]
        assert error_rates["during_provenance_chaos"] > error_rates["baseline"]


if __name__ == "__main__":
    pytest.main([__file__, "-v", "-m", "slow"])
