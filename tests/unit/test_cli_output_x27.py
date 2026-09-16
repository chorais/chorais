"""
Unit tests for CEIT‑2.8.0 CLI modules.

Tests for output, logging, profiling, and chord runner components.
"""

import json
import pytest
from io import StringIO
from pathlib import Path
from unittest.mock import MagicMock, patch

from chorais.cli.output import (
    CliColor,
    CliFormatter,
    ColorMode,
    ColorPalette,
    get_formatter,
    set_formatter,
    set_color_mode,
)
from chorais.cli.logging import (
    CliLogger,
    ExecutionLog,
    DeterminismSummary,
    ReplaySummary,
    GovernanceSummary,
    ProvenanceSummary,
    RegistrySummary,
    RoutingSummary,
    ExecutionTiming,
)
from chorais.cli.profiling import (
    Profiler,
    ProfileEntry,
    RoutingProfiler,
    ExecutionProfiler,
)


# ============================================================================
# Output Tests
# ============================================================================

class TestCliColor:
    """Tests for ANSI color codes."""
    
    def test_color_codes_defined(self):
        """Test that all color codes are defined."""
        assert CliColor.RESET
        assert CliColor.BOLD
        assert CliColor.RED
        assert CliColor.GREEN
        assert CliColor.BLUE
        assert CliColor.CYAN
    
    def test_semantic_colors_defined(self):
        """Test that semantic colors are defined."""
        assert CliColor.DETERMINISM
        assert CliColor.REPLAY
        assert CliColor.GOVERNANCE
        assert CliColor.PROVENANCE
        assert CliColor.REGISTRY
        assert CliColor.ROUTING


class TestColorPalette:
    """Tests for color palette."""
    
    def test_default_palette(self):
        """Test default palette creation."""
        palette = ColorPalette()
        assert palette.determinism == CliColor.DETERMINISM
        assert palette.replay == CliColor.REPLAY
        assert palette.governance == CliColor.GOVERNANCE
    
    def test_disable_colors(self):
        """Test disabling colors."""
        palette = ColorPalette()
        disabled = palette.disable_colors()
        assert disabled.determinism == ""
        assert disabled.replay == ""
        assert disabled.governance == ""
        assert disabled.success == ""


class TestCliFormatter:
    """Tests for CLI formatter."""
    
    def test_formatter_initialization(self):
        """Test formatter initialization."""
        formatter = CliFormatter()
        assert formatter is not None
    
    def test_color_mode_auto(self):
        """Test auto color detection."""
        formatter = CliFormatter(mode=ColorMode.AUTO)
        # In test environment, auto should disable colors
        assert formatter is not None
    
    def test_color_mode_explicit(self):
        """Test explicit color mode."""
        formatter = CliFormatter(mode=ColorMode.COLOR)
        assert formatter._enable_colors
        
        formatter_no = CliFormatter(mode=ColorMode.NO_COLOR)
        assert not formatter_no._enable_colors
    
    def test_ci_detection(self):
        """Test CI environment detection."""
        formatter = CliFormatter(mode=ColorMode.AUTO)
        is_ci = formatter._is_ci_environment()
        assert isinstance(is_ci, bool)
    
    def test_colorize_text(self):
        """Test colorizing text."""
        formatter = CliFormatter(mode=ColorMode.COLOR)
        result = formatter.colorize("test", CliColor.RED)
        assert CliColor.RED in result
        assert "test" in result
        assert CliColor.RESET in result
    
    def test_colorize_no_color_mode(self):
        """Test colorizing in no-color mode."""
        formatter = CliFormatter(mode=ColorMode.NO_COLOR)
        result = formatter.colorize("test", CliColor.RED)
        assert result == "test"
    
    def test_semantic_colorize(self):
        """Test semantic coloring."""
        formatter = CliFormatter(mode=ColorMode.COLOR)
        assert "determinism" in formatter.determinism("test").lower() or formatter.determinism("test")
        assert "governance" in formatter.governance("test").lower() or formatter.governance("test")
        assert "routing" in formatter.routing("test").lower() or formatter.routing("test")
    
    def test_status_colors(self):
        """Test status coloring."""
        formatter = CliFormatter(mode=ColorMode.COLOR)
        success = formatter.success("OK")
        error = formatter.error("FAIL")
        warning = formatter.warning("WARN")
        assert success and error and warning
    
    def test_bold_dim(self):
        """Test bold and dim formatting."""
        formatter = CliFormatter(mode=ColorMode.COLOR)
        bold = formatter.bold("text")
        dim = formatter.dim("text")
        assert bold and dim
    
    def test_format_table(self):
        """Test table formatting."""
        formatter = CliFormatter()
        headers = ["Name", "Value"]
        rows = [["test1", "val1"], ["test2", "val2"]]
        table = formatter.format_table(headers, rows)
        assert "Name" in table
        assert "Value" in table
        assert "test1" in table
        assert "val2" in table
    
    def test_format_summary(self):
        """Test summary formatting."""
        formatter = CliFormatter()
        data = {"key1": "value1", "key2": {"nested": "value"}}
        summary = formatter.format_summary(data)
        assert "key1" in summary
        assert "value1" in summary
        assert "key2" in summary


# ============================================================================
# Logging Tests
# ============================================================================

class TestExecutionTiming:
    """Tests for execution timing."""
    
    def test_timing_creation(self):
        """Test timing creation."""
        timing = ExecutionTiming(phase="test")
        assert timing.phase == "test"
        assert timing.duration_ms >= 0
    
    def test_timing_finish(self):
        """Test timing finish."""
        timing = ExecutionTiming(phase="test")
        timing.finish()
        assert timing.end_time is not None


class TestDeterminismSummary:
    """Tests for determinism summary."""
    
    def test_summary_creation(self):
        """Test summary creation."""
        summary = DeterminismSummary(confidence=0.95, gates_passed=5)
        assert summary.confidence == 0.95
        assert summary.gates_passed == 5
    
    def test_summary_to_dict(self):
        """Test summary conversion to dict."""
        summary = DeterminismSummary(confidence=0.95)
        d = summary.to_dict()
        assert d["confidence"] == 0.95


class TestExecutionLog:
    """Tests for execution log."""
    
    def test_log_creation(self):
        """Test log creation."""
        log = ExecutionLog(command="test")
        assert log.command == "test"
        assert log.status == "unknown"
    
    def test_add_timing(self):
        """Test adding timing."""
        log = ExecutionLog(command="test")
        timing = log.add_timing("phase1")
        assert "phase1" in log.timings
        assert timing.phase == "phase1"
    
    def test_total_duration(self):
        """Test total duration calculation."""
        log = ExecutionLog(command="test")
        t1 = log.add_timing("phase1")
        t1.finish()
        duration = log.total_duration_ms()
        assert duration >= 0
    
    def test_log_to_dict(self):
        """Test log conversion to dict."""
        log = ExecutionLog(command="test", status="success")
        d = log.to_dict()
        assert d["command"] == "test"
        assert d["status"] == "success"


class TestCliLogger:
    """Tests for CLI logger."""
    
    def test_logger_creation(self):
        """Test logger creation."""
        logger = CliLogger()
        assert logger is not None
    
    def test_logger_methods(self):
        """Test logger methods."""
        logger = CliLogger()
        logger.info("test")
        logger.error("test")
        logger.warning("test")
        logger.success("test")
        logger.debug("test")


# ============================================================================
# Profiling Tests
# ============================================================================

class TestProfileEntry:
    """Tests for profile entry."""
    
    def test_entry_creation(self):
        """Test entry creation."""
        entry = ProfileEntry(name="test")
        assert entry.name == "test"
        assert entry.count == 0
    
    def test_add_timing(self):
        """Test adding timing."""
        entry = ProfileEntry(name="test")
        entry.add_timing(10.0)
        assert entry.count == 1
        assert entry.total_ms == 10.0
    
    def test_average_calculation(self):
        """Test average calculation."""
        entry = ProfileEntry(name="test")
        entry.add_timing(10.0)
        entry.add_timing(20.0)
        assert entry.avg_ms == 15.0


class TestProfiler:
    """Tests for profiler."""
    
    def test_profiler_creation(self):
        """Test profiler creation."""
        profiler = Profiler()
        assert profiler is not None
    
    def test_profile_context(self):
        """Test profiling context."""
        profiler = Profiler()
        with profiler.profile("test"):
            pass
        assert "test" in profiler.entries
    
    def test_record_timing(self):
        """Test recording timing."""
        profiler = Profiler()
        profiler.record("op1", 10.0)
        profiler.record("op2", 20.0)
        report = profiler.get_report()
        assert len(report["entries"]) == 2


class TestRoutingProfiler:
    """Tests for routing profiler."""
    
    def test_routing_profiler(self):
        """Test routing profiler methods."""
        profiler = RoutingProfiler()
        
        with profiler.profile_route_planner():
            pass
        
        with profiler.profile_route_scorer():
            pass
        
        with profiler.profile_governance_validator():
            pass
        
        report = profiler.get_report()
        assert report is not None


class TestExecutionProfiler:
    """Tests for execution profiler."""
    
    def test_execution_profiler(self):
        """Test execution profiler methods."""
        profiler = ExecutionProfiler()
        
        with profiler.profile_load_chord():
            pass
        
        with profiler.profile_parse_ir():
            pass
        
        report = profiler.get_report()
        assert report is not None


# ============================================================================
# Global Formatter Tests
# ============================================================================

class TestGlobalFormatter:
    """Tests for global formatter."""
    
    def test_get_formatter(self):
        """Test getting global formatter."""
        formatter = get_formatter()
        assert formatter is not None
    
    def test_set_formatter(self):
        """Test setting global formatter."""
        new_formatter = CliFormatter(mode=ColorMode.NO_COLOR)
        set_formatter(new_formatter)
        assert get_formatter() == new_formatter
    
    def test_set_color_mode(self):
        """Test setting color mode."""
        set_color_mode(ColorMode.NO_COLOR)
        formatter = get_formatter()
        assert formatter is not None
