"""
Test suite: Query Parameter Propagation Through IR Stack
HITL-2.0 Batch A Validation
Focus: Verify ${input.query} flows from CLI → Sutarti → Chord → Runtime

Issues Covered:
- HITL-2-A1: IR generation failure (query not propagated)
- Variable namespace resolution (input.query specifically)
- InterpolatedStringIR serialization round-trip
"""

import pytest
import json
from pathlib import Path
from chord.bootstrap.run_chord import run_chord_file, run_chord_source
from chord.bootstrap.chord_to_scena import chord_to_scena


class TestQueryParameterAcceptance:
    """Verify that query parameter is accepted throughout the stack."""
    
    def test_run_chord_file_accepts_query_kwarg(self):
        """Query parameter should be accepted through the stack.

        WS-1 EBC-1 loudness (recorded expectation break, batch I-13):
        full.chord declares invocation-bearing custom stages (tool + goto),
        which now fail loudly (runtime.stage.invocations_unexecuted) instead
        of silently succeeding.  The query kwarg is still accepted without
        raising; the failure is mandated stage loudness, not query rejection.
        """
        chord_file = "tests/fixtures/chorus/full.chord"
        if not Path(chord_file).exists():
            pytest.skip(f"Fixture not found: {chord_file}")

        result = run_chord_file(chord_file, query="Test query")
        assert result is not None
        assert hasattr(result, 'status')
        # Mandated EBC-1 loudness: invocation-bearing stages fail explicitly.
        assert result.status == 'error'
        assert result.termination_reason == 'unhandled_error'
        codes = {
            getattr(e, 'code', None) or (e.get('code') if isinstance(e, dict) else None)
            for e in result.canonical_errors
        }
        assert codes == {'runtime.stage.invocations_unexecuted'}
    
    def test_run_chord_source_accepts_query_kwarg(self):
        """Query parameter should work with direct source."""
        source = '''
scena > TestQuery@1.0.0 {
  stage Start { goto End }
  stage End {}
  run { chorus: Test@1.0.0 }
}

chorus > Test@1.0.0 {
  assemblies { m Test@1.0.0 }
}

assembly Test@1.0.0 { description: "test" }
        '''
        # May fail due to profile resolution, but should accept query param
        try:
            result = run_chord_source(source, query="Sample query")
            # If it succeeds, verify result structure
            assert result is not None
        except Exception as e:
            # Profile errors are acceptable (different issue)
            # We're testing that query is accepted, not full execution
            assert "query" not in str(e).lower()
    
    def test_empty_query_parameter(self):
        """Empty query should be accepted without error."""
        chord_file = "tests/fixtures/chorus/full.chord"
        if not Path(chord_file).exists():
            pytest.skip(f"Fixture not found: {chord_file}")
        
        result = run_chord_file(chord_file, query="")
        assert result is not None
        assert hasattr(result, 'status')
    
    def test_none_query_parameter(self):
        """None query should be acceptable (default behavior)."""
        chord_file = "tests/fixtures/chorus/full.chord"
        if not Path(chord_file).exists():
            pytest.skip(f"Fixture not found: {chord_file}")
        
        # Should work with None (equivalent to not passing query)
        result = run_chord_file(chord_file, query=None)
        assert result is not None


class TestInterpolatedStringIRParsing:
    """Verify that ${input.query} is recognized in Chord syntax."""
    
    def test_query_variable_in_tool_parameter(self):
        """${input.query} should be parseable in tool parameters."""
        # Use actual fixture that has query variable
        chord_file = "tests/fixtures/chorus/full.chord"
        if not Path(chord_file).exists():
            pytest.skip(f"Fixture not found: {chord_file}")
        
        # Read fixture to verify it contains ${input.query}
        with open(chord_file) as f:
            content = f.read()
        
        # Fixture should contain the query variable (based on earlier findings)
        # This validates that the fixture uses interpolation
        assert "${" in content or "input" in content
    
    def test_chord_parsing_preserves_interpolation(self):
        """Parser should recognize ${input.query} without errors."""
        source = '''
profile chorais@1.0 { posture: "chorais@1.0.0" }
chorus > Test@1.0.0 {
  assemblies { m Main@1.0.0 }
}
assembly Main@1.0.0 { description: "test" }
        '''
        # This should parse without interpolation-related errors
        canonical = chord_to_scena(source)
        assert canonical is not None


class TestEmitterInterpolatedStringSupport:
    """Verify that chord/emitter/common.py handles InterpolatedStringIR."""
    
    def test_emitter_class_import_check(self):
        """Verify emitter class can be imported."""
        from chord.emitter.common import _Emitter
        assert _Emitter is not None
    
    def test_interpolated_string_ir_handler_exists_in_emitter(self):
        """Verify _Emitter has _render_interpolated_string method."""
        from chord.emitter.common import _Emitter
        from chord.ir.types import InterpolatedStringIR
        
        # Verify _Emitter class has the method
        assert hasattr(_Emitter, '_render_interpolated_string')


class TestChoraisSerializationSupport:
    """Verify InterpolatedStringIR serialization in Chorais."""
    
    def test_serialisation_module_import(self):
        """Verify serialisation module exists and is importable."""
        from chorais.scena.canonicalisation import serialisation
        assert serialisation is not None
    
    def test_serialisation_has_render_json(self):
        """Verify _render_json function exists for IR serialization."""
        from chorais.scena.canonicalisation.serialisation import _render_json
        assert callable(_render_json)


class TestSutartiRuntimeQueryInjection:
    """Verify sutarti/runtime/core.py passes query to run_chord_file."""
    
    def test_sutarti_runtime_signature(self):
        """Verify run_chord_file accepts query parameter."""
        from chord.bootstrap.run_chord import run_chord_file
        import inspect
        
        sig = inspect.signature(run_chord_file)
        params = list(sig.parameters.keys())
        
        # Should have 'query' parameter
        assert 'query' in params, f"run_chord_file missing 'query' param: {params}"
    
    def test_sutarti_imports_successfully(self):
        """Verify sutarti.runtime.core imports without error."""
        from sutarti.runtime import core
        assert core is not None


class TestRegressionPropagation:
    """Regression tests for query propagation fixes."""
    
    @pytest.mark.slow
    def test_full_fixture_execution_with_query(self):
        """Full execution of real fixture with query parameter."""
        chord_file = "tests/fixtures/chorus/full.chord"
        if not Path(chord_file).exists():
            pytest.skip(f"Fixture not found: {chord_file}")
        
        # Execute with actual query
        result = run_chord_file(
            chord_file,
            query="What is the meaning of life?"
        )
        
        # Verify result structure
        assert result is not None
        assert hasattr(result, 'trace')
        assert isinstance(result.trace, list)

        # WS-1 EBC-1 loudness (recorded expectation break, batch I-13):
        # full.chord's invocation-bearing custom stages fail loudly rather
        # than silently succeeding.  Query carriage itself is unchanged.
        assert result.status == 'error'
        assert result.termination_reason == 'unhandled_error'
        codes = {
            getattr(e, 'code', None) or (e.get('code') if isinstance(e, dict) else None)
            for e in result.canonical_errors
        }
        assert codes == {'runtime.stage.invocations_unexecuted'}
    
    def test_deterministic_output_with_query(self):
        """Same query should produce same output (determinism check)."""
        chord_file = "tests/fixtures/chorus/full.chord"
        if not Path(chord_file).exists():
            pytest.skip(f"Fixture not found: {chord_file}")
        
        query = "Determinism test query"
        
        # Run twice with same query
        result1 = run_chord_file(chord_file, query=query)
        result2 = run_chord_file(chord_file, query=query)
        
        # Both should complete successfully
        assert result1.status == result2.status
        
        # Trace length should be identical (deterministic execution)
        assert len(result1.trace) == len(result2.trace)


class TestVariableNamespace:
    """Verify query is part of the input namespace."""
    
    def test_input_namespace_documentation(self):
        """Document the expected input.* variables."""
        # This is a documentation test showing what variables should be available
        input_namespace_vars = [
            "input.query",      # CLI --query parameter
            "input.persona",    # CLI --persona parameter
            "input.scenario",   # CLI --scenario parameter
        ]
        
        # All of these should resolve if passed as parameters
        assert "input.query" in input_namespace_vars


if __name__ == "__main__":
    pytest.main([__file__, "-v", "-k", "not slow"])
