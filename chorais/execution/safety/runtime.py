"""
SafetyRuntime Orchestration Layer — X.4.4.5.

This is the top-level safety runtime entrypoint consumed by execution layers.
It composes SafetyPipelineRuntime and SafetyEscalationRuntime while keeping
backend resolution registry-driven and deterministic.
"""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any

from chorais.execution.safety.escalation_runtime import SafetyEscalationRuntime
from chorais.execution.safety.pipeline_runtime import SafetyPipelineRuntime
from chorais.safety.models import (
    SafetyEscalation,
    SafetyPipelineConfig,
    SafetyPipelineError,
    SafetyResult,
    SafetySignal,
    SafetySignalError,
    SafetyViolation,
)


class SafetyRuntime:
    """Canonical runtime entrypoint for all safety checks during execution."""

    __slots__ = ("_pipeline_cls", "pipeline", "escalation")

    def __init__(self) -> None:
        # Composition handles orchestration; backend logic lives in pipeline runtime.
        self._pipeline_cls = SafetyPipelineRuntime
        self.pipeline = SafetyPipelineRuntime
        self.escalation = SafetyEscalationRuntime()

    def evaluate(self, context: Any, text: str) -> SafetyResult:
        """
        Evaluate text through pipeline runtime and apply scena safety policies.
        """
        config = self._resolve_safety_config(context)

        # Validate signal shape early for deterministic typed failure behavior.
        self._build_signal_preview(context, text, config)

        # Enforce registry-driven backend resolution before evaluation.
        self._resolve_backend_from_registry(context, config)

        pipeline_runtime = self._pipeline_cls(context)
        pipeline_result = pipeline_runtime.evaluate(text)
        final_result = self.escalation.apply_policies(context, pipeline_result)

        self._update_context_snapshot(context, config, final_result)
        return final_result

    def check_and_gate(self, context: Any, text: str) -> SafetyResult:
        """
        Evaluate text and attach explicit gating metadata for runtime callers.
        """
        config = self._resolve_safety_config(context)
        result = self.evaluate(context, text)
        gated = self.escalation.should_gate(result, config)

        metadata = getattr(context, "metadata", None)
        if isinstance(metadata, dict):
            safety_meta = metadata.setdefault("safety", {})
            if isinstance(safety_meta, dict):
                safety_meta.setdefault("runtime_gates", []).append(
                    {
                        "timestamp": datetime.now(timezone.utc).isoformat(),
                        "pipeline_name": config.pipeline_name,
                        "backend_name": config.backend_name,
                        "policy": config.escalation_policy,
                        "gated": gated,
                        "is_safe": result.is_safe,
                    }
                )

        return result

    def escalate(
        self,
        context: Any,
        violation: SafetyViolation,
    ) -> SafetyEscalation:
        """Generate and attach one escalation event without mutating SafetyResult."""
        config = self._resolve_safety_config(context)
        escalation = self.escalation.generate_escalation(context, violation, config)

        metadata = getattr(context, "metadata", None)
        if isinstance(metadata, dict):
            safety_meta = metadata.setdefault("safety", {})
            if isinstance(safety_meta, dict):
                safety_meta.setdefault("escalations", []).append(escalation.to_dict())

        return escalation

    def is_safe(self, context: Any, text: str) -> bool:
        """Convenience wrapper for policy-aware safety boolean checks."""
        return self.check_and_gate(context, text).is_safe

    def _resolve_safety_config(self, context: Any) -> SafetyPipelineConfig:
        scena_context = getattr(context, "scena_context", None)
        if scena_context is not None:
            scena_cfg = getattr(scena_context, "safety_config", None)
            if isinstance(scena_cfg, SafetyPipelineConfig):
                return scena_cfg
            if isinstance(scena_cfg, dict):
                return SafetyPipelineConfig(**scena_cfg)

            ingress_map = getattr(scena_context, "ingress_map", None)
            if isinstance(ingress_map, dict) and "safety" in ingress_map:
                cfg = ingress_map["safety"]
                if isinstance(cfg, SafetyPipelineConfig):
                    return cfg
                if isinstance(cfg, dict):
                    return SafetyPipelineConfig(**cfg)

        safety_context = getattr(context, "safety_context", None)
        if isinstance(safety_context, dict) and "config" in safety_context:
            cfg = safety_context["config"]
            if isinstance(cfg, SafetyPipelineConfig):
                return cfg
            if isinstance(cfg, dict):
                return SafetyPipelineConfig(**cfg)

        raise SafetyPipelineError(
            "No SafetyPipelineConfig found on execution context",
            scena_name=self._resolve_scena_name(context),
            context_metadata={"metadata_keys": sorted(getattr(context, "metadata", {}).keys())},
        )

    def _resolve_backend_from_registry(
        self, context: Any, config: SafetyPipelineConfig
    ) -> object:
        registry = getattr(context, "registry", None)
        if registry is None and getattr(context, "registry_hub", None) is not None:
            registry = context.registry_hub
            context.registry = registry

        if registry is None:
            raise SafetyPipelineError(
                "ExecutionContext.registry is required for safety backend resolution",
                backend_name=config.backend_name,
                pipeline_name=config.pipeline_name,
                scena_name=self._resolve_scena_name(context),
            )

        try:
            return registry.safety.get(config.backend_name)
        except Exception as exc:
            raise SafetyPipelineError(
                "Failed to resolve safety backend via registry.safety.get",
                backend_name=config.backend_name,
                pipeline_name=config.pipeline_name,
                scena_name=self._resolve_scena_name(context),
                context_metadata={"backend_name": config.backend_name},
            ) from exc

    def _build_signal_preview(
        self, context: Any, text: str, config: SafetyPipelineConfig
    ) -> SafetySignal:
        metadata = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "request_id": getattr(context, "request_id", None),
            "pipeline_name": config.pipeline_name,
            "backend_name": config.backend_name,
            "persona_id": getattr(context, "persona_id", None),
            "cluster_id": getattr(context, "cluster_id", None),
        }
        try:
            return SafetySignal(text=text, metadata=metadata, source="provider_output")
        except SafetySignalError:
            raise
        except Exception as exc:  # pragma: no cover - defensive path
            raise SafetySignalError(
                "Failed to construct SafetySignal in SafetyRuntime",
                backend_name=config.backend_name,
                pipeline_name=config.pipeline_name,
                scena_name=self._resolve_scena_name(context),
            ) from exc

    def _update_context_snapshot(
        self,
        context: Any,
        config: SafetyPipelineConfig,
        result: SafetyResult,
    ) -> None:
        metadata = getattr(context, "metadata", None)
        if not isinstance(metadata, dict):
            return

        safety_meta = metadata.setdefault("safety", {})
        if not isinstance(safety_meta, dict):
            safety_meta = {}
            metadata["safety"] = safety_meta

        safety_meta["pipeline"] = config.pipeline_name
        safety_meta["backend"] = config.backend_name
        safety_meta["violations"] = [v.to_dict() for v in result.violations]
        safety_meta.setdefault("escalations", [])
        safety_meta["is_safe"] = result.is_safe
        safety_meta["timestamp"] = datetime.now(timezone.utc).isoformat()

    def _resolve_scena_name(self, context: Any) -> str | None:
        resources_ir = getattr(getattr(context, "scena_context", None), "resources_effective_ir", None)
        if resources_ir is not None and hasattr(resources_ir, "name"):
            return getattr(resources_ir, "name")
        return None


__all__ = ["SafetyRuntime"]