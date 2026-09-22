# Chorais Config Commands

**CLI Reference for Configuration Management**

The `chorais config` command group lets you manage Chorais configuration through four simple commands: `list`, `validate`, `edit`, and `reset`.

---

## Overview

Configuration in Chorais uses a **2-tier hierarchy**:

1. **User defaults** (`~/.chorais/config.yaml`) — Applied to all projects on your system
2. **Project defaults** (`./chorais.yaml` in your current directory) — Override user defaults for a specific project

Project settings always take precedence over user settings, allowing you to customize per-project without affecting your global setup.

---

## Configuration File Format

Both `~/.chorais/config.yaml` and `./chorais.yaml` use YAML format with the following structure:

```yaml
defaults:
  persona:
    metadata:
      model: "gpt-4.1"              # Default LLM model
      temperature: 0.2              # Default sampling temperature
      max_tokens: 4096              # Default max output tokens
      top_p: 1.0                    # Default nucleus sampling
      frequency_penalty: 0.0        # Default frequency penalty
      presence_penalty: 0.0         # Default presence penalty
      system_prompt: ""             # Default system prompt
      capabilities: []              # Default capabilities list
      governance_tags: []           # Default governance tags
      provenance_tags: []           # Default provenance tags

  governance:
    posture: "default"              # Governance mode
    immutable: false                # Whether configs are immutable

# Add other sections as needed (scena, chorus, memory, cluster, assembly)
```

### Metadata Keys (Persona)

| Key | Type | Default | Purpose |
|-----|------|---------|---------|
| `model` | string | `"gpt-4.1"` | LLM model identifier |
| `temperature` | float | `0.2` | Sampling temperature (0.0-2.0) |
| `max_tokens` | int | `4096` | Maximum output tokens |
| `top_p` | float | `1.0` | Nucleus sampling parameter (0.0-1.0) |
| `frequency_penalty` | float | `0.0` | Frequency penalty (-2.0-2.0) |
| `presence_penalty` | float | `0.0` | Presence penalty (-2.0-2.0) |
| `system_prompt` | string | `""` | Default system prompt |
| `capabilities` | array | `[]` | Available capabilities |
| `governance_tags` | array | `[]` | Governance-related tags |
| `provenance_tags` | array | `[]` | Provenance tracking tags |

---

## Commands

### `chorais config list`

Show all loaded defaults and configuration file locations.

**Syntax:**
```bash
chorais config list [OPTIONS]
```

**Options:**
- `--format {text,json,yaml}` — Output format (default: `text`)
- `--persona-only` — Show only persona defaults
- `--sources-only` — Show only config file locations
- `--help` — Show command help

**Examples:**

Show all defaults in text format:
```bash
$ chorais config list
Defaults Registry Status
======================================================================

Configuration Files:
  /Users/you/.chorais/config.yaml      [NOT FOUND]
  /Users/you/project/chorais.yaml      [NOT FOUND]

PERSONA DEFAULTS
======================================================================
  model                          "gpt-4.1"
  temperature                    0.2
  max_tokens                     4096
  ...
```

Show only persona defaults:
```bash
$ chorais config list --persona-only
```

Show in JSON format:
```bash
$ chorais config list --format json
{
  "persona": {
    "metadata": {
      "model": "gpt-4.1",
      "temperature": 0.2,
      ...
    }
  },
  "governance": {...},
  ...
}
```

Show only where configs are loaded from:
```bash
$ chorais config list --sources-only
Config File Sources
======================================================================
  /Users/you/.chorais/config.yaml      [NOT FOUND]
  /Users/you/project/chorais.yaml      [LOADED] (2026-09-17 14:30:22)
```

---

### `chorais config validate`

Validate your configuration files for syntax and correctness.

**Syntax:**
```bash
chorais config validate [OPTIONS]
```

**Options:**
- `--help` — Show command help

**Exit Codes:**
- `0` — All configs valid
- `1` — One or more configs invalid

**Examples:**

Validate current configuration:
```bash
$ chorais config validate
Config Validation Report
======================================================================

User Config:  /Users/you/.chorais/config.yaml
  ℹ️  File not found (optional)

Project Config: /Users/you/project/chorais.yaml
  ✅ Valid YAML syntax
  ✅ Contains 'defaults' section

Validation Result
======================================================================
✅ All configs valid
```

Invalid YAML syntax:
```bash
$ chorais config validate
Config Validation Report
======================================================================

User Config:  /Users/you/.chorais/config.yaml
  ✅ Valid YAML syntax

Project Config: /Users/you/project/chorais.yaml
  ❌ YAML syntax error: mapping values are not allowed here
    in "/Users/you/project/chorais.yaml", line 5, column 10

Validation Result
======================================================================
❌ Validation failed (1 error)
  ❌ YAML syntax error: ...
```

---

### `chorais config edit`

Open your configuration file in your default editor (`$EDITOR`).

**Syntax:**
```bash
chorais config edit [OPTIONS]
```

**Options:**
- `--project` — Edit project config (`./chorais.yaml`) instead of user config
- `--help` — Show command help

**Environment Variables:**
- `EDITOR` — Editor command to use (defaults to `nano` if not set)

**Examples:**

Edit user config (opens `~/.chorais/config.yaml`):
```bash
$ chorais config edit
Created new user config file: /Users/you/.chorais/config.yaml
Opening user config in editor: /Users/you/.chorais/config.yaml
```

Edit project config:
```bash
$ chorais config edit --project
Opening project config in editor: /Users/you/project/chorais.yaml
```

Use specific editor:
```bash
$ EDITOR=vim chorais config edit
Opening user config in editor: /Users/you/.chorais/config.yaml
# Opens in vim
```

**Note:** If the config file doesn't exist, a template will be created automatically.

---

### `chorais config reset`

Reset configuration to built-in defaults (backs up existing files first).

**Syntax:**
```bash
chorais config reset [OPTIONS]
```

**Options:**
- `--force` — Skip confirmation prompt
- `--help` — Show command help

**Examples:**

Reset with confirmation:
```bash
$ chorais config reset
Config Reset
======================================================================

⚠️  This will backup and remove your configuration files.

Files to backup and remove:
  • /Users/you/.chorais/config.yaml
  • /Users/you/project/chorais.yaml

Backups will be saved:
  • /Users/you/.chorais/config.yaml.backup.20260917_143022
  • /Users/you/project/chorais.yaml.backup.20260917_143022

Continue? [y/N]: y
✅ Backed up and removed: /Users/you/.chorais/config.yaml
✅ Backed up and removed: /Users/you/project/chorais.yaml

✅ Configuration reset to built-in defaults
Backups saved with timestamp: 20260917_143022
```

Reset without confirmation:
```bash
$ chorais config reset --force
# Files are backed up and removed without prompting
```

---

## Workflows

### Workflow 1: Set Up User Defaults

Initialize your global configuration:

```bash
# 1. Edit user config
chorais config edit

# 2. Add your preferred settings (model, temperature, etc.)
# 3. Save and exit

# 4. Verify settings are loaded
chorais config list --persona-only

# 5. Validate syntax
chorais config validate
```

### Workflow 2: Override for a Project

Customize settings for a specific project:

```bash
cd /path/to/project

# 1. Create project config that overrides user defaults
chorais config edit --project

# 2. Add project-specific overrides (e.g., different model)
# 3. Save and exit

# 4. Verify both configs are loaded (project takes precedence)
chorais config list --format json | jq '.persona'

# 5. Validate
chorais config validate
```

### Workflow 3: Debug Configuration Issues

Troubleshoot config problems:

```bash
# 1. Show all loaded defaults and file locations
chorais config list --sources-only

# 2. Validate for syntax errors
chorais config validate

# 3. Show full defaults in readable format
chorais config list

# 4. Show in JSON for programmatic use
chorais config list --format json

# 5. If broken, reset to defaults
chorais config reset
```

---

## Troubleshooting

### "File not found" when editing

**Problem:** `chorais config edit` says file not found.

**Solution:** The command automatically creates the file if it doesn't exist. If it still fails, check that the directory exists:
```bash
mkdir -p ~/.chorais
```

### Invalid YAML error

**Problem:** `chorais config validate` shows "YAML syntax error".

**Solution:** Check your YAML syntax. Common issues:
- Inconsistent indentation (use spaces, not tabs)
- Missing colons after keys
- Quotes around strings (required if string contains special characters)

Example of valid YAML:
```yaml
defaults:
  persona:
    metadata:
      model: "gpt-4.1"
      temperature: 0.2
```

### Changes not taking effect

**Problem:** Updated config file but changes don't appear in `chord` commands.

**Solution:** Configuration is loaded at startup. You may need to:
1. Restart your terminal session
2. Run a new `chord` command
3. Or manually reload by running `chorais config list` to verify changes were saved

### $EDITOR not working

**Problem:** `chorais config edit` can't find your editor.

**Solution:** Ensure `$EDITOR` environment variable is set:
```bash
# Check current editor
echo $EDITOR

# Set editor (add to ~/.bashrc or ~/.zshrc for persistence)
export EDITOR=nano    # or vim, code, emacs, etc.
```

---

## Best Practices

1. **Start with user defaults** — Set up `~/.chorais/config.yaml` with your preferred settings once, then use them everywhere.

2. **Use project config for overrides** — Only add `./chorais.yaml` when a specific project needs different settings.

3. **Validate before committing** — Run `chorais config validate` to catch syntax errors early.

4. **Keep backups** — The `reset` command automatically backs up your configs. Old backups are timestamped so you can recover them if needed.

5. **Use JSON for scripts** — When integrating with other tools, use `chorais config list --format json` for reliable parsing.

6. **Document overrides** — If you have project-specific `chorais.yaml`, add comments explaining why:
   ```yaml
   # Use GPT-4-turbo for this project's higher accuracy requirement
   defaults:
     persona:
       metadata:
         model: "gpt-4-turbo"
   ```

---

## Integration with Chorais Runtime

Chorais automatically loads these defaults when you run commands. For example:

```bash
# If you haven't specified a persona in your Chord file,
# Chorais fills in defaults from the registry:
chorais run my_script.chord
# Uses temperature=0.2, model=gpt-4.1, max_tokens=4096 (from defaults)

# Project config overrides take precedence:
# If ~/chorais/chorais.yaml sets temperature=0.8,
# that overrides your user default of 0.2
```

---

## See Also

- **Configuration Loading:** `chord/defaults.py` — Registry implementation
- **Assembly & Persona:** `docs/design/` — Learn about Assembly and persona metadata
- **Runtime Behavior:** `chord/bootstrap/` — How defaults are applied at runtime

---

**Last Updated:** 2026-09-17  
**Status:** Phase 2 (CLI Integration) — ✅ Complete  
**Related Issue:** HITL-3 Batch H.2 Phase 2
