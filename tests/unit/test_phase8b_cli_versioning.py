"""Phase 8B.4 CLI Versioning Tests.

Comprehensive test suite for CLI versioning integration covering:
- CLI version context creation
- Version-aware output formatting
- Text formatting with version
- Abyss reference rewriting
- Governance CLI commands
"""

import pytest
from uuid import uuid4

from chorais.cli.versioning import (
    CLIVersionContext,
    format_versioned_output,
    format_text_with_version,
    rewrite_cli_abyss_refs,
    display_version_compliance,
    display_deprecation_status,
    get_default_namespace_from_env,
    validate_version_flag,
)


# ============================================================================
# TEST: CLI VERSION CONTEXT
# ============================================================================

class TestCLIVersionContext:
    """Test CLI version context creation and management."""

    def test_create_default_context(self):
        """Create context with defaults."""
        ctx = CLIVersionContext()
        
        assert ctx.envelope_version == 1
        assert ctx.namespace.startswith("exec/")
        assert ctx.execution_id is not None
        assert ctx.trace_id is not None

    def test_create_with_custom_version(self):
        """Create context with custom version."""
        ctx = CLIVersionContext(envelope_version=2)
        
        assert ctx.envelope_version == 2

    def test_create_with_custom_namespace(self):
        """Create context with custom namespace."""
        ctx = CLIVersionContext(namespace="user/alice")
        
        assert ctx.namespace == "user/alice"

    def test_create_with_custom_ids(self):
        """Create context with custom IDs."""
        exec_id = str(uuid4())
        trace_id = str(uuid4())
        
        ctx = CLIVersionContext(
            execution_id=exec_id,
            trace_id=trace_id
        )
        
        assert ctx.execution_id == exec_id
        assert ctx.trace_id == trace_id

    def test_context_to_dict(self):
        """Convert context to dict."""
        ctx = CLIVersionContext(envelope_version=2, namespace="system")
        
        result = ctx.to_dict()
        
        assert result["envelope_version"] == 2
        assert result["namespace"] == "system"
        assert result["execution_id"] is not None


# ============================================================================
# TEST: VERSIONED OUTPUT FORMATTING
# ============================================================================

class TestVersionedOutputFormatting:
    """Test version-aware CLI output formatting."""

    def test_format_json_output(self):
        """Format output as JSON."""
        data = {"result": "success", "count": 42}
        
        output = format_versioned_output(data, version=1, format_type="json")
        
        assert "envelope_version" in output
        assert '"1"' in output or 'envelope_version": 1' in output
        assert "result" in output

    def test_format_v2_output(self):
        """Format v2 output with namespace."""
        data = {"result": "success"}
        
        output = format_versioned_output(
            data,
            version=2,
            namespace="user/alice",
            format_type="json"
        )
        
        assert "envelope_version" in output
        assert "user/alice" in output

    def test_format_text_output(self):
        """Format output as text."""
        data = {"result": "success", "count": 42}
        
        output = format_versioned_output(data, version=1, format_type="text")
        
        assert "Envelope Version: 1" in output
        assert "Data:" in output

    def test_format_default_is_json(self):
        """Default format is JSON."""
        data = {"result": "success"}
        
        output = format_versioned_output(data)  # No format specified
        
        assert "envelope_version" in output


# ============================================================================
# TEST: TEXT FORMATTING WITH VERSION
# ============================================================================

class TestTextFormattingWithVersion:
    """Test text formatting with version header."""

    def test_format_text_v1(self):
        """Format text with v1 header."""
        text = "Execution succeeded"
        
        formatted = format_text_with_version(text, version=1, namespace="system")
        
        assert "[v1 | system]" in formatted
        assert "Execution succeeded" in formatted

    def test_format_text_v2(self):
        """Format text with v2 header."""
        text = "Execution succeeded"
        
        formatted = format_text_with_version(text, version=2, namespace="user/alice")
        
        assert "[v2 | user/alice]" in formatted
        assert "Execution succeeded" in formatted

    def test_format_multiline_text(self):
        """Format multiline text preserves structure."""
        text = "Line 1\nLine 2\nLine 3"
        
        formatted = format_text_with_version(text, version=1)
        
        lines = formatted.split("\n")
        assert len(lines) == 3
        assert "[v1" in lines[0]


# ============================================================================
# TEST: ABYSS REFERENCE REWRITING
# ============================================================================

class TestAbyssRefRewriting:
    """Test CLI Abyss reference rewriting."""

    def test_rewrite_single_ref(self):
        """Rewrite single Abyss reference."""
        data = {"ref": "abyss://user/data/dataset/file@v1"}
        
        rewritten = rewrite_cli_abyss_refs(data, version=1)
        
        assert "abyss://" in rewritten["ref"]
        assert "@v" in rewritten["ref"]

    def test_rewrite_nested_refs(self):
        """Rewrite nested Abyss references."""
        data = {
            "outer": {
                "inner_ref": "abyss://system/data/dataset/file@v1"
            }
        }
        
        rewritten = rewrite_cli_abyss_refs(data, version=1)
        
        assert "abyss://" in rewritten["outer"]["inner_ref"]

    def test_rewrite_respects_version(self):
        """Rewriting respects target version."""
        data = {"ref": "abyss://user/data/dataset/file@v1"}
        
        rewritten = rewrite_cli_abyss_refs(data, version=2, namespace="user")
        
        assert "@v" in rewritten["ref"]

    def test_skip_non_abyss_refs(self):
        """Non-Abyss refs are unchanged."""
        data = {"url": "https://example.com", "text": "normal string"}
        
        rewritten = rewrite_cli_abyss_refs(data, version=1)
        
        assert rewritten["url"] == "https://example.com"
        assert rewritten["text"] == "normal string"


# ============================================================================
# TEST: GOVERNANCE CLI COMMANDS
# ============================================================================

class TestGovernanceCLI:
    """Test governance CLI commands."""

    def test_display_version_compliance_v1(self):
        """Display compliance for v1."""
        output = display_version_compliance(version=1, namespace="system")
        
        assert "Version Compliance Report:" in output
        assert "Version: 1" in output
        assert "COMPLIANT" in output

    def test_display_version_compliance_v2(self):
        """Display compliance for v2."""
        output = display_version_compliance(version=2, namespace="user/alice")
        
        assert "Version Compliance Report:" in output
        assert "Version: 2" in output
        assert "user/alice" in output

    def test_display_version_compliance_invalid(self):
        """Display compliance for invalid version."""
        output = display_version_compliance(version=99, namespace="system")
        
        assert "UNKNOWN" in output

    def test_display_deprecation_v1(self):
        """Display deprecation status for v1."""
        status = display_deprecation_status(1)
        
        assert "v1" in status
        assert "stable" in status or "⚠️" in status

    def test_display_deprecation_v2(self):
        """Display deprecation status for v2."""
        status = display_deprecation_status(2)
        
        assert "v2" in status or "✓" in status

    def test_display_deprecation_v3(self):
        """Display deprecation status for unsupported version."""
        status = display_deprecation_status(3)
        
        assert "❌" in status or "Unsupported" in status


# ============================================================================
# TEST: VERSION FLAG VALIDATION
# ============================================================================

class TestVersionFlagValidation:
    """Test version flag parsing and validation."""

    def test_validate_v1_flag(self):
        """Validate v1 flag."""
        version = validate_version_flag("1")
        
        assert version == 1

    def test_validate_v2_flag(self):
        """Validate v2 flag."""
        version = validate_version_flag("2")
        
        assert version == 2

    def test_validate_none_flag(self):
        """Validate None flag."""
        version = validate_version_flag(None)
        
        assert version is None

    def test_validate_invalid_flag(self):
        """Validate invalid flag."""
        version = validate_version_flag("invalid")
        
        assert version is None

    def test_validate_negative_flag(self):
        """Validate negative version."""
        version = validate_version_flag("-1")
        
        assert version is None

    def test_validate_zero_flag(self):
        """Validate zero version."""
        version = validate_version_flag("0")
        
        assert version is None


# ============================================================================
# TEST: NAMESPACE DEFAULTS
# ============================================================================

class TestNamespaceDefaults:
    """Test namespace default handling."""

    def test_get_default_namespace(self):
        """Get default namespace."""
        namespace = get_default_namespace_from_env()
        
        assert namespace is not None
        assert isinstance(namespace, str)
        assert len(namespace) > 0


# ============================================================================
# TEST: INTEGRATION
# ============================================================================

class TestCLIVersioningIntegration:
    """Integration tests for CLI versioning."""

    def test_create_context_format_output(self):
        """Create context, format output."""
        ctx = CLIVersionContext(envelope_version=2, namespace="user/alice")
        
        data = {"result": "success"}
        output = format_versioned_output(
            data,
            version=ctx.envelope_version,
            namespace=ctx.namespace,
            format_type="json"
        )
        
        assert "user/alice" in output
        assert "result" in output

    def test_context_version_text_formatting(self):
        """Context version used for text formatting."""
        ctx = CLIVersionContext(envelope_version=2, namespace="system")
        
        text = "Success"
        formatted = format_text_with_version(
            text,
            version=ctx.envelope_version,
            namespace=ctx.namespace
        )
        
        assert "[v2 | system]" in formatted

    def test_full_cli_workflow(self):
        """Full CLI workflow: context, output, governance."""
        # Create context
        ctx = CLIVersionContext(envelope_version=2, namespace="user/bob")
        
        # Format output
        data = {"result": "success", "value": 42}
        output = format_versioned_output(
            data,
            version=ctx.envelope_version,
            namespace=ctx.namespace,
            format_type="text"
        )
        
        # Check governance
        compliance = display_version_compliance(
            version=ctx.envelope_version,
            namespace=ctx.namespace
        )
        
        assert "Version: 2" in compliance
        assert "user/bob" in compliance

    def test_backward_compatible_v1_cli(self):
        """Backward compatible v1 CLI workflow."""
        ctx = CLIVersionContext(envelope_version=1)  # Default v1
        
        data = {"result": "success"}
        output = format_versioned_output(data, version=ctx.envelope_version)
        
        assert "envelope_version" in output
        
        # Should work without namespace requirement
        assert ctx.namespace is not None


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
