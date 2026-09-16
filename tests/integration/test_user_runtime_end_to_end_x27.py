"""
Integration tests for user_runtime end-to-end functionality.
"""

import pytest
from chorais.runtime.user_runtime import (
    SummaryGenerator,
    StructuredOutputGenerator,
    StoryModeGenerator,
    ErrorReporter,
    ArtifactCollector,
    OperatorViewGenerator,
    BackgroundStatusManager,
    PluginRegistry,
    TextFormatter,
    OutputFormat,
    DeterminismArtifact,
    ReplayArtifact,
    GovernanceArtifact,
    ProvenanceArtifact,
    RoutingArtifact,
    RegistryArtifact,
)


class TestFullExecutionPipeline:
    """Integration tests for full execution pipeline."""
    
    def test_complete_execution_flow(self):
        """Test complete execution flow through all modules."""
        # Generate summary
        summary_gen = SummaryGenerator()
        summary = summary_gen.generate_execution_summary(
            chord_path="test.chord",
            execution_target="scena",
            status="success",
            duration_ms=250.0,
            determinism_confidence=0.95,
            governance_approval=True,
        )
        
        assert summary.status == "success"
        
        # Generate structured output
        output_gen = StructuredOutputGenerator(OutputFormat.JSON)
        output = output_gen.create_execution_output(
            status="success",
            chord_path="test.chord",
            execution_target="scena",
            duration_ms=250.0,
            result={"output": "OK"},
        )
        
        json_str = output.render()
        assert "test.chord" in json_str
        
        # Generate story
        story_gen = StoryModeGenerator()
        story_gen.add_load_step(10.0, {"filename": "test.chord"})
        story_gen.add_parse_step(5.0, {"nodes": 5})
        story_gen.add_validate_step(15.0, True, {"valid": True})
        story_gen.add_route_step(20.0, "route-1", 0.95)
        story_gen.add_execute_step(100.0, {"result": "OK"})
        
        story = story_gen.get_story()
        assert len(story) == 5
        
        # Collect artifacts
        collector = ArtifactCollector()
        artifacts = collector.create_artifacts(
            determinism=DeterminismArtifact(0.95, 10, 0, "passed"),
            replay=ReplayArtifact(0.95, 10, 0, "aligned"),
            governance=GovernanceArtifact(True, "strict", 5, 0, "compliant"),
            provenance=ProvenanceArtifact(True, 10, 0, "sealed"),
            routing=RoutingArtifact("route-1", 0.95, "hash123"),
            registry=RegistryArtifact(True, 5, 0, "consistent"),
        )
        
        assert artifacts.determinism.confidence == 0.95
        
        # Generate operator view
        op_gen = OperatorViewGenerator()
        view = op_gen.create_operator_view(
            operator_name="scena-op",
            operator_version="1.0.0",
            config={"timeout": 30},
        )
        
        assert view.status == "active"
    
    def test_validation_failure_flow(self):
        """Test flow when validation fails."""
        # Summary for failure
        summary_gen = SummaryGenerator()
        summary = summary_gen.generate_execution_summary(
            chord_path="invalid.chord",
            execution_target="scena",
            status="failure",
            duration_ms=50.0,
            error_message="Validation failed",
        )
        
        assert summary.status == "failure"
        
        # Validation summary
        val_summary = summary_gen.generate_validation_summary(
            chord_path="invalid.chord",
            is_valid=False,
            error_count=2,
            warning_count=0,
            issues=["Missing run block", "Empty scena"],
        )
        
        assert not val_summary.is_valid
        assert val_summary.error_count == 2
        
        # Error reporting
        error_reporter = ErrorReporter()
        error = error_reporter.report_validation_error(
            code="chord.validation.missing_run",
            message="Missing run block",
            suggestion="Add a run block to scena",
        )
        
        assert error.code == "chord.validation.missing_run"
        
        # Story with error
        story_gen = StoryModeGenerator()
        story_gen.add_load_step(10.0, {})
        story_gen.add_parse_step(5.0, {})
        story_gen.add_error_step(
            phase="validate",
            error_message="Validation failed",
            duration_ms=5.0,
        )
        
        story = story_gen.get_story()
        assert any(step.status == "failure" for step in story)
    
    def test_background_execution_flow(self):
        """Test background execution flow."""
        from chorais.runtime.user_runtime.background_status import BackgroundExecutionStatus
        
        # Create manager
        status_mgr = BackgroundStatusManager()
        
        # Create job
        status = status_mgr.create_status("job-1", "test.chord")
        assert status.status == "pending"
        
        # Update to running
        running_status = BackgroundExecutionStatus(
            job_id="job-1",
            chord_path="test.chord",
            status="running",
            progress_percent=25,
            duration_ms=50.0,
            eta_ms=150.0,
        )
        status_mgr.update_status("job-1", running_status)
        
        # Update to success
        success_status = BackgroundExecutionStatus(
            job_id="job-1",
            chord_path="test.chord",
            status="success",
            progress_percent=100,
            duration_ms=200.0,
            result={"output": "OK"},
        )
        status_mgr.update_status("job-1", success_status)
        
        # Retrieve and verify
        final = status_mgr.get_status("job-1")
        assert final.status == "success"
        assert final.progress_percent == 100
    
    def test_plugin_integration(self):
        """Test plugin system integration."""
        registry = PluginRegistry()
        
        # Create and register a simple plugin
        from chorais.runtime.user_runtime.plugins.base import UserRuntimePlugin
        
        class CustomPlugin(UserRuntimePlugin):
            @property
            def name(self) -> str:
                return "custom"
            
            @property
            def version(self) -> str:
                return "1.0.0"
            
            @property
            def description(self) -> str:
                return "Custom plugin"
            
            def initialize(self) -> None:
                pass
            
            def shutdown(self) -> None:
                pass
            
            def add_summary_section(self, summary: dict) -> dict:
                return {**summary, "custom_field": "added"}
        
        plugin = CustomPlugin()
        registry.register_plugin(plugin)
        
        # Apply plugin to data
        summary = {"status": "success"}
        result = registry.apply_summary_plugins(summary)
        
        assert result["custom_field"] == "added"
        assert result["status"] == "success"
        
        # Cleanup
        registry.shutdown_all()
    
    def test_formatting_integration(self):
        """Test formatting system integration."""
        formatter = TextFormatter(enable_colors=True)
        
        # Test different text types
        success = formatter.success("Operation successful")
        assert success.color.value == "success"
        
        error = formatter.error("Operation failed")
        assert error.color.value == "error"
        
        # Format as ANSI
        ansi_success = formatter.format_ansi(success)
        assert "Operation successful" in ansi_success
        
        # Format without colors
        formatter_no_color = TextFormatter(enable_colors=False)
        ansi_no_color = formatter_no_color.format_ansi(success)
        assert "Operation successful" in ansi_no_color
        assert "\033[" not in ansi_no_color


class TestOutputFormats:
    """Test different output formats."""
    
    def test_json_format(self):
        """Test JSON format output."""
        gen = StructuredOutputGenerator(OutputFormat.JSON)
        output = gen.create_output({"test": "data", "number": 42})
        
        result = output.render()
        import json
        parsed = json.loads(result)
        
        assert parsed["test"] == "data"
        assert parsed["number"] == 42
    
    def test_quiet_format(self):
        """Test quiet format output."""
        gen = StructuredOutputGenerator(OutputFormat.QUIET)
        output = gen.create_output({"status": "success"})
        
        result = output.render()
        assert "SUCCESS" in result
    
    def test_verbose_format(self):
        """Test verbose format output."""
        gen = StructuredOutputGenerator(OutputFormat.VERBOSE)
        output = gen.create_output({
            "status": "running",
            "progress": 50,
            "details": {"phase": "execution"},
        })
        
        result = output.render()
        assert "status" in result
        assert "progress" in result
        assert "50" in result


class TestDataSerialization:
    """Test JSON serialization of all data types."""
    
    def test_summary_serialization(self):
        """Test serializing summaries."""
        summary_gen = SummaryGenerator()
        summary = summary_gen.generate_execution_summary(
            chord_path="test.chord",
            execution_target="scena",
            status="success",
            duration_ms=100.0,
        )
        
        import json
        data = summary.to_dict()
        json_str = json.dumps(data)
        
        assert "test.chord" in json_str
        assert "success" in json_str
    
    def test_artifacts_serialization(self):
        """Test serializing artifacts."""
        collector = ArtifactCollector()
        artifacts = collector.create_artifacts(
            determinism=DeterminismArtifact(1.0, 10, 0, "passed"),
            replay=ReplayArtifact(1.0, 10, 0, "aligned"),
            governance=GovernanceArtifact(True, "strict", 5, 0, "compliant"),
            provenance=ProvenanceArtifact(True, 10, 0, "sealed"),
            routing=RoutingArtifact("route-1", 0.95, "hash123"),
            registry=RegistryArtifact(True, 5, 0, "consistent"),
        )
        
        import json
        data = artifacts.to_dict()
        json_str = json.dumps(data)
        
        assert "determinism" in json_str
        assert "governance" in json_str
        assert "routing" in json_str
    
    def test_story_serialization(self):
        """Test serializing story."""
        story_gen = StoryModeGenerator()
        story_gen.add_load_step(10.0, {})
        story_gen.add_execute_step(100.0, {})
        
        import json
        data = story_gen.to_dict()
        json_str = json.dumps(data)
        
        assert "steps" in json_str
        assert "load" in json_str
        assert "execute" in json_str
