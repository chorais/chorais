#!/usr/bin/env python3
"""Reconcile spec/chord.ebnf with scripts/generate_chord_g4_from_spec.py grammar.

The inline `grammar_text` inside generate_chord_g4_from_spec.py is the
authoritative source for the ANTLR G4 grammar. This tool verifies that
spec/chord.ebnf is "essentially equivalent" — i.e. that no keyword or token
is present in one representation but missing from the other.

The comparison is a KEYWORD/TOKEN SURFACE check in both directions:

  G4 -> EBNF : every string literal in the inline grammar_text must appear in
               spec/chord.ebnf.
                 - Missing WORD KEYWORDS are a HARD gate (exit 1).
                 - Missing punctuation/escape tokens are informational only
                   (a single escape char, `\\`, is a known acceptable
                   difference because the EBNF describes escapes in a comment
                   rather than as a literal).

  EBNF -> G4 : every word keyword in spec/chord.ebnf (length >= 2) must appear
               in the inline grammar_text. Missing ones are a HARD gate.

Usage:
  python scripts/reconcile_grammar.py --check         # Report differences (exit 1 on keyword drift)
  python scripts/reconcile_grammar.py --extract       # Extract G4 literals from generator
  python scripts/reconcile_grammar.py --extract-ebnf  # Extract word keywords from EBNF
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SPEC = ROOT / "spec" / "chord.ebnf"
GENERATOR = ROOT / "scripts" / "generate_chord_g4_from_spec.py"

# Escape characters that legitimately appear in the G4 but not as EBNF
# literals (the EBNF describes escapes in a comment). Informational only.
_ACCEPTABLE_G4_ONLY = {"\\"}


def _extract_g4_literals(grammar_text: str) -> set[str]:
    """Extract single-quoted string literals from the G4 grammar body.

    Correctly skips `//` line comments and `/* */` block comments, and handles
    backslash escapes inside literals, so that `'/*'`, `'*/'` and `'//'`
    (which appear in the lexer rules) are captured as literals rather than
    being mistaken for comment markers.
    """
    literals: set[str] = set()
    i, n = 0, len(grammar_text)
    while i < n:
        c = grammar_text[i]
        if c == "/" and i + 1 < n and grammar_text[i + 1] == "/":
            j = grammar_text.find("\n", i)
            i = j if j >= 0 else n
            continue
        if c == "/" and i + 1 < n and grammar_text[i + 1] == "*":
            j = grammar_text.find("*/", i + 2)
            i = j + 2 if j >= 0 else n
            continue
        if c == "'":
            j = i + 1
            buf: list[str] = []
            while j < n:
                if grammar_text[j] == "\\":
                    buf.append(grammar_text[j])
                    if j + 1 < n:
                        buf.append(grammar_text[j + 1])
                    j += 2
                    continue
                if grammar_text[j] == "'":
                    break
                buf.append(grammar_text[j])
                j += 1
            literals.add("".join(buf))
            i = j + 1
            continue
        i += 1
    return literals


def _extract_ebnf_word_keywords(ebnf_text: str) -> set[str]:
    """Extract word keywords (double-quoted, length >= 2) from the EBNF.

    Single-char literals from char ranges (`"a".."z"`, `"0".."9"`) and
    exponent/duration markers are filtered out because they are not reserved
    words.
    """
    return {
        k
        for k in re.findall(r'"([A-Za-z_][A-Za-z0-9_]*)"', ebnf_text)
        if len(k) >= 2
    }


def _is_word_keyword(s: str) -> bool:
    """A reserved word: alphabetic/underscore identifier of length >= 2."""
    return bool(re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", s)) and len(s) >= 2


def compare(g4_literals: set[str], ebnf_text: str, ebnf_words: set[str]) -> dict:
    """Compare the G4 literal surface against the EBNF in both directions."""
    g4_words = {l for l in g4_literals if _is_word_keyword(l)}
    g4_punct = g4_literals - g4_words

    # G4 -> EBNF
    g4_word_missing = g4_words - ebnf_words
    g4_punct_missing = {
        p for p in g4_punct
        if p not in ebnf_text and p not in _ACCEPTABLE_G4_ONLY
    }

    # EBNF -> G4
    ebnf_word_missing = ebnf_words - g4_words

    return {
        "g4_word_missing": g4_word_missing,
        "g4_punct_missing": g4_punct_missing,
        "ebnf_word_missing": ebnf_word_missing,
    }


def print_report(differences: dict, g4_literals: set[str], ebnf_words: set[str]) -> int:
    """Print a reconciliation report. Returns 0 if in sync, 1 on keyword drift."""
    g4_word_missing = differences["g4_word_missing"]
    g4_punct_missing = differences["g4_punct_missing"]
    ebnf_word_missing = differences["ebnf_word_missing"]

    print("=" * 80)
    print("GRAMMAR RECONCILIATION REPORT (keyword/token surface)")
    print("=" * 80)
    print("Source of truth: scripts/generate_chord_g4_from_spec.py (inline grammar_text)")
    print("Checked against: spec/chord.ebnf")
    print(f"G4 string literals: {len(g4_literals)}   EBNF word keywords: {len(ebnf_words)}")

    if not g4_word_missing and not ebnf_word_missing:
        print("\n✓ All G4 word keywords present in EBNF")
        print("✓ All EBNF word keywords present in G4")
    else:
        print("\n❌ WORD KEYWORD DRIFT:")
        for k in sorted(g4_word_missing):
            print(f"  - in G4 but missing from EBNF: {k!r}")
        for k in sorted(ebnf_word_missing):
            print(f"  - in EBNF but missing from G4: {k!r}")

    if g4_punct_missing:
        print("\n⚠ G4 punctuation/escape tokens not found in EBNF (informational):")
        for k in sorted(g4_punct_missing):
            print(f"  - {k!r}")

    print("\n" + "=" * 80)
    if g4_word_missing or ebnf_word_missing:
        print("RESULT: FAIL — word keyword drift detected")
        print("Fix: add the missing keyword to BOTH spec/chord.ebnf and the")
        print("     grammar_text in scripts/generate_chord_g4_from_spec.py")
        return 1
    print("RESULT: PASS — EBNF and G4 are essentially equivalent")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Reconcile spec/chord.ebnf with generate_chord_g4_from_spec.py"
    )
    parser.add_argument("--check", action="store_true", help="Check for differences and report")
    parser.add_argument("--extract", action="store_true", help="Extract and print G4 literals from generator")
    parser.add_argument("--extract-ebnf", action="store_true", help="Extract and print word keywords from EBNF")
    args = parser.parse_args()

    ebnf_text = SPEC.read_text(encoding="utf-8")
    generator_text = GENERATOR.read_text(encoding="utf-8")

    match = re.search(r'grammar_text\s*=\s*r"""(.*?)"""', generator_text, re.DOTALL)
    if not match:
        print("ERROR: could not locate grammar_text in generate_chord_g4_from_spec.py", file=sys.stderr)
        return 1
    g4_literals = _extract_g4_literals(match.group(1))
    ebnf_words = _extract_ebnf_word_keywords(ebnf_text)

    if args.extract:
        print("G4 literals from generator:")
        for k in sorted(g4_literals):
            print(f"  {k!r}")
        return 0

    if args.extract_ebnf:
        print("EBNF word keywords:")
        for k in sorted(ebnf_words):
            print(f"  {k!r}")
        return 0

    differences = compare(g4_literals, ebnf_text, ebnf_words)
    return print_report(differences, g4_literals, ebnf_words)


if __name__ == "__main__":
    sys.exit(main())
