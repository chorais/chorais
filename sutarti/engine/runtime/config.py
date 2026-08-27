from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(slots=True)
class EngineConfig:
    enable_safety: bool = True
    enable_verification: bool = True
    enable_sync: bool = True
    enable_registry_hub: bool = True
    enable_execution: bool = True
    enable_substrate: bool = True
    delegation_mode: str = "permissive"
    metadata: dict[str, object] = field(default_factory=dict)


__all__ = ["EngineConfig"]
