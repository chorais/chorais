#!/usr/bin/env python3
"""Check where invocations actually end up."""

from chord.parser.ast import parse_chord_file
from pathlib import Path
import json
import tempfile

chord_source = """
scena > TestDebug@1.0 {
  stage A > parallel { tool X }
  entry_stage: A
}
"""

with tempfile.NamedTemporaryFile(mode='w', suffix='.chord', delete=False) as f:
    f.write(chord_source)
    temp_path = f.name

try:
    print("Parsing...")
    ast = parse_chord_file(temp_path)
    print(f"AST type: {ast.get('type')}")
    print(f"AST has declarations: {'declarations' in ast}")
    
    declarations = ast.get('declarations', [])
    print(f"Declarations: {len(declarations)}")
    
    for i, decl in enumerate(declarations):
        print(f"\nDeclaration {i}:")
        if isinstance(decl, tuple) and len(decl) >= 2:
            decl_type, decl_obj = decl[0], decl[1]
            print(f"  Type: {decl_type}")
            if decl_type == 'scena':
                print(f"  Scena name: {decl_obj.name}")
                print(f"  Has stages: {hasattr(decl_obj, 'stages')}")
                if hasattr(decl_obj, 'stages'):
                    print(f"  Stage count: {len(decl_obj.stages)}")
                    for j, stage in enumerate(decl_obj.stages):
                        print(f"\n  Stage {j}:")
                        stage_dict = stage.to_dict() if hasattr(stage, 'to_dict') else stage
                        print(f"    Name: {stage_dict.get('name')}")
                        print(f"    Qualifier: {stage_dict.get('qualifier')}")
                        print(f"    Invocations: {stage_dict.get('invocations')}")
                        
                        qual = stage_dict.get('qualifier', {})
                        if qual.get('type') == 'parallel':
                            qual_invs = qual.get('invocations', [])
                            body_invs = stage_dict.get('invocations', [])
                            print(f"\n    ANALYSIS:")
                            print(f"      Parallel qualifier invocations: {len(qual_invs)}")
                            print(f"      Stage body invocations: {len(body_invs)}")
                            if len(qual_invs) == 0 and len(body_invs) > 0:
                                print(f"      ^^^ ISSUE: Invocations in body, not in qualifier! ^^^")
        else:
            print(f"  Other: {decl}")
finally:
    Path(temp_path).unlink()

