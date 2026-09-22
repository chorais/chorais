from __future__ import annotations

from typing import Any

from chorais.runtime.runtime_classes import to_canonical_dict
from chord.lowering.inheritance_inspector import GovernanceInspector
from chord.cli_helpers.inheritance_formatter import InheritanceOutputFormatter


def inspect_scena_metadata(file_ir: Any, effective_ir: Any) -> dict[str, Any]:
    """Build deterministic metadata inspection payload."""

    profiles = {
        key: to_canonical_dict(value)
        for key, value in sorted(file_ir.profiles.items(), key=lambda item: item[0])
    }
    postures = {
        key: to_canonical_dict(value)
        for key, value in sorted(file_ir.postures.items(), key=lambda item: item[0])
    }

    return {
        "scena": {
            "name": effective_ir.name,
            "version": effective_ir.version,
            "entry_stage": effective_ir.entry_stage,
            "metadata": to_canonical_dict({"values": effective_ir.metadata}).get("values", {}),
        },
        "governance_envelope": to_canonical_dict(effective_ir.governance_envelope),
        "profiles": profiles,
        "postures": postures,
    }


def inspect_scena_origins(effective_ir: Any, output_format: str = "text", no_color: bool = False) -> str:
    """Inspect origins of all inherited elements."""
    formatter = InheritanceOutputFormatter(no_color=no_color)
    
    if output_format == "json":
        return formatter.format_origins_json(effective_ir)
    elif output_format == "yaml":
        return formatter.format_origins_yaml(effective_ir)
    else:
        return formatter.format_origins_text(effective_ir)


def inspect_scena_inheritance(effective_ir: Any, output_format: str = "text", no_color: bool = False) -> str:
    """Inspect inheritance chain + merge report."""
    formatter = InheritanceOutputFormatter(no_color=no_color)
    
    if output_format == "json":
        return formatter.format_inheritance_json(effective_ir)
    elif output_format == "yaml":
        return formatter.format_inheritance_yaml(effective_ir)
    else:
        return formatter.format_inheritance_text(effective_ir)


def inspect_scena_conflicts(effective_ir: Any, output_format: str = "text", no_color: bool = False) -> str:
    """Inspect inheritance conflicts."""
    formatter = InheritanceOutputFormatter(no_color=no_color)
    
    if output_format == "json":
        return formatter.format_conflicts_json(effective_ir)
    else:
        return formatter.format_conflicts_text(effective_ir)


def inspect_scena_traces(effective_ir: Any, output_format: str = "text", no_color: bool = False) -> str:
    """Inspect inheritance traces."""
    formatter = InheritanceOutputFormatter(no_color=no_color)
    
    if output_format == "json":
        return formatter.format_traces_json(effective_ir)
    else:
        return formatter.format_traces_text(effective_ir)


def inspect_assembly_origins(effective_ir: Any, output_format: str = "text", no_color: bool = False) -> str:
    """Inspect origins for assembly."""
    return inspect_scena_origins(effective_ir, output_format, no_color)


def inspect_assembly_inheritance(effective_ir: Any, output_format: str = "text", no_color: bool = False) -> str:
    """Inspect inheritance chain for assembly."""
    return inspect_scena_inheritance(effective_ir, output_format, no_color)


def inspect_assembly_conflicts(effective_ir: Any, output_format: str = "text", no_color: bool = False) -> str:
    """Inspect conflicts for assembly."""
    return inspect_scena_conflicts(effective_ir, output_format, no_color)


def inspect_assembly_traces(effective_ir: Any, output_format: str = "text", no_color: bool = False) -> str:
    """Inspect traces for assembly."""
    return inspect_scena_traces(effective_ir, output_format, no_color)
