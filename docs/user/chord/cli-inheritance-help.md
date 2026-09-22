# Chord CLI: Inheritance Diagnostics Help & Examples

**Phase:** H.3.5 (Documentation Finalization)  
**Date:** 2026-09-18  
**Updated Commands:** inspect, inheritance

---

## Command: `chord inspect scena`

### Description

Inspect scena diagnostics artifacts including inheritance information.

### Usage

```bash
chord inspect scena <file.chord> [OPTIONS]
```

### Options

#### Inheritance Inspection Flags

- **`--origins`** 
  - Show where each metadata key, provider, stage, or transition came from
  - Useful for tracing inherited elements back to their source
  - Example: `chord inspect scena program.chord --origins`

- **`--inheritance`**
  - Show parent chain (root → intermediate parents → child)
  - Show merge report (statistics about merged elements)
  - Example: `chord inspect scena program.chord --inheritance`

- **`--conflicts`**
  - Detect inheritance conflicts: cycles, type mismatches, unknown parents
  - Example: `chord inspect scena program.chord --conflicts`

- **`--traces`**
  - Show InheritanceTrace events (ordered list of inheritance operations)
  - Example: `chord inspect scena program.chord --traces`

- **`--round-trip`**
  - Verify that scena can be round-tripped: parse → IR → EffectiveIR → raise → re-parse
  - Example: `chord inspect scena program.chord --round-trip`

#### Output Options

- **`--output {text|json|yaml}`**
  - text (default): Human-readable format with ANSI colors
  - json: Machine-readable format with sorted keys
  - yaml: Simple key-value format
  - Example: `chord inspect scena program.chord --origins --output json`

- **`--no-color`**
  - Disable ANSI color output (useful for piping to files)
  - Example: `chord inspect scena program.chord --origins --no-color > output.txt`

- **`--encoding`** (default: utf-8)
  - File encoding for reading source file

### Examples

#### Show origins in text format (default)
```bash
chord inspect scena program.chord --origins
```

Output:
```
Scena: MyScena

Origins:
  metadata.owner                 → BaseScena@1.0
  providers.llm                  → BaseScena@1.0
  stages.Start                   → MyScena@1.0
```

#### Show inheritance chain in JSON format
```bash
chord inspect scena program.chord --inheritance --output json
```

Output:
```json
{
  "extends": "BaseScena@1.0",
  "merge_report": {
    "total_merged": 3,
    "overrides_applied": 1,
    "new_elements": 2
  },
  "parent_chain": ["BaseScena@1.0", "MyScena@1.0"],
  "scena": "MyScena"
}
```

#### Detect conflicts
```bash
chord inspect scena program.chord --conflicts
```

Output:
```
Scena: MyScena

Conflicts Detected: 0

✓ No inheritance conflicts
```

#### Combine multiple flags
```bash
chord inspect scena program.chord --origins --inheritance --conflicts
```

#### Show all diagnostics in YAML
```bash
chord inspect scena program.chord --origins --inheritance --conflicts --traces --output yaml
```

#### Disable colors for file output
```bash
chord inspect scena program.chord --origins --no-color > scena-origins.txt
```

---

## Command: `chord inspect assembly`

### Description

Inspect assembly diagnostics artifacts including inheritance information.

### Usage

```bash
chord inspect assembly <file.chord> [OPTIONS]
```

### Options

Same as `chord inspect scena` (supports all inheritance flags).

### Examples

```bash
# Show assembly origins
chord inspect assembly program.chord --origins

# Show assembly inheritance chain in JSON
chord inspect assembly program.chord --inheritance --output json

# Detect assembly conflicts
chord inspect assembly program.chord --conflicts
```

---

## Command: `chord inheritance scena`

### Description

Shorthand alias that shows all inheritance diagnostics at once.

Equivalent to: `chord inspect scena --origins --inheritance --conflicts --traces`

### Usage

```bash
chord inheritance scena <file.chord> [OPTIONS]
```

### Options

- **`--output {text|json|yaml}`**
  - Output format (default: text)
  - Example: `chord inheritance scena program.chord --output json`

- **`--quiet`**
  - Show only conflicts (suppress origins, inheritance, traces)
  - Example: `chord inheritance scena program.chord --quiet`

- **`--no-color`**
  - Disable ANSI colors

- **`--encoding`** (default: utf-8)
  - File encoding

### Examples

#### Show all inheritance diagnostics
```bash
chord inheritance scena program.chord
```

Output:
```
Scena: MyScena

Origins:
  metadata.owner → BaseScena@1.0
  stages.Start   → MyScena@1.0

Merge Report:
  Total merged:        2 elements
  Overrides applied:   1
  New elements:        1

Conflicts Detected: 0
✓ No inheritance conflicts

Inheritance Traces: 2
  [1] BaseScena@1.0.metadata.owner → MyScena@1.0.metadata.owner (override)
```

#### Show conflicts only (quiet mode)
```bash
chord inheritance scena program.chord --quiet
```

Output:
```
Scena: MyScena

Conflicts Detected: 0
✓ No inheritance conflicts
```

#### JSON output
```bash
chord inheritance scena program.chord --output json
```

#### Assembly equivalent
```bash
chord inheritance assembly program.chord
chord inheritance assembly program.chord --quiet --output json
```

---

## Output Format Details

### Text Format (Default)

Human-readable tables with ANSI colors (if terminal supports color).

```
Scena: MyScena

Origins:
  metadata.owner                 → BaseScena@1.0
  providers.llm                  → BaseScena@1.0
  stages.Start                   → MyScena@1.0

Merge Report:
  Total merged:        3 elements
  Overrides applied:   1
  New elements:        2
  Inherited unchanged: 0
```

### JSON Format

Machine-readable with deterministic key ordering (alphabetical).

```json
{
  "extends": "BaseScena@1.0",
  "origins": {
    "metadata.owner": "BaseScena@1.0",
    "providers.llm": "BaseScena@1.0",
    "stages.Start": "MyScena@1.0"
  },
  "scena": "MyScena"
}
```

### YAML Format

Simple key-value representation.

```yaml
scena: MyScena
extends: BaseScena@1.0
origins:
  metadata.owner: BaseScena@1.0
  providers.llm: BaseScena@1.0
  stages.Start: MyScena@1.0
```

---

## Integration with Shell Scripts

### Check for conflicts before commit
```bash
#!/bin/bash
for file in $(git diff --cached --name-only | grep '\.chord$'); do
  if ! chord inspect scena "$file" --conflicts --quiet; then
    echo "Inheritance conflicts detected in $file"
    exit 1
  fi
done
```

### Extract origins as JSON for further processing
```bash
chord inspect scena program.chord --origins --output json | \
  jq '.origins | keys[] | select(startswith("stages"))'
```

### Generate inheritance report
```bash
chord inheritance scena program.chord --output json | \
  jq '{scena: .scena, extends: .extends, total_merged: .merge_report.total_merged}'
```

---

## Environment Variables

- **`CHORAIS_OUTPUT_FORMAT`** — Default output format (text/json/yaml)
  - Overridden by `--output` flag
  - Example: `export CHORAIS_OUTPUT_FORMAT=json`

---

## Return Codes

- **0** — Success, no conflicts
- **1** — Error or conflicts detected

---

## See Also

- `chord --help` — Main help
- `chord inspect --help` — Inspect command help
- `chord inheritance --help` — Inheritance command help
- `docs/user/chord/inheritance-diagnostics.md` — User guide
- `docs/design/chord/lowering.md` — Architecture (for developers)
