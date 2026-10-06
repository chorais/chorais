import re

with open('scripts/generate_chord_g4_from_spec.py', 'r') as f:
    content = f.read()

# Patch identityField
content = re.sub(
    r'identityField\n    : IDENTITY \(COLON\)\? mapValue',
    r'identityField\n    : IDENTITY (COLON)? value',
    content
)

with open('scripts/generate_chord_g4_from_spec.py', 'w') as f:
    f.write(content)
