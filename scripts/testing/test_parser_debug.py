#!/usr/bin/env python3
"""Quick test to debug parser on entry_stage fields."""

from chord.parser.ast import parse_chord_file
from pathlib import Path

test_files = [
    "tests/fixtures/scena/conditional.scena.chord",
    "tests/fixtures/scena/multi_stage.chord",
    "tests/golden/full.chord",
]

for test_file in test_files:
    path = Path(test_file)
    if not path.exists():
        continue
    
    print(f"\n{'='*60}")
    print(f"Testing: {test_file}")
    print(f"{'='*60}")
    
    try:
        ast = parse_chord_file(str(path))
        print(f"✓ Parse succeeded")
        
        # Check for scena declarations
        declarations = ast.get("declarations", [])
        for decl in declarations:
            if decl.get("type") == "scena":
                name = decl.get("name", {}).get("name", "?")
                print(f"  Scena: {name}")
                
                # Check body sections
                body = decl.get("body", [])
                for section in body:
                    if isinstance(section, dict):
                        for key in section.keys():
                            if key == "entry_stage":
                                print(f"    ✓ entry_stage field found: {section[key]}")
                            elif key == "stages":
                                stage_list = section[key]
                                if isinstance(stage_list, list):
                                    print(f"    ✓ Found {len(stage_list)} stages")
                                    for stage in stage_list:
                                        if isinstance(stage, dict) and "stage" in stage:
                                            stage_data = stage["stage"]
                                            stage_name = stage_data.get("name", "?")
                                            print(f"      - Stage: {stage_name}")
    except Exception as e:
        print(f"✗ Parse error: {e}")
        import traceback
        traceback.print_exc()
