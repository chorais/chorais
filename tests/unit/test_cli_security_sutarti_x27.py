"""
Unit tests for security analyzer and Sutarti launcher.
"""

import pytest
from chorais.cli.security_analyzer import (
    SecurityIssue,
    GovernanceAudit,
    ProvenanceAudit,
    SecurityScore,
    SecurityAnalyzer,
)
from chorais.cli.sutarti_launcher import (
    SutartiConfig,
    ChoraisEmbedConfig,
    SutartiLauncher,
    SutartiManager,
)


# ============================================================================
# Security Analyzer Tests
# ============================================================================

class TestSecurityIssue:
    """Tests for security issue."""
    
    def test_issue_creation(self):
        """Test issue creation."""
        issue = SecurityIssue(
            severity="high",
            issue_type="drift",
            description="Test drift detected",
        )
        assert issue.severity == "high"
        assert issue.issue_type == "drift"
    
    def test_issue_to_dict(self):
        """Test issue conversion to dict."""
        issue = SecurityIssue(
            severity="critical",
            issue_type="tampering",
            description="Test tampering",
        )
        d = issue.to_dict()
        assert d["severity"] == "critical"
        assert d["issue_type"] == "tampering"


class TestGovernanceAudit:
    """Tests for governance audit."""
    
    def test_audit_creation(self):
        """Test audit creation."""
        audit = GovernanceAudit(
            chain_id="chain1",
            decision_count=10,
            approved_count=8,
        )
        assert audit.chain_id == "chain1"
        assert audit.decision_count == 10
    
    def test_audit_to_dict(self):
        """Test audit conversion to dict."""
        audit = GovernanceAudit(
            chain_id="chain1",
            posture="strict",
            drift_detected=False,
        )
        d = audit.to_dict()
        assert d["chain_id"] == "chain1"
        assert d["posture"] == "strict"


class TestProvenanceAudit:
    """Tests for provenance audit."""
    
    def test_audit_creation(self):
        """Test audit creation."""
        audit = ProvenanceAudit(
            lineage_id="lin1",
            operation_count=20,
            sealed_operations=19,
        )
        assert audit.lineage_id == "lin1"
        assert audit.operation_count == 20
    
    def test_audit_to_dict(self):
        """Test audit conversion to dict."""
        audit = ProvenanceAudit(
            lineage_id="lin1",
            drifted_operations=1,
        )
        d = audit.to_dict()
        assert d["lineage_id"] == "lin1"
        assert d["drifted_operations"] == 1


class TestSecurityScore:
    """Tests for security score."""
    
    def test_score_creation(self):
        """Test score creation."""
        score = SecurityScore(
            score=0.95,
            determinism_score=0.95,
            replay_score=0.95,
        )
        assert score.score == 0.95
        assert score.determinism_score == 0.95
    
    def test_score_to_dict(self):
        """Test score conversion to dict."""
        score = SecurityScore(score=0.90)
        d = score.to_dict()
        assert d["overall_score"] == 0.90


class TestSecurityAnalyzer:
    """Tests for security analyzer."""
    
    def test_analyzer_creation(self):
        """Test analyzer creation."""
        analyzer = SecurityAnalyzer()
        assert analyzer is not None
    
    def test_analyze_governance_chain(self):
        """Test governance chain analysis."""
        governance_data = {
            "chain1": {
                "decisions": [
                    {"approved": True},
                    {"approved": True},
                ],
                "posture": "strict",
                "drift_detected": False,
                "tampering_detected": False,
            }
        }
        analyzer = SecurityAnalyzer(governance_data=governance_data)
        audit = analyzer.analyze_governance_chain("chain1")
        assert audit.chain_id == "chain1"
        assert audit.decision_count == 2
        assert audit.approved_count == 2
    
    def test_analyze_provenance_lineage(self):
        """Test provenance lineage analysis."""
        provenance_data = {
            "lin1": {
                "operations": [
                    {"sealed": True},
                    {"sealed": True},
                ],
                "integrity_violations": 0,
            }
        }
        analyzer = SecurityAnalyzer(provenance_data=provenance_data)
        audit = analyzer.analyze_provenance_lineage("lin1")
        assert audit.lineage_id == "lin1"
        assert audit.operation_count == 2
    
    def test_compute_security_score(self):
        """Test security score computation."""
        analyzer = SecurityAnalyzer()
        score = analyzer.compute_security_score()
        assert 0.0 <= score.score <= 1.0
    
    def test_generate_audit_report(self):
        """Test audit report generation."""
        analyzer = SecurityAnalyzer()
        report = analyzer.generate_audit_report()
        assert "security_score" in report
        assert "governance_audits" in report
        assert "provenance_audits" in report


# ============================================================================
# Sutarti Launcher Tests
# ============================================================================

class TestSutartiConfig:
    """Tests for Sutarti configuration."""
    
    def test_config_creation(self):
        """Test configuration creation."""
        config = SutartiConfig(
            host="localhost",
            port=9999,
            workers=4,
        )
        assert config.host == "localhost"
        assert config.port == 9999
        assert config.workers == 4
    
    def test_config_defaults(self):
        """Test configuration defaults."""
        config = SutartiConfig()
        assert config.host == "localhost"
        assert config.port == 9999
    
    def test_config_to_dict(self):
        """Test config conversion to dict."""
        config = SutartiConfig(host="0.0.0.0", port=8888)
        d = config.to_dict()
        assert d["host"] == "0.0.0.0"
        assert d["port"] == 8888


class TestChoraisEmbedConfig:
    """Tests for Chorais embedding configuration."""
    
    def test_embed_config_creation(self):
        """Test embed configuration creation."""
        config = ChoraisEmbedConfig(
            routing_enabled=True,
            governance_enabled=True,
        )
        assert config.routing_enabled
        assert config.governance_enabled
    
    def test_embed_config_defaults(self):
        """Test embed configuration defaults."""
        config = ChoraisEmbedConfig()
        assert config.routing_enabled
        assert config.governance_enabled
        assert config.determinism_enabled
    
    def test_embed_config_to_dict(self):
        """Test embed config conversion to dict."""
        config = ChoraisEmbedConfig()
        d = config.to_dict()
        assert d["routing_enabled"]
        assert d["governance_enabled"]


class TestSutartiLauncher:
    """Tests for Sutarti launcher."""
    
    def test_launcher_creation(self):
        """Test launcher creation."""
        launcher = SutartiLauncher()
        assert launcher is not None
        assert not launcher.is_running
    
    def test_launcher_start(self, capsys):
        """Test launcher start."""
        launcher = SutartiLauncher()
        result = launcher.start()
        assert result
        assert launcher.is_running
    
    def test_launcher_stop(self):
        """Test launcher stop."""
        launcher = SutartiLauncher()
        launcher.start()
        result = launcher.stop()
        assert result
        assert not launcher.is_running
    
    def test_get_status(self):
        """Test getting status."""
        launcher = SutartiLauncher()
        launcher.start()
        status = launcher.get_status()
        assert status["running"]
        assert "sutarti_config" in status
        assert "chorais_config" in status
    
    def test_get_routes(self):
        """Test getting routes."""
        launcher = SutartiLauncher()
        launcher.start()
        routes = launcher.get_routes()
        assert "routes" in routes
        assert len(routes["routes"]) > 0
    
    def test_get_routes_not_running(self):
        """Test getting routes when not running."""
        launcher = SutartiLauncher()
        routes = launcher.get_routes()
        assert "error" in routes


class TestSutartiManager:
    """Tests for Sutarti manager."""
    
    def test_manager_creation(self):
        """Test manager creation."""
        manager = SutartiManager()
        assert manager is not None
    
    def test_create_launcher(self):
        """Test creating launcher."""
        manager = SutartiManager()
        launcher = manager.create_launcher("test_instance")
        assert launcher is not None
        assert "test_instance" in manager.launchers
    
    def test_get_launcher(self):
        """Test getting launcher."""
        manager = SutartiManager()
        launcher1 = manager.create_launcher("instance1")
        launcher2 = manager.get_launcher("instance1")
        assert launcher1 == launcher2
    
    def test_list_instances(self):
        """Test listing instances."""
        manager = SutartiManager()
        manager.create_launcher("instance1")
        manager.create_launcher("instance2")
        instances = manager.list_instances()
        assert "instance1" in instances
        assert "instance2" in instances
    
    def test_start_all(self):
        """Test starting all instances."""
        manager = SutartiManager()
        manager.create_launcher("instance1")
        manager.create_launcher("instance2")
        result = manager.start_all()
        assert result
    
    def test_stop_all(self):
        """Test stopping all instances."""
        manager = SutartiManager()
        manager.create_launcher("instance1")
        manager.start_all()
        result = manager.stop_all()
        assert result
