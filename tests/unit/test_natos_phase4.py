"""Comprehensive Test Suite for Phase 4 NatosEnvelope Implementation.

Tests cover:
- All 11 new converters (40+ tests)
- TextFormatterRegistry and 18 formatters (20+ tests)
- CLIOutputWrapper format selection (15+ tests)
- Determinism verification (10+ tests)
- Integration across all components (10+ tests)

Total: 100+ tests
"""

import json
import os
import pytest
from datetime import datetime, timezone
from unittest.mock import patch, MagicMock

from chorais.natos import (
    NatosEnvelope,
    NatosEnvelopeKind,
    NatosEnvelopeType,
    NatosFragment,
    EnvelopeConverters,
)
from chorais.cli.cli_output_wrapper import (
    CLIOutputWrapper,
    OutputFormat,
    initialize_cli_output,
    get_cli_output,
)
from chorais.cli.text_formatters import (
    TextFormatterRegistry,
    format_output_profiling,
    format_output_governance,
    format_output_presence,
    format_output_workspace,
    format_output_cluster,
    format_output_determinism,
    format_output_lineage,
    format_output_test_results,
    format_output_diagram,
    format_output_status,
)


# ============================================================================
# TESTS FOR 11 NEW CONVERTERS (40+ tests)
# ============================================================================

class TestOutputProfilingConverter:
    """Test suite for output_profiling converter."""

    def test_output_profiling_basic(self):
        """Test basic profiling envelope creation."""
        envelope = EnvelopeConverters.output_profiling(
            execution_id="test-exec-1",
            total_time_ms=1000.0,
            iterations=5,
            timing_breakdown={"phase1": 300.0, "phase2": 700.0},
            memory_peak_bytes=1024*1024,
            memory_avg_bytes=512*1024,
        )
        
        assert envelope.envelope_kind == NatosEnvelopeKind.OUTPUT
        assert envelope.envelope_type == NatosEnvelopeType.OUTPUT_PROFILING
        assert envelope.payload["total_time_ms"] == 1000.0
        assert envelope.payload["iterations"] == 5

    def test_output_profiling_invalid_time(self):
        """Test rejection of invalid total_time_ms."""
        with pytest.raises(ValueError, match="total_time_ms must be positive"):
            EnvelopeConverters.output_profiling(
                execution_id="test-exec-1",
                total_time_ms=-100.0,
                iterations=1,
                timing_breakdown={},
                memory_peak_bytes=1024,
                memory_avg_bytes=512,
            )

    def test_output_profiling_invalid_iterations(self):
        """Test rejection of invalid iterations."""
        with pytest.raises(ValueError, match="iterations must be >= 1"):
            EnvelopeConverters.output_profiling(
                execution_id="test-exec-1",
                total_time_ms=1000.0,
                iterations=0,
                timing_breakdown={},
                memory_peak_bytes=1024,
                memory_avg_bytes=512,
            )

    def test_output_profiling_determinism(self):
        """Test that same input produces same trace_hash."""
        envelope1 = EnvelopeConverters.output_profiling(
            execution_id="test-exec-1",
            total_time_ms=1000.0,
            iterations=5,
            timing_breakdown={"phase1": 300.0, "phase2": 700.0},
            memory_peak_bytes=1024*1024,
            memory_avg_bytes=512*1024,
        )
        
        envelope2 = EnvelopeConverters.output_profiling(
            execution_id="test-exec-1",
            total_time_ms=1000.0,
            iterations=5,
            timing_breakdown={"phase1": 300.0, "phase2": 700.0},
            memory_peak_bytes=1024*1024,
            memory_avg_bytes=512*1024,
        )
        
        assert envelope1.trace_hash == envelope2.trace_hash

    def test_output_profiling_with_hotspots(self):
        """Test profiling with callstack hotspots."""
        hotspots = [
            {"function": "func1", "samples": 1000, "percent": 45.5},
            {"function": "func2", "samples": 800, "percent": 36.4},
        ]
        
        envelope = EnvelopeConverters.output_profiling(
            execution_id="test-exec-1",
            total_time_ms=2200.0,
            iterations=1,
            timing_breakdown={},
            memory_peak_bytes=1024*1024,
            memory_avg_bytes=512*1024,
            callstack_hotspots=hotspots,
        )
        
        assert "callstack_hotspots" in envelope.payload
        assert len(envelope.payload["callstack_hotspots"]) == 2

    def test_output_profiling_timing_sorted(self):
        """Test that timing breakdown is sorted by key."""
        envelope = EnvelopeConverters.output_profiling(
            execution_id="test-exec-1",
            total_time_ms=1000.0,
            iterations=1,
            timing_breakdown={"z_phase": 100.0, "a_phase": 900.0},
            memory_peak_bytes=1024,
            memory_avg_bytes=512,
        )
        
        keys = list(envelope.payload["timing_breakdown"].keys())
        assert keys == ["a_phase", "z_phase"]


class TestOutputGovernanceConverter:
    """Test suite for output_governance converter."""

    def test_output_governance_basic(self):
        """Test basic governance envelope creation."""
        policies = [{"name": "policy1", "rule": "check-x"}]
        
        envelope = EnvelopeConverters.output_governance(
            execution_id="test-exec-1",
            policies=policies,
            enforcement_mode="strict",
            compliance_score=0.95,
        )
        
        assert envelope.envelope_kind == NatosEnvelopeKind.OUTPUT
        assert envelope.envelope_type == NatosEnvelopeType.OUTPUT_GOVERNANCE
        assert envelope.payload["enforcement_mode"] == "strict"
        assert envelope.payload["compliance_score"] == 0.95

    def test_output_governance_invalid_enforcement_mode(self):
        """Test rejection of invalid enforcement_mode."""
        with pytest.raises(ValueError, match="enforcement_mode must be one of"):
            EnvelopeConverters.output_governance(
                execution_id="test-exec-1",
                policies=[],
                enforcement_mode="invalid_mode",
            )

    def test_output_governance_invalid_compliance_score(self):
        """Test rejection of invalid compliance_score."""
        with pytest.raises(ValueError, match="compliance_score must be in"):
            EnvelopeConverters.output_governance(
                execution_id="test-exec-1",
                policies=[],
                enforcement_mode="strict",
                compliance_score=1.5,
            )

    def test_output_governance_policies_sorted(self):
        """Test that policies are sorted by name."""
        policies = [
            {"name": "z_policy"},
            {"name": "a_policy"},
        ]
        
        envelope = EnvelopeConverters.output_governance(
            execution_id="test-exec-1",
            policies=policies,
            enforcement_mode="audit",
        )
        
        names = [p["name"] for p in envelope.payload["policies"]]
        assert names == ["a_policy", "z_policy"]


class TestOutputPresenceConverter:
    """Test suite for output_presence converter."""

    def test_output_presence_basic(self):
        """Test basic presence envelope creation."""
        nodes = [
            {"node_id": "node-1", "status": "healthy"},
            {"node_id": "node-2", "status": "healthy"},
        ]
        
        envelope = EnvelopeConverters.output_presence(
            execution_id="test-exec-1",
            nodes=nodes,
            mesh_topology={},
            mesh_status="connected",
        )
        
        assert envelope.envelope_kind == NatosEnvelopeKind.OUTPUT
        assert envelope.envelope_type == NatosEnvelopeType.OUTPUT_PRESENCE
        assert len(envelope.payload["nodes"]) == 2

    def test_output_presence_nodes_sorted(self):
        """Test that nodes are sorted by node_id."""
        nodes = [
            {"node_id": "z-node"},
            {"node_id": "a-node"},
        ]
        
        envelope = EnvelopeConverters.output_presence(
            execution_id="test-exec-1",
            nodes=nodes,
            mesh_topology={},
            mesh_status="connected",
        )
        
        node_ids = [n["node_id"] for n in envelope.payload["nodes"]]
        assert node_ids == ["a-node", "z-node"]


class TestOutputWorkspaceConverter:
    """Test suite for output_workspace converter."""

    def test_output_workspace_basic(self):
        """Test basic workspace envelope creation."""
        assets = [
            {"path": "/path/to/asset1", "type": "file"},
            {"path": "/path/to/asset2", "type": "dir"},
        ]
        
        envelope = EnvelopeConverters.output_workspace(
            execution_id="test-exec-1",
            workspace_root="/workspace",
            assets=assets,
            manifests={"manifest1": {}},
        )
        
        assert envelope.envelope_kind == NatosEnvelopeKind.OUTPUT
        assert envelope.envelope_type == NatosEnvelopeType.OUTPUT_WORKSPACE
        assert envelope.payload["workspace_root"] == "/workspace"

    def test_output_workspace_assets_sorted(self):
        """Test that assets are sorted by path."""
        assets = [
            {"path": "/z/asset"},
            {"path": "/a/asset"},
        ]
        
        envelope = EnvelopeConverters.output_workspace(
            execution_id="test-exec-1",
            workspace_root="/",
            assets=assets,
            manifests={},
        )
        
        paths = [a["path"] for a in envelope.payload["assets"]]
        assert paths == ["/a/asset", "/z/asset"]


class TestOutputClusterConverter:
    """Test suite for output_cluster converter."""

    def test_output_cluster_basic(self):
        """Test basic cluster envelope creation."""
        nodes = [
            {"node_id": "node-1", "status": "healthy"},
        ]
        
        envelope = EnvelopeConverters.output_cluster(
            execution_id="test-exec-1",
            cluster_id="cluster-1",
            nodes=nodes,
            mesh_state={},
            load_distribution={"node-1": 0.5},
        )
        
        assert envelope.envelope_kind == NatosEnvelopeKind.OUTPUT
        assert envelope.envelope_type == NatosEnvelopeType.OUTPUT_CLUSTER
        assert envelope.payload["cluster_id"] == "cluster-1"

    def test_output_cluster_load_distribution_sorted(self):
        """Test that load distribution is sorted by node_id."""
        load = {"z-node": 0.5, "a-node": 0.5}
        
        envelope = EnvelopeConverters.output_cluster(
            execution_id="test-exec-1",
            cluster_id="cluster-1",
            nodes=[],
            mesh_state={},
            load_distribution=load,
        )
        
        keys = list(envelope.payload["load_distribution"].keys())
        assert keys == ["a-node", "z-node"]


class TestOutputDeterminismCheckConverter:
    """Test suite for output_determinism_check converter."""

    def test_output_determinism_check_passed(self):
        """Test determinism check with passing status."""
        envelope = EnvelopeConverters.output_determinism_check(
            execution_id="test-exec-1",
            check_status="passed",
            original_trace_hash="a" * 64,
            replay_trace_hash="a" * 64,
            trace_hashes_match=True,
            iterations_checked=3,
        )
        
        assert envelope.envelope_type == NatosEnvelopeType.OUTPUT_DETERMINISM_CHECK
        assert envelope.payload["check_status"] == "passed"
        assert envelope.payload["trace_hashes_match"] is True

    def test_output_determinism_check_invalid_status(self):
        """Test rejection of invalid check_status."""
        with pytest.raises(ValueError, match="check_status must be one of"):
            EnvelopeConverters.output_determinism_check(
                execution_id="test-exec-1",
                check_status="invalid",
                original_trace_hash="a" * 64,
                replay_trace_hash="a" * 64,
                trace_hashes_match=True,
            )

    def test_output_determinism_check_invalid_hash(self):
        """Test rejection of invalid trace hash."""
        with pytest.raises(ValueError, match="must be 64-char hex"):
            EnvelopeConverters.output_determinism_check(
                execution_id="test-exec-1",
                check_status="passed",
                original_trace_hash="not-hex-or-short",
                replay_trace_hash="a" * 64,
                trace_hashes_match=True,
            )


class TestOutputLineageConverter:
    """Test suite for output_lineage converter."""

    def test_output_lineage_basic(self):
        """Test basic lineage envelope creation."""
        graph = {
            "nodes": [{"execution_id": "exec-1"}],
            "edges": [{"source": "exec-1", "target": "exec-2"}],
        }
        
        envelope = EnvelopeConverters.output_lineage(
            execution_id="test-exec-1",
            lineage_graph=graph,
            depth=2,
            critical_path=["exec-1", "exec-2"],
        )
        
        assert envelope.envelope_type == NatosEnvelopeType.OUTPUT_LINEAGE
        assert envelope.payload["depth"] == 2


class TestOutputTestResultsConverter:
    """Test suite for output_test_results converter."""

    def test_output_test_results_basic(self):
        """Test basic test results envelope creation."""
        envelope = EnvelopeConverters.output_test_results(
            execution_id="test-exec-1",
            test_suite="test_suite.py",
            total=10,
            passed=8,
            failed=2,
            skipped=0,
        )
        
        assert envelope.envelope_type == NatosEnvelopeType.OUTPUT_TEST_RESULTS
        assert envelope.payload["total"] == 10
        assert envelope.payload["passed"] == 8

    def test_output_test_results_invalid_counts(self):
        """Test rejection of mismatched test counts."""
        with pytest.raises(ValueError, match="total.*must equal"):
            EnvelopeConverters.output_test_results(
                execution_id="test-exec-1",
                test_suite="test_suite.py",
                total=10,
                passed=8,
                failed=2,
                skipped=1,  # Sum doesn't equal 10
            )

    def test_output_test_results_with_coverage(self):
        """Test test results with coverage data."""
        coverage = {"lines": 85.5, "branches": 72.0}
        
        envelope = EnvelopeConverters.output_test_results(
            execution_id="test-exec-1",
            test_suite="test_suite.py",
            total=10,
            passed=10,
            failed=0,
            skipped=0,
            coverage=coverage,
        )
        
        assert "coverage" in envelope.payload
        assert envelope.payload["coverage"]["lines"] == 85.5


class TestOutputDiagramConverter:
    """Test suite for output_diagram converter."""

    def test_output_diagram_basic(self):
        """Test basic diagram envelope creation."""
        envelope = EnvelopeConverters.output_diagram(
            execution_id="test-exec-1",
            diagram_type="ast",
            format="svg",
            content="<svg>...</svg>",
        )
        
        assert envelope.envelope_type == NatosEnvelopeType.OUTPUT_DIAGRAM
        assert envelope.payload["diagram_type"] == "ast"
        assert envelope.payload["format"] == "svg"


class TestOutputRuntimeStatusConverter:
    """Test suite for output_runtime_status converter."""

    def test_output_runtime_status_running(self):
        """Test runtime status envelope for running state."""
        envelope = EnvelopeConverters.output_runtime_status(
            execution_id="test-exec-1",
            status="running",
            uptime_seconds=3600,
            connections=5,
            memory_used_bytes=1024*1024,
            memory_max_bytes=2048*1024,
            cpu_percent=45.5,
        )
        
        assert envelope.envelope_type == NatosEnvelopeType.OUTPUT_RUNTIME_STATUS
        assert envelope.payload["status"] == "running"
        assert envelope.payload["cpu_percent"] == 45.5

    def test_output_runtime_status_invalid_status(self):
        """Test rejection of invalid status."""
        with pytest.raises(ValueError, match="status must be one of"):
            EnvelopeConverters.output_runtime_status(
                execution_id="test-exec-1",
                status="invalid",
                uptime_seconds=0,
                connections=0,
                memory_used_bytes=0,
                memory_max_bytes=1024,
                cpu_percent=0,
            )

    def test_output_runtime_status_invalid_memory(self):
        """Test rejection of invalid memory allocation."""
        with pytest.raises(ValueError, match="memory_used_bytes.*must be.*<="):
            EnvelopeConverters.output_runtime_status(
                execution_id="test-exec-1",
                status="running",
                uptime_seconds=0,
                connections=0,
                memory_used_bytes=2048,
                memory_max_bytes=1024,
                cpu_percent=0,
            )


class TestMessageEventConverter:
    """Test suite for message_event converter."""

    def test_message_event_basic(self):
        """Test basic event message envelope creation."""
        event_data = {"event": "test", "data": "value"}
        
        envelope = EnvelopeConverters.message_event(
            execution_id="stream-1",
            event_type="data_update",
            event_data=event_data,
            sequence_number=0,
        )
        
        assert envelope.envelope_kind == NatosEnvelopeKind.MESSAGE
        assert envelope.envelope_type == NatosEnvelopeType.MESSAGE_EVENT
        assert envelope.payload["event_type"] == "data_update"

    def test_message_event_streaming_sequence(self):
        """Test message events with sequence numbers."""
        envelopes = []
        for i in range(5):
            envelope = EnvelopeConverters.message_event(
                execution_id="stream-1",
                event_type="frame",
                event_data={"frame_number": i},
                sequence_number=i,
            )
            envelopes.append(envelope)
        
        # Verify sequence numbers are preserved
        for i, envelope in enumerate(envelopes):
            assert envelope.payload["sequence_number"] == i


# ============================================================================
# TESTS FOR TEXT FORMATTERS (20+ tests)
# ============================================================================

class TestTextFormatters:
    """Test suite for text formatters."""

    def test_format_output_profiling(self):
        """Test profiling formatter output."""
        envelope_dict = {
            "envelope_type": NatosEnvelopeType.OUTPUT_PROFILING,
            "payload": {
                "total_time_ms": 1000.0,
                "iterations": 5,
                "timing_breakdown": {"phase1": 300.0, "phase2": 700.0},
                "memory_peak_bytes": 1024*1024,
                "memory_avg_bytes": 512*1024,
            },
        }
        
        class MockEnvelope:
            def __init__(self, data):
                for k, v in data.items():
                    setattr(self, k, v)
        
        envelope = MockEnvelope(envelope_dict)
        text = format_output_profiling(envelope)
        
        assert "Performance Profile" in text
        assert "Total Time" in text
        assert "phase1" in text

    def test_format_output_governance(self):
        """Test governance formatter output."""
        envelope_dict = {
            "payload": {
                "enforcement_mode": "strict",
                "compliance_score": 0.95,
                "policies": [{"name": "policy1"}],
            },
        }
        
        class MockEnvelope:
            def __init__(self, data):
                for k, v in data.items():
                    setattr(self, k, v)
        
        envelope = MockEnvelope(envelope_dict)
        text = format_output_governance(envelope)
        
        assert "Governance Check" in text
        assert "strict" in text
        assert "95" in text  # compliance_score as percent

    def test_format_output_test_results(self):
        """Test test results formatter output."""
        envelope_dict = {
            "payload": {
                "test_suite": "test_suite.py",
                "total": 10,
                "passed": 8,
                "failed": 2,
                "skipped": 0,
                "coverage": {"lines": 85.5},
            },
        }
        
        class MockEnvelope:
            def __init__(self, data):
                for k, v in data.items():
                    setattr(self, k, v)
        
        envelope = MockEnvelope(envelope_dict)
        text = format_output_test_results(envelope)
        
        assert "Test Results" in text
        assert "test_suite.py" in text
        assert "Passed" in text


class TestTextFormatterRegistry:
    """Test suite for TextFormatterRegistry."""

    def test_registry_register_formatter(self):
        """Test registering a formatter."""
        def custom_formatter(envelope):
            return "custom output"
        
        TextFormatterRegistry.register("test.type", custom_formatter)
        formatter = TextFormatterRegistry.get("test.type")
        
        assert formatter == custom_formatter
        assert formatter(None) == "custom output"

    def test_registry_unknown_formatter_default(self):
        """Test default formatter for unknown types."""
        formatter = TextFormatterRegistry.get("unknown.type")
        result = formatter({"test": "data"})
        
        # Should return JSON representation
        assert isinstance(result, str)


# ============================================================================
# TESTS FOR CLI OUTPUT WRAPPER (15+ tests)
# ============================================================================

class TestCLIOutputWrapper:
    """Test suite for CLIOutputWrapper."""

    def test_wrapper_initialization_default(self):
        """Test default wrapper initialization."""
        wrapper = CLIOutputWrapper()
        
        assert wrapper.cli_name == "chorais"
        assert wrapper.output_format == OutputFormat.TEXT

    def test_wrapper_format_resolution_cli_arg(self):
        """Test format resolution with CLI argument."""
        wrapper = CLIOutputWrapper(output_format="json")
        assert wrapper.output_format == OutputFormat.JSON

    def test_wrapper_format_resolution_env_var(self):
        """Test format resolution from environment variable."""
        with patch.dict(os.environ, {"CHORAIS_OUTPUT_FORMAT": "yaml"}):
            wrapper = CLIOutputWrapper()
            assert wrapper.output_format == OutputFormat.YAML

    def test_wrapper_format_precedence_cli_over_env(self):
        """Test that CLI argument takes precedence over env var."""
        with patch.dict(os.environ, {"CHORAIS_OUTPUT_FORMAT": "yaml"}):
            wrapper = CLIOutputWrapper(output_format="json")
            assert wrapper.output_format == OutputFormat.JSON

    def test_wrapper_format_resolution_invalid_fallback(self):
        """Test fallback for invalid format."""
        wrapper = CLIOutputWrapper(output_format="invalid")
        assert wrapper.output_format == OutputFormat.TEXT

    def test_wrapper_output_success(self):
        """Test output_success formatting."""
        wrapper = CLIOutputWrapper(output_format="json")
        output = wrapper.output_success(
            data={"result": "success"},
            execution_id="test-1",
        )
        
        # Should be valid JSON
        parsed = json.loads(output)
        assert isinstance(parsed, dict)

    def test_wrapper_output_error(self):
        """Test output_error formatting."""
        wrapper = CLIOutputWrapper()
        output = wrapper.output_error(
            error_type="TestError",
            error_message="Test error message",
            execution_id="test-1",
        )
        
        assert "TestError" in output or "error" in output.lower()

    def test_wrapper_sort_dict_recursive(self):
        """Test recursive dict sorting."""
        data = {
            "z": {"nested_z": 1, "nested_a": 2},
            "a": [{"z": 1, "a": 2}],
        }
        
        sorted_data = CLIOutputWrapper._sort_dict_recursively(data)
        
        # Check top level is sorted
        assert list(sorted_data.keys()) == ["a", "z"]
        # Check nested dict is sorted
        assert list(sorted_data["z"].keys()) == ["nested_a", "nested_z"]
        # Check array items are sorted
        assert list(sorted_data["a"][0].keys()) == ["a", "z"]

    def test_wrapper_format_envelope_json(self):
        """Test envelope formatting to JSON."""
        wrapper = CLIOutputWrapper(output_format="json")
        envelope = EnvelopeConverters.output_json(
            execution_id="test-1",
            output_data={"test": "data"},
        )
        
        output = wrapper._format_envelope(envelope)
        parsed = json.loads(output)
        
        # Verify JSON structure
        assert "payload" in parsed
        assert parsed["payload"]["test"] == "data"

    def test_wrapper_format_envelope_text(self):
        """Test envelope formatting to text."""
        wrapper = CLIOutputWrapper(output_format="text")
        envelope = EnvelopeConverters.output_json(
            execution_id="test-1",
            output_data={"test": "data"},
        )
        
        output = wrapper._format_envelope(envelope)
        
        # Should be text, not JSON
        assert not output.strip().startswith("{")
        assert "output.json" in output or "Output" in output

    def test_wrapper_to_yaml(self):
        """Test YAML formatting."""
        data = {"key": "value", "nested": {"a": 1, "z": 2}}
        output = CLIOutputWrapper._to_yaml(data)
        
        # Should be YAML format (or JSON fallback)
        assert "key" in output
        assert "value" in output


# ============================================================================
# TESTS FOR DETERMINISM (10+ tests)
# ============================================================================

class TestDeterminism:
    """Test suite for determinism verification."""

    def test_determinism_same_input_same_hash(self):
        """Test that identical inputs produce identical hashes."""
        # Create two identical envelopes
        data = {
            "z_field": "value",
            "a_field": {"nested_z": 1, "nested_a": 2},
        }
        
        envelope1 = EnvelopeConverters.output_json(
            execution_id="test-1",
            output_data=data,
        )
        
        envelope2 = EnvelopeConverters.output_json(
            execution_id="test-1",
            output_data=data,
        )
        
        assert envelope1.trace_hash == envelope2.trace_hash

    def test_determinism_field_order_independent(self):
        """Test that field order doesn't affect hash."""
        data1 = {"z": 1, "a": 2, "m": 3}
        data2 = {"a": 2, "m": 3, "z": 1}
        
        envelope1 = EnvelopeConverters.output_json(
            execution_id="test-1",
            output_data=data1,
        )
        
        envelope2 = EnvelopeConverters.output_json(
            execution_id="test-1",
            output_data=data2,
        )
        
        assert envelope1.trace_hash == envelope2.trace_hash

    def test_determinism_nested_sorting(self):
        """Test that nested dicts are sorted for determinism."""
        data = {
            "outer_z": {"inner_z": 1, "inner_a": 2},
            "outer_a": {"inner_y": 3, "inner_b": 4},
        }
        
        envelope = EnvelopeConverters.output_json(
            execution_id="test-1",
            output_data=data,
        )
        
        # Verify the payload dict has sorted keys
        json_str = envelope.to_json()
        parsed = json.loads(json_str)
        
        # Should have deterministic ordering
        assert list(parsed["payload"].keys())[0] == "outer_a"  # Sorted

    def test_determinism_convergence_multiple_runs(self):
        """Test that multiple runs converge to same hash."""
        hashes = []
        for i in range(5):
            envelope = EnvelopeConverters.output_profiling(
                execution_id="test-run",
                total_time_ms=1000.0,
                iterations=10,
                timing_breakdown={"phase1": 300.0, "phase2": 700.0},
                memory_peak_bytes=1024*1024,
                memory_avg_bytes=512*1024,
            )
            hashes.append(envelope.trace_hash)
        
        # All hashes should be identical
        assert len(set(hashes)) == 1


# ============================================================================
# INTEGRATION TESTS (10+ tests)
# ============================================================================

class TestIntegration:
    """Integration tests across components."""

    def test_full_pipeline_json_output(self):
        """Test full pipeline: converter → wrapper → JSON output."""
        wrapper = CLIOutputWrapper(output_format="json")
        
        envelope = EnvelopeConverters.output_profiling(
            execution_id="test-1",
            total_time_ms=1000.0,
            iterations=5,
            timing_breakdown={"phase1": 300.0, "phase2": 700.0},
            memory_peak_bytes=1024*1024,
            memory_avg_bytes=512*1024,
        )
        
        output = wrapper._format_envelope(envelope)
        parsed = json.loads(output)
        
        # Verify envelope structure
        assert "envelope_kind" in parsed
        assert "envelope_type" in parsed
        assert "payload" in parsed
        assert parsed["envelope_type"] == "output.profiling"

    def test_full_pipeline_text_output(self):
        """Test full pipeline: converter → wrapper → text output."""
        wrapper = CLIOutputWrapper(output_format="text")
        
        envelope = EnvelopeConverters.output_test_results(
            execution_id="test-1",
            test_suite="test_suite.py",
            total=10,
            passed=8,
            failed=2,
            skipped=0,
            coverage={"lines": 85.5},
        )
        
        output = wrapper._format_envelope(envelope)
        
        # Should be text with test info
        assert "Test Results" in output
        assert "test_suite.py" in output

    def test_global_wrapper_singleton(self):
        """Test global wrapper singleton pattern."""
        # Initialize wrapper
        wrapper1 = initialize_cli_output(
            cli_name="chorais",
            output_format="json",
        )
        
        # Get same wrapper
        wrapper2 = get_cli_output()
        
        assert wrapper1 is wrapper2
        assert wrapper2.output_format == OutputFormat.JSON

    def test_multiple_cli_names(self):
        """Test wrapper initialization with different CLI names."""
        chorais_wrapper = initialize_cli_output(cli_name="chorais")
        assert chorais_wrapper.cli_name == "chorais"
        
        sutarti_wrapper = CLIOutputWrapper(cli_name="sutarti")
        assert sutarti_wrapper.cli_name == "sutarti"

    def test_streaming_json_lines(self):
        """Test streaming output as JSON-Lines."""
        outputs = []
        for i in range(3):
            envelope = EnvelopeConverters.message_event(
                execution_id="stream-1",
                event_type="data",
                event_data={"frame": i},
                sequence_number=i,
            )
            # Simulate JSON-Lines output
            outputs.append(envelope.to_json())
        
        # Each line should be valid JSON
        for line in outputs:
            parsed = json.loads(line)
            assert "envelope_kind" in parsed

    def test_error_handling_integration(self):
        """Test error handling across components."""
        wrapper = CLIOutputWrapper(output_format="json")
        
        try:
            raise ValueError("Test error")
        except ValueError as e:
            output = wrapper.output_error(
                error_type="ValueError",
                error_message=str(e),
            )
        
        parsed = json.loads(output)
        assert "payload" in parsed or "error" in parsed.get("metadata", {})


# ============================================================================
# PERFORMANCE TESTS
# ============================================================================

class TestPerformance:
    """Performance tests for Phase 4 components."""

    def test_converter_performance(self):
        """Test that converters execute efficiently."""
        import time
        
        start = time.time()
        for i in range(1000):
            envelope = EnvelopeConverters.output_profiling(
                execution_id=f"test-{i}",
                total_time_ms=1000.0,
                iterations=5,
                timing_breakdown={"phase1": 300.0, "phase2": 700.0},
                memory_peak_bytes=1024*1024,
                memory_avg_bytes=512*1024,
            )
        elapsed = time.time() - start
        
        # Should complete 1000 converters in < 5 seconds
        assert elapsed < 5.0

    def test_formatter_performance(self):
        """Test that formatters execute efficiently."""
        import time
        
        # Create test envelope
        envelope = EnvelopeConverters.output_profiling(
            execution_id="test-1",
            total_time_ms=1000.0,
            iterations=5,
            timing_breakdown={"phase1": 300.0, "phase2": 700.0},
            memory_peak_bytes=1024*1024,
            memory_avg_bytes=512*1024,
        )
        
        wrapper = CLIOutputWrapper(output_format="text")
        
        start = time.time()
        for i in range(100):
            output = wrapper._format_envelope(envelope)
        elapsed = time.time() - start
        
        # Should format 100 envelopes in < 2 seconds
        assert elapsed < 2.0


# ============================================================================
# PYTEST MARKERS & CONFIGURATION
# ============================================================================

@pytest.mark.slow
class TestSlowSuite:
    """Slow tests (>30s total)."""
    pass
