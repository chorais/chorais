# Chord Inheritance Diagnostics Guide

**Phase:** H.3.4 (Batch H.3)  
**Status:** Completed  
**Last Updated:** 2026-09-18

---

## Overview

The Chord inheritance diagnostics system provides tools to inspect, validate, and understand scena and assembly inheritance relationships. These tools help you:

- Trace where inherited elements come from
- Understand the parent-child relationships between scenas and assemblies
- Detect and resolve inheritance conflicts
- Verify round-trip determinism
- Debug complex inheritance chains

---

## Quick Start

### Inspect Origins (Where Did This Come From?)

```bash
chord inspect scena program.chord --origins
chord inspect assembly program.chord --origins
```

**Output:**
```
Scena: MyScena

Origins:
  metadata.owner                 → BaseScena@1.0
  providers.llm                  → BaseScena@1.0
  stages.Start                   → MyScena@1.0
  stages.Process                 → BaseScena@1.0
```

### Show Full Inheritance Chain

```bash
chord inspect scena program.chord --inheritance
```

**Output:**
```
Scena: MyScena

Parent Chain:
  RootScena@1.0 → BaseScena@1.0 → MyScena@1.0

Merge Report:
  Total merged:        12 elements
  Overrides applied:   3
  New elements:        2
  Inherited unchanged: 7
```

### Detect Inheritance Conflicts

```bash
chord inspect scena program.chord --conflicts
```

**Output:**
```
Scena: MyScena

Conflicts Detected: 0

✓ No inheritance conflicts
```

### Show Inheritance Traces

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

### Shorthand: Full Inheritance Diagnostics

```bash
chord inheritance scena program.chord
```

This is equivalent to:
```bash
chord inspect scena program.chord --origins --inheritance --conflicts --traces
```

---

## Command Reference

### `chord inspect scena <file.chord> [FLAGS]`

Inspect a specific scena's inheritance semantics.

**Flags:**
- `--origins` — Show origin map (where each element came from)
- `--inheritance` — Show parent chain + merge report
- `--conflicts` — Show inheritance conflicts
- `--traces` — Show InheritanceTrace events
- `--round-trip` — Verify deterministic round-trip stability
- `--output {text|json|yaml}` — Output format (default: text)
- `--no-color` — Disable ANSI color output

**Examples:**

```bash
# Show origins in text format (default)
chord inspect scena program.chord --origins

# Show inheritance in JSON format
chord inspect scena program.chord --inheritance --output json

# Show conflicts in YAML format
chord inspect scena program.chord --conflicts --output yaml

# Disable colors (useful for piping to files or non-terminal output)
chord inspect scena program.chord --origins --no-color

# Combine multiple flags
chord inspect scena program.chord --origins --inheritance --conflicts
```

### `chord inspect assembly <file.chord> [FLAGS]`

Inspect assembly-level inheritance semantics. Supports the same flags as scena inspection.

```bash
chord inspect assembly program.chord --origins
chord inspect assembly program.chord --inheritance --output json
```

### `chord inheritance scena <file.chord> [FLAGS]`

Shorthand command that shows all inheritance diagnostics at once.

**Flags:**
- `--quiet` — Only show conflicts (suppress origins, inheritance, traces)
- `--output {text|json|yaml}` — Output format (default: text)
- `--no-color` — Disable ANSI color output

**Examples:**

```bash
# Full diagnostics
chord inheritance scena program.chord

# Quiet mode (conflicts only)
chord inheritance scena program.chord --quiet

# JSON output
chord inheritance scena program.chord --output json

# Disable colors
chord inheritance scena program.chord --no-color
```

### `chord inheritance assembly <file.chord> [FLAGS]`

Same as scena but for assemblies.

```bash
chord inheritance assembly program.chord
chord inheritance assembly program.chord --quiet --output json
```

---

## Understanding Output Formats

### Text Format (Default)

Human-readable tables with clear section headers. Best for interactive terminal use.

```
Scena: MyScena

Origins:
  metadata.owner                 → BaseScena@1.0
  providers.llm                  → BaseScena@1.0
  
Merge Report:
  Total merged:        2 elements
  Overrides applied:   1
  New elements:        1
  Inherited unchanged: 0
```

### JSON Format

Deterministic JSON output with sorted keys. Best for programmatic processing.

```bash
chord inspect scena program.chord --origins --output json
```

```json
{
  "extends": "BaseScena@1.0",
  "origins": {
    "metadata.owner": "BaseScena@1.0",
    "providers.llm": "BaseScena@1.0"
  },
  "scena": "MyScena"
}
```

### YAML Format

Simple key-value YAML output. Good for quick visual parsing.

```bash
chord inspect scena program.chord --origins --output yaml
```

```yaml
scena: MyScena
extends: BaseScena@1.0
origins:
  metadata.owner: BaseScena@1.0
  providers.llm: BaseScena@1.0
```

---

## Understanding Origins

An **origin** tells you where each element in a merged scena came from.

### Origin Path Format

Origins are expressed as dot-separated paths:

```
<section>.<key>
```

**Sections:**
- `metadata.*` — Metadata keys
- `providers.*` — Provider configurations
- `safety` — Safety block
- `persona` — Persona binding
- `stages.*` — Stage definitions
- `transitions.*` — Transition definitions

**Examples:**
```
metadata.owner           → Owner field in metadata
providers.llm            → LLM provider configuration
stages.Start             → Start stage definition
transitions.Start→Retry  → Transition from Start to Retry
```

### Reading Origin Maps

An origin map tells you where each element came from during merging:

```
Origins:
  metadata.owner → BaseScena@1.0
  stages.Start   → MyScena@1.0
```

This means:
- `metadata.owner` was inherited from `BaseScena@1.0` (parent)
- `stages.Start` was defined in `MyScena@1.0` (current scena)

---

## Understanding Merge Reports

A **merge report** summarizes how fragments and parent scenas were merged.

```
Merge Report:
  Total merged:        12 elements
  Overrides applied:   3
  New elements:        2
  Inherited unchanged: 7
```

**Interpretation:**
- `Total merged` — Total number of elements processed
- `Overrides applied` — How many parent elements were overridden by child elements
- `New elements` — Elements defined only in the child (not inherited)
- `Inherited unchanged` — Elements from parent that were kept as-is

---

## Understanding Inheritance Traces

An **inheritance trace** shows the exact mechanism by which an element was inherited or overridden.

```
Inheritance Traces: 3
  [1] BaseScena@1.0.metadata.owner → MyScena@1.0.metadata.owner (override)
  [2] RootScena@1.0.providers.cache → MyScena@1.0 (inherit)
  [3] BaseScena@1.0.stages.Start → MyScena@1.0.stages.Restart (override)
```

**Trace Types:**
- `override` — Child element replaces parent element
- `inherit` — Parent element is kept in child
- `merge` — Metadata or provider keys are merged

---

## Detecting and Fixing Inheritance Conflicts

Conflicts occur when:
1. A child and parent have incompatible type definitions
2. Multiple parents provide conflicting metadata or providers
3. A cycle is detected in the inheritance chain
4. A parent scena doesn't exist

### Example Conflict

```
Conflicts Detected: 1

✗ Inheritance conflict detected

  Type: METADATA_TYPE_MISMATCH
  Path: metadata.timeout
  From: BaseScena@1.0 (string)
  To: MyScena@1.0 (number)
  Suggestion: Align metadata types between parent and child
```

### Resolving Conflicts

1. **Type Mismatches** — Ensure child and parent use the same data types for metadata/providers
2. **Unknown Parents** — Verify parent scena exists and is spelled correctly
3. **Cycles** — Check that inheritance doesn't form a loop (A extends B extends A)
4. **Provider Conflicts** — If two parents define the same provider differently, child must override consistently

---

## Round-Trip Verification

The `--round-trip` flag verifies that a scena can be parsed, merged, built into EffectiveIR, and raised back to Chord syntax deterministically.

```bash
chord inspect scena program.chord --round-trip
```

**Output:**
```
Round-Trip Verification: ✓ PASSED

Stages match:    8/8
Metadata match:  5/5
Providers match: 2/2
Persona match:   1/1
```

If round-trip fails:
```
Round-Trip Verification: ✗ FAILED

  Mismatch in stage: Start
  Original: {type: 'interact', prompt: 'Hello', ...}
  Raised:   {type: 'interact', prompt: 'Hello', ...}
  
  Suggestion: Check stage inheritance and overrides
```

---

## Common Patterns

### Pattern 1: Simple Inheritance

**program.chord:**
```chord
scena BaseFlow {
  stages:
    Start: { type: "interact" }
}

scena MyFlow extends BaseFlow {
  stages:
    Process: { type: "query" }
}
```

**Inspect Origins:**
```bash
chord inspect scena program.chord --origins

Scena: MyFlow

Origins:
  stages.Start → BaseFlow@1.0
  stages.Process → MyFlow@1.0
```

### Pattern 2: Metadata Inheritance + Override

**program.chord:**
```chord
scena BaseFlow {
  metadata:
    owner: "team-a"
    timeout: 30
}

scena MyFlow extends BaseFlow {
  metadata:
    owner: "team-b"
}
```

**Inspect Inheritance:**
```bash
chord inspect scena program.chord --inheritance

Merge Report:
  Total merged:        2 elements
  Overrides applied:   1
  New elements:        0
  Inherited unchanged: 1
```

The `owner` was overridden, but `timeout` was inherited unchanged.

### Pattern 3: Provider Configuration

**program.chord:**
```chord
scena BaseFlow {
  providers:
    llm: { type: "claude" }
}

scena MyFlow extends BaseFlow {
  providers:
    llm: { type: "claude", model: "claude-opus" }
}
```

**Inspect Origins:**
```bash
chord inspect scena program.chord --origins --output json

{
  "extends": "BaseFlow@1.0",
  "origins": {
    "providers.llm": "MyFlow@1.0"
  },
  "scena": "MyFlow"
}
```

---

## Troubleshooting

### "Scena not found" Error

```
Error: Failed to build EffectiveIR for scena
Suggestion: Verify the .chord file contains a scena declaration
```

**Solution:** Ensure your .chord file has a `scena` block at the top level.

### "Invalid inheritance chain" Error

```
Error: Inheritance conflict detected
  Type: SCENA_INHERITANCE_CYCLE
  Path: MyScena → BaseScena → MyScena
```

**Solution:** Check that your extends declarations don't form a cycle.

### "Parent scena unknown" Error

```
Error: Inheritance conflict detected
  Type: SCENA_INHERITANCE_SCENA_UNKNOWN
  Reference: UnknownScena@1.0
```

**Solution:** Verify the parent scena name is spelled correctly and exists in the file.

### Output is blank or shows "(none)"

This is expected for scenas without inheritance. If you expect inheritance:
- Verify the scena has an `extends` clause
- Check that the parent scena is in the same file or imported correctly

---

## Integration with CI/CD

### GitHub Actions Example

```yaml
- name: Check scena inheritance
  run: |
    chord inspect scena src/program.chord --conflicts --quiet
    if [ $? -ne 0 ]; then
      echo "Inheritance conflicts detected"
      exit 1
    fi
```

### Pre-commit Hook Example

```bash
#!/bin/bash
# .git/hooks/pre-commit

for file in $(git diff --cached --name-only --diff-filter=ACM | grep '\.chord$'); do
  chord inspect scena "$file" --conflicts --quiet || exit 1
  chord inspect scena "$file" --round-trip --quiet || exit 1
done
```

---

## Performance Notes

- **Origins inspection:** < 100ms per scena
- **Inheritance chain inspection:** < 200ms per scena
- **Conflict detection:** < 150ms per scena
- **Round-trip verification:** < 500ms per scena

For files with > 50 scenas, batch processing may be preferable:

```bash
for scena in *.chord; do
  echo "=== $scena ==="
  chord inspect scena "$scena" --conflicts --quiet
done
```

---

## See Also

- [Chord Language Reference](../references/chord-language.md)
- [Scena Inheritance Design](../architecture/scena-inheritance.md)
- [Assembly Inheritance](../references/assembly-inheritance.md)
- [Batch H.3 Implementation Guide](../implementation/batch-h3.md)

---

## Support & Feedback

For issues or questions about inheritance diagnostics:

1. Run `chord --help` to see all available commands
2. Run `chord inspect --help` for detailed flag documentation
3. Check the [Chord GitHub Issues](https://github.com/chorais/chord/issues)
4. See [Contributing Guide](../../CONTRIBUTING.md)
