#!/usr/bin/env python3
"""Debug scena naming in IRBuilder."""

from chord.parser.ast import parse_chord_file
from chord.ir.builder import IRBuilder
from pathlib import Path
import tempfile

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

with tempfile.NamedTemporaryFile(mode='w', suffix='.chord', delete=False) as f:
    f.write(chord_source)
    temp_path = f.name

try:
    ast = parse_chord_file(temp_path)
    print("AST scena:", ast.get('scena'))
    
    builder = IRBuilder()
    ir = builder.build_file_ir(ast)
    
    print(f"IR scenas keys: {list(ir.scenas.keys())}")
    
    # Try to access the scena
    for key in ir.scenas.keys():
        scena_ir = ir.scenas[key]
        print(f"\nScena: {key}")
        print(f"  Name: {scena_ir.name}")
        print(f"  Stages: {list(scena_ir.stages.keys())}")
        
        stage_a = scena_ir.stages.get("A")
        if stage_a:
            print(f"\n  Stage A:")
            print(f"    parallel_mode: {stage_a.parallel_mode}")
            print(f"    parallel_actions: {len(stage_a.parallel_actions)}")
            if stage_a.parallel_actions:
                targets = [inv.target for inv in stage_a.parallel_actions]
                print(f"    targets: {targets}")
finally:
    Path(temp_path).unlink()
