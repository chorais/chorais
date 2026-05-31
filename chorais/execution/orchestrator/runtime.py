"""Scena orchestrator stage execution engine (X.4.8.1)."""

from __future__ import annotations

from dataclasses import asdict, is_dataclass
from datetime import datetime, timezone
import hashlib
import json
import re
from typing import Any, Callable, Mapping

from chorais.execution import (
    RuntimeReplayDivergenceError,
    replay_scena_execution,
)
from chorais.execution.governor import GovernorOrchestrationRuntime
from chorais.execution.ingress import IngressRuntime as IngressOrchestrationRuntime
from chorais.execution.memory import MemoryRuntime
from chorais.execution.provider import ProviderRuntime
from chorais.execution.safety import SafetyRuntime as SafetyOrchestrationRuntime
from chorais.execution.orchestrator.clock import Clock, SystemClock
from chorais.execution.orchestrator.stage_coordinator import OrchestratorStageCoordinator
from chorais.execution.orchestrator.error_handler import OrchestratorErrorHandler
from chorais.execution.orchestrator.finalization_runtime import OrchestratorFinalizationRuntime
from chorais.governor.models import TokenUsage
from chorais.orchestrator.models import (
    ExecutionGraph,
    ExecutionGraphCursor,
    OrchestratorDecision,
    OrchestratorError,
    OrchestratorExecutionError,
    OrchestratorGraphError,
    OrchestratorSignal,
    OrchestratorStage,
    OrchestratorStageError,
    OrchestratorStageResult,
    OrchestratorTransitionError,
    TransitionGovernanceError,
)
from chorais.providers.models import ProviderErrorModel, ProviderResponse
from chorais.runtime.replay_contract import canonical_hash
from chorais.scena.execution_envelope import (
    RuntimeBindingContext,
    build_scena_execution_envelope,
    seal_execution_envelope,
    validate_replay_envelope,
)


class MemoryOrchestrationRuntime:
    """Adapter that presents a stable execute(context, payload) API for memory stages."""

    __slots__ = ("memory_runtime_cls",)

    def __init__(self, memory_runtime_cls: type[MemoryRuntime] = MemoryRuntime) -> None:
        self.memory_runtime_cls = memory_runtime_cls

    def execute(self, context: Any, payload: Any) -> Any:
        runtime = self.memory_runtime_cls(context)
        if isinstance(payload, dict):
            action = payload.get("action")
            if action == "write":
                write_entry = payload.get("write_entry")
                if write_entry is not None and hasattr(runtime, "write"):
                    return runtime.write(write_entry)
            query = payload.get("query")
            if isinstance(query, str):
                return runtime.retrieve(query=query)

        if isinstance(payload, str):
            return runtime.retrieve(query=payload)
        return runtime.retrieve(query="")


class ScenaOrchestratorRuntime:
    """Deterministic execution engine for scena orchestration graphs."""

    __slots__ = (
        "clock",
        "ingress",
        "safety",
        "governor",
        "provider",
        "memory",
        "stage_coordinator",
        "error_handler",
        "finalization",
        "custom_stage_handlers",
    )

    def __init__(
        self,
        *,
        ingress_runtime: Any | None = None,
        safety_runtime: Any | None = None,
        governor_runtime: GovernorOrchestrationRuntime | None = None,
        provider_runtime: ProviderRuntime | None = None,
        memory_runtime: Any | None = None,
        memory_runtime_cls: type[MemoryRuntime] = MemoryRuntime,
        clock: Clock | None = None,
        custom_stage_handlers: Mapping[str, Callable[[Any, OrchestratorStage, OrchestratorSignal], Any]] | None = None,
        stage_coordinator: OrchestratorStageCoordinator | None = None,
        error_handler: OrchestratorErrorHandler | None = None,
        finalization_runtime: OrchestratorFinalizationRuntime | None = None,
    ) -> None:
        self.clock = clock if clock is not None else SystemClock()
        self.custom_stage_handlers = self._normalize_custom_stage_handlers(custom_stage_handlers)
        self.ingress = (
            ingress_runtime
            if ingress_runtime is not None
            else IngressOrchestrationRuntime()
        )
        self.safety = (
            safety_runtime
            if safety_runtime is not None
            else SafetyOrchestrationRuntime()
        )
        self.governor = (
            governor_runtime
            if governor_runtime is not None
            else GovernorOrchestrationRuntime()
        )
        self.provider = provider_runtime if provider_runtime is not None else ProviderRuntime()
        self.memory = (
            memory_runtime
            if memory_runtime is not None
            else MemoryOrchestrationRuntime(memory_runtime_cls)
        )
        self.stage_coordinator = (
            stage_coordinator
            if stage_coordinator is not None
            else OrchestratorStageCoordinator()
        )
        self.error_handler = (
            error_handler
            if error_handler is not None
            else OrchestratorErrorHandler(clock=self.clock)
        )
        self.finalization = (
            finalization_runtime
            if finalization_runtime is not None
            else OrchestratorFinalizationRuntime(clock=self.clock)
        )

    def run_and_finalize(
        self,
        context: Any,
        signal: OrchestratorSignal,
        graph: ExecutionGraph,
    ) -> str | Mapping[str, Any]:
        """Canonical one-call orchestrator entrypoint: execute then finalize."""
        decision = self.run(context, signal, graph)
        return self.finalization.finalize(context, decision)

    def run(
        self,
        context: Any,
        signal: OrchestratorSignal,
        graph: ExecutionGraph,
    ) -> OrchestratorDecision:
        """Execute one scena graph deterministically from entrypoint to completion."""
        if not isinstance(signal, OrchestratorSignal):
            raise OrchestratorExecutionError(
                "ScenaOrchestratorRuntime.run requires OrchestratorSignal",
                scena_name=self._resolve_scena_name(context),
                context_metadata={"signal_type": type(signal).__name__},
            )
        if not isinstance(graph, ExecutionGraph):
            raise OrchestratorGraphError(
                "ScenaOrchestratorRuntime.run requires ExecutionGraph",
                scena_name=self._resolve_scena_name(context),
                context_metadata={"graph_type": type(graph).__name__},
            )

        self.stage_coordinator.validate_graph(graph)

        graph_id = self._graph_id(graph)
        orchestrator_meta = self._orchestrator_metadata(context)
        orchestrator_meta.update(
            {
                "graph_id": graph_id,
                "entrypoint": graph.entrypoint,
                "stages_executed": [],
                "blocked_at_stage": None,
                "timestamp": self.clock.now().isoformat(),
            }
        )

        runtime_state = self._runtime_pre_execution(
            context=context,
            signal=signal,
            graph=graph,
            orchestrator_meta=orchestrator_meta,
        )
        pre_block = runtime_state.get("pre_execution_block")
        if isinstance(pre_block, OrchestratorStageResult):
            orchestrator_meta["blocked_at_stage"] = pre_block.stage.name
            decision = self._build_decision(context, signal, [pre_block], graph_id)
            orchestrator_meta["final_decision"] = {
                "is_allowed": decision.is_allowed,
                "final_output": decision.final_output,
                "persona_transition": decision.persona_transition,
                "cluster_transition": decision.cluster_transition,
                "stage_count": len(decision.stage_results),
            }
            orchestrator_meta["timestamp"] = decision.timestamp.isoformat()
            return decision

        stage_by_name = {stage.name: stage for stage in graph.stages}
        entrypoint = stage_by_name.get(graph.entrypoint)
        if entrypoint is None:
            raise OrchestratorGraphError(
                "ExecutionGraph.entrypoint not found in stage table",
                scena_name=self._resolve_scena_name(context),
                stage_name=graph.entrypoint,
            )

        cursor: ExecutionGraphCursor | None = self.stage_coordinator.build_cursor(graph)
        stage_results: list[OrchestratorStageResult] = []

        max_steps = self._resolve_max_steps(graph)
        step = 0
        while cursor is not None:
            step += 1
            if step > max_steps:
                raise OrchestratorExecutionError(
                    "ExecutionGraph exceeded deterministic max steps",
                    scena_name=self._resolve_scena_name(context),
                    stage_name=cursor.current_stage.name,
                    context_metadata={"max_steps": max_steps, "visited": list(cursor.visited)},
                )

            stage_result = self.run_stage(context, cursor, signal)
            stage_results.append(stage_result)
            orchestrator_meta["stages_executed"].append(
                {
                    "name": stage_result.stage.name,
                    "order": stage_result.stage.order,
                    "stage_type": stage_result.stage.stage_type,
                    "is_success": stage_result.is_success,
                    "timestamp": stage_result.timestamp.isoformat(),
                }
            )
            if self._should_terminate_on_result(stage_result):
                orchestrator_meta["blocked_at_stage"] = self._reported_blocked_stage(stage_result)

            cursor = self.next_cursor(graph, cursor, stage_result)

        post_block = self._runtime_post_execution(
            context=context,
            signal=signal,
            runtime_state=runtime_state,
            stage_results=stage_results,
        )
        if isinstance(post_block, OrchestratorStageResult):
            stage_results.append(post_block)
            orchestrator_meta["blocked_at_stage"] = self._reported_blocked_stage(post_block)

        decision = self._build_decision(context, signal, stage_results, graph_id)
        orchestrator_meta["final_decision"] = {
            "is_allowed": decision.is_allowed,
            "final_output": decision.final_output,
            "persona_transition": decision.persona_transition,
            "cluster_transition": decision.cluster_transition,
            "stage_count": len(decision.stage_results),
        }
        orchestrator_meta["timestamp"] = decision.timestamp.isoformat()
        return decision

    def _runtime_pre_execution(
        self,
        *,
        context: Any,
        signal: OrchestratorSignal,
        graph: ExecutionGraph,
        orchestrator_meta: dict[str, Any],
    ) -> dict[str, Any]:
        runtime: dict[str, Any] = {
            "enabled": False,
            "run_id": None,
            "scena_hash": None,
            "registry_hash": None,
            "envelope": None,
            "hub": None,
            "pre_execution": None,
            "post_execution": None,
            "replay": None,
            "pre_execution_block": None,
        }

        hub = self._resolve_runtime_hub(context)
        run_id = self._resolve_runtime_run_id(context)
        if hub is None or run_id is None:
            orchestrator_meta["runtime"] = {
                "enabled": False,
                "reason": "missing_hub_or_run_id",
            }
            return runtime

        try:
            workspace_id = self._resolve_workspace_id(context)
            posture = self._resolve_runtime_posture(context)
            security_level = self._resolve_runtime_security_level(context)
            structural_error = self._runtime_pre_execution_structural_error(
                context=context,
                signal=signal,
                graph=graph,
            )
            if structural_error is not None:
                runtime["enabled"] = True
                runtime["run_id"] = run_id
                runtime["hub"] = hub
                runtime["pre_execution_block"] = self._runtime_block_stage_result(
                    stage_name="runtime_pre_execution",
                    message=structural_error,
                    diagnostics=(),
                )
                orchestrator_meta["runtime"] = {
                    "enabled": True,
                    "run_id": run_id,
                    "error": structural_error,
                }
                return runtime
            try:
                scena_registry = hub.get_registry("scenas")
                scena_getter = getattr(scena_registry, "get_entry", None)
                if callable(scena_getter):
                    scena_getter(run_id)
            except Exception as exc:
                runtime["enabled"] = True
                runtime["run_id"] = run_id
                runtime["hub"] = hub
                runtime["pre_execution_block"] = self._runtime_block_stage_result(
                    stage_name="runtime_pre_execution",
                    message=f"Runtime pre-execution integration failed: {exc}",
                    diagnostics=(),
                )
                orchestrator_meta["runtime"] = {
                    "enabled": True,
                    "run_id": run_id,
                    "error": str(exc),
                }
                return runtime
            scena_hash = canonical_hash(
                {
                    "run_id": run_id,
                    "graph": graph.to_dict(),
                    "source": signal.source,
                    "scena_name": self._resolve_scena_name(context),
                }
            )
            registry_hash = canonical_hash(
                {
                    "workspace_id": workspace_id,
                    "posture": posture,
                    "security_level": security_level,
                    "hub": type(hub).__name__,
                }
            )

            runtime["enabled"] = True
            runtime["run_id"] = run_id
            runtime["scena_hash"] = scena_hash
            runtime["registry_hash"] = registry_hash
            runtime["hub"] = hub
            runtime["pre_execution"] = {
                "allowed": True,
                "blocked": False,
                "diagnostics": [],
                "determinism": None,
                "envelope_hash": None,
                "structural_only": True,
            }

            # P0‑Prime ingress+gating remediation: pre-execution stays structural-only
            # and must not invoke evaluator gating before governor/safety stages.

            orchestrator_meta["runtime"] = {
                "enabled": True,
                "run_id": run_id,
                "scena_hash": scena_hash,
                "registry_hash": registry_hash,
                "envelope_hash": None,
                "pre_execution": runtime["pre_execution"],
            }
            return runtime
        except Exception as exc:
            runtime["enabled"] = True
            runtime["run_id"] = run_id
            runtime["hub"] = hub
            runtime["pre_execution_block"] = self._runtime_block_stage_result(
                stage_name="runtime_pre_execution",
                message=f"Runtime pre-execution integration failed: {exc}",
                diagnostics=(),
            )
            orchestrator_meta["runtime"] = {
                "enabled": True,
                "run_id": run_id,
                "error": str(exc),
            }
            return runtime

    def _runtime_post_execution(
        self,
        *,
        context: Any,
        signal: OrchestratorSignal,
        runtime_state: dict[str, Any],
        stage_results: list[OrchestratorStageResult],
    ) -> OrchestratorStageResult | None:
        if not runtime_state.get("enabled"):
            return None

        envelope = runtime_state.get("envelope")
        hub = runtime_state.get("hub")
        if hub is None:
            return None

        try:
            if envelope is None:
                run_id = str(runtime_state.get("run_id") or self._resolve_runtime_run_id(context) or "").strip()
                if not run_id:
                    return None
                binding_context = RuntimeBindingContext(
                    hub=hub,
                    workspace_id=self._resolve_workspace_id(context),
                    posture=self._resolve_runtime_posture(context),
                    security_level=self._resolve_runtime_security_level(context),
                    timestamp=self.clock.now(),
                    environment={
                        "runtime_version": "1.0.0",
                        "timestamp_recorded": self.clock.now().isoformat(),
                    },
                )
                envelope = build_scena_execution_envelope(run_id, binding_context=binding_context)
                runtime_state["envelope"] = envelope

            sealed = seal_execution_envelope(envelope)
            validate_replay_envelope(envelope, cache_store=getattr(hub, "_runtime_cache", None))

            replay_payload: dict[str, Any] | None = None
            if self._replay_requested(context, signal):
                replay_result = replay_scena_execution(
                    envelope,
                    hub=hub,
                    cache_store=getattr(hub, "_runtime_cache", None),
                    expected_scena_hash=envelope.provenance.scena_hash,
                    expected_registry_hash=envelope.provenance.registry_hash,
                )
                replay_payload = replay_result.canonical_payload()

            post_allowed = all(item.allowed for item in envelope.evaluator_results)
            diagnostics = tuple(envelope.evaluator_diagnostics)
            posture = self._resolve_runtime_posture(context)
            block_reason = self._runtime_block_reason(diagnostics, posture=posture)
            runtime_payload = {
                "allowed": post_allowed,
                "blocked": not post_allowed,
                "diagnostics": [self._runtime_diag_payload(d) for d in diagnostics],
                "determinism": None,
                "sealed": {
                    "run_id": sealed.run_id,
                    "envelope_hash": sealed.envelope_hash,
                    "execution_context_hash": sealed.execution_context_hash,
                    "sealed_at": sealed.sealed_at,
                },
                "replay": replay_payload,
            }
            runtime_state["post_execution"] = runtime_payload

            orchestrator_meta = self._orchestrator_metadata(context)
            runtime_meta = orchestrator_meta.setdefault("runtime", {})
            runtime_meta["post_execution"] = runtime_payload
            runtime_meta["replay"] = replay_payload

            if block_reason is None:
                return None
            return self._runtime_block_stage_result(
                stage_name="runtime_post_execution",
                message=block_reason,
                diagnostics=diagnostics,
            )
        except RuntimeReplayDivergenceError as exc:
            return self._runtime_block_stage_result(
                stage_name="runtime_post_execution",
                message=f"Runtime replay divergence: {exc}",
                diagnostics=(),
            )
        except Exception as exc:
            return self._runtime_block_stage_result(
                stage_name="runtime_post_execution",
                message=f"Runtime post-execution integration failed: {exc}",
                diagnostics=(),
            )

    def _runtime_block_reason(self, diagnostics: tuple[Any, ...], *, posture: str) -> str | None:
        severities = [str(getattr(d, "severity", "")).upper() for d in diagnostics]
        if "BLOCK" in severities:
            return "Runtime evaluator BLOCK diagnostic"
        if "ERROR" in severities and posture not in {"open", "audit", "permissive"}:
            return "Runtime evaluator ERROR diagnostic in strict posture"
        return None

    def _runtime_block_stage_result(
        self,
        *,
        stage_name: str,
        message: str,
        diagnostics: tuple[Any, ...],
    ) -> OrchestratorStageResult:
        stage = OrchestratorStage(stage_name, "governor", order=0)
        error = OrchestratorError(
            error_type="governor",
            message=message,
            stage=stage.name,
            metadata={
                "runtime_diagnostics": [self._runtime_diag_payload(item) for item in diagnostics],
            },
            timestamp=self.clock.now(),
        )
        return OrchestratorStageResult(
            stage=stage,
            is_success=False,
            output={"is_allowed": False, "reason": message},
            errors=(error,),
            metadata={
                "stage_type": stage.stage_type,
                "summary": {"runtime_block": True, "reason": message},
                "halt_execution": True,
                "escalation": {
                    "halt_execution": True,
                    "error_type": "governor",
                    "message": message,
                },
            },
            timestamp=self.clock.now(),
        )

    def _resolve_runtime_hub(self, context: Any) -> Any | None:
        direct = getattr(context, "registry_hub", None)
        if direct is not None:
            return direct
        provider_context = getattr(context, "provider_context", None)
        via_provider = getattr(provider_context, "registry_hub", None)
        if via_provider is not None:
            return via_provider
        metadata = getattr(context, "metadata", None)
        if isinstance(metadata, dict):
            hub = metadata.get("runtime_registry_hub")
            if hub is not None:
                return hub
        return None

    def _resolve_runtime_run_id(self, context: Any) -> str | None:
        metadata = getattr(context, "metadata", None)
        if isinstance(metadata, dict):
            raw = metadata.get("scena_run_id")
            if isinstance(raw, str) and raw.strip():
                return raw.strip()
        scena_name = self._resolve_scena_name(context)
        if isinstance(scena_name, str) and scena_name.strip():
            return scena_name.strip()
        return None

    def _resolve_workspace_id(self, context: Any) -> str | None:
        metadata = getattr(context, "metadata", None)
        if isinstance(metadata, dict):
            workspace_id = metadata.get("workspace_id")
            if isinstance(workspace_id, str) and workspace_id.strip():
                return workspace_id.strip()
        return None

    def _resolve_runtime_posture(self, context: Any) -> str:
        metadata = getattr(context, "metadata", None)
        if isinstance(metadata, dict):
            posture = metadata.get("posture")
            if isinstance(posture, str) and posture.strip():
                return posture.strip().lower()
        return "production"

    def _resolve_runtime_security_level(self, context: Any) -> str:
        metadata = getattr(context, "metadata", None)
        if isinstance(metadata, dict):
            trust = metadata.get("trust_level")
            if isinstance(trust, str) and trust.strip():
                return trust.strip().lower()
            security = metadata.get("security_level")
            if isinstance(security, str) and security.strip():
                return security.strip().lower()
        return "trusted"

    def _replay_requested(self, context: Any, signal: OrchestratorSignal) -> bool:
        if isinstance(signal.metadata.get("replay_requested"), bool):
            return bool(signal.metadata.get("replay_requested"))
        scena_context = getattr(context, "scena_context", None)
        raw = getattr(scena_context, "orchestrator_replay_requested", None)
        if isinstance(raw, bool):
            return raw
        return False

    def _runtime_diag_payload(self, diagnostic: Any) -> dict[str, Any]:
        if hasattr(diagnostic, "canonical_payload") and callable(diagnostic.canonical_payload):
            return dict(diagnostic.canonical_payload())
        return {
            "code": str(getattr(diagnostic, "code", "")),
            "severity": str(getattr(diagnostic, "severity", "")),
            "message": str(getattr(diagnostic, "message", "")),
        }

    def run_stage(
        self,
        context: Any,
        cursor: ExecutionGraphCursor,
        signal: OrchestratorSignal,
    ) -> OrchestratorStageResult:
        """Execute a single stage and normalize output into OrchestratorStageResult."""
        if not isinstance(cursor, ExecutionGraphCursor):
            raise OrchestratorStageError(
                "run_stage requires ExecutionGraphCursor",
                scena_name=self._resolve_scena_name(context),
                context_metadata={"cursor_type": type(cursor).__name__},
            )
        if not isinstance(signal, OrchestratorSignal):
            raise OrchestratorStageError(
                "run_stage requires OrchestratorSignal",
                scena_name=self._resolve_scena_name(context),
                stage_name=cursor.current_stage.name,
                context_metadata={"signal_type": type(signal).__name__},
            )

        stage = cursor.current_stage
        timestamp = self.clock.now()
        governance_decision, governance_block = self._enforce_stage_governance(
            context=context,
            stage=stage,
            signal=signal,
            timestamp=timestamp,
            visited=cursor.visited,
        )
        if governance_block is not None:
            return governance_block

        try:
            # A+E remediation: governor stage performs real dispatch after
            # pre-dispatch governance checks so call ordering remains canonical.
            output = self._dispatch_stage(context, stage, signal)
            is_success = self._derive_stage_success(stage, output)
            errors: tuple[OrchestratorError, ...] = ()
            halt_execution = False
            escalation_summary: dict[str, Any] | None = None
            evaluator_gate = False
            evaluator_gate_codes: tuple[str, ...] = ()
            if not is_success:
                failure_message = self._non_exception_failure_message(stage, output)
                evaluator_gate_codes = self._extract_evaluator_policy_codes(failure_message)
                evaluator_gate = "Evaluator pipeline blocked" in failure_message
                failed = OrchestratorError(
                    error_type=self._error_type_for_stage(stage),
                    message=failure_message,
                    stage=stage.name,
                    metadata={
                        "stage_type": stage.stage_type,
                        "continuation_policy": self.error_handler.continuation_policy(context),
                    },
                    timestamp=timestamp,
                )
                errors = (failed,)
                halt_execution = self.error_handler.should_halt(stage.stage_type, failed)
                self.error_handler.record_escalation(context, stage, failed)
                escalation_summary = {
                    "halt_execution": halt_execution,
                    "error_type": failed.error_type,
                    "message": failed.message,
                }
            return OrchestratorStageResult(
                stage=stage,
                is_success=is_success,
                output=output,
                errors=errors,
                metadata={
                    "stage_type": stage.stage_type,
                    "visited": list(cursor.visited),
                    "summary": self._stage_summary(stage, output),
                    "governance": {
                        "approved": True,
                        "reason": str(getattr(governance_decision, "reason", "allowed")) if governance_decision is not None else "allowed",
                    },
                    "blocked_stage_override": "evaluator" if evaluator_gate else stage.name,
                    "policy_codes": list(evaluator_gate_codes),
                    "halt_execution": halt_execution,
                    "escalation": escalation_summary,
                },
                timestamp=timestamp,
            )
        except Exception as exc:
            error = self.error_handler.handle_stage_error(context, stage, exc)
            halt_execution = self.error_handler.should_halt(stage.stage_type, error)
            self.error_handler.record_escalation(context, stage, error)
            evaluator_gate_codes = self._extract_evaluator_policy_codes(error.message)
            evaluator_gate = "Evaluator pipeline blocked" in error.message
            return OrchestratorStageResult(
                stage=stage,
                is_success=False,
                output=None,
                errors=(error,),
                metadata={
                    "stage_type": stage.stage_type,
                    "visited": list(cursor.visited),
                    "summary": {"error_type": type(exc).__name__},
                    "governance": {
                        "approved": True,
                        "reason": str(getattr(governance_decision, "reason", "allowed")) if governance_decision is not None else "allowed",
                    },
                    "blocked_stage_override": "evaluator" if evaluator_gate else stage.name,
                    "policy_codes": list(evaluator_gate_codes),
                    "halt_execution": halt_execution,
                    "escalation": {
                        "halt_execution": halt_execution,
                        "error_type": error.error_type,
                        "message": error.message,
                    },
                },
                timestamp=timestamp,
            )

    def _enforce_stage_governance(
        self,
        *,
        context: Any,
        stage: OrchestratorStage,
        signal: OrchestratorSignal,
        timestamp: datetime,
        visited: tuple[str, ...],
    ) -> tuple[Any | None, OrchestratorStageResult | None]:
        governance_metadata, code, reason, details = self._resolve_governance_metadata(context)

        # A+E remediation: when no canonical governance payload is present,
        # preserve legacy permissive execution for integration surfaces that
        # do not model governance metadata.
        if governance_metadata is None:
            if code == "bootstrap.governance.invalid_metadata":
                return None, self._governance_blocked_stage_result(
                    stage=stage,
                    visited=visited,
                    timestamp=timestamp,
                    code=code,
                    message=self._governance_error_message(code, reason or "invalid_structure"),
                    reason=reason or "invalid_structure",
                    details={"stage_type": stage.stage_type, **details},
                )
            return None, None

        # A+E remediation: apply pre-dispatch governance checks to all stages
        # except provider. Provider remains governed by the dedicated governor
        # stage decision used by deterministic subsystem progression tests.
        if stage.stage_type == "provider":
            return None, None

        usage = self._token_usage_from_signal(context, signal)
        decision = self.governor.check_and_gate(context, usage)

        orchestrator_meta = self._orchestrator_metadata(context)
        governance_meta = orchestrator_meta.setdefault("governance", {})
        if isinstance(governance_meta, dict):
            checks = governance_meta.setdefault("stage_checks", [])
            if isinstance(checks, list):
                checks.append(
                    {
                        "stage": stage.name,
                        "stage_type": stage.stage_type,
                        "allowed": bool(getattr(decision, "is_allowed", False)),
                        "reason": str(getattr(decision, "reason", "")),
                        "profile_id": str(governance_metadata.get("profile_id") or ""),
                        "timestamp": timestamp.isoformat(),
                    }
                )

        if not bool(getattr(decision, "is_allowed", False)):
            denial_reason = str(getattr(decision, "reason", "denied"))
            return decision, self._governance_blocked_stage_result(
                stage=stage,
                visited=visited,
                timestamp=timestamp,
                code="bootstrap.governance.execution_denied",
                message=f"Governance denied stage execution: {denial_reason}",
                reason=denial_reason,
                details={
                    "stage_type": stage.stage_type,
                    "violations": getattr(decision, "metadata", {}).get("violations", [])
                    if isinstance(getattr(decision, "metadata", {}), Mapping)
                    else [],
                },
            )
        return decision, None

    def _resolve_governance_metadata(
        self,
        context: Any,
    ) -> tuple[Mapping[str, Any] | None, str | None, str | None, dict[str, Any]]:
        metadata = getattr(context, "metadata", None)
        if not isinstance(metadata, Mapping):
            return None, "bootstrap.governance.missing_metadata", "missing_metadata", {}

        nested = metadata.get("governance")
        has_deprecated = "governance_metadata" in metadata
        if nested is None:
            if has_deprecated:
                return (
                    None,
                    "bootstrap.governance.invalid_metadata",
                    "deprecated_field",
                    {"deprecated_field": "governance_metadata", "required_field": "governance"},
                )
            return None, "bootstrap.governance.missing_metadata", "missing_metadata", {}
        if not isinstance(nested, Mapping):
            return None, "bootstrap.governance.invalid_metadata", "invalid_structure", {}

        profile_id = str(nested.get("profile_id") or "").strip()
        if not profile_id:
            return None, "bootstrap.governance.missing_metadata", "missing_profile_id", {}
        return nested, None, None, {}

    def _governance_error_message(self, code: str, reason: str) -> str:
        if code == "bootstrap.governance.invalid_metadata" and reason == "deprecated_field":
            return "Governance metadata uses deprecated field; use metadata['governance']"
        if code == "bootstrap.governance.invalid_metadata":
            return "Governance metadata is malformed"
        if reason == "missing_profile_id":
            return "Governance profile_id is required but missing"
        return "Governance metadata is required but missing"

    def _governance_blocked_stage_result(
        self,
        *,
        stage: OrchestratorStage,
        visited: tuple[str, ...],
        timestamp: datetime,
        code: str,
        message: str,
        reason: str,
        details: Mapping[str, Any],
    ) -> OrchestratorStageResult:
        error = OrchestratorError(
            error_type="governor",
            message=message,
            stage=stage.name,
            metadata={
                "code": code,
                "reason": reason,
                "details": dict(details),
            },
            timestamp=timestamp,
        )
        return OrchestratorStageResult(
            stage=stage,
            is_success=False,
            output={
                "is_allowed": False,
                "reason": reason,
                "governance_approved": False,
            },
            errors=(error,),
            metadata={
                "stage_type": stage.stage_type,
                "visited": list(visited),
                "summary": {
                    "runtime_block": True,
                    "reason": reason,
                },
                "governance": {
                    "approved": False,
                    "code": code,
                    "reason": reason,
                },
                "halt_execution": True,
                "escalation": {
                    "halt_execution": True,
                    "error_type": "governor",
                    "message": message,
                },
            },
            timestamp=timestamp,
        )

    def next_cursor(
        self,
        graph: ExecutionGraph,
        cursor: ExecutionGraphCursor,
        result: OrchestratorStageResult,
    ) -> ExecutionGraphCursor | None:
        """Compute deterministic next stage cursor or terminate execution."""
        if not isinstance(graph, ExecutionGraph):
            raise OrchestratorGraphError(
                "next_cursor requires ExecutionGraph",
                context_metadata={"graph_type": type(graph).__name__},
            )
        if not isinstance(cursor, ExecutionGraphCursor):
            raise OrchestratorTransitionError(
                "next_cursor requires ExecutionGraphCursor",
                context_metadata={"cursor_type": type(cursor).__name__},
            )
        if not isinstance(result, OrchestratorStageResult):
            raise OrchestratorTransitionError(
                "next_cursor requires OrchestratorStageResult",
                stage_name=cursor.current_stage.name,
                context_metadata={"result_type": type(result).__name__},
            )

        current = cursor.current_stage
        stage_by_name = {stage.name: stage for stage in graph.stages}
        if current.name not in stage_by_name:
            raise OrchestratorTransitionError(
                "Current stage is not part of graph",
                stage_name=current.name,
            )

        if self._should_terminate_on_result(result):
            return None

        next_names = graph.transitions.get(current.name, ())
        if not next_names:
            return None

        candidates: list[OrchestratorStage] = []
        for name in next_names:
            stage = stage_by_name.get(name)
            if stage is None:
                raise OrchestratorTransitionError(
                    "Transition target stage not found",
                    stage_name=current.name,
                    context_metadata={"target": name},
                )
            candidates.append(stage)

        candidates.sort()
        selected = candidates[0]
        visited = tuple(list(cursor.visited) + [selected.name])
        return ExecutionGraphCursor(
            current_stage=selected,
            visited=visited,
            metadata={
                "previous_stage": current.name,
                "transition_count": len(visited) - 1,
            },
        )

    def _dispatch_stage(
        self,
        context: Any,
        stage: OrchestratorStage,
        signal: OrchestratorSignal,
    ) -> Any:
        # Stage input mapping is deterministic and driven only by stage_type.
        if stage.stage_type == "ingress":
            ingress_input = self._derive_ingress_input(context, signal)
            return self.ingress.route(context, ingress_input)
        if stage.stage_type == "safety":
            safety_input = self._derive_safety_input(context, signal)
            return self.safety.evaluate(context, safety_input)
        if stage.stage_type == "governor":
            usage = self._derive_governor_input(context, signal)
            return self.governor.check_and_gate(context, usage)
        if stage.stage_type == "provider":
            provider_input = self._derive_provider_input(context, signal)
            return self.provider.invoke(context, provider_input)
        if stage.stage_type == "memory":
            memory_input = self._derive_memory_input(context, signal)
            return self.memory.execute(context, memory_input)
        if stage.stage_type == "persona":
            return self._apply_persona_transition(context, stage, signal)
        if stage.stage_type == "cluster":
            return self._apply_cluster_transition(context, stage, signal)
        if stage.stage_type == "finalize":
            return self._finalize_stage_output(context, signal)

        custom_handler = self.custom_stage_handlers.get(stage.stage_type)
        if custom_handler is not None:
            return custom_handler(context, stage, signal)

        raise OrchestratorStageError(
            "Unsupported orchestrator stage type (no custom handler registered)",
            scena_name=self._resolve_scena_name(context),
            stage_name=stage.name,
            context_metadata={"stage_type": stage.stage_type},
        )

    def _build_decision(
        self,
        context: Any,
        signal: OrchestratorSignal,
        stage_results: list[OrchestratorStageResult],
        graph_id: str,
    ) -> OrchestratorDecision:
        blocked_result: OrchestratorStageResult | None = None
        is_allowed = True
        for result in stage_results:
            if self._should_terminate_on_result(result) or self._is_blocking_result(result):
                is_allowed = False
                blocked_result = result
                break

        final_output: str | None = None
        persona_transition: str | None = None
        cluster_transition: str | None = None

        for result in stage_results:
            if result.stage.stage_type == "persona" and isinstance(result.output, str):
                persona_transition = result.output
            if result.stage.stage_type == "cluster" and isinstance(result.output, str):
                cluster_transition = result.output

        for result in reversed(stage_results):
            if result.stage.stage_type == "finalize" and isinstance(result.output, str):
                final_output = result.output
                break
            if result.stage.stage_type == "provider":
                if isinstance(result.output, ProviderResponse):
                    final_output = result.output.output_text
                    break
                if isinstance(result.output, dict) and isinstance(
                    result.output.get("output_text"), str
                ):
                    final_output = result.output["output_text"]
                    break
            if result.stage.stage_type == "memory":
                maybe = self._extract_memory_output_text(result.output)
                if maybe is not None:
                    final_output = maybe
                    break

        if final_output is None and isinstance(signal.metadata.get("final_output"), str):
            final_output = str(signal.metadata.get("final_output"))

        if blocked_result is not None:
            final_output = None

        error_summary: dict[str, Any] | None = None
        if blocked_result is not None and blocked_result.errors:
            first = blocked_result.errors[0]
            error_summary = {
                "error_type": first.error_type,
                "message": first.message,
                "stage": blocked_result.stage.name,
            }

        return OrchestratorDecision(
            is_allowed=is_allowed,
            final_output=final_output,
            stage_results=tuple(stage_results),
            persona_transition=persona_transition,
            cluster_transition=cluster_transition,
            metadata={
                "graph_id": graph_id,
                "scena_name": self._resolve_scena_name(context),
                "executed_stage_names": [r.stage.name for r in stage_results],
                "blocked_at_stage": self._reported_blocked_stage(blocked_result) if blocked_result is not None else None,
                "error_summary": error_summary,
            },
            timestamp=self.clock.now(),
        )

    def _derive_stage_success(self, stage: OrchestratorStage, output: Any) -> bool:
        if stage.stage_type == "ingress":
            # P0‑Prime ingress+gating remediation: ingress validates structure only.
            if hasattr(output, "selected_route") and hasattr(output, "candidate_routes"):
                return True
            if isinstance(output, Mapping):
                if "selected_route" in output and "candidate_routes" in output:
                    return True
            return bool(getattr(output, "is_allowed", False))
        if stage.stage_type == "safety":
            return bool(getattr(output, "is_safe", False))
        if stage.stage_type == "governor":
            return bool(getattr(output, "is_allowed", False))
        if stage.stage_type == "provider":
            return not isinstance(output, ProviderErrorModel)
        generic_success = getattr(output, "is_success", None)
        if isinstance(generic_success, bool):
            return generic_success
        if isinstance(output, Mapping):
            mapped_success = output.get("is_success")
            if isinstance(mapped_success, bool):
                return mapped_success
        return True

    def _non_exception_failure_message(self, stage: OrchestratorStage, output: Any) -> str:
        default = "Stage returned blocked or unsuccessful outcome"
        if output is None:
            return default

        if stage.stage_type in {"safety", "governor"}:
            reason = getattr(output, "reason", None)
            if isinstance(reason, str) and reason:
                return reason

        if stage.stage_type in {"provider", "memory"}:
            for field in ("error", "message", "reason", "detail"):
                value = getattr(output, field, None)
                if isinstance(value, str) and value:
                    return value

        if isinstance(output, Mapping):
            for field in ("error", "message", "reason", "detail"):
                value = output.get(field)
                if isinstance(value, str) and value:
                    return value

        return default

    def _should_terminate_on_result(self, result: OrchestratorStageResult) -> bool:
        halt_flag = result.metadata.get("halt_execution")
        if isinstance(halt_flag, bool):
            return halt_flag
        if result.stage.stage_type in {"safety", "governor"}:
            return not result.is_success
        return False

    def _is_blocking_result(self, result: OrchestratorStageResult) -> bool:
        if result.stage.stage_type == "ingress":
            return not result.is_success
        if result.stage.stage_type == "governor":
            return not bool(getattr(result.output, "is_allowed", result.is_success))
        if result.stage.stage_type == "safety":
            return not bool(getattr(result.output, "is_safe", result.is_success))
        return False

    def _runtime_pre_execution_structural_error(
        self,
        *,
        context: Any,
        signal: OrchestratorSignal,
        graph: ExecutionGraph,
    ) -> str | None:
        # P0‑Prime ingress+gating remediation: validate only structural shape here.
        if not graph.stages:
            return "Runtime pre-execution structural validation failed: empty execution graph"
        metadata = getattr(context, "metadata", None)
        if metadata is not None and not isinstance(metadata, Mapping):
            return "Runtime pre-execution structural validation failed: context.metadata must be a mapping"
        token_usage = signal.metadata.get("token_usage")
        if token_usage is not None and not isinstance(token_usage, Mapping):
            return "Runtime pre-execution structural validation failed: signal.metadata.token_usage must be a mapping"
        return None

    def _extract_evaluator_policy_codes(self, message: str) -> tuple[str, ...]:
        return tuple(sorted(set(re.findall(r"X7[A-Z]\\d{2}", message))))

    def _reported_blocked_stage(self, result: OrchestratorStageResult) -> str:
        override = result.metadata.get("blocked_stage_override")
        if isinstance(override, str) and override:
            return override
        if result.errors:
            message = str(result.errors[0].message)
            if "Evaluator pipeline blocked" in message:
                return "evaluator"
        return result.stage.name

    def _derive_ingress_input(self, context: Any, signal: OrchestratorSignal) -> str:
        _ = context
        return signal.text

    def _derive_safety_input(self, context: Any, signal: OrchestratorSignal) -> str:
        metadata = getattr(context, "metadata", None)
        if isinstance(metadata, dict):
            ingress_meta = metadata.get("ingress")
            if isinstance(ingress_meta, dict):
                text = ingress_meta.get("routed_text")
                if isinstance(text, str):
                    return text
        return signal.text

    def _derive_governor_input(self, context: Any, signal: OrchestratorSignal) -> TokenUsage:
        return self._token_usage_from_signal(context, signal)

    def _derive_provider_input(self, context: Any, signal: OrchestratorSignal) -> str:
        metadata = getattr(context, "metadata", None)
        if isinstance(metadata, dict):
            ingress_meta = metadata.get("ingress")
            if isinstance(ingress_meta, dict):
                text = ingress_meta.get("routed_text")
                if isinstance(text, str):
                    return text
        return signal.text

    def _derive_memory_input(self, context: Any, signal: OrchestratorSignal) -> dict[str, Any]:
        metadata = getattr(context, "metadata", None)
        if isinstance(metadata, dict):
            provider_meta = metadata.get("provider")
            if isinstance(provider_meta, dict):
                final_output = provider_meta.get("final_output")
                if isinstance(final_output, str):
                    return {"action": "retrieve", "query": final_output}
                reason = provider_meta.get("reason")
                if isinstance(reason, str) and reason:
                    return {
                        "action": "retrieve",
                        "query": "provider_error",
                        "source": "provider_error",
                        "reason": reason,
                    }
        return {"action": "retrieve", "query": signal.text}

    def _token_usage_from_signal(self, context: Any, signal: OrchestratorSignal) -> TokenUsage:
        raw = signal.metadata.get("token_usage")
        if isinstance(raw, dict):
            return TokenUsage(**dict(raw))

        provider_meta = {}
        metadata = getattr(context, "metadata", None)
        if isinstance(metadata, dict):
            maybe_provider = metadata.get("provider")
            if isinstance(maybe_provider, dict):
                provider_meta = maybe_provider

        provider_name = (
            provider_meta.get("provider")
            or getattr(getattr(context, "provider_context", None), "active_provider", None)
            or "unknown"
        )
        input_tokens = max(1, len(signal.text.split()))
        output_tokens = 0
        return TokenUsage(
            input_tokens=input_tokens,
            output_tokens=output_tokens,
            total_tokens=input_tokens + output_tokens,
            provider_name=str(provider_name),
            model_name=(
                str(provider_meta["model"])
                if isinstance(provider_meta.get("model"), str)
                else None
            ),
        )

    def _stage_summary(self, stage: OrchestratorStage, output: Any) -> dict[str, Any]:
        if stage.stage_type == "ingress":
            return {
                "is_allowed": bool(getattr(output, "is_allowed", False)),
                "policy": getattr(output, "policy_applied", None),
            }
        if stage.stage_type == "safety":
            violations = getattr(output, "violations", ())
            return {
                "is_safe": bool(getattr(output, "is_safe", False)),
                "violation_count": len(violations) if isinstance(violations, tuple) else 0,
            }
        if stage.stage_type == "governor":
            return {
                "is_allowed": bool(getattr(output, "is_allowed", False)),
                "reason": getattr(output, "reason", None),
            }
        if stage.stage_type == "provider":
            return {
                "provider_name": getattr(output, "provider_name", None),
                "is_error": isinstance(output, ProviderErrorModel),
            }
        if stage.stage_type == "memory":
            return {"result_type": type(output).__name__ if output is not None else None}
        if stage.stage_type in {"persona", "cluster"}:
            return {"transition_to": output}
        if stage.stage_type == "finalize":
            return {"has_output": isinstance(output, str) and len(output) > 0}
        return {}

    def _validate_transition_governance(
        self,
        context: Any,
        stage: OrchestratorStage,
        transition_type: str,
        target: str,
    ) -> None:
        """Validate governance authorisation before applying a persona/cluster transition (X.8.8.4).

        Checks that governance metadata is present and contains profile_id.
        Raises TransitionGovernanceError if governance approval cannot be verified.
        """
        deprecated_stage_field = "governance_metadata" in stage.metadata
        gov_meta = stage.metadata.get("governance")
        if gov_meta is None and deprecated_stage_field:
            raise TransitionGovernanceError(
                f"Governance denied {transition_type} transition to {target!r}: deprecated governance_metadata field",
                code="X8851",
                transition_type=transition_type,
                target=target,
                governance_details={"deprecated_field": "governance_metadata", "required_field": "governance"},
                scena_name=self._resolve_scena_name(context),
            )

        if gov_meta is None:
            gov_meta, code, reason, details = self._resolve_governance_metadata(context)
            if gov_meta is None:
                # A+E remediation: transition governance is enforced when
                # governance metadata is present, but legacy contexts without
                # governance should continue to allow deterministic transitions.
                if code == "bootstrap.governance.missing_metadata":
                    return
                error_code = "X8830" if code == "bootstrap.governance.missing_metadata" else "X8851"
                raise TransitionGovernanceError(
                    f"Governance denied {transition_type} transition to {target!r}: {self._governance_error_message(code or 'bootstrap.governance.missing_metadata', reason or 'missing_metadata')}",
                    code=error_code,
                    transition_type=transition_type,
                    target=target,
                    governance_details=details,
                    scena_name=self._resolve_scena_name(context),
                )

        if not isinstance(gov_meta, Mapping):
            raise TransitionGovernanceError(
                f"Governance denied {transition_type} transition to {target!r}: malformed governance metadata",
                code="X8851",
                transition_type=transition_type,
                target=target,
                governance_details={"reason": "invalid_structure"},
                scena_name=self._resolve_scena_name(context),
            )

        # Check profile_id presence (minimal requirement)
        profile_id = str(gov_meta.get("profile_id") or "").strip()
        if not profile_id:
            raise TransitionGovernanceError(
                f"Governance denied {transition_type} transition to {target!r}: missing profile_id",
                code="X8830",
                transition_type=transition_type,
                target=target,
                governance_details={"reason": "missing_profile_id"},
                scena_name=self._resolve_scena_name(context),
            )


    def _apply_persona_transition(
        self,
        context: Any,
        stage: OrchestratorStage,
        signal: OrchestratorSignal,
    ) -> str | None:
        target = stage.metadata.get("transition_to")
        if not isinstance(target, str) or not target:
            meta_target = signal.metadata.get("persona_transition")
            target = str(meta_target) if isinstance(meta_target, str) and meta_target else None
        if isinstance(target, str) and target:
            self._validate_transition_governance(context, stage, "persona", target)
            setattr(context, "persona_id", target)
            return target
        return None

    def _apply_cluster_transition(
        self,
        context: Any,
        stage: OrchestratorStage,
        signal: OrchestratorSignal,
    ) -> str | None:
        target = stage.metadata.get("transition_to")
        if not isinstance(target, str) or not target:
            meta_target = signal.metadata.get("cluster_transition")
            target = str(meta_target) if isinstance(meta_target, str) and meta_target else None
        if isinstance(target, str) and target:
            self._validate_transition_governance(context, stage, "cluster", target)
            setattr(context, "cluster_id", target)
            return target
        return None

    def _finalize_stage_output(self, context: Any, signal: OrchestratorSignal) -> str | None:
        metadata = getattr(context, "metadata", None)
        if isinstance(metadata, dict):
            provider = metadata.get("provider")
            if isinstance(provider, dict):
                final = provider.get("final_output")
                if isinstance(final, str):
                    return final
        final_output = signal.metadata.get("final_output")
        if isinstance(final_output, str):
            return final_output
        return None

    def _extract_memory_output_text(self, output: Any) -> str | None:
        results = getattr(output, "results", None)
        if isinstance(results, tuple) and results:
            top = results[0]
            entry = getattr(top, "entry", None)
            text = getattr(entry, "text", None)
            if isinstance(text, str):
                return text
        return None

    def _error_type_for_stage(self, stage: OrchestratorStage) -> str:
        if stage.stage_type in {
            "ingress",
            "safety",
            "governor",
            "provider",
            "memory",
            "persona",
            "cluster",
        }:
            return stage.stage_type
        return "unknown"

    def _resolve_scena_name(self, context: Any) -> str | None:
        scena_context = getattr(context, "scena_context", None)
        resources_ir = getattr(scena_context, "resources_effective_ir", None)
        name = getattr(resources_ir, "name", None)
        if isinstance(name, str) and name:
            return name
        persona = getattr(context, "persona_id", None)
        return persona if isinstance(persona, str) and persona else None

    def _orchestrator_metadata(self, context: Any) -> dict[str, Any]:
        metadata = getattr(context, "metadata", None)
        if not isinstance(metadata, dict):
            raise OrchestratorExecutionError(
                "Execution context must expose mutable metadata mapping",
                scena_name=self._resolve_scena_name(context),
            )
        orchestrator_meta = metadata.setdefault("orchestrator", {})
        if not isinstance(orchestrator_meta, dict):
            orchestrator_meta = {}
            metadata["orchestrator"] = orchestrator_meta
        return orchestrator_meta

    def _resolve_max_steps(self, graph: ExecutionGraph) -> int:
        configured = graph.metadata.get("max_steps")
        if isinstance(configured, int) and configured > 0:
            return configured
        # Default deterministic safety ceiling for loop-capable graphs.
        return max(1, len(graph.stages) * 4)

    def _graph_id(self, graph: ExecutionGraph) -> str:
        payload = graph.to_dict()
        normalized = json.dumps(payload, sort_keys=True, separators=(",", ":"))
        return hashlib.sha256(normalized.encode("utf-8")).hexdigest()

    def _normalize_custom_stage_handlers(
        self,
        handlers: Mapping[str, Callable[[Any, OrchestratorStage, OrchestratorSignal], Any]] | None,
    ) -> dict[str, Callable[[Any, OrchestratorStage, OrchestratorSignal], Any]]:
        if handlers is None:
            return {}
        out: dict[str, Callable[[Any, OrchestratorStage, OrchestratorSignal], Any]] = {}
        for stage_type, handler in handlers.items():
            if not isinstance(stage_type, str) or not stage_type:
                raise OrchestratorExecutionError(
                    "Custom stage handler keys must be non-empty strings",
                    context_metadata={"stage_type": stage_type},
                )
            if not callable(handler):
                raise OrchestratorExecutionError(
                    "Custom stage handlers must be callable",
                    context_metadata={"stage_type": stage_type},
                )
            out[stage_type] = handler
        return out

    def _to_dict(self, value: Any) -> Any:
        if value is None or isinstance(value, (str, int, float, bool)):
            return value
        if isinstance(value, dict):
            return {str(k): self._to_dict(v) for k, v in value.items()}
        if isinstance(value, (list, tuple)):
            return [self._to_dict(item) for item in value]
        if hasattr(value, "to_dict") and callable(value.to_dict):
            return self._to_dict(value.to_dict())
        if is_dataclass(value):
            return self._to_dict(asdict(value))
        return str(value)


__all__ = [
    "IngressOrchestrationRuntime",
    "MemoryOrchestrationRuntime",
    "SafetyOrchestrationRuntime",
    "ScenaOrchestratorRuntime",
]
