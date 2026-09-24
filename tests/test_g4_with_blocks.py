"""
Tests for HITL-3 Batch G.4: Aggregate With-Blocks & Deterministic Access Semantics

This module validates with-block syntax, lowering to IR, and round-trip reconstruction.

Test Classes:
- TestWithBlockParsing: AST generation for with-blocks
- TestWithBlockLowering: IR lowering from AST
- TestWithBlockRaising: Chord reconstruction from IR
- TestBackwardCompatibility: Existing G.3 tests still pass

Batch K (P1-B) retrofit note: fixtures were aligned to the hardened grammar
(spec/chord.ebnf ScenaStageDecl — stage qualifiers `> parallel` / `> wait` /
`> aggregate` are declared on the stage line, before the stage body) and to the
current builder API (`IRBuilder.build_file_ir`; stage ids are canonically
normalized, e.g. ``a__0``, while ``StageIR.name`` keeps the source name).
"""

import sys
from pathlib import Path
import tempfile

sys.path.insert(0, str(Path(__file__).parent.parent))

import pytest
from chord.parser.ast import parse_chord_file
from chord.ir.builder import IRBuilder
from chord.ir.raising import raise_chord_file, raise_scena_to_chord
from chord.ir.types import StageIR, WithBlockIR, InvocationIR


def _parse_chord_string(chord_source: str) -> dict:
    """Helper: Parse Chord source string (write to temp file first)."""
    with tempfile.NamedTemporaryFile(mode='w', suffix='.chord', delete=False) as f:
        f.write(chord_source)
        temp_path = f.name

    try:
        return parse_chord_file(temp_path)
    finally:
        Path(temp_path).unlink(missing_ok=True)


def _extract_stages(ast: dict) -> dict:
    """Helper: Extract scena stages from a chord_file AST, keyed by source name.

    The hardened AST nests stages under declarations -> scena -> body -> stages
    (a list); the pre-hardening top-level ``ast["stages"]`` map no longer exists.
    """
    stages: dict = {}
    for decl in ast.get("declarations", []):
        if not isinstance(decl, dict) or decl.get("type") != "scena":
            continue
        for section in decl.get("body", []):
            if not isinstance(section, dict):
                continue
            for stage in section.get("stages", []) or []:
                if isinstance(stage, dict) and stage.get("name"):
                    stages[stage["name"]] = stage
    return stages


def _lower_to_scena_ir(ast: dict, scena_name_version: str):
    """Helper: Lower a chord_file AST and fetch the scena IR by name@version."""
    file_ir = IRBuilder().build_file_ir(ast)
    return file_ir.scenas[scena_name_version]


def _find_stage_by_name(scena_ir, stage_name: str):
    """Helper: Find a stage by name (handles normalized IDs)."""
    stage_name_lower = stage_name.lower()
    for stage_id, stage in scena_ir.stages.items():
        if stage.name.lower() == stage_name_lower:
            return stage
    return None


class TestWithBlockParsing:
    """Test parsing of with-block syntax into AST."""

    def test_parse_single_with_block_named_persona(self):
        """Parse with PersonaA { tool X }"""
        source = """scena > TestWithBlockBasic@1.0 {
  stage A {
    with PersonaA {
      tool ToolX
    }
  }
  entry_stage: A
}"""
        ast = _parse_chord_string(source)

        assert ast is not None
        stages = _extract_stages(ast)
        assert "A" in stages

        stage_a = stages["A"]
        assert "with_blocks" in stage_a
        assert len(stage_a["with_blocks"]) == 1

        with_block = stage_a["with_blocks"][0]
        assert with_block["type"] == "with_block"
        assert with_block["target"] == "PersonaA"
        assert len(with_block["invocations"]) == 1
        assert with_block["invocations"][0]["target"] == "ToolX"

    def test_parse_with_block_all(self):
        """Parse with all { tool X tool Y }"""
        source = """scena > TestWithBlockAll@1.0 {
  stage A {
    with all {
      tool ToolX
      tool ToolY
    }
  }
  entry_stage: A
}"""
        ast = _parse_chord_string(source)

        stages = _extract_stages(ast)
        stage_a = stages["A"]
        assert len(stage_a["with_blocks"]) == 1

        with_block = stage_a["with_blocks"][0]
        assert with_block["target"] == "all"
        assert len(with_block["invocations"]) == 2

    def test_parse_multiple_with_blocks(self):
        """Parse multiple with-blocks in single stage"""
        source = """scena > TestMultiWithBlocks@1.0 {
  stage A {
    with PersonaA {
      tool ToolX
    }
    with PersonaB {
      tool ToolY
    }
    with all {
      tool ToolZ
    }
  }
  entry_stage: A
}"""
        ast = _parse_chord_string(source)

        stage_a = _extract_stages(ast)["A"]
        assert len(stage_a["with_blocks"]) == 3

        targets = [block["target"] for block in stage_a["with_blocks"]]
        assert "PersonaA" in targets
        assert "PersonaB" in targets
        assert "all" in targets

    def test_parse_with_block_and_regular_invocations(self):
        """Parse with-block alongside regular invocations"""
        source = """scena > TestMixedInvocations@1.0 {
  stage A {
    tool InitialX
    with PersonaA {
      tool ToolX
    }
    tool FinalY
  }
  entry_stage: A
}"""
        ast = _parse_chord_string(source)

        stage_a = _extract_stages(ast)["A"]
        assert len(stage_a["invocations"]) >= 2  # At least initial and final
        assert len(stage_a["with_blocks"]) == 1


class TestWithBlockLowering:
    """Test lowering of with-blocks from AST to IR."""

    def test_lower_simple_with_block(self):
        """Lower with block to IR"""
        source = """scena > TestLowerSimple@1.0 {
  stage A > aggregate {
    with PersonaA {
      tool ToolX
    }
  }
  entry_stage: A
}"""
        ast = _parse_chord_string(source)

        scena_ir = _lower_to_scena_ir(ast, "TestLowerSimple@1.0")

        stage_ir = _find_stage_by_name(scena_ir, "A")
        assert stage_ir is not None, "stage 'A' should be present in lowered IR"

        # Verify IR has with_blocks
        assert len(stage_ir.with_blocks) == 1

        with_block_ir = stage_ir.with_blocks[0]
        assert with_block_ir.target == "PersonaA"
        assert len(with_block_ir.invocations) == 1
        # J.3: ``dsl_name`` keeps the DSL surface name; ``target`` is the
        # provider-canonical ID derived from it.
        assert with_block_ir.invocations[0].dsl_name == "ToolX"
        assert with_block_ir.invocations[0].target == "tool_x"

    def test_lower_with_block_all_normalized(self):
        """Lower with-block 'all' and verify normalization to '_all'"""
        source = """scena > TestLowerNormalize@1.0 {
  stage A > aggregate {
    with all {
      tool ToolX
    }
  }
  entry_stage: A
}"""
        ast = _parse_chord_string(source)

        scena_ir = _lower_to_scena_ir(ast, "TestLowerNormalize@1.0")

        stage_ir = _find_stage_by_name(scena_ir, "A")
        assert stage_ir is not None, "stage 'A' should be present in lowered IR"
        with_block_ir = stage_ir.with_blocks[0]

        # Should be normalized to "_all" in IR
        assert with_block_ir.target == "_all"

    def test_lower_multiple_with_blocks(self):
        """Lower multiple with-blocks"""
        source = """scena > TestLowerMulti@1.0 {
  stage A > aggregate {
    with PersonaA {
      tool ToolX
    }
    with PersonaB {
      tool ToolY
    }
  }
  entry_stage: A
}"""
        ast = _parse_chord_string(source)

        scena_ir = _lower_to_scena_ir(ast, "TestLowerMulti@1.0")

        stage_ir = _find_stage_by_name(scena_ir, "A")
        assert stage_ir is not None, "stage 'A' should be present in lowered IR"
        assert len(stage_ir.with_blocks) == 2

        targets = [block.target for block in stage_ir.with_blocks]
        assert "PersonaA" in targets
        assert "PersonaB" in targets


class TestWithBlockRaising:
    """Test round-trip reconstruction: IR -> Chord syntax."""

    def test_raise_simple_with_block(self):
        """Reconstruct simple with-block from IR"""
        source = """scena > TestRaiseSimple@1.0 {
  stage A > aggregate {
    with PersonaA {
      tool ToolX
    }
  }
  entry_stage: A
}"""
        ast = _parse_chord_string(source)

        scena_ir = _lower_to_scena_ir(ast, "TestRaiseSimple@1.0")

        # Reconstruct to Chord
        chord_text = raise_scena_to_chord(scena_ir)

        # Verify with-block syntax is present
        assert "with PersonaA {" in chord_text
        assert "tool ToolX" in chord_text

    def test_raise_with_block_all(self):
        """Reconstruct 'all' with-block, de-normalize from '_all'"""
        source = """scena > TestRaiseAll@1.0 {
  stage A > aggregate {
    with all {
      tool ToolX
    }
  }
  entry_stage: A
}"""
        ast = _parse_chord_string(source)

        scena_ir = _lower_to_scena_ir(ast, "TestRaiseAll@1.0")

        chord_text = raise_scena_to_chord(scena_ir)

        # Should be reconstructed as 'all', not '_all'
        assert "with all {" in chord_text

    def test_round_trip_with_block(self):
        """Full round-trip: Chord -> AST -> IR -> Chord"""
        original = """scena > TestRoundTrip@1.0 {
  stage A > aggregate {
    with PersonaA {
      tool ToolX
    }
    with PersonaB {
      tool ToolY
    }
  }
  entry_stage: A
}"""

        # Parse to AST
        ast1 = _parse_chord_string(original)

        # Lower to IR
        scena_ir = _lower_to_scena_ir(ast1, "TestRoundTrip@1.0")

        # Reconstruct to Chord
        reconstructed = raise_scena_to_chord(scena_ir)

        # Verify both with-blocks are present
        assert "with PersonaA {" in reconstructed
        assert "with PersonaB {" in reconstructed

        # Re-parse reconstructed code
        ast2 = _parse_chord_string(reconstructed)
        stage_a2 = _extract_stages(ast2)["A"]

        # Verify round-trip preserved structure
        assert len(stage_a2["with_blocks"]) == 2
        targets2 = [block["target"] for block in stage_a2["with_blocks"]]
        assert "PersonaA" in targets2
        assert "PersonaB" in targets2


class TestBackwardCompatibility:
    """Verify G.3 (parallel, wait, aggregate) still works after G.4 changes."""

    def test_g3_parallel_still_works(self):
        """Verify G.3 parallel qualifier unaffected by G.4"""
        source = """scena > TestParallel@1.0 {
  stage A > parallel {
    tool ToolX
    tool ToolY
  }
  entry_stage: A
}"""
        ast = _parse_chord_string(source)

        scena_ir = _lower_to_scena_ir(ast, "TestParallel@1.0")

        stage_ir = _find_stage_by_name(scena_ir, "A")
        assert stage_ir is not None, "stage 'A' should be present in lowered IR"
        assert stage_ir.parallel_mode is True
        assert len(stage_ir.parallel_actions) == 2

    def test_g3_wait_qualifier_still_works(self):
        """Verify G.3 wait qualifier unaffected by G.4"""
        source = """scena > TestWait@1.0 {
  stage A { }
  stage B > wait A {
    tool ToolX
  }
  entry_stage: A
}"""
        ast = _parse_chord_string(source)

        scena_ir = _lower_to_scena_ir(ast, "TestWait@1.0")

        stage_b = _find_stage_by_name(scena_ir, "B")
        assert stage_b is not None, "stage 'B' should be present in lowered IR"
        assert stage_b.wait_for == ["A"]

    def test_g3_aggregate_mode_still_works(self):
        """Verify G.3 aggregate mode unaffected by G.4"""
        source = """scena > TestAggregate@1.0 {
  stage A > aggregate {
    tool ToolX
    tool ToolY
  }
  entry_stage: A
}"""
        ast = _parse_chord_string(source)

        scena_ir = _lower_to_scena_ir(ast, "TestAggregate@1.0")

        stage_a = _find_stage_by_name(scena_ir, "A")
        assert stage_a is not None, "stage 'A' should be present in lowered IR"
        assert stage_a.aggregate_mode is True


if __name__ == "__main__":
    pytest.main([__file__, "-v"])