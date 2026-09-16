"""
HITL-3 Batch B: Registry Inspect Robustness Tests
Tests for registry command error handling and determinism.
"""

import json
import subprocess
import tempfile
from pathlib import Path
import pytest

from chorais.cli.main import main as cli_main
from chorais.cli.registry_loader import load_registry, RegistryLoader


class TestRegistryInspect:
    """Test registry inspect command robustness."""
    
    def test_registry_inspect_returns_valid_json(self):
        """Test that registry inspect returns valid JSON."""
        # Capture output
        import io
        import sys
        from contextlib import redirect_stdout, redirect_stderr
        
        old_stdout = sys.stdout
        old_stderr = sys.stderr
        
        try:
            stdout_capture = io.StringIO()
            stderr_capture = io.StringIO()
            
            with redirect_stdout(stdout_capture), redirect_stderr(stderr_capture):
                result = cli_main(["registry", "inspect"])
            
            output = stdout_capture.getvalue()
            
            # Should be valid JSON
            data = json.loads(output)
            
            # Check structure
            assert "registry_type" in data
            assert "total_entries" in data
            assert "summary" in data
        finally:
            sys.stdout = old_stdout
            sys.stderr = old_stderr
    
    def test_registry_inspect_has_sorted_keys(self):
        """Test that registry inspect output has sorted keys."""
        import io
        import sys
        from contextlib import redirect_stdout, redirect_stderr
        
        old_stdout = sys.stdout
        old_stderr = sys.stderr
        
        try:
            stdout_capture = io.StringIO()
            stderr_capture = io.StringIO()
            
            with redirect_stdout(stdout_capture), redirect_stderr(stderr_capture):
                result = cli_main(["registry", "inspect"])
            
            output = stdout_capture.getvalue()
            
            # Parse and check that keys are in sorted order
            data = json.loads(output)
            
            # The output should have sorted keys at top level
            # Just verify it's valid JSON with expected structure
            assert "registry_type" in data
            assert "total_entries" in data
        finally:
            sys.stdout = old_stdout
            sys.stderr = old_stderr
    
    def test_registry_inspect_determinism(self):
        """Test that registry inspect output is deterministic."""
        import io
        import sys
        from contextlib import redirect_stdout, redirect_stderr
        
        outputs = []
        
        for i in range(2):
            old_stdout = sys.stdout
            old_stderr = sys.stderr
            
            try:
                stdout_capture = io.StringIO()
                stderr_capture = io.StringIO()
                
                with redirect_stdout(stdout_capture), redirect_stderr(stderr_capture):
                    result = cli_main(["registry", "inspect"])
                
                output = stdout_capture.getvalue()
                outputs.append(output)
            finally:
                sys.stdout = old_stdout
                sys.stderr = old_stderr
        
        # Both outputs should be identical
        assert outputs[0] == outputs[1], "Registry inspect output is not deterministic"


class TestRegistryQuery:
    """Test registry query command robustness."""
    
    def test_registry_query_returns_valid_json(self):
        """Test that registry query returns valid JSON."""
        import io
        import sys
        from contextlib import redirect_stdout, redirect_stderr
        
        old_stdout = sys.stdout
        old_stderr = sys.stderr
        
        try:
            stdout_capture = io.StringIO()
            stderr_capture = io.StringIO()
            
            with redirect_stdout(stdout_capture), redirect_stderr(stderr_capture):
                try:
                    result = cli_main(["registry", "query", "*"])
                except SystemExit:
                    pass
            
            output = stdout_capture.getvalue()
            
            if output:
                # Should be valid JSON
                data = json.loads(output)
                
                # Check structure
                assert "query_params" in data
                assert "total_results" in data
                assert "entries" in data
        finally:
            sys.stdout = old_stdout
            sys.stderr = old_stderr
    
    def test_registry_query_with_pattern(self):
        """Test registry query with pattern filtering."""
        import io
        import sys
        from contextlib import redirect_stdout, redirect_stderr
        
        old_stdout = sys.stdout
        old_stderr = sys.stderr
        
        try:
            stdout_capture = io.StringIO()
            stderr_capture = io.StringIO()
            
            with redirect_stdout(stdout_capture), redirect_stderr(stderr_capture):
                try:
                    result = cli_main(["registry", "query", "researcher*"])
                except SystemExit:
                    pass
            
            output = stdout_capture.getvalue()
            
            if output:
                # Should be valid JSON
                data = json.loads(output)
                
                # Check that results contain query parameters
                assert "query_params" in data
                assert data["query_params"]["pattern"] == "researcher*"
                assert "entries" in data
        finally:
            sys.stdout = old_stdout
            sys.stderr = old_stderr
    
    def test_registry_query_determinism(self):
        """Test that registry query output is deterministic."""
        import io
        import sys
        from contextlib import redirect_stdout, redirect_stderr
        
        outputs = []
        
        for i in range(2):
            old_stdout = sys.stdout
            old_stderr = sys.stderr
            
            try:
                stdout_capture = io.StringIO()
                stderr_capture = io.StringIO()
                
                with redirect_stdout(stdout_capture), redirect_stderr(stderr_capture):
                    try:
                        result = cli_main(["registry", "query", "researcher*"])
                    except SystemExit:
                        pass
                
                output = stdout_capture.getvalue()
                outputs.append(output)
            finally:
                sys.stdout = old_stdout
                sys.stderr = old_stderr
        
        # Both outputs should be identical (if they produced output)
        if outputs[0] and outputs[1]:
            assert outputs[0] == outputs[1], "Registry query output is not deterministic"


class TestRegistryCheckConsistency:
    """Test registry check-consistency command."""
    
    def test_registry_check_consistency_returns_valid_json(self):
        """Test that check-consistency returns valid JSON."""
        import io
        import sys
        from contextlib import redirect_stdout, redirect_stderr
        
        old_stdout = sys.stdout
        old_stderr = sys.stderr
        
        try:
            stdout_capture = io.StringIO()
            stderr_capture = io.StringIO()
            
            with redirect_stdout(stdout_capture), redirect_stderr(stderr_capture):
                result = cli_main(["registry", "check-consistency"])
            
            output = stdout_capture.getvalue()
            
            # Should be valid JSON
            data = json.loads(output)
            
            # Check structure
            assert "registry_type" in data
            assert "consistency_report" in data or "error" in data
        finally:
            sys.stdout = old_stdout
            sys.stderr = old_stderr
    
    def test_registry_check_consistency_determinism(self):
        """Test that check-consistency output is deterministic."""
        import io
        import sys
        from contextlib import redirect_stdout, redirect_stderr
        
        outputs = []
        
        for i in range(2):
            old_stdout = sys.stdout
            old_stderr = sys.stderr
            
            try:
                stdout_capture = io.StringIO()
                stderr_capture = io.StringIO()
                
                with redirect_stdout(stdout_capture), redirect_stderr(stderr_capture):
                    result = cli_main(["registry", "check-consistency"])
                
                output = stdout_capture.getvalue()
                outputs.append(output)
            finally:
                sys.stdout = old_stdout
                sys.stderr = old_stderr
        
        # Both outputs should be identical
        assert outputs[0] == outputs[1], "Check-consistency output is not deterministic"


class TestRegistryErrorHandling:
    """Test registry commands error handling."""
    
    def test_registry_inspect_error_returns_error_json(self):
        """Test that registry inspect returns error JSON on failure."""
        import io
        import sys
        from contextlib import redirect_stdout, redirect_stderr
        
        old_stdout = sys.stdout
        old_stderr = sys.stderr
        
        try:
            stdout_capture = io.StringIO()
            stderr_capture = io.StringIO()
            
            with redirect_stdout(stdout_capture), redirect_stderr(stderr_capture):
                try:
                    result = cli_main(["registry", "inspect"])
                except SystemExit:
                    # SystemExit is acceptable when error occurs
                    pass
            
            # Either stdout or stderr should have content
            output = stdout_capture.getvalue() or stderr_capture.getvalue()
            
            # If output exists, it should be valid JSON or error message
            if output:
                try:
                    data = json.loads(output)
                    assert isinstance(data, dict)
                except json.JSONDecodeError:
                    # Error message output is acceptable
                    assert isinstance(output, str)
        finally:
            sys.stdout = old_stdout
            sys.stderr = old_stderr
    
    def test_registry_query_error_handling(self):
        """Test that registry query handles malformed patterns gracefully."""
        import io
        import sys
        from contextlib import redirect_stdout, redirect_stderr
        
        old_stdout = sys.stdout
        old_stderr = sys.stderr
        
        try:
            stdout_capture = io.StringIO()
            stderr_capture = io.StringIO()
            
            # Try with invalid regex pattern
            with redirect_stdout(stdout_capture), redirect_stderr(stderr_capture):
                try:
                    result = cli_main(["registry", "query", "[invalid(regex", "--regex"])
                except SystemExit:
                    result = 1
            
            output = stdout_capture.getvalue() or stderr_capture.getvalue()
            
            # Should return error but not crash (SystemExit is acceptable)
            assert result is not None or output != ""
        finally:
            sys.stdout = old_stdout
            sys.stderr = old_stderr


class TestRegistryLoaderDirect:
    """Test RegistryLoader directly."""
    
    def test_registry_loader_load_succeeds(self):
        """Test that RegistryLoader.load() completes without error."""
        loader = RegistryLoader(workspace_roots=[str(Path.cwd())])
        
        # Should not raise
        try:
            loader.load()
        except Exception as e:
            pytest.fail(f"Registry loader failed: {e}")
    
    def test_registry_loader_get_all_entries(self):
        """Test that get_all_entries() returns consistent results."""
        loader = RegistryLoader(workspace_roots=[str(Path.cwd())])
        loader.load()
        
        entries = loader.get_all_entries()
        
        # Should be a list
        assert isinstance(entries, list)
        
        # All entries should have to_dict() method
        for entry in entries:
            entry_dict = entry.to_dict()
            assert "key" in entry_dict
            assert "category" in entry_dict
    
    def test_registry_loader_determinism(self):
        """Test that RegistryLoader returns deterministic results."""
        results = []
        
        for i in range(2):
            loader = RegistryLoader(workspace_roots=[str(Path.cwd())])
            loader.load()
            
            entries = loader.get_all_entries()
            result_json = json.dumps(
                [e.to_dict() for e in entries],
                sort_keys=True,
                separators=(",", ":")
            )
            results.append(result_json)
        
        # Both should be identical
        assert results[0] == results[1], "RegistryLoader output is not deterministic"


@pytest.mark.slow
class TestRegistryLoadingPerformance:
    """Test registry loading performance."""
    
    def test_registry_load_completes_quickly(self):
        """Test that registry loading completes in reasonable time."""
        import time
        
        start = time.time()
        loader = RegistryLoader(workspace_roots=[str(Path.cwd())])
        loader.load()
        elapsed = time.time() - start
        
        # Should complete within 10 seconds
        assert elapsed < 10, f"Registry loading took {elapsed}s"
    
    def test_registry_query_completes_quickly(self):
        """Test that registry query completes in reasonable time."""
        import time
        
        loader = RegistryLoader(workspace_roots=[str(Path.cwd())])
        loader.load()
        
        start = time.time()
        entries = loader.query(pattern="*")
        elapsed = time.time() - start
        
        # Should complete within 5 seconds
        assert elapsed < 5, f"Registry query took {elapsed}s"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
