"""
SafetyEscalationRuntime Orchestration Layer — X.4.4.3

Applies scena safety policies to evaluated SafetyResult values, determines
gating behavior, and emits structured escalation events for governance/audit.
"""

from __future__ import annotations

import re
from datetime import datetime, timezone
from typing import Any

from chorais.safety.models import (
    SafetyEscalation,
    SafetyEscalationError,
    SafetyPipelineConfig,
    SafetyPipelineError,
    SafetyResult,
    SafetyViolation,
    SafetyViolationError,
)

_SEVERITY_RANK: dict[str, int] = {
    "low": 0,
    "medium": 1,
    "high": 2,
    "critical": 3,
}


class SafetyEscalationRuntime:
    """Apply scena safety policies, escalation, and gating to SafetyResult values."""

    def apply_policies(self, context: Any, result: SafetyResult) -> SafetyResult:
        """Apply severity/filter/escalation/gating policies and update context metadata."""
        config = self._resolve_config(context, result)
        scena_name = self._resolve_scena_name(context)

        self._validate_result(result, config=config, scena_name=scena_name)

        filtered_by_threshold = self._apply_severity_threshold(result.violations, config)
        filtered_violations, deny_matched, filter_metadata = self._apply_allow_deny_filters(
            signal_text=result.signal.text,
            signal_metadata=dict(result.signal.metadata),
            violations=filtered_by_threshold,
            filters=dict(config.filters),
            config=config,
            scena_name=scena_name,
        )

        base_unsafe = bool(filtered_violations) or deny_matched
        policy = config.escalation_policy
        should_gate_result = self.should_gate(
            SafetyResult(
                signal=result.signal,
                violations=filtered_violations,
                is_safe=not base_unsafe,
                escalation_required=False,
                backend_name=result.backend_name,
                pipeline_name=result.pipeline_name,
                metadata=dict(result.metadata),
            ),
            config,
        )

        escalation_events: list[SafetyEscalation] = []
        if policy == "log":
            # Log policy only escalates critical violations and never gates.
            for violation in filtered_violations:
                if violation.severity == "critical":
                    escalation_events.append(
                        self.generate_escalation(context, violation, config)
                    )
        elif policy == "block_and_escalate" and should_gate_result:
            for violation in filtered_violations:
                escalation_events.append(
                    self.generate_escalation(context, violation, config)
                )

        now = datetime.now(timezone.utc).isoformat()
        result_metadata = {
            **dict(result.metadata),
            "policy_application": {
                "timestamp": now,
                "pipeline_name": config.pipeline_name,
                "backend_name": config.backend_name,
                "severity_threshold": config.severity_threshold,
                "escalation_policy": config.escalation_policy,
                "filter_metadata": filter_metadata,
                "deny_matched": deny_matched,
                "base_unsafe": base_unsafe,
                "gated": should_gate_result,
            },
            "escalation_events": [e.to_dict() for e in escalation_events],
            "filtered_violations": [v.to_dict() for v in filtered_violations],
        }

        final_result = SafetyResult(
            signal=result.signal,
            violations=filtered_violations,
            is_safe=not base_unsafe,
            escalation_required=bool(escalation_events),
            backend_name=result.backend_name,
            pipeline_name=result.pipeline_name,
            metadata=result_metadata,
        )

        self._update_context_metadata(
            context=context,
            config=config,
            result=final_result,
            gated=should_gate_result,
            escalation_events=escalation_events,
            filtered_violations=filtered_violations,
            timestamp=now,
        )
        return final_result

    def should_gate(self, result: SafetyResult, config: SafetyPipelineConfig) -> bool:
        """Determine whether execution should be blocked from policy + result state."""
        if config.escalation_policy == "none":
            return False
        if config.escalation_policy == "log":
            return False
        if config.escalation_policy in {"block", "block_and_escalate"}:
            return not result.is_safe

        raise SafetyPipelineError(
            "Unsupported escalation policy for gating decision",
            backend_name=config.backend_name,
            pipeline_name=config.pipeline_name,
            context_metadata={"policy": config.escalation_policy},
        )

    def generate_escalation(
        self,
        context: Any,
        violation: SafetyViolation,
        config: SafetyPipelineConfig,
    ) -> SafetyEscalation:
        """Create one immutable escalation event with deterministic context snapshot."""
        if not isinstance(violation, SafetyViolation):
            raise SafetyViolationError(
                "Escalation requires a SafetyViolation instance",
                backend_name=config.backend_name,
                pipeline_name=config.pipeline_name,
            )

        scena_name = self._resolve_scena_name(context)
        snapshot = {
            "request_id": getattr(context, "request_id", None),
            "execution_timestamp": (
                context.timestamp.isoformat() if getattr(context, "timestamp", None) else None
            ),
            "persona_id": getattr(context, "persona_id", None),
            "cluster_id": getattr(context, "cluster_id", None),
            "assembly_id": getattr(context, "assembly_id", None),
            "pipeline_name": config.pipeline_name,
            "backend_name": config.backend_name,
            "scena_name": scena_name,
        }

        try:
            return SafetyEscalation(
                violation=violation,
                policy=config.escalation_policy,
                timestamp=datetime.now(timezone.utc),
                context_snapshot=snapshot,
            )
        except Exception as exc:  # pragma: no cover - defensive path
            raise SafetyEscalationError(
                "Failed to generate safety escalation event",
                backend_name=config.backend_name,
                pipeline_name=config.pipeline_name,
                scena_name=scena_name,
                context_metadata={"violation": violation.to_dict()},
            ) from exc

    def _resolve_config(self, context: Any, result: SafetyResult) -> SafetyPipelineConfig:
        """Resolve pipeline config from context with strict validation."""
        scena_context = getattr(context, "scena_context", None)
        if scena_context is not None:
            scena_cfg = getattr(scena_context, "safety_config", None)
            if isinstance(scena_cfg, SafetyPipelineConfig):
                return scena_cfg
            if isinstance(scena_cfg, dict):
                return SafetyPipelineConfig(**scena_cfg)

            if hasattr(scena_context, "ingress_map") and "safety" in scena_context.ingress_map:
                cfg = scena_context.ingress_map["safety"]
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
            backend_name=result.backend_name,
            pipeline_name=result.pipeline_name,
            scena_name=self._resolve_scena_name(context),
            context_metadata={"metadata_keys": sorted(getattr(context, "metadata", {}).keys())},
        )

    def _resolve_scena_name(self, context: Any) -> str | None:
        resources_ir = getattr(getattr(context, "scena_context", None), "resources_effective_ir", None)
        if resources_ir is not None and hasattr(resources_ir, "name"):
            return getattr(resources_ir, "name")
        execution_flags = getattr(context, "execution_flags", None)
        if isinstance(execution_flags, dict):
            scena_name = execution_flags.get("scena_name")
            if isinstance(scena_name, str) and scena_name:
                return scena_name
        return None

    def _validate_result(
        self,
        result: SafetyResult,
        *,
        config: SafetyPipelineConfig,
        scena_name: str | None,
    ) -> None:
        if not isinstance(result, SafetyResult):
            raise SafetyPipelineError(
                "apply_policies requires a SafetyResult",
                backend_name=config.backend_name,
                pipeline_name=config.pipeline_name,
                scena_name=scena_name,
            )
        for violation in result.violations:
            if not isinstance(violation, SafetyViolation):
                raise SafetyViolationError(
                    "SafetyResult contains malformed violation entry",
                    backend_name=config.backend_name,
                    pipeline_name=config.pipeline_name,
                    scena_name=scena_name,
                    context_metadata={"entry_type": type(violation).__name__},
                )

    def _apply_severity_threshold(
        self,
        violations: tuple[SafetyViolation, ...],
        config: SafetyPipelineConfig,
    ) -> tuple[SafetyViolation, ...]:
        threshold_rank = _SEVERITY_RANK[config.severity_threshold]
        kept = [
            violation
            for violation in violations
            if _SEVERITY_RANK[violation.severity] >= threshold_rank
        ]
        return tuple(sorted(kept))

    def _apply_allow_deny_filters(
        self,
        *,
        signal_text: str,
        signal_metadata: dict[str, Any],
        violations: tuple[SafetyViolation, ...],
        filters: dict[str, Any],
        config: SafetyPipelineConfig,
        scena_name: str | None,
    ) -> tuple[tuple[SafetyViolation, ...], bool, dict[str, Any]]:
        allow_patterns = tuple(filters.get("allow_patterns", ()) or ())
        deny_patterns = tuple(filters.get("deny_patterns", ()) or ())

        try:
            compiled_allow = [re.compile(pat, re.IGNORECASE) for pat in allow_patterns]
            compiled_deny = [re.compile(pat, re.IGNORECASE) for pat in deny_patterns]
        except re.error as exc:
            raise SafetyPipelineError(
                "Invalid regex in safety allow/deny filters",
                backend_name=config.backend_name,
                pipeline_name=config.pipeline_name,
                scena_name=scena_name,
                context_metadata={
                    "allow_patterns": list(allow_patterns),
                    "deny_patterns": list(deny_patterns),
                },
            ) from exc

        deny_matched = False
        kept: list[SafetyViolation] = []
        for violation in violations:
            target = self._build_filter_target(
                violation=violation,
                signal_text=signal_text,
                signal_metadata=signal_metadata,
            )

            if compiled_allow and any(p.search(target) for p in compiled_allow):
                # Explicit scena allow overrides backend violation.
                continue

            if compiled_deny and any(p.search(target) for p in compiled_deny):
                deny_matched = True
                continue

            kept.append(violation)

        return (
            tuple(sorted(kept)),
            deny_matched,
            {
                "allow_patterns": list(allow_patterns),
                "deny_patterns": list(deny_patterns),
                "prior_count": len(violations),
                "filtered_count": len(kept),
            },
        )

    def _build_filter_target(
        self,
        *,
        violation: SafetyViolation,
        signal_text: str,
        signal_metadata: dict[str, Any],
    ) -> str:
        signal_meta_tokens = " ".join(
            f"{k}:{signal_metadata[k]}" for k in sorted(signal_metadata.keys())
        )
        evidence_tokens = " ".join(
            f"{k}:{violation.evidence[k]}" for k in sorted(violation.evidence.keys())
        )
        return " ".join(
            [
                signal_text,
                signal_meta_tokens,
                violation.rule_id,
                violation.message,
                evidence_tokens,
            ]
        )

    def _update_context_metadata(
        self,
        *,
        context: Any,
        config: SafetyPipelineConfig,
        result: SafetyResult,
        gated: bool,
        escalation_events: list[SafetyEscalation],
        filtered_violations: tuple[SafetyViolation, ...],
        timestamp: str,
    ) -> None:
        metadata = getattr(context, "metadata", None)
        if not isinstance(metadata, dict):
            return

        safety_meta = metadata.setdefault("safety", {})
        if not isinstance(safety_meta, dict):
            safety_meta = {}
            metadata["safety"] = safety_meta

        safety_meta.setdefault("escalations", [])
        safety_meta.setdefault("gating_decisions", [])
        safety_meta.setdefault("policy_applications", [])

        safety_meta["escalations"].extend([e.to_dict() for e in escalation_events])
        safety_meta["gating_decisions"].append(
            {
                "timestamp": timestamp,
                "pipeline_name": config.pipeline_name,
                "backend_name": config.backend_name,
                "policy": config.escalation_policy,
                "gated": gated,
                "is_safe": result.is_safe,
                "escalation_required": result.escalation_required,
                "violation_count": len(filtered_violations),
            }
        )
        safety_meta["policy_applications"].append(
            {
                "timestamp": timestamp,
                "pipeline_name": config.pipeline_name,
                "backend_name": config.backend_name,
                "severity_threshold": config.severity_threshold,
                "escalation_policy": config.escalation_policy,
                "filtered_violations": [v.to_dict() for v in filtered_violations],
            }
        )
