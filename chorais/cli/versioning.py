"""Phase 8B.4 CLI Versioning Integration.

Adds version-aware execution, output formatting, and governance CLI support
to the CLI layer, enabling:
- Version-aware CLI execution with --envelope-version flag
- Namespace support with --namespace flag
- Deterministic Abyss reference rewriting
- Version-aware output formatting
- Version-aware governance CLI commands
"""

from typing import Optional, Dict, Any
import json
import os
from datetime import datetime
from uuid import uuid4

from chorais.natos.versioning_enforcement import (
    enforce_envelope_version,
    get_version_enforcer,
)
from chorais.natos.abyss import (
    parse_abyss_ref,
    build_abyss_ref,
)


# ============================================================================
# CLI VERSION FLAGS & EXECUTION CONTEXT
# ============================================================================

class CLIVersionContext:
    """Context for version-aware CLI execution."""
    
    def __init__(
        self,
        envelope_version: Optional[int] = None,
        namespace: Optional[str] = None,
        execution_id: Optional[str] = None,
        trace_id: Optional[str] = None,
    ):
        """Initialize CLI version context.
        
        Args:
            envelope_version: Envelope version (default 1)
            namespace: Abyss namespace (default exec/<execution_id>)
            execution_id: Execution ID (auto-generated if not provided)
            trace_id: Trace ID for distributed tracing
        """
        self.execution_id = execution_id or str(uuid4())
        self.trace_id = trace_id or str(uuid4())
        
        # Enforce version
        if envelope_version is None:
            self.envelope_version = 1
        else:
            enforcer = get_version_enforcer()
            self.envelope_version = enforcer.enforce_version(
                "output.profiling",
                envelope_version,
            )
        
        # Set namespace
        if namespace is None:
            self.namespace = f"exec/{self.execution_id}"
        else:
            self.namespace = namespace
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dict."""
        return {
            "execution_id": self.execution_id,
            "trace_id": self.trace_id,
            "envelope_version": self.envelope_version,
            "namespace": self.namespace,
        }


# ============================================================================
# CLI VERSION-AWARE OUTPUT
# ============================================================================

def format_versioned_output(
    data: Dict[str, Any],
    version: int = 1,
    namespace: str = "system",
    format_type: str = "json",
) -> str:
    """Format CLI output with version and namespace information.
    
    Args:
        data: Output data to format
        version: Envelope version
        namespace: Abyss namespace
        format_type: "json", "text", or "yaml"
        
    Returns:
        Formatted output string
    """
    # Add version metadata
    output = {
        "metadata": {
            "envelope_version": version,
            "namespace": namespace,
            "timestamp": datetime.utcnow().isoformat() + "Z",
        },
        "data": data,
    }
    
    if format_type == "json":
        return json.dumps(output, indent=2, sort_keys=True)
    elif format_type == "text":
        return _format_as_text(output, version)
    elif format_type == "yaml":
        try:
            import yaml
            return yaml.dump(output, sort_keys=True)
        except ImportError:
            return json.dumps(output, indent=2, sort_keys=True)
    else:
        return json.dumps(output, indent=2, sort_keys=True)


def _format_as_text(data: Dict[str, Any], version: int) -> str:
    """Format output as text."""
    lines = [
        f"Envelope Version: {version}",
        f"Namespace: {data.get('metadata', {}).get('namespace', 'system')}",
        f"Timestamp: {data.get('metadata', {}).get('timestamp', 'unknown')}",
        "",
        "Data:",
    ]
    
    # Pretty print data
    data_str = json.dumps(data.get("data", {}), indent=2, sort_keys=True)
    lines.extend(data_str.split("\n"))
    
    return "\n".join(lines)


# ============================================================================
# VERSION-AWARE TEXT FORMATTING
# ============================================================================

def format_text_with_version(
    text_data: str,
    version: int = 1,
    namespace: str = "system",
) -> str:
    """Format text output with version information.
    
    Args:
        text_data: Text data to format
        version: Envelope version
        namespace: Abyss namespace
        
    Returns:
        Formatted text with version header
    """
    header = f"[v{version} | {namespace}] "
    lines = text_data.split("\n")
    formatted_lines = [header + lines[0]] + lines[1:]
    return "\n".join(formatted_lines)


# ============================================================================
# VERSION-AWARE ABYSS REFERENCE HANDLING
# ============================================================================

def rewrite_cli_abyss_refs(
    data: Dict[str, Any],
    version: int = 1,
    namespace: str = "system",
) -> Dict[str, Any]:
    """Rewrite Abyss references in CLI output for determinism.
    
    Args:
        data: CLI output data
        version: Envelope version
        namespace: Abyss namespace
        
    Returns:
        Data with rewritten Abyss refs
    """
    result = {}
    for key, value in data.items():
        if isinstance(value, str) and value.startswith("abyss://"):
            # Rewrite to canonical form
            try:
                parsed = parse_abyss_ref(value)
                # Ensure folder_path is a list
                folder_path = parsed.folder_path if isinstance(parsed.folder_path, list) else [parsed.folder_path]
                canonical = build_abyss_ref(
                    namespace=parsed.namespace or namespace,
                    folder_path=folder_path,
                    object_type=parsed.type,
                    object_name=parsed.object_name,
                    version=version,
                )
                result[key] = canonical
            except Exception:
                result[key] = value
        elif isinstance(value, dict):
            result[key] = rewrite_cli_abyss_refs(value, version, namespace)
        else:
            result[key] = value
    
    return result


# ============================================================================
# VERSION-AWARE GOVERNANCE CLI
# ============================================================================

def display_version_compliance(
    version: int,
    namespace: str,
) -> str:
    """Display version compliance status.
    
    Args:
        version: Envelope version
        namespace: Abyss namespace
        
    Returns:
        Compliance status text
    """
    status = "COMPLIANT"
    deprecation = None
    
    if version == 1:
        status = "COMPLIANT"
        deprecation = "v1 is stable but v2 recommended for new envelopes"
    elif version == 2:
        status = "COMPLIANT"
        deprecation = "v2 is current recommended version"
    else:
        status = "UNKNOWN"
        deprecation = f"Unsupported version {version}"
    
    lines = [
        f"Version Compliance Report:",
        f"  Version: {version}",
        f"  Namespace: {namespace}",
        f"  Status: {status}",
    ]
    
    if deprecation:
        lines.append(f"  Note: {deprecation}")
    
    return "\n".join(lines)


def display_deprecation_status(version: int) -> str:
    """Display deprecation status for version.
    
    Args:
        version: Envelope version
        
    Returns:
        Deprecation status text
    """
    if version == 1:
        return "⚠️  v1 is stable but v2 recommended for new work"
    elif version == 2:
        return "✓ v2 is current recommended version"
    else:
        return "❌ Unsupported version (only v1-v2 are supported)"


# ============================================================================
# HELPERS
# ============================================================================

def get_default_namespace_from_env() -> str:
    """Get default namespace from environment or generate.
    
    Returns:
        Default namespace
    """
    return os.environ.get(
        "CHORAIS_NAMESPACE",
        f"exec/{str(uuid4())}",
    )


def validate_version_flag(version_str: Optional[str]) -> Optional[int]:
    """Validate and parse --envelope-version flag.
    
    Args:
        version_str: Version string from CLI flag
        
    Returns:
        Parsed version integer or None if invalid
    """
    if version_str is None:
        return None
    
    try:
        version = int(version_str)
        if version < 1:
            return None
        return version
    except ValueError:
        return None


__all__ = [
    "CLIVersionContext",
    "format_versioned_output",
    "format_text_with_version",
    "rewrite_cli_abyss_refs",
    "display_version_compliance",
    "display_deprecation_status",
    "get_default_namespace_from_env",
    "validate_version_flag",
]
