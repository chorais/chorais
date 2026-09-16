"""SDK Formatter Registry — Deterministic, CLI-independent formatters.

Phase 6 SDK lifts CLI formatters into reusable layer:
- Runtime formatters (success, error, replay)
- Output formatters (json, text, profiling, governance, etc.)
- Language formatters (explain, trace, ir_dump)
- Registry formatters (inspection)
- Message formatters (event)

All formatters:
- Deterministic output (sorted keys, no timestamps)
- JSON or text format
- No CLI dependencies
- Identical output to CLI implementations
- Used by golden file tests

Phase 6: Developer Experience & SDK Layer
"""

from typing import Callable, Dict, Any, Optional
from functools import lru_cache
import json


# ============================================================================
# FORMATTER TYPES
# ============================================================================

class SDKFormatter:
    """Base formatter with deterministic output."""

    def __init__(self, name: str):
        """Initialize formatter."""
        self.name = name

    def format(self, data: Dict[str, Any]) -> str:
        """Format data deterministically."""
        # Sort keys for determinism
        sorted_data = self._sort_dict(data)
        return json.dumps(sorted_data, indent=2, sort_keys=True)

    @staticmethod
    def _sort_dict(d: Dict[str, Any]) -> Dict[str, Any]:
        """Recursively sort dict keys."""
        if not isinstance(d, dict):
            return d
        return {
            k: SDKFormatter._sort_dict(v) if isinstance(v, dict) else v
            for k, v in sorted(d.items())
        }


class RuntimeSuccessFormatter(SDKFormatter):
    """Format successful execution."""

    def __init__(self):
        super().__init__("runtime.success")

    def format(self, data: Dict[str, Any]) -> str:
        """Format runtime success."""
        sorted_data = self._sort_dict(data)
        return f"✓ Success\n{json.dumps(sorted_data, indent=2, sort_keys=True)}"


class RuntimeErrorFormatter(SDKFormatter):
    """Format execution error."""

    def __init__(self):
        super().__init__("runtime.error")

    def format(self, data: Dict[str, Any]) -> str:
        """Format runtime error."""
        sorted_data = self._sort_dict(data)
        return f"✗ Error\n{json.dumps(sorted_data, indent=2, sort_keys=True)}"


class RuntimeReplayFormatter(SDKFormatter):
    """Format replay execution."""

    def __init__(self):
        super().__init__("runtime.replay")

    def format(self, data: Dict[str, Any]) -> str:
        """Format runtime replay."""
        sorted_data = self._sort_dict(data)
        return f"⟲ Replay\n{json.dumps(sorted_data, indent=2, sort_keys=True)}"


class OutputJsonFormatter(SDKFormatter):
    """Format as JSON output."""

    def __init__(self):
        super().__init__("output.json")

    def format(self, data: Dict[str, Any]) -> str:
        """Format as JSON."""
        sorted_data = self._sort_dict(data)
        return json.dumps(sorted_data, indent=2, sort_keys=True)


class OutputTextFormatter(SDKFormatter):
    """Format as text output."""

    def __init__(self):
        super().__init__("output.text")

    def format(self, data: Dict[str, Any]) -> str:
        """Format as text."""
        lines = []
        for key, value in sorted(data.items()):
            if isinstance(value, dict):
                lines.append(f"{key}:")
                for k, v in sorted(value.items()):
                    lines.append(f"  {k}: {v}")
            else:
                lines.append(f"{key}: {value}")
        return "\n".join(lines)


class OutputProfilingFormatter(SDKFormatter):
    """Format profiling output."""

    def __init__(self):
        super().__init__("output.profiling")

    def format(self, data: Dict[str, Any]) -> str:
        """Format profiling data."""
        sorted_data = self._sort_dict(data)
        lines = []
        if "timing" in sorted_data:
            lines.append("Timing:")
            for k, v in sorted(sorted_data["timing"].items()):
                lines.append(f"  {k}: {v}ms")
        if "memory" in sorted_data:
            lines.append("Memory:")
            for k, v in sorted(sorted_data["memory"].items()):
                lines.append(f"  {k}: {v}MB")
        return "\n".join(lines) if lines else json.dumps(sorted_data, indent=2, sort_keys=True)


class OutputGovernanceFormatter(SDKFormatter):
    """Format governance output."""

    def __init__(self):
        super().__init__("output.governance")

    def format(self, data: Dict[str, Any]) -> str:
        """Format governance data."""
        sorted_data = self._sort_dict(data)
        return json.dumps(sorted_data, indent=2, sort_keys=True)


class OutputPresenceFormatter(SDKFormatter):
    """Format presence output."""

    def __init__(self):
        super().__init__("output.presence")

    def format(self, data: Dict[str, Any]) -> str:
        """Format presence data."""
        sorted_data = self._sort_dict(data)
        return json.dumps(sorted_data, indent=2, sort_keys=True)


class OutputWorkspaceFormatter(SDKFormatter):
    """Format workspace output."""

    def __init__(self):
        super().__init__("output.workspace")

    def format(self, data: Dict[str, Any]) -> str:
        """Format workspace data."""
        sorted_data = self._sort_dict(data)
        return json.dumps(sorted_data, indent=2, sort_keys=True)


class OutputClusterFormatter(SDKFormatter):
    """Format cluster output."""

    def __init__(self):
        super().__init__("output.cluster")

    def format(self, data: Dict[str, Any]) -> str:
        """Format cluster data."""
        sorted_data = self._sort_dict(data)
        return json.dumps(sorted_data, indent=2, sort_keys=True)


class OutputDeterminismFormatter(SDKFormatter):
    """Format determinism check output."""

    def __init__(self):
        super().__init__("output.determinism_check")

    def format(self, data: Dict[str, Any]) -> str:
        """Format determinism check."""
        sorted_data = self._sort_dict(data)
        lines = []
        if data.get("deterministic"):
            lines.append("✓ Deterministic")
        else:
            lines.append("✗ Non-deterministic")
        if "diff" in data:
            lines.append("Differences:")
            for diff in data["diff"]:
                lines.append(f"  - {diff}")
        return "\n".join(lines) if lines else json.dumps(sorted_data, indent=2, sort_keys=True)


class OutputLineageFormatter(SDKFormatter):
    """Format lineage output."""

    def __init__(self):
        super().__init__("output.lineage")

    def format(self, data: Dict[str, Any]) -> str:
        """Format lineage data."""
        sorted_data = self._sort_dict(data)
        return json.dumps(sorted_data, indent=2, sort_keys=True)


class OutputTestResultsFormatter(SDKFormatter):
    """Format test results output."""

    def __init__(self):
        super().__init__("output.test_results")

    def format(self, data: Dict[str, Any]) -> str:
        """Format test results."""
        sorted_data = self._sort_dict(data)
        lines = []
        lines.append(f"Total: {data.get('total', 0)}")
        lines.append(f"Passed: {data.get('passed', 0)}")
        lines.append(f"Failed: {data.get('failed', 0)}")
        if data.get('skipped', 0) > 0:
            lines.append(f"Skipped: {data.get('skipped', 0)}")
        return "\n".join(lines) if lines else json.dumps(sorted_data, indent=2, sort_keys=True)


class OutputDiagramFormatter(SDKFormatter):
    """Format diagram output."""

    def __init__(self):
        super().__init__("output.diagram")

    def format(self, data: Dict[str, Any]) -> str:
        """Format diagram."""
        sorted_data = self._sort_dict(data)
        if "content" in data:
            return data["content"]
        return json.dumps(sorted_data, indent=2, sort_keys=True)


class OutputRuntimeStatusFormatter(SDKFormatter):
    """Format runtime status output."""

    def __init__(self):
        super().__init__("output.runtime_status")

    def format(self, data: Dict[str, Any]) -> str:
        """Format runtime status."""
        sorted_data = self._sort_dict(data)
        lines = []
        lines.append(f"Status: {data.get('status', 'unknown')}")
        if "uptime_seconds" in data:
            lines.append(f"Uptime: {data['uptime_seconds']} seconds")
        if "nodes" in data:
            nodes_val = data['nodes']
            if isinstance(nodes_val, list):
                lines.append(f"Nodes: {len(nodes_val)}")
            else:
                lines.append(f"Nodes: {nodes_val}")
        return "\n".join(lines) if lines else json.dumps(sorted_data, indent=2, sort_keys=True)


class LanguageExplainFormatter(SDKFormatter):
    """Format language explain output."""

    def __init__(self):
        super().__init__("language.explain")

    def format(self, data: Dict[str, Any]) -> str:
        """Format explain output."""
        sorted_data = self._sort_dict(data)
        return json.dumps(sorted_data, indent=2, sort_keys=True)


class LanguageTraceFormatter(SDKFormatter):
    """Format language trace output."""

    def __init__(self):
        super().__init__("language.trace")

    def format(self, data: Dict[str, Any]) -> str:
        """Format trace output."""
        sorted_data = self._sort_dict(data)
        return json.dumps(sorted_data, indent=2, sort_keys=True)


class LanguageIRDumpFormatter(SDKFormatter):
    """Format IR dump output."""

    def __init__(self):
        super().__init__("language.ir_dump")

    def format(self, data: Dict[str, Any]) -> str:
        """Format IR dump."""
        sorted_data = self._sort_dict(data)
        if "ir" in data:
            return data["ir"]
        return json.dumps(sorted_data, indent=2, sort_keys=True)


class RegistryInspectionFormatter(SDKFormatter):
    """Format registry inspection output."""

    def __init__(self):
        super().__init__("registry.inspection")

    def format(self, data: Dict[str, Any]) -> str:
        """Format registry inspection."""
        sorted_data = self._sort_dict(data)
        return json.dumps(sorted_data, indent=2, sort_keys=True)


class MessageEventFormatter(SDKFormatter):
    """Format message event output."""

    def __init__(self):
        super().__init__("message.event")

    def format(self, data: Dict[str, Any]) -> str:
        """Format message event."""
        sorted_data = self._sort_dict(data)
        return json.dumps(sorted_data, indent=2, sort_keys=True)


# ============================================================================
# FORMATTER REGISTRY
# ============================================================================

class SDKFormatterRegistry:
    """Registry of all SDK formatters."""

    def __init__(self):
        """Initialize registry with all formatters."""
        self._formatters: Dict[str, SDKFormatter] = {
            # Runtime
            "runtime.success": RuntimeSuccessFormatter(),
            "runtime.error": RuntimeErrorFormatter(),
            "runtime.replay": RuntimeReplayFormatter(),
            # Output
            "output.json": OutputJsonFormatter(),
            "output.text": OutputTextFormatter(),
            "output.profiling": OutputProfilingFormatter(),
            "output.governance": OutputGovernanceFormatter(),
            "output.presence": OutputPresenceFormatter(),
            "output.workspace": OutputWorkspaceFormatter(),
            "output.cluster": OutputClusterFormatter(),
            "output.determinism_check": OutputDeterminismFormatter(),
            "output.lineage": OutputLineageFormatter(),
            "output.test_results": OutputTestResultsFormatter(),
            "output.diagram": OutputDiagramFormatter(),
            "output.runtime_status": OutputRuntimeStatusFormatter(),
            # Language
            "language.explain": LanguageExplainFormatter(),
            "language.trace": LanguageTraceFormatter(),
            "language.ir_dump": LanguageIRDumpFormatter(),
            # Registry
            "registry.inspection": RegistryInspectionFormatter(),
            # Message
            "message.event": MessageEventFormatter(),
        }

    def get_formatter(self, formatter_type: str) -> Optional[SDKFormatter]:
        """Get formatter by type."""
        return self._formatters.get(formatter_type)

    def format(self, formatter_type: str, data: Dict[str, Any]) -> str:
        """Format data using registered formatter."""
        formatter = self.get_formatter(formatter_type)
        if not formatter:
            raise ValueError(f"Unknown formatter type: {formatter_type}")
        return formatter.format(data)

    def list_formatters(self) -> list:
        """List all registered formatters."""
        return sorted(self._formatters.keys())


# Global registry instance
_global_registry = SDKFormatterRegistry()


def get_sdk_formatter(formatter_type: str) -> Optional[SDKFormatter]:
    """Get formatter from global registry."""
    return _global_registry.get_formatter(formatter_type)


def format_with_sdk(formatter_type: str, data: Dict[str, Any]) -> str:
    """Format data using global registry."""
    return _global_registry.format(formatter_type, data)
