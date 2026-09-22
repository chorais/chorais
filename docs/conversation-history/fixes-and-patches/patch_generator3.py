import re

with open('scripts/generate_chord_g4_from_spec.py', 'r') as f:
    content = f.read()

# Patch graphEdge to allow nameWithVersion on both sides
content = re.sub(
    r'graphEdge\n    : mapKey ARROW mapKey',
    r'graphEdge\n    : (mapKey | nameWithVersion) ARROW (mapKey | nameWithVersion)',
    content
)

with open('scripts/generate_chord_g4_from_spec.py', 'w') as f:
    f.write(content)
