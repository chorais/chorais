# HITL-3 Batch H.2 Phase 2: CLI Integration — Opening Prompt

**Date:** 2026-09-17  
**Status:** 🟡 KICKOFF  
**Phase:** Phase 2 (CLI Integration)  
**Audience:** Implementation team

---

## 🎯 Phase 2 Objective

Implement CLI tools for managing the unified DefaultsRegistry system created in Phase 1.

**Goal:** Enable users to view, validate, edit, and reset configuration through simple command-line commands.

**Scope:** Four new CLI commands:
1. `chorais config list` — Show loaded defaults
2. `chorais config validate` — Check YAML syntax  
3. `chorais config edit` — Open config in editor
4. `chorais config reset` — Restore built-in defaults

---

## 📋 Phase 2 Deliverables

### 1. CLI Commands Module (New)
**File:** `chord/cli_helpers/config_commands.py` (New, ~200 lines)
- `list_command()` — Show all loaded defaults
- `validate_command()` — Check config file validity
- `edit_command()` — Open config in editor  
- `reset_command()` — Restore defaults

### 2. CLI Integration (Update Existing)
**File:** `chord/cli.py` (Update, ~30 lines)
- Add `config` subcommand group
- Wire all 4 commands
- Handle CLI arguments

### 3. Test Suite (New)
**File:** `tests/test_defaults_registry_cli.py` (New, ~400 lines)
- 15+ unit tests
- 3+ integration tests
- Full command coverage

### 4. Documentation (New)
- `docs/cli/config-commands.md` — User guide
- `SESSION-LOG.md` — Session log for Phase 2

---

## 🔑 Command Specifications

### Command 1: `chorais config list`

**Purpose:** Show all currently loaded defaults

**Example Output:**
```
Defaults Registry Status
═══════════════════════════════════════════════════

User Config:    ~/.chorais/config.yaml  [LOADED]
Project Config: ./chorais.yaml          [LOADED]

PERSONA METADATA DEFAULTS:
  model:                   gpt-4-turbo
  temperature:             0.5
  max_tokens:              8192
  
... (other sections)
```

**Options:**
- `--format json|yaml|text` (default: text)
- `--persona-only` — Show only persona section
- `--sources-only` — Show only config file locations

---

### Command 2: `chorais config validate`

**Purpose:** Check YAML syntax and schema validity

**Example Output:**
```
Config Validation Report
═══════════════════════════════════════════════════

User Config:    ~/.chorais/config.yaml
  ✅ Valid YAML syntax
  ✅ Schema valid

Project Config: ./chorais.yaml
  ✅ Valid YAML syntax
  ✅ Schema valid

Result: ✅ All configs valid
```

**Exit Codes:**
- `0` — All valid
- `1` — Syntax errors
- `2` — Schema errors

---

### Command 3: `chorais config edit`

**Purpose:** Open config file in default editor

**Behavior:**
- Opens `~/.chorais/config.yaml` by default
- `--project` flag opens `./chorais.yaml`
- Creates file with template if missing
- Uses `$EDITOR` environment variable
- Falls back to `nano` if not set

---

### Command 4: `chorais config reset`

**Purpose:** Restore built-in defaults

**Behavior:**
- Backup existing configs before removing
- Confirm with user before deletion
- `--force` flag skips confirmation
- Backups saved as `config.yaml.backup.TIMESTAMP`

---

## 🏗️ Implementation Architecture

### CLI Integration Point

```python
# In chord/cli.py
@cli.group()
def config():
    """Manage configuration."""
    pass

@config.command()
@click.option('--format', type=click.Choice(['text', 'json', 'yaml']))
def list(format):
    """Show loaded defaults."""
    from chord.cli_helpers.config_commands import list_command
    list_command(format=format)

@config.command()
def validate():
    """Validate config files."""
    from chord.cli_helpers.config_commands import validate_command
    validate_command()

@config.command()
@click.option('--project', is_flag=True)
def edit(project):
    """Edit config file."""
    from chord.cli_helpers.config_commands import edit_command
    edit_command(project=project)

@config.command()
@click.option('--force', is_flag=True)
def reset(force):
    """Reset to built-in defaults."""
    from chord.cli_helpers.config_commands import reset_command
    reset_command(force=force)
```

---

## 📊 Test Strategy

### Unit Tests (15-20 tests)

1. **list_command** (4 tests)
   - Text format output
   - JSON format output
   - YAML format output
   - Missing config files

2. **validate_command** (4 tests)
   - Valid configuration
   - Invalid YAML syntax
   - Invalid schema
   - Missing optional sections

3. **edit_command** (4 tests)
   - Edit user config
   - Edit project config
   - Create new file
   - Handle $EDITOR variable

4. **reset_command** (4 tests)
   - Backup creation
   - File removal
   - Confirmation dialog
   - --force flag

### Integration Tests (3+ tests)

1. Full workflow: list → validate → edit → list → reset
2. CLI argument parsing and option handling
3. Error handling and user messaging

---

## 🔧 Implementation Steps

**Step 1: Create CLI Command Module** (1.5 hours)
- Create `chord/cli_helpers/config_commands.py`
- Implement all 4 commands
- Add output formatting (text/JSON/YAML)
- Add error handling

**Step 2: Integrate with CLI** (0.5 hours)
- Update `chord/cli.py`
- Add config subcommand group
- Wire commands with Click decorators
- Test command discovery

**Step 3: Create Test Suite** (2-3 hours)
- Create `tests/test_defaults_registry_cli.py`
- Write 15+ unit tests
- Write 3+ integration tests
- Verify all tests pass

**Step 4: Documentation** (1 hour)
- Create `docs/cli/config-commands.md`
- Add usage examples
- Document options and flags
- Troubleshooting guide

**Step 5: Verification** (30 min)
- Run full test suite
- Manual CLI testing
- Verify all 4 commands work
- Check --help output

**Total Estimated:** 5-7 hours

---

## 📋 Acceptance Criteria

- ✅ All 4 commands implemented (`list`, `validate`, `edit`, `reset`)
- ✅ All commands have proper `--help` documentation
- ✅ 15+ unit tests written and passing
- ✅ 3+ integration tests written and passing
- ✅ Output formatting is user-friendly
- ✅ Error messages are helpful
- ✅ Documentation complete and clear
- ✅ No breaking changes to existing CLI
- ✅ All 83 original tests still passing
- ✅ Cross-platform compatible (Windows/Mac/Linux)

---

## 🚀 Success Metrics

| Metric | Target | 
|--------|--------|
| CLI commands | 4/4 implemented |
| Unit tests | 15+ passing |
| Integration tests | 3+ passing |
| All tests | 100+ passing total |
| Documentation | 100% complete |
| Regressions | 0 breaks |

---

## ⚠️ Constraints

- ✅ No breaking changes to existing CLI
- ✅ Backward compatible with Phase 1
- ✅ No new dependencies (use existing click, pathlib)
- ✅ Cross-platform (Windows/macOS/Linux)
- ✅ No hardcoded paths
- ✅ User-friendly output

---

## 🎯 Ready to Begin Phase 2?

**Status:** READY ✅

All requirements are clear, scope is defined, acceptance criteria specified.

**Next:** Start Step 1 - Create CLI Command Module

