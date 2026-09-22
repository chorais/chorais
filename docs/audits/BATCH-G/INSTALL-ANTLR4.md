# Installing ANTLR4 for Chord Grammar Development

## System Requirements

- **macOS**: Homebrew (or manual installation)
- **Java**: JDK 8+ (required by ANTLR4)
- **Python**: 3.9+ (already have this)

## Quick Install (macOS with Homebrew)

### Step 1: Install Java (if not already installed)

```bash
# Check if Java is installed
java -version

# If not installed, install via Homebrew
brew install openjdk@11

# Add to PATH (follow Homebrew instructions, usually:)
echo 'export PATH="/usr/local/opt/openjdk@11/bin:$PATH"' >> ~/.zshrc
source ~/.zshrc

# Verify
java -version
```

### Step 2: Install ANTLR4

```bash
# Install ANTLR4
brew install antlr

# Verify installation
antlr4 -version
```

### Step 3: Regenerate Chord Parser

```bash
cd /Users/calum.shaw-mackay/dev/chorais

# Generate Python parser from Chord.g4
antlr4 -Dlanguage=Python3 \
  -visitor \
  -no-listener \
  chord/grammar/Chord.g4 \
  -o chord/parser/generated

# Verify new parser was generated
ls -la chord/parser/generated/ChordParser.py
```

## Verification

```bash
# Test if parser regeneration fixed the issue
python chord/tools/chord_sanity.py tests/golden/transitions/ --max-depth 1

# Expected output:
# Scanning 1 Chord files...
#   [1/1] input.chord ✓
```

## Alternative: Docker Installation (if Homebrew fails)

```bash
# Generate using Docker (no local installation needed)
docker run --rm \
  -v $(pwd):/work \
  antlr/antlr4:latest \
  -Dlanguage=Python3 \
  -visitor \
  -no-listener \
  -o /work/chord/parser/generated \
  /work/chord/grammar/Chord.g4

# Verify
ls -la chord/parser/generated/ChordParser.py
```

## Complete BATCH-G Grammar Workflow

Once ANTLR4 is installed:

```bash
# 1. Make changes to spec/chord.ebnf or grammar generator script
# 2. Run generator to update Chord.g4
python scripts/generate_chord_g4_from_spec.py

# 3. Regenerate parser from updated grammar
antlr4 -Dlanguage=Python3 \
  -visitor \
  -no-listener \
  chord/grammar/Chord.g4 \
  -o chord/parser/generated

# 4. Update visitor if needed (chord/parser/ast.py)
# 5. Test
python chord/tools/chord_sanity.py tests/fixtures/ --max-depth 3
```

## Troubleshooting

### "antlr4: command not found"
```bash
# Verify Homebrew installation
brew list antlr

# If installed, check PATH
echo $PATH | grep -o '/usr/local/bin'

# If missing, add to PATH
echo 'export PATH="/usr/local/bin:$PATH"' >> ~/.zshrc
source ~/.zshrc
```

### "Java not found"
```bash
# Install Java
brew install openjdk@11

# Set JAVA_HOME
export JAVA_HOME=$(/usr/libexec/java_home -v 11)
echo "export JAVA_HOME=\$(/usr/libexec/java_home -v 11)" >> ~/.zshrc
source ~/.zshrc
```

### Parser generation fails with encoding errors
```bash
# Explicitly set UTF-8
export PYTHONIOENCODING=utf-8
antlr4 -Dlanguage=Python3 \
  -visitor \
  -no-listener \
  chord/grammar/Chord.g4 \
  -o chord/parser/generated
```

## What Gets Generated

After running ANTLR4, new files in `chord/parser/generated/`:

- **ChordParser.py** — Main parser (method for each grammar rule)
- **ChordLexer.py** — Lexer (tokenization)
- **ChordVisitor.py** — Visitor interface (base class for AST building)
- **ChordListener.py** — Listener interface (alternative pattern)
- **Chord.tokens** — Token definitions
- **Chord.interp** — Interpreter debug info

Only the first 2 are needed for runtime. The existing `chord/parser/ast.py` extends `ChordVisitor.py` and implements the visitor pattern.

## Next Steps (HITL Tranche)

1. ✅ Install ANTLR4 (this guide)
2. ⏳ Regenerate ChordParser.py
3. ⏳ Test: `python chord/tools/chord_sanity.py tests/golden/transitions/`
4. ⏳ Verify parse errors are resolved
5. ⏳ Run full test suite

## References

- [ANTLR4 Getting Started](https://www.antlr.org/download.html)
- [ANTLR4 Python Target](https://github.com/antlr/antlr4/blob/master/doc/python-target.md)
- [Homebrew ANTLR Formula](https://formulae.brew.sh/formula/antlr)
