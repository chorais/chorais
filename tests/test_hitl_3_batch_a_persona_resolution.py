"""HITL-3 Batch A — Persona SemVer Resolution Regression Tests."""

import pytest
from pathlib import Path
from unittest.mock import MagicMock, patch

from chord.cli_helpers.persona_resolver import resolve_persona_cli_argument


class TestPersonaSemVerResolution:
    """Test persona shortname resolution."""

    def test_returns_none_for_empty_input(self):
        """Empty input should return None."""
        assert resolve_persona_cli_argument(None) is None
        assert resolve_persona_cli_argument("") is None

    def test_invalid_reference_raises_error(self, tmp_path):
        """Invalid reference format should raise ValueError."""
        with patch("chord.cli_helpers.persona_resolver.parse_reference") as mock_parse:
            from cognition.registry.resolve import InvalidReferenceError

            mock_parse.side_effect = InvalidReferenceError("Invalid format")

            with pytest.raises(ValueError, match="Invalid persona reference"):
                resolve_persona_cli_argument("invalid_format", repo_root=tmp_path)

    def test_error_for_missing_version(self, tmp_path):
        """Reference without version should raise error."""
        with pytest.raises(ValueError, match="Invalid persona reference"):
            resolve_persona_cli_argument("Analyst", repo_root=tmp_path)

    def test_deterministic_error_messages(self, tmp_path):
        """Error messages should be identical across runs."""
        with patch("chord.cli_helpers.persona_resolver.StandardLibrary") as mock_stdlib:
            with patch("chord.cli_helpers.persona_resolver.StdlibRegistry") as mock_registry_class:
                mock_registry = MagicMock()
                mock_registry.personas = {}
                mock_registry.get_persona.return_value = None
                mock_registry_class.return_value = mock_registry

                error1 = None
                error2 = None

                try:
                    resolve_persona_cli_argument("Unknown@1", repo_root=tmp_path)
                except ValueError as e:
                    error1 = str(e)

                try:
                    resolve_persona_cli_argument("Unknown@1", repo_root=tmp_path)
                except ValueError as e:
                    error2 = str(e)

                # Same error message on repeated calls (deterministic)
                assert error1 == error2

    def test_helpful_error_suggests_solutions(self, tmp_path):
        """Error should suggest how to resolve the issue."""
        with patch("chord.cli_helpers.persona_resolver.StandardLibrary") as mock_stdlib:
            with patch("chord.cli_helpers.persona_resolver.StdlibRegistry") as mock_registry_class:
                mock_registry = MagicMock()
                mock_registry.personas = {}
                mock_registry.get_persona.return_value = None
                mock_registry_class.return_value = mock_registry

                with pytest.raises(ValueError) as exc_info:
                    resolve_persona_cli_argument("NonExistent@1", repo_root=tmp_path)

                error_msg = str(exc_info.value)
                # Should either list available versions or suggest how to fix
                assert "resolve" in error_msg.lower() or "available" in error_msg.lower() or "suggest" in error_msg.lower()

    def test_resolver_works_with_repo_root(self, tmp_path):
        """Resolver should accept repo_root parameter."""
        # Should not raise for accepting repo_root parameter
        try:
            resolve_persona_cli_argument(None, repo_root=tmp_path)
        except ValueError:
            pass  # Expected for None input

    def test_resolver_defaults_to_cwd(self):
        """Resolver should handle cwd default gracefully."""
        # Should accept None for repo_root
        result = resolve_persona_cli_argument(None)
        assert result is None

    def test_invalid_reference_format_raises_error(self, tmp_path):
        """Invalid reference format should raise ValueError."""
        with patch("chord.cli_helpers.persona_resolver.parse_reference") as mock_parse:
            from cognition.registry.resolve import InvalidReferenceError

            mock_parse.side_effect = InvalidReferenceError("Invalid format")

            with pytest.raises(ValueError, match="Invalid persona reference"):
                resolve_persona_cli_argument("invalid_format", repo_root=tmp_path)


class TestPersonaResolutionIntegration:
    """Test persona resolution integration patterns."""

    def test_resolver_accepts_various_inputs(self, tmp_path):
        """Resolver should accept various input types."""
        # None should return None
        assert resolve_persona_cli_argument(None) is None

        # Empty string should return None
        assert resolve_persona_cli_argument("") is None

        # Invalid format should raise
        with pytest.raises(ValueError):
            resolve_persona_cli_argument("no_at_sign", repo_root=tmp_path)

    def test_resolver_deterministic_for_same_input(self, tmp_path):
        """Resolver should be deterministic."""
        with patch("chord.cli_helpers.persona_resolver.StandardLibrary"):
            with patch("chord.cli_helpers.persona_resolver.StdlibRegistry") as mock_registry_class:
                mock_registry = MagicMock()
                mock_registry.personas = {}
                mock_registry.get_persona.return_value = None
                mock_registry_class.return_value = mock_registry

                # Run twice with same invalid input
                errors = []
                for _ in range(2):
                    try:
                        resolve_persona_cli_argument("Invalid@1", repo_root=tmp_path)
                    except ValueError as e:
                        errors.append(str(e))

                # Should get same error message
                assert len(errors) == 2
                assert errors[0] == errors[1]

    def test_resolver_with_path_repo_root(self, tmp_path):
        """Resolver should work with Path objects."""
        # Should accept Path object without error
        assert resolve_persona_cli_argument(None, repo_root=tmp_path) is None

    def test_resolver_error_contains_useful_info(self, tmp_path):
        """Error messages should be informative."""
        with patch("chord.cli_helpers.persona_resolver.StandardLibrary"):
            with patch("chord.cli_helpers.persona_resolver.StdlibRegistry") as mock_registry_class:
                mock_registry = MagicMock()
                mock_registry.personas = {}
                mock_registry.get_persona.return_value = None
                mock_registry_class.return_value = mock_registry

                try:
                    resolve_persona_cli_argument("TestPersona@2.0.0", repo_root=tmp_path)
                except ValueError as e:
                    error_msg = str(e)
                    # Should contain some helpful info
                    assert len(error_msg) > 10  # Not empty
                    assert "TestPersona" in error_msg or "resolve" in error_msg.lower()


class TestPersonaResolutionFunction:
    """Test persona resolution function API."""

    def test_function_signature_correct(self):
        """Function should have correct signature."""
        import inspect
        sig = inspect.signature(resolve_persona_cli_argument)
        params = list(sig.parameters.keys())
        assert "persona_arg" in params
        assert "repo_root" in params

    def test_function_returns_string_or_none(self, tmp_path):
        """Function should return str or None."""
        result = resolve_persona_cli_argument(None, repo_root=tmp_path)
        assert result is None or isinstance(result, str)

    def test_function_docstring_exists(self):
        """Function should have documentation."""
        assert resolve_persona_cli_argument.__doc__ is not None
        doc = resolve_persona_cli_argument.__doc__
        assert len(doc) > 20  # Not empty

