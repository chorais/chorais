# chord config

Manage Chord configuration, defaults, and profiles.

## Synopsis

```bash
chord config <subcommand> [OPTIONS]
```

## Description

`chord config` manages Chord runtime configuration, defaults, and profiles. It includes subcommands for viewing, validating, editing, and resetting configuration.

Subcommands:
- **`list`** — Show all active configuration
- **`validate`** — Validate configuration syntax and values
- **`edit`** — Edit configuration interactively or with $EDITOR
- **`reset`** — Reset to defaults

## Subcommands

### chord config list

Show all active configuration values.

```bash
chord config list [--json] [--search <PATTERN>]
```

#### Options

- `--json` — Output in JSON format (default: text)
- `--search <PATTERN>` — Filter by key pattern (regex)
- `--secrets` — Show sensitive values (default: masked)

#### Examples

```bash
# Show all configuration
chord config list

# Show as JSON
chord config list --json

# Find timeout-related settings
chord config list --search "timeout"

# Show secrets (e.g., API keys)
chord config list --secrets
```

#### Output

```
Chord Configuration
===================

execution:
  timeout: 30s
  max_depth: 100
  determinism_check: enabled

output:
  format: json
  colors: enabled
  verbosity: normal

runtime:
  workers: 4
  memory_limit: 4GB
  cache: enabled

optimization:
  dead_code_elimination: true
  transition_merging: true
  state_hoisting: false
```

---

### chord config validate

Validate configuration files for syntax and semantic correctness.

```bash
chord config validate [--strict] [--fix] [--output {text|json}]
```

#### Options

- `--strict` — Fail on any warning (default: warnings only)
- `--fix` — Auto-fix common issues (requires write access)
- `--output {text|json}` — Output format
- `--config <FILE>` — Validate specific config file (default: active config)

#### Examples

```bash
# Validate current configuration
chord config validate

# Strict validation (fail on any issue)
chord config validate --strict

# Auto-fix issues
chord config validate --fix

# Validate specific file
chord config validate --config my-config.yaml

# JSON output for CI/CD
chord config validate --output json
```

#### Output

```
Chord Configuration Validation
===============================

Status: ✓ Valid
Warnings: 1
Errors: 0

Validation Results:
  ✓ Syntax: valid YAML
  ✓ Schema: matches chord-config.schema
  ⚠️  Value: 'memory_limit' is below recommended minimum (2GB)
  ✓ References: all paths exist

Suggestions:
  - Increase memory_limit to 2GB for better performance
  - Consider enabling 'state_hoisting' for large programs

Configuration is valid and ready to use.
```

---

### chord config edit

Edit configuration interactively or with your default $EDITOR.

```bash
chord config edit [--editor <EDITOR>] [--no-backup]
```

#### Options

- `--editor <EDITOR>` — Override $EDITOR environment variable
- `--no-backup` — Don't create backup before editing
- `--validate` — Validate after editing and revert on error

#### Examples

```bash
# Open in $EDITOR
chord config edit

# Use specific editor
chord config edit --editor vim

# Edit with automatic validation
chord config edit --validate

# Edit without creating backup
chord config edit --no-backup
```

---

### chord config reset

Reset configuration to default values.

```bash
chord config reset [--profile <PROFILE>] [--dry-run] [--backup]
```

#### Options

- `--profile {default|development|production|minimal}` — Which profile to reset to
  - `default` — Standard configuration
  - `development` — Development mode (verbose, no optimizations)
  - `production` — Production mode (optimized, minimal logging)
  - `minimal` — Minimal configuration
- `--dry-run` — Show what would be changed without applying
- `--backup` — Create backup of current config before reset

#### Examples

```bash
# Reset to defaults
chord config reset

# Show what would change
chord config reset --dry-run

# Reset to production profile with backup
chord config reset --profile production --backup

# Reset to minimal config
chord config reset --profile minimal
```

#### Output (with --dry-run)

```
Configuration Reset - Dry Run
==============================

Would reset to profile: 'default'
Current config: /home/user/.chord/config.yaml
Backup would be created at: /home/user/.chord/config.yaml.bak

Changes:
  execution.timeout: 30s → 60s
  output.verbosity: verbose → normal
  runtime.workers: 2 → 4
  optimization.dead_code_elimination: false → true

✓ Preview complete. Run without --dry-run to apply.
```

## Arguments

None for main command. Subcommands have their own arguments.

## Options (Global)

- `--config <FILE>` — Use specific config file (overrides default location)
- `--no-color` — Disable ANSI colors
- `--output {text|json|yaml}` — Output format (default: text)

## Configuration File Locations

Chord looks for configuration in this order:

1. `$CHORD_CONFIG` environment variable
2. `./.chord/config.yaml` — Project-local config
3. `$HOME/.chord/config.yaml` — User config
4. `/etc/chord/config.yaml` — System config (Unix/Linux)
5. Built-in defaults

## Examples

### List all timeout settings

```bash
chord config list --search "timeout" --json
```

### Validate and fix configuration

```bash
chord config validate --fix
```

### Edit with vim and validate after

```bash
chord config edit --editor vim --validate
```

### Reset to development profile with backup

```bash
chord config reset --profile development --backup
```

### Show production defaults

```bash
chord config list --search "." --profile production
```

## Output Format

### Text Format (default)

```
Configuration Setting: execution.timeout
Value: 30s
Source: ~/.chord/config.yaml
Description: Maximum execution time
```

### JSON Format

```json
{
  "execution": {
    "timeout": "30s",
    "max_depth": 100,
    "determinism_check": "enabled"
  },
  "output": {
    "format": "json",
    "colors": true,
    "verbosity": "normal"
  }
}
```

### YAML Format

```yaml
execution:
  timeout: 30s
  max_depth: 100
  determinism_check: enabled
output:
  format: json
  colors: true
  verbosity: normal
```

## Environment Variables

- `CHORD_CONFIG` — Override default config file location
- `EDITOR` — Editor for `chord config edit` (default: $EDITOR or `nano`)
- `NO_COLOR` — Disable ANSI colors

## Error Codes

- `0` — Success
- `1` — Configuration error (validation failed)
- `2` — File not found
- `3` — Permission denied
- `4` — Invalid subcommand
- `5` — Edit cancelled by user

## Related Commands

- [`chord run`](../run/index.md) — Execute program with active config
- [`chord test`](../test/index.md) — Run tests with active config
- [`chord explain`](../explain/index.md) — Show diagnostics

## See Also

- [Configuration Guide](../../../guides/configuration.md)
- [Environment Variables](../../../guides/configuration.md)
- [Chord Language Guide](../../../user/chord/01-getting-started.md)
