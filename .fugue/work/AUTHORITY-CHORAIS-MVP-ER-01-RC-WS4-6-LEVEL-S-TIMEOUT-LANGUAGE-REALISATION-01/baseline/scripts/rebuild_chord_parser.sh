#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SPEC_FILE="$ROOT_DIR/spec/chord.ebnf"
G4_FILE="$ROOT_DIR/chord/grammar/Chord.g4"
GEN_DIR="$ROOT_DIR/chord/parser/generated"
GENERATOR="$ROOT_DIR/scripts/generate_chord_g4_from_spec.py"
RECONCILE="$ROOT_DIR/scripts/reconcile_grammar.py"
SANITY="$ROOT_DIR/scripts/chord-sanity"

if [[ ! -f "$SPEC_FILE" ]]; then
  echo "Missing spec file: $SPEC_FILE" >&2
  exit 1
fi

# ---------------------------------------------------------------------------
# 0. Rollback backup — ALWAYS snapshot the current grammar/spec/parser before
#    regenerating, so any change can be reverted.
#    Layout: .generated-backup/<date>/<time>/
#              {chord/grammar, spec, scripts, chord/parser}
#    __pycache__ build artifacts are excluded (not needed for rollback).
# ---------------------------------------------------------------------------
BACKUP_ROOT="$ROOT_DIR/.generated-backup"
RUN_DATE="$(date +%Y-%m-%d)"
RUN_TIME="$(date +%H%M%S)"
BACKUP_DIR="$BACKUP_ROOT/$RUN_DATE/$RUN_TIME"

mkdir -p "$BACKUP_DIR/chord/grammar"
mkdir -p "$BACKUP_DIR/spec"
mkdir -p "$BACKUP_DIR/scripts"
mkdir -p "$BACKUP_DIR/chord/parser"

if [[ -f "$G4_FILE" ]]; then
  cp "$G4_FILE" "$BACKUP_DIR/chord/grammar/"
fi
if [[ -f "$SPEC_FILE" ]]; then
  cp "$SPEC_FILE" "$BACKUP_DIR/spec/"
fi
if [[ -f "$GENERATOR" ]]; then
  cp "$GENERATOR" "$BACKUP_DIR/scripts/"
fi
if [[ -d "$ROOT_DIR/chord/parser" ]]; then
  # Copy parser source tree, pruning __pycache__ directories.
  (cd "$ROOT_DIR/chord/parser" && find . -type d -name __pycache__ -prune -o -type f -print0) \
    | while IFS= read -r -d '' f; do
        mkdir -p "$BACKUP_DIR/chord/parser/$(dirname "$f")"
        cp "$ROOT_DIR/chord/parser/$f" "$BACKUP_DIR/chord/parser/$f"
      done
fi
echo "Backup created: $BACKUP_DIR"

# ---------------------------------------------------------------------------
# 1. Reconcile — the inline grammar_text (source of truth) must be essentially
#    equivalent to spec/chord.ebnf. This is a HARD GATE: any keyword drift
#    aborts the rebuild.
# ---------------------------------------------------------------------------
if [[ ! -f "$RECONCILE" ]]; then
  echo "Missing reconcile script: $RECONCILE" >&2
  exit 1
fi
echo "Reconciling inline grammar_text with spec/chord.ebnf..."
python3 "$RECONCILE" --check

# ---------------------------------------------------------------------------
# 2. Regenerate the G4 from the inline spec, then the AST model.
# ---------------------------------------------------------------------------
mkdir -p "$GEN_DIR"
find "$GEN_DIR" -mindepth 1 -maxdepth 1 -type f \( -name 'Chord*.py' -o -name 'Chord*.tokens' -o -name 'Chord*.interp' \) -delete

python3 "$ROOT_DIR/scripts/generate_chord_g4_from_spec.py"
python3 "$ROOT_DIR/scripts/generate_ast_model_from_spec.py"

# ---------------------------------------------------------------------------
# 3. Run ANTLR to generate the parser bindings.
# ---------------------------------------------------------------------------
ANTLR_BIN="${ANTLR_BIN:-$(command -v antlr || command -v antlr4 || true)}"
if [[ -z "$ANTLR_BIN" ]]; then
  echo "No ANTLR tool found (expected 'antlr' or 'antlr4' on PATH)" >&2
  exit 1
fi

"$ANTLR_BIN" -Dlanguage=Python3 -visitor -no-listener -o "$GEN_DIR" "$G4_FILE"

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

# ---------------------------------------------------------------------------
# 4. Sanity check — ensure all existing chord files still round-trip after the
#    parser regeneration.
# ---------------------------------------------------------------------------
if [[ ! -f "$SANITY" ]]; then
  echo "Missing chord-sanity script: $SANITY" >&2
  exit 1
fi
echo "Running chord-sanity on tests/ ..."
python3 "$SANITY" tests --summary

echo "Generated: $G4_FILE"
echo "Generated AST model in: $GEN_DIR/ast_model_v2.{json,py}"
echo "Generated parser bindings in: $GEN_DIR"
echo "Rollback backup: $BACKUP_DIR"
