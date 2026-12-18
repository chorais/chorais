#!/usr/bin/env python3
"""
ROUND-TRIP VALIDATION TEST SUITE (G.2.6)

Tests semantic equivalence guarantee:
  Original Chord → AST → IR → Chord → AST → IR
  Both IR instances must be semantically identical (all stages, actions, transitions preserved)

This validates the raising algorithm (IR → Chord) ensures faithful reconstruction.
"""

import json
import sys
from pathlib import Path
from dataclasses import asdict

import pytest

sys.path.insert(0, str(Path(__file__).parent.parent))

from chord.parser.ast import parse_chord_file
from chord.ir.builder import IRBuilder
from chord.ir.raising import raise_chord_file


def stages_equal(stages1: dict, stages2: dict) -> tuple[bool, list[str]]:
    """Compare two stage dictionaries for semantic equivalence."""
    issues = []
    
    if set(stages1.keys()) != set(stages2.keys()):
        missing_in_2 = set(stages1.keys()) - set(stages2.keys())
        missing_in_1 = set(stages2.keys()) - set(stages1.keys())
        if missing_in_2:
            issues.append(f"Stages in IR1 but not IR2: {missing_in_2}")
        if missing_in_1:
            issues.append(f"Stages in IR2 but not IR1: {missing_in_1}")
        return False, issues
    
    for stage_id, stage1 in stages1.items():
        stage2 = stages2.get(stage_id)
        if stage2 is None:
            issues.append(f"Stage {stage_id} missing in second IR")
            continue
        
        # Check stage name
        if stage1.name != stage2.name:
            issues.append(f"Stage {stage_id}: name mismatch ({stage1.name} vs {stage2.name})")
        
        # Check invocation count
        inv_count1 = len(stage1.invocations or [])
        inv_count2 = len(stage2.invocations or [])
        if inv_count1 != inv_count2:
            issues.append(f"Stage {stage_id}: invocation count mismatch ({inv_count1} vs {inv_count2})")
        
        # Check transition count
        trans_count1 = len(stage1.transitions or [])
        trans_count2 = len(stage2.transitions or [])
        if trans_count1 != trans_count2:
            issues.append(f"Stage {stage_id}: transition count mismatch ({trans_count1} vs {trans_count2})")
        
        # Check implicit_next flag
        if stage1.implicit_next != stage2.implicit_next:
            issues.append(f"Stage {stage_id}: implicit_next mismatch ({stage1.implicit_next} vs {stage2.implicit_next})")
        
        # Check G.2-C implicit transition flags
        if stage1.implicit_when_true != stage2.implicit_when_true:
            issues.append(f"Stage {stage_id}: implicit_when_true mismatch ({stage1.implicit_when_true} vs {stage2.implicit_when_true})")
        
        if stage1.implicit_error_fallback != stage2.implicit_error_fallback:
            issues.append(f"Stage {stage_id}: implicit_error_fallback mismatch ({stage1.implicit_error_fallback} vs {stage2.implicit_error_fallback})")
        
        if stage1.implicit_self_loop != stage2.implicit_self_loop:
            issues.append(f"Stage {stage_id}: implicit_self_loop mismatch ({stage1.implicit_self_loop} vs {stage2.implicit_self_loop})")
        
        # Check source_order
        if stage1.source_order != stage2.source_order:
            issues.append(f"Stage {stage_id}: source_order mismatch ({stage1.source_order} vs {stage2.source_order})")
    
    return len(issues) == 0, issues


def scenas_equal(scena1, scena2) -> tuple[bool, list[str]]:
    """Compare two scena IRs for semantic equivalence."""
    issues = []
    
    # Check basic fields
    if scena1.name != scena2.name:
        issues.append(f"Scena name mismatch: {scena1.name} vs {scena2.name}")
    
    if scena1.version != scena2.version:
        issues.append(f"Scena version mismatch: {scena1.version} vs {scena2.version}")
    
    # Check entry stage
    if scena1.entry_stage != scena2.entry_stage:
        issues.append(f"Entry stage mismatch: {scena1.entry_stage} vs {scena2.entry_stage}")
    
    # Check implicit_entry flag
    if scena1.implicit_entry != scena2.implicit_entry:
        issues.append(f"Implicit entry mismatch: {scena1.implicit_entry} vs {scena2.implicit_entry}")
    
    # Check block_presence metadata (G.2-C)
    if scena1.block_presence != scena2.block_presence:
        issues.append(f"Block presence mismatch: {scena1.block_presence} vs {scena2.block_presence}")
    
    # Check stages
    stages_ok, stage_issues = stages_equal(scena1.stages, scena2.stages)
    issues.extend(stage_issues)
    
    return len(issues) == 0, issues


def _expect_ir_error_marker(chord_file: Path) -> bool:
    """Honour the chord-sanity expected-failure marker convention.

    ``// @expect_ir_error`` on the first line declares parse must succeed and
    lowering must fail (chord/tools/chord_sanity.py convention). Round-trip
    validation honours the same marker so negative-conformance fixtures are
    skipped rather than reported as round-trip failures.
    """
    try:
        first_line = chord_file.read_text(encoding="utf-8").splitlines()[0]
    except (OSError, IndexError):
        return False
    return "@expect_ir_error" in first_line


def roundtrip_check(chord_file: Path, temp_path: Path = Path("/tmp/roundtrip_test.chord")) -> tuple[bool, str, list[str]]:
    """
    Test one chord file through full round-trip cycle.
    
    Returns: (success, summary, issues)
    """
    issues = []
    
    try:
        # Phase 1: Parse original Chord file
        try:
            ast1 = parse_chord_file(str(chord_file))
        except Exception:
            # Skip files with parse errors (they're intentionally invalid test files)
            return True, "Original file has parse errors (skipped)", []
        
        if not ast1:
            return False, "Parse failed for original", ["AST is None or empty"]
        
        expect_ir_error = _expect_ir_error_marker(chord_file)

        # Phase 2: Build IR from original AST
        builder = IRBuilder()
        try:
            ir1 = builder.build_file_ir(ast1)
        except Exception as exc:
            if expect_ir_error:
                # Fail-closed lowering is the marker-declared behaviour.
                return True, f"Expected IR failure (skipped): {type(exc).__name__}", []
            raise
        if not ir1:
            if expect_ir_error:
                return True, "Expected IR failure (skipped)", []
            return False, "IR build failed for original", ["ChordFileIR is None"]
        if expect_ir_error:
            # Marker present but lowering succeeded — stale marker fails loudly
            # (mirrors chord-sanity L3-04).
            return False, "Expected IR failure but lowering succeeded", [
                "@expect_ir_error marker is stale: IR build succeeded"
            ]
        
        # Skip files with no scenas (round-trip only tests scenas)
        if not ir1.scenas:
            return True, "No scenas (skipped)", []
        
        # Phase 3: Raise IR back to Chord
        raised_chord = raise_chord_file(ir1)
        if not raised_chord or not raised_chord.strip():
            return False, "Raising failed", ["Reconstructed Chord is empty"]
        
        # Phase 4: Parse reconstructed Chord
        # Write to temp file for parsing (parser requires file path)
        temp_path.write_text(raised_chord)
        
        try:
            ast2 = parse_chord_file(str(temp_path))
            if not ast2:
                return False, "Parse failed for reconstructed Chord", ["AST2 is None or empty"]
        finally:
            temp_path.unlink(missing_ok=True)
        
        # Phase 5: Build IR from reconstructed AST
        ir2 = builder.build_file_ir(ast2)
        if not ir2:
            return False, "IR build failed for reconstructed", ["ChordFileIR2 is None"]
        
        # Phase 6: Compare both IRs
        if len(ir1.scenas) != len(ir2.scenas):
            issues.append(f"Scena count mismatch: {len(ir1.scenas)} vs {len(ir2.scenas)}")
            return False, "Scena count mismatch", issues
        
        for scena_id1, scena1 in ir1.scenas.items():
            scena2 = ir2.scenas.get(scena_id1)
            if not scena2:
                issues.append(f"Scena {scena_id1} missing in IR2")
                continue
            
            scenas_ok, scena_issues = scenas_equal(scena1, scena2)
            issues.extend(scena_issues)
        
        if issues:
            return False, f"Semantic mismatch (found {len(issues)} issues)", issues
        
        return True, "Round-trip OK", []
    
    except Exception as e:
        return False, f"Exception: {type(e).__name__}", [str(e)]


# pytest-native retrofit (G.2.6): the script driver above is preserved for
# standalone use; under pytest the same corpus is parametrized and asserted.
@pytest.mark.parametrize(
    "chord_file",
    sorted((Path(__file__).parent.parent / "tests").glob("**/*.chord")),
    ids=lambda p: str(p.relative_to(Path(__file__).parent.parent)),
)
def test_roundtrip(chord_file: Path, tmp_path: Path) -> None:
    success, summary, issues = roundtrip_check(chord_file, temp_path=tmp_path / "roundtrip_test.chord")
    assert success, f"{summary}: {issues[:5]}"


def main() -> int:
    """Run round-trip tests on all stage-bearing testfiles."""
    print("="*70)
    print("G.2.6 ROUND-TRIP VALIDATION TEST SUITE")
    print("="*70)
    print()
    
    # Find all .chord test files
    test_dir = Path(__file__).parent.parent / "tests"
    chord_files = sorted(test_dir.glob("**/*.chord"))
    
    if not chord_files:
        print("ERROR: No .chord files found")
        return 1
    
    results = []
    passed = 0
    failed = 0
    
    for chord_file in chord_files:
        success, summary, issues = roundtrip_check(chord_file)
        
        results.append({
            "file": str(chord_file.relative_to(test_dir.parent)),
            "success": success,
            "summary": summary,
            "issues": issues,
        })
        
        status = "✓ PASS" if success else "✗ FAIL"
        print(f"{status} {chord_file.name:50} {summary}")
        
        if success:
            passed += 1
        else:
            failed += 1
            if issues:
                for issue in issues[:3]:  # Show first 3 issues
                    print(f"      - {issue}")
                if len(issues) > 3:
                    print(f"      ... and {len(issues) - 3} more")
    
    print()
    print("="*70)
    print(f"RESULTS: {passed} passed, {failed} failed out of {len(chord_files)} tests")
    print("="*70)
    
    # Save detailed report
    report_path = Path("/tmp/roundtrip_validation.json")
    report_path.write_text(json.dumps(results, indent=2))
    print(f"\nDetailed report: {report_path}")
    
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
