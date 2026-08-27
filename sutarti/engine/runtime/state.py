from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass(slots=True)
class EngineState:
    phase: str = "created"
    lifecycle_history: list[str] = field(default_factory=lambda: ["created"])
    lifecycle_clock: int = 0
    loaded_at: datetime | None = None
    verified_at: datetime | None = None
    ready_at: datetime | None = None
    started_at: datetime | None = None
    stopped_at: datetime | None = None
    registry_hub: Any | None = None
    communication_runtime: Any | None = None
    sync_runtime: Any | None = None
    substrate_runtime: Any | None = None
    execution_runtime: Any | None = None
    chorais_runtime_hub: Any | None = None
    chorais_execution_engine: Any | None = None
    persona_registry: Any | None = None
    persona_adapter: Any | None = None
    persona_memory: Any | None = None
    scena_registry: Any | None = None
    scena_adapter: Any | None = None
    scena_graph_builder: Any | None = None
    scena_transition_engine: Any | None = None
    persona_scena_runtime: Any | None = None
    scena_ir_runtime: Any | None = None
    cluster_registry: Any | None = None
    cluster_execution_runtime: Any | None = None
    cluster_adapter: Any | None = None
    ir_registry: Any | None = None
    ir_transform_runtime: Any | None = None
    ir_execution_mapper: Any | None = None
    ir_persona_mapper: Any | None = None
    ir_scena_mapper: Any | None = None
    safety_runtime: Any | None = None
    verification_hooks: dict[str, list[Any]] = field(default_factory=dict)
    route_table: dict[str, str] = field(default_factory=dict)
    metadata: dict[str, Any] = field(default_factory=dict)

    def mark_initialized(self) -> None:
        self._transition("init")

    def mark_loaded(self) -> None:
        self._transition("loaded")
        self.loaded_at = datetime.now(tz=timezone.utc)

    def mark_verified(self) -> None:
        self._transition("verified")
        self.verified_at = datetime.now(tz=timezone.utc)

    def mark_ready(self) -> None:
        self._transition("ready")
        self.ready_at = datetime.now(tz=timezone.utc)

    def mark_started(self) -> None:
        self._transition("started")
        self.started_at = datetime.now(tz=timezone.utc)

    def mark_stopped(self) -> None:
        self._transition("stopped")
        self.stopped_at = datetime.now(tz=timezone.utc)

    def _transition(self, phase: str) -> None:
        self.phase = phase
        self.lifecycle_clock += 1
        self.lifecycle_history.append(phase)


__all__ = ["EngineState"]
