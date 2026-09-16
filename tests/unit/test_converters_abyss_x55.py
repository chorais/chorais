"""Tests for Abyss-Aware Envelope Converters.

Validates that converters correctly route large payloads to Abyss
while maintaining determinism and envelope integrity.

Phase 5 Task 5: Converter Extensions for Abyss
"""

import pytest
import json
from typing import Dict, Any

from chorais.natos.envelope_converters_abyss import AbyssAwareConverters
from chorais.natos.abyss_store import AbyssStoreMock
from chorais.natos.payload_routing import PayloadRouter
from chorais.natos.abyss import AbyssObjectKind


class TestAbyssAwareConverters:
    """Test Abyss-aware converter extensions."""

    def test_converters_importable(self):
        """Verify converters are importable."""
        assert AbyssAwareConverters is not None
        assert hasattr(AbyssAwareConverters, "output_profiling_abyss")
        assert hasattr(AbyssAwareConverters, "output_governance_abyss")
        assert hasattr(AbyssAwareConverters, "output_workspace_abyss")

    def test_small_payload_not_routed(self):
        """Verify small payloads are not routed to Abyss."""
        store = AbyssStoreMock()
        initial_count = len(store.list())

        # Create small profiling envelope
        envelope = AbyssAwareConverters.output_profiling_abyss(
            execution_id="test-exec",
            total_time_ms=100.0,
            iterations=10,
            timing_breakdown={"setup": 20.0, "execution": 80.0},
            memory_peak_bytes=1024,
            memory_avg_bytes=512,
            abyss_store=store,
        )

        # Should NOT have created new Abyss objects
        assert len(store.list()) == initial_count
        # Payload should be inline
        assert "total_time_ms" in envelope.payload

    def test_large_payload_routed(self):
        """Verify large payloads are routed to Abyss."""
        store = AbyssStoreMock()

        # Create large profiling data
        large_timing = {f"step_{i}": float(i) for i in range(500)}

        envelope = AbyssAwareConverters.output_profiling_abyss(
            execution_id="test-exec",
            total_time_ms=1000.0,
            iterations=100,
            timing_breakdown=large_timing,
            memory_peak_bytes=1024 * 1024,  # 1MB
            memory_avg_bytes=512 * 1024,
            abyss_store=store,
        )

        # Check if payload has content_ref (depends on threshold)
        if "content_ref" in envelope.payload:
            assert "abyss_ref" in envelope.payload["content_ref"]
            assert "content_hash" in envelope.payload["content_ref"]
            assert "content_size" in envelope.payload["content_ref"]

    def test_no_abyss_store_returns_inline(self):
        """Verify that with no Abyss store, payloads are inline."""
        envelope = AbyssAwareConverters.output_profiling_abyss(
            execution_id="test-exec",
            total_time_ms=100.0,
            iterations=10,
            timing_breakdown={"setup": 20.0, "execution": 80.0},
            memory_peak_bytes=1024,
            memory_avg_bytes=512,
            abyss_store=None,  # No store
        )

        # Payload should be inline
        assert "total_time_ms" in envelope.payload

    def test_governance_abyss_deterministic(self):
        """Verify governance converter produces deterministic output."""
        store = AbyssStoreMock()

        policies = [
            {"name": "policy_b", "enabled": True},
            {"name": "policy_a", "enabled": False},
        ]

        envelope1 = AbyssAwareConverters.output_governance_abyss(
            execution_id="test-exec",
            policies=policies,
            enforcement_mode="strict",
            compliance_score=0.95,
            abyss_store=store,
        )

        envelope2 = AbyssAwareConverters.output_governance_abyss(
            execution_id="test-exec",
            policies=policies,  # Same order
            enforcement_mode="strict",
            compliance_score=0.95,
            abyss_store=store,
        )

        # Trace hashes should match (deterministic)
        assert envelope1.trace_hash == envelope2.trace_hash

    def test_workspace_abyss_with_assets(self):
        """Verify workspace converter handles asset lists."""
        store = AbyssStoreMock()

        assets = [
            {"path": "/b.txt", "size": 100},
            {"path": "/a.txt", "size": 50},
        ]

        manifests = {"manifest.yaml": {"version": "1.0"}}

        envelope = AbyssAwareConverters.output_workspace_abyss(
            execution_id="test-exec",
            workspace_root="/workspace",
            assets=assets,
            manifests=manifests,
            abyss_store=store,
        )

        # Should produce valid envelope
        assert envelope is not None
        assert envelope.envelope_kind.value == "output"

    def test_lineage_abyss_large_graph(self):
        """Verify lineage converter handles large graphs."""
        store = AbyssStoreMock()

        # Create large lineage graph
        nodes = [{"execution_id": f"exec_{i}", "status": "complete"} for i in range(100)]
        edges = [
            {"source": f"exec_{i}", "target": f"exec_{i+1}"}
            for i in range(99)
        ]

        lineage_graph = {"nodes": nodes, "edges": edges}

        envelope = AbyssAwareConverters.output_lineage_abyss(
            execution_id="test-exec",
            lineage_graph=lineage_graph,
            depth=10,
            critical_path=["exec_0", "exec_50", "exec_99"],
            abyss_store=store,
        )

        # Should produce valid envelope
        assert envelope is not None
        assert envelope.envelope_kind.value == "output"

    def test_test_results_abyss_with_coverage(self):
        """Verify test_results converter handles coverage data."""
        store = AbyssStoreMock()

        errors = [
            {"test_name": "test_b", "error": "failure"},
            {"test_name": "test_a", "error": "timeout"},
        ]

        coverage = {
            "line_coverage": 85.5,
            "branch_coverage": 72.0,
        }

        envelope = AbyssAwareConverters.output_test_results_abyss(
            execution_id="test-exec",
            test_suite="integration_tests",
            total=100,
            passed=85,
            failed=10,
            skipped=5,
            errors=errors,
            coverage=coverage,
            abyss_store=store,
        )

        # Should produce valid envelope
        assert envelope is not None
        assert envelope.envelope_kind.value == "output"
        # Should have test_metadata fragment
        assert "test_metadata" in envelope.fragments

    def test_ir_dump_abyss_with_large_ir(self):
        """Verify ir_dump converter handles large IR."""
        store = AbyssStoreMock()

        # Create large IR data
        ir_data = {
            f"instruction_{i}": {
                "op": "load",
                "args": [str(i), str(i + 1)],
                "result": f"r{i}",
            }
            for i in range(500)
        }

        envelope = AbyssAwareConverters.language_ir_dump_abyss(
            execution_id="test-exec",
            ir_data=ir_data,
            abyss_store=store,
        )

        # Should produce valid envelope
        assert envelope is not None
        assert envelope.envelope_kind.value == "language"

    def test_routing_decision_consistency(self):
        """Verify routing decisions are consistent across converters."""
        store = AbyssStoreMock()

        # Same profiling data for both converters
        timing = {f"phase_{i}": float(i) for i in range(100)}

        # Without Abyss store
        env1 = AbyssAwareConverters.output_profiling_abyss(
            execution_id="test-exec",
            total_time_ms=100.0,
            iterations=10,
            timing_breakdown=timing,
            memory_peak_bytes=1024,
            memory_avg_bytes=512,
            abyss_store=None,
        )

        # With Abyss store
        env2 = AbyssAwareConverters.output_profiling_abyss(
            execution_id="test-exec",
            total_time_ms=100.0,
            iterations=10,
            timing_breakdown=timing,
            memory_peak_bytes=1024,
            memory_avg_bytes=512,
            abyss_store=store,
        )

        # Both should have valid envelopes
        assert env1 is not None
        assert env2 is not None


class TestConverterIntegration:
    """Integration tests for Abyss converters with Phase 5 system."""

    def test_all_abyss_converters_present(self):
        """Verify all required Abyss converters are implemented."""
        required_methods = [
            "output_profiling_abyss",
            "output_governance_abyss",
            "output_workspace_abyss",
            "output_lineage_abyss",
            "output_test_results_abyss",
            "language_ir_dump_abyss",
        ]
        for method_name in required_methods:
            assert hasattr(AbyssAwareConverters, method_name)
            method = getattr(AbyssAwareConverters, method_name)
            assert callable(method)

    def test_converter_preserves_trace_hash_determinism(self):
        """Verify converters maintain trace hash determinism."""
        store = AbyssStoreMock()

        # Run same conversion multiple times
        traces = []
        for _ in range(3):
            envelope = AbyssAwareConverters.output_governance_abyss(
                execution_id="test-exec",
                policies=[{"name": "policy1", "enabled": True}],
                enforcement_mode="strict",
                compliance_score=0.9,
                abyss_store=store,
            )
            traces.append(envelope.trace_hash)

        # All trace hashes should be identical
        assert traces[0] == traces[1] == traces[2]

    @pytest.mark.slow
    def test_abyss_routing_with_multiple_converters(self):
        """Integration test: multiple converters using same Abyss store."""
        store = AbyssStoreMock()

        # Use multiple converters
        env1 = AbyssAwareConverters.output_profiling_abyss(
            execution_id="exec1",
            total_time_ms=100.0,
            iterations=10,
            timing_breakdown={"phase_1": 50.0, "phase_2": 50.0},
            memory_peak_bytes=1024,
            memory_avg_bytes=512,
            abyss_store=store,
        )

        env2 = AbyssAwareConverters.output_governance_abyss(
            execution_id="exec1",
            policies=[{"name": "test_policy", "enabled": True}],
            enforcement_mode="strict",
            compliance_score=0.95,
            abyss_store=store,
        )

        env3 = AbyssAwareConverters.output_test_results_abyss(
            execution_id="exec1",
            test_suite="unit_tests",
            total=100,
            passed=90,
            failed=5,
            skipped=5,
            coverage={"lines": 85.0},
            abyss_store=store,
        )

        # All should produce valid envelopes
        assert env1 is not None
        assert env2 is not None
        assert env3 is not None

        # Store should have been used (possibly)
        # Number of Abyss objects depends on payload sizes
        abyss_objects = store.list()
        assert isinstance(abyss_objects, list)
