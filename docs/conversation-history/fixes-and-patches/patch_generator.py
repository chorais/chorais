import re

with open('scripts/generate_chord_g4_from_spec.py.backup', 'r') as f:
    content = f.read()

# Patch scenaDecl
content = re.sub(
    r'scenaDecl\n    : SCENA GT nameWithVersion scenaBody',
    r'scenaDecl\n    : SCENA GT nameWithVersion ( EXTENDS nameWithVersion )? scenaBody',
    content
)

# Patch assemblyDecl
content = re.sub(
    r'assemblyDecl\n    : ASSEMBLY nameWithVersion assemblyBody',
    r'assemblyDecl\n    : ASSEMBLY nameWithVersion ( EXTENDS nameWithVersion )? assemblyBody',
    content
)

# Add EXTENDS to lexer tokens without invalid escape sequences
# The backup file already has properly formatted SCENA token.
content = re.sub(
    r'SCENA               : \'scena\' ;',
    r"SCENA               : 'scena' ;\nEXTENDS             : 'extends' ;",
    content
)

with open('scripts/generate_chord_g4_from_spec.py', 'w') as f:
    f.write(content)
