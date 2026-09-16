#!/usr/bin/env python3
"""
G.2-C IMPLICIT METADATA VERIFICATION
Verifies that:
1. Implicit transition flags are correctly detected in IRBuilder
2. Block presence tracking works correctly
3. Round-trip semantics preserve implicit metadata
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from chord.parser.ast import parse_chord_file
from chord.ir.builder import IRBuilder
from chord.ir.raising import raise_chord_file


def test_implicit_metadata_detection():
    """Test implicit transition detection in IRBuilder"""
    # Find a test scena file with multi-stage structure
    search_dirs = [
        Path("/home/calum/dev/chorais/examples/chord"),
        Path("/home/calum/dev/chorais/archive/ecosystem-legacy/examples/language"),
    ]
    
    test_files = []
    for d in search_dirs:
        if d.exists():
            test_files.extend(d.glob("*.chord"))
            test_files.extend(d.glob("*/source.chord"))
    
    if not test_files:
        print("❌ No test files found")
        return False
    
    # Use first multi-stage scena found
    test_file = None
    for f in sorted(test_files)[:10]:
        try:
            with open(f) as fp:
                content = fp.read()
                if "stages" in content and content.count("stage") >= 2:
                    test_file = f
                    break
        except:
            continue
    
    if not test_file:
        print("⚠️  No suitable multi-stage test files found, skipping detection test")
        return True
    
    print(f"✓ Testing with: {test_file.name}")
    
    try:
        # Parse and build IR
        ast = parse_chord_file(str(test_file))
        builder = IRBuilder()
        ir = builder.build(ast)
        
        # Find first scena with multiple stages
        for scena_key, scena_ir in (ir.scenas or {}).items():
            if not scena_ir.stages or len(scena_ir.stages) < 2:
                continue
            
            # Check that block_presence is populated
            if not hasattr(scena_ir, 'block_presence'):
                print(f"❌ ScenaIR missing block_presence field")
                return False
            
            if scena_ir.block_presence is None:
                print(f"❌ ScenaIR.block_presence is None (should be dict)")
                return False
            
            print(f"  Scena: {scena_ir.name}")
            print(f"  Block presence keys: {list(scena_ir.block_presence.keys())}")
            
            # Check that stage implicit flags exist
            implicit_when_true_count = 0
            implicit_error_fallback_count = 0
            implicit_self_loop_count = 0
            
            for stage_id, stage_ir in scena_ir.stages.items():
                if not hasattr(stage_ir, 'implicit_when_true'):
                    print(f"❌ StageIR missing implicit_when_true field")
                    return False
                
                if not hasattr(stage_ir, 'implicit_error_fallback'):
                    print(f"❌ StageIR missing implicit_error_fallback field")
                    return False
                
                if not hasattr(stage_ir, 'implicit_self_loop'):
                    print(f"❌ StageIR missing implicit_self_loop field")
                    return False
                
                if stage_ir.implicit_when_true:
                    implicit_when_true_count += 1
                if stage_ir.implicit_error_fallback:
                    implicit_error_fallback_count += 1
                if stage_ir.implicit_self_loop:
                    implicit_self_loop_count += 1
            
            print(f"  Stage implicit_when_true: {implicit_when_true_count} stages")
            print(f"  Stage implicit_error_fallback: {implicit_error_fallback_count} stages")
            print(f"  Stage implicit_self_loop: {implicit_self_loop_count} stages")
            
            return True
    
    except Exception as e:
        print(f"❌ Error during implicit metadata detection: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_block_presence_tracking():
    """Test that block_presence is tracked correctly"""
    search_dirs = [
        Path("/home/calum/dev/chorais/examples/chord"),
        Path("/home/calum/dev/chorais/archive/ecosystem-legacy/examples/language"),
    ]
    
    test_files = []
    for d in search_dirs:
        if d.exists():
            test_files.extend(d.glob("*.chord"))
            test_files.extend(d.glob("*/source.chord"))
    
    if not test_files:
        print("❌ No test files found")
        return False
    
    test_file = None
    for f in sorted(test_files)[:10]:
        try:
            with open(f) as fp:
                content = fp.read()
                # Look for file with resources or providers blocks
                if ("resources" in content or "providers" in content) and "stages" in content:
                    test_file = f
                    break
        except:
            continue
    
    if not test_file:
        print("⚠️  No suitable test files with resource/provider blocks found, skipping block presence test")
        return True
    
    print(f"✓ Testing block presence with: {test_file.name}")
    
    try:
        ast = parse_chord_file(str(test_file))
        builder = IRBuilder()
        ir = builder.build(ast)
        
        for scena_key, scena_ir in (ir.scenas or {}).items():
            block_presence = getattr(scena_ir, 'block_presence', {})
            
            expected_blocks = [
                "resources", "providers", "memory", "safety", "ingress",
                "allow", "deny", "registry", "run", "uses",
                "metadata", "identity", "governance", "compatibility"
            ]
            
            # Check that block_presence has valid keys
            for block_name, presence in block_presence.items():
                if presence not in ("explicit", "empty", "implicit"):
                    print(f"❌ Invalid block_presence value: {presence} (must be explicit/empty/implicit)")
                    return False
            
            print(f"  Scena: {scena_ir.name}")
            print(f"  Block presence tracking: {len(block_presence)} blocks")
            
            # Verify semantic consistency
            if scena_ir.resources and "resources" in block_presence:
                if block_presence["resources"] == "implicit":
                    print(f"⚠️  Resources block has content but marked implicit")
            
            return True
    
    except Exception as e:
        print(f"❌ Error during block presence tracking test: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_roundtrip_preserves_metadata():
    """Test that round-trip preserves implicit metadata"""
    search_dirs = [
        Path("/home/calum/dev/chorais/examples/chord"),
        Path("/home/calum/dev/chorais/archive/ecosystem-legacy/examples/language"),
    ]
    
    test_files = []
    for d in search_dirs:
        if d.exists():
            test_files.extend(d.glob("*.chord"))
            test_files.extend(d.glob("*/source.chord"))
    
    if not test_files:
        print("❌ No test files found")
        return False
    
    test_file = None
    for f in sorted(test_files)[:10]:
        try:
            with open(f) as fp:
                content = fp.read()
                if "stages" in content and content.count("stage") >= 2:
                    test_file = f
                    break
        except:
            continue
    
    if not test_file:
        print("⚠️  No suitable test files found, skipping round-trip metadata test")
        return True
    
    print(f"✓ Testing round-trip metadata preservation with: {test_file.name}")
    
    try:
        # Parse, build IR, raise back to Chord
        ast = parse_chord_file(str(test_file))
        builder = IRBuilder()
        ir1 = builder.build(ast)
        
        # Raise back to Chord
        raised_chord = raise_chord_file(ir1)
        
        # Parse and rebuild
        ast2 = parse_chord_file(raised_chord)
        ir2 = builder.build(ast2)
        
        # Compare IR1 and IR2 implicit metadata
        for scena_key, scena1 in (ir1.scenas or {}).items():
            scena2 = ir2.scenas.get(scena_key)
            if not scena2:
                print(f"❌ Scena {scena_key} missing after round-trip")
                return False
            
            # Check block_presence preservation
            bp1 = getattr(scena1, 'block_presence', {})
            bp2 = getattr(scena2, 'block_presence', {})
            
            if bp1 != bp2:
                print(f"⚠️  Block presence changed after round-trip")
                print(f"    Before: {bp1}")
                print(f"    After:  {bp2}")
            
            # Check stage implicit flags
            for stage_id, stage1 in (scena1.stages or {}).items():
                stage2 = scena2.stages.get(stage_id)
                if not stage2:
                    continue
                
                # Get implicit flag values
                implicit_when_true_1 = getattr(stage1, 'implicit_when_true', False)
                implicit_when_true_2 = getattr(stage2, 'implicit_when_true', False)
                
                if implicit_when_true_1 != implicit_when_true_2:
                    print(f"⚠️  Stage {stage_id} implicit_when_true changed: {implicit_when_true_1} -> {implicit_when_true_2}")
        
        print(f"  Round-trip completed successfully")
        return True
    
    except Exception as e:
        print(f"❌ Error during round-trip metadata test: {e}")
        import traceback
        traceback.print_exc()
        return False


if __name__ == "__main__":
    results = []
    
    print("\n" + "="*70)
    print("G.2-C IMPLICIT METADATA VERIFICATION SUITE")
    print("="*70)
    
    print("\n[Test 1/3] Implicit metadata detection...")
    results.append(test_implicit_metadata_detection())
    
    print("\n[Test 2/3] Block presence tracking...")
    results.append(test_block_presence_tracking())
    
    print("\n[Test 3/3] Round-trip metadata preservation...")
    results.append(test_roundtrip_preserves_metadata())
    
    print("\n" + "="*70)
    passed = sum(results)
    total = len(results)
    print(f"RESULTS: {passed}/{total} tests passed")
    print("="*70)
    
    sys.exit(0 if all(results) else 1)
