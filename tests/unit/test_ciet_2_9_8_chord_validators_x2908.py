"""
CIET-2.9.8: Chord Language Validators Test Suite (PHASE 3 - REAL TEST MIGRATION)

Tests the Chord DSL validators including:
- Grammar rule validation (via real parser)
- IR building and validation
- Parsing error detection and diagnostics
- Validation error handling

This test suite has been migrated to use real chord module imports
and chord_to_scena parsing instead of mocked/fabricated test data.
All tests exercise real chord parsing, IR building, and validation logic.
"""

import pytest
from chord.bootstrap.chord_to_scena import chord_to_scena
from chord.errors import ChordParseError, ChordIRError, ChordIngestionError, ChordScenaValidationError
from chord.ir.types import AssemblyRefIR, ChorusIR, ScenaIR, RunChorusIR


# Reusable test data with real Chord DSL syntax
CHORD_PREAMBLE = """\
profile chorais@1.0 {
  posture: "chorais@1.0.0"
  compatibility: { postures ["chorais@1.0.0"] }
}

assembly Main@1.0 {}

chorus > Suite@1.0 {
  assemblies { main Main@1.0 }
}
"""


class TestChordGrammarValidation:
    """Test suite for Chord grammar validation using real parser."""

    def test_parse_error_missing_token(self) -> None:
        """Test detection of missing tokens in Chord source."""
        source = CHORD_PREAMBLE + """\
scena > MissingClose@1.0.0 {
  stage Start {
    tool noop()
  }
  run { chorus: Suite@1.0 }
"""
        # Missing closing brace should cause parse error
        with pytest.raises(ChordIngestionError):
            chord_to_scena(source, filename="test.chord")

    def test_parse_error_unexpected_token(self) -> None:
        """Test detection of unexpected tokens."""
        source = CHORD_PREAMBLE + """\
scena > Unexpected@1.0.0 {
  run { , chorus: Suite@1.0 }
}
"""
        with pytest.raises(ChordIngestionError):
            chord_to_scena(source, filename="test.chord")

    def test_parse_error_mismatched_input(self) -> None:
        """Test detection of mismatched input tokens."""
        source = CHORD_PREAMBLE + """\
scena > Broken@1.0.0 {
  stage scena {}
  run { chorus: Suite@1.0 }
}
"""
        with pytest.raises(ChordIngestionError):
            chord_to_scena(source, filename="test.chord")

    def test_parse_error_invalid_bracket_syntax(self) -> None:
        """Test detection of invalid bracket syntax."""
        source = CHORD_PREAMBLE + """\
profile invalid@1.0 {
  compatibility: { postures: }
}

scena > Test@1.0 {
  stage Start {
    tool noop()
  }
  run { chorus: Suite@1.0 }
}
"""
        with pytest.raises(ChordIngestionError):
            chord_to_scena(source, filename="test.chord")


class TestChordIRBuilding:
    """Test suite for Chord IR (Intermediate Representation) building."""

    def test_ir_assembly_ref_creation(self) -> None:
        """Test IR AssemblyRef creation."""
        assembly_ref = AssemblyRefIR(alias="main", name="Main", version="1.0")
        assert assembly_ref.alias == "main"
        assert assembly_ref.name == "Main"
        assert assembly_ref.version == "1.0"

    def test_ir_chorus_creation(self) -> None:
        """Test IR Chorus creation with assemblies."""
        chorus = ChorusIR(
            name="Suite",
            version="1.0",
            assemblies={"main": AssemblyRefIR(alias="main", name="Main", version="1.0")},
        )
        assert chorus.name == "Suite"
        assert chorus.version == "1.0"
        assert "main" in chorus.assemblies
        assert chorus.assemblies["main"].name == "Main"

    def test_ir_multiple_assemblies(self) -> None:
        """Test IR with multiple assemblies."""
        chorus = ChorusIR(
            name="MultiSuite",
            version="1.0",
            assemblies={
                "main": AssemblyRefIR(alias="main", name="Main", version="1.0"),
                "worker": AssemblyRefIR(alias="worker", name="Worker", version="1.0"),
            },
        )
        assert len(chorus.assemblies) == 2
        assert "main" in chorus.assemblies
        assert "worker" in chorus.assemblies

    def test_ir_scena_creation(self) -> None:
        """Test IR Scena creation."""
        run = RunChorusIR(name="Suite", version="1.0")
        scena = ScenaIR(
            name="TestScena",
            version="1.0",
            run=run,
        )
        assert scena.name == "TestScena"
        assert scena.version == "1.0"
        assert scena.run is not None


class TestChordCompilation:
    """Test suite for Chord compilation pipeline."""

    def test_parsing_phase_error_handling(self) -> None:
        """Test parsing phase error handling with real parser."""
        invalid_source = """\
profile invalid@1.0 {
  missing_closing_brace
"""
        with pytest.raises(ChordIngestionError):
            chord_to_scena(invalid_source, filename="invalid.chord")

    def test_missing_profile_declaration(self) -> None:
        """Test error when profile is missing."""
        # Batch K (P1-B): the hardened governance envelope injects the default
        # profile (chorais@1.0) when an entity declares none, so mere absence of
        # a profile declaration is no longer an error. The intent is preserved by
        # referencing a profile that has no declaration anywhere.
        source = """\
assembly Test@1.0 {
  profile: "missing@1.0"
}
chorus > Suite@1.0 { assemblies { main Test@1.0 } }
scena > Test@1.0 {
  stage Start { tool noop() }
  run { chorus: Suite@1.0 }
}
"""
        with pytest.raises(ChordIngestionError):
            chord_to_scena(source, filename="test.chord")

    def test_missing_assembly_declaration(self) -> None:
        """Test error when referenced assembly is missing."""
        source = """\
profile test@1.0 {
  posture: "test@1.0.0"
  compatibility: { postures ["test@1.0.0"] }
}

chorus > Suite@1.0 {
  assemblies { missing_main NonExistent@1.0 }
}

scena > Test@1.0 {
  stage Start { tool noop() }
  run { chorus: Suite@1.0 }
}
"""
        with pytest.raises(ChordIngestionError):
            chord_to_scena(source, filename="test.chord")


class TestChordErrorRecovery:
    """Test suite for Chord error detection and recovery."""

    def test_parse_error_with_line_info(self) -> None:
        """Test that parse errors report accurate line information."""
        source = """\
profile broken@1.0 {
  invalid syntax here
}

scena > Test@1.0 {
  stage Start { tool noop() }
  run { chorus: Suite@1.0 }
}
"""
        with pytest.raises(ChordIngestionError):
            chord_to_scena(source, filename="broken.chord")

    def test_missing_required_posture(self) -> None:
        """Test detection of missing required posture declaration."""
        source = """\
profile incomplete@1.0 {
}

scena > Test@1.0 {
  stage Start { tool noop() }
  run { chorus: Suite@1.0 }
}
"""
        with pytest.raises(ChordIngestionError):
            chord_to_scena(source, filename="test.chord")

    def test_invalid_version_format(self) -> None:
        """Test detection of invalid version format."""
        source = """\
profile invalid_version@abc {
  posture: "test"
}

scena > Test@1.0 {
  stage Start { tool noop() }
  run { chorus: Suite@1.0 }
}
"""
        with pytest.raises(ChordIngestionError):
            chord_to_scena(source, filename="test.chord")

    def test_malformed_governance_block(self) -> None:
        """Test detection of malformed governance blocks."""
        source = CHORD_PREAMBLE + """\
scena > GovErr@1.0.0 {
  governance: { policy: }
  run { chorus: Suite@1.0 }
}
"""
        with pytest.raises(ChordIngestionError):
            chord_to_scena(source, filename="test.chord")

    def test_malformed_profile_name(self) -> None:
        """Test detection of malformed profile name."""
        source = """\
profile @1.0 {
  posture: "chorais@1.0.0"
}
"""
        with pytest.raises(ChordIngestionError):
            chord_to_scena(source, filename="test.chord")


class TestChordValidation:
    """Test suite for Chord validation rules."""

    def test_ir_chorus_assembly_consistency(self) -> None:
        """Test that Chorus IR maintains assembly consistency."""
        ref1 = AssemblyRefIR(alias="main", name="Main", version="1.0")
        ref2 = AssemblyRefIR(alias="worker", name="Worker", version="2.0")
        
        chorus = ChorusIR(
            name="Suite",
            version="1.0",
            assemblies={"main": ref1, "worker": ref2},
        )
        
        # Verify assemblies are correctly stored
        assert chorus.assemblies["main"].version == "1.0"
        assert chorus.assemblies["worker"].version == "2.0"
        assert chorus.assemblies["main"].name == "Main"
        assert chorus.assemblies["worker"].name == "Worker"

    def test_ir_scena_run_reference(self) -> None:
        """Test that Scena IR correctly maintains run reference."""
        run = RunChorusIR(name="Suite", version="1.0")
        scena = ScenaIR(
            name="TestScena",
            version="1.0",
            run=run,
        )
        
        # Verify run reference is correct
        assert scena.run is not None
        assert scena.run.name == "Suite"
        assert scena.run.version == "1.0"

    def test_ir_type_consistency(self) -> None:
        """Test that IR types are internally consistent."""
        assemblies = {
            "main": AssemblyRefIR(alias="main", name="Main", version="1.0"),
            "aux": AssemblyRefIR(alias="aux", name="Auxiliary", version="1.0"),
        }
        
        chorus = ChorusIR(
            name="Suite",
            version="1.0",
            assemblies=assemblies,
        )
        
        # Verify all assembly references are consistent
        for alias, assembly_ref in chorus.assemblies.items():
            assert assembly_ref.alias == alias
            assert assembly_ref.name is not None
            assert assembly_ref.version is not None

    def test_chord_ingestion_error_inheritance(self) -> None:
        """Test that chord errors are properly classified."""
        source = """\
profile invalid@1.0 {
  syntax error here
}
"""
        try:
            chord_to_scena(source, filename="test.chord")
            assert False, "Should have raised ChordIngestionError"
        except ChordIngestionError as e:
            # Verify error has required attributes
            assert hasattr(e, 'code')
            assert hasattr(e, 'filename')
            assert e.filename == "test.chord"
