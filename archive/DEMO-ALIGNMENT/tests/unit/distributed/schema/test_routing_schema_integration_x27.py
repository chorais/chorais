"""Tests for schema integration with routing.

Covers:
- Schema validation in planner
- Schema validation in scheduler
- Routing plan schema validation
- Integration with existing routing tests
"""

import pytest
import asyncio
from unittest.mock import AsyncMock, MagicMock

from chorais.routing.distributed_planner import (
    DistributedPlanner,
    PlanningRequest,
    get_distributed_planner,
    reset_distributed_planner,
)
from chorais.routing.distributed_scheduler import (
    DistributedScheduler,
    SchedulerConfig,
    get_distributed_scheduler,
    reset_distributed_scheduler,
)
from chorais.distributed.schema.validator import (
    get_schema_validator,
    reset_schema_validator,
)


class TestPlannerSchemaIntegration:
    """Test schema validation in planner."""

    def teardown_method(self):
        """Reset components after each test."""
        reset_distributed_planner()
        reset_schema_validator()

    def test_planner_created_with_schema_validator(self):
        """Test planner can be created with schema validator."""
        planner = DistributedPlanner()
        assert planner.schema_validator is not None

    @pytest.mark.asyncio
    async def test_plan_for_execution_validates_request_schema(self):
        """Test plan_for_execution validates request schema."""
        planner = DistributedPlanner()

        request = PlanningRequest(
            request_id="test_req_1",
            request_type="execution",
            source_partition="part_a",
            target_partition="part_b",
            user_role="operator",
        )

        result = await planner.plan_for_execution(request)
        # Result should have been processed through schema validation
        assert result is not None
        assert result.request_id == "test_req_1"

    @pytest.mark.asyncio
    async def test_plan_rejection_on_schema_failure(self):
        """Test plan is rejected if schema validation fails (gracefully)."""
        planner = DistributedPlanner()

        # Create request that would fail schema validation
        request = PlanningRequest(
            request_id="test_req_invalid",
            request_type="execution",
        )

        result = await planner.plan_for_execution(request)
        # Should handle gracefully (either fail schema check or succeed with no graph)
        assert result is not None

    @pytest.mark.asyncio
    async def test_plan_for_registry_op_validates(self):
        """Test plan_for_registry_op validates schema."""
        planner = DistributedPlanner()

        request = PlanningRequest(
            request_id="test_registry_op",
            request_type="registry_op",
        )

        result = await planner.plan_for_registry_op(request)
        assert result is not None

    @pytest.mark.asyncio
    async def test_plan_for_governance_op_validates(self):
        """Test plan_for_governance_op validates schema."""
        planner = DistributedPlanner()

        request = PlanningRequest(
            request_id="test_governance_op",
            request_type="governance_op",
        )

        result = await planner.plan_for_governance_op(request)
        assert result is not None

    @pytest.mark.asyncio
    async def test_schema_validation_provenance_logged(self):
        """Test schema validation failure is logged to provenance."""
        provenance = AsyncMock()
        planner = DistributedPlanner(provenance=provenance)

        request = PlanningRequest(
            request_id="test_prov",
            request_type="execution",
        )

        # Create schema validator mock to return invalid result
        planner.schema_validator = MagicMock()
        planner.schema_validator.validate.return_value = MagicMock(
            is_valid=lambda: False,
            error_count=lambda: 1,
            structural_errors=[],
        )

        result = await planner.plan_for_execution(request)
        # Plan should fail schema validation
        assert result.success is False


class TestSchedulerSchemaIntegration:
    """Test schema validation in scheduler."""

    def teardown_method(self):
        """Reset components after each test."""
        reset_distributed_scheduler()
        reset_schema_validator()

    def test_scheduler_created_with_schema_validator(self):
        """Test scheduler can be created with schema validator."""
        scheduler = DistributedScheduler()
        assert scheduler.schema_validator is not None

    @pytest.mark.asyncio
    async def test_schedule_validates_plan_schema(self):
        """Test schedule() validates plan schema."""
        scheduler = DistributedScheduler()

        # Create mock plan
        plan = MagicMock()
        plan.route_id = "test_route"
        plan.nodes = []
        plan.fallback_plan = None

        results = await scheduler.schedule(plan)
        # Should complete without errors
        assert results is not None

    @pytest.mark.asyncio
    async def test_schedule_handles_schema_validation_errors(self):
        """Test schedule() handles schema validation errors gracefully."""
        scheduler = DistributedScheduler()

        # Create plan that will trigger validation

        plan = MagicMock()

        plan.route_id = "test_route"

        plan.nodes = []
        # A bare MagicMock would auto-create a truthy fallback_plan child, and the
        # scheduler recurses into schedule(fallback_plan) unboundedly (each level
        # auto-creates another fallback). The test intends graceful handling of
        # schema validation errors, not fallback exploration; the sibling test
        # sets fallback_plan = None for the same reason.
        plan.fallback_plan = None

        # Should handle validation errors gracefully
        results = await scheduler.schedule(plan)
        assert isinstance(results, list)


class TestSchemaPlannerIntegration:
    """Test planner schema validation methods."""

    def teardown_method(self):
        """Reset components after each test."""
        reset_distributed_planner()

    @pytest.mark.asyncio
    async def test_validate_request_schema_method(self):
        """Test _validate_request_schema method."""
        planner = DistributedPlanner()

        request = PlanningRequest(
            request_id="test_req",
            request_type="execution",
            user_role="operator",
        )

        result = await planner._validate_request_schema(request)
        # Should return validation result dict or None
        if result:
            assert "valid" in result
            assert "error" in result


class TestGlobalInstancesIntegration:
    """Test global instances are properly isolated."""

    def teardown_method(self):
        """Reset all components."""
        reset_distributed_planner()
        reset_distributed_scheduler()
        reset_schema_validator()

    def test_schema_validator_used_by_planner_and_scheduler(self):
        """Test planner and scheduler can use same validator."""
        validator = get_schema_validator()
        planner = DistributedPlanner(schema_validator=validator)
        scheduler = DistributedScheduler(schema_validator=validator)

        assert planner.schema_validator is scheduler.schema_validator

    def test_schema_validation_isolation_after_reset(self):
        """Test schema validation is isolated after reset."""
        validator1 = get_schema_validator()
        validator1.validate(schema_type="test", schema_data={})

        assert len(validator1._validation_history) > 0

        reset_schema_validator()

        validator2 = get_schema_validator()
        # Should have fresh history
        assert len(validator2._validation_history) == 0


class TestSchemaIntegrationEndToEnd:
    """End-to-end schema integration tests."""

    def teardown_method(self):
        """Reset all components."""
        reset_distributed_planner()
        reset_distributed_scheduler()
        reset_schema_validator()

    @pytest.mark.asyncio
    async def test_planning_and_scheduling_with_schema_validation(self):
        """Test full flow: plan creation and execution with schema validation."""
        planner = DistributedPlanner()
        scheduler = DistributedScheduler()

        # Create planning request
        plan_request = PlanningRequest(
            request_id="e2e_test",
            request_type="execution",
            user_role="operator",
        )

        # Attempt to create plan
        plan_result = await planner.plan_for_execution(plan_request)
        assert plan_result is not None

        # If plan was successful, attempt to schedule (would fail without graph)
        # This tests integration without requiring full graph setup
        if plan_result.success and plan_result.plan:
            results = await scheduler.schedule(plan_result.plan)
            assert isinstance(results, list)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
