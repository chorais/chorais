"""Tests for HITL-1 Batch A — CLI & UX Consistency Fixes.

Tests the following improvements:
1. Golden File UX improvements (--generate-golden, --no-golden-warning)
2. Visualiser command (chord visualise)
3. Output formatting system (--output flag, CHORAIS_OUTPUT_FORMAT)
4. Trace/debug functionality
"""

import json
import os
import tempfile
from io import StringIO
from pathlib import Path

import pytest

from chord.cli_helpers import (
    OutputFormat,
    UnifiedOutputFormatter,
    MermaidDiagramGenerator,
    ExecutionTrace,
    TraceCollector,
    StepThroughDebugger,
)
from chord.test_runner import golden_file


class TestOutputFormatSystem:
    """Tests for the unified output formatting system."""

    def test_output_format_enum_parsing(self):
        """Test parsing of output format strings."""
        assert OutputFormat.from_string("text") == OutputFormat.TEXT
        assert OutputFormat.from_string("json") == OutputFormat.JSON
        assert OutputFormat.from_string("yaml") == OutputFormat.YAML

    def test_output_format_case_insensitive(self):
        """Test that output format parsing is case-insensitive."""
        assert OutputFormat.from_string("TEXT") == OutputFormat.TEXT
        assert OutputFormat.from_string("Json") == OutputFormat.JSON

    def test_output_format_invalid_string(self):
        """Test that invalid format strings raise ValueError."""
        with pytest.raises(ValueError, match="Unsupported output format"):
            OutputFormat.from_string("xml")

    def test_formatter_text_mode_output(self):
        """Test formatter outputs plain text in TEXT mode."""
        stream = StringIO()
        formatter = UnifiedOutputFormatter(output_format=OutputFormat.TEXT, stream=stream)
        
        payload = {"key": "value", "number": 42}
        formatter.output(payload)
        
        output = stream.getvalue()
        assert "key:" in output
        assert "value" in output
        assert "number:" in output
        assert "42" in output

    def test_formatter_json_mode_output(self):
        """Test formatter outputs deterministic JSON in JSON mode."""
        stream = StringIO()
        formatter = UnifiedOutputFormatter(output_format=OutputFormat.JSON, stream=stream)
        
        payload = {"z_key": "z_value", "a_key": "a_value"}
        formatter.output(payload)
        
        output = stream.getvalue()
        data = json.loads(output)
        
        # Verify it's valid JSON and deterministic (keys sorted)
        assert data == {"z_key": "z_value", "a_key": "a_value"}
        assert "a_key" in output[:output.find("z_key")]  # a_key before z_key (sorted)

    def test_formatter_yaml_mode_output(self):
        """Test formatter outputs YAML in YAML mode."""
        pytest.importorskip("yaml")
        
        stream = StringIO()
        formatter = UnifiedOutputFormatter(output_format=OutputFormat.YAML, stream=stream)
        
        payload = {"key": "value", "number": 42}
        formatter.output(payload)
        
        output = stream.getvalue()
        assert "key:" in output
        assert "value" in output or "number:" in output

    def test_formatter_no_color_option(self):
        """Test that --no-color disables ANSI codes in text mode."""
        stream = StringIO()
        formatter = UnifiedOutputFormatter(
            output_format=OutputFormat.TEXT,
            no_color=True,
            stream=stream
        )
        
        formatter.info("test message")
        output = stream.getvalue()
        
        # Should not contain ANSI escape codes
        assert "\033" not in output
        assert "test message" in output

    def test_formatter_environment_variable_default(self):
        """Test that CHORAIS_OUTPUT_FORMAT env var is respected."""
        old_env = os.environ.get("CHORAIS_OUTPUT_FORMAT")
        try:
            os.environ["CHORAIS_OUTPUT_FORMAT"] = "json"
            fmt = OutputFormat.get_default()
            assert fmt == OutputFormat.JSON
        finally:
            if old_env is None:
                os.environ.pop("CHORAIS_OUTPUT_FORMAT", None)
            else:
                os.environ["CHORAIS_OUTPUT_FORMAT"] = old_env

    def test_formatter_cli_flag_overrides_env(self):
        """Test that CLI flag overrides CHORAIS_OUTPUT_FORMAT env var."""
        old_env = os.environ.get("CHORAIS_OUTPUT_FORMAT")
        try:
            os.environ["CHORAIS_OUTPUT_FORMAT"] = "json"
            # CLI flag should override environment
            stream = StringIO()
            formatter = UnifiedOutputFormatter(
                output_format="text",
                stream=stream
            )
            assert formatter.format == OutputFormat.TEXT
        finally:
            if old_env is None:
                os.environ.pop("CHORAIS_OUTPUT_FORMAT", None)
            else:
                os.environ["CHORAIS_OUTPUT_FORMAT"] = old_env


class TestGoldenFileImprovements:
    """Tests for golden file UX improvements."""

    def test_golden_file_comparison_no_file(self):
        """Test comparison when golden file doesn't exist."""
        with tempfile.TemporaryDirectory() as tmpdir:
            source_path = Path(tmpdir) / "test.chord"
            source_path.touch()
            
            payload = {"result": "test"}
            result = golden_file.compare_golden(
                source_path=source_path,
                actual_payload=payload,
            )
            
            assert result.matched is True
            assert result.exists is False
            assert "not found" in result.message

    def test_golden_file_generate_flag(self):
        """Test --generate-golden creates missing golden files."""
        with tempfile.TemporaryDirectory() as tmpdir:
            source_path = Path(tmpdir) / "test.chord"
            source_path.touch()
            
            payload = {"result": "test", "value": 42}
            result = golden_file.compare_golden(
                source_path=source_path,
                actual_payload=payload,
                generate=True,
            )
            
            # Should create file and return matched=True
            assert result.matched is True
            assert result.exists is True
            assert "generated" in result.message
            
            # Verify file was created with correct content
            golden_path = golden_file.golden_path_for_source(source_path)
            assert golden_path.exists()
            
            content = json.loads(golden_path.read_text(encoding="utf-8"))
            assert content == payload

    def test_golden_file_suppress_warning_flag(self):
        """Test --no-golden-warning suppresses missing file warning."""
        with tempfile.TemporaryDirectory() as tmpdir:
            source_path = Path(tmpdir) / "test.chord"
            source_path.touch()
            
            payload = {"result": "test"}
            result = golden_file.compare_golden(
                source_path=source_path,
                actual_payload=payload,
                suppress_warning=True,
            )
            
            assert result.matched is True
            assert result.exists is False
            assert "auto-create" not in result.message

    def test_golden_file_update_flag(self):
        """Test --update-golden updates existing golden file."""
        with tempfile.TemporaryDirectory() as tmpdir:
            source_path = Path(tmpdir) / "test.chord"
            source_path.touch()
            
            golden_path = golden_file.golden_path_for_source(source_path)
            golden_path.write_text('{"old": "data"}\n', encoding="utf-8")
            
            new_payload = {"new": "data", "version": 2}
            result = golden_file.compare_golden(
                source_path=source_path,
                actual_payload=new_payload,
                update=True,
            )
            
            assert result.matched is True
            assert "updated" in result.message
            
            # Verify file was updated
            content = json.loads(golden_path.read_text(encoding="utf-8"))
            assert content == new_payload

    def test_golden_file_comparison_match(self):
        """Test golden file comparison when files match."""
        with tempfile.TemporaryDirectory() as tmpdir:
            source_path = Path(tmpdir) / "test.chord"
            source_path.touch()
            
            payload = {"result": "test", "value": 42}
            golden_path = golden_file.golden_path_for_source(source_path)
            
            # Create golden file with expected content
            expected_json = json.dumps(payload, sort_keys=True, indent=2) + "\n"
            golden_path.write_text(expected_json, encoding="utf-8")
            
            result = golden_file.compare_golden(
                source_path=source_path,
                actual_payload=payload,
            )
            
            assert result.matched is True
            assert result.exists is True
            assert "matched" in result.message

    def test_golden_file_comparison_mismatch(self):
        """Test golden file comparison when files don't match."""
        with tempfile.TemporaryDirectory() as tmpdir:
            source_path = Path(tmpdir) / "test.chord"
            source_path.touch()
            
            payload = {"result": "new"}
            golden_path = golden_file.golden_path_for_source(source_path)
            
            # Create golden file with different content
            golden_path.write_text('{"result": "old"}\n', encoding="utf-8")
            
            result = golden_file.compare_golden(
                source_path=source_path,
                actual_payload=payload,
            )
            
            assert result.matched is False
            assert result.exists is True
            assert "mismatch" in result.message


class TestVisualizerCommand:
    """Tests for the visualiser command (chord visualise)."""

    def test_mermaid_generator_from_scena(self):
        """Test Mermaid diagram generation from scena data."""
        generator = MermaidDiagramGenerator()
        
        scena_data = {
            "nodes": {
                "start": {"type": "initial"},
                "middle": {"type": "state"},
                "end": {"type": "final"},
            },
            "transitions": [
                {"from": "start", "to": "middle", "label": "init"},
                {"from": "middle", "to": "end", "label": "complete"},
            ],
        }
        
        diagram = generator.generate_from_scena(scena_data)
        
        assert "graph LR" in diagram
        assert "start" in diagram
        assert "middle" in diagram
        assert "end" in diagram
        assert "init" in diagram
        assert "complete" in diagram

    def test_mermaid_generator_from_ir(self):
        """Test Mermaid diagram generation from IR data."""
        generator = MermaidDiagramGenerator()
        
        ir_data = {
            "scenas": [
                {"name": "scena_0"},
                {"name": "scena_1"},
                {"name": "scena_2"},
            ],
            "dependencies": [
                {"from": 0, "to": 1},
                {"from": 1, "to": 2},
            ],
        }
        
        diagram = generator.generate_from_ir(ir_data)
        
        assert "graph LR" in diagram
        assert "scena_0" in diagram
        assert "scena_1" in diagram
        assert "scena_2" in diagram

    def test_mermaid_generator_from_runtime(self):
        """Test Mermaid diagram generation from runtime data."""
        generator = MermaidDiagramGenerator()
        
        runtime_data = {
            "stages": [
                {"name": "load", "status": "passed"},
                {"name": "parse", "status": "passed"},
                {"name": "execute", "status": "passed"},
            ],
        }
        
        diagram = generator.generate_from_runtime(runtime_data)
        
        assert "graph LR" in diagram
        assert "load" in diagram
        assert "parse" in diagram
        assert "execute" in diagram
        assert "success" in diagram  # Style class

    def test_mermaid_generator_escape_labels(self):
        """Test that Mermaid labels are properly escaped."""
        generator = MermaidDiagramGenerator()
        
        label = 'test "with" quotes'
        escaped = generator._escape_mermaid_label(label)
        
        assert '\\"' in escaped
        assert '"' not in escaped.replace('\\"', '')


class TestTraceAndDebugger:
    """Tests for trace generation and step-through debugger."""

    def test_execution_trace_creation(self):
        """Test creating an execution trace."""
        trace = ExecutionTrace(
            source_file="test.chord",
            start_time="2026-08-26T10:00:00",
        )
        
        assert trace.source_file == "test.chord"
        assert len(trace.entries) == 0

    def test_trace_add_entry(self):
        """Test adding entries to a trace."""
        trace = ExecutionTrace(
            source_file="test.chord",
            start_time="2026-08-26T10:00:00",
        )
        
        trace.add_entry(
            stage="load",
            event_type="start",
            message="Loading source file",
        )
        
        assert len(trace.entries) == 1
        assert trace.entries[0].stage == "load"
        assert trace.entries[0].event_type == "start"

    def test_trace_mark_stage(self):
        """Test marking stage start/end in trace."""
        trace = ExecutionTrace(
            source_file="test.chord",
            start_time="2026-08-26T10:00:00",
        )
        
        trace.mark_stage_start("load", filename="test.chord")
        trace.mark_stage_end("load", success=True, records=5)
        
        assert "load" in trace.stages
        assert trace.stages["load"]["status"] == "completed"
        assert trace.stages["load"]["result"]["records"] == 5

    def test_trace_to_json(self):
        """Test converting trace to JSON."""
        trace = ExecutionTrace(
            source_file="test.chord",
            start_time="2026-08-26T10:00:00",
        )
        
        trace.add_entry("load", "start", "Loading")
        trace.add_entry("parse", "start", "Parsing")
        
        json_str = trace.to_json()
        data = json.loads(json_str)
        
        assert data["source_file"] == "test.chord"
        assert len(data["entries"]) == 2
        assert data["entries"][0]["stage"] == "load"

    def test_trace_collector(self):
        """Test the TraceCollector helper class."""
        collector = TraceCollector("test.chord")
        trace = collector.get_trace()
        
        assert trace.source_file == "test.chord"
        assert isinstance(trace, ExecutionTrace)

    def test_trace_save_to_file(self):
        """Test saving trace to a JSON file."""
        with tempfile.TemporaryDirectory() as tmpdir:
            trace = ExecutionTrace(
                source_file="test.chord",
                start_time="2026-08-26T10:00:00",
            )
            
            trace.add_entry("load", "start", "Loading")
            trace.mark_stage_end("load", success=True)
            
            output_path = Path(tmpdir) / "trace.json"
            trace.save(output_path)
            
            assert output_path.exists()
            
            # Verify content
            data = json.loads(output_path.read_text(encoding="utf-8"))
            assert data["source_file"] == "test.chord"
            assert len(data["entries"]) == 2

    def test_step_through_debugger_basic(self):
        """Test basic step-through debugger creation."""
        trace = ExecutionTrace(
            source_file="test.chord",
            start_time="2026-08-26T10:00:00",
        )
        trace.add_entry("load", "start", "Starting")
        trace.add_entry("parse", "checkpoint", "Parsed data")
        
        debugger = StepThroughDebugger(trace, interactive=False)
        
        assert debugger.trace == trace
        assert debugger.current_index == 0
        assert len(debugger.breakpoints) == 0

    def test_step_through_debugger_breakpoints(self):
        """Test setting breakpoints in the debugger."""
        trace = ExecutionTrace(
            source_file="test.chord",
            start_time="2026-08-26T10:00:00",
        )
        trace.add_entry("load", "start", "Starting")
        
        debugger = StepThroughDebugger(trace, interactive=False)
        debugger.set_breakpoint("load")
        
        assert "load" in debugger.breakpoints


class TestCLIHelpText:
    """Tests for improved CLI help text and descriptions."""

    def test_chord_cli_help_includes_examples(self):
        """Test that chord CLI help includes usage examples."""
        from chord.cli import _build_parser
        
        parser = _build_parser()
        help_text = parser.format_help()
        
        # Should include examples
        assert "Examples:" in help_text
        assert "chord run" in help_text
        assert "chord test" in help_text
        assert "chord visualise" in help_text

    def test_test_command_help_describes_golden_flags(self):
        """Test that test command help describes golden file flags."""
        from chord.cli import _build_parser
        
        parser = _build_parser()
        
        # Find the test subparser
        test_parser = None
        for action in parser._subparsers._group_actions:
            if hasattr(action, 'choices') and 'test' in action.choices:
                test_parser = action.choices['test']
                break
        
        assert test_parser is not None
        
        # Check for the flags
        flag_names = [action.dest for action in test_parser._actions]
        assert "generate_golden" in flag_names
        assert "no_golden_warning" in flag_names
        
        # Verify help text includes descriptions
        help_text = test_parser.format_help()
        assert "--generate-golden" in help_text
        assert "--no-golden-warning" in help_text

    def test_environment_variable_documented_in_help(self):
        """Test that CHORAIS_OUTPUT_FORMAT is documented in help."""
        from chord.cli import _build_parser
        
        parser = _build_parser()
        help_text = parser.format_help()
        
        assert "CHORAIS_OUTPUT_FORMAT" in help_text


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
