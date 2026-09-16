"""
Unit tests for chord runner module.
"""

import pytest
from unittest.mock import MagicMock, patch
from chorais.cli.chord_runner import ChordRunner, ChordRunResult


class TestChordRunner:
    """Tests for chord runner."""
    
    def test_runner_creation(self):
        """Test runner creation."""
        runner = ChordRunner()
        assert runner is not None
        assert not runner.profile
        assert not runner.verbose
    
    def test_runner_with_profiling(self):
        """Test runner with profiling enabled."""
        runner = ChordRunner(profile=True, verbose=True)
        assert runner.profile
        assert runner.verbose
        assert runner.profiler is not None
    
    @patch("chorais.cli.chord_runner.ChordRunner._load_chord")
    @patch("chorais.cli.chord_runner.ChordRunner._parse_ir")
    @patch("chorais.cli.chord_runner.ChordRunner._route_execution")
    @patch("chorais.cli.chord_runner.ChordRunner._execute_runtime")
    def test_run_success(self, mock_runtime, mock_route, mock_parse, mock_load):
        """Test successful chord execution."""
        mock_load.return_value = "chord_source"
        mock_parse.return_value = ({}, {})
        
        mock_decision = MagicMock()
        mock_decision.route_id = "route-001"
        mock_decision.route_score = 0.95
        mock_decision.governance_approval = True
        mock_decision.registry_consistent = True
        mock_decision.provenance_sealed = True
        mock_decision.envelope_hash = "hash123"
        mock_decision.execution_plan = MagicMock()
        mock_decision.execution_plan.to_canonical_dict.return_value = {}
        mock_route.return_value = mock_decision
        
        mock_runtime.return_value = {"result": "success"}
        
        runner = ChordRunner()
        result = runner.run("test.chord")
        
        assert result.status == "success"
        assert result.log.command == "run"
        assert result.log.status == "success"
    
    def test_validate_nonexistent_file(self):
        """Test validation of nonexistent file."""
        runner = ChordRunner()
        is_valid, error = runner.validate("/nonexistent/file.chord")
        assert not is_valid
        assert error is not None
    
    @patch("chorais.cli.chord_runner.ChordRunner._load_chord")
    @patch("chorais.cli.chord_runner.ChordRunner._parse_ir")
    def test_validate_success(self, mock_parse, mock_load):
        """Test successful validation."""
        mock_load.return_value = "chord_source"
        mock_parse.return_value = ({"valid": True}, {"valid": True})
        
        runner = ChordRunner()
        is_valid, error = runner.validate("test.chord")
        
        assert is_valid
        assert error is None
    
    @patch("chorais.cli.chord_runner.ChordRunner._load_chord")
    @patch("chorais.cli.chord_runner.ChordRunner._parse_ir")
    @patch("chorais.cli.chord_runner.ChordRunner._route_execution")
    def test_debug_plan(self, mock_route, mock_parse, mock_load):
        """Test debug plan generation."""
        mock_load.return_value = "chord_source"
        mock_parse.return_value = ({"nodes": []}, {"personas": []})
        
        mock_decision = MagicMock()
        mock_decision.route_id = "route-001"
        mock_decision.route_score = 0.95
        mock_decision.governance_approval = True
        mock_decision.registry_consistent = True
        mock_decision.provenance_sealed = True
        mock_decision.envelope_hash = "hash123"
        mock_decision.execution_plan = MagicMock()
        mock_decision.execution_plan.to_canonical_dict.return_value = {}
        mock_route.return_value = mock_decision
        
        runner = ChordRunner()
        plan = runner.debug_plan("test.chord")
        
        assert "scena_ir" in plan
        assert "persona_ir" in plan
        assert "routing_decision" in plan
        assert "execution_plan" in plan


class TestChordRunResult:
    """Tests for chord run result."""
    
    def test_result_creation(self):
        """Test result creation."""
        from chorais.cli.logging import ExecutionLog
        
        log = ExecutionLog(command="test")
        result = ChordRunResult(
            status="success",
            output={"data": "value"},
            log=log,
        )
        
        assert result.status == "success"
        assert result.output == {"data": "value"}
        assert result.log == log
    
    def test_result_with_error(self):
        """Test result with error."""
        from chorais.cli.logging import ExecutionLog
        
        log = ExecutionLog(command="test")
        result = ChordRunResult(
            status="failure",
            output={},
            log=log,
            error_message="Test error",
        )
        
        assert result.status == "failure"
        assert result.error_message == "Test error"
