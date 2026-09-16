#!/usr/bin/env python3
"""Debug the EBNF rule extraction."""

import re
from pathlib import Path

SPEC = Path("/home/calum/dev/chorais/spec/chord.ebnf")

def remove_comments(text: str) -> str:
    """Remove /* */ and // comments from EBNF text."""
    text = re.sub(r'/\*.*?\*/', '', text, flags=re.DOTALL)
    text = re.sub(r'//.*?$', '', text, flags=re.MULTILINE)
    return text

def extract_rules_debug(text: str) -> dict[str, str]:
    """Extract all EBNF rules - debug version."""
    rules = {}
    
    lines = text.split('\n')
    current_rule_lines = []
    
    for line_num, line in enumerate(lines, 1):
        if '::=' in line:
            if current_rule_lines:
                rule_text = ' '.join(current_rule_lines).strip()
                if rule_text:
                    _save_rule_debug(rules, rule_text, line_num)
            current_rule_lines = [line]
        else:
            if current_rule_lines or line.strip():
                current_rule_lines.append(line)
        
        if ';' in line:
            if current_rule_lines:
                rule_text = ' '.join(current_rule_lines).strip()
                if rule_text:
                    _save_rule_debug(rules, rule_text, line_num)
                current_rule_lines = []
    
    if current_rule_lines:
        rule_text = ' '.join(current_rule_lines).strip()
        if rule_text:
            _save_rule_debug(rules, rule_text, len(lines))
    
    return rules

def _save_rule_debug(rules: dict[str, str], rule_text: str, line_num: int) -> None:
    """Parse and save a single rule - debug version."""
    rule_text = rule_text.rstrip(';').strip()
    
    match = re.match(r'^(\w+)\s+::=\s+(.*)', rule_text, re.DOTALL)
    if match:
        rule_name = match.group(1)
        rule_body = match.group(2).strip()
        rule_body = ' '.join(rule_body.split())
        rules[rule_name] = rule_body
        if 'Entry' in rule_name or 'Scena' in rule_name or 'Run' in rule_name:
            print(f"Line {line_num}: {rule_name} -> {rule_body[:80]}")

spec_text = SPEC.read_text()
clean_ebnf = remove_comments(spec_text)
rules = extract_rules_debug(clean_ebnf)

print(f"\nTotal rules: {len(rules)}")

# Check for specific rules
for name in ['ScenaEntryStageField', 'ScenaRunBlock', 'ScenaSection', 'ScenaMemoryBlock']:
    if name in rules:
        print(f"\n{name}:")
        print(f"  {rules[name][:100]}")
    else:
        print(f"\n{name}: NOT FOUND")
