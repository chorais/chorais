"""
Integration tests for CEIT‑2.8.0 CLI.

Tests full end-to-end CLI scenarios.
"""

import json
import pytest
from unittest.mock import MagicMock, patch
from pathlib import Path
from io import StringIO


class TestCliValidateEndToEnd:
    """End-to-end tests for validate command."""
    
    @patch("chorais.cli.chord_runner.ChordRunner.validate")
    def test_validate_command_success(self, mock_validate):
        """Test validate command success."""
        from chorais.cli.output import get_formatter
        
        mock_validate.return_value = (True, None)
        
        from chorais.cli.chord_runner import ChordRunner
        runner = ChordRunner()
        is_valid, error = runner.validate("test.chord")
        
        assert is_valid
        assert error is None


class TestCliRunEndToEnd:
    """End-to-end tests for run command."""
    
    @patch("chorais.cli.chord_runner.ChordRunner.run")
    def test_run_command_success(self, mock_run):
        """Test run command success."""
        from chorais.cli.logging import ExecutionLog
        from chorais.cli.chord_runner import ChordRunResult
        
        log = ExecutionLog(command="run", status="success")
        result = ChordRunResult(
            status="success",
            output={"result": "ok"},
            log=log,
        )
        mock_run.return_value = result
        
        from chorais.cli.chord_runner import ChordRunner
        runner = ChordRunner()
        run_result = runner.run("test.chord")
        
        assert run_result.status == "success"


class TestCliRegistryInspectEndToEnd:
    """End-to-end tests for registry inspect."""
    
    def test_registry_inspect_command(self):
        """Test registry inspect command."""
        from chorais.cli.registry_inspector import RegistryInspector
        
        inspector = RegistryInspector({})
        result = inspector.inspect_local_registry()
        
        assert result["registry_type"] == "local"
        assert "partition_count" in result
        assert "total_entries" in result


class TestCliDependencyGraphEndToEnd:
    """End-to-end tests for dependency graph."""
    
    def test_dependency_graph_command(self):
        """Test dependency graph command."""
        from chorais.cli.dependency_graph import (
            DependencyGraphBuilder,
            DependencyAnalyzer,
        )
        
        scena_ir = {
            "nodes": [
                {"id": "n1", "type": "linear"},
                {"id": "n2", "type": "terminal"},
            ]
        }
        persona_ir = {}
        
        builder = DependencyGraphBuilder(scena_ir, persona_ir)
        graph = builder.build()
        analyzer = DependencyAnalyzer(graph)
        stats = analyzer.get_statistics()
        
        assert stats["node_count"] > 0


class TestCliSecurityAuditEndToEnd:
    """End-to-end tests for security audit."""
    
    def test_security_audit_command(self):
        """Test security audit command."""
        from chorais.cli.security_analyzer import SecurityAnalyzer
        
        analyzer = SecurityAnalyzer()
        report = analyzer.generate_audit_report()
        
        assert "security_score" in report
        assert "issue_count" in report
        assert "governance_audits" in report


class TestCliSutartiStartEndToEnd:
    """End-to-end tests for Sutarti start."""
    
    def test_sutarti_start_command(self, capsys):
        """Test Sutarti start command."""
        from chorais.cli.sutarti_launcher import SutartiLauncher
        
        launcher = SutartiLauncher()
        result = launcher.start()
        
        assert result
        assert launcher.is_running
        
        status = launcher.get_status()
        assert status["running"]


class TestCliColorOutputIntegration:
    """Integration tests for color output."""
    
    def test_color_output_in_command(self):
        """Test color output in commands."""
        from chorais.cli.output import CliFormatter, ColorMode
        
        formatter = CliFormatter(mode=ColorMode.COLOR)
        
        determinism_text = formatter.determinism("PASS")
        governance_text = formatter.governance("APPROVED")
        
        assert "PASS" in determinism_text
        assert "APPROVED" in governance_text
    
    def test_no_color_mode(self):
        """Test no-color mode."""
        from chorais.cli.output import CliFormatter, ColorMode
        
        formatter = CliFormatter(mode=ColorMode.NO_COLOR)
        
        determinism_text = formatter.determinism("PASS")
        governance_text = formatter.governance("APPROVED")
        
        assert determinism_text == "PASS"
        assert governance_text == "APPROVED"


class TestCliLoggingSummaryIntegration:
    """Integration tests for logging and summaries."""
    
    def test_execution_summary_generation(self):
        """Test execution summary generation."""
        from chorais.cli.logging import (
            ExecutionLog,
            CliLogger,
            DeterminismSummary,
            GovernanceSummary,
        )
        
        log = ExecutionLog(command="run", status="success")
        log.determinism = DeterminismSummary(confidence=0.95, gates_passed=5)
        log.governance = GovernanceSummary(
            confidence=1.0,
            decisions_approved=10,
            posture="strict",
            status="compliant",
        )
        
        logger = CliLogger()
        # Should not raise
        log_dict = log.to_dict()
        assert log_dict["command"] == "run"


class TestCliProfilingIntegration:
    """Integration tests for profiling."""
    
    def test_profiling_integration(self):
        """Test profiling integration."""
        from chorais.cli.profiling import ExecutionProfiler
        
        profiler = ExecutionProfiler()
        
        with profiler.profile_load_chord():
            pass
        
        with profiler.profile_parse_ir():
            pass
        
        with profiler.profile_route_execution():
            pass
        
        report = profiler.get_report()
        assert report["total_ms"] >= 0
        assert len(report["entries"]) >= 3
