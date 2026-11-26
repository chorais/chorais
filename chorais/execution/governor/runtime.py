"""
GovernorRuntime enforcement pipeline (X.4.7.2).

Top-level runtime entrypoint for deterministic token budget, concurrency,
and rate-limit governance checks before provider execution.
"""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any, Mapping

from chorais.governor.models import (
    ConcurrencyLimit,
    GovernorConcurrencyError,
    GovernorDecision,
    GovernorEscalation,
    GovernorEscalationError,
    GovernorRateLimitError,
    GovernorTokenError,
    RateLimit,
    TokenBudget,
    TokenUsage,
)


class GovernorRuntime:
    """Canonical top-level runtime entrypoint for governance checks."""

    __slots__ = ()

    def evaluate(self, context: Any, usage: TokenUsage) -> GovernorDecision:
        """Evaluate token, concurrency, and rate-limit checks deterministically."""
        if not isinstance(usage, TokenUsage):
            raise GovernorTokenError(
                "GovernorRuntime.evaluate requires TokenUsage",
                scena_name=self._resolve_scena_name(context),
                provider_name=self._resolve_provider_name(context, usage=None),
                context_metadata={"usage_type": type(usage).__name__},
            )

        config = self._resolve_governor_config(context)
        backend = self._resolve_backend_from_registry(context, config)

        token_budget = self._as_token_budget(config)
        concurrency_limit = self._as_concurrency_limit(config)
        rate_limit = self._as_rate_limit(config)

        token_decision = backend.evaluate_token_budget(usage, token_budget)
        self._ensure_decision(token_decision, phase="token_budget", context=context, usage=usage)

        current_concurrency = self._current_concurrency(context)
        concurrency_decision = backend.evaluate_concurrency(
            current_concurrency, concurrency_limit
        )
        self._ensure_decision(
            concurrency_decision,
            phase="concurrency",
            context=context,
            usage=usage,
        )

        current_count = self._current_rate_count(context)
        rate_decision = backend.evaluate_rate_limit(current_count, rate_limit)
        self._ensure_decision(rate_decision, phase="rate_limit", context=context, usage=usage)

        final = self._combine_decisions(
            usage=usage,
            token_decision=token_decision,
            concurrency_decision=concurrency_decision,
            rate_decision=rate_decision,
            current_concurrency=current_concurrency,
            current_rate_count=current_count,
        )
        self._update_context_snapshot(
            context,
            usage=usage,
            token_decision=token_decision,
            concurrency_decision=concurrency_decision,
            rate_decision=rate_decision,
            final_decision=final,
            current_concurrency=current_concurrency,
            current_rate_count=current_count,
        )
        return final

    def check_and_gate(self, context: Any, usage: TokenUsage) -> GovernorDecision:
        """Evaluate governance checks and attach explicit runtime gate metadata."""
        decision = self.evaluate(context, usage)
        gated = not decision.is_allowed

        governor_meta = self._governor_metadata(context)
        governor_meta.setdefault("runtime_gates", []).append(
            {
                "timestamp": decision.timestamp.isoformat(),
                "gated": gated,
                "is_allowed": decision.is_allowed,
                "reason": decision.reason,
            }
        )
        return decision

    def escalate(self, context: Any, decision: GovernorDecision) -> GovernorEscalation:
        """Create and attach a governor escalation event from a blocked decision."""
        if not isinstance(decision, GovernorDecision):
            raise GovernorEscalationError(
                "GovernorRuntime.escalate requires GovernorDecision",
                scena_name=self._resolve_scena_name(context),
                provider_name=self._resolve_provider_name(context, usage=None),
                context_metadata={"decision_type": type(decision).__name__},
            )

        details = dict(decision.metadata)
        violations = details.get("violations")
        violation_type = self._primary_violation_type(violations)

        escalation = GovernorEscalation(
            violation_type=violation_type,
            details={
                "reason": decision.reason,
                "is_allowed": decision.is_allowed,
                "violations": list(violations) if isinstance(violations, list) else [],
                "decision": decision.to_dict(),
            },
            timestamp=decision.timestamp,
            context_snapshot={
                "scena_name": self._resolve_scena_name(context),
                "provider_name": self._resolve_provider_name(context, usage=decision.token_usage),
                "metadata_keys": sorted(self._governor_metadata(context).keys()),
            },
        )

        governor_meta = self._governor_metadata(context)
        governor_meta.setdefault("escalations", []).append(escalation.to_dict())
        return escalation

    def is_allowed(self, context: Any, usage: TokenUsage) -> bool:
        """Convenience wrapper for governor allow/deny checks."""
        return self.check_and_gate(context, usage).is_allowed

    def _combine_decisions(
        self,
        *,
        usage: TokenUsage,
        token_decision: GovernorDecision,
        concurrency_decision: GovernorDecision,
        rate_decision: GovernorDecision,
        current_concurrency: int,
        current_rate_count: int,
    ) -> GovernorDecision:
        violations: list[str] = []
        reason_parts: list[str] = []

        for key, decision in (
            ("token_budget", token_decision),
            ("concurrency", concurrency_decision),
            ("rate_limit", rate_decision),
        ):
            if not decision.is_allowed:
                violations.append(key)
                reason_parts.append(f"{key}:{decision.reason}")

        is_allowed = len(violations) == 0
        reason = (
            "allowed: token_budget,concurrency,rate_limit"
            if is_allowed
            else "blocked: " + "; ".join(reason_parts)
        )

        return GovernorDecision(
            is_allowed=is_allowed,
            reason=reason,
            token_usage=usage,
            concurrency_count=current_concurrency,
            rate_limit_count=current_rate_count,
            metadata={
                "violations": violations,
                "token_decision": token_decision.to_dict(),
                "concurrency_decision": concurrency_decision.to_dict(),
                "rate_limit_decision": rate_decision.to_dict(),
            },
            timestamp=token_decision.timestamp,
        )

    def _resolve_governor_config(self, context: Any) -> Any:
        scena_context = getattr(context, "scena_context", None)
        governor_cfg = getattr(scena_context, "governor_config", None)
        if governor_cfg is None:
            raise GovernorEscalationError(
                "No governor_config found on execution context",
                scena_name=self._resolve_scena_name(context),
                provider_name=self._resolve_provider_name(context, usage=None),
            )

        if isinstance(governor_cfg, Mapping):
            return dict(governor_cfg)
        return governor_cfg

    def _resolve_backend_from_registry(self, context: Any, config: Any) -> Any:
        registry = getattr(context, "registry", None)
        if registry is None and getattr(context, "registry_hub", None) is not None:
            registry = context.registry_hub
            context.registry = registry

        if registry is None or not hasattr(registry, "governors"):
            raise GovernorEscalationError(
                "ExecutionContext.registry.governors is required for governor backend resolution",
                scena_name=self._resolve_scena_name(context),
                provider_name=self._resolve_provider_name(context, usage=None),
            )

        backend_name = self._config_value(config, "backend_name")
        if not isinstance(backend_name, str) or not backend_name:
            raise GovernorEscalationError(
                "governor_config.backend_name must be a non-empty string",
                scena_name=self._resolve_scena_name(context),
                provider_name=self._resolve_provider_name(context, usage=None),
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
                provider_name=self._resolve_provider_name(context, usage=None),
                context_metadata={"backend_name": backend_name},
            ) from exc

    def _as_token_budget(self, config: Any) -> TokenBudget:
        raw = self._config_value(config, "token_budget")
        if isinstance(raw, TokenBudget):
            return raw
        if isinstance(raw, Mapping):
            return TokenBudget(**dict(raw))
        raise GovernorTokenError("governor_config.token_budget must be TokenBudget")

    def _as_concurrency_limit(self, config: Any) -> ConcurrencyLimit:
        raw = self._config_value(config, "concurrency_limit")
        if isinstance(raw, ConcurrencyLimit):
            return raw
        if isinstance(raw, Mapping):
            return ConcurrencyLimit(**dict(raw))
        raise GovernorConcurrencyError(
            "governor_config.concurrency_limit must be ConcurrencyLimit"
        )

    def _as_rate_limit(self, config: Any) -> RateLimit:
        raw = self._config_value(config, "rate_limit")
        if isinstance(raw, RateLimit):
            return raw
        if isinstance(raw, Mapping):
            return RateLimit(**dict(raw))
        raise GovernorRateLimitError("governor_config.rate_limit must be RateLimit")

    def _config_value(self, config: Any, name: str) -> Any:
        if isinstance(config, Mapping):
            return config.get(name)
        return getattr(config, name, None)

    def _current_concurrency(self, context: Any) -> int:
        tracker = getattr(context, "concurrency_tracker", None)
        if tracker is not None:
            if hasattr(tracker, "current") and callable(tracker.current):
                value = tracker.current()
            elif hasattr(tracker, "get") and callable(tracker.get):
                value = tracker.get()
            else:
                value = getattr(tracker, "current", None)
            if isinstance(value, int) and value >= 0:
                return value

        runtime_state = getattr(context, "runtime_state", None)
        if isinstance(runtime_state, Mapping):
            value = runtime_state.get("current_concurrency")
            if isinstance(value, int) and value >= 0:
                return value

        metadata = getattr(context, "metadata", None)
        if isinstance(metadata, dict):
            governor_meta = metadata.get("governor", {})
            if isinstance(governor_meta, dict):
                value = governor_meta.get("current_concurrency")
                if isinstance(value, int) and value >= 0:
                    return value

        return 0

    def _current_rate_count(self, context: Any) -> int:
        tracker = getattr(context, "rate_limit_tracker", None)
        if tracker is not None:
            if hasattr(tracker, "current") and callable(tracker.current):
                value = tracker.current()
            elif hasattr(tracker, "get") and callable(tracker.get):
                value = tracker.get()
            else:
                value = getattr(tracker, "current", None)
            if isinstance(value, int) and value >= 0:
                return value

        runtime_state = getattr(context, "runtime_state", None)
        if isinstance(runtime_state, Mapping):
            value = runtime_state.get("current_rate_count")
            if isinstance(value, int) and value >= 0:
                return value

        metadata = getattr(context, "metadata", None)
        if isinstance(metadata, dict):
            governor_meta = metadata.get("governor", {})
            if isinstance(governor_meta, dict):
                value = governor_meta.get("current_rate_count")
                if isinstance(value, int) and value >= 0:
                    return value

        return 0

    def _ensure_decision(
        self,
        decision: Any,
        *,
        phase: str,
        context: Any,
        usage: TokenUsage,
    ) -> None:
        if isinstance(decision, GovernorDecision):
            return
        if phase == "token_budget":
            raise GovernorTokenError(
                "Governor backend must return GovernorDecision for token budget",
                scena_name=self._resolve_scena_name(context),
                provider_name=usage.provider_name,
            )
        if phase == "concurrency":
            raise GovernorConcurrencyError(
                "Governor backend must return GovernorDecision for concurrency",
                scena_name=self._resolve_scena_name(context),
                provider_name=usage.provider_name,
            )
        raise GovernorRateLimitError(
            "Governor backend must return GovernorDecision for rate limit",
            scena_name=self._resolve_scena_name(context),
            provider_name=usage.provider_name,
        )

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

    def _update_context_snapshot(
        self,
        context: Any,
        *,
        usage: TokenUsage,
        token_decision: GovernorDecision,
        concurrency_decision: GovernorDecision,
        rate_decision: GovernorDecision,
        final_decision: GovernorDecision,
        current_concurrency: int,
        current_rate_count: int,
    ) -> None:
        governor_meta = self._governor_metadata(context)

        governor_meta["token_usage"] = usage.to_dict()
        governor_meta["concurrency"] = {
            "current": current_concurrency,
            "decision": concurrency_decision.to_dict(),
        }
        governor_meta["rate_limit"] = {
            "current": current_rate_count,
            "decision": rate_decision.to_dict(),
        }
        governor_meta["decision"] = final_decision.to_dict()
        governor_meta["is_allowed"] = final_decision.is_allowed
        governor_meta.setdefault("escalations", [])
        governor_meta["timestamp"] = final_decision.timestamp.isoformat()

        # Keep stage decisions explicit for governance replay.
        governor_meta["token_decision"] = token_decision.to_dict()
        governor_meta["concurrency_decision"] = concurrency_decision.to_dict()
        governor_meta["rate_limit_decision"] = rate_decision.to_dict()

    def _primary_violation_type(self, violations: Any) -> str:
        if isinstance(violations, list) and violations:
            first = violations[0]
            if first in {"token_budget", "concurrency", "rate_limit"}:
                return first
        return "token_budget"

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

    def _resolve_provider_name(self, context: Any, usage: TokenUsage | None) -> str | None:
        if usage is not None:
            return usage.provider_name
        provider_info = getattr(context, "provider_info", None)
        if isinstance(provider_info, Mapping):
            provider_name = provider_info.get("provider")
            if isinstance(provider_name, str) and provider_name:
                return provider_name
        return None


__all__ = ["GovernorRuntime"]
