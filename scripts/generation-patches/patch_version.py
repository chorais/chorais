import re

# Update EBNF
with open('spec/chord.ebnf', 'r') as f:
    ebnf = f.read()

ebnf = re.sub(
    r'Version          ::= Digit \{ Digit \| "\." Digit \} ;',
    r'Version          ::= Digit { Digit | "." Digit } | "latest" ;',
    ebnf
)

with open('spec/chord.ebnf', 'w') as f:
    f.write(ebnf)

# Update Generator
with open('scripts/generate_chord_g4_from_spec.py', 'r') as f:
    generator = f.read()

generator = re.sub(
    r'version\n    : NUMBER_LITERAL \(DOT NUMBER_LITERAL\)\*',
    r"version\n    : NUMBER_LITERAL (DOT NUMBER_LITERAL)* | 'latest'",
    generator
)

with open('scripts/generate_chord_g4_from_spec.py', 'w') as f:
    f.write(generator)
