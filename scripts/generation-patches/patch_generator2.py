import re

with open('scripts/generate_chord_g4_from_spec.py', 'r') as f:
    content = f.read()

# Patch scenaProviderEntry to accept value instead of mapValue
content = re.sub(
    r'scenaProviderEntry\n    : mapKey COLON mapValue',
    r'scenaProviderEntry\n    : mapKey COLON value',
    content
)

with open('scripts/generate_chord_g4_from_spec.py', 'w') as f:
    f.write(content)
