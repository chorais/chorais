import json
import traceback
from chord.parser import parse_chord_text

with open('test_inheritance.chord', 'r') as f:
    source = f.read()

try:
    ast = parse_chord_text(source)
    print("Parsing successful.")
    
    # ast is a dict returned by parse_chord_text
    # Usually it's {'type': 'file', 'declarations': [...]}
    declarations = ast.get('declarations', [])
    
    scenas = [node for node in declarations if node.get('type') == 'scena']
    assemblies = [node for node in declarations if node.get('type') == 'assembly']
    
    child_scena = next((s for s in scenas if s['name']['name'] == 'ChildFlow'), None)
    child_assembly = next((a for a in assemblies if a['name']['name'] == 'ChildAssembly'), None)
    
    print(f"Child Scena extends: {child_scena.get('extends')}")
    print(f"Child Assembly extends: {child_assembly.get('extends')}")
    
except Exception as e:
    print(f"Parsing failed: {e}")
    traceback.print_exc()
