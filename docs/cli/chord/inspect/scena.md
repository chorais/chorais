# `chord inspect scena`

Inspect scena diagnostics artifacts, including inheritance information.

## Synopsis

```bash
chord inspect scena <path> [OPTIONS]
```

## Description

The `inspect scena` command provides detailed inspection of scena diagnostics artifacts. Starting with Batch H.3.4, it includes comprehensive inheritance diagnostics capabilities.

### Use Cases

- **Find where an element came from:** Use `--origins` to trace metadata, providers, stages, or transitions back to their parent scena
- **Understand inheritance chain:** Use `--inheritance` to see the parent chain and merge statistics
- **Detect inheritance errors:** Use `--conflicts` to find cycles, type mismatches, or unknown parents
- **Debug complex inheritance:** Use `--traces` to see ordered list of inheritance operations

## Arguments

- **`path`** — Path to the .chord source file (required)

## Options

### Inheritance Diagnostics

#### `--origins`

Show the origin map: where each metadata key, provider, stage, or transition came from during merging.

**Example:**
```bash
chord inspect scena program.chord --origins
```

**Output:**
```
Scena: MyScena

Origins:
  metadata.owner                 → BaseScena@1.0
  metadata.timeout               → MyScena@1.0
  providers.llm                  → BaseScena@1.0
  providers.cache                → MyScena@1.0
  stages.Start                   → MyScena@1.0
  stages.Process                 → BaseScena@1.0
```

**Legend:**
- Name followed by scena reference (e.g., `BaseScena@1.0`) = inherited from parent
- Name followed by current scena name (e.g., `MyScena@1.0`) = defined in current scena

#### `--inheritance`

Show the parent chain and merge report.

**Example:**
```bash
chord inspect scena program.chord --inheritance
```

**Output:**
```
Scena: MyScena

Parent Chain:
  RootScena@1.0 → IntermediateScena@1.0 → MyScena@1.0

Merge Report:
  Total merged:        12 elements
  Overrides applied:   3
  New elements:        2
  Inherited unchanged: 7
```

**Interpretation:**
- `Total merged` — Total elements processed from all parents and fragments
- `Overrides applied` — How many parent elements were replaced by child elements
- `New elements` — Elements defined only in child (not from parents)
- `Inherited unchanged` — Elements from parent kept as-is

#### `--conflicts`

Detect and show inheritance conflicts.

**Example:**
```bash
chord inspect scena program.chord --conflicts
```

**Output if no conflicts:**
```
Scena: MyScena

Conflicts Detected: 0

✓ No inheritance conflicts
```

**Output if conflicts exist:**
```
Scena: MyScena

Conflicts Detected: 2

✗ Inheritance conflict detected

  Type: METADATA_TYPE_MISMATCH
  Path: metadata.timeout
  From: BaseScena@1.0 (string)
  To: MyScena@1.0 (number)
  Suggestion: Align metadata types between parent and child

✗ Inheritance conflict detected

  Type: SCENA_INHERITANCE_CYCLE
  Path: MyScena → ParentScena → MyScena
  Suggestion: Check extends declarations for circular references
```

**Conflict Types:**
- `SCENA_INHERITANCE_CYCLE` — Inheritance forms a loop
- `SCENA_INHERITANCE_SCENA_UNKNOWN` — Parent scena doesn't exist
- `METADATA_TYPE_MISMATCH` — Parent and child have different types for same key
- `PROVIDER_CONFLICT` — Provider definitions incompatible
- `PERSONA_CONFLICT` — Persona bindings incompatible
- `STAGE_CONFLICT` — Stage definitions incompatible
- `TRANSITION_CONFLICT` — Transition definitions incompatible

#### `--traces`

Show inheritance trace events (ordered list of inheritance operations).

**Example:**
```bash
chord inspect scena program.chord --traces
```

**Output:**
```
Scena: MyScena

Inheritance Traces: 3
  [1] BaseScena@1.0.metadata.owner → MyScena@1.0.metadata.owner (override)
  [2] RootScena@1.0.providers.cache → MyScena@1.0 (inherit)
  [3] BaseScena@1.0.stages.Start → MyScena@1.0.stages.Restart (override)
```

**Trace Types:**
- `override` — Child element replaces parent element
- `inherit` — Parent element passed unchanged to child
- `merge` — Multiple elements merged (metadata/providers)

#### `--round-trip`

Verify deterministic round-trip stability: parse → IR → EffectiveIR → raise → re-parse.

**Example:**
```bash
chord inspect scena program.chord --round-trip
```

**Output if stable:**
```
Round-Trip Verification: ✓ PASSED

Stages match:    8/8
Metadata match:  5/5
Providers match: 2/2
Persona match:   1/1
```

**Output if unstable:**
```
Round-Trip Verification: ✗ FAILED

  Mismatch in stage: Start
  Original: {type: 'interact', prompt: 'Hello', ...}
  Raised:   {type: 'interact', prompt: 'Hello World', ...}
  
  Suggestion: Check stage inheritance and overrides
```

### Output Options

#### `--output {text|json|yaml}`

Output format (default: text).

- **text** — Human-readable with ANSI colors
- **json** — Machine-readable with sorted keys (deterministic)
- **yaml** — Simple key-value format

**Example:**
```bash
chord inspect scena program.chord --origins --output json
```

**JSON Output:**
```json
{
  "extends": "BaseScena@1.0",
  "origins": {
    "metadata.owner": "BaseScena@1.0",
    "metadata.timeout": "MyScena@1.0",
    "providers.llm": "BaseScena@1.0",
    "stages.Start": "MyScena@1.0"
  },
  "scena": "MyScena"
}
```

#### `--no-color`

Disable ANSI color output (useful for piping to files or logs).

**Example:**
```bash
chord inspect scena program.chord --origins --no-color > scena-origins.txt
```

#### `--encoding <encoding>`

File encoding for reading source (default: utf-8).

**Example:**
```bash
chord inspect scena program.chord --origins --encoding iso-8859-1
```

## Examples

### Show origins in text format
```bash
chord inspect scena program.chord --origins
```

### Show inheritance chain in JSON
```bash
chord inspect scena program.chord --inheritance --output json
```

### Detect conflicts
```bash
chord inspect scena program.chord --conflicts
```

### Show all inheritance diagnostics
```bash
chord inspect scena program.chord --origins --inheritance --conflicts --traces
```

### Show traces in YAML format
```bash
chord inspect scena program.chord --traces --output yaml
```

### Pipe to file without colors
```bash
chord inspect scena program.chord --origins --no-color > origins.txt
```

### Process JSON output with jq
```bash
# Show only stage origins
chord inspect scena program.chord --origins --output json | \
  jq '.origins | keys[] | select(startswith("stages"))'

# Show which elements were overridden
chord inspect scena program.chord --origins --output json | \
  jq '.origins | to_entries[] | select(.value == "MyScena@1.0")'
```

## Related Commands

- [`chord inspect assembly`](./assembly.md) — Inspect assembly inheritance
- [`chord inspect ir`](./ir.md) — Inspect intermediate representation
- [`chord inheritance`](../inheritance/index.md) — Shorthand for full diagnostics
- [`chord inspect`](./index.md) — Main inspect command

## See Also

- [User Guide: Inheritance Diagnostics](../../../user/chord/inheritance-diagnostics.md)
- [CLI Help: Inheritance Commands](../../../user/chord/cli-inheritance-help.md)
