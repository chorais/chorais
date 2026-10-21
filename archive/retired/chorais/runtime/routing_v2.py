from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Literal, Mapping

from .admissibility import RECOVERY_ACTION_DETERMINISTIC_FALLBACK_ROUTE
from .persona_gate_v2 import PersonaGateDecisionV2


@dataclass(frozen=True, slots=True)
class RoutingErrorV2(Exception):
    code: str
    message: str
    metadata: Mapping[str, Any]

    def __str__(self) -> str:
        return f"{self.code}: {self.message}"


@dataclass(frozen=True, slots=True)
class RouteEntryV2:
    invocation_id: str
    outcome: Literal["PRIMARY_ROUTE", "DEGRADED_ROUTE"]
    capability_id: str
    provider_id: str
    route_key: str
    ranking: tuple[int, str, str]


@dataclass(frozen=True, slots=True)
class RoutePlanV2:
    entries: tuple[RouteEntryV2, ...]
    signature: str

    def for_invocation(self, invocation_id: str) -> RouteEntryV2:
        for entry in self.entries:
            if entry.invocation_id == invocation_id:
                return entry
        raise KeyError(invocation_id)


class RoutingV2:
    """Deterministic capability/provider routing with immutable route-plan freeze."""

    def resolve(
        self,
        *,
        effective_ir: Mapping[str, Any],
        persona_decision: PersonaGateDecisionV2,
        route_candidates: Mapping[str, Any] | None,
    ) -> RoutePlanV2:
        invocations = effective_ir.get("invocations")
        if not isinstance(invocations, list) or not invocations:
            raise RoutingErrorV2(
                code="E-ROUTE-MISSING-INVOCATIONS",
                message="effective_ir.invocations must be a non-empty list",
                metadata={"field": "invocations", "transition_id": "", "route_id": "", "recovery_action": ""},
            )

        candidates_by_id = route_candidates if isinstance(route_candidates, Mapping) else {}
        entries: list[RouteEntryV2] = []

        for invocation in sorted(invocations, key=lambda item: str(item.get("id") or "")):
            invocation_id = str(invocation.get("id") or "").strip()
            if not invocation_id:
                raise RoutingErrorV2(
                    code="E-ROUTE-INVOCATION-ID",
                    message="invocation id is required",
                    metadata={
                        "invocation": invocation,
                        "transition_id": "",
                        "route_id": "",
                        "recovery_action": "",
                    },
                )

            resolved = self._resolve_invocation_route(
                invocation=invocation,
                invocation_id=invocation_id,
                persona_decision=persona_decision,
                candidates_by_id=candidates_by_id,
            )
            entries.append(resolved)

        signature = "|".join(
            f"{entry.invocation_id}:{entry.capability_id}:{entry.provider_id}" for entry in entries
        )
        return RoutePlanV2(entries=tuple(entries), signature=signature)

    def _resolve_invocation_route(
        self,
        *,
        invocation: Mapping[str, Any],
        invocation_id: str,
        persona_decision: PersonaGateDecisionV2,
        candidates_by_id: Mapping[str, Any],
    ) -> RouteEntryV2:
        explicit_capabilities = invocation.get("candidate_capabilities")
        explicit_providers = invocation.get("candidate_providers")
        degraded_capabilities = invocation.get("degraded_capabilities")
        degraded_providers = invocation.get("degraded_providers")
        if not isinstance(explicit_capabilities, list):
            explicit_capabilities = []
        if not isinstance(explicit_providers, list):
            explicit_providers = []
        if not isinstance(degraded_capabilities, list):
            degraded_capabilities = []
        if not isinstance(degraded_providers, list):
            degraded_providers = []

        override = candidates_by_id.get(invocation_id)
        if isinstance(override, Mapping):
            explicit_capabilities = list(override.get("candidate_capabilities") or explicit_capabilities)
            explicit_providers = list(override.get("candidate_providers") or explicit_providers)
            degraded_capabilities = list(override.get("degraded_capabilities") or degraded_capabilities)
            degraded_providers = list(override.get("degraded_providers") or degraded_providers)

        primary = self._select_route(
            capabilities=explicit_capabilities,
            providers=explicit_providers,
            persona_decision=persona_decision,
        )
        if primary is not None:
            capability, provider = primary
            route_key = f"{capability}:{provider}"
            return RouteEntryV2(
                invocation_id=invocation_id,
                outcome="PRIMARY_ROUTE",
                capability_id=capability,
                provider_id=provider,
                route_key=route_key,
                ranking=(0, capability, provider),
            )

        allow_degraded_route = bool(invocation.get("allow_degraded_route", False))
        if isinstance(override, Mapping):
            allow_degraded_route = bool(override.get("allow_degraded_route", allow_degraded_route))
        if allow_degraded_route and persona_decision.allow_degraded_routes:
            degraded = self._select_route(
                capabilities=degraded_capabilities,
                providers=degraded_providers,
                persona_decision=persona_decision,
            )
            if degraded is not None:
                capability, provider = degraded
                route_key = f"{capability}:{provider}"
                return RouteEntryV2(
                    invocation_id=invocation_id,
                    outcome="DEGRADED_ROUTE",
                    capability_id=capability,
                    provider_id=provider,
                    route_key=route_key,
                    ranking=(1, capability, provider),
                )

        raise RoutingErrorV2(
            code="E-ROUTE-NO-ROUTE",
            message="no persona-allowed capability/provider route",
            metadata={
                "invocation_id": invocation_id,
                "transition_id": invocation_id,
                "route_id": "",
                "route_outcome": "NO_ROUTE",
                "recovery_action": RECOVERY_ACTION_DETERMINISTIC_FALLBACK_ROUTE,
            },
        )

    def _select_route(
        self,
        *,
        capabilities: list[Any],
        providers: list[Any],
        persona_decision: PersonaGateDecisionV2,
    ) -> tuple[str, str] | None:
        allowed_capabilities = sorted(
            {
                str(item).strip()
                for item in capabilities
                if str(item).strip() in set(persona_decision.allowed_capabilities)
            }
        )
        allowed_providers = sorted(
            {
                str(item).strip()
                for item in providers
                if str(item).strip() in set(persona_decision.allowed_providers)
            }
        )
        if not allowed_capabilities or not allowed_providers:
            return None
        return allowed_capabilities[0], allowed_providers[0]
