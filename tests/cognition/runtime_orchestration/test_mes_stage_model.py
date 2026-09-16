"""Test suite for MES stage model."""

import pytest
from cognition.runtime_orchestration.mes_stage_model import (
    StageType, RoutingStrategy, StageMetadata, MESStage, StageValidator, StageBuilder
)


class TestStageType:
    """Test stage type enum."""
    
    def test_stage_type_entry(self):
        assert StageType.ENTRY.value == "entry"
    
    def test_stage_type_pre_verification(self):
        assert StageType.PRE_VERIFICATION.value == "pre_verification"
    
    def test_stage_type_execution(self):
        assert StageType.EXECUTION.value == "execution"
    
    def test_stage_type_post_verification(self):
        assert StageType.POST_VERIFICATION.value == "post_verification"
    
    def test_stage_type_exit(self):
        assert StageType.EXIT.value == "exit"


class TestRoutingStrategy:
    """Test routing strategy enum."""
    
    def test_routing_strategy_deterministic(self):
        assert RoutingStrategy.DETERMINISTIC.value == "deterministic"
    
    def test_routing_strategy_persona_aware(self):
        assert RoutingStrategy.PERSONA_AWARE.value == "persona_aware"
    
    def test_routing_strategy_safety_aware(self):
        assert RoutingStrategy.SAFETY_AWARE.value == "safety_aware"


class TestStageMetadata:
    """Test stage metadata."""
    
    def test_metadata_creation(self):
        metadata = StageMetadata(
            stage_type=StageType.ENTRY,
            execution_order=0,
            subsystem_count=14,
            timeout_ms=5000,
            retry_count=0,
            concurrent=False,
            critical=True
        )
        assert metadata.stage_type == StageType.ENTRY
        assert metadata.execution_order == 0
        assert metadata.timeout_ms == 5000
    
    def test_metadata_to_dict(self):
        metadata = StageMetadata(
            stage_type=StageType.ENTRY,
            execution_order=0,
            subsystem_count=14,
            timeout_ms=5000,
            retry_count=0,
            concurrent=False,
            critical=True
        )
        d = metadata.to_dict()
        assert d["stage_type"] == "entry"
        assert d["execution_order"] == 0
        assert d["timeout_ms"] == 5000


class TestMESStage:
    """Test MES stage."""
    
    def test_stage_creation(self):
        stage = MESStage()
        assert stage.stage_type == StageType.ENTRY
        assert stage.execution_order == 0
    
    def test_stage_update_state(self):
        stage = MESStage()
        stage.update_state("test_key", "test_value")
        assert stage.get_state("test_key") == "test_value"
    
    def test_stage_validate_pass(self):
        stage = MESStage()
        stage.subsystems = ["cic", "crc"]
        passed, error = stage.validate()
        assert passed is True
    
    def test_stage_validate_no_subsystems(self):
        stage = MESStage()
        stage.subsystems = []
        passed, error = stage.validate()
        assert passed is False
    
    def test_stage_validate_invalid_timeout(self):
        stage = MESStage()
        stage.subsystems = ["cic"]
        stage.metadata.timeout_ms = 0
        passed, error = stage.validate()
        assert passed is False
    
    def test_stage_to_dict(self):
        stage = MESStage()
        stage.stage_type = StageType.ENTRY
        stage.subsystems = ["cic", "crc"]
        d = stage.to_dict()
        assert d["stage_type"] == "entry"
        assert d["subsystem_count"] == 2


class TestStageValidator:
    """Test stage validator."""
    
    def test_validate_stage_type_pass(self):
        stage = MESStage()
        stage.stage_type = StageType.ENTRY
        passed, error = StageValidator.validate_stage_type(stage)
        assert passed is True
    
    def test_validate_execution_order_pass(self):
        stage = MESStage()
        stage.execution_order = 2
        passed, error = StageValidator.validate_execution_order(stage)
        assert passed is True
    
    def test_validate_execution_order_fail(self):
        stage = MESStage()
        stage.execution_order = 10
        passed, error = StageValidator.validate_execution_order(stage)
        assert passed is False
    
    def test_validate_subsystem_coverage_pass(self):
        stage = MESStage()
        stage.subsystems = ["cic", "crc"]
        passed, error = StageValidator.validate_subsystem_coverage(stage)
        assert passed is True
    
    def test_validate_subsystem_coverage_fail(self):
        stage = MESStage()
        stage.subsystems = []
        passed, error = StageValidator.validate_subsystem_coverage(stage)
        assert passed is False
    
    def test_validate_stage_completeness_pass(self):
        stages = [
            MESStage(stage_type=StageType.ENTRY, execution_order=0),
            MESStage(stage_type=StageType.PRE_VERIFICATION, execution_order=1),
            MESStage(stage_type=StageType.EXECUTION, execution_order=2),
            MESStage(stage_type=StageType.POST_VERIFICATION, execution_order=3),
            MESStage(stage_type=StageType.EXIT, execution_order=4)
        ]
        passed, error = StageValidator.validate_stage_completeness(stages)
        assert passed is True
    
    def test_validate_stage_completeness_fail_count(self):
        stages = [
            MESStage(stage_type=StageType.ENTRY, execution_order=0),
            MESStage(stage_type=StageType.EXIT, execution_order=4)
        ]
        passed, error = StageValidator.validate_stage_completeness(stages)
        assert passed is False
    
    def test_validate_stage_ordering_pass(self):
        stages = [
            MESStage(stage_type=StageType.ENTRY, execution_order=0),
            MESStage(stage_type=StageType.PRE_VERIFICATION, execution_order=1),
            MESStage(stage_type=StageType.EXECUTION, execution_order=2)
        ]
        passed, error = StageValidator.validate_stage_ordering(stages)
        assert passed is True
    
    def test_validate_stage_ordering_fail(self):
        stages = [
            MESStage(stage_type=StageType.ENTRY, execution_order=5),
            MESStage(stage_type=StageType.EXIT, execution_order=1)
        ]
        passed, error = StageValidator.validate_stage_ordering(stages)
        assert passed is False


class TestStageBuilder:
    """Test stage builder."""
    
    def test_create_entry_stage(self):
        stage = StageBuilder.create_entry_stage(["cic", "crc"])
        assert stage.stage_type == StageType.ENTRY
        assert stage.execution_order == 0
        assert len(stage.subsystems) == 2
    
    def test_create_pre_verification_stage(self):
        stage = StageBuilder.create_pre_verification_stage(["cic", "crc"])
        assert stage.stage_type == StageType.PRE_VERIFICATION
        assert stage.execution_order == 1
        assert stage.metadata.timeout_ms == 10000
    
    def test_create_execution_stage(self):
        stage = StageBuilder.create_execution_stage(["cic", "crc"])
        assert stage.stage_type == StageType.EXECUTION
        assert stage.execution_order == 2
        assert stage.metadata.timeout_ms == 15000
    
    def test_create_post_verification_stage(self):
        stage = StageBuilder.create_post_verification_stage(["cic", "crc"])
        assert stage.stage_type == StageType.POST_VERIFICATION
        assert stage.execution_order == 3
    
    def test_create_exit_stage(self):
        stage = StageBuilder.create_exit_stage(["cic", "crc"])
        assert stage.stage_type == StageType.EXIT
        assert stage.execution_order == 4
        assert stage.metadata.critical is False
    
    def test_builder_stages_concurrent_flags(self):
        entry = StageBuilder.create_entry_stage(["cic"])
        pre_ver = StageBuilder.create_pre_verification_stage(["cic"])
        exec_stage = StageBuilder.create_execution_stage(["cic"])
        
        assert entry.metadata.concurrent is False
        assert pre_ver.metadata.concurrent is True
        assert exec_stage.metadata.concurrent is True
    
    def test_builder_stages_retry_policies(self):
        entry = StageBuilder.create_entry_stage(["cic"])
        pre_ver = StageBuilder.create_pre_verification_stage(["cic"])
        exec_stage = StageBuilder.create_execution_stage(["cic"])
        
        assert entry.metadata.retry_count == 0
        assert pre_ver.metadata.retry_count == 2
        assert exec_stage.metadata.retry_count == 1
    
    def test_builder_stages_routing_strategies(self):
        entry = StageBuilder.create_entry_stage(["cic"])
        pre_ver = StageBuilder.create_pre_verification_stage(["cic"])
        
        assert "deterministic" in entry.metadata.routing_strategies
        assert "persona_aware" in pre_ver.metadata.routing_strategies
    
    def test_all_stages_have_subsystems(self):
        stages = [
            StageBuilder.create_entry_stage(["cic"]),
            StageBuilder.create_pre_verification_stage(["cic"]),
            StageBuilder.create_execution_stage(["cic"]),
            StageBuilder.create_post_verification_stage(["cic"]),
            StageBuilder.create_exit_stage(["cic"])
        ]
        
        for stage in stages:
            passed, error = stage.validate()
            assert passed is True
    
    def test_stage_metadata_timeout_values(self):
        stages = [
            StageBuilder.create_entry_stage(["cic"]),
            StageBuilder.create_pre_verification_stage(["cic"]),
            StageBuilder.create_execution_stage(["cic"]),
            StageBuilder.create_post_verification_stage(["cic"]),
            StageBuilder.create_exit_stage(["cic"])
        ]
        
        expected_timeouts = [5000, 10000, 15000, 10000, 5000]
        for stage, timeout in zip(stages, expected_timeouts):
            assert stage.metadata.timeout_ms == timeout
    
    def test_stage_builder_critical_flags(self):
        entry = StageBuilder.create_entry_stage(["cic"])
        exit_stage = StageBuilder.create_exit_stage(["cic"])
        
        assert entry.metadata.critical is True
        assert exit_stage.metadata.critical is False
    
    def test_stage_metadata_critical_flag_all_stages(self):
        critical_stages = [
            StageBuilder.create_entry_stage(["cic"]),
            StageBuilder.create_pre_verification_stage(["cic"]),
            StageBuilder.create_execution_stage(["cic"]),
            StageBuilder.create_post_verification_stage(["cic"])
        ]
        
        for stage in critical_stages:
            assert stage.metadata.critical is True
    
    def test_stage_state_persistence(self):
        stage = MESStage()
        stage.update_state("key1", "value1")
        stage.update_state("key2", 42)
        
        assert stage.get_state("key1") == "value1"
        assert stage.get_state("key2") == 42
    
    def test_stage_get_nonexistent_state_returns_none(self):
        stage = MESStage()
        assert stage.get_state("nonexistent") is None
    
    def test_stage_builder_multiple_instances_independent(self):
        stage1 = StageBuilder.create_entry_stage(["cic"])
        stage2 = StageBuilder.create_entry_stage(["cic"])
        
        # Should have different instances but same configuration
        assert stage1 is not stage2
        assert stage1.metadata.execution_order == stage2.metadata.execution_order
        assert stage1.metadata.timeout_ms == stage2.metadata.timeout_ms
