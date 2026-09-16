"""
G.5 Timeout, Freeze, Continue, Partial Semantics Tests

Tests for timeout/freeze/continue/partial qualifiers on parallel stages.
Validates parsing, lowering (AST→IR), raising (IR→Chord), and round-trip equivalence.

Grammar:
  stage Name > parallel timeout 30s continue { ... }
  stage Name > parallel timeout 10s partial { ... }
  stage Name > parallel timeout 5s freeze { ... }

Specification: HITL-3-Batch-G.5-Timeout-Modes-Semantics.md
"""

from __future__ import annotations

import pytest
from chord.parser.ast import ASTBuilder, ParallelQualifierAST
from chord.ir.builder import IRBuilder
from chord.ir.raising import raise_scena_to_chord
from chord.ir.types import StageIR


def _parse_chord_string(chord_text: str) -> dict:
    """Helper: Parse Chord DSL string to AST."""
    from chord.parser import parse_chord_text
    return parse_chord_text(chord_text)


def _find_stage_by_name(ast: dict, stage_name: str) -> dict | None:
    """Helper: Find stage in AST by name."""
    if ast.get("type") != "chorus" and ast.get("type") != "scena":
        return None
    
    for scena in ast.get("declarations", []):
        if scena.get("type") == "scena":
            for stage in scena.get("stages", []):
                if stage.get("name") == stage_name:
                    return stage
    return None


class TestTimeoutParsing:
    """Test timeout clause parsing from Chord syntax."""
    
    def test_parse_parallel_timeout_continue(self):
        """Parse: stage Name > parallel timeout 30s continue { ... }"""
        chord = """
        scena > TestScena@1.0 {
            stage WorkerA > parallel timeout 30s continue {
                tool AnalyzeData
            }
        }
        """
        ast = _parse_chord_string(chord)
        stage = _find_stage_by_name(ast, "WorkerA")
        
        assert stage is not None, "Stage WorkerA not found in AST"
        qualifier = stage.get("qualifier")
        assert qualifier is not None, "No qualifier found"
        assert qualifier.get("type") == "parallel", f"Expected parallel, got {qualifier.get('type')}"
        assert qualifier.get("timeout_ms") == 30000, f"Expected 30000ms, got {qualifier.get('timeout_ms')}"
        assert qualifier.get("timeout_mode") == "continue", f"Expected 'continue', got {qualifier.get('timeout_mode')}"
    
    def test_parse_parallel_timeout_partial(self):
        """Parse: stage Name > parallel timeout 10s partial { ... }"""
        chord = """
        scena > TestScena@1.0 {
            stage WorkerB > parallel timeout 10s partial {
                tool ProcessData
            }
        }
        """
        ast = _parse_chord_string(chord)
        stage = _find_stage_by_name(ast, "WorkerB")
        
        assert stage is not None
        qualifier = stage.get("qualifier")
        assert qualifier.get("type") == "parallel"
        assert qualifier.get("timeout_ms") == 10000
        assert qualifier.get("timeout_mode") == "partial"
    
    def test_parse_parallel_timeout_freeze(self):
        """Parse: stage Name > parallel timeout 5s freeze { ... }"""
        chord = """
        scena > TestScena@1.0 {
            stage WorkerC > parallel timeout 5s freeze {
                tool QuickCheck
            }
        }
        """
        ast = _parse_chord_string(chord)
        stage = _find_stage_by_name(ast, "WorkerC")
        
        assert stage is not None
        qualifier = stage.get("qualifier")
        assert qualifier.get("type") == "parallel"
        assert qualifier.get("timeout_ms") == 5000
        assert qualifier.get("timeout_mode") == "freeze"
    
    def test_parse_parallel_without_timeout(self):
        """Parse: stage Name > parallel { ... } (no timeout)"""
        chord = """
        scena > TestScena@1.0 {
            stage RegularParallel > parallel {
                tool RegularWork
            }
        }
        """
        ast = _parse_chord_string(chord)
        stage = _find_stage_by_name(ast, "RegularParallel")
        
        assert stage is not None
        qualifier = stage.get("qualifier")
        assert qualifier.get("type") == "parallel"
        assert qualifier.get("timeout_ms") is None
        assert qualifier.get("timeout_mode") is None


class TestTimeoutLowering:
    """Test timeout lowering from AST to IR."""
    
    def test_lower_timeout_continue(self):
        """Lower timeout continue qualifier to IR."""
        chord = """
        scena > LowerTest@1.0 {
            stage TimeoutStage > parallel timeout 25s continue {
                tool DoWork
            }
        }
        """
        ast = _parse_chord_string(chord)
        builder = IRBuilder()
        scena_ir = builder.build_scena(ast)
        
        stage = scena_ir.stages.get("TimeoutStage")
        assert stage is not None, "Stage not found in IR"
        assert stage.parallel_mode is True, "Expected parallel_mode=True"
        assert stage.timeout_ms == 25000, f"Expected 25000ms, got {stage.timeout_ms}"
        assert stage.timeout_mode == "continue", f"Expected 'continue', got {stage.timeout_mode}"
    
    def test_lower_timeout_partial(self):
        """Lower timeout partial qualifier to IR."""
        chord = """
        scena > LowerTest@1.0 {
            stage PartialStage > parallel timeout 15s partial {
                tool PartialWork
            }
        }
        """
        ast = _parse_chord_string(chord)
        builder = IRBuilder()
        scena_ir = builder.build_scena(ast)
        
        stage = scena_ir.stages.get("PartialStage")
        assert stage is not None
        assert stage.parallel_mode is True
        assert stage.timeout_ms == 15000
        assert stage.timeout_mode == "partial"
    
    def test_lower_timeout_freeze(self):
        """Lower timeout freeze qualifier to IR."""
        chord = """
        scena > LowerTest@1.0 {
            stage FreezeStage > parallel timeout 3s freeze {
                tool FreezeWork
            }
        }
        """
        ast = _parse_chord_string(chord)
        builder = IRBuilder()
        scena_ir = builder.build_scena(ast)
        
        stage = scena_ir.stages.get("FreezeStage")
        assert stage is not None
        assert stage.parallel_mode is True
        assert stage.timeout_ms == 3000
        assert stage.timeout_mode == "freeze"
    
    def test_lower_parallel_no_timeout(self):
        """Lower parallel without timeout to IR."""
        chord = """
        scena > LowerTest@1.0 {
            stage NoTimeoutStage > parallel {
                tool Work
            }
        }
        """
        ast = _parse_chord_string(chord)
        builder = IRBuilder()
        scena_ir = builder.build_scena(ast)
        
        stage = scena_ir.stages.get("NoTimeoutStage")
        assert stage is not None
        assert stage.parallel_mode is True
        assert stage.timeout_ms is None
        assert stage.timeout_mode is None


class TestTimeoutRaising:
    """Test timeout raising from IR back to Chord."""
    
    def test_raise_timeout_continue(self):
        """Raise timeout continue from IR to Chord."""
        chord = """
        scena > RaiseTest@1.0 {
            stage ContinueStage > parallel timeout 30s continue {
                tool Work
            }
        }
        """
        ast = _parse_chord_string(chord)
        builder = IRBuilder()
        scena_ir = builder.build_scena(ast)
        
        raised = raise_scena_to_chord(scena_ir)
        
        # Check that timeout clause is present and correct
        assert "timeout 30s continue" in raised, f"Timeout clause not found in raised: {raised}"
    
    def test_raise_timeout_partial(self):
        """Raise timeout partial from IR to Chord."""
        chord = """
        scena > RaiseTest@1.0 {
            stage PartialStage > parallel timeout 10s partial {
                tool Work
            }
        }
        """
        ast = _parse_chord_string(chord)
        builder = IRBuilder()
        scena_ir = builder.build_scena(ast)
        
        raised = raise_scena_to_chord(scena_ir)
        
        assert "timeout 10s partial" in raised, f"Timeout clause not found in raised: {raised}"
    
    def test_raise_timeout_freeze(self):
        """Raise timeout freeze from IR to Chord."""
        chord = """
        scena > RaiseTest@1.0 {
            stage FreezeStage > parallel timeout 5s freeze {
                tool Work
            }
        }
        """
        ast = _parse_chord_string(chord)
        builder = IRBuilder()
        scena_ir = builder.build_scena(ast)
        
        raised = raise_scena_to_chord(scena_ir)
        
        assert "timeout 5s freeze" in raised, f"Timeout clause not found in raised: {raised}"
    
    def test_raise_parallel_no_timeout(self):
        """Raise parallel without timeout from IR to Chord."""
        chord = """
        scena > RaiseTest@1.0 {
            stage NoTimeout > parallel {
                tool Work
            }
        }
        """
        ast = _parse_chord_string(chord)
        builder = IRBuilder()
        scena_ir = builder.build_scena(ast)
        
        raised = raise_scena_to_chord(scena_ir)
        
        # Should have parallel but no timeout
        assert "> parallel {" in raised or "> parallel" in raised, f"Parallel not found: {raised}"
        assert "timeout" not in raised, f"Timeout should not appear: {raised}"


class TestTimeoutRoundTrip:
    """Test full round-trip: Chord → IR → Chord equivalence."""
    
    def test_roundtrip_timeout_continue(self):
        """Round-trip: timeout continue through parse-lower-raise cycle."""
        original = """
        scena > RoundTripTest@1.0 {
            stage TestStage > parallel timeout 20s continue {
                tool DoWork
            }
        }
        """
        
        # Parse and lower
        ast = _parse_chord_string(original)
        builder = IRBuilder()
        scena_ir = builder.build_scena(ast)
        
        # Raise back to Chord
        raised = raise_scena_to_chord(scena_ir)
        
        # Verify timeout is preserved
        assert "timeout 20s continue" in raised
        
        # Re-parse the raised Chord to verify structure
        ast2 = _parse_chord_string(raised)
        builder2 = IRBuilder()
        scena_ir2 = builder2.build_scena(ast2)
        
        # Verify timeout is still there
        stage2 = scena_ir2.stages.get("TestStage")
        assert stage2.timeout_ms == 20000
        assert stage2.timeout_mode == "continue"
    
    def test_roundtrip_timeout_partial(self):
        """Round-trip: timeout partial through parse-lower-raise cycle."""
        original = """
        scena > RoundTripTest@1.0 {
            stage TestStage > parallel timeout 12s partial {
                tool DoWork
            }
        }
        """
        
        ast = _parse_chord_string(original)
        builder = IRBuilder()
        scena_ir = builder.build_scena(ast)
        raised = raise_scena_to_chord(scena_ir)
        
        assert "timeout 12s partial" in raised
        
        ast2 = _parse_chord_string(raised)
        builder2 = IRBuilder()
        scena_ir2 = builder2.build_scena(ast2)
        
        stage2 = scena_ir2.stages.get("TestStage")
        assert stage2.timeout_ms == 12000
        assert stage2.timeout_mode == "partial"
    
    def test_roundtrip_timeout_freeze(self):
        """Round-trip: timeout freeze through parse-lower-raise cycle."""
        original = """
        scena > RoundTripTest@1.0 {
            stage TestStage > parallel timeout 7s freeze {
                tool DoWork
            }
        }
        """
        
        ast = _parse_chord_string(original)
        builder = IRBuilder()
        scena_ir = builder.build_scena(ast)
        raised = raise_scena_to_chord(scena_ir)
        
        assert "timeout 7s freeze" in raised
        
        ast2 = _parse_chord_string(raised)
        builder2 = IRBuilder()
        scena_ir2 = builder2.build_scena(ast2)
        
        stage2 = scena_ir2.stages.get("TestStage")
        assert stage2.timeout_ms == 7000
        assert stage2.timeout_mode == "freeze"


class TestTimeoutBackwardCompatibility:
    """Test backward compatibility: G.3 features still work."""
    
    def test_g3_parallel_without_timeout(self):
        """G.3: Parallel stages without timeout still work."""
        chord = """
        scena > BackCompTest@1.0 {
            stage ParallelStage > parallel {
                tool Work1
                tool Work2
            }
        }
        """
        ast = _parse_chord_string(chord)
        builder = IRBuilder()
        scena_ir = builder.build_scena(ast)
        
        stage = scena_ir.stages.get("ParallelStage")
        assert stage.parallel_mode is True
        assert stage.timeout_ms is None
        assert stage.timeout_mode is None
    
    def test_g3_wait_qualifier_unaffected(self):
        """G.3: Wait qualifier unaffected by G.5."""
        chord = """
        scena > BackCompTest@1.0 {
            stage WaitStage > wait StageA, StageB {
            }
        }
        """
        ast = _parse_chord_string(chord)
        builder = IRBuilder()
        scena_ir = builder.build_scena(ast)
        
        stage = scena_ir.stages.get("WaitStage")
        assert stage.wait_for == ["StageA", "StageB"]
        assert stage.timeout_ms is None
        assert stage.timeout_mode is None
    
    def test_g3_aggregate_qualifier_unaffected(self):
        """G.3: Aggregate qualifier unaffected by G.5."""
        chord = """
        scena > BackCompTest@1.0 {
            stage AggregateStage > aggregate {
            }
        }
        """
        ast = _parse_chord_string(chord)
        builder = IRBuilder()
        scena_ir = builder.build_scena(ast)
        
        stage = scena_ir.stages.get("AggregateStage")
        assert stage.aggregate_mode is True
        assert stage.timeout_ms is None
        assert stage.timeout_mode is None


class TestTimeoutValidation:
    """Test timeout validation and constraints."""
    
    def test_timeout_only_on_parallel(self):
        """Timeout should only appear on parallel stages."""
        # Valid: timeout on parallel
        chord_valid = """
        scena > ValidTest@1.0 {
            stage TimeoutParallel > parallel timeout 10s continue {
                tool Work
            }
        }
        """
        ast = _parse_chord_string(chord_valid)
        builder = IRBuilder()
        scena_ir = builder.build_scena(ast)
        
        stage = scena_ir.stages.get("TimeoutParallel")
        assert stage.timeout_ms == 10000
        assert stage.timeout_mode == "continue"
    
    def test_timeout_modes_are_valid(self):
        """Timeout modes must be continue, partial, or freeze."""
        modes = [
            ("30s continue", "continue"),
            ("20s partial", "partial"),
            ("10s freeze", "freeze"),
        ]
        
        for timeout_clause, expected_mode in modes:
            chord = f"""
            scena > ModeTest@1.0 {{
                stage TestStage > parallel timeout {timeout_clause} {{
                    tool Work
                }}
            }}
            """
            ast = _parse_chord_string(chord)
            builder = IRBuilder()
            scena_ir = builder.build_scena(ast)
            
            stage = scena_ir.stages.get("TestStage")
            assert stage.timeout_mode == expected_mode, f"Expected {expected_mode}"
    
    def test_timeout_milliseconds_conversion(self):
        """Timeout should be converted to milliseconds correctly."""
        test_cases = [
            ("1s", 1000),
            ("5s", 5000),
            ("30s", 30000),
            ("60s", 60000),
        ]
        
        for timeout_str, expected_ms in test_cases:
            chord = f"""
            scena > ConversionTest@1.0 {{
                stage TestStage > parallel timeout {timeout_str} continue {{
                    tool Work
                }}
            }}
            """
            ast = _parse_chord_string(chord)
            builder = IRBuilder()
            scena_ir = builder.build_scena(ast)
            
            stage = scena_ir.stages.get("TestStage")
            assert stage.timeout_ms == expected_ms, f"Expected {expected_ms}ms for {timeout_str}"


# Mark slow tests if any take significant time
@pytest.mark.slow
class TestTimeoutPerformance:
    """Performance tests for timeout parsing/lowering."""
    
    def test_parse_many_timeouts(self):
        """Performance: Parse multiple stages with timeouts."""
        stages_text = "\n".join(
            f"""stage Stage{i} > parallel timeout {10 + i}s continue {{
                tool Work{i}
            }}"""
            for i in range(50)
        )
        
        chord = f"""
        scena > PerfTest@1.0 {{
            {stages_text}
        }}
        """
        
        ast = _parse_chord_string(chord)
        builder = IRBuilder()
        scena_ir = builder.build_scena(ast)
        
        # Verify all stages parsed correctly
        for i in range(50):
            stage = scena_ir.stages.get(f"Stage{i}")
            assert stage is not None
            assert stage.timeout_ms == (10 + i) * 1000
            assert stage.timeout_mode == "continue"
