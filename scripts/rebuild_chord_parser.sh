#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SPEC_FILE="$ROOT_DIR/spec/chord.ebnf"
G4_FILE="$ROOT_DIR/chord/grammar/Chord.g4"
GEN_DIR="$ROOT_DIR/chord/parser/generated"

if [[ ! -f "$SPEC_FILE" ]]; then
  echo "Missing spec file: $SPEC_FILE" >&2
  exit 1
fi

mkdir -p "$GEN_DIR"
find "$GEN_DIR" -mindepth 1 -maxdepth 1 -type f \( -name 'Chord*.py' -o -name 'Chord*.tokens' -o -name 'Chord*.interp' \) -delete

python3 "$ROOT_DIR/scripts/generate_chord_g4_from_spec.py"
python3 "$ROOT_DIR/scripts/generate_ast_model_from_spec.py"

antlr4 -Dlanguage=Python3 -visitor -no-listener -o "$GEN_DIR" "$G4_FILE"

# Ensure no parser artifacts exist outside chord/parser/generated
for d in "$ROOT_DIR/chord/grammar" "$ROOT_DIR/chord/parser"; do
  find "$d" -mindepth 1 -maxdepth 1 -type f \( -name 'Chord*.py' -o -name 'Chord*.tokens' -o -name 'Chord*.interp' \) -delete
done

leftovers="$(find "$ROOT_DIR/chord" -type f \( -name 'ChordParser.py' -o -name 'ChordLexer.py' -o -name 'ChordListener.py' -o -name 'ChordVisitor.py' -o -name 'Chord.tokens' -o -name 'ChordLexer.tokens' -o -name 'Chord.interp' -o -name 'ChordLexer.interp' \) ! -path "$GEN_DIR/*" | wc -l)"
if [[ "$leftovers" -ne 0 ]]; then
  echo "Parser artifacts found outside $GEN_DIR" >&2
  find "$ROOT_DIR/chord" -type f \( -name 'ChordParser.py' -o -name 'ChordLexer.py' -o -name 'ChordListener.py' -o -name 'ChordVisitor.py' -o -name 'Chord.tokens' -o -name 'ChordLexer.tokens' -o -name 'Chord.interp' -o -name 'ChordLexer.interp' \) ! -path "$GEN_DIR/*" >&2
  exit 1
fi

echo "Generated: $G4_FILE"
echo "Generated AST model in: $GEN_DIR/ast_model_v2.{json,py}"
echo "Generated parser bindings in: $GEN_DIR"
