from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from chorais.execution.compat import coerce_runtime_registry_hub
from chorais.execution.hub import RuntimeRegistryHub
from chord.ir.types import (
    AssemblyIR,
    ClusterEffectiveIR,
    ClusterIR,
    EffectiveAssemblyIR,
    PersonaEffectiveIR,
    PersonaIR,
)
from chorais.runtime.assembly_executor import (
    AssemblyExecutionError,
    AssemblyExecutor,
    AssemblyResult,
)
from chorais.runtime.cluster_executor import (
    ClusterExecutionError,
    ClusterExecutor,
    ClusterResult,
)
from chorais.runtime.context import ExecutionContextBuilder
from chorais.runtime.diagnostics import capture_error, format_error
from chorais.runtime.errors import (
    ExecutionEngineContextError,
    ExecutionEngineDispatchError,
    ExecutionEngineError,
    context_snapshot_from_context,
)
from chorais.runtime.persona_executor import (
    PersonaExecutionError,
    PersonaExecutor,
    PersonaResult,
)
from chorais.runtime.scena_executor import ScenaExecutionResult, ScenaExecutor


@dataclass(slots=True)
class ExecutionEngine:
    """
    Unified runtime entrypoint for persona, cluster, and assembly execution.

    Responsibilities:
    - Build execution context via ExecutionContextBuilder.
    - Dispatch to the correct executor.
    - Normalize logs/metadata in deterministic order.
    - Wrap and surface engine-level typed errors.
    """

    provider_registry: Any
    context_builder: ExecutionContextBuilder = field(default_factory=ExecutionContextBuilder)
    registry_hub: RuntimeRegistryHub | None = None
    persona_executor: PersonaExecutor | None = None
    cluster_executor: ClusterExecutor | None = None
    assembly_executor: AssemblyExecutor | None = None
    scena_executor: ScenaExecutor | None = None

    def __post_init__(self) -> None:
        if self.registry_hub is None:
            self.registry_hub = coerce_runtime_registry_hub(self.provider_registry)
        if self.persona_executor is None:
            self.persona_executor = PersonaExecutor(self.registry_hub)
        if self.cluster_executor is None:
            self.cluster_executor = ClusterExecutor(self.persona_executor)
        if self.assembly_executor is None:
            self.assembly_executor = AssemblyExecutor(self.persona_executor, self.cluster_executor)
        if self.scena_executor is None:
            self.scena_executor = ScenaExecutor(self.registry_hub)

    def execute_scena(
        self,
        *,
        run_id: str | None = None,
        scena_spec: dict[str, Any] | None = None,
        initial_context: Any | None = None,
    ) -> ScenaExecutionResult:
        context_payload = initial_context or {}
        if run_id is not None:
            return self.scena_executor.execute_run_id(run_id, context_payload)
        if scena_spec is None:
            raise ExecutionEngineDispatchError("scena", "run_id or scena_spec is required")
        return self.scena_executor.execute_spec(scena_spec, context_payload)

    def execute_persona(
        self,
        persona_ir: PersonaIR | PersonaEffectiveIR,
        input_data: Any,
    ) -> PersonaResult:
        if not isinstance(persona_ir, (PersonaIR, PersonaEffectiveIR)):
            raise ExecutionEngineDispatchError("persona", "invalid persona IR type")
        context = self._build_context("persona", persona_ir, input_data)
        engine_logs: list[str] = []
        self._emit_log(context, engine_logs, "engine.dispatch.selected executor=persona")

        try:
            result = self.persona_executor.execute(persona_ir, input_data, context)
        except PersonaExecutionError as exc:
            self._emit_log(context, engine_logs, f"engine.error persona={exc}")
            diagnostics = capture_error(exc, context)
            self._emit_log(context, engine_logs, f"engine.error.diagnostics {format_error(exc)}")
            raise ExecutionEngineError(
                "persona",
                str(exc),
                cause=exc,
                metadata={
                    "error_type": type(exc).__name__,
                    "diagnostics": diagnostics,
                },
                context_snapshot=context_snapshot_from_context(context),
            ) from exc

        self._emit_provider_selection(context, engine_logs)
        self._emit_hook_activity(result.logs, context, engine_logs)
        self._attach_engine_logs(result.logs, engine_logs)
        self._attach_engine_metadata(context, "persona", "success")
        return result

    def execute_cluster(
        self,
        cluster_ir: ClusterIR | ClusterEffectiveIR,
        input_data: Any,
    ) -> ClusterResult:
        if not isinstance(cluster_ir, (ClusterIR, ClusterEffectiveIR)):
            raise ExecutionEngineDispatchError("cluster", "invalid cluster IR type")
        context = self._build_context("cluster", cluster_ir, input_data)
        engine_logs: list[str] = []
        self._emit_log(context, engine_logs, "engine.dispatch.selected executor=cluster")

        try:
            result = self.cluster_executor.execute(cluster_ir, input_data, context)
        except ClusterExecutionError as exc:
            self._emit_log(context, engine_logs, f"engine.error cluster={exc}")
            diagnostics = capture_error(exc, context)
            self._emit_log(context, engine_logs, f"engine.error.diagnostics {format_error(exc)}")
            raise ExecutionEngineError(
                "cluster",
                str(exc),
                cause=exc,
                metadata={
                    "error_type": type(exc).__name__,
                    "diagnostics": diagnostics,
                },
                context_snapshot=context_snapshot_from_context(context),
            ) from exc

        self._emit_provider_selection(context, engine_logs)
        selected = result.arbitration_metadata.get("selected_persona")
        self._emit_log(context, engine_logs, f"engine.arbitration.selected persona={selected}")
        self._emit_hook_activity(result.logs, context, engine_logs)
        self._attach_engine_logs(result.logs, engine_logs)
        self._attach_engine_metadata(context, "cluster", "success")
        return result

    def execute_assembly(
        self,
        assembly_ir: AssemblyIR | EffectiveAssemblyIR,
        input_data: Any,
    ) -> AssemblyResult:
        if not isinstance(assembly_ir, (AssemblyIR, EffectiveAssemblyIR)):
            raise ExecutionEngineDispatchError("assembly", "invalid assembly IR type")
        context = self._build_context("assembly", assembly_ir, input_data)
        engine_logs: list[str] = []
        self._emit_log(context, engine_logs, "engine.dispatch.selected executor=assembly")

        try:
            result = self.assembly_executor.execute(assembly_ir, input_data, context)
        except AssemblyExecutionError as exc:
            self._emit_log(context, engine_logs, f"engine.error assembly={exc}")
            diagnostics = capture_error(exc, context)
            self._emit_log(context, engine_logs, f"engine.error.diagnostics {format_error(exc)}")
            raise ExecutionEngineError(
                "assembly",
                str(exc),
                cause=exc,
                metadata={
                    "error_type": type(exc).__name__,
                    "diagnostics": diagnostics,
                },
                context_snapshot=context_snapshot_from_context(context),
            ) from exc

        self._emit_provider_selection(context, engine_logs)
        execution_order = result.graph_metadata.get("execution_order", [])
        self._emit_log(context, engine_logs, f"engine.graph.order {execution_order}")
        self._emit_hook_activity(result.logs, context, engine_logs)
        self._attach_engine_logs(result.logs, engine_logs)
        self._attach_engine_metadata(context, "assembly", "success")
        return result

    def _build_context(self, target: str, ir: Any, input_data: Any) -> Any:
        try:
            context = self.context_builder.from_ir(ir, input_data)
            if hasattr(context, "registry"):
                context.registry = self.registry_hub
            if hasattr(context, "registry_hub"):
                context.registry_hub = self.registry_hub
            provider_context = getattr(context, "provider_context", None)
            if provider_context is not None:
                provider_context.registry_hub = self.registry_hub
            metadata = getattr(context, "metadata", None)
            if isinstance(metadata, dict):
                metadata.setdefault("engine", {"target": target})
            return context
        except Exception as exc:
            raise ExecutionEngineContextError(
                target,
                f"context build failed: {exc}",
                cause=exc,
                context_snapshot=context_snapshot_from_context(input_data),
            ) from exc

    def _emit_provider_selection(self, context: Any, engine_logs: list[str]) -> None:
        metadata = getattr(context, "metadata", None)
        if isinstance(metadata, dict):
            runtime = metadata.get("runtime")
            if isinstance(runtime, dict):
                provider = runtime.get("provider")
                model = runtime.get("model")
                if isinstance(provider, str) and isinstance(model, str):
                    self._emit_log(
                        context,
                        engine_logs,
                        f"engine.provider.selected provider={provider} model={model}",
                    )

    def _emit_hook_activity(self, result_logs: list[str], context: Any, engine_logs: list[str]) -> None:
        if any(log == "persona.pre_safety.start" for log in result_logs):
            self._emit_log(context, engine_logs, "engine.safety.hooks.invoked")
        if any(log == "persona.memory.retrieve.start" for log in result_logs):
            self._emit_log(context, engine_logs, "engine.memory.hooks.invoked")

    def _attach_engine_logs(self, result_logs: list[str], engine_logs: list[str]) -> None:
        result_logs.extend(engine_logs)

    def _attach_engine_metadata(self, context: Any, target: str, status: str) -> None:
        metadata = getattr(context, "metadata", None)
        if not isinstance(metadata, dict):
            return
        metadata["engine"] = {
            "target": target,
            "status": status,
        }

    def _emit_log(self, context: Any, engine_logs: list[str], message: str) -> None:
        engine_logs.append(message)
        log_func = getattr(context, "log", None)
        if callable(log_func):
            log_func(level="INFO", message=message, source="ExecutionEngine", category="engine")


__all__ = [
    "ExecutionEngine",
    "ExecutionEngineContextError",
    "ExecutionEngineDispatchError",
    "ExecutionEngineError",
]
