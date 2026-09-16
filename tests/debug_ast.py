#!/usr/bin/env python3
"""Debug script to inspect AST structure"""

import sys
import json
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from chord.parser.ast import parse_chord_file

# Parse a test file
f = Path(__file__).parent / "fixtures" / "scena" / "minimal.chord"
print(f"Parsing: {f}\n")

ast = parse_chord_file(str(f))

if ast:
    print("AST Structure:")
    print(json.dumps(ast, indent=2, default=str)[:2000])
    print("\n\nDeclaration types found:")
    for i, decl in enumerate(ast.get("declarations", [])):
        decl_type = decl.get("type")
        decl_name = decl.get("name", {})
        if isinstance(decl_name, dict):
            name = decl_name.get("name", "N/A")
        else:
            name = str(decl_name)[:50]
        print(f"  [{i}] type={decl_type:20} name={name}")
