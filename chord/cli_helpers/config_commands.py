"""
CLI Commands for Defaults Registry Management (Phase 2)

Provides user-friendly CLI tools for:
- Listing loaded defaults
- Validating configuration files
- Editing configuration files
- Resetting to built-in defaults
"""

from __future__ import annotations

import json
import subprocess
import sys
from datetime import datetime
from pathlib import Path
from typing import Optional, Literal

import click
import yaml

from chord.defaults import get_defaults


# ============================================================================
# Output Formatting Helpers
# ============================================================================

def format_value(value, indent=0) -> str:
    """Format a value for display."""
    prefix = "  " * indent
    
    if isinstance(value, dict):
        lines = []
        for k, v in sorted(value.items()):
            formatted_v = format_value(v, indent + 1)
            if isinstance(v, dict):
                lines.append(f"{prefix}{k}:")
                lines.append(formatted_v)
            else:
                lines.append(f"{prefix}{k:30} {formatted_v}")
        return "\n".join(lines)
    elif isinstance(value, list):
        if not value:
            return "[]"
        return "[" + ", ".join(str(v) for v in value) + "]"
    elif isinstance(value, str):
        return f'"{value}"' if value else '""'
    elif value is None:
        return "null"
    else:
        return str(value)


def print_section(title: str) -> None:
    """Print a formatted section header."""
    click.echo(f"\n{title}")
    click.echo("=" * 70)


def print_status(path: Path, status: str, timestamp: Optional[datetime] = None) -> None:
    """Print config file status."""
    status_str = f"[{status}]"
    path_str = str(path.expanduser())
    time_str = f" ({timestamp.strftime('%Y-%m-%d %H:%M:%S')})" if timestamp else ""
    click.echo(f"  {path_str:50} {status_str:12}{time_str}")


# ============================================================================
# Command: list
# ============================================================================

def list_command(format: Literal['text', 'json', 'yaml'] = 'text',
                  persona_only: bool = False,
                  sources_only: bool = False) -> None:
    """List all loaded defaults."""
    
    registry = get_defaults()
    
    if sources_only:
        # Show only config file locations
        print_section("Config File Sources")
        sources = registry.get_config_sources()
        
        user_config = sources['user_config']
        project_config = sources['project_config']
        
        if user_config and user_config.exists():
            mtime = datetime.fromtimestamp(user_config.stat().st_mtime)
            print_status(user_config, "LOADED", mtime)
        else:
            print_status(Path.home() / ".chorais" / "config.yaml", "NOT FOUND")
        
        if project_config and project_config.exists():
            mtime = datetime.fromtimestamp(project_config.stat().st_mtime)
            print_status(project_config, "LOADED", mtime)
        else:
            print_status(Path.cwd() / "chorais.yaml", "NOT FOUND")
        
        return
    
    if format == 'json':
        data = registry.to_dict()
        if persona_only:
            data = {"persona": data.get("persona", {})}
        click.echo(json.dumps(data, indent=2, sort_keys=True))
    
    elif format == 'yaml':
        data = registry.to_dict()
        if persona_only:
            data = {"persona": data.get("persona", {})}
        click.echo(yaml.safe_dump(data, default_flow_style=False, sort_keys=True))
    
    else:
        # Text format
        print_section("Defaults Registry Status")
        
        sources = registry.get_config_sources()
        user_config = sources['user_config']
        project_config = sources['project_config']
        
        click.echo("\nConfiguration Files:")
        if user_config and user_config.exists():
            mtime = datetime.fromtimestamp(user_config.stat().st_mtime)
            print_status(user_config, "LOADED", mtime)
        else:
            print_status(Path.home() / ".chorais" / "config.yaml", "NOT FOUND")
        
        if project_config and project_config.exists():
            mtime = datetime.fromtimestamp(project_config.stat().st_mtime)
            print_status(project_config, "LOADED", mtime)
        else:
            print_status(Path.cwd() / "chorais.yaml", "NOT FOUND")
        
        # Show defaults
        data = registry.to_dict()
        
        if persona_only:
            if "persona" in data and data["persona"]:
                print_section("PERSONA METADATA DEFAULTS")
                persona = data["persona"].get("metadata", {})
                if persona:
                    click.echo(format_value(persona, indent=1))
                else:
                    click.echo("  (no persona defaults)")
        else:
            for section in ["persona", "governance", "scena", "chorus", "memory", "cluster", "assembly"]:
                if section in data and data[section]:
                    print_section(f"{section.upper()} DEFAULTS")
                    click.echo(format_value(data[section], indent=1))


# ============================================================================
# Command: validate
# ============================================================================

def validate_command() -> None:
    """Validate configuration files."""
    
    print_section("Config Validation Report")
    
    user_config_path = Path.home() / ".chorais" / "config.yaml"
    project_config_path = Path.cwd() / "chorais.yaml"
    
    errors = []
    warnings = []
    all_valid = True
    
    # Check user config
    click.echo(f"\nUser Config:  {user_config_path}")
    if user_config_path.exists():
        try:
            with open(user_config_path, 'r') as f:
                content = yaml.safe_load(f)
            if not isinstance(content, dict):
                click.echo("  ❌ Invalid YAML: root must be object")
                errors.append("user config invalid")
                all_valid = False
            else:
                click.echo("  ✅ Valid YAML syntax")
                if "defaults" in content:
                    click.echo("  ✅ Contains 'defaults' section")
                else:
                    warnings.append("missing 'defaults' section in user config")
                    click.echo("  ⚠️  Warning: missing 'defaults' section")
        except yaml.YAMLError as e:
            click.echo(f"  ❌ YAML syntax error: {e}")
            errors.append(str(e))
            all_valid = False
    else:
        click.echo("  ℹ️  File not found (optional)")
    
    # Check project config
    click.echo(f"\nProject Config: {project_config_path}")
    if project_config_path.exists():
        try:
            with open(project_config_path, 'r') as f:
                content = yaml.safe_load(f)
            if not isinstance(content, dict):
                click.echo("  ❌ Invalid YAML: root must be object")
                errors.append("project config invalid")
                all_valid = False
            else:
                click.echo("  ✅ Valid YAML syntax")
                if "defaults" in content:
                    click.echo("  ✅ Contains 'defaults' section")
                else:
                    warnings.append("missing 'defaults' section in project config")
                    click.echo("  ⚠️  Warning: missing 'defaults' section")
        except yaml.YAMLError as e:
            click.echo(f"  ❌ YAML syntax error: {e}")
            errors.append(str(e))
            all_valid = False
    else:
        click.echo("  ℹ️  File not found (optional)")
    
    # Result
    print_section("Validation Result")
    if all_valid:
        if warnings:
            click.echo(f"✅ All configs valid (with {len(warnings)} warning{'s' if len(warnings) != 1 else ''})")
            for w in warnings:
                click.echo(f"  ⚠️  {w}")
            sys.exit(0)
        else:
            click.echo("✅ All configs valid")
            sys.exit(0)
    else:
        click.echo(f"❌ Validation failed ({len(errors)} error{'s' if len(errors) != 1 else ''})")
        for e in errors:
            click.echo(f"  ❌ {e}")
        sys.exit(1)


# ============================================================================
# Command: edit
# ============================================================================

def edit_command(project: bool = False) -> None:
    """Edit configuration file in $EDITOR."""
    
    # Determine which file to edit
    if project:
        config_path = Path.cwd() / "chorais.yaml"
        scope = "project"
    else:
        config_path = Path.home() / ".chorais" / "config.yaml"
        scope = "user"
    
    # Create parent directory if needed
    config_path.parent.mkdir(parents=True, exist_ok=True)
    
    # Create file with template if missing
    if not config_path.exists():
        template = """# Chorais Configuration File
# Place this file at ~/.chorais/config.yaml (user) or ./chorais.yaml (project)

defaults:
  persona:
    metadata:
      model: "gpt-4.1"
      temperature: 0.2
      max_tokens: 4096
      top_p: 1.0
      frequency_penalty: 0.0
      presence_penalty: 0.0
      system_prompt: ""
      capabilities: []
      governance_tags: []
      provenance_tags: []

  governance:
    posture: "default"
    immutable: false

# Add more sections as needed...
"""
        config_path.write_text(template)
        click.echo(f"Created new {scope} config file: {config_path}")
    
    # Open in editor
    editor = Path(sys.executable).parent.parent  # Fallback
    editor_env = None
    
    # Try to use $EDITOR environment variable
    import os
    editor_cmd = os.environ.get('EDITOR', 'nano')
    
    click.echo(f"Opening {scope} config in editor: {config_path}")
    try:
        subprocess.run([editor_cmd, str(config_path)], check=False)
    except FileNotFoundError:
        click.echo(f"Error: Editor '{editor_cmd}' not found", err=True)
        click.echo(f"Set EDITOR environment variable to your preferred editor", err=True)
        sys.exit(1)


# ============================================================================
# Command: reset
# ============================================================================

def reset_command(force: bool = False) -> None:
    """Reset configuration to built-in defaults."""
    
    user_config_path = Path.home() / ".chorais" / "config.yaml"
    project_config_path = Path.cwd() / "chorais.yaml"
    
    files_to_remove = []
    if user_config_path.exists():
        files_to_remove.append(user_config_path)
    if project_config_path.exists():
        files_to_remove.append(project_config_path)
    
    if not files_to_remove:
        click.echo("No configuration files found to reset")
        return
    
    print_section("Config Reset")
    
    click.echo("\n⚠️  This will backup and remove your configuration files.\n")
    click.echo("Files to backup and remove:")
    for f in files_to_remove:
        click.echo(f"  • {f}")
    
    # Create backups
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backups = []
    for f in files_to_remove:
        backup_path = f.parent / f"{f.name}.backup.{timestamp}"
        backups.append((f, backup_path))
    
    click.echo(f"\nBackups will be saved:")
    for orig, backup in backups:
        click.echo(f"  • {backup}")
    
    # Confirm
    if not force:
        if not click.confirm("\nContinue?"):
            click.echo("Aborted.")
            return
    
    # Remove files and create backups
    for orig, backup in backups:
        if orig.exists():
            orig.replace(backup)
            click.echo(f"✅ Backed up and removed: {orig}")
    
    click.echo("\n✅ Configuration reset to built-in defaults")
    click.echo(f"Backups saved with timestamp: {timestamp}")
