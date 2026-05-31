# Chord EBNF (Frozen)

Category: [Specifications](../README.md)
Related: [Scena Overview](../../scena/overview.md) | [Scena IR](../../scena/ir.md) | [Effective IR](../../scena/effective_ir.md)
Version: X.M.1
Status: Frozen Contract

## Canonical Source
The canonical EBNF source for Chord syntax is:
- `spec/chord.ebnf`

Executable grammar source:
- `chord/grammar/Chord.g4`

For X.M.1 freeze, both files are treated as a coupled contract pair, with parser behavior in `chord/parser/ast.py` as the semantic tie-breaker.

## Freeze Decision
- `spec/chord.ebnf` is the frozen human-readable grammar contract.
- `chord/grammar/Chord.g4` is the frozen executable grammar contract.
- `spec/chord-ebnf.txt` is marked as drifted legacy artifact and must not be treated as authoritative.

## Top-Level Construct Inventory
Frozen top-level declarations:
- persona cognition
- persona config
- cluster cognition
- cluster config
- assembly
- chorus
- scena
- expansion
- profile
- posture

## Lexical/Token Highlights
Frozen key lexical behavior includes:
- identifier supports underscores and hyphens after first character
- heredoc tokenization uses uppercase terminator tags
- line comments support `//` and `#`
- block comments support `/* ... */`

## Notes on Interpolation
Interpolation semantics are supported through parser/IR processing of string/heredoc contents rather than dedicated standalone interpolation tokens in top-level value grammar.

## Change Gate
Any modifications to `spec/chord.ebnf` or `chord/grammar/Chord.g4` after X.M.1 require explicit approval and must be recorded in the drift report before implementation.

## Publication Index
- Publication bundle: `fugue_docs/specs/chord/chord-documentation-publication-bundle-xm6.md`
- Publication drift report: `fugue_docs/specs/chord/chord-documentation-drift-report-xm6.md`
