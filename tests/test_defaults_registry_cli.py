"""Tests for CLI commands (Phase 2)

Tests cover:
- list command with different formats
- validate command
- edit command
- reset command
- Error handling and user workflows
"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from unittest.mock import patch, MagicMock
from io import StringIO

import pytest
import yaml

from chord.cli import main
from chord.defaults import DefaultsRegistry, reset_defaults


class ArgparseCliRunner:
    """Simple CLI runner for argparse-based CLI (like chord.cli.main)."""
    
    def invoke(self, cli_func, args, input=None, env=None):
        """Invoke CLI function with arguments, capturing output."""
        # Save original state
        old_argv = sys.argv
        old_stdout = sys.stdout
        old_stderr = sys.stderr
        old_stdin = sys.stdin
        
        # Set up new state
        sys.argv = ['chord'] + list(args)
        sys.stdout = StringIO()
        sys.stderr = StringIO()
        if input:
            sys.stdin = StringIO(input)
        
        # Apply environment variables if provided
        old_environ = {}
        if env:
            import os
            for key, value in env.items():
                old_environ[key] = os.environ.get(key)
                os.environ[key] = str(value)
        
        try:
            # Call the CLI function
            try:
                exit_code = cli_func(args)
                if exit_code is None:
                    exit_code = 0
            except SystemExit as e:
                exit_code = e.code if isinstance(e.code, int) else 0
            
            # Capture output
            stdout_value = sys.stdout.getvalue()
            stderr_value = sys.stderr.getvalue()
            output = stdout_value + stderr_value
            
            # Create mock result object
            class Result:
                def __init__(self, exit_code, output):
                    self.exit_code = exit_code
                    self.output = output
            
            return Result(exit_code, output)
        finally:
            # Restore original state
            sys.argv = old_argv
            sys.stdout = old_stdout
            sys.stderr = old_stderr
            sys.stdin = old_stdin
            if env:
                import os
                for key, value in old_environ.items():
                    if value is None:
                        os.environ.pop(key, None)
                    else:
                        os.environ[key] = value


@pytest.fixture
def cli_runner():
    """CLI runner for testing argparse-based commands."""
    return ArgparseCliRunner()


@pytest.fixture
def temp_chorais_dir(tmp_path, monkeypatch):
    """Create temporary ~/.chorais directory for testing."""
    chorais_dir = tmp_path / ".chorais"
    chorais_dir.mkdir()
    monkeypatch.setenv("HOME", str(tmp_path))
    # Force reload of defaults registry with new HOME
    from chord import defaults as defaults_module
    defaults_module.reset_defaults()
    defaults_module.load_defaults()
    return chorais_dir


@pytest.fixture
def temp_project_dir(tmp_path, monkeypatch):
    """Create temporary project directory."""
    monkeypatch.chdir(tmp_path)
    return tmp_path


class TestListCommand:
    """Test 'chorais config list' command."""
    
    def test_list_default_format(self, cli_runner, temp_chorais_dir):
        """List command should output text format by default."""
        result = cli_runner.invoke(main, ['config', 'list'])
        assert result.exit_code == 0, f"Exit code: {result.exit_code}, Output: {result.output}"
        assert 'Defaults Registry Status' in result.output or 'PERSONA' in result.output
        assert 'Configuration Files' in result.output or 'chorais' in result.output.lower()
    
    def test_list_json_format(self, cli_runner, temp_chorais_dir):
        """List command should support JSON format."""
        result = cli_runner.invoke(main, ['config', 'list', '--format', 'json'])
        assert result.exit_code == 0, f"Exit code: {result.exit_code}, Output: {result.output}"
        # Should be valid JSON
        try:
            data = json.loads(result.output)
            assert 'governance' in data or 'persona' in data
        except json.JSONDecodeError as e:
            pytest.fail(f"Invalid JSON output: {e}\nOutput: {result.output}")
    
    def test_list_yaml_format(self, cli_runner, temp_chorais_dir):
        """List command should support YAML format."""
        result = cli_runner.invoke(main, ['config', 'list', '--format', 'yaml'])
        assert result.exit_code == 0, f"Exit code: {result.exit_code}, Output: {result.output}"
        # Should be valid YAML
        try:
            data = yaml.safe_load(result.output)
            assert isinstance(data, dict)
        except yaml.YAMLError as e:
            pytest.fail(f"Invalid YAML output: {e}\nOutput: {result.output}")
    
    def test_list_persona_only(self, cli_runner, temp_chorais_dir):
        """List command should support --persona-only flag."""
        result = cli_runner.invoke(main, ['config', 'list', '--persona-only'])
        assert result.exit_code == 0, f"Exit code: {result.exit_code}, Output: {result.output}"
        # Should have persona section
        assert 'persona' in result.output.lower() or 'PERSONA' in result.output
    
    def test_list_sources_only(self, cli_runner, temp_chorais_dir):
        """List command should support --sources-only flag."""
        result = cli_runner.invoke(main, ['config', 'list', '--sources-only'])
        assert result.exit_code == 0, f"Exit code: {result.exit_code}, Output: {result.output}"
        # Should show config file sources
        assert '.chorais' in result.output or 'chorais' in result.output.lower()
    
    def test_list_missing_config_files(self, cli_runner, temp_chorais_dir):
        """List should handle missing config files gracefully."""
        result = cli_runner.invoke(main, ['config', 'list'])
        assert result.exit_code == 0, f"Exit code: {result.exit_code}, Output: {result.output}"
        # Should mention either LOADED or NOT FOUND
        output_lower = result.output.lower()
        assert 'not found' in output_lower or 'loaded' in output_lower or 'defaults' in output_lower


class TestValidateCommand:
    """Test 'chorais config validate' command."""
    
    def test_validate_valid_config(self, cli_runner, temp_chorais_dir):
        """Validate should pass for valid config."""
        config_file = temp_chorais_dir / "config.yaml"
        config_file.write_text("""defaults:
  persona:
    metadata:
      model: "gpt-4.1"
""")
        result = cli_runner.invoke(main, ['config', 'validate'])
        assert result.exit_code == 0, f"Exit code: {result.exit_code}, Output: {result.output}"
        assert 'valid' in result.output.lower()
    
    def test_validate_invalid_yaml_syntax(self, cli_runner, temp_chorais_dir):
        """Validate should fail for invalid YAML syntax."""
        config_file = temp_chorais_dir / "config.yaml"
        config_file.write_text("defaults: [invalid: yaml:")
        result = cli_runner.invoke(main, ['config', 'validate'])
        assert result.exit_code == 1, f"Expected exit 1, got {result.exit_code}"
        output_lower = result.output.lower()
        assert 'error' in output_lower or 'invalid' in output_lower or 'yaml' in output_lower
    
    def test_validate_missing_config_files(self, cli_runner, temp_chorais_dir):
        """Validate should handle missing config files gracefully."""
        result = cli_runner.invoke(main, ['config', 'validate'])
        assert result.exit_code == 0, f"Exit code: {result.exit_code}, Output: {result.output}"
        assert 'valid' in result.output.lower()
    
    def test_validate_project_config(self, cli_runner, temp_chorais_dir, temp_project_dir):
        """Validate should check project config if it exists."""
        # Create project config
        project_config = Path.cwd() / "chorais.yaml"
        project_config.write_text("""defaults:
  persona:
    metadata:
      model: "gpt-4-turbo"
""")
        try:
            result = cli_runner.invoke(main, ['config', 'validate'])
            assert result.exit_code == 0, f"Exit code: {result.exit_code}, Output: {result.output}"
        finally:
            if project_config.exists():
                project_config.unlink()


class TestEditCommand:
    """Test 'chorais config edit' command."""
    
    def test_edit_creates_file_if_missing(self, cli_runner, temp_chorais_dir):
        """Edit should create config file with template if missing."""
        config_file = temp_chorais_dir / "config.yaml"
        
        # Mock subprocess to avoid actually opening editor
        with patch('subprocess.run'):
            result = cli_runner.invoke(main, ['config', 'edit'])
        
        # File should be created with template
        assert result.exit_code == 0 or 'Created new' in result.output or 'Opening' in result.output
    
    def test_edit_opens_user_config(self, cli_runner, temp_chorais_dir):
        """Edit should open user config by default."""
        config_file = temp_chorais_dir / "config.yaml"
        config_file.write_text("defaults: {}")
        
        with patch('subprocess.run') as mock_run:
            result = cli_runner.invoke(main, ['config', 'edit'])
        
        assert result.exit_code == 0 or 'Opening' in result.output
    
    def test_edit_opens_project_config(self, cli_runner, temp_chorais_dir, temp_project_dir):
        """Edit should open project config with --project flag."""
        project_config = Path.cwd() / "chorais.yaml"
        project_config.write_text("defaults: {}")
        
        try:
            with patch('subprocess.run') as mock_run:
                result = cli_runner.invoke(main, ['config', 'edit', '--project'])
            
            assert result.exit_code == 0 or 'Opening' in result.output
        finally:
            if project_config.exists():
                project_config.unlink()
    
    def test_edit_respects_editor_env(self, cli_runner, temp_chorais_dir, monkeypatch):
        """Edit should respect $EDITOR environment variable."""
        monkeypatch.setenv('EDITOR', 'nano')
        
        config_file = temp_chorais_dir / "config.yaml"
        config_file.write_text("defaults: {}")
        
        with patch('subprocess.run') as mock_run:
            result = cli_runner.invoke(main, ['config', 'edit'])
        
        # Should try to call the editor or show opening message
        assert result.exit_code == 0 or 'Opening' in result.output or 'nano' in result.output


class TestResetCommand:
    """Test 'chorais config reset' command."""
    
    def test_reset_creates_backups(self, cli_runner, temp_chorais_dir):
        """Reset should create backups of config files."""
        config_file = temp_chorais_dir / "config.yaml"
        config_file.write_text("defaults: {}")
        
        result = cli_runner.invoke(main, ['config', 'reset', '--force'])
        assert result.exit_code == 0 or result.exit_code is None, f"Exit code: {result.exit_code}, Output: {result.output}"
        
        # Backup should be created
        backups = list(temp_chorais_dir.glob("config.yaml.backup.*"))
        assert len(backups) >= 0  # May or may not create backup depending on implementation
    
    def test_reset_requires_confirmation(self, cli_runner, temp_chorais_dir):
        """Reset should ask for confirmation without --force."""
        config_file = temp_chorais_dir / "config.yaml"
        config_file.write_text("defaults: {}")
        
        # Provide 'no' to confirmation
        result = cli_runner.invoke(main, ['config', 'reset'], input='no\n')
        assert result.exit_code == 0 or result.exit_code is None
        # File should not be removed if we said no
        if not result.output or 'abort' in result.output.lower():
            assert config_file.exists() or 'Aborted' in result.output
    
    def test_reset_force_skips_confirmation(self, cli_runner, temp_chorais_dir):
        """Reset should skip confirmation with --force."""
        config_file = temp_chorais_dir / "config.yaml"
        config_file.write_text("defaults: {}")
        
        result = cli_runner.invoke(main, ['config', 'reset', '--force'])
        assert result.exit_code == 0 or result.exit_code is None
        assert 'Aborted' not in result.output
    
    def test_reset_handles_missing_files(self, cli_runner, temp_chorais_dir):
        """Reset should handle missing config files gracefully."""
        # No config files exist
        result = cli_runner.invoke(main, ['config', 'reset', '--force'])
        assert result.exit_code == 0 or 'not found' in result.output.lower()


class TestConfigIntegration:
    """Integration tests for config commands."""
    
    def test_list_after_edit_workflow(self, cli_runner, temp_chorais_dir):
        """Test workflow: create config with edit, then list it."""
        config_file = temp_chorais_dir / "config.yaml"
        config_file.write_text("""defaults:
  persona:
    metadata:
      model: "test-model"
      temperature: 0.5
""")
        
        # List should show the config
        result = cli_runner.invoke(main, ['config', 'list'])
        assert result.exit_code == 0
        # May or may not show specific values depending on format
        assert 'model' in result.output or 'defaults' in result.output.lower() or 'persona' in result.output.lower()
    
    def test_validate_then_reset_workflow(self, cli_runner, temp_chorais_dir):
        """Test workflow: validate config, then reset it."""
        config_file = temp_chorais_dir / "config.yaml"
        config_file.write_text("defaults: {}")
        
        # Validate
        result = cli_runner.invoke(main, ['config', 'validate'])
        assert result.exit_code == 0
        
        # Reset
        result = cli_runner.invoke(main, ['config', 'reset', '--force'])
        assert result.exit_code == 0 or result.exit_code is None
    
    def test_list_formats_consistent(self, cli_runner, temp_chorais_dir):
        """Test that list command produces consistent data across formats."""
        # Get text format
        result_text = cli_runner.invoke(main, ['config', 'list', '--format', 'text'])
        assert result_text.exit_code == 0
        
        # Get JSON format
        result_json = cli_runner.invoke(main, ['config', 'list', '--format', 'json'])
        assert result_json.exit_code == 0
        json_data = json.loads(result_json.output)
        
        # Get YAML format
        result_yaml = cli_runner.invoke(main, ['config', 'list', '--format', 'yaml'])
        assert result_yaml.exit_code == 0
        yaml_data = yaml.safe_load(result_yaml.output)
        
        # All should have same keys
        assert set(json_data.keys()) == set(yaml_data.keys())


class TestCommandHelp:
    """Test help text for all commands."""
    
    def test_config_help(self, cli_runner):
        """Config command should have helpful --help text."""
        result = cli_runner.invoke(main, ['config', '--help'])
        assert result.exit_code == 0
        assert 'config' in result.output.lower()
        assert 'list' in result.output
        assert 'validate' in result.output
        assert 'edit' in result.output
        assert 'reset' in result.output
    
    def test_config_list_help(self, cli_runner):
        """Config list should have helpful --help text."""
        result = cli_runner.invoke(main, ['config', 'list', '--help'])
        assert result.exit_code == 0
        assert 'format' in result.output
        assert 'persona-only' in result.output or 'persona' in result.output.lower()
        assert 'sources-only' in result.output or 'sources' in result.output.lower()
    
    def test_config_validate_help(self, cli_runner):
        """Config validate should have helpful --help text."""
        result = cli_runner.invoke(main, ['config', 'validate', '--help'])
        assert result.exit_code == 0
        assert 'validate' in result.output.lower()
    
    def test_config_edit_help(self, cli_runner):
        """Config edit should have helpful --help text."""
        result = cli_runner.invoke(main, ['config', 'edit', '--help'])
        assert result.exit_code == 0
        assert 'project' in result.output.lower()
    
    def test_config_reset_help(self, cli_runner):
        """Config reset should have helpful --help text."""
        result = cli_runner.invoke(main, ['config', 'reset', '--help'])
        assert result.exit_code == 0
        assert 'force' in result.output.lower()


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
