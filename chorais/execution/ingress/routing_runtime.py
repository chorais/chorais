"""
IngressRoutingRuntime — X.4.5.2 (updated X.4.5.3)

The canonical execution layer for all ingress routing decisions.

Orchestrates:
- IngressSignal construction with runtime metadata
- Backend resolution via RuntimeRegistryHub (context.registry.ingress.get)
- Backend routing (IngressBackend.route)
- Scena ingress policy enforcement (delegated to IngressPolicyRuntime)
- Route selection (highest confidence, deterministic tie-break)
- IngressDecision construction
- ExecutionContext metadata update for governance
"""

from __future__ import annotations

from datetime import datetime, timezone
from typing import TYPE_CHECKING, Any

from chorais.execution.registry_errors import IngressRegistryError
from chorais.ingress.backend.interface import IngressBackend
from chorais.ingress.models import (
    IngressDecision,
    IngressEscalation,
    IngressPipelineConfig,
    IngressRoute,
    IngressSignal,
)

if TYPE_CHECKING:
    from chorais.runtime.context import ExecutionContext


class IngressRoutingError(IngressRegistryError):
    """Raised when IngressRoutingRuntime orchestration fails at the scena level."""


class IngressBackendResolutionError(IngressRegistryError):
    """Raised when IngressRoutingRuntime cannot resolve the backend via registry hub."""


class IngressRoutingRuntime:
    """
    Canonical runtime entrypoint for all ingress routing decisions.

    Coordinates signal construction, backend routing, scena policy
    enforcement (via IngressPolicyRuntime), route selection, and
    ExecutionContext metadata attachment.
    """

    __slots__ = ("_context", "_policy_runtime")

    def __init__(self, context: ExecutionContext) -> None:
        from chorais.execution.ingress.policy_runtime import IngressPolicyRuntime

        if context is None:
            raise IngressRoutingError("ExecutionContext cannot be None")
        self._context = context
        self._policy_runtime = IngressPolicyRuntime()
        self._validate_context_requirements()

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def route(self, text: str) -> IngressDecision:
        """
        Execute the full ingress routing pipeline for the given text.

        Pipeline:
        1. Resolve IngressPipelineConfig from scena context
        2. Resolve backend via context.registry.ingress.get(backend_name)
        3. Construct IngressSignal with runtime metadata
        4. Delegate to backend.route(signal) for candidate routes
        5. Delegate to IngressPolicyRuntime.apply_policies() (X.4.5.3)
        6. Determine gating + escalation events via IngressPolicyRuntime
        7. Select highest-confidence route deterministically
        8. Construct IngressDecision
        9. Attach metadata to context.metadata["ingress"]
        """
        config = self._resolve_ingress_config()
        backend = self._resolve_backend(config.backend_name)

        signal = self._construct_signal(text, config)

        # Delegate route production to backend
        raw_routes: list[IngressRoute] = list(backend.route(signal))

        policy = config.policy
        is_allowed = True
        requires_escalation = False
        escalation_events: list[IngressEscalation] = []

        if policy is not None:
            routes, is_allowed, used_fallback = self._policy_runtime.apply_policies(
                self._context, signal, raw_routes, policy
            )

            if not routes:
                if not is_allowed and policy.fallback_route is None:
                    raise IngressRoutingError(
                        f"Ingress policy '{policy.policy_name}' denied the request and "
                        "no fallback route is configured. "
                        "Define IngressPolicy.fallback_route."
                    )
                if is_allowed and policy.fallback_route is None:
                    raise IngressRoutingError(
                        f"Ingress policy '{policy.policy_name}' blocked all routes "
                        "with no fallback route configured. "
                        "Define IngressPolicy.fallback_route or widen allow constraints."
                    )

            ep = policy.escalation_policy
            if ep == "log" and used_fallback:
                requires_escalation = True
                if routes:
                    escalation_events.append(
                        self._policy_runtime.generate_escalation(
                            self._context, routes[0], policy
                        )
                    )
            elif ep == "block_and_escalate":
                requires_escalation = True
                if routes:
                    escalation_events.append(
                        self._policy_runtime.generate_escalation(
                            self._context, routes[0], policy
                        )
                    )
        else:
            routes = raw_routes

        sorted_routes = sorted(routes)
        selected = sorted_routes[0]

        decision = self._build_decision(
            signal=signal,
            selected_route=selected,
            candidate_routes=sorted_routes,
            config=config,
            is_allowed=is_allowed,
            requires_escalation=requires_escalation,
        )

        self._update_context_metadata(decision, config, escalation_events)
        return decision

    # ------------------------------------------------------------------
    # Internal: context validation and resolution
    # ------------------------------------------------------------------

    def _validate_context_requirements(self) -> None:
        if getattr(self._context, "registry", None) is None:
            if getattr(self._context, "registry_hub", None) is not None:
                self._context.registry = self._context.registry_hub
        if getattr(self._context, "registry", None) is None:
            raise IngressRoutingError(
                "ExecutionContext.registry is None; cannot resolve ingress backends"
            )

    def _resolve_ingress_config(self) -> IngressPipelineConfig:
        if self._context.scena_context is not None:
            cfg = getattr(self._context.scena_context, "ingress_config", None)
            if isinstance(cfg, IngressPipelineConfig):
                return cfg
            if isinstance(cfg, dict):
                return IngressPipelineConfig(**cfg)

            ingress_map = getattr(self._context.scena_context, "ingress_map", {})
            if "ingress" in ingress_map:
                entry = ingress_map["ingress"]
                if isinstance(entry, IngressPipelineConfig):
                    return entry
                if isinstance(entry, dict):
                    return IngressPipelineConfig(**entry)

        raise IngressRoutingError(
            "No ingress config found in scena context; cannot orchestrate ingress "
            "routing. Expected IngressPipelineConfig or dict in "
            "scena_context.ingress_config or scena_context.ingress_map['ingress']."
        )

    def _resolve_backend(self, backend_name: str) -> IngressBackend:
        try:
            # Hub facade preferred; fallback preserves duck-typed registry
            # surfaces that expose only the category registry.
            resolver = getattr(self._context.registry, "resolve_ingress_backend", None)
            if callable(resolver):
                backend = resolver(backend_name)
            else:
                backend = self._context.registry.ingress.get(backend_name)
        except IngressRegistryError as e:
            raise IngressBackendResolutionError(
                f"Cannot resolve ingress backend '{backend_name}' via registry hub: {e}"
            ) from e
        except (AttributeError, KeyError, TypeError) as e:
            raise IngressBackendResolutionError(
                f"Cannot resolve ingress backend '{backend_name}' via registry hub: {e}"
            ) from e

        if backend is None:
            raise IngressBackendResolutionError(
                f"Ingress backend '{backend_name}' not found in ingress registry"
            )

        if not isinstance(backend, IngressBackend):
            raise IngressBackendResolutionError(
                f"Ingress backend '{backend_name}' does not conform to IngressBackend protocol"
            )

        return backend

    # ------------------------------------------------------------------
    # Internal: signal construction
    # ------------------------------------------------------------------

    def _construct_signal(
        self,
        text: str,
        config: IngressPipelineConfig,
    ) -> IngressSignal:
        metadata: dict[str, Any] = {
            "pipeline_name": config.pipeline_name,
            "backend_name": config.backend_name,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        }

        if self._context.request_id is not None:
            metadata["request_id"] = self._context.request_id

        if getattr(self._context, "persona_id", None) is not None:
            metadata["persona_id"] = self._context.persona_id

        if getattr(self._context, "cluster_id", None) is not None:
            metadata["cluster_id"] = self._context.cluster_id

        channel = "chat"
        source = "user"
        ingress_map = (
            getattr(self._context.scena_context, "ingress_map", {})
            if self._context.scena_context is not None
            else {}
        )
        if "channel" in ingress_map:
            channel = ingress_map["channel"]
        if "source" in ingress_map:
            source = ingress_map["source"]

        metadata["channel"] = channel

        return IngressSignal(
            text=text,
            metadata=metadata,
            source=source,  # type: ignore[arg-type]
            timestamp=datetime.now(timezone.utc),
        )

    # ------------------------------------------------------------------
    # Internal: decision construction
    # ------------------------------------------------------------------

    def _build_decision(
        self,
        *,
        signal: IngressSignal,
        selected_route: IngressRoute,
        candidate_routes: list[IngressRoute],
        config: IngressPipelineConfig,
        is_allowed: bool,
        requires_escalation: bool,
    ) -> IngressDecision:
        scena_name = (
            getattr(self._context.scena_context, "scena_name", None)
            if self._context.scena_context is not None
            else None
        )
        policy_name = (
            config.policy.policy_name
            if config.policy is not None
            else config.pipeline_name
        )
        metadata: dict[str, Any] = {
            "pipeline_name": config.pipeline_name,
            "backend_name": config.backend_name,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        }
        if scena_name is not None:
            metadata["scena_name"] = scena_name

        return IngressDecision(
            signal=signal,
            selected_route=selected_route,
            candidate_routes=tuple(candidate_routes),
            policy_applied=policy_name,
            is_allowed=is_allowed,
            requires_escalation=requires_escalation,
            metadata=metadata,
        )

    # ------------------------------------------------------------------
    # Internal: context metadata update
    # ------------------------------------------------------------------

    def _update_context_metadata(
        self,
        decision: IngressDecision,
        config: IngressPipelineConfig,
        escalation_events: list[IngressEscalation] | None = None,
    ) -> None:
        if not isinstance(self._context.metadata, dict):
            return

        existing = self._context.metadata.get("ingress", {})
        policy_applications = existing.get("policy_applications", [])

        self._context.metadata["ingress"] = {
            "pipeline_name": config.pipeline_name,
            "backend_name": config.backend_name,
            "selected_route": decision.selected_route.to_dict(),
            "candidate_routes": [r.to_dict() for r in decision.candidate_routes],
            "policy_applied": decision.policy_applied,
            "is_allowed": decision.is_allowed,
            "requires_escalation": decision.requires_escalation,
            "escalations": [e.to_dict() for e in (escalation_events or [])],
            "policy_applications": policy_applications,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        }
