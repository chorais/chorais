"""
IngressPolicyRuntime — X.4.5.3

Dedicated policy enforcement and escalation layer for ingress routing.

Responsible for:
- Applying scena ingress policy (allow/deny constraints)
- Filtering candidate routes against allowed personas/clusters/providers
- Matching deny patterns against signal text and metadata
- Determining gating decisions for all escalation policies
- Generating deterministic, immutable IngressEscalation events
- Attaching governance metadata to ExecutionContext

This layer is stateless and pure — it does not call backends, resolve
registries, or write to persistent storage.  IngressRoutingRuntime delegates
all policy logic to this class after backend routing completes.

Policy table (mirrors SafetyEscalationRuntime, X.4.4.3):

    | Policy               | Gate?                | Escalate?                       |
    |----------------------|----------------------|---------------------------------|
    | "none"               | Never                | Never                           |
    | "log"                | Never                | Only on deny-pattern match      |
    | "block"              | Any disallowed route | Never                           |
    | "block_and_escalate" | Any disallowed route | Always on any disallowed route  |
"""

from __future__ import annotations

import re
from datetime import datetime, timezone
from typing import Any

from chorais.ingress.models import (
    IngressEscalation,
    IngressEscalationError,
    IngressPolicy,
    IngressPolicyError,
    IngressRoute,
    IngressRouteError,
    IngressSignal,
)


class IngressPolicyRuntime:
    """
    Stateless ingress policy enforcement and escalation layer.

    All public methods are pure — they do not mutate their inputs, call
    backends, or resolve registry backends.

    Intended to be composed inside IngressRoutingRuntime and called after
    backend route production.

    Typical usage (from IngressRoutingRuntime)::

        policy_runtime = IngressPolicyRuntime()

        filtered_routes, is_allowed, used_fallback = policy_runtime.apply_policies(
            context, signal, routes, policy
        )
        gated = policy_runtime.should_gate(context, filtered_routes, policy)
        if gated:
            escalation = policy_runtime.generate_escalation(
                context, filtered_routes[0], policy
            )
    """

    def apply_policies(
        self,
        context: Any,
        signal: IngressSignal,
        routes: list[IngressRoute],
        policy: IngressPolicy,
    ) -> tuple[list[IngressRoute], bool, bool]:
        """
        Apply scena ingress policy to backend-produced routes.

        Steps:
        1. Check deny patterns against signal text and metadata.
        2. If deny match: mark is_allowed=False, set routes=[fallback] or [].
        3. If allowed: filter by allowed_personas/clusters/providers.
        4. If no routes remain: use fallback_route or return ([], False, False).
        5. Update context.metadata["ingress"] with policy application record.

        Parameters
        ----------
        context:
            ExecutionContext for metadata attachment.
        signal:
            The IngressSignal whose text is checked against deny patterns.
        routes:
            Candidate routes from the backend (must not be mutated).
        policy:
            Scena IngressPolicy to enforce.

        Returns
        -------
        (filtered_routes, is_allowed, used_fallback)
            filtered_routes: routes remaining after policy enforcement
            is_allowed: False when a deny pattern matched
            used_fallback: True when fallback_route substituted an empty set
        """
        if not isinstance(policy, IngressPolicy):
            raise IngressPolicyError(
                "IngressPolicyRuntime.apply_policies requires an IngressPolicy"
            )

        deny_matched = self._text_matches_deny_patterns(signal.text, policy)
        deny_matched_meta = self._metadata_matches_deny_patterns(
            dict(signal.metadata), policy
        )
        any_deny = deny_matched or deny_matched_meta

        is_allowed = not any_deny
        used_fallback = False
        filtered: list[IngressRoute] = []

        if is_allowed:
            filtered = self._apply_allowed_constraints(list(routes), policy)
            if not filtered:
                if policy.fallback_route is not None:
                    filtered = [policy.fallback_route]
                    used_fallback = True
                # else: caller decides whether to raise or mark as blocked
        else:
            if policy.fallback_route is not None:
                filtered = [policy.fallback_route]
            # else empty — caller must handle

        self._record_policy_application(
            context=context,
            policy=policy,
            deny_matched=any_deny,
            is_allowed=is_allowed,
            used_fallback=used_fallback,
            candidate_count=len(filtered),
        )

        return filtered, is_allowed, used_fallback

    def should_gate(
        self,
        context: Any,
        routes: list[IngressRoute],
        policy: IngressPolicy,
    ) -> bool:
        """
        Determine whether ingress should be blocked based on policy.

        Gating table:
        - "none"              → never gate
        - "log"               → never gate
        - "block"             → gate when routes is empty (or is_allowed=False)
        - "block_and_escalate"→ gate as above

        Parameters
        ----------
        context:
            ExecutionContext (used only for metadata reads, not mutated here).
        routes:
            Post-policy-enforcement candidate routes.
        policy:
            The IngressPolicy governing the decision.

        Returns
        -------
        bool
            True if ingress should be blocked (is_allowed=False + gate policy).
        """
        if policy.escalation_policy in ("none", "log"):
            return False
        # "block" and "block_and_escalate"
        return len(routes) == 0

    def generate_escalation(
        self,
        context: Any,
        route: IngressRoute,
        policy: IngressPolicy,
    ) -> IngressEscalation:
        """
        Create a deterministic, immutable IngressEscalation event.

        Parameters
        ----------
        context:
            ExecutionContext; used for context snapshot capture.
        route:
            The triggering IngressRoute (or fallback route).
        policy:
            The IngressPolicy in effect when escalation was triggered.

        Returns
        -------
        IngressEscalation
            Immutable escalation event suitable for governance replay.

        Raises
        ------
        IngressRouteError
            If the provided route is not an IngressRoute.
        IngressEscalationError
            If escalation event construction fails.
        """
        if not isinstance(route, IngressRoute):
            raise IngressRouteError(
                "IngressPolicyRuntime.generate_escalation requires an IngressRoute"
            )

        scena_name = self._resolve_scena_name(context)
        snapshot: dict[str, Any] = {
            "request_id": getattr(context, "request_id", None),
            "execution_timestamp": (
                context.timestamp.isoformat()
                if getattr(context, "timestamp", None) is not None
                else None
            ),
            "persona_id": getattr(context, "persona_id", None),
            "cluster_id": getattr(context, "cluster_id", None),
            "assembly_id": getattr(context, "assembly_id", None),
            "policy_name": policy.policy_name,
            "escalation_policy": policy.escalation_policy,
            "scena_name": scena_name,
        }

        try:
            return IngressEscalation(
                route=route,
                policy=policy.escalation_policy,
                timestamp=datetime.now(timezone.utc),
                context_snapshot=snapshot,
            )
        except Exception as exc:
            raise IngressEscalationError(
                "Failed to generate ingress escalation event",
                scena_name=scena_name,
                context_metadata={"route": route.to_dict(), "policy": policy.policy_name},
            ) from exc

    # ------------------------------------------------------------------
    # Internal: deny pattern matching
    # ------------------------------------------------------------------

    @staticmethod
    def _text_matches_deny_patterns(text: str, policy: IngressPolicy) -> bool:
        """Return True if text matches any deny pattern regex."""
        for pattern in policy.deny_patterns.values():
            if isinstance(pattern, str):
                try:
                    if re.search(pattern, text, re.IGNORECASE):
                        return True
                except re.error:
                    pass
            elif isinstance(pattern, list):
                for sub in pattern:
                    if isinstance(sub, str):
                        try:
                            if re.search(sub, text, re.IGNORECASE):
                                return True
                        except re.error:
                            pass
        return False

    @staticmethod
    def _metadata_matches_deny_patterns(
        metadata: dict[str, Any],
        policy: IngressPolicy,
    ) -> bool:
        """Return True if any string metadata value matches a deny pattern."""
        for pattern in policy.deny_patterns.values():
            patterns = [pattern] if isinstance(pattern, str) else (pattern or [])
            for pat in patterns:
                if not isinstance(pat, str):
                    continue
                try:
                    for v in metadata.values():
                        if isinstance(v, str) and re.search(pat, v, re.IGNORECASE):
                            return True
                except re.error:
                    pass
        return False

    # ------------------------------------------------------------------
    # Internal: allow constraints
    # ------------------------------------------------------------------

    @staticmethod
    def _apply_allowed_constraints(
        routes: list[IngressRoute],
        policy: IngressPolicy,
    ) -> list[IngressRoute]:
        """
        Filter routes to those satisfying all non-None allow constraints.

        A route passes if:
        - allowed_personas is None  OR  route.target_persona is in it
        - allowed_clusters is None  OR  route.target_cluster is in it
        - allowed_providers is None OR  route.target_provider is in it
        """
        filtered: list[IngressRoute] = []
        for route in routes:
            if (
                policy.allowed_personas is not None
                and route.target_persona not in policy.allowed_personas
            ):
                continue
            if (
                policy.allowed_clusters is not None
                and route.target_cluster not in policy.allowed_clusters
            ):
                continue
            if (
                policy.allowed_providers is not None
                and route.target_provider not in policy.allowed_providers
            ):
                continue
            filtered.append(route)
        return filtered

    # ------------------------------------------------------------------
    # Internal: context helpers
    # ------------------------------------------------------------------

    @staticmethod
    def _resolve_scena_name(context: Any) -> str | None:
        scena_ctx = getattr(context, "scena_context", None)
        if scena_ctx is not None:
            return getattr(scena_ctx, "scena_name", None)
        return None

    @staticmethod
    def _record_policy_application(
        *,
        context: Any,
        policy: IngressPolicy,
        deny_matched: bool,
        is_allowed: bool,
        used_fallback: bool,
        candidate_count: int,
    ) -> None:
        """Write a policy-application record into context.metadata['ingress']."""
        if not isinstance(getattr(context, "metadata", None), dict):
            return
        ingress = context.metadata.setdefault("ingress", {})
        apps = ingress.setdefault("policy_applications", [])
        apps.append(
            {
                "policy_name": policy.policy_name,
                "escalation_policy": policy.escalation_policy,
                "deny_matched": deny_matched,
                "is_allowed": is_allowed,
                "used_fallback": used_fallback,
                "candidate_count_after": candidate_count,
                "timestamp": datetime.now(timezone.utc).isoformat(),
            }
        )
