"""
Unit tests for user_runtime story_mode module.
"""

import pytest
from chorais.runtime.user_runtime.story_mode import (
    ExecutionStep,
    StoryModeGenerator,
)


class TestExecutionStep:
    """Tests for ExecutionStep."""
    
    def test_execution_step_creation(self):
        """Test creating execution step."""
        step = ExecutionStep(
            step_number=1,
            phase="load",
            description="Load chord file",
            status="success",
            duration_ms=10.5,
        )
        
        assert step.step_number == 1
        assert step.phase == "load"
        assert step.status == "success"
    
    def test_execution_step_to_dict(self):
        """Test converting to dict."""
        step = ExecutionStep(
            step_number=2,
            phase="validate",
            description="Validate chord",
            status="failure",
            error_message="Validation failed",
        )
        
        data = step.to_dict()
        
        assert data["step"] == 2
        assert data["phase"] == "validate"
        assert data["status"] == "failure"
        assert data["error"] == "Validation failed"


class TestStoryModeGenerator:
    """Tests for StoryModeGenerator."""
    
    def test_generator_creation(self):
        """Test creating story generator."""
        generator = StoryModeGenerator()
        assert len(generator.steps) == 0
    
    def test_add_load_step(self):
        """Test adding load step."""
        generator = StoryModeGenerator()
        generator.add_load_step(
            duration_ms=10.0,
            details={"filename": "test.chord"},
        )
        
        assert len(generator.steps) == 1
        assert generator.steps[0].phase == "load"
        assert generator.steps[0].duration_ms == 10.0
    
    def test_add_parse_step(self):
        """Test adding parse step."""
        generator = StoryModeGenerator()
        generator.add_parse_step(
            duration_ms=5.0,
            details={"nodes": 5},
        )
        
        assert len(generator.steps) == 1
        assert generator.steps[0].phase == "parse"
    
    def test_add_validate_step(self):
        """Test adding validate step."""
        generator = StoryModeGenerator()
        generator.add_validate_step(
            duration_ms=15.0,
            is_valid=True,
            details={"checks_passed": 10},
        )
        
        assert len(generator.steps) == 1
        assert generator.steps[0].phase == "validate"
        assert generator.steps[0].status == "success"
    
    def test_add_validate_step_failure(self):
        """Test adding failed validate step."""
        generator = StoryModeGenerator()
        generator.add_validate_step(
            duration_ms=5.0,
            is_valid=False,
            details={"errors": ["Error 1"]},
        )
        
        assert generator.steps[0].status == "failure"
    
    def test_add_route_step(self):
        """Test adding route step."""
        generator = StoryModeGenerator()
        generator.add_route_step(
            duration_ms=20.0,
            route_id="route-1",
            route_score=0.95,
        )
        
        assert len(generator.steps) == 1
        assert generator.steps[0].phase == "route"
        assert generator.steps[0].details["route_id"] == "route-1"
    
    def test_add_execute_step(self):
        """Test adding execute step."""
        generator = StoryModeGenerator()
        generator.add_execute_step(
            duration_ms=100.0,
            result={"output": "Success"},
        )
        
        assert len(generator.steps) == 1
        assert generator.steps[0].phase == "execute"
    
    def test_add_error_step(self):
        """Test adding error step."""
        generator = StoryModeGenerator()
        generator.add_error_step(
            phase="validate",
            error_message="Validation failed",
            duration_ms=5.0,
        )
        
        assert len(generator.steps) == 1
        assert generator.steps[0].status == "failure"
        assert generator.steps[0].error_message == "Validation failed"
    
    def test_get_story(self):
        """Test getting complete story."""
        generator = StoryModeGenerator()
        generator.add_load_step(10.0, {})
        generator.add_parse_step(5.0, {})
        
        story = generator.get_story()
        
        assert len(story) == 2
        assert story[0].phase == "load"
        assert story[1].phase == "parse"
    
    def test_to_dict(self):
        """Test converting story to dict."""
        generator = StoryModeGenerator()
        generator.add_load_step(10.0, {})
        generator.add_execute_step(100.0, {"result": "OK"})
        
        data = generator.to_dict()
        
        assert data["total_steps"] == 2
        assert len(data["steps"]) == 2
    
    def test_human_readable(self):
        """Test human readable output."""
        generator = StoryModeGenerator()
        generator.add_load_step(10.0, {})
        generator.add_parse_step(5.0, {})
        
        human = generator.human_readable()
        
        assert "Execution Story" in human
        assert "Step 1" in human
        assert "Step 2" in human
        assert "load" in human
        assert "parse" in human
    
    def test_full_pipeline_story(self):
        """Test building a full pipeline story."""
        generator = StoryModeGenerator()
        generator.add_load_step(10.0, {"filename": "test.chord"})
        generator.add_parse_step(5.0, {"nodes": 5})
        generator.add_validate_step(15.0, True, {"valid": True})
        generator.add_route_step(20.0, "route-1", 0.95)
        generator.add_execute_step(100.0, {"result": "OK"})
        
        story = generator.get_story()
        
        assert len(story) == 5
        assert all(step.status == "success" for step in story)
        
        phases = [step.phase for step in story]
        assert phases == ["load", "parse", "validate", "route", "execute"]
