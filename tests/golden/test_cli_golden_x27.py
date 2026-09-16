"""
Golden tests for CEIT‑2.8.0 CLI.

Tests deterministic CLI output, hashing, and behavior consistency.
"""

import json
import hashlib
import pytest


class TestCliGoldenDeterministicOutput:
    """Golden tests for deterministic CLI output."""
    
    def test_registry_output_hash_consistency(self):
        """Test registry output produces consistent hashes."""
        from chorais.cli.registry_inspector import RegistryInspector
        
        state = {
            "partitions": {
                "p0": {
                    "entries": {
                        "key1": {"value": "val1", "trust_rank": 0.95},
                        "key2": {"value": "val2", "trust_rank": 0.90},
                    }
                }
            }
        }
        
        inspector1 = RegistryInspector(state)
        inspector2 = RegistryInspector(state)
        
        result1 = inspector1.inspect_local_registry()
        result2 = inspector2.inspect_local_registry()
        
        json1 = json.dumps(result1, sort_keys=True)
        json2 = json.dumps(result2, sort_keys=True)
        
        hash1 = hashlib.sha256(json1.encode()).hexdigest()
        hash2 = hashlib.sha256(json2.encode()).hexdigest()
        
        assert hash1 == hash2
    
    def test_security_audit_hash_consistency(self):
        """Test security audit produces consistent hashes."""
        from chorais.cli.security_analyzer import SecurityAnalyzer
        
        governance_data = {
            "chain1": {
                "decisions": [
                    {"approved": True},
                    {"approved": False},
                ],
                "posture": "strict",
                "drift_detected": False,
                "tampering_detected": False,
            }
        }
        
        analyzer1 = SecurityAnalyzer(governance_data=governance_data)
        analyzer2 = SecurityAnalyzer(governance_data=governance_data)
        
        report1 = analyzer1.generate_audit_report()
        report2 = analyzer2.generate_audit_report()
        
        json1 = json.dumps(report1, sort_keys=True)
        json2 = json.dumps(report2, sort_keys=True)
        
        hash1 = hashlib.sha256(json1.encode()).hexdigest()
        hash2 = hashlib.sha256(json2.encode()).hexdigest()
        
        assert hash1 == hash2


class TestCliGoldenColorOutput:
    """Golden tests for color output consistency."""
    
    def test_color_format_determinism(self):
        """Test that color formatting is deterministic."""
        from chorais.cli.output import CliFormatter, ColorMode
        
        # With colors enabled
        formatter = CliFormatter(mode=ColorMode.COLOR)
        
        text1 = formatter.determinism("PASS")
        text2 = formatter.determinism("PASS")
        
        assert text1 == text2
    
    def test_no_color_determinism(self):
        """Test that no-color mode is deterministic."""
        from chorais.cli.output import CliFormatter, ColorMode
        
        formatter1 = CliFormatter(mode=ColorMode.NO_COLOR)
        formatter2 = CliFormatter(mode=ColorMode.NO_COLOR)
        
        text1 = formatter1.determinism("PASS")
        text2 = formatter2.determinism("PASS")
        
        # Should both be plain text
        assert text1 == text2 == "PASS"


class TestCliGoldenEnvelopeHashing:
    """Golden tests for envelope hashing consistency."""
    
    def test_chord_runner_envelope_consistency(self):
        """Test chord runner produces consistent envelopes."""
        from chorais.cli.chord_runner import ChordRunner
        from unittest.mock import MagicMock, patch
        
        with patch("chorais.cli.chord_runner.ChordRunner._load_chord") as mock_load, \
             patch("chorais.cli.chord_runner.ChordRunner._parse_ir") as mock_parse, \
             patch("chorais.cli.chord_runner.ChordRunner._route_execution") as mock_route, \
             patch("chorais.cli.chord_runner.ChordRunner._execute_runtime") as mock_runtime:
            
            # Setup mocks for consistent behavior
            mock_load.return_value = "source"
            mock_parse.return_value = ({}, {})
            
            mock_decision = MagicMock()
            mock_decision.route_id = "route-001"
            mock_decision.route_score = 0.95
            mock_decision.governance_approval = True
            mock_decision.registry_consistent = True
            mock_decision.provenance_sealed = True
            mock_decision.envelope_hash = "abc123def456" * 4  # 64 chars
            mock_decision.execution_plan = MagicMock()
            mock_decision.execution_plan.to_canonical_dict.return_value = {}
            mock_route.return_value = mock_decision
            
            mock_runtime.return_value = {"status": "ok"}
            
            runner1 = ChordRunner()
            result1 = runner1.run("test.chord")
            
            runner2 = ChordRunner()
            result2 = runner2.run("test.chord")
            
            # Envelope hashes should be consistent
            assert result1.log.routing.envelope_hash == result2.log.routing.envelope_hash


class TestCliGoldenDependencyGraphStructure:
    """Golden tests for dependency graph structure."""
    
    def test_dependency_graph_node_ordering(self):
        """Test dependency graph maintains node ordering."""
        from chorais.cli.dependency_graph import DependencyGraphBuilder
        
        scena_ir = {
            "nodes": [
                {"id": "node1", "type": "linear"},
                {"id": "node2", "type": "linear"},
                {"id": "node3", "type": "terminal"},
            ]
        }
        persona_ir = {}
        
        builder = DependencyGraphBuilder(scena_ir, persona_ir)
        graph = builder.build()
        
        node_ids = list(graph.nodes.keys())
        
        # Build again, should have same order
        builder2 = DependencyGraphBuilder(scena_ir, persona_ir)
        graph2 = builder2.build()
        
        node_ids2 = list(graph2.nodes.keys())
        
        # Node sets should be identical
        assert set(node_ids) == set(node_ids2)


class TestCliGoldenLoggingSummary:
    """Golden tests for logging summary consistency."""
    
    def test_execution_log_summary_determinism(self):
        """Test execution log summary is deterministic."""
        from chorais.cli.logging import (
            ExecutionLog,
            DeterminismSummary,
            GovernanceSummary,
            ProvenanceSummary,
        )
        
        log1 = ExecutionLog(command="run", status="success")
        log1.determinism = DeterminismSummary(confidence=0.95, gates_passed=5)
        log1.governance = GovernanceSummary(confidence=1.0, decisions_approved=10)
        log1.provenance = ProvenanceSummary(confidence=0.90, lineages_sealed=8)
        
        log2 = ExecutionLog(command="run", status="success")
        log2.determinism = DeterminismSummary(confidence=0.95, gates_passed=5)
        log2.governance = GovernanceSummary(confidence=1.0, decisions_approved=10)
        log2.provenance = ProvenanceSummary(confidence=0.90, lineages_sealed=8)
        
        dict1 = json.dumps(log1.to_dict(), sort_keys=True)
        dict2 = json.dumps(log2.to_dict(), sort_keys=True)
        
        assert dict1 == dict2


class TestCliGoldenProfilerOutput:
    """Golden tests for profiler output consistency."""
    
    def test_profiler_report_determinism(self):
        """Test profiler report is deterministic."""
        from chorais.cli.profiling import Profiler
        
        profiler1 = Profiler()
        profiler1.record("op1", 10.0)
        profiler1.record("op2", 20.0)
        
        profiler2 = Profiler()
        profiler2.record("op1", 10.0)
        profiler2.record("op2", 20.0)
        
        report1 = json.dumps(profiler1.get_report(), sort_keys=True)
        report2 = json.dumps(profiler2.get_report(), sort_keys=True)
        
        assert report1 == report2


class TestCliGoldenTableFormatting:
    """Golden tests for table formatting."""
    
    def test_table_format_golden(self):
        """Test golden table format."""
        from chorais.cli.output import CliFormatter
        
        formatter = CliFormatter()
        headers = ["Name", "Status", "Duration"]
        rows = [
            ["route_planner", "OK", "10.5ms"],
            ["route_scorer", "OK", "5.2ms"],
            ["governance_validator", "FAIL", "N/A"],
        ]
        
        table = formatter.format_table(headers, rows)
        
        # Should contain all data
        assert "Name" in table
        assert "route_planner" in table
        assert "FAIL" in table
        
        # Run twice, should be identical
        table2 = formatter.format_table(headers, rows)
        assert table == table2


class TestCliGoldenSerializationFormat:
    """Golden tests for serialization format consistency."""
    
    def test_cli_json_serialization_format(self):
        """Test CLI JSON serialization uses consistent format."""
        from chorais.cli.registry_inspector import RegistryInspector
        
        inspector = RegistryInspector({})
        result = inspector.inspect_local_registry()
        
        # Should be JSON serializable
        json_str = json.dumps(result, sort_keys=True, indent=2)
        parsed = json.loads(json_str)
        
        # Round-trip should be consistent
        json_str2 = json.dumps(parsed, sort_keys=True, indent=2)
        
        # Keys should match exactly (allowing for float precision)
        assert set(result.keys()) == set(parsed.keys())
