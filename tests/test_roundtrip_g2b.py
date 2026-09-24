#!/usr/bin/env python3
"""
G.2-B Objective D.2: Round-Trip Validation Tests

Test: Chord → AST → IR → Chord → AST → IR
Verify: Semantic equivalence at each layer
"""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent.parent))

from chord.parser.ast import parse_chord_file
from chord.ir.builder import IRBuilder
from chord.ir.raising import raise_chord_file

def roundtrip_file_check(chord_file_path: str, temp_path: Path = Path("/tmp/roundtrip_test.chord")) -> dict:
    """Test roundtrip for a single .chord file"""
    path = Path(chord_file_path)
    
    try:
        # Step 1: Parse original Chord file → AST1
        ast1 = parse_chord_file(str(path))
        
        # Step 2: Lower AST1 → IR1
        builder = IRBuilder()
        ir1 = builder.build_file_ir(ast1)
        
        # Step 3: Raise IR1 → Chord text
        chord_text = raise_chord_file(ir1)
        
        # Step 4: Parse reconstructed Chord → AST2
        # (Need to write to temp file since parser expects a path)
        temp_path.write_text(chord_text)
        ast2 = parse_chord_file(str(temp_path))
        
        # Step 5: Lower AST2 → IR2
        builder2 = IRBuilder()
        ir2 = builder2.build_file_ir(ast2)
        
        # Verification: IR1 and IR2 should be structurally equivalent
        issues = []
        
        # Check scena count
        if len(ir1.scenas) != len(ir2.scenas):
            issues.append(f"Scena count mismatch: {len(ir1.scenas)} vs {len(ir2.scenas)}")
        
        # Check each scena
        for scena_id, scena1 in ir1.scenas.items():
            if scena_id not in ir2.scenas:
                issues.append(f"Scena missing in IR2: {scena_id}")
                continue
            
            scena2 = ir2.scenas[scena_id]
            
            # Check stage count
            if len(scena1.stages) != len(scena2.stages):
                issues.append(
                    f"Stage count mismatch in {scena_id}: "
                    f"{len(scena1.stages)} vs {len(scena2.stages)}"
                )
            
            # Check stages
            for stage_id, stage1 in scena1.stages.items():
                if stage_id not in scena2.stages:
                    issues.append(f"Stage missing in IR2: {stage_id}")
                    continue
                
                stage2 = scena2.stages[stage_id]
                
                # Check invocation count
                if len(stage1.invocations) != len(stage2.invocations):
                    issues.append(
                        f"Invocation count mismatch in {stage_id}: "
                        f"{len(stage1.invocations)} vs {len(stage2.invocations)}"
                    )
                
                # Check transition count
                if len(stage1.transitions) != len(stage2.transitions):
                    issues.append(
                        f"Transition count mismatch in {stage_id}: "
                        f"{len(stage1.transitions)} vs {len(stage2.transitions)}"
                    )
                
                # Check metadata
                if stage1.implicit_next != stage2.implicit_next:
                    issues.append(
                        f"implicit_next mismatch in {stage_id}: "
                        f"{stage1.implicit_next} vs {stage2.implicit_next}"
                    )
                
                if stage1.original_transitions_count != stage2.original_transitions_count:
                    issues.append(
                        f"original_transitions_count mismatch in {stage_id}: "
                        f"{stage1.original_transitions_count} vs {stage2.original_transitions_count}"
                    )
            
            # Check implicit_entry metadata
            if scena1.implicit_entry != scena2.implicit_entry:
                issues.append(
                    f"implicit_entry mismatch in {scena_id}: "
                    f"{scena1.implicit_entry} vs {scena2.implicit_entry}"
                )
        
        return {
            "file": str(path),
            "parse_ok": True,
            "roundtrip_ok": len(issues) == 0,
            "issues": issues,
            "ir1_scenas": len(ir1.scenas),
            "ir2_scenas": len(ir2.scenas),
        }
    
    except Exception as e:
        return {
            "file": str(path),
            "parse_ok": False,
            "roundtrip_ok": False,
            "issues": [str(e)],
            "error": type(e).__name__,
        }


def main():
    # Find all stage-bearing test files (those that failed in original audit)
    stage_testfiles = [
        "tests/fixtures/chorus/full.chord",
        "tests/fixtures/chorus/full_2part.chord",
        "tests/fixtures/chorus/conditional.chord",
        "tests/fixtures/chorus/expansions.chord",
        "tests/fixtures/chorus/governance_metadata_error.chord",
        "tests/fixtures/chorus/invocations.chord",
        "tests/fixtures/chorus/multi_stage.chord",
        "tests/fixtures/chorus/simple.chord",
        "tests/fixtures/chorus/transitions.chord",
        "tests/fixtures/chorus/invalid.chord",
    ]
    
    print("=" * 70)
    print("G.2-B OBJECTIVE D.2: ROUND-TRIP VALIDATION TESTS")
    print("=" * 70)
    print()
    
    passed = 0
    failed = 0
    
    for testfile in stage_testfiles:
        path = Path(testfile)
        if not path.exists():
            continue
        
        result = roundtrip_file_check(testfile)
        
        status = "✓ PASS" if result["roundtrip_ok"] else "✗ FAIL"
        print(f"{status} {path.name}")
        
        if result["roundtrip_ok"]:
            passed += 1
        else:
            failed += 1
            for issue in result["issues"]:
                print(f"       {issue}")
    
    print()
    print("=" * 70)
    print(f"SUMMARY: {passed} passed, {failed} failed")
    print("=" * 70)
    
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())


# pytest-native retrofit (G.2-B): the script driver above is preserved for
# standalone use; under pytest the same corpus is parametrized and asserted.
_ROUNDTRIP_FIXTURES = [
    p
    for p in (
        "tests/fixtures/chorus/full.chord",
        "tests/fixtures/chorus/full_2part.chord",
        "tests/fixtures/chorus/conditional.chord",
        "tests/fixtures/chorus/expansions.chord",
        "tests/fixtures/chorus/governance_metadata_error.chord",
        "tests/fixtures/chorus/invocations.chord",
        "tests/fixtures/chorus/multi_stage.chord",
        "tests/fixtures/chorus/simple.chord",
        "tests/fixtures/chorus/transitions.chord",
        "tests/fixtures/chorus/invalid.chord",
    )
    if Path(p).exists()
]


@pytest.mark.parametrize("chord_file_path", _ROUNDTRIP_FIXTURES)
def test_roundtrip_file(chord_file_path: str, tmp_path: Path) -> None:
    result = roundtrip_file_check(chord_file_path, temp_path=tmp_path / "roundtrip_test.chord")
    assert result["roundtrip_ok"], result["issues"]
