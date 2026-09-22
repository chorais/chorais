# Configuration Guide

Managing Chord defaults and workspace configuration — viewing, validating, editing, and resetting configuration files.

## Quick Start

```bash
# View the current configuration and defaults
chord config list

# Validate configuration files
chord config validate

# Edit the user configuration file
chord config edit

# Reset configuration to built-in defaults
chord config reset
```

## Concepts

Chorais uses a layered configuration system:

- **Built-in defaults** — compiled into the runtime. These are the baseline values for governance, scena, chorus, persona, and other categories.
- **User configuration** — stored at `~/.chorais/config.yaml`. Overrides built-in defaults for your user account.
- **Project configuration** — stored at `./chorais.yaml` in the project root. Overrides user configuration for a specific project.

The **Defaults Registry** (`chord/defaults.py`) is the engine that resolves these layers. When you run `chord config list`, you see the effective values after all layers are merged.

Configuration categories include:

- **Governance** — `immutable`, `posture`, `requires_governance_contract`
- **Scena** — `name`, `stages`, `input`, `output`, `metadata`
- **Chorus** — `name`, `personas`, `routing`
- **Persona** — agent definitions and capabilities

## Prerequisites

- The toolchain installed
- Understanding of which configuration layer you want to modify (user vs. project)

## Step-by-Step Workflow

### 1. View the current configuration

```bash
chord config list
```

This shows the effective defaults and the configuration file locations.

### 2. View specific sections

```bash
# Only persona defaults
chord config list --persona-only

# Only config file locations
chord config list --sources-only

# Machine-readable output
chord config list --format json
chord config list --format yaml
```

### 3. Validate configuration files

```bash
chord config validate
```

This checks that your configuration files are well-formed and consistent with the defaults schema.

### 4. Edit the user configuration

```bash
chord config edit
```

This opens `~/.chorais/config.yaml` in your `$EDITOR`.

### 5. Edit the project configuration

```bash
chord config edit --project
```

This opens `./chorais.yaml` in your `$EDITOR`.

### 6. Reset to defaults

```bash
chord config reset
```

This restores built-in defaults. Use `--force` to skip the confirmation prompt:

```bash
chord config reset --force
```

## Example: Viewing Configuration

```bash
$ chord config list

Defaults Registry Status
======================================================================

Configuration Files:
  /Users/you/.chorais/config.yaml      [NOT FOUND]
  /Users/you/project/chorais.yaml      [NOT FOUND]

GOVERNANCE DEFAULTS
======================================================================
  immutable                      False
  posture                        "default"
  requires_governance_contract   False

SCENA DEFAULTS
======================================================================
  name                           "default_scena"
  stages                         []
  ...
```

## Best Practices

- **Prefer project config over user config** for team-shared settings — commit `chorais.yaml` to version control.
- **Keep user config minimal** — only override what differs from defaults.
- **Validate after editing** — run `chord config validate` after any manual edit.
- **Use `--format json`** for programmatic access to configuration.
- **Document non-default settings** — a comment in `chorais.yaml` explaining *why* a default was overridden helps future maintainers.

## Common Issues & Troubleshooting

| Problem | Solution |
|---------|----------|
| Config file not found | `chord config list --sources-only` shows expected locations |
| Validation errors | Fix the offending key; run `chord config validate` to re-check |
| Changes not taking effect | Confirm you edited the correct layer (user vs. project) |
| Want to start fresh | `chord config reset --force` |

## Performance Considerations

- Configuration is loaded once at startup; there is no runtime cost to having many defaults.
- Keep `chorais.yaml` small and focused — large files are harder to review and validate.

## Advanced Topics

- [Workspace Guide](workspace.md) — organizing projects and workspaces
- [Namespace Organization Guide](namespace-organization.md) — namespaces for versioned storage
- [Security Guide](security.md) — securing configuration

## See Also

- Related CLI commands: `chord config list`, `chord config validate`, `chord config edit`, `chord config reset`
- Related guides: [Getting Started](getting-started.md), [Workspace](workspace.md)
- Reference: [chord config](../cli/chord/config/index.md), [Config Commands](../cli/config-commands.md)
- Examples: [Defaults Registry](../chord/defaults.py)
