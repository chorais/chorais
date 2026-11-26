"""
GovernorOrchestrationRuntime final binding layer (X.4.7.4).

Top-level orchestration entrypoint used by Scena Orchestrator for governance
checks before provider execution.
"""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any, Mapping

from chorais.execution.governor.runtime import GovernorRuntime
from chorais.governor.models import (
    GovernorDecision,
    GovernorEscalation,
    GovernorEscalationError,
    GovernorTokenError,
    TokenUsage,
)


class GovernorOrchestrationRuntime:
    """Canonical final binding layer for governor runtime orchestration."""

    __slots__ = ("runtime",)

    def __init__(self) -> None:
        self.runtime = GovernorRuntime()

    def evaluate(self, context: Any, usage: TokenUsage) -> GovernorDecision:
        """Run deterministic governor evaluation through the composed runtime."""
        if not isinstance(usage, TokenUsage):
            raise GovernorTokenError(
                "GovernorOrchestrationRuntime.evaluate requires TokenUsage",
                scena_name=self._resolve_scena_name(context),
                provider_name=self._resolve_provider_name(usage),
                context_metadata={"usage_type": type(usage).__name__},
            )

        config = self._resolve_governor_config(context)
        self._resolve_backend_from_registry(context, config)
        decision = self.runtime.evaluate(context, usage)

        self._governor_metadata(context).setdefault(
            "orchestration", {}
        ).update(
            {
                "entrypoint": "GovernorOrchestrationRuntime.evaluate",
                "timestamp": datetime.now(timezone.utc).isoformat(),
            }
        )
        return decision

    def check_and_gate(self, context: Any, usage: TokenUsage) -> GovernorDecision:
        """Evaluate and attach explicit orchestration gate metadata."""
        decision = self.evaluate(context, usage)

        governor_meta = self._governor_metadata(context)
        governor_meta.setdefault("runtime_gates", []).append(
            {
                "timestamp": decision.timestamp.isoformat(),
                "gated": not decision.is_allowed,
                "is_allowed": decision.is_allowed,
                "reason": decision.reason,
                "entrypoint": "GovernorOrchestrationRuntime.check_and_gate",
            }
        )
        return decision

    def escalate(self, context: Any, decision: GovernorDecision) -> GovernorEscalation:
        """Delegate escalation generation and ensure metadata is attached."""
        if not isinstance(decision, GovernorDecision):
            raise GovernorEscalationError(
                "GovernorOrchestrationRuntime.escalate requires GovernorDecision",
                scena_name=self._resolve_scena_name(context),
                provider_name=self._resolve_provider_name(None),
                context_metadata={"decision_type": type(decision).__name__},
            )
        return self.runtime.escalate(context, decision)

    def is_allowed(self, context: Any, usage: TokenUsage) -> bool:
        """Convenience wrapper used by orchestrator and runtime transitions."""
        return self.check_and_gate(context, usage).is_allowed

    def _resolve_governor_config(self, context: Any) -> Any:
        scena_context = getattr(context, "scena_context", None)
        governor_cfg = getattr(scena_context, "governor_config", None)
        if governor_cfg is None:
            raise GovernorEscalationError(
                "No governor_config found on execution context",
                scena_name=self._resolve_scena_name(context),
                provider_name=self._resolve_provider_name(None),
            )
        return dict(governor_cfg) if isinstance(governor_cfg, Mapping) else governor_cfg

    def _resolve_backend_from_registry(self, context: Any, config: Any) -> object:
        registry = getattr(context, "registry", None)
        if registry is None and getattr(context, "registry_hub", None) is not None:
            registry = context.registry_hub
            context.registry = registry

        if registry is None or not hasattr(registry, "governors"):
            raise GovernorEscalationError(
                "ExecutionContext.registry.governors is required for governor backend resolution",
                scena_name=self._resolve_scena_name(context),
                provider_name=self._resolve_provider_name(None),
            )

        backend_name = getattr(config, "backend_name", None)
        if isinstance(config, Mapping):
            backend_name = config.get("backend_name")

        if not isinstance(backend_name, str) or not backend_name:
            raise GovernorEscalationError(
                "governor_config.backend_name must be a non-empty string",
                scena_name=self._resolve_scena_name(context),
                provider_name=self._resolve_provider_name(None),
            )

        try:
            # Hub facade preferred; fallback preserves duck-typed registry
            # surfaces that expose only the category registry.
            resolver = getattr(registry, "resolve_governor_backend", None)
            if callable(resolver):
                return resolver(backend_name)
            return registry.governors.get(backend_name)
        except Exception as exc:
            raise GovernorEscalationError(
                "Failed to resolve governor backend via registry.governors.get",
                scena_name=self._resolve_scena_name(context),
                provider_name=self._resolve_provider_name(None),
                context_metadata={"backend_name": backend_name},
            ) from exc

    def _governor_metadata(self, context: Any) -> dict[str, Any]:
        metadata = getattr(context, "metadata", None)
        if not isinstance(metadata, dict):
            metadata = {}
            setattr(context, "metadata", metadata)
        governor_meta = metadata.setdefault("governor", {})
        if not isinstance(governor_meta, dict):
            governor_meta = {}
            metadata["governor"] = governor_meta
        return governor_meta

    def _resolve_scena_name(self, context: Any) -> str | None:
        resources_ir = getattr(
            getattr(context, "scena_context", None), "resources_effective_ir", None
        )
        if resources_ir is not None and hasattr(resources_ir, "name"):
            return getattr(resources_ir, "name")
        persona_id = getattr(context, "persona_id", None)
        if isinstance(persona_id, str) and persona_id:
            return persona_id
        return None

    def _resolve_provider_name(self, usage: TokenUsage | None) -> str | None:
        if usage is None:
            return None
        return usage.provider_name


__all__ = ["GovernorOrchestrationRuntime"]
