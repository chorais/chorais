from __future__ import annotations

from typing import Any

from chorais.runtime.runtime_classes import to_canonical_dict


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
