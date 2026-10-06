import re

with open('scripts/generate_chord_g4_from_spec.py', 'r') as f:
    generator = f.read()

generator = re.sub(
    r'assemblyNodesField\n    : NODES COLON nodesBlock',
    r'assemblyNodesField\n    : NODES (COLON)? nodesBlock',
    generator
)

with open('scripts/generate_chord_g4_from_spec.py', 'w') as f:
    f.write(generator)
