#!/usr/bin/env python3
import tempfile
from pathlib import Path
from chord.parser.ast import parse_chord_file
import json

chord_source = """
scena > TestParallel@1.0 {
  stage A > parallel { tool X }
  entry_stage: A
}
"""

with tempfile.NamedTemporaryFile(mode='w', suffix='.chord', delete=False) as f:
    f.write(chord_source)
    temp_path = f.name

try:
    ast = parse_chord_file(temp_path)
    # Find stages
    for decl in ast.get('declarations', []):
        if decl.get('type') == 'scena':
            stages = decl.get('stages', [])
            if stages:
                stage0 = stages[0]
                print("Stage 0 structure:")
                print(json.dumps(stage0, indent=2, default=str))
finally:
    Path(temp_path).unlink(missing_ok=True)
