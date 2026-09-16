#!/usr/bin/env python3
"""
Compare spec/chord.ebnf with the hardcoded grammar in generate_chord_g4_from_spec.py
"""

import re
from pathlib import Path

spec_path = Path("/home/calum/dev/chorais/spec/chord.ebnf")
spec_content = spec_path.read_text()

gen_path = Path("/home/calum/dev/chorais/scripts/generate_chord_g4_from_spec.py")
gen_content = gen_path.read_text()

# Extract hardcoded grammar from generator
# Find the line with 'grammar_text = r"""'
start_marker = 'grammar_text = r"""'
start_idx = gen_content.find(start_marker)
if start_idx == -1:
    print("ERROR: Could not find grammar_text assignment")
    exit(1)

start_idx += len(start_marker)
end_idx = gen_content.find('"""', start_idx)
hardcoded_grammar = gen_content[start_idx:end_idx]

# Extract EBNF rules
# Search for pattern like: ScenaEntryStageField ::= ...
ebnf_rules = {}
spec_lines = spec_content.split('\n')
for i, line in enumerate(spec_lines):
    # Look for rule definitions
    if ' ::= ' in line:
        match = re.match(r'^(\w+)\s+::=', line)
        if match:
            rule_name = match.group(1)
            ebnf_rules[rule_name] = i + 1  # 1-indexed line

# Extract ANTLR rules from hardcoded grammar
# Search for pattern like: scenaEntryStageField : ...
antlr_rules = {}
grammar_lines = hardcoded_grammar.split('\n')
for i, line in enumerate(grammar_lines):
    # Skip whitespace-only lines and comments
    stripped = line.strip()
    if not stripped or stripped.startswith('//'):
        continue
    # Look for rule definitions (may have leading whitespace, starts with lowercase, has colon)
    match = re.match(r'^\s*([a-z]\w*)\s*:', line)
    if match:
        rule_name = match.group(1)
        antlr_rules[rule_name] = i

# Key comparison points
key_sections = [
    ('ScenaEntryStageField', 'scenaEntryStageField'),
    ('ScenaRunBlock', 'scenaRunBlock'),
    ('ScenaStageDecl', 'scenaStageDecl'),
    ('ScenaUsesField', 'scenaUsesField'),
    ('ScenaMetadataBlock', 'scenaMetadataBlock'),
    ('ScenaGovernanceBlock', 'scenaGovernanceBlock'),
    ('ScenaCompatibilityBlock', 'scenaCompatibilityBlock'),
    ('ScenaResourcesBlock', 'scenaResourcesBlock'),
    ('ScenaProvidersBlock', 'scenaProvidersBlock'),
]

print("="*70)
print("SPEC/CHORD.EBNF vs GENERATOR HARDCODED GRAMMAR COMPARISON")
print("="*70)
print()

print("EBNF Rules found:", len(ebnf_rules))
print("ANTLR Rules found:", len(antlr_rules))
print()

print("Key Scena-related rules check:")
print("-" * 70)
for ebnf_name, antlr_name in key_sections:
    ebnf_exists = ebnf_name in ebnf_rules
    antlr_exists = antlr_name in antlr_rules
    status = "✓" if (ebnf_exists and antlr_exists) else "✗"
    print(f"{status} {ebnf_name:30} | {antlr_name:30}")
    if ebnf_exists:
        print(f"    EBNF:  line {ebnf_rules[ebnf_name]}")
    if antlr_exists:
        print(f"    ANTLR: offset {antlr_rules[antlr_name]}")
    if ebnf_exists != antlr_exists:
        print(f"    WARNING: Missing from {'ANTLR' if ebnf_exists else 'EBNF'}")

print()
print("Entry stage field specific check:")
print("-" * 70)

# Find entry_stage in both
for rule_name, line_num in ebnf_rules.items():
    if 'entryStage' in rule_name.lower() or 'entry_stage' in spec_lines[line_num - 1].lower():
        print(f"EBNF {rule_name} (line {line_num}):")
        print(f"  {spec_lines[line_num - 1]}")

for rule_name, offset in antlr_rules.items():
    line = grammar_lines[offset].strip()
    if 'entry_stage' in line.lower() or 'entryStage' in rule_name:
        print(f"ANTLR {rule_name}:")
        print(f"  {line}")

# Show what's in each that's not in the other
print()
print("EBNF rules not in ANTLR (sample of 10):")
print("-" * 70)
missing_in_antlr = []
for ebnf_name in sorted(ebnf_rules.keys()):
    antlr_name = ebnf_name[0].lower() + ebnf_name[1:]
    if antlr_name not in antlr_rules and ebnf_name not in antlr_rules:
        missing_in_antlr.append((ebnf_name, ebnf_rules[ebnf_name]))

for ebnf_name, line_num in missing_in_antlr[:10]:
    print(f"  {ebnf_name:30} (spec line {line_num})")

if len(missing_in_antlr) > 10:
    print(f"  ... and {len(missing_in_antlr) - 10} more")

print()
print("ANTLR rules not in EBNF (sample of 10):")
print("-" * 70)
missing_in_ebnf = []
for antlr_name in sorted(antlr_rules.keys()):
    ebnf_name = antlr_name[0].upper() + antlr_name[1:]
    if ebnf_name not in ebnf_rules and antlr_name not in ebnf_rules:
        missing_in_ebnf.append(antlr_name)

for antlr_name in missing_in_ebnf[:10]:
    print(f"  {antlr_name}")

if len(missing_in_ebnf) > 10:
    print(f"  ... and {len(missing_in_ebnf) - 10} more")
