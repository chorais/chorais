"""Tests for ROL Scheduler."""

import pytest
from cognition.runtime_orchestration.rol_scheduler import (
    StageType, ScheduledStage, PipelineSchedule, PipelineScheduler, ScheduleValidator
)


class TestStageType:
    """Tests for StageType enum."""
    
    def test_stage_types_count(self):
        stages = list(StageType)
        assert len(stages) == 5
    
    def test_stage_values(self):
        assert StageType.ENTRY.value == "entry"
        assert StageType.EXIT.value == "exit"


class TestScheduledStage:
    """Tests for ScheduledStage."""
    
    def test_stage_creation(self):
        stage = ScheduledStage(
            stage_id="stage_001",
            stage_type=StageType.ENTRY,
            stage_name="Pipeline Entry",
            execution_order=0
        )
        assert stage.stage_name == "Pipeline Entry"
        assert stage.execution_order == 0
    
    def test_stage_with_subsystems(self):
        stage = ScheduledStage(
            stage_id="stage_001",
            stage_type=StageType.VERIFICATION,
            stage_name="Verification",
            execution_order=1,
            subsystems=["cic", "crc", "cec"]
        )
        assert len(stage.subsystems) == 3
    
    def test_stage_to_dict(self):
        stage = ScheduledStage(
            stage_id="stage_001",
            stage_type=StageType.ENTRY,
            stage_name="Entry",
            execution_order=0
        )
        stage_dict = stage.to_dict()
        assert stage_dict["stage_type"] == "entry"
        assert stage_dict["execution_order"] == 0


class TestPipelineSchedule:
    """Tests for PipelineSchedule."""
    
    def test_schedule_creation(self):
        schedule = PipelineSchedule()
        assert schedule.schedule_id is not None
        assert len(schedule.stages) == 0
    
    def test_add_stage(self):
        schedule = PipelineSchedule()
        stage = ScheduledStage(
            stage_id="stage_001",
            stage_type=StageType.ENTRY,
            stage_name="Entry",
            execution_order=0
        )
        schedule.add_stage(stage)
        assert len(schedule.stages) == 1
    
    def test_get_stage_by_type(self):
        schedule = PipelineSchedule()
        stage = ScheduledStage(
            stage_id="stage_001",
            stage_type=StageType.ENTRY,
            stage_name="Entry",
            execution_order=0
        )
        schedule.add_stage(stage)
        retrieved = schedule.get_stage_by_type(StageType.ENTRY)
        assert retrieved is not None
        assert retrieved.stage_name == "Entry"
    
    def test_schedule_to_dict(self):
        schedule = PipelineSchedule()
        schedule_dict = schedule.to_dict()
        assert "schedule_id" in schedule_dict
        assert schedule_dict["stage_count"] == 0


class TestPipelineScheduler:
    """Tests for PipelineScheduler."""
    
    def test_scheduler_generate_canonical(self):
        scheduler = PipelineScheduler()
        scheduler.generate_canonical_schedule()
        schedule = scheduler.build()
        assert len(schedule.stages) == 5
    
    def test_canonical_schedule_stages(self):
        scheduler = PipelineScheduler()
        scheduler.generate_canonical_schedule()
        schedule = scheduler.build()
        
        stage_types = {s.stage_type for s in schedule.stages}
        expected = {StageType.ENTRY, StageType.VERIFICATION, StageType.EXECUTION,
                   StageType.VALIDATION, StageType.EXIT}
        assert stage_types == expected
    
    def test_canonical_schedule_ordering(self):
        scheduler = PipelineScheduler()
        scheduler.generate_canonical_schedule()
        schedule = scheduler.build()
        
        orders = [s.execution_order for s in schedule.stages]
        assert sorted(orders) == list(range(5))
    
    def test_canonical_schedule_subsystems(self):
        scheduler = PipelineScheduler()
        scheduler.generate_canonical_schedule()
        schedule = scheduler.build()
        
        all_subsystems = set()
        for stage in schedule.stages:
            all_subsystems.update(stage.subsystems)
        
        expected = {"cic", "crc", "cec", "cmc", "ctc_r", "pec", "qnc", "rdbc",
                   "ceps", "ceg", "pwi", "dst", "fim", "mpdc"}
        assert all_subsystems == expected


class TestScheduleValidator:
    """Tests for ScheduleValidator."""
    
    def test_validate_stage_count_pass(self):
        scheduler = PipelineScheduler()
        schedule = scheduler.generate_canonical_schedule().build()
        passed, error = ScheduleValidator.validate_stage_count(schedule)
        assert passed is True
    
    def test_validate_stage_count_fail(self):
        schedule = PipelineSchedule()
        passed, error = ScheduleValidator.validate_stage_count(schedule)
        assert passed is False
    
    def test_validate_stage_ordering_pass(self):
        scheduler = PipelineScheduler()
        schedule = scheduler.generate_canonical_schedule().build()
        passed, error = ScheduleValidator.validate_stage_ordering(schedule)
        assert passed is True
    
    def test_validate_subsystem_coverage_pass(self):
        scheduler = PipelineScheduler()
        schedule = scheduler.generate_canonical_schedule().build()
        passed, error = ScheduleValidator.validate_subsystem_coverage(schedule)
        assert passed is True
    
    def test_validate_deterministic_model_pass(self):
        scheduler = PipelineScheduler()
        schedule = scheduler.generate_canonical_schedule().build()
        passed, error = ScheduleValidator.validate_deterministic_model(schedule)
        assert passed is True


class TestScheduleIntegration:
    """Integration tests for pipeline schedule."""
    
    def test_full_schedule_generation(self):
        scheduler = PipelineScheduler()
        schedule = scheduler.generate_canonical_schedule().build()
        
        assert len(schedule.stages) == 5
        assert schedule.deterministic is True
        assert schedule.replay_stable is True
    
    def test_schedule_stage_details(self):
        scheduler = PipelineScheduler()
        schedule = scheduler.generate_canonical_schedule().build()
        
        entry_stage = schedule.get_stage_by_type(StageType.ENTRY)
        assert entry_stage is not None
        assert len(entry_stage.subsystems) == 1
        assert entry_stage.subsystems[0] == "cic"
        
        verification_stage = schedule.get_stage_by_type(StageType.VERIFICATION)
        assert verification_stage is not None
        assert len(verification_stage.subsystems) == 5
    
    def test_schedule_timeout_values(self):
        scheduler = PipelineScheduler()
        schedule = scheduler.generate_canonical_schedule().build()
        
        for stage in schedule.stages:
            assert stage.timeout_ms > 0
            assert stage.timeout_ms <= 30000


class TestScheduleValidation:
    """Validation tests for schedule."""
    
    def test_validate_complete_schedule(self):
        scheduler = PipelineScheduler()
        schedule = scheduler.generate_canonical_schedule().build()
        
        passed, error = schedule.validate_schedule()
        assert passed is True
    
    def test_all_validators_pass(self):
        scheduler = PipelineScheduler()
        schedule = scheduler.generate_canonical_schedule().build()
        
        assert ScheduleValidator.validate_stage_count(schedule)[0] is True
        assert ScheduleValidator.validate_stage_ordering(schedule)[0] is True
        assert ScheduleValidator.validate_subsystem_coverage(schedule)[0] is True
        assert ScheduleValidator.validate_deterministic_model(schedule)[0] is True


@pytest.mark.slow
class TestSchedulePerformance:
    """Performance tests for scheduler."""
    
    def test_scheduler_generation_speed(self):
        for _ in range(50):
            scheduler = PipelineScheduler()
            schedule = scheduler.generate_canonical_schedule().build()
            assert len(schedule.stages) == 5
    
    def test_validator_speed(self):
        scheduler = PipelineScheduler()
        schedule = scheduler.generate_canonical_schedule().build()
        
        for _ in range(50):
            ScheduleValidator.validate_stage_count(schedule)


class TestScheduleEdgeCases:
    """Edge case tests for schedule."""
    
    def test_empty_schedule(self):
        schedule = PipelineSchedule()
        passed, error = schedule.validate_schedule()
        assert passed is False
    
    def test_single_stage_schedule(self):
        schedule = PipelineSchedule()
        stage = ScheduledStage(
            stage_id="stage_001",
            stage_type=StageType.ENTRY,
            stage_name="Entry",
            execution_order=0,
            subsystems=["cic"]
        )
        schedule.add_stage(stage)
        passed, error = schedule.validate_schedule()
        assert passed is False
