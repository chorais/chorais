"""
SafetyPipelineRuntime Orchestration Layer — X.4.4.2

The high-level orchestrator for all safety operations during Chorus execution.
Coordinates backend evaluation, scena safety policies, violation filtering,
escalation logic, and gating.

This layer operates on ExecutionContext directly, managing:
- Scena-level safety configuration and policy enforcement
- Deterministic backend resolution via the RuntimeRegistryHub
- SafetySignal construction with runtime metadata
- Violation filtering by severity threshold and allow/deny patterns
- Escalation policy application and gating decisions
- Metadata attachment for audit and governance

All backend-level operations are delegated to SafetyBackend implementations,
which must conform to the SafetyBackend protocol (X.4.4.1).

This layer ensures:
- All safety checks are scena-aware and registry-driven
- Backend resolution is always through the registry hub
- Violation ordering is deterministic (severity then rule_id)
- Execution context is updated with safety metadata
- Escalation events are immutable and fully traceable
"""

from __future__ import annotations

import re
from datetime import datetime, timezone
from typing import TYPE_CHECKING, Any, Mapping

from chorais.execution.registry_errors import SafetyRegistryError
from chorais.execution.safety.escalation_runtime import SafetyEscalationRuntime
from chorais.safety.backend.interface import SafetyBackend
from chorais.safety.models import (
    SafetyEscalation,
    SafetyPipelineConfig,
    SafetyResult,
    SafetySignal,
    SafetyViolation,
)

if TYPE_CHECKING:
    from chorais.runtime.context import ExecutionContext


# ── Scena-level safety operation errors ────────────────────────────────────


class SafetyOrchestrationError(SafetyRegistryError):
    """
    Raised when SafetyPipelineRuntime orchestration fails at the scena level.

    Examples:
    * No safety config configured in scena context
    * Gating policy denies execution based on violations
    * Signal construction fails due to invalid inputs
    """


class SafetyBackendResolutionError(SafetyRegistryError):
    """
    Raised when SafetyPipelineRuntime cannot resolve backend through the
    registry hub.
    """


# ── Orchestrator ──────────────────────────────────────────────────────────────


class SafetyPipelineRuntime:
    """
    High-level safety runtime orchestrator bound to an ExecutionContext.

    Coordinates all safety operations during Chorus execution, managing:
    - Scena-level configuration and policy
    - Backend resolution via RuntimeRegistryHub
    - SafetySignal construction with metadata
    - Violation filtering and gating
    - Escalation event generation
    - Metadata attachment for audit

    This class operates directly on ExecutionContext and delegates
    backend-level evaluation to SafetyBackend implementations conforming
    to X.4.4.1.

    Typical usage:

    .. code-block:: python

        runtime = SafetyPipelineRuntime(context)

        # Evaluate safety of a value
        result = runtime.evaluate(
            text="user input or generated output"
        )

        # Evaluate and gate (block if unsafe)
        result = runtime.check_and_gate(
            text="value to check"
        )

        # Create escalation event from violation
        escalation = runtime.escalate(
            violation=result.violations[0]
        )

    Parameters
    ----------
    context:
        The ExecutionContext this runtime is bound to.  Must not be None
        and must be fully initialized with scena_context and registry.

    Raises
    ------
    SafetyOrchestrationError
        If context is None or missing required sub-contexts.
    """

    __slots__ = ("_context", "_escalation_runtime")

    def __init__(self, context: ExecutionContext) -> None:
        if context is None:
            raise SafetyOrchestrationError("ExecutionContext cannot be None")
        self._context = context
        self._escalation_runtime = SafetyEscalationRuntime()
        self._validate_context_requirements()

    # ------------------------------------------------------------------
    # Public API: Evaluation
    # ------------------------------------------------------------------

    def evaluate(self, text: str) -> SafetyResult:
        """
        Orchestrate safety evaluation of text without gating.

        Pipeline:
        1. Resolve safety config from scena context
        2. Resolve backend via RuntimeRegistryHub
        3. Construct SafetySignal with runtime metadata
        4. Delegate to backend.evaluate()
        5. Apply scena-level violation filtering
        6. Update ExecutionContext with metadata
        7. Return SafetyResult (no gating applied)

        Parameters
        ----------
        text:
            The text to evaluate for safety issues.

        Returns
        -------
        SafetyResult
            Complete evaluation output with violations (if any) but
            is_safe unchanged from backend result.

        Raises
        ------
        SafetyOrchestrationError
            If no safety config configured.
        SafetyBackendResolutionError
            If backend not found in registry.
        SafetySignalError
            If signal construction fails.
        """
        config = self._resolve_safety_config()
        backend = self._resolve_backend(config.backend_name)

        # Construct signal with runtime metadata
        signal = self._construct_signal(text, config)

        # Delegate to backend
        result = backend.evaluate(signal)

        # Apply scena-level filtering
        result = self._apply_scena_violation_filters(result, config)

        # Update metadata
        self._update_evaluation_metadata(result, config)

        return result

    def check_and_gate(self, text: str) -> SafetyResult:
        """
        Orchestrate safety evaluation with gating and escalation policy.

        Pipeline:
        1. Evaluate using evaluate()
        2. Apply severity threshold filtering
        3. Apply gating policy (none/log/block/block_and_escalate)
        4. Create escalation events if required
        5. Return SafetyResult with gating applied

        Parameters
        ----------
        text:
            The text to evaluate and gate.

        Returns
        -------
        SafetyResult
            Evaluation with gating applied:
            * is_safe: False if any violations remain after threshold filter
            * escalation_required: True if policy triggers escalation

        Raises
        ------
        SafetyOrchestrationError
            If no safety config configured or policy application fails.
        SafetyBackendResolutionError
            If backend not found in registry.
        SafetySignalError
            If signal construction fails.
        """
        result = self.evaluate(text)
        return self._escalation_runtime.apply_policies(self._context, result)

    def escalate(
        self,
        violation: SafetyViolation,
        policy: str | None = None,
    ) -> SafetyEscalation:
        """
        Create an escalation event from a violation.

        Parameters
        ----------
        violation:
            The SafetyViolation to escalate.
        policy:
            Optional escalation policy name. If not provided, uses
            "safety_escalation" by default.

        Returns
        -------
        SafetyEscalation
            Immutable escalation event with context snapshot.

        Raises
        ------
        SafetyEscalationError
            If escalation creation fails.
        """
        escalation_policy = policy or "safety_escalation"

        # Capture context snapshot for audit
        context_snapshot = {
            "request_id": self._context.request_id,
            "timestamp": self._context.timestamp.isoformat(),
            "persona_id": self._context.persona_id,
            "cluster_id": self._context.cluster_id,
            "assembly_id": self._context.assembly_id,
        }

        return SafetyEscalation(
            violation=violation,
            policy=escalation_policy,
            timestamp=datetime.now(timezone.utc),
            context_snapshot=context_snapshot,
        )

    # ------------------------------------------------------------------
    # Internal helpers: Context validation and resolution
    # ------------------------------------------------------------------

    def _validate_context_requirements(self) -> None:
        """Ensure context has all required sub-contexts for safety operations."""
        if getattr(self._context, "registry", None) is None:
            # Compatibility bridge for contexts still using registry_hub.
            if getattr(self._context, "registry_hub", None) is not None:
                self._context.registry = self._context.registry_hub

        if getattr(self._context, "registry", None) is None:
            raise SafetyOrchestrationError(
                "ExecutionContext.registry is None; cannot resolve safety backends"
            )

    def _resolve_safety_config(self) -> SafetyPipelineConfig:
        """
        Resolve SafetyPipelineConfig from scena context.

        For now, returns a default configuration. In production, this would
        be derived from scena resource definitions or ingress_map.

        Returns
        -------
        SafetyPipelineConfig
            Immutable scena-level safety configuration.

        Raises
        ------
        SafetyOrchestrationError
            If no config can be resolved.
        """
        # Try to get from scena context (if it has a safety config)
        if self._context.scena_context is not None:
            scena_cfg = getattr(self._context.scena_context, "safety_config", None)
            if isinstance(scena_cfg, SafetyPipelineConfig):
                return scena_cfg
            if isinstance(scena_cfg, dict):
                return SafetyPipelineConfig(**scena_cfg)

            if (
                hasattr(self._context.scena_context, "ingress_map")
                and "safety" in self._context.scena_context.ingress_map
            ):
                config_dict = self._context.scena_context.ingress_map["safety"]
                if isinstance(config_dict, SafetyPipelineConfig):
                    return config_dict
                if isinstance(config_dict, dict):
                    return SafetyPipelineConfig(**config_dict)

        # Try to get from safety_context (backward compat)
        if isinstance(self._context.safety_context, dict):
            if "config" in self._context.safety_context:
                cfg = self._context.safety_context["config"]
                if isinstance(cfg, SafetyPipelineConfig):
                    return cfg
                if isinstance(cfg, dict):
                    return SafetyPipelineConfig(**cfg)

        # Default fallback: minimal config with no backend
        raise SafetyOrchestrationError(
            "No safety config found in scena context or safety_context; "
            "cannot orchestrate safety evaluation. "
            "Expected SafetyPipelineConfig or dict in scena_context.ingress_map['safety'] "
            "or context.safety_context['config']."
        )

    def _resolve_backend(self, backend_name: str) -> SafetyBackend:
        """
        Resolve SafetyBackend through RuntimeRegistryHub.

        Uses context.registry.safety.get(backend_name) exclusively
        to comply with unified registry interface requirements.

        Parameters
        ----------
        backend_name:
            Name of the backend to resolve.

        Returns
        -------
        SafetyBackend
            The resolved backend conforming to SafetyBackend protocol.

        Raises
        ------
        SafetyBackendResolutionError
            If backend not found or does not conform to SafetyBackend.
        """
        try:
            backend = self._context.registry.safety.get(backend_name)
        except SafetyRegistryError as e:
            raise SafetyBackendResolutionError(
                f"Cannot resolve backend '{backend_name}' via registry hub: {e}"
            ) from e
        except (AttributeError, KeyError, TypeError) as e:
            raise SafetyBackendResolutionError(
                f"Cannot resolve backend '{backend_name}' via registry hub: {e}"
            ) from e

        if backend is None:
            raise SafetyBackendResolutionError(
                f"Backend '{backend_name}' not found in safety registry"
            )

        if not isinstance(backend, SafetyBackend):
            raise SafetyBackendResolutionError(
                f"Backend '{backend_name}' does not conform to SafetyBackend protocol"
            )

        return backend

    # ------------------------------------------------------------------
    # Internal helpers: Signal construction
    # ------------------------------------------------------------------

    def _construct_signal(self, text: str, config: SafetyPipelineConfig) -> SafetySignal:
        """
        Construct a SafetySignal with runtime metadata.

        Attaches:
        - provider name (from provider_context if available)
        - persona id
        - cluster id
        - execution step (trace_id if available)
        - timestamp

        Parameters
        ----------
        text:
            The text to wrap in a signal.
        config:
            Safety configuration for context.

        Returns
        -------
        SafetySignal
            Immutable signal ready for backend evaluation.

        Raises
        ------
        SafetySignalError
            If signal construction fails due to invalid text.
        """
        metadata: dict[str, Any] = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "request_id": self._context.request_id,
            "pipeline_name": config.pipeline_name,
            "backend_name": config.backend_name,
        }

        # Attach persona if available
        if self._context.persona_id is not None:
            metadata["persona_id"] = self._context.persona_id

        # Attach cluster if available
        if self._context.cluster_id is not None:
            metadata["cluster_id"] = self._context.cluster_id

        # Attach provider if available
        if (
            self._context.provider_context is not None
            and self._context.provider_context.active_provider is not None
        ):
            metadata["provider"] = self._context.provider_context.active_provider

        # Attach execution step if available
        if self._context.trace_id is not None:
            metadata["trace_id"] = self._context.trace_id

        return SafetySignal(text=text, metadata=metadata, source="provider_output")

    # ------------------------------------------------------------------
    # Internal helpers: Violation filtering
    # ------------------------------------------------------------------

    def _apply_scena_violation_filters(
        self, result: SafetyResult, config: SafetyPipelineConfig
    ) -> SafetyResult:
        """
        Apply scena-level allow/deny filters to violations.

        Filters allow patterns (inclusive) and deny patterns (exclusive)
        against the SafetySignal text and violation messages.

        Parameters
        ----------
        result:
            The backend SafetyResult.
        config:
            Safety configuration with filter patterns.

        Returns
        -------
        SafetyResult
            Result with filtered violations.
        """
        if not result.violations or not config.filters:
            return result

        filters = config.filters
        allow_patterns = filters.get("allow_patterns", []) or []
        deny_patterns = filters.get("deny_patterns", []) or []

        if not allow_patterns and not deny_patterns:
            return result

        # Compile all patterns (case-insensitive)
        allow_regex = [re.compile(pat, re.IGNORECASE) for pat in allow_patterns]
        deny_regex = [re.compile(pat, re.IGNORECASE) for pat in deny_patterns]

        filtered_violations = []
        for v in result.violations:
            # Apply deny patterns first
            if deny_regex and any(pat.search(v.message) for pat in deny_regex):
                continue

            # If allow patterns exist, check if violation matches
            if allow_regex and not any(pat.search(v.message) for pat in allow_regex):
                continue

            filtered_violations.append(v)

        # Return new result with filtered violations (already sorted by SafetyResult)
        return SafetyResult(
            signal=result.signal,
            violations=tuple(sorted(filtered_violations)),
            is_safe=result.is_safe,
            escalation_required=result.escalation_required,
            backend_name=result.backend_name,
            pipeline_name=result.pipeline_name,
            metadata={
                **dict(result.metadata),
                "filters_applied": {
                    "allow_patterns": list(allow_patterns),
                    "deny_patterns": list(deny_patterns),
                    "prior_count": len(result.violations),
                    "filtered_count": len(filtered_violations),
                },
            },
        )

    def _apply_severity_threshold(
        self, result: SafetyResult, config: SafetyPipelineConfig
    ) -> SafetyResult:
        """
        Filter violations to those at or above the configured severity threshold.

        Severity ordering: low=0, medium=1, high=2, critical=3.
        Only violations with severity >= threshold are retained.

        Parameters
        ----------
        result:
            The safety result to filter.
        config:
            Configuration with severity_threshold.

        Returns
        -------
        SafetyResult
            Result with severity filtering applied.
        """
        _SEVERITY_RANK: dict[str, int] = {
            "low": 0,
            "medium": 1,
            "high": 2,
            "critical": 3,
        }

        threshold_rank = _SEVERITY_RANK[config.severity_threshold]

        filtered = [
            v
            for v in result.violations
            if _SEVERITY_RANK[v.severity] >= threshold_rank
        ]

        # Mark as safe if no violations remain at or above threshold
        is_safe = len(filtered) == 0

        return SafetyResult(
            signal=result.signal,
            violations=tuple(sorted(filtered)),
            is_safe=is_safe,
            escalation_required=result.escalation_required if is_safe else True,
            backend_name=result.backend_name,
            pipeline_name=result.pipeline_name,
            metadata={
                **dict(result.metadata),
                "severity_threshold_applied": config.severity_threshold,
                "prior_count": len(result.violations),
                "threshold_filtered_count": len(filtered),
            },
        )

    # ------------------------------------------------------------------
    # Internal helpers: Escalation policy and gating
    # ------------------------------------------------------------------

    def _apply_escalation_policy(
        self, result: SafetyResult, config: SafetyPipelineConfig
    ) -> SafetyResult:
        """
        Apply escalation policy and gating decision.

        Policies:
        - "none": no escalation, gating based on is_safe
        - "log": record escalation event, gating based on is_safe
        - "block": mark unsafe if any violations, escalation=True
        - "block_and_escalate": mark unsafe + escalation=True

        Parameters
        ----------
        result:
            The safety result after filtering.
        config:
            Configuration with escalation_policy.

        Returns
        -------
        SafetyResult
            Result with escalation policy applied.
        """
        policy = config.escalation_policy
        has_violations = len(result.violations) > 0

        # Determine final is_safe and escalation_required
        if policy == "none":
            # No forced gating; use result.is_safe as-is
            is_safe = result.is_safe
            escalation_required = False

        elif policy == "log":
            # Log escalations but don't block
            is_safe = result.is_safe
            escalation_required = has_violations

        elif policy == "block":
            # Block if violations present, escalate
            is_safe = not has_violations
            escalation_required = has_violations

        elif policy == "block_and_escalate":
            # Block and escalate if violations present
            is_safe = not has_violations
            escalation_required = has_violations

        else:
            # Unknown policy: treat as "block_and_escalate"
            is_safe = not has_violations
            escalation_required = has_violations

        # Create escalation events if policy requires
        escalation_events = []
        if escalation_required and has_violations:
            for violation in result.violations:
                escalation = self.escalate(violation, policy=policy)
                escalation_events.append(escalation.to_dict())

        return SafetyResult(
            signal=result.signal,
            violations=result.violations,
            is_safe=is_safe,
            escalation_required=escalation_required,
            backend_name=result.backend_name,
            pipeline_name=result.pipeline_name,
            metadata={
                **dict(result.metadata),
                "escalation_policy": policy,
                "escalation_events": escalation_events,
            },
        )

    # ------------------------------------------------------------------
    # Internal helpers: Metadata attachment
    # ------------------------------------------------------------------

    def _update_evaluation_metadata(
        self, result: SafetyResult, config: SafetyPipelineConfig
    ) -> None:
        """
        Update ExecutionContext metadata with safety evaluation info.

        Records:
        - pipeline name
        - backend name
        - violations
        - timestamp

        Parameters
        ----------
        result:
            The safety result.
        config:
            Safety configuration.
        """
        if "safety_operations" not in self._context.metadata:
            self._context.metadata["safety_operations"] = []

        operation = {
            "type": "evaluate",
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "pipeline_name": config.pipeline_name,
            "backend_name": config.backend_name,
            "result": {
                "is_safe": result.is_safe,
                "violation_count": len(result.violations),
                "violations": [v.to_dict() for v in result.violations],
            },
        }

        self._context.metadata["safety_operations"].append(operation)

    def _update_gating_metadata(
        self, result: SafetyResult, config: SafetyPipelineConfig
    ) -> None:
        """
        Update ExecutionContext metadata with safety gating decision.

        Records:
        - gating decision (blocked/allowed)
        - policy applied
        - escalation events

        Parameters
        ----------
        result:
            The gated safety result.
        config:
            Safety configuration.
        """
        if "safety_gating" not in self._context.metadata:
            self._context.metadata["safety_gating"] = []

        gating_event = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "pipeline_name": config.pipeline_name,
            "backend_name": config.backend_name,
            "policy": config.escalation_policy,
            "decision": "blocked" if not result.is_safe else "allowed",
            "violation_count": len(result.violations),
            "escalation_required": result.escalation_required,
            "escalation_events": result.metadata.get("escalation_events", []),
        }

        self._context.metadata["safety_gating"].append(gating_event)
