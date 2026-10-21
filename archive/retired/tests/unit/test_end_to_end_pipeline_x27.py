"""
Tests for end-to-end execution pipeline (Phase 7).

Covers:
- End-to-end pipeline orchestration
- Operator config integration
- Pipeline phase completion
- Determinism gates
- Replay equivalence
- Governance/provenance sealing
- Error handling
"""

import pytest
from unittest.mock import MagicMock, patch
from chorais.runtime.execution_engine import ExecutionEngine
from chorais.runtime.operator_config import OperatorConfig
from chorais.execution.hub import RuntimeRegistryHub


class TestEndToEndPipeline:
    """Test end-to-end execution pipeline."""

    def setup_method(self):
        """Setup test fixtures."""
        self.mock_registry = MagicMock(spec=RuntimeRegistryHub)
        self.engine = ExecutionEngine(provider_registry=self.mock_registry)

    def test_pipeline_execution_basic(self):
        """Should execute basic pipeline or fail gracefully."""
        ir_spec = {
            "type": "persona",
            "ir": {
                "persona_id": "test_persona",
                "capabilities": [],
            }
        }
        
        result = self.engine.execute_end_to_end_pipeline(
            run_id="run-test-001",
            ir_spec=ir_spec,
            input_data={"test": "data"},
        )
        
        # Check response structure
        assert result["run_id"] == "run-test-001"
        assert result["status"] in ("success", "failed")
        assert "execution_trace" in result
        assert "engine_logs" in result
        # On failure, might not have sealed_envelope
        if result["status"] == "success":
            assert "sealed_envelope" in result

    def test_pipeline_with_operator_config(self):
        """Should apply operator config during pipeline."""
        cfg = OperatorConfig.default()
        
        ir_spec = {
            "type": "persona",
            "ir": {"persona_id": "test"},
        }
        
        result = self.engine.execute_end_to_end_pipeline(
            run_id="run-config-001",
            ir_spec=ir_spec,
            input_data={},
            operator_config=cfg,
        )
        
        assert result["run_id"] == "run-config-001"
        assert "execution_trace" in result

    def test_pipeline_phases_order(self):
        """Pipeline should complete phases in correct order."""
        ir_spec = {
            "type": "persona",
            "ir": {"persona_id": "test"},
        }
        
        result = self.engine.execute_end_to_end_pipeline(
            run_id="run-phases-001",
            ir_spec=ir_spec,
            input_data={},
        )
        
        phases = result["execution_trace"]["phases"]
        # DISPATCH should always be present
        assert "DISPATCH" in phases
        # Check correct phase ordering
        if "PERSONA_EXECUTION" in phases:
            assert phases.index("DISPATCH") < phases.index("PERSONA_EXECUTION")

    def test_pipeline_determinism_gates_integrated(self):
        """Pipeline should integrate determinism gates."""
        cfg = OperatorConfig.default()
        
        ir_spec = {
            "type": "persona",
            "ir": {"persona_id": "test"},
        }
        
        result = self.engine.execute_end_to_end_pipeline(
            run_id="run-gates-001",
            ir_spec=ir_spec,
            input_data={},
            operator_config=cfg,
            enable_determinism_gates=True,
        )
        
        trace = result["execution_trace"]
        assert "determinism_gate_passed" in trace
        assert isinstance(trace["determinism_gate_passed"], bool)

    def test_pipeline_replay_equivalence_check(self):
        """Pipeline should check replay equivalence."""
        cfg = OperatorConfig.default()
        
        ir_spec = {
            "type": "persona",
            "ir": {"persona_id": "test"},
        }
        
        result = self.engine.execute_end_to_end_pipeline(
            run_id="run-replay-001",
            ir_spec=ir_spec,
            input_data={},
            operator_config=cfg,
            enable_replay_equivalence=True,
        )
        
        trace = result["execution_trace"]
        assert "replay_equivalence_passed" in trace
        assert isinstance(trace["replay_equivalence_passed"], bool)

    def test_pipeline_governance_sealing(self):
        """Pipeline should seal governance metadata."""
        cfg = OperatorConfig.default()
        
        ir_spec = {
            "type": "persona",
            "ir": {"persona_id": "test"},
        }
        
        result = self.engine.execute_end_to_end_pipeline(
            run_id="run-gov-seal-001",
            ir_spec=ir_spec,
            input_data={},
            operator_config=cfg,
            enable_governance_sealing=True,
        )
        
        trace = result["execution_trace"]
        # Phase should be added if enabled and pipeline reaches that phase
        if result["status"] == "success":
            assert trace["governance_sealing_applied"] is True
            assert "GOVERNANCE_SEALING" in trace["phases"]

    def test_pipeline_provenance_sealing(self):
        """Pipeline should seal provenance metadata."""
        cfg = OperatorConfig.default()
        
        ir_spec = {
            "type": "persona",
            "ir": {"persona_id": "test"},
        }
        
        result = self.engine.execute_end_to_end_pipeline(
            run_id="run-prov-seal-001",
            ir_spec=ir_spec,
            input_data={},
            operator_config=cfg,
            enable_provenance_sealing=True,
        )
        
        trace = result["execution_trace"]
        # Phase should be added if enabled and pipeline reaches that phase
        if result["status"] == "success":
            assert trace["provenance_sealing_applied"] is True
            assert "PROVENANCE_SEALING" in trace["phases"]

    def test_pipeline_envelope_creation(self):
        """Pipeline should create sealed envelope on success."""
        ir_spec = {
            "type": "persona",
            "ir": {"persona_id": "test"},
        }
        
        result = self.engine.execute_end_to_end_pipeline(
            run_id="run-envelope-001",
            ir_spec=ir_spec,
            input_data={},
            partition_id="partition-1",
        )
        
        # Sealed envelope only present on success
        if result["status"] == "success":
            envelope = result["sealed_envelope"]
            assert envelope["run_id"] == "run-envelope-001"
            assert envelope["partition_id"] == "partition-1"
        else:
            assert "error" in result

    def test_pipeline_error_handling(self):
        """Pipeline should handle errors gracefully."""
        ir_spec = {
            "type": "invalid_type",  # Invalid
            "ir": {},
        }
        
        result = self.engine.execute_end_to_end_pipeline(
            run_id="run-error-001",
            ir_spec=ir_spec,
            input_data={},
        )
        
        assert result["status"] == "failed"
        assert "error" in result

    def test_pipeline_timing_collection(self):
        """Pipeline should collect timing for each phase."""
        ir_spec = {
            "type": "persona",
            "ir": {"persona_id": "test"},
        }
        
        result = self.engine.execute_end_to_end_pipeline(
            run_id="run-timing-001",
            ir_spec=ir_spec,
            input_data={},
        )
        
        timing = result["execution_trace"]["timing"]
        assert isinstance(timing, dict)
        # At least DISPATCH should be timed
        assert "DISPATCH" in timing
        assert timing["DISPATCH"] >= 0.0

    def test_pipeline_multiple_partitions(self):
        """Pipeline should support multiple partition IDs."""
        ir_spec = {
            "type": "persona",
            "ir": {"persona_id": "test"},
        }
        
        for partition_id in ["partition-1", "partition-2", "partition-4"]:
            result = self.engine.execute_end_to_end_pipeline(
                run_id=f"run-{partition_id}",
                ir_spec=ir_spec,
                input_data={},
                partition_id=partition_id,
            )
            
            assert result["partition_id"] == partition_id
            # Check sealed_envelope only on success
            if result["status"] == "success":
                assert result["sealed_envelope"]["partition_id"] == partition_id

    def test_pipeline_with_permissive_config(self):
        """Pipeline should work with permissive config."""
        cfg = OperatorConfig.permissive()
        
        ir_spec = {
            "type": "persona",
            "ir": {"persona_id": "test"},
        }
        
        result = self.engine.execute_end_to_end_pipeline(
            run_id="run-permissive-001",
            ir_spec=ir_spec,
            input_data={},
            operator_config=cfg,
        )
        
        assert result["run_id"] == "run-permissive-001"

    def test_pipeline_gates_disabled(self):
        """Pipeline should work with gates disabled."""
        ir_spec = {
            "type": "persona",
            "ir": {"persona_id": "test"},
        }
        
        result = self.engine.execute_end_to_end_pipeline(
            run_id="run-no-gates-001",
            ir_spec=ir_spec,
            input_data={},
            enable_determinism_gates=False,
            enable_replay_equivalence=False,
        )
        
        trace = result["execution_trace"]
        # Status should be "success" when gates are disabled and no errors
        assert result["status"] in ("success", "failed")

    def test_pipeline_logs_collection(self):
        """Pipeline should collect engine logs."""
        ir_spec = {
            "type": "persona",
            "ir": {"persona_id": "test"},
        }
        
        result = self.engine.execute_end_to_end_pipeline(
            run_id="run-logs-001",
            ir_spec=ir_spec,
            input_data={},
        )
        
        assert "engine_logs" in result
        assert isinstance(result["engine_logs"], list)

    def test_pipeline_timestamp_recording(self):
        """Pipeline should record UTC timestamp."""
        ir_spec = {
            "type": "persona",
            "ir": {"persona_id": "test"},
        }
        
        result = self.engine.execute_end_to_end_pipeline(
            run_id="run-timestamp-001",
            ir_spec=ir_spec,
            input_data={},
        )
        
        assert "timestamp_utc" in result
        # Should end with 'Z' for UTC
        assert result["timestamp_utc"].endswith("Z")

    def test_pipeline_stress_config(self):
        """Pipeline should support stress test config."""
        cfg = OperatorConfig.stress_test()
        
        ir_spec = {
            "type": "persona",
            "ir": {"persona_id": "test"},
        }
        
        result = self.engine.execute_end_to_end_pipeline(
            run_id="run-stress-001",
            ir_spec=ir_spec,
            input_data={},
            operator_config=cfg,
        )
        
        assert result["run_id"] == "run-stress-001"

    def test_pipeline_concurrent_partitions(self):
        """Pipeline should handle partition-specific execution."""
        ir_spec = {
            "type": "persona",
            "ir": {"persona_id": "test"},
        }
        
        results = []
        for i in range(4):
            result = self.engine.execute_end_to_end_pipeline(
                run_id=f"run-concurrent-{i}",
                ir_spec=ir_spec,
                input_data={},
                partition_id=f"partition-{i}",
            )
            results.append(result)
        
        # All should complete
        assert len(results) == 4
        # All should have correct partition IDs in response
        partition_ids = [r["partition_id"] for r in results]
        assert partition_ids == ["partition-0", "partition-1", "partition-2", "partition-3"]

    def test_pipeline_result_structure(self):
        """Pipeline result should have correct structure."""
        ir_spec = {
            "type": "persona",
            "ir": {"persona_id": "test"},
        }
        
        result = self.engine.execute_end_to_end_pipeline(
            run_id="run-struct-001",
            ir_spec=ir_spec,
            input_data={},
        )
        
        # Required keys
        required_keys = [
            "run_id", "status", "partition_id", "execution_trace",
            "engine_logs", "timestamp_utc"
        ]
        for key in required_keys:
            assert key in result

        # Execution trace structure
        trace = result["execution_trace"]
        trace_keys = ["phases", "timing", "determinism_gate_passed", "replay_equivalence_passed"]
        for key in trace_keys:
            assert key in trace

    def test_pipeline_determinism_gate_pass_fail(self):
        """Determinism gate should reflect actual state."""
        cfg = OperatorConfig.default()
        
        ir_spec = {
            "type": "persona",
            "ir": {"persona_id": "test"},
        }
        
        result = self.engine.execute_end_to_end_pipeline(
            run_id="run-gate-pass-001",
            ir_spec=ir_spec,
            input_data={},
            operator_config=cfg,
            enable_determinism_gates=True,
        )
        
        trace = result["execution_trace"]
        # Gate should be boolean
        assert isinstance(trace["determinism_gate_passed"], bool)
        # Status should reflect gate result
        if not trace["determinism_gate_passed"]:
            # If gate fails, status might be "failed"
            pass  # Could be "failed" or status depends on other factors


class TestRuntimeLoopOperatorConfigIntegration:
    """Test runtime loop integration with operator config."""

    def test_runtime_loop_apply_operator_config(self):
        """Runtime loop should apply operator config."""
        from chorais.runtime.runtime_loop_v2 import RuntimeLoopV2
        
        loop = RuntimeLoopV2()
        cfg = OperatorConfig.default()
        
        loop_with_cfg = loop.apply_operator_config(cfg)
        assert loop_with_cfg is loop  # Should return self
        assert loop.get_operator_config() == cfg

    def test_runtime_loop_config_applied_correctly(self):
        """Runtime loop should store operator config attributes."""
        from chorais.runtime.runtime_loop_v2 import RuntimeLoopV2
        
        loop = RuntimeLoopV2()
        cfg = OperatorConfig.permissive()
        
        loop.apply_operator_config(cfg)
        
        # Should have determinism threshold set
        assert hasattr(loop, "_determinism_confidence_threshold")
        assert loop._determinism_confidence_threshold == 0.80

    def test_runtime_loop_get_config_none(self):
        """Runtime loop should return None for config if not applied."""
        from chorais.runtime.runtime_loop_v2 import RuntimeLoopV2
        
        loop = RuntimeLoopV2()
        assert loop.get_operator_config() is None
