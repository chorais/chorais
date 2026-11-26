"""
IngressRuntime Orchestration Layer — X.4.5.5.

Top-level ingress runtime entrypoint consumed by execution layers.
Composes IngressRoutingRuntime and IngressPolicyRuntime while keeping backend
resolution registry-driven and deterministic.
"""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any

from chorais.execution.ingress.policy_runtime import IngressPolicyRuntime
from chorais.execution.ingress.routing_runtime import IngressRoutingRuntime
from chorais.ingress.models import (
    IngressDecision,
    IngressEscalation,
    IngressPipelineConfig,
    IngressPolicyError,
    IngressRoute,
    IngressRouteError,
    IngressSignal,
    IngressSignalError,
)


class IngressRuntime:
    """Canonical top-level runtime entrypoint for ingress decisions."""

    __slots__ = ("_routing_cls", "routing", "policy")

    def __init__(self) -> None:
        # Backend logic stays in routing runtime; orchestration only here.
        self._routing_cls = IngressRoutingRuntime
        self.routing = IngressRoutingRuntime
        self.policy = IngressPolicyRuntime()

    def route(self, context: Any, text: str) -> IngressDecision:
        """Route one text input through the ingress subsystem."""
        config = self._resolve_ingress_config(context)
        self._build_signal_preview(context, text, config)
        self._resolve_backend_from_registry(context, config)

        decision = self._routing_cls(context).route(text)
        self._update_context_snapshot(context, config, decision)
        return decision

    def check_and_gate(self, context: Any, text: str) -> IngressDecision:
        """Route input and attach explicit gating metadata for callers."""
        config = self._resolve_ingress_config(context)
        decision = self.route(context, text)
        gated = not decision.is_allowed

        metadata = getattr(context, "metadata", None)
        if isinstance(metadata, dict):
            ingress_meta = metadata.setdefault("ingress", {})
            if isinstance(ingress_meta, dict):
                ingress_meta.setdefault("runtime_gates", []).append(
                    {
                        "timestamp": datetime.now(timezone.utc).isoformat(),
                        "pipeline_name": config.pipeline_name,
                        "backend_name": config.backend_name,
                        "policy": decision.policy_applied,
                        "gated": gated,
                        "is_allowed": decision.is_allowed,
                    }
                )

        return decision

    def escalate(self, context: Any, route: IngressRoute) -> IngressEscalation:
        """Generate and attach one escalation event without mutating decision state."""
        config = self._resolve_ingress_config(context)
        if not isinstance(route, IngressRoute):
            raise IngressRouteError(
                "IngressRuntime.escalate requires an IngressRoute",
                backend_name=config.backend_name,
                scena_name=self._resolve_scena_name(context),
                context_metadata={"route_type": type(route).__name__},
            )
        if config.policy is None:
            raise IngressPolicyError(
                "Cannot escalate without an IngressPolicy on ingress config",
                backend_name=config.backend_name,
                scena_name=self._resolve_scena_name(context),
                context_metadata={"pipeline_name": config.pipeline_name},
            )

        escalation = self.policy.generate_escalation(context, route, config.policy)

        metadata = getattr(context, "metadata", None)
        if isinstance(metadata, dict):
            ingress_meta = metadata.setdefault("ingress", {})
            if isinstance(ingress_meta, dict):
                ingress_meta.setdefault("escalations", []).append(escalation.to_dict())

        return escalation

    def is_allowed(self, context: Any, text: str) -> bool:
        """Convenience wrapper for ingress allow/deny checks."""
        return self.check_and_gate(context, text).is_allowed

    def _resolve_ingress_config(self, context: Any) -> IngressPipelineConfig:
        scena_context = getattr(context, "scena_context", None)
        if scena_context is not None:
            scena_cfg = getattr(scena_context, "ingress_config", None)
            if isinstance(scena_cfg, IngressPipelineConfig):
                return scena_cfg
            if isinstance(scena_cfg, dict):
                return IngressPipelineConfig(**scena_cfg)

            ingress_map = getattr(scena_context, "ingress_map", None)
            if isinstance(ingress_map, dict) and "ingress" in ingress_map:
                cfg = ingress_map["ingress"]
                if isinstance(cfg, IngressPipelineConfig):
                    return cfg
                if isinstance(cfg, dict):
                    return IngressPipelineConfig(**cfg)

        raise IngressPolicyError(
            "No IngressPipelineConfig found on execution context",
            scena_name=self._resolve_scena_name(context),
            context_metadata={"metadata_keys": sorted(getattr(context, "metadata", {}).keys())},
        )

    def _resolve_backend_from_registry(
        self, context: Any, config: IngressPipelineConfig
    ) -> object:
        registry = getattr(context, "registry", None)
        if registry is None and getattr(context, "registry_hub", None) is not None:
            registry = context.registry_hub
            context.registry = registry

        if registry is None:
            raise IngressRouteError(
                "ExecutionContext.registry is required for ingress backend resolution",
                backend_name=config.backend_name,
                scena_name=self._resolve_scena_name(context),
                context_metadata={"pipeline_name": config.pipeline_name},
            )

        try:
            # Hub facade preferred; fallback preserves duck-typed registry
            # surfaces that expose only the category registry.
            resolver = getattr(registry, "resolve_ingress_backend", None)
            if callable(resolver):
                return resolver(config.backend_name)
            return registry.ingress.get(config.backend_name)
        except Exception as exc:
            raise IngressRouteError(
                "Failed to resolve ingress backend via registry.ingress.get",
                backend_name=config.backend_name,
                scena_name=self._resolve_scena_name(context),
                context_metadata={"backend_name": config.backend_name},
            ) from exc

    def _build_signal_preview(
        self, context: Any, text: str, config: IngressPipelineConfig
    ) -> IngressSignal:
        ingress_map = (
            getattr(getattr(context, "scena_context", None), "ingress_map", {}) or {}
        )
        source = ingress_map.get("source", "user")
        metadata = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "request_id": getattr(context, "request_id", None),
            "pipeline_name": config.pipeline_name,
            "backend_name": config.backend_name,
            "persona_id": getattr(context, "persona_id", None),
            "cluster_id": getattr(context, "cluster_id", None),
        }
        try:
            return IngressSignal(
                text=text,
                metadata=metadata,
                source=source,  # type: ignore[arg-type]
                timestamp=datetime.now(timezone.utc),
            )
        except IngressSignalError:
            raise
        except Exception as exc:  # pragma: no cover - defensive path
            raise IngressSignalError(
                "Failed to construct IngressSignal in IngressRuntime",
                backend_name=config.backend_name,
                scena_name=self._resolve_scena_name(context),
            ) from exc

    def _update_context_snapshot(
        self,
        context: Any,
        config: IngressPipelineConfig,
        decision: IngressDecision,
    ) -> None:
        metadata = getattr(context, "metadata", None)
        if not isinstance(metadata, dict):
            return

        ingress_meta = metadata.setdefault("ingress", {})
        if not isinstance(ingress_meta, dict):
            ingress_meta = {}
            metadata["ingress"] = ingress_meta

        existing_escalations = ingress_meta.get("escalations", [])
        existing_policy_apps = ingress_meta.get("policy_applications", [])
        existing_runtime_gates = ingress_meta.get("runtime_gates", [])

        ingress_meta["pipeline_name"] = config.pipeline_name
        ingress_meta["backend_name"] = config.backend_name
        ingress_meta["selected_route"] = decision.selected_route.to_dict()
        ingress_meta["candidate_routes"] = [r.to_dict() for r in decision.candidate_routes]
        ingress_meta["policy"] = decision.policy_applied
        ingress_meta["is_allowed"] = decision.is_allowed
        ingress_meta["requires_escalation"] = decision.requires_escalation
        ingress_meta["escalations"] = list(existing_escalations)
        ingress_meta["policy_applications"] = list(existing_policy_apps)
        ingress_meta["runtime_gates"] = list(existing_runtime_gates)
        ingress_meta["timestamp"] = datetime.now(timezone.utc).isoformat()

    def _resolve_scena_name(self, context: Any) -> str | None:
        resources_ir = getattr(
            getattr(context, "scena_context", None), "resources_effective_ir", None
        )
        if resources_ir is not None and hasattr(resources_ir, "name"):
            return getattr(resources_ir, "name")
        return None
