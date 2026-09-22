#!/usr/bin/env python3
"""Reconcile spec/chord.ebnf with scripts/generate_chord_g4_from_spec.py grammar.

This tool compares the two grammar sources and reports any discrepancies,
helping maintain consistency during BATCH-G concurrency semantics additions.

Usage:
  python scripts/reconcile_grammar.py --check       # Report differences
  python scripts/reconcile_grammar.py --extract     # Extract G4 from generator
  python scripts/reconcile_grammar.py --extract-ebnf # Extract rules from EBNF
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from typing import Optional


ROOT = Path(__file__).resolve().parents[1]
SPEC = ROOT / "spec" / "chord.ebnf"
GENERATOR = ROOT / "scripts" / "generate_chord_g4_from_spec.py"


def extract_ebnf_rules(ebnf_text: str) -> dict[str, str]:
    """Extract all EBNF rules as {name: body} pairs."""
    rules = {}
    
    # Remove comments
    text = ebnf_text
    text = re.sub(r'//.*?$', '', text, flags=re.MULTILINE)
    text = re.sub(r'/\*.*?\*/', '', text, flags=re.DOTALL)
    
    # Find all rules: Name ::= body ;
    pattern = r'(\w+)\s*::=\s*([^;]+);'
    for match in re.finditer(pattern, text, re.MULTILINE | re.DOTALL):
        name = match.group(1)
        body = match.group(2).strip()
        # Normalize whitespace
        body = ' '.join(body.split())
        rules[name] = body
    
    return rules


def extract_g4_rules_from_generator(generator_text: str) -> dict[str, str]:
    """Extract G4 rules from the Python generator script."""
    rules = {}
    
    # Find the grammar_text = r"""...""" section
    match = re.search(r'grammar_text\s*=\s*r"""(.*?)"""', generator_text, re.DOTALL)
    if not match:
        return rules
    
    grammar_text = match.group(1)
    
    # Extract rules from the G4 format
    # Rules are: name : body ; or name | alternative | ... ;
    pattern = r'(\w+)\s*:\s*([^;]+);'
    for match in re.finditer(pattern, grammar_text, re.MULTILINE | re.DOTALL):
        name = match.group(1)
        body = match.group(2).strip()
        # Normalize whitespace and handle alternatives
        body = ' '.join(body.split())
        rules[name] = body
    
    return rules


def compare_rules(ebnf_rules: dict[str, str], g4_rules: dict[str, str]) -> dict:
    """Compare EBNF and G4 rules and report differences."""
    ebnf_names = set(ebnf_rules.keys())
    g4_names = set(g4_rules.keys())
    
    # Convert EBNF CamelCase to camelCase to match G4 naming
    ebnf_to_g4_name = {}
    for name in ebnf_names:
        g4_name = name[0].lower() + name[1:] if name else name
        ebnf_to_g4_name[name] = g4_name
    
    g4_expected_names = {ebnf_to_g4_name[n] for n in ebnf_names}
    
    differences = {
        'missing_in_g4': ebnf_names - {ebnf_to_g4_name[n] for n in ebnf_names if ebnf_to_g4_name[n] in g4_names},
        'extra_in_g4': g4_names - g4_expected_names,
        'mismatched_bodies': {}
    }
    
    # Compare rule bodies for rules that exist in both
    for ebnf_name in ebnf_names:
        g4_name = ebnf_to_g4_name[ebnf_name]
        if g4_name in g4_rules:
            # Normalize bodies for comparison (rough)
            ebnf_body = ebnf_rules[ebnf_name].lower()
            g4_body = g4_rules[g4_name].lower()
            
            # They'll be different format (EBNF vs ANTLR), so just note if they seem completely different
            if len(ebnf_body) < 10 or len(g4_body) < 10:
                continue  # Skip trivial rules
            
            # If both are substantial, note potential mismatch
            if abs(len(ebnf_body) - len(g4_body)) > 50:  # Heuristic: big size difference
                differences['mismatched_bodies'][ebnf_name] = {
                    'ebnf': ebnf_rules[ebnf_name][:100],
                    'g4': g4_rules[g4_name][:100]
                }
    
    return differences


def print_report(differences: dict, ebnf_rules: dict, g4_rules: dict) -> int:
    """Print a reconciliation report."""
    print("=" * 80)
    print("GRAMMAR RECONCILIATION REPORT")
    print("=" * 80)
    
    total_issues = sum(len(v) if isinstance(v, dict) else len(v) for v in differences.values())
    
    if total_issues == 0:
        print("\n✓ EBNF and G4 grammars are in sync!")
        return 0
    
    status = "⚠ WARNING" if total_issues < 5 else "❌ ERROR"
    print(f"\n{status}: Found {total_issues} discrepancies\n")
    
    if differences['missing_in_g4']:
        print("RULES IN EBNF BUT MISSING FROM G4:")
        for name in sorted(differences['missing_in_g4']):
            body = ebnf_rules.get(name, '')[:80]
            print(f"  - {name}")
            print(f"    Body: {body}...")
        print()
    
    if differences['extra_in_g4']:
        print("RULES IN G4 BUT NOT IN EBNF:")
        for name in sorted(differences['extra_in_g4']):
            body = g4_rules.get(name, '')[:80]
            print(f"  - {name}")
            print(f"    Body: {body}...")
        print()
    
    if differences['mismatched_bodies']:
        print("RULES WITH POTENTIALLY MISMATCHED BODIES:")
        for name in sorted(differences['mismatched_bodies'].keys()):
            ebnf_body = differences['mismatched_bodies'][name]['ebnf']
            g4_body = differences['mismatched_bodies'][name]['g4']
            print(f"  - {name}")
            print(f"    EBNF: {ebnf_body}...")
            print(f"    G4:   {g4_body}...")
        print()
    
    print("=" * 80)
    print("\nRECOMMENDATIONS:")
    print("1. EBNF is the canonical source for language semantics")
    print("2. Generator script (generate_chord_g4_from_spec.py) is the source for G4")
    print("3. If adding rules to EBNF (BATCH-G), update generator script to match")
    print("4. Regenerate Chord.g4 from generator script")
    print("5. Regenerate ChordParser.py using ANTLR4")
    print()
    
    return 1 if total_issues > 0 else 0


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Reconcile spec/chord.ebnf with generate_chord_g4_from_spec.py"
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Check for differences and report"
    )
    parser.add_argument(
        "--extract",
        action="store_true",
        help="Extract and print G4 rules from generator"
    )
    parser.add_argument(
        "--extract-ebnf",
        action="store_true",
        help="Extract and print rules from EBNF"
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Output as JSON"
    )
    
    args = parser.parse_args()
    
    # Read files
    ebnf_text = SPEC.read_text(encoding="utf-8")
    generator_text = GENERATOR.read_text(encoding="utf-8")
    
    # Extract rules
    ebnf_rules = extract_ebnf_rules(ebnf_text)
    g4_rules = extract_g4_rules_from_generator(generator_text)
    
    if args.extract:
        print("G4 Rules from generator:")
        for name in sorted(g4_rules.keys()):
            print(f"{name}: {g4_rules[name][:80]}...")
        return 0
    
    if args.extract_ebnf:
        print("EBNF Rules:")
        for name in sorted(ebnf_rules.keys()):
            print(f"{name}: {ebnf_rules[name][:80]}...")
        return 0
    
    if args.check or not args.extract and not args.extract_ebnf:
        differences = compare_rules(ebnf_rules, g4_rules)
        return print_report(differences, ebnf_rules, g4_rules)
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
