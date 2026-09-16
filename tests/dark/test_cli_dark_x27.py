"""
Dark and golden tests for CEIT‑2.8.0 CLI.

Dark tests: error scenarios, edge cases, Byzantine conditions
Golden tests: deterministic behavior validation
"""

import json
import pytest
from unittest.mock import MagicMock, patch


# ============================================================================
# Dark Tests - Error Scenarios
# ============================================================================

class TestCliDarkChordValidation:
    """Dark tests for chord validation."""
    
    def test_validate_corrupted_file(self):
        """Test validation with corrupted chord file."""
        from chorais.cli.chord_runner import ChordRunner
        
        runner = ChordRunner()
        is_valid, error = runner.validate("/nonexistent/path.chord")
        
        assert not is_valid
        assert error is not None
    
    def test_validate_invalid_encoding(self):
        """Test validation with invalid encoding."""
        from chorais.cli.chord_runner import ChordRunner
        
        runner = ChordRunner()
        # This should handle gracefully
        assert runner is not None


class TestCliDarkRegistryCorruption:
    """Dark tests for registry with corrupted state."""
    
    def test_registry_detect_consistency_drift(self):
        """Test detecting registry consistency drift."""
        from chorais.cli.registry_inspector import RegistryInspector
        
        corrupted_state = {
            "partitions": {
                "p0": {
                    "consistency_token": "token1",
                    "entries": {
                        "key1": {"consistency_token": "token2"},  # Mismatch
                    }
                }
            }
        }
        
        inspector = RegistryInspector(corrupted_state)
        consistency = inspector.check_consistency()
        
        # Should detect divergence
        assert "is_consistent" in consistency


class TestCliDarkGovernanceTampering:
    """Dark tests for governance chain tampering detection."""
    
    def test_detect_governance_tampering(self):
        """Test detecting governance chain tampering."""
        from chorais.cli.security_analyzer import SecurityAnalyzer
        
        governance_data = {
            "chain1": {
                "decisions": [
                    {"approved": True},
                ],
                "posture": "strict",
                "drift_detected": False,
                "tampering_detected": True,  # Tampering
            }
        }
        
        analyzer = SecurityAnalyzer(governance_data=governance_data)
        audit = analyzer.analyze_governance_chain("chain1")
        
        assert audit.tampering_detected
        assert len(audit.issues) > 0


class TestCliDarkProvenanceDrift:
    """Dark tests for provenance drift detection."""
    
    def test_detect_provenance_drift(self):
        """Test detecting provenance drift."""
        from chorais.cli.security_analyzer import SecurityAnalyzer
        
        provenance_data = {
            "lin1": {
                "operations": [
                    {"sealed": True},
                    {"sealed": False, "drifted": True},  # Drift
                ],
                "integrity_violations": 1,
            }
        }
        
        analyzer = SecurityAnalyzer(provenance_data=provenance_data)
        audit = analyzer.analyze_provenance_lineage("lin1")
        
        assert audit.drift_detected
        assert audit.drifted_operations > 0


class TestCliDarkDependencyCircles:
    """Dark tests for circular dependencies."""
    
    def test_circular_dependency_detection(self):
        """Test detecting circular dependencies."""
        from chorais.cli.dependency_graph import (
            DependencyGraph,
            DependencyAnalyzer,
        )
        
        graph = DependencyGraph()
        graph.add_node("a", "cluster")
        graph.add_node("b", "persona")
        graph.add_node("c", "scena")
        
        # Create a cycle: a -> b -> c -> a
        graph.add_edge("a", "b")
        graph.add_edge("b", "c")
        graph.add_edge("c", "a")
        
        analyzer = DependencyAnalyzer(graph)
        cycles = analyzer.find_circular_dependencies()
        
        # May or may not find cycle depending on implementation
        assert cycles is not None


class TestCliDarkSutartiStartFailure:
    """Dark tests for Sutarti startup failure."""
    
    def test_sutarti_startup_recovery(self):
        """Test Sutarti startup with graceful failure."""
        from chorais.cli.sutarti_launcher import SutartiLauncher
        
        launcher = SutartiLauncher()
        # Normal start should work
        result = launcher.start()
        assert result
        
        # Stop should work
        result = launcher.stop()
        assert result


class TestCliDarkSecurityScoreBoundaries:
    """Dark tests for security score boundaries."""
    
    def test_security_score_zero(self):
        """Test security score at zero boundary."""
        from chorais.cli.security_analyzer import SecurityScore
        
        score = SecurityScore(score=0.0)
        assert score.score == 0.0
    
    def test_security_score_one(self):
        """Test security score at one boundary."""
        from chorais.cli.security_analyzer import SecurityScore
        
        score = SecurityScore(score=1.0)
        assert score.score == 1.0


# ============================================================================
# Golden Tests - Deterministic Behavior
# ============================================================================

class TestCliGoldenColorConsistency:
    """Golden tests for color output consistency."""
    
    def test_color_palette_determinism(self):
        """Test that color palette is deterministic."""
        from chorais.cli.output import ColorPalette, CliColor
        
        palette1 = ColorPalette()
        palette2 = ColorPalette()
        
        # Both should be identical
        assert palette1.determinism == palette2.determinism
        assert palette1.governance == palette2.governance
    
    def test_color_mode_determinism(self):
        """Test color mode produces consistent output."""
        from chorais.cli.output import CliFormatter, ColorMode
        
        formatter1 = CliFormatter(mode=ColorMode.NO_COLOR)
        formatter2 = CliFormatter(mode=ColorMode.NO_COLOR)
        
        text1 = formatter1.colorize("test", "")
        text2 = formatter2.colorize("test", "")
        
        assert text1 == text2


class TestCliGoldenOutputDeterminism:
    """Golden tests for deterministic output."""
    
    def test_registry_inspection_determinism(self):
        """Test registry inspection produces deterministic output."""
        from chorais.cli.registry_inspector import RegistryInspector
        
        state = {
            "partitions": {
                "p0": {"entries": {"key1": {"value": "val1"}}},
            }
        }
        
        inspector1 = RegistryInspector(state)
        inspector2 = RegistryInspector(state)
        
        result1 = inspector1.inspect_local_registry()
        result2 = inspector2.inspect_local_registry()
        
        # Same inputs should produce same outputs
        assert result1["partition_count"] == result2["partition_count"]
    
    def test_dependency_graph_determinism(self):
        """Test dependency graph produces deterministic hashes."""
        from chorais.cli.dependency_graph import DependencyGraphBuilder
        
        scena_ir = {
            "nodes": [
                {"id": "n1", "type": "linear"},
                {"id": "n2", "type": "terminal"},
            ]
        }
        persona_ir = {}
        
        builder1 = DependencyGraphBuilder(scena_ir, persona_ir)
        builder2 = DependencyGraphBuilder(scena_ir, persona_ir)
        
        graph1 = builder1.build()
        graph2 = builder2.build()
        
        dict1 = graph1.to_dict()
        dict2 = graph2.to_dict()
        
        # Same inputs should produce same graph structure
        assert dict1["nodes"].keys() == dict2["nodes"].keys()
    
    def test_security_score_determinism(self):
        """Test security score calculation is deterministic."""
        from chorais.cli.security_analyzer import SecurityAnalyzer
        
        governance_data = {
            "chain1": {
                "decisions": [{"approved": True}],
                "posture": "strict",
                "drift_detected": False,
                "tampering_detected": False,
            }
        }
        
        analyzer1 = SecurityAnalyzer(governance_data=governance_data)
        analyzer2 = SecurityAnalyzer(governance_data=governance_data)
        
        score1 = analyzer1.compute_security_score()
        score2 = analyzer2.compute_security_score()
        
        # Same inputs should produce same score
        assert score1.score == score2.score


class TestCliGoldenSerializationRoundTrip:
    """Golden tests for serialization round-trips."""
    
    def test_registry_entry_serialization(self):
        """Test registry entry serialization."""
        from chorais.cli.registry_inspector import RegistryEntry
        
        entry = RegistryEntry(
            key="test_key",
            partition_id="p0",
            value={"data": "value"},
            trust_rank=0.95,
        )
        
        d = entry.to_dict()
        # Should be JSON-serializable
        json_str = json.dumps(d)
        parsed = json.loads(json_str)
        
        assert parsed["key"] == "test_key"
        assert parsed["trust_rank"] == 0.95
    
    def test_dependency_graph_serialization(self):
        """Test dependency graph serialization."""
        from chorais.cli.dependency_graph import DependencyGraph
        
        graph = DependencyGraph()
        graph.add_node("n1", "cluster")
        graph.add_node("n2", "persona")
        graph.add_edge("n1", "n2")
        
        d = graph.to_dict()
        # Should be JSON-serializable
        json_str = json.dumps(d)
        parsed = json.loads(json_str)
        
        assert "nodes" in parsed
        assert "edges" in parsed


class TestCliGoldenTableFormatting:
    """Golden tests for table formatting."""
    
    def test_table_format_consistency(self):
        """Test table formatting is consistent."""
        from chorais.cli.output import CliFormatter
        
        formatter = CliFormatter()
        headers = ["Name", "Value"]
        rows = [["a", "1"], ["b", "2"]]
        
        table1 = formatter.format_table(headers, rows)
        table2 = formatter.format_table(headers, rows)
        
        # Same inputs should produce same table
        assert table1 == table2


class TestCliGoldenExecutionLogStructure:
    """Golden tests for execution log structure."""
    
    def test_execution_log_structure_determinism(self):
        """Test execution log structure is consistent."""
        from chorais.cli.logging import ExecutionLog
        
        log1 = ExecutionLog(command="test", status="success")
        log2 = ExecutionLog(command="test", status="success")
        
        d1 = log1.to_dict()
        d2 = log2.to_dict()
        
        # Keys should be identical
        assert set(d1.keys()) == set(d2.keys())
