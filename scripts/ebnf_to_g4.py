#!/usr/bin/env python3
"""Convert spec/chord.ebnf to chord/grammar/Chord.g4.

This is the authoritative EBNF-to-ANTLR4 converter. The spec/chord.ebnf file
is the single source of truth for the Chord language grammar. This script
converts it to ANTLR4 G4 format for parser generation across all runtimes
(Python, Go, Rust, TypeScript, Java, etc.).

Key design:
  - EBNF is the single source of truth (language definition)
  - G4 is a generated artifact (parser input)
  - G4 includes EBNF SHA256 for traceability
  - All runtimes use the same G4, just different ANTLR4 targets
"""

from __future__ import annotations

import hashlib
import os
import re
import sys
from pathlib import Path
from typing import Optional, NamedTuple


# DEPRECATED / RETIRED emitter (Batch M step 2 — session log §13.2, step 1).
# Running this script would clobber the shipped, hash-pinned
# chord/grammar/Chord.g4 with a materially different grammar (no keyword-token
# lexer section, different IDENTIFIER/NUMBER_LITERAL). The authoritative path
# is scripts/rebuild_chord_parser.sh -> scripts/generate_chord_g4_from_spec.py
# (static grammar_text). Override is for archaeology only.
if os.environ.get("CHORD_ALLOW_LEGACY_EMITTER") != "1":
    sys.stderr.write(
        "DEPRECATED emitter (Batch M step 2): would clobber the hash-pinned "
        "chord/grammar/Chord.g4. Authoritative path: scripts/rebuild_chord_parser.sh "
        "-> scripts/generate_chord_g4_from_spec.py. Archaeology override: "
        "CHORD_ALLOW_LEGACY_EMITTER=1.\n"
    )
    raise SystemExit(2)

ROOT = Path(__file__).resolve().parents[1]
SPEC = ROOT / "spec" / "chord.ebnf"
G4 = ROOT / "chord" / "grammar" / "Chord.g4"


class Rule(NamedTuple):
    """Represents a single EBNF rule."""
    name: str
    body: str
    is_lexer: bool = False


def sha256_text(text: str) -> str:
    """Compute SHA256 hash of text."""
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def remove_ebnf_comments(text: str) -> str:
    """Remove EBNF comments (// and /* */) while preserving string literals."""
    result = []
    i = 0
    in_string = False
    
    while i < len(text):
        # Track string literals
        if text[i] == '"' and (i == 0 or text[i-1] != '\\'):
            in_string = not in_string
            result.append(text[i])
            i += 1
            continue
        
        if in_string:
            result.append(text[i])
            i += 1
            continue
        
        # Skip line comments
        if text[i:i+2] == '//':
            j = text.find('\n', i)
            i = j if j >= 0 else len(text)
            continue
        
        # Skip block comments
        if text[i:i+2] == '/*':
            j = text.find('*/', i + 2)
            i = j + 2 if j >= 0 else len(text)
            continue
        
        result.append(text[i])
        i += 1
    
    return ''.join(result)


def extract_ebnf_rules(text: str) -> list[Rule]:
    """Extract EBNF rules from text.
    
    EBNF format:
        Name ::= body1 | body2 ;
        AnotherName ::= body ;
    
    Handles multi-line rules.
    """
    rules = []
    
    # Remove comments first
    clean = remove_ebnf_comments(text)
    
    # Find all rules: Word ::= ... ;
    # Strategy: split on ::= to find rule name and body
    parts = clean.split('::=')
    
    for i in range(len(parts) - 1):
        # Extract rule name from end of previous part
        name_part = parts[i].rstrip()
        if not name_part:
            continue
        
        # Get last word as rule name
        name = name_part.split()[-1] if name_part.split() else None
        if not name or not name[0].isalpha():
            continue
        
        # Extract body from next part (until semicolon)
        body_part = parts[i + 1]
        semicolon_idx = body_part.find(';')
        if semicolon_idx < 0:
            continue
        
        body = body_part[:semicolon_idx].strip()
        body = ' '.join(body.split())  # Normalize whitespace
        
        # Heuristic: lexer rules are typically all uppercase
        is_lexer = name.isupper()
        
        rules.append(Rule(name=name, body=body, is_lexer=is_lexer))
    
    return rules


def convert_ebnf_to_g4_rule(name: str, body: str) -> str:
    """Convert single EBNF rule body to ANTLR4 syntax.
    
    Conversions:
      - "string" → 'string' (quote style)
      - { expr } → ( expr )*  (0 or more)
      - [ expr ] → ( expr )?  (optional)
      - | for alternation (same in both)
    """
    g4_body = body
    
    # Convert string literals: "..." → '...'
    # Be careful with escapes
    def convert_string(match):
        inner = match.group(1)
        # Escape single quotes in the content
        inner = inner.replace("'", "\\'")
        return f"'{inner}'"
    
    g4_body = re.sub(r'"([^"]*)"', convert_string, g4_body)
    
    # Convert repetition: { expr } → ( expr )*
    # Handle nested braces from inside out
    max_iterations = 10
    iteration = 0
    while '{' in g4_body and iteration < max_iterations:
        match = re.search(r'\{[^{}]*\}', g4_body)
        if not match:
            break
        content = match.group(0)[1:-1]  # Remove braces
        replacement = f"( {content} )*"
        g4_body = g4_body[:match.start()] + replacement + g4_body[match.end():]
        iteration += 1
    
    # Convert optional: [ expr ] → ( expr )?
    iteration = 0
    while '[' in g4_body and iteration < max_iterations:
        match = re.search(r'\[[^\[\]]*\]', g4_body)
        if not match:
            break
        content = match.group(0)[1:-1]  # Remove brackets
        replacement = f"( {content} )?"
        g4_body = g4_body[:match.start()] + replacement + g4_body[match.end():]
        iteration += 1
    
    # Normalize whitespace
    g4_body = re.sub(r'\s+', ' ', g4_body).strip()
    
    return g4_body


def format_g4_rule(name: str, body: str, is_lexer: bool = False) -> str:
    """Format rule for G4 output.
    
    Format:
        ruleName
            : alt1
            | alt2
            ;
    """
    # ANTLR4 convention: parser rules start lowercase, lexer rules UPPERCASE
    g4_name = name if is_lexer else (name[0].lower() + name[1:] if name else name)
    
    lines = []
    
    # Split alternatives
    alternatives = [alt.strip() for alt in body.split('|')]
    
    # Format with proper indentation
    for i, alt in enumerate(alternatives):
        if i == 0:
            lines.append(f"{g4_name}")
            lines.append(f"    : {alt}")
        else:
            lines.append(f"    | {alt}")
    
    lines.append("    ;")
    
    return '\n'.join(lines)


def main() -> int:
    """Generate Chord.g4 from spec/chord.ebnf."""
    if not SPEC.exists():
        print(f"ERROR: {SPEC} not found", file=sys.stderr)
        return 1
    
    print(f"Reading EBNF from {SPEC}")
    ebnf_text = SPEC.read_text(encoding="utf-8")
    ebnf_hash = sha256_text(ebnf_text)
    
    print(f"Parsing EBNF rules...")
    rules = extract_ebnf_rules(ebnf_text)
    print(f"Found {len(rules)} rules")
    
    # Separate parser and lexer rules
    parser_rules = [r for r in rules if not r.is_lexer]
    lexer_rules = [r for r in rules if r.is_lexer]
    
    print(f"  Parser rules: {len(parser_rules)}")
    print(f"  Lexer rules: {len(lexer_rules)}")
    
    # Convert rules to G4 format
    print(f"Converting to ANTLR4 G4 format...")
    
    # ANTLR4 cannot use '_' as a rule name. Filter it out since whitespace is handled
    # automatically by ANTLR4. Also remove references to '_' in rule bodies.
    parser_rules = [r for r in parser_rules if r.name != '_']
    
    # Remove all references to '_' in rule bodies (it's implicitly handled)
    parser_rules_cleaned = []
    for r in parser_rules:
        cleaned_body = re.sub(r' _ ', ' ', r.body)  # ' _ ' -> ' '
        cleaned_body = re.sub(r'\(_ ', '(', cleaned_body)   # '(_ ' -> '('
        cleaned_body = re.sub(r' _\)', ')', cleaned_body)   # ' _)' -> ')'
        cleaned_body = re.sub(r'^_ ', '', cleaned_body)       # '^_ ' -> ''
        cleaned_body = re.sub(r' _$', '', cleaned_body)       # ' _$' -> ''
        cleaned_body = cleaned_body.strip()
        parser_rules_cleaned.append(Rule(name=r.name, body=cleaned_body, is_lexer=r.is_lexer))
    parser_rules = parser_rules_cleaned
    
    parser_g4 = []
    for rule in parser_rules:
        g4_body = convert_ebnf_to_g4_rule(rule.name, rule.body)
        g4_formatted = format_g4_rule(rule.name, g4_body, is_lexer=False)
        parser_g4.append(g4_formatted)
    
    lexer_g4 = []
    for rule in lexer_rules:
        g4_body = convert_ebnf_to_g4_rule(rule.name, rule.body)
        g4_formatted = format_g4_rule(rule.name, g4_body, is_lexer=True)
        lexer_g4.append(g4_formatted)
    
    # Build final G4 file
    g4_content = f"""/**
 * Chord ANTLR4 Grammar
 * 
 * AUTO-GENERATED from spec/chord.ebnf
 * EBNF SHA256: {ebnf_hash}
 * 
 * This file is generated by scripts/ebnf_to_g4.py
 * Do not edit manually. Update spec/chord.ebnf instead.
 * 
 * To regenerate after EBNF changes:
 *     python scripts/ebnf_to_g4.py
 * 
 * To generate parsers for all runtimes:
 *     ./scripts/regenerate_all_parsers.sh
 */

grammar Chord;

// ============================================================================
// PARSER RULES (from spec/chord.ebnf)
// ============================================================================

"""
    
    g4_content += '\n\n'.join(parser_g4)
    
    g4_content += "\n\n// ============================================================================\n"
    g4_content += "// LEXER RULES (from spec/chord.ebnf)\n"
    g4_content += "// ============================================================================\n\n"
    
    g4_content += '\n\n'.join(lexer_g4)
    
    g4_content += "\n"
    
    # Write output
    print(f"Writing ANTLR4 grammar to {G4}")
    G4.write_text(g4_content, encoding="utf-8")
    
    print(f"\n✅ Successfully generated {G4}")
    print(f"   EBNF source: {SPEC}")
    print(f"   EBNF SHA256: {ebnf_hash}")
    print(f"   Rules: {len(parser_g4)} parser, {len(lexer_g4)} lexer")
    print(f"\nNext step: Regenerate parser with antlr4")
    print(f"  antlr4 -Dlanguage=Python3 -visitor -no-listener \\")
    print(f"    chord/grammar/Chord.g4 -o chord/parser/generated")
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
