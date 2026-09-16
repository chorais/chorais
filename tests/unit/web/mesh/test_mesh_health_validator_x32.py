"""Tests for mesh health validator script (CEIT-2.8.5.2)."""

from __future__ import annotations

import json
import sys
import unittest
from datetime import datetime, timezone
from pathlib import Path
from unittest.mock import AsyncMock, MagicMock, patch

# Add scripts to path for import
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "scripts"))

try:
    from mesh_health_validator import (
        HealthStatus,
        MeshHealthValidator,
        NodeValidation,
        TopologyValidation,
        _is_semver,
        format_text_report,
    )
except ImportError as e:
    raise RuntimeError(f"Failed to import mesh_health_validator: {e}")


class TestSemverDetection(unittest.TestCase):
    """Test semantic version detection."""

    def test_valid_semver(self):
        """Test valid semantic versions."""
        assert _is_semver("1.0.0")
        assert _is_semver("2.5.10")
        assert _is_semver("0.0.1")

    def test_invalid_semver(self):
        """Test invalid versions."""
        assert not _is_semver("1.0")
        assert not _is_semver("v1.0.0")
        assert not _is_semver("abc")
        assert not _is_semver("1.a.0")


class TestNodeValidation(unittest.TestCase):
    """Test node validation."""

    def setUp(self):
        """Setup test fixtures."""
        self.validator = MeshHealthValidator()

    def test_validate_node_health_valid(self):
        """Test validation of healthy node."""
        node_data = {
            "node_id": "node_0",
            "node_name": "Node 0",
            "node_health": "healthy",
            "node_posture": "production",
            "node_trust_rank": "high",
        }
        errors, warnings = self.validator._validate_node_health(node_data)
        assert len(errors) == 0

    def test_validate_node_health_invalid_health(self):
        """Test validation with invalid health value."""
        node_data = {
            "node_id": "node_0",
            "node_name": "Node 0",
            "node_health": "invalid",
            "node_posture": "production",
            "node_trust_rank": "high",
        }
        errors, warnings = self.validator._validate_node_health(node_data)
        assert any("node_health" in e for e in errors)

    def test_validate_node_health_missing_fields(self):
        """Test validation with missing required fields."""
        node_data = {
            "node_id": "node_0",
        }
        errors, warnings = self.validator._validate_node_health(node_data)
        assert len(errors) > 0

    def test_validate_node_health_degraded_warning(self):
        """Test warning for degraded node."""
        node_data = {
            "node_id": "node_0",
            "node_name": "Node 0",
            "node_health": "degraded",
            "node_posture": "production",
            "node_trust_rank": "high",
        }
        errors, warnings = self.validator._validate_node_health(node_data)
        assert any("degraded" in w for w in warnings)

    def test_validate_node_certification_valid(self):
        """Test validation of active certificate."""
        node_data = {
            "node_certification": {
                "status": "active",
                "chain_length": 3,
            }
        }
        errors, warnings = self.validator._validate_node_certification(node_data)
        assert len(errors) == 0

    def test_validate_node_certification_invalid_status(self):
        """Test validation with invalid certificate status."""
        node_data = {
            "node_certification": {
                "status": "invalid",
                "chain_length": 3,
            }
        }
        errors, warnings = self.validator._validate_node_certification(node_data)
        assert any("status" in e for e in errors)

    def test_validate_node_certification_expired_warning(self):
        """Test warning for expired certificate."""
        node_data = {
            "node_certification": {
                "status": "expired",
                "chain_length": 3,
            }
        }
        errors, warnings = self.validator._validate_node_certification(node_data)
        assert any("expired" in w for w in warnings)

    def test_validate_node_fastlane_valid(self):
        """Test validation of warm cache."""
        node_data = {
            "node_fastlane": {
                "cache_status": "warm",
                "cache_hit_rate": 0.95,
            }
        }
        errors, warnings = self.validator._validate_node_fastlane(node_data)
        assert len(errors) == 0

    def test_validate_node_fastlane_cold_warning(self):
        """Test warning for cold cache."""
        node_data = {
            "node_fastlane": {
                "cache_status": "cold",
                "cache_hit_rate": 0.0,
            }
        }
        errors, warnings = self.validator._validate_node_fastlane(node_data)
        assert any("cold" in w for w in warnings)

    def test_validate_node_fastlane_low_hit_rate(self):
        """Test warning for low hit rate."""
        node_data = {
            "node_fastlane": {
                "cache_status": "warm",
                "cache_hit_rate": 0.3,
            }
        }
        errors, warnings = self.validator._validate_node_fastlane(node_data)
        assert any("hit rate" in w for w in warnings)

    def test_validate_node_routing_valid(self):
        """Test validation of connected node."""
        node_data = {
            "routing_edges_outbound": [
                {"target_node_id": "node_1", "edge_weight": 1.0}
            ],
            "routing_edges_inbound": [
                {"source_node_id": "node_2", "edge_weight": 1.0}
            ],
        }
        errors, warnings = self.validator._validate_node_routing(node_data)
        assert len(errors) == 0

    def test_validate_node_routing_isolated_warning(self):
        """Test warning for isolated node."""
        node_data = {
            "routing_edges_outbound": [],
            "routing_edges_inbound": [],
        }
        errors, warnings = self.validator._validate_node_routing(node_data)
        assert any("isolated" in w for w in warnings)

    def test_validate_node_provenance_valid(self):
        """Test validation of valid provenance chain."""
        node_data = {
            "node_provenance": {
                "chain_id": "chain_1",
                "chain_length": 5,
                "entry_types": ["request", "response"],
            }
        }
        errors, warnings = self.validator._validate_node_provenance(node_data)
        assert len(errors) == 0

    def test_validate_node_provenance_empty_chain(self):
        """Test warning for empty provenance chain."""
        node_data = {
            "node_provenance": {
                "chain_id": "chain_1",
                "chain_length": 0,
                "entry_types": [],
            }
        }
        errors, warnings = self.validator._validate_node_provenance(node_data)
        assert any("empty" in w for w in warnings)


class TestNodeValidationDataclass(unittest.TestCase):
    """Test NodeValidation dataclass."""

    def test_node_validation_to_dict(self):
        """Test conversion to dict."""
        node_val = NodeValidation(
            node_id="node_0",
            node_name="Node 0",
            status=HealthStatus.PASS,
            checks={"health": {"passed": True}},
            errors=[],
            warnings=[],
            timestamp_utc="2026-07-16T00:00:00Z",
        )
        data = node_val.to_dict()
        assert data["node_id"] == "node_0"
        assert data["status"] == "pass"
        assert isinstance(data["checks"], dict)


class TestTopologyValidationDataclass(unittest.TestCase):
    """Test TopologyValidation dataclass."""

    def test_topology_validation_to_dict(self):
        """Test conversion to dict."""
        node_val = NodeValidation(
            node_id="node_0",
            node_name="Node 0",
            status=HealthStatus.PASS,
        )
        topo_val = TopologyValidation(
            topology_id="topo_1",
            overall_status=HealthStatus.PASS,
            total_nodes=1,
            healthy_nodes=1,
            node_results=[node_val],
        )
        data = topo_val.to_dict()
        assert data["topology_id"] == "topo_1"
        assert data["overall_status"] == "pass"
        assert len(data["node_results"]) == 1


class TestFormatTextReport(unittest.TestCase):
    """Test text report formatting."""

    def test_format_pass_report(self):
        """Test formatting PASS report."""
        node_val = NodeValidation(
            node_id="node_0",
            node_name="Node 0",
            status=HealthStatus.PASS,
        )
        topo_val = TopologyValidation(
            topology_id="topo_1",
            overall_status=HealthStatus.PASS,
            total_nodes=1,
            healthy_nodes=1,
            node_results=[node_val],
        )
        report = format_text_report(topo_val)
        assert "✓" in report
        assert "PASS" in report
        assert "topo_1" in report

    def test_format_warn_report(self):
        """Test formatting WARN report."""
        node_val = NodeValidation(
            node_id="node_0",
            node_name="Node 0",
            status=HealthStatus.WARN,
            warnings=["Low cache hit rate"],
        )
        topo_val = TopologyValidation(
            topology_id="topo_1",
            overall_status=HealthStatus.WARN,
            node_results=[node_val],
        )
        report = format_text_report(topo_val)
        assert "⚠" in report
        assert "WARN" in report

    def test_format_fail_report(self):
        """Test formatting FAIL report."""
        node_val = NodeValidation(
            node_id="node_0",
            node_name="Node 0",
            status=HealthStatus.FAIL,
            errors=["Invalid health value"],
        )
        topo_val = TopologyValidation(
            topology_id="topo_1",
            overall_status=HealthStatus.FAIL,
            node_results=[node_val],
        )
        report = format_text_report(topo_val)
        assert "✗" in report
        assert "FAIL" in report


class TestMeshHealthValidator(unittest.TestCase):
    """Test MeshHealthValidator class."""

    def setUp(self):
        """Setup test fixtures."""
        self.validator = MeshHealthValidator()

    def tearDown(self):
        """Cleanup."""
        self.validator.close()

    @patch("httpx.Client")
    def test_get_success(self, mock_client_class):
        """Test successful GET request."""
        mock_response = MagicMock()
        mock_response.json.return_value = {"key": "value"}
        mock_client = MagicMock()
        mock_client.get.return_value = mock_response
        mock_client_class.return_value = mock_client

        self.validator.client = mock_client
        result = self.validator._get("/test")
        assert result == {"key": "value"}

    @patch("httpx.Client")
    def test_get_failure(self, mock_client_class):
        """Test failed GET request."""
        mock_client = MagicMock()
        mock_client.get.side_effect = Exception("Connection error")
        mock_client_class.return_value = mock_client

        self.validator.client = mock_client
        result = self.validator._get("/test")
        assert result is None


if __name__ == "__main__":
    unittest.main()
