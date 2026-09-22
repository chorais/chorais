#!/usr/bin/env python3
"""
G.3 PARALLEL ACTIONS, PARALLEL STAGES, WAIT LISTS, AGGREGATE TEST SUITE

Tests G.3 semantic implementation:
  - Parallel actions (> parallel { invocations })
  - Parallel stages (stage > parallel)
  - Wait lists (stage > wait A, B, C)
  - Aggregate semantics (> aggregate)

All tests validate:
  1. Lowering: Chord → AST → IR (extraction of qualifiers into StageIR fields)
  2. Raising: IR → Chord (reconstruction with > syntax)
  3. Round-trip: Chord → IR → Chord (semantic equivalence)
  4. Backward compatibility: existing tests still pass
"""

import sys
from pathlib import Path
import tempfile

sys.path.insert(0, str(Path(__file__).parent.parent))

import pytest
from chord.parser.ast import parse_chord_file
from chord.ir.builder import IRBuilder
from chord.ir.raising import raise_chord_file


def _parse_chord_string(chord_source: str) -> dict:
    """Helper: Parse Chord source string (write to temp file first)."""
    with tempfile.NamedTemporaryFile(mode='w', suffix='.chord', delete=False) as f:
        f.write(chord_source)
        temp_path = f.name
    
    try:
        return parse_chord_file(temp_path)
    finally:
        Path(temp_path).unlink(missing_ok=True)


def _find_stage_by_name(scena_ir, stage_name: str):
    """Helper: Find a stage by name (handles normalized IDs)."""
    stage_name_lower = stage_name.lower()
    for stage_id, stage in scena_ir.stages.items():
        if stage.name.lower() == stage_name_lower:
            return stage
    return None


class TestParallelActions:
    """Tests for > parallel { invocations } syntax."""
    
    def test_single_parallel_action(self) -> None:
        """Single invocation in parallel block."""
        chord_source = """
        scena > TestParallelSingle@1.0 {
          stage A > parallel { tool X }
          entry_stage: A
        }
        """
        ast = _parse_chord_string(chord_source)
        builder = IRBuilder()
        ir = builder.build_file_ir(ast)
        
        # Verify lowering
        scena_ir = ir.scenas.get("TestParallelSingle@1.0")
        assert scena_ir is not None, f"Scena not found. Available: {ir.scenas.keys()}"
        stage_a = _find_stage_by_name(scena_ir, "A")
        assert stage_a is not None, f"Stage A not found. Available: {list(scena_ir.stages.keys())}"
        assert stage_a.parallel_mode is True
        assert len(stage_a.parallel_actions) == 1
        # J.3 (4B.3): target is the provider canonical ID; dsl_name is the DSL surface name.
        assert stage_a.parallel_actions[0].target == "x"
        assert stage_a.parallel_actions[0].dsl_name == "X"
        assert len(stage_a.invocations) == 0  # Regular invocations empty
    
    def test_multiple_parallel_actions(self) -> None:
        """Multiple invocations in parallel block."""
        chord_source = """
        scena > TestParallelMulti@1.0 {
          stage A > parallel {
            tool X
            tool Y
            tool Z
          }
          entry_stage: A
        }
        """
        ast = _parse_chord_string(chord_source)
        builder = IRBuilder()
        ir = builder.build_file_ir(ast)
        
        scena_ir = ir.scenas.get("TestParallelMulti@1.0")
        assert scena_ir is not None
        stage_a = _find_stage_by_name(scena_ir, "A")
        assert stage_a is not None
        assert stage_a.parallel_mode is True
        assert len(stage_a.parallel_actions) == 3
        assert [inv.dsl_name for inv in stage_a.parallel_actions] == ["X", "Y", "Z"]
        assert [inv.target for inv in stage_a.parallel_actions] == ["x", "y", "z"]
    
    def test_parallel_with_transitions(self) -> None:
        """Parallel actions with explicit transitions."""
        chord_source = """
        scena > TestParallelTransitions@1.0 {
          stage A > parallel { tool X }
          stage B {}
          entry_stage: A
        }
        """
        ast = _parse_chord_string(chord_source)
        builder = IRBuilder()
        ir = builder.build_file_ir(ast)
        
        scena_ir = ir.scenas.get("TestParallelTransitions@1.0")
        assert scena_ir is not None
        stage_a = _find_stage_by_name(scena_ir, "A")
        assert stage_a is not None
        assert stage_a.parallel_mode is True
        assert len(stage_a.parallel_actions) == 1
        # Transitions may be implicit or explicit depending on stage B being next
        assert stage_a is not None


class TestParallelStages:
    """Tests for > parallel qualifier on stage."""
    
    def test_single_parallel_stage(self) -> None:
        """Single stage marked as parallel."""
        chord_source = """
        scena > TestParallelStage@1.0 {
          stage PersonaA > parallel {}
          entry_stage: PersonaA
        }
        """
        ast = _parse_chord_string(chord_source)
        builder = IRBuilder()
        ir = builder.build_file_ir(ast)
        
        scena_ir = ir.scenas.get("TestParallelStage@1.0")
        assert scena_ir is not None
        persona_a = _find_stage_by_name(scena_ir, "PersonaA")
        assert persona_a is not None
        assert persona_a.parallel_mode is True
        assert len(persona_a.parallel_actions) == 0  # No invocations in block
        assert len(persona_a.invocations) == 0  # Regular invocations empty
    
    def test_multiple_parallel_stages(self) -> None:
        """Multiple stages marked as parallel (fan-out)."""
        chord_source = """
        scena > TestMultiParallel@1.0 {
          stage PersonaA > parallel {}
          stage PersonaB > parallel {}
          stage PersonaC > parallel {}
          entry_stage: PersonaA
        }
        """
        ast = _parse_chord_string(chord_source)
        builder = IRBuilder()
        ir = builder.build_file_ir(ast)
        
        scena_ir = ir.scenas.get("TestMultiParallel@1.0")
        assert scena_ir is not None
        assert _find_stage_by_name(scena_ir, "PersonaA").parallel_mode is True
        assert _find_stage_by_name(scena_ir, "PersonaB").parallel_mode is True
        assert _find_stage_by_name(scena_ir, "PersonaC").parallel_mode is True
        assert len(scena_ir.stages) == 3
    
    def test_parallel_stage_with_regular_invocation(self) -> None:
        """Parallel stage can have regular invocations."""
        chord_source = """
        scena > TestParallelWithInv@1.0 {
          stage PersonaA > parallel {
            tool initialize
          }
          entry_stage: PersonaA
        }
        """
        ast = _parse_chord_string(chord_source)
        builder = IRBuilder()
        ir = builder.build_file_ir(ast)
        
        scena_ir = ir.scenas.get("TestParallelWithInv@1.0")
        assert scena_ir is not None
        persona_a = _find_stage_by_name(scena_ir, "PersonaA")
        assert persona_a is not None
        assert persona_a.parallel_mode is True
        assert len(persona_a.parallel_actions) == 1
        assert persona_a.parallel_actions[0].target == "initialize"


class TestWaitLists:
    """Tests for > wait stage_list syntax."""
    
    def test_single_wait_dependency(self) -> None:
        """Wait for single stage."""
        chord_source = """
        scena > TestWaitSingle@1.0 {
          stage PersonaA > parallel {}
          stage Wait1 > wait PersonaA {}
          entry_stage: PersonaA
        }
        """
        ast = _parse_chord_string(chord_source)
        builder = IRBuilder()
        ir = builder.build_file_ir(ast)
        
        scena_ir = ir.scenas.get("TestWaitSingle@1.0")
        assert scena_ir is not None
        wait1 = _find_stage_by_name(scena_ir, "Wait1")
        assert wait1 is not None
        assert wait1.wait_for == ["PersonaA"]
    
    def test_multiple_wait_dependencies(self) -> None:
        """Wait for multiple stages."""
        chord_source = """
        scena > TestWaitMulti@1.0 {
          stage PersonaA > parallel {}
          stage PersonaB > parallel {}
          stage PersonaC > parallel {}
          stage Wait1 > wait PersonaA, PersonaB, PersonaC {}
          entry_stage: PersonaA
        }
        """
        ast = _parse_chord_string(chord_source)
        builder = IRBuilder()
        ir = builder.build_file_ir(ast)
        
        scena_ir = ir.scenas.get("TestWaitMulti@1.0")
        assert scena_ir is not None
        wait1 = _find_stage_by_name(scena_ir, "Wait1")
        assert wait1 is not None
        assert wait1.wait_for == ["PersonaA", "PersonaB", "PersonaC"]
    
    def test_wait_list_ordering_preserved(self) -> None:
        """Wait list order matches Chord syntax."""
        chord_source = """
        scena > TestWaitOrder@1.0 {
          stage A > parallel {}
          stage B > parallel {}
          stage C > parallel {}
          stage WaitABC > wait A, B, C {}
          entry_stage: A
        }
        """
        ast = _parse_chord_string(chord_source)
        builder = IRBuilder()
        ir = builder.build_file_ir(ast)
        
        scena_ir = ir.scenas.get("TestWaitOrder@1.0")
        assert scena_ir is not None
        wait_abc = _find_stage_by_name(scena_ir, "WaitABC")
        assert wait_abc is not None
        # Verify order is A, B, C
        assert wait_abc.wait_for[0] == "A"
        assert wait_abc.wait_for[1] == "B"
        assert wait_abc.wait_for[2] == "C"
    
    def test_wait_with_invocations(self) -> None:
        """Wait stage can have regular invocations."""
        chord_source = """
        scena > TestWaitInv@1.0 {
          stage PersonaA > parallel {}
          stage PersonaB > parallel {}
          stage Wait1 > wait PersonaA, PersonaB {
            tool process_results
          }
          entry_stage: PersonaA
        }
        """
        ast = _parse_chord_string(chord_source)
        builder = IRBuilder()
        ir = builder.build_file_ir(ast)
        
        scena_ir = ir.scenas.get("TestWaitInv@1.0")
        assert scena_ir is not None
        wait1 = _find_stage_by_name(scena_ir, "Wait1")
        assert wait1 is not None
        assert wait1.wait_for == ["PersonaA", "PersonaB"]
        assert len(wait1.invocations) == 1
        assert wait1.invocations[0].target == "process_results"


class TestAggregate:
    """Tests for > aggregate qualifier."""
    
    def test_aggregate_stage(self) -> None:
        """Stage marked as aggregate."""
        chord_source = """
        scena > TestAggregate@1.0 {
          stage PersonaA > parallel {}
          stage PersonaB > parallel {}
          stage AggregateResults > aggregate {}
          entry_stage: PersonaA
        }
        """
        ast = _parse_chord_string(chord_source)
        builder = IRBuilder()
        ir = builder.build_file_ir(ast)
        
        scena_ir = ir.scenas.get("TestAggregate@1.0")
        assert scena_ir is not None
        aggregate = _find_stage_by_name(scena_ir, "AggregateResults")
        assert aggregate is not None
        assert aggregate.aggregate_mode is True
    
    def test_aggregate_with_invocations(self) -> None:
        """Aggregate stage with processing invocations."""
        chord_source = """
        scena > TestAggregateInv@1.0 {
          stage PersonaA > parallel {}
          stage Aggregate > aggregate {
            tool normalize
            tool summarize
          }
          entry_stage: PersonaA
        }
        """
        ast = _parse_chord_string(chord_source)
        builder = IRBuilder()
        ir = builder.build_file_ir(ast)
        
        scena_ir = ir.scenas.get("TestAggregateInv@1.0")
        assert scena_ir is not None
        aggregate = _find_stage_by_name(scena_ir, "Aggregate")
        assert aggregate is not None
        assert aggregate.aggregate_mode is True
        assert len(aggregate.invocations) == 2
        assert aggregate.invocations[0].target == "normalize"
        assert aggregate.invocations[1].target == "summarize"
    
    def test_aggregate_stores_results_dict(self) -> None:
        """Aggregate collects results from preceding stages."""
        chord_source = """
        scena > TestAggregateDict@1.0 {
          stage StageX > parallel {}
          stage StageY > parallel {}
          stage Results > aggregate {}
          entry_stage: StageX
        }
        """
        ast = _parse_chord_string(chord_source)
        builder = IRBuilder()
        ir = builder.build_file_ir(ast)
        
        scena_ir = ir.scenas.get("TestAggregateDict@1.0")
        assert scena_ir is not None
        results = _find_stage_by_name(scena_ir, "Results")
        assert results is not None
        assert results.aggregate_mode is True
        # Runtime will populate dict like { "StageX": {...}, "StageY": {...} }


class TestRoundTrip:
    """Tests for Chord -> IR -> Chord round-trip equivalence."""
    
    def test_roundtrip_parallel_actions(self) -> None:
        """Round-trip: parallel actions preserved."""
        original_chord = """scena > TestRT1@1.0 {
  stage A > parallel {
    tool X
    tool Y
  }
  entry_stage: A
}"""
        ast = _parse_chord_string(original_chord)
        builder = IRBuilder()
        ir = builder.build_file_ir(ast)
        reconstructed = raise_chord_file(ir)
        
        # Parse reconstructed Chord
        ast2 = _parse_chord_string(reconstructed)
        builder2 = IRBuilder()
        ir2 = builder2.build_file_ir(ast2)
        
        # Verify both IRs have same stage structure
        scena_ir = ir.scenas.get("TestRT1@1.0")
        assert scena_ir is not None
        stage_a_1 = _find_stage_by_name(scena_ir, "A")
        assert stage_a_1 is not None
        scena_ir2 = ir2.scenas.get("TestRT1@1.0")
        assert scena_ir2 is not None
        stage_a_2 = _find_stage_by_name(scena_ir2, "A")
        assert stage_a_2 is not None
        assert stage_a_1.parallel_mode == stage_a_2.parallel_mode
        assert len(stage_a_1.parallel_actions) == len(stage_a_2.parallel_actions)
        assert [i.target for i in stage_a_1.parallel_actions] == [i.target for i in stage_a_2.parallel_actions]
    
    def test_roundtrip_parallel_stage(self) -> None:
        """Round-trip: parallel stage preserved."""
        original_chord = """scena > TestRT2@1.0 {
  stage PersonaA > parallel {}
  entry_stage: PersonaA
}"""
        ast = _parse_chord_string(original_chord)
        builder = IRBuilder()
        ir = builder.build_file_ir(ast)
        reconstructed = raise_chord_file(ir)
        
        ast2 = _parse_chord_string(reconstructed)
        builder2 = IRBuilder()
        ir2 = builder2.build_file_ir(ast2)
        
        scena1 = ir.scenas.get("TestRT2@1.0")
        scena2 = ir2.scenas.get("TestRT2@1.0")
        assert scena1 is not None and scena2 is not None
        assert _find_stage_by_name(scena1, "PersonaA").parallel_mode is True
        assert _find_stage_by_name(scena2, "PersonaA").parallel_mode is True
    
    def test_roundtrip_wait_list(self) -> None:
        """Round-trip: wait list preserved."""
        original_chord = """scena > TestRT3@1.0 {
  stage A > parallel {}
  stage B > parallel {}
  stage Wait1 > wait A, B {}
  entry_stage: A
}"""
        ast = _parse_chord_string(original_chord)
        builder = IRBuilder()
        ir = builder.build_file_ir(ast)
        reconstructed = raise_chord_file(ir)
        
        ast2 = _parse_chord_string(reconstructed)
        builder2 = IRBuilder()
        ir2 = builder2.build_file_ir(ast2)
        
        scena1 = ir.scenas.get("TestRT3@1.0")
        scena2 = ir2.scenas.get("TestRT3@1.0")
        assert scena1 is not None and scena2 is not None
        wait1_1 = _find_stage_by_name(scena1, "Wait1")
        assert wait1_1 is not None
        wait1_2 = _find_stage_by_name(scena2, "Wait1")
        assert wait1_2 is not None
        assert wait1_1.wait_for == wait1_2.wait_for
        assert wait1_1.wait_for == ["A", "B"]
    
    def test_roundtrip_aggregate(self) -> None:
        """Round-trip: aggregate preserved."""
        original_chord = """scena > TestRT4@1.0 {
  stage A > parallel {}
  stage Results > aggregate {}
  entry_stage: A
}"""
        ast = _parse_chord_string(original_chord)
        builder = IRBuilder()
        ir = builder.build_file_ir(ast)
        reconstructed = raise_chord_file(ir)
        
        ast2 = _parse_chord_string(reconstructed)
        builder2 = IRBuilder()
        ir2 = builder2.build_file_ir(ast2)
        
        scena1 = ir.scenas.get("TestRT4@1.0")
        scena2 = ir2.scenas.get("TestRT4@1.0")
        assert scena1 is not None and scena2 is not None
        assert _find_stage_by_name(scena1, "Results").aggregate_mode is True
        assert _find_stage_by_name(scena2, "Results").aggregate_mode is True


class TestBackwardCompatibility:
    """Tests ensuring G.3 doesn't break existing functionality."""
    
    def test_stage_without_qualifiers_unchanged(self) -> None:
        """Regular stage (no qualifiers) unaffected."""
        chord_source = """
        scena > TestCompat1@1.0 {
          stage A {
            tool X
          }
          entry_stage: A
        }
        """
        ast = _parse_chord_string(chord_source)
        builder = IRBuilder()
        ir = builder.build_file_ir(ast)
        
        scena_ir = ir.scenas.get("TestCompat1@1.0")
        assert scena_ir is not None
        stage_a = _find_stage_by_name(scena_ir, "A")
        assert stage_a is not None
        assert stage_a.parallel_mode is False
        assert stage_a.wait_for == []
        assert stage_a.aggregate_mode is False
        assert len(stage_a.invocations) == 1
        # J.3 (4B.3): target is the provider canonical ID; dsl_name is the DSL surface name.
        assert stage_a.invocations[0].target == "x"
        assert stage_a.invocations[0].dsl_name == "X"
    
    def test_multiple_stages_no_qualifiers(self) -> None:
        """Multi-stage scena without qualifiers works."""
        chord_source = """
        scena > TestCompat2@1.0 {
          stage A {
            tool X
          }
          stage B {
            tool Y
          }
          stage C {
            tool Z
          }
          entry_stage: A
        }
        """
        ast = _parse_chord_string(chord_source)
        builder = IRBuilder()
        ir = builder.build_file_ir(ast)
        
        scena_ir = ir.scenas.get("TestCompat2@1.0")
        assert scena_ir is not None
        assert len(scena_ir.stages) == 3
        for stage_id, stage in scena_ir.stages.items():
            assert stage.parallel_mode is False
            assert stage.wait_for == []
            assert stage.aggregate_mode is False


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
