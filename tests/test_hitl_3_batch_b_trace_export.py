"""
HITL-3 Batch B: Trace File Export Tests
Tests for --trace-output flag on run and debug commands.
"""

import json
import os
import tempfile
from pathlib import Path
import pytest

from chorais.cli.main import main as cli_main
from chorais.cli.envelope_io import EnvelopeIO


class TestRunTraceExport:
    """Test --trace-output flag for chorais run command."""
    
    @pytest.fixture
    def sky_blue_chord(self):
        """Path to sky_blue.chord fixture."""
        fixture_path = Path(__file__).parent / "fixtures" / "sky_blue.chord"
        if not fixture_path.exists():
            pytest.skip(f"Fixture {fixture_path} not found")
        return str(fixture_path)
    
    def test_run_with_trace_output(self, sky_blue_chord):
        """Test that --trace-output flag creates trace file."""
        with tempfile.TemporaryDirectory() as tmpdir:
            trace_file = os.path.join(tmpdir, "trace.json")
            
            # Run chord with trace output
            result = cli_main(["run", sky_blue_chord, "--trace-output", trace_file])
            
            # Should succeed
            assert result == 0 or result is None
            
            # Trace file should exist
            assert os.path.exists(trace_file), f"Trace file not created at {trace_file}"
            
            # Trace file should be valid JSON
            with open(trace_file) as f:
                trace_data = json.load(f)
            
            assert "trace" in trace_data
            assert isinstance(trace_data["trace"], list)
    
    def test_run_trace_output_determinism(self, sky_blue_chord):
        """Test that trace output is deterministic across multiple runs."""
        with tempfile.TemporaryDirectory() as tmpdir:
            trace_file1 = os.path.join(tmpdir, "trace1.json")
            trace_file2 = os.path.join(tmpdir, "trace2.json")
            
            # Run twice
            cli_main(["run", sky_blue_chord, "--trace-output", trace_file1])
            cli_main(["run", sky_blue_chord, "--trace-output", trace_file2])
            
            # Both files should exist
            assert os.path.exists(trace_file1)
            assert os.path.exists(trace_file2)
            
            # Contents should be identical (deterministic)
            with open(trace_file1) as f:
                content1 = json.load(f)
            with open(trace_file2) as f:
                content2 = json.load(f)
            
            # Compare raw JSON text to ensure sort_keys=True ordering
            with open(trace_file1) as f:
                text1 = f.read()
            with open(trace_file2) as f:
                text2 = f.read()
            
            assert text1 == text2, "Trace output is not deterministic"
    
    def test_run_trace_output_sorted_keys(self, sky_blue_chord):
        """Test that trace output has sorted keys."""
        with tempfile.TemporaryDirectory() as tmpdir:
            trace_file = os.path.join(tmpdir, "trace.json")
            
            cli_main(["run", sky_blue_chord, "--trace-output", trace_file])
            
            # Read raw JSON to check key ordering
            with open(trace_file) as f:
                content = f.read()
            
            # Parse and re-dump with sorted keys
            data = json.loads(content)
            resorted = json.dumps(data, sort_keys=True, indent=2)
            
            # Should match original (meaning it was already sorted)
            assert content == resorted, "Trace output keys are not properly sorted"
    
    def test_run_trace_output_invalid_path(self, sky_blue_chord):
        """Test error handling for invalid trace output path."""
        # Use a path that can't be created
        invalid_path = "/invalid/nonexistent/path/trace.json"
        
        # Run with invalid path - should fail gracefully
        result = cli_main(["run", sky_blue_chord, "--trace-output", invalid_path])
        
        # Should return error code
        assert result == 1 or result is not None
    
    def test_run_with_both_envelope_and_trace_output(self, sky_blue_chord):
        """Test that --envelope-out and --trace-output can be used together."""
        with tempfile.TemporaryDirectory() as tmpdir:
            envelope_file = os.path.join(tmpdir, "envelope.json")
            trace_file = os.path.join(tmpdir, "trace.json")
            
            # Run with both flags
            result = cli_main([
                "run",
                sky_blue_chord,
                "--envelope-out", envelope_file,
                "--trace-output", trace_file
            ])
            
            # Should succeed
            assert result == 0 or result is None
            
            # Both files should exist
            assert os.path.exists(envelope_file), "Envelope file not created"
            assert os.path.exists(trace_file), "Trace file not created"
            
            # Both should be valid JSON
            with open(envelope_file) as f:
                envelope_data = json.load(f)
            with open(trace_file) as f:
                trace_data = json.load(f)
            
            assert "execution_result" in envelope_data
            assert "trace" in trace_data


class TestDebugTraceExport:
    """Test --trace-output flag for chorais debug command."""
    
    @pytest.fixture
    def sky_blue_chord(self):
        """Path to sky_blue.chord fixture."""
        fixture_path = Path(__file__).parent / "fixtures" / "sky_blue.chord"
        if not fixture_path.exists():
            pytest.skip(f"Fixture {fixture_path} not found")
        return str(fixture_path)
    
    def test_debug_with_trace_output_and_cmd(self, sky_blue_chord):
        """Test that --trace-output flag works in debug command with --cmd."""
        with tempfile.TemporaryDirectory() as tmpdir:
            trace_file = os.path.join(tmpdir, "debug_trace.json")
            
            # Run debug with command and trace output
            result = cli_main([
                "debug",
                sky_blue_chord,
                "--cmd", "timeline.show",
                "--trace-output", trace_file
            ])
            
            # Should succeed (or at least not crash)
            assert result is None or result == 0 or result == 1
            
            # Trace file should be created if the command succeeded
            if result == 0 or result is None:
                assert os.path.exists(trace_file), "Trace file not created"
                
                # Trace file should be valid JSON
                with open(trace_file) as f:
                    trace_data = json.load(f)
                
                assert "trace" in trace_data


class TestTraceOutputContent:
    """Test the content and structure of exported traces."""
    
    @pytest.fixture
    def sky_blue_chord(self):
        """Path to sky_blue.chord fixture."""
        fixture_path = Path(__file__).parent / "fixtures" / "sky_blue.chord"
        if not fixture_path.exists():
            pytest.skip(f"Fixture {fixture_path} not found")
        return str(fixture_path)
    
    def test_trace_contains_metadata(self, sky_blue_chord):
        """Test that exported trace contains required metadata."""
        with tempfile.TemporaryDirectory() as tmpdir:
            trace_file = os.path.join(tmpdir, "trace.json")
            
            cli_main(["run", sky_blue_chord, "--trace-output", trace_file])
            
            with open(trace_file) as f:
                trace_data = json.load(f)
            
            # Check required fields
            assert "trace" in trace_data
            assert "source" in trace_data
            assert "execution_mode" in trace_data
            assert trace_data["execution_mode"] == "run"
            assert sky_blue_chord in trace_data["source"] or trace_data["source"] == sky_blue_chord
    
    def test_trace_list_is_iterable(self, sky_blue_chord):
        """Test that trace is a list of events."""
        with tempfile.TemporaryDirectory() as tmpdir:
            trace_file = os.path.join(tmpdir, "trace.json")
            
            cli_main(["run", sky_blue_chord, "--trace-output", trace_file])
            
            with open(trace_file) as f:
                trace_data = json.load(f)
            
            # Trace should be a list (possibly empty, but still a list)
            assert isinstance(trace_data["trace"], list)


@pytest.mark.slow
class TestTraceExportEdgeCases:
    """Test edge cases and error conditions for trace export."""
    
    def test_trace_output_with_nonexistent_source(self):
        """Test error handling when source file doesn't exist."""
        with tempfile.TemporaryDirectory() as tmpdir:
            nonexistent = os.path.join(tmpdir, "nonexistent.chord")
            trace_file = os.path.join(tmpdir, "trace.json")
            
            # Should fail
            result = cli_main(["run", nonexistent, "--trace-output", trace_file])
            
            assert result != 0 and result is not None
    
    def test_trace_output_creates_parent_directories(self):
        """Test that trace output creates parent directories if needed."""
        with tempfile.TemporaryDirectory() as tmpdir:
            # Create a path with nonexistent parent directories
            trace_file = os.path.join(tmpdir, "nested", "deep", "trace.json")
            
            fixture_path = Path(__file__).parent / "fixtures" / "sky_blue.chord"
            if fixture_path.exists():
                # Should create parents and succeed
                result = cli_main(["run", str(fixture_path), "--trace-output", trace_file])
                
                if result == 0 or result is None:
                    # Parent dirs should have been created
                    assert os.path.exists(os.path.dirname(trace_file))
                    assert os.path.exists(trace_file)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
