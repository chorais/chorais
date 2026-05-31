"""Orchestrator-level error and escalation handling (X.4.8.4)."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from typing import Any, Mapping

from chorais.execution.orchestrator.clock import Clock, SystemClock
from chorais.orchestrator.models import OrchestratorError, OrchestratorStage


@dataclass(frozen=True)
class _EscalationRecord:
    stage: str
    error_type: str
    message: str
    context_snapshot: Mapping[str, Any]
    timestamp: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "stage": self.stage,
            "error_type": self.error_type,
            "message": self.message,
            "context_snapshot": dict(self.context_snapshot),
            "timestamp": self.timestamp,
        }


class OrchestratorErrorHandler:
    """Single source of orchestrator-level error semantics."""

    __slots__ = ("clock",)

    def __init__(self, clock: Clock | None = None) -> None:
        self.clock = clock if clock is not None else SystemClock()

    def handle_stage_error(
        self,
        context: Any,
        stage: OrchestratorStage,
        exception: Exception,
    ) -> OrchestratorError:
        scena_name = self._resolve_scena_name(context)
        stage_type = stage.stage_type
        subsystem_meta = self._subsystem_metadata_snapshot(context, stage_type)
        continuation_policy = self.continuation_policy(context)

        mapped_error_type = (
            stage_type
            if stage_type in {
                "ingress",
                "safety",
                "governor",
                "provider",
                "memory",
                "persona",
                "cluster",
            }
            else "unknown"
        )

        return OrchestratorError(
            error_type=mapped_error_type,  # type: ignore[arg-type]
            message=str(exception) or type(exception).__name__,
            stage=stage.name,
            metadata={
                "exception_type": type(exception).__name__,
                "stage_type": stage_type,
                "scena_name": scena_name,
                "subsystem_metadata": subsystem_meta,
                "continuation_policy": continuation_policy,
            },
            timestamp=self.clock.now(),
        )

    def should_halt(self, stage_type: str, error: OrchestratorError) -> bool:
        policy = error.metadata.get("continuation_policy", {})
        if not isinstance(policy, Mapping):
            policy = {}

        if stage_type in {"ingress", "safety", "governor", "finalize", "unknown"}:
            return True
        if stage_type == "provider":
            return not bool(policy.get("continue_on_provider_error", False))
        if stage_type == "memory":
            return not bool(policy.get("continue_on_memory_error", False))
        if stage_type == "persona":
            return not bool(policy.get("continue_on_persona_error", False))
        if stage_type == "cluster":
            return not bool(policy.get("continue_on_cluster_error", False))
        return True

    def record_escalation(
        self,
        context: Any,
        stage: OrchestratorStage,
        error: OrchestratorError,
    ) -> None:
        try:
            metadata = getattr(context, "metadata", None)
            if not isinstance(metadata, dict):
                return
            orchestrator = metadata.setdefault("orchestrator", {})
            if not isinstance(orchestrator, dict):
                orchestrator = {}
                metadata["orchestrator"] = orchestrator

            escalations = orchestrator.setdefault("escalations", [])
            if not isinstance(escalations, list):
                escalations = []
                orchestrator["escalations"] = escalations

            snapshot = {
                "scena_name": self._resolve_scena_name(context),
                "stage_type": stage.stage_type,
                "metadata_keys": sorted(metadata.keys()),
            }
            record = _EscalationRecord(
                stage=stage.name,
                error_type=error.error_type,
                message=error.message,
                context_snapshot=snapshot,
                timestamp=self.clock.now().isoformat(),
            )
            escalations.append(record.to_dict())
        except Exception:
            # Escalation recording must never fail runtime execution.
            return

    def continuation_policy(self, context: Any) -> dict[str, bool]:
        """Resolve deterministic scena-aware continuation policy flags."""
        return self._continuation_policy(context)

    def _continuation_policy(self, context: Any) -> dict[str, bool]:
        defaults = {
            "continue_on_provider_error": False,
            "continue_on_memory_error": False,
            "continue_on_persona_error": False,
            "continue_on_cluster_error": False,
        }

        scena_context = getattr(context, "scena_context", None)
        policy = getattr(scena_context, "orchestrator_error_policy", None)
        if isinstance(policy, Mapping):
            for key in defaults:
                if key in policy:
                    defaults[key] = bool(policy[key])

        metadata = getattr(context, "metadata", None)
        if isinstance(metadata, dict):
            orchestrator = metadata.get("orchestrator")
            if isinstance(orchestrator, Mapping):
                policy_meta = orchestrator.get("error_policy")
                if isinstance(policy_meta, Mapping):
                    for key in defaults:
                        if key in policy_meta:
                            defaults[key] = bool(policy_meta[key])
        return defaults

    def _subsystem_metadata_snapshot(self, context: Any, stage_type: str) -> dict[str, Any]:
        metadata = getattr(context, "metadata", None)
        if not isinstance(metadata, Mapping):
            return {}
        subsystem = metadata.get(stage_type)
        if isinstance(subsystem, Mapping):
            return self._sanitize_mapping(subsystem)
        return {}

    def _sanitize_mapping(self, mapping: Mapping[str, Any]) -> dict[str, Any]:
        out: dict[str, Any] = {}
        for key in sorted(mapping.keys()):
            if not isinstance(key, str):
                continue
            out[key] = self._sanitize_value(mapping[key])
        return out

    def _sanitize_value(self, value: Any) -> Any:
        if value is None or isinstance(value, (str, int, float, bool)):
            return value
        if isinstance(value, Mapping):
            return self._sanitize_mapping(value)
        if isinstance(value, (list, tuple)):
            return [self._sanitize_value(item) for item in value]
        if hasattr(value, "to_dict") and callable(value.to_dict):
            try:
                return self._sanitize_value(value.to_dict())
            except Exception:
                return str(value)
        return str(value)

    def _resolve_scena_name(self, context: Any) -> str | None:
        scena_context = getattr(context, "scena_context", None)
        resources_ir = getattr(scena_context, "resources_effective_ir", None)
        name = getattr(resources_ir, "name", None)
        if isinstance(name, str) and name:
            return name
        persona = getattr(context, "persona_id", None)
        return persona if isinstance(persona, str) and persona else None


__all__ = ["OrchestratorErrorHandler"]
