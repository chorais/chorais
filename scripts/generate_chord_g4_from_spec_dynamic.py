#!/usr/bin/env python3
"""Generate chord/grammar/Chord.g4 from spec/chord.ebnf (dynamic EBNF parser).

This script dynamically reads and parses spec/chord.ebnf as the single source
of truth for Chord language grammar, then converts it to ANTLR4 format.

Key conversions from EBNF to ANTLR4:
  - ::= becomes :
  - { expr } (0+ repetition) becomes ( expr )*
  - [ expr ] (optional) becomes ( expr )?
  - "string" literals become 'string' (terminal format)
  - Parser rules: camelCase, Parser: UPPERCASE for lexer tokens
"""

from __future__ import annotations

import hashlib
import os
import re
import sys
from pathlib import Path
from typing import Optional


# DEPRECATED / RETIRED emitter (Batch M step 2 — session log §13.2, step 1).
# This dynamic converter diverges materially from the shipped G4 (no
# keyword-token lexer section, different IDENTIFIER/NUMBER_LITERAL) and would
# clobber the hash-pinned chord/grammar/Chord.g4 if run. The authoritative
# path is scripts/rebuild_chord_parser.sh ->
# scripts/generate_chord_g4_from_spec.py (static grammar_text). Override is
# for archaeology only.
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


def _sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def remove_comments(text: str) -> str:
    """Remove EBNF comments without treating comment-like string literals as comments."""
    out = []
    i = 0
    quote = None
    while i < len(text):
        c = text[i]
        if quote:
            out.append(c)
            if c == quote:
                quote = None
            i += 1
        elif c in "\"'":
            quote = c
            out.append(c)
            i += 1
        elif text.startswith("/*", i):
            j = text.find("*/", i + 2)
            i = len(text) if j < 0 else j + 2
        elif text.startswith("//", i):
            j = text.find("\n", i)
            i = len(text) if j < 0 else j
        else:
            out.append(c)
            i += 1
    return "".join(out)

def extract_rules(text: str) -> dict[str, str]:
    """Extract all EBNF rules as {name: body} pairs.
    
    Handles multi-line rules where name, ::=, body may span lines.
    Each rule ends with a semicolon.
    """
    rules = {}
    
    # Strategy: Find each rule by looking for "RuleName" followed by "::=" followed by body ending with ";"
    # Use regex to find: word (\s+ word)* \s+ ::= ... ;
    
    # First, normalize the text by removing newlines within rules but keeping structure
    # We'll process line by line looking for rule start indicators
    
    lines = text.split('\n')
    current_rule = None
    
    for line in lines:
        line_stripped = line.strip()
        
        # Skip empty lines and comments
        if not line_stripped:
            continue
        
        # Check if this line contains ::=
        if '::=' in line_stripped:
            # This line has ::=
            # The rule name should be at the beginning (either on this line or carried over)
            
            # If we don't have a rule name yet, try to extract it from this line
            if current_rule is None or current_rule.get('name') is None:
                # Extract rule name from before ::=
                before_eqsign = line_stripped.split('::=')[0].strip()
                # The rule name is typically the last word before ::=
                # But could have other stuff like ReservedKeyword in the line
                words = before_eqsign.split()
                if words:
                    rule_name = words[-1]
                else:
                    continue
            else:
                rule_name = current_rule['name']
            
            # Extract body (after ::=)
            after_eqsign = line_stripped.split('::=', 1)[1].strip()
            
            # Check if this line ends the rule (has semicolon)
            if ';' in after_eqsign:
                # Complete rule on this line or completed by semicolon
                rule_body = after_eqsign.rstrip(';').strip()
                # Normalize whitespace
                rule_body = ' '.join(rule_body.split())
                rules[rule_name] = rule_body
                current_rule = None
            else:
                # Rule continues on next line
                current_rule = {'name': rule_name, 'body': after_eqsign}
        else:
            # This line doesn't have ::=
            # Check if it might be the start of a multi-line rule name or continuation
            
            if current_rule is not None:
                # We're in the middle of a rule, continue accumulating body
                current_rule['body'] += ' ' + line_stripped
                
                # Check if this line ends the rule
                if ';' in line_stripped:
                    # Rule is complete
                    rule_body = current_rule['body'].rstrip(';').strip()
                    rule_body = ' '.join(rule_body.split())
                    rules[current_rule['name']] = rule_body
                    current_rule = None
            else:
                # Not in a rule, check if this might be the start of a rule name
                # Rule names are single words, so if this line is just a word, it might be a rule name
                if len(line_stripped.split()) == 1 and line_stripped[0].isupper():
                    # Might be a rule name
                    current_rule = {'name': line_stripped, 'body': ''}
    
    return rules


def convert_ebnf_to_antlr4(ebnf_body: str) -> str:
    """Convert an EBNF rule body to ANTLR4 syntax."""
    # IMPORTANT: Convert quoted strings FIRST, before handling EBNF repetition braces
    # This prevents quoted braces like "{" and "}" from being misinterpreted
    # as EBNF repetition operators
    
    converted = ebnf_body
    
    # Convert EBNF double-quoted literals to ANTLR single-quoted literals.
    # Escape apostrophes and backslashes, since ANTLR uses single-quoted tokens.
    def quote_literal(match: re.Match[str]) -> str:
        value = match.group(1).replace("\\", "\\\\").replace("'", "\\'")
        return "'" + value + "'"
    converted = re.sub(r'"([^"\n]*)"', quote_literal, converted)
    
    # Replace common literal tokens with their token names for consistency
    token_map = {
        "'{'" : "LBRACE",
        "'}'" : "RBRACE",
        "'['" : "LBRACKET",
        "']'" : "RBRACKET",
        "'('" : "LPAREN",
        "')'" : "RPAREN",
        "','" : "COMMA",
        "':'" : "COLON",
        "'>'" : "GT",
        "'@'" : "AT",
        "'.'" : "DOT",
    }
    for literal, token in token_map.items():
        converted = converted.replace(literal, token)
    
    # Now convert EBNF constructs to ANTLR4
    # Convert { ... } to ( ... )*  (0 or more)
    # This is tricky with nested braces, so we do it iteratively from innermost out
    max_iterations = 10
    iteration = 0
    while '{' in converted and iteration < max_iterations:
        # Find innermost { ... }
        match = re.search(r'\{[^{}]*\}', converted)
        if not match:
            break
        # Replace with ( ... )*
        content = match.group(0)[1:-1]  # Remove outer braces
        replaced = f"( {content} )*"
        converted = converted[:match.start()] + replaced + converted[match.end():]
        iteration += 1
    
    # Convert [ ... ] to ( ... )? (optional)
    # Again, handle nested brackets
    iteration = 0
    while '[' in converted and iteration < max_iterations:
        match = re.search(r'\[[^\[\]]*\]', converted)
        if not match:
            break
        content = match.group(0)[1:-1]  # Remove outer brackets
        replaced = f"( {content} )?"
        converted = converted[:match.start()] + replaced + converted[match.end():]
        iteration += 1
    
    # Clean up extra whitespace
    converted = re.sub(r'\s+', ' ', converted).strip()
    
    return converted


def is_lexer_rule(rule_name: str) -> bool:
    """Check if a rule name indicates a lexer rule (all caps or starts with keyword)."""
    # Lexer rules are typically all uppercase
    return rule_name.isupper()


def format_antlr4_rule(rule_name: str, body: str, max_line_len: int = 80) -> str:
    """Format an ANTLR4 rule for output."""
    lines = []
    
    # Start with rule name and colon
    first_line = f"{rule_name}\n    : "
    
    # Split alternatives
    alternatives = [alt.strip() for alt in body.split('|')]
    
    # Add alternatives with proper formatting
    for i, alt in enumerate(alternatives):
        if i == 0:
            # First alternative on same line as rule name
            line = first_line + alt
        else:
            # Subsequent alternatives indented with |
            line = "    | " + alt
        
        # For very long alternatives, we might want to break them
        # For now, keep them as-is
        lines.append(line)
    
    # Join and add semicolon
    result = '\n'.join(lines) + "\n    ;"
    return result


def main() -> int:
    spec_text = SPEC.read_text(encoding="utf-8")
    spec_hash = _sha256_text(spec_text)
    
    # Parse the EBNF file
    print(f"Reading EBNF from {SPEC}")
    
    # Remove comments
    clean_ebnf = remove_comments(spec_text)
    
    # Extract all rules
    ebnf_rules = extract_rules(clean_ebnf)
    print(f"Found {len(ebnf_rules)} rules")
    
    # Rename the whitespace rule "_" to "IGNOREWS" for ANTLR4 compatibility
    if "_" in ebnf_rules:
        ebnf_rules["IGNOREWS"] = ebnf_rules.pop("_")
    
    # Source EBNF names are grammar productions, so emit them as parser rules.
    # ANTLR requires parser rule names to begin lowercase.
    parser_rules = ebnf_rules
    lexer_rules = {}
    parser_names = set(parser_rules)
    
    print(f"  Parser rules: {len(parser_rules)}")
    print(f"  Lexer rules: {len(lexer_rules)}")
    
    # Convert all rules to ANTLR4
    converted_parser_rules = {}
    for name, body in parser_rules.items():
        antlr4_body = convert_ebnf_to_antlr4(body)
        # Replace "_" references with "IGNOREWS" (renamed whitespace rule)
        antlr4_body = antlr4_body.replace(" _ ", " IGNOREWS ")
        for source_name in sorted(parser_names, key=len, reverse=True):
            antlr4_body = re.sub(r"\b" + re.escape(source_name) + r"\b", source_name[:1].lower() + source_name[1:], antlr4_body)
        converted_parser_rules[name[:1].lower() + name[1:]] = antlr4_body
    
    converted_lexer_rules = {}
    for name, body in lexer_rules.items():
        antlr4_body = convert_ebnf_to_antlr4(body)
        converted_lexer_rules[name] = antlr4_body
    
    # Build the G4 grammar file
    g4_content = f"""/**
 * Chord ANTLR Grammar
 * Dynamically generated from spec/chord.ebnf
 * spec_sha256: {spec_hash}
 */

grammar Chord;

// ============================================================================
// PARSER RULES (converted from EBNF)
// ============================================================================

"""
    
    # Add parser rules in order they appear in EBNF
    for name, body in converted_parser_rules.items():
        g4_content += format_antlr4_rule(name, body) + "\n\n"
    
    g4_content += """// ============================================================================
// LEXER RULES (converted from EBNF)
// ============================================================================

"""
    
    # Add lexer rules
    for name, body in converted_lexer_rules.items():
        g4_content += format_antlr4_rule(name, body) + "\n\n"
    
    # Add required lexer token definitions for common symbols
    g4_content += """// Common lexer tokens (required for parser rules)
LBRACE              : '{' ;
RBRACE              : '}' ;
LBRACKET            : '[' ;
RBRACKET            : ']' ;
LPAREN              : '(' ;
RPAREN              : ')' ;
COMMA               : ',' ;
COLON               : ':' ;
GT                  : '>' ;
AT                  : '@' ;
DOT                 : '.' ;
DASH                : '-' ;
UNDERSCORE          : '_' ;

// Whitespace and comments (skip)
WS                  : [ \\t\\r\\n\\u000B\\u000C\\u00A0]+ -> skip ;
BLOCK_COMMENT       : '/*' .*? '*/' -> skip ;
LINE_COMMENT        : '//' ~[\\r\\n]* -> skip ;
HASH_COMMENT        : '#' ~[\\r\\n]* -> skip ;

// Identifiers and literals
IDENTIFIER          : [a-zA-Z][a-zA-Z0-9_-]* ;
STRING_LITERAL      : '"' (~[\"\\r\\n] | '\\\\' .)* '"' ;
NUMBER_LITERAL      : [+-]? ([0-9]+ ('.' [0-9]+)? (['e' 'E'] [+-]? [0-9]+)?) ;

"""
    
    # Write the output file
    print(f"Writing ANTLR4 grammar to {G4}")
    G4.write_text(g4_content, encoding="utf-8")
    
    print(f"Successfully generated {G4}")
    print(f"  Parser rules: {len(converted_parser_rules)}")
    print(f"  Lexer rules: {len(converted_lexer_rules)}")
    
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
