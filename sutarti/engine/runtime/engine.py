from __future__ import annotations

from dataclasses import dataclass, field
import warnings
from typing import Any

from .config import EngineConfig
from .errors import (
    DelegationError,
    EngineBootstrapError,
    EngineCrossInstanceError,
    EngineLifecycleError,
    EngineRoutingError,
    EngineSafetyError,
    EngineVerificationError,
)
from .state import EngineState
from ..telemetry import OTELExporter, PrometheusExporter, TelemetryRuntime


@dataclass(slots=True)
class SutartiEngine:
    """Deterministic Sutarti engine bootstrap orchestrator."""

    config: EngineConfig = field(default_factory=EngineConfig)
    state: EngineState = field(default_factory=EngineState)
    telemetry: TelemetryRuntime = field(default_factory=TelemetryRuntime)

    def bootstrap(self) -> EngineState:
        self.init_engine()
        self.load_registry()
        self.load_communication()
        self.load_sync()
        self.load_substrate()
        self.load_execution()
        self.verify_engine()
        self.ready()
        return self.state

    def init_engine(self) -> EngineState:
        if self.state.phase not in {"created", "stopped"}:
            raise EngineLifecycleError(
                code="E-SUT-ENG-LIFECYCLE",
                message="cannot initialize engine from current phase",
                details={"phase": self.state.phase},
            )
        self.state = EngineState()
        self.state.mark_initialized()
        self.state.safety_runtime = self._load_safety_runtime()
        self.state.verification_hooks = self._build_verification_hooks()
        self.state.route_table = self._build_route_table()
        self.state.metadata.setdefault("lifecycle", "init")
        self.telemetry.configure(self.config.metadata)
        self._emit_telemetry(
            level="INFO",
            subsystem="engine",
            operation="init_engine",
            message="engine initialized",
            logical_time=self.state.lifecycle_clock,
            metadata={"phase": self.state.phase, "visibility": {"mode": "public", "exported": True}},
        )
        return self.state

    def load_registry(self) -> EngineState:
        self._ensure_phase({"init", "loaded"}, operation="load_registry")
        self._invoke_subsystem("registry", "load", {"phase": self.state.phase}, lambda: self._load_registry_hub())
        self.state.metadata["registry_loaded"] = True
        self._mark_loaded_phase()
        self._emit_telemetry(
            level="INFO",
            subsystem="registry",
            operation="load_registry",
            message="registry loaded",
            logical_time=self.state.lifecycle_clock,
            metadata={"phase": self.state.phase, "visibility": {"mode": "public", "exported": True}},
        )
        return self.state

    def load_substrate(self) -> EngineState:
        self._ensure_phase({"loaded"}, operation="load_substrate")
        if self.state.registry_hub is None or self.state.communication_runtime is None:
            raise EngineBootstrapError(
                code="E-SUT-ENG-WIRING-SUBSTRATE",
                message="registry and communication must be loaded before substrate",
            )
        self._invoke_subsystem("substrate", "load", {"phase": self.state.phase}, lambda: self._load_substrate_runtime())
        self.state.metadata["substrate_loaded"] = True
        self._mark_loaded_phase()
        self._emit_telemetry(
            level="INFO",
            subsystem="substrate",
            operation="load_substrate",
            message="substrate loaded",
            logical_time=self.state.lifecycle_clock,
            metadata={"phase": self.state.phase, "visibility": {"mode": "public", "exported": True}},
        )
        return self.state

    def load_execution(self) -> EngineState:
        self._ensure_phase({"loaded"}, operation="load_execution")
        if self.state.substrate_runtime is None or self.state.sync_runtime is None:
            raise EngineBootstrapError(
                code="E-SUT-ENG-WIRING-EXECUTION",
                message="substrate and sync must be loaded before execution",
            )
        self._invoke_subsystem("execution", "load", {"phase": self.state.phase}, lambda: self._load_execution_runtime())
        self.state.persona_registry = self._load_persona_registry()
        self.state.persona_memory = self._load_persona_memory()
        self.state.scena_registry = self._load_scena_registry()
        self.state.scena_graph_builder = self._load_scena_graph_builder()
        self.state.scena_transition_engine = self._load_scena_transition_engine()
        self.state.persona_scena_runtime = self._load_persona_scena_runtime()
        self.state.scena_ir_runtime = self._load_scena_ir_runtime()
        self.state.cluster_registry = self._load_cluster_registry()
        self.state.cluster_execution_runtime = self._load_cluster_execution_runtime()
        self.state.cluster_adapter = self._load_cluster_adapter()
        self.state.ir_transform_runtime = self._load_ir_transform_runtime()
        self.state.ir_registry = self._load_ir_registry()
        self.state.ir_scena_mapper = self._load_ir_scena_mapper()
        self.state.ir_persona_mapper = self._load_ir_persona_mapper()
        self.state.ir_execution_mapper = self._load_ir_execution_mapper()
        self.state.scena_adapter = self._load_scena_adapter()
        self.state.persona_adapter = self._load_persona_adapter()
        self.state.metadata["execution_loaded"] = True
        self.state.metadata["persona_loaded"] = True
        self.state.metadata["persona_memory_loaded"] = True
        self.state.metadata["scena_loaded"] = True
        self.state.metadata["scena_graph_loaded"] = True
        self.state.metadata["cluster_loaded"] = True
        self.state.metadata["ir_loaded"] = True
        self._mark_loaded_phase()
        self._emit_telemetry(
            level="INFO",
            subsystem="execution",
            operation="load_execution",
            message="execution loaded",
            logical_time=self.state.lifecycle_clock,
            metadata={"phase": self.state.phase, "visibility": {"mode": "public", "exported": True}},
        )
        return self.state

    def load_sync(self) -> EngineState:
        self._ensure_phase({"loaded"}, operation="load_sync")
        if self.state.registry_hub is None or self.state.communication_runtime is None:
            raise EngineBootstrapError(
                code="E-SUT-ENG-WIRING-SYNC",
                message="registry and communication must be loaded before sync",
            )
        self._invoke_subsystem("sync", "load", {"phase": self.state.phase}, lambda: self._load_sync_runtime())
        self.state.metadata["sync_loaded"] = True
        self._mark_loaded_phase()
        self._emit_telemetry(
            level="INFO",
            subsystem="sync",
            operation="load_sync",
            message="sync loaded",
            logical_time=self.state.lifecycle_clock,
            metadata={"phase": self.state.phase, "visibility": {"mode": "public", "exported": True}},
        )
        return self.state

    def load_communication(self) -> EngineState:
        self._ensure_phase({"loaded"}, operation="load_communication")
        self._invoke_subsystem("communication", "load", {"phase": self.state.phase}, lambda: self._load_communication_runtime())
        self.state.metadata["communication_loaded"] = True
        self._mark_loaded_phase()
        self._emit_telemetry(
            level="INFO",
            subsystem="communication",
            operation="load_communication",
            message="communication loaded",
            logical_time=self.state.lifecycle_clock,
            metadata={"phase": self.state.phase, "visibility": {"mode": "public", "exported": True}},
        )
        return self.state

    def verify_engine(self) -> EngineState:
        self._ensure_phase({"loaded", "verified", "ready", "started"}, operation="verify_engine")
        self._verify_wiring()
        self._verify_safety_runtime()
        self._verify_verification_hooks()
        self._invoke_subsystem(
            "communication",
            "verify",
            {"phase": self.state.phase},
            lambda: self.state.communication_runtime["verifier"].verify_envelope(
                self.state.communication_runtime["signer"].sign_envelope(
                    self.state.communication_runtime["envelope"],
                    require_signature=False,
                    signer_id="sutarti.engine.communication",
                ),
                require_signature=False,
            ),
        )
        self._invoke_subsystem("registry", "verify", {"phase": self.state.phase}, lambda: self.state.registry_hub.verify({"phase": "engine_verify"}))
        self._invoke_subsystem("sync", "verify", {"phase": self.state.phase}, lambda: self.state.sync_runtime.register_verification_hook("pre", lambda _: None))
        self._invoke_subsystem(
            "substrate",
            "verify",
            {"phase": self.state.phase},
            lambda: self.state.substrate_runtime["tool_runtime"].register_verification_hook("pre", lambda _: None),
        )
        self._invoke_subsystem(
            "execution",
            "verify",
            {"phase": self.state.phase},
            lambda: self.state.execution_runtime.register_verification_hook("pre", lambda _: None),
        )
        self.state.mark_verified()
        self.state.metadata["lifecycle"] = "verify"
        self._emit_telemetry(
            level="INFO",
            subsystem="engine",
            operation="verify_engine",
            message="engine verification completed",
            logical_time=self.state.lifecycle_clock,
            metadata={"phase": self.state.phase, "visibility": {"mode": "public", "exported": True}},
        )
        return self.state

    def ready(self) -> EngineState:
        self._ensure_phase({"verified", "loaded"}, operation="ready")
        if self.state.phase == "loaded":
            self.verify_engine()
        self.state.mark_ready()
        self.state.metadata["lifecycle"] = "ready"
        self._emit_telemetry(
            level="INFO",
            subsystem="engine",
            operation="ready",
            message="engine ready",
            logical_time=self.state.lifecycle_clock,
            metadata={"phase": self.state.phase, "visibility": {"mode": "public", "exported": True}},
        )
        return self.state

    def route(
        self,
        route_name: str,
        payload: Any,
        *,
        logical_time: int = 0,
        source_instance: str | None = None,
        target_instance: str | None = None,
    ) -> Any:
        self._ensure_phase({"ready", "started"}, operation="route")
        route_table = self._build_route_table()
        if route_name not in route_table:
            raise EngineRoutingError(
                code="E-SUT-ENG-ROUTE-UNKNOWN",
                message="unknown route name",
                details={"route_name": route_name},
            )

        source = source_instance or self.state.registry_hub.local_instance_id
        span = self.telemetry.start_span(
            name=f"engine.route.{route_name}",
            subsystem="engine",
            operation="route",
            logical_time=int(logical_time),
            attributes={"route_name": route_name, "target_instance": target_instance or ""},
        )
        context = {
            "route_name": route_name,
            "source_instance": source,
            "target_instance": target_instance,
            "logical_time": logical_time,
        }
        self._run_global_safety("pre", route_table[route_name], context)
        self._run_global_verification("pre", route_table[route_name], context)

        result = {
            "cluster_execution": lambda: self._route_cluster_execution(payload, source=source, logical_time=logical_time),
            "ir_to_execution": lambda: self._route_ir_to_execution(payload, source=source, logical_time=logical_time),
            "ir_transform_execution": lambda: self._route_ir_transform_execution(payload, source=source, logical_time=logical_time),
            "scena_to_ir_execution": lambda: self._route_scena_to_ir_execution(payload, source=source, logical_time=logical_time),
            "ir_to_scena_execution": lambda: self._route_ir_to_scena_execution(payload, source=source, logical_time=logical_time),
            "persona_to_scena_execution": lambda: self._route_persona_to_scena_execution(payload, source=source, logical_time=logical_time),
            "scena_to_persona_execution": lambda: self._route_scena_to_persona_execution(payload, source=source, logical_time=logical_time),
            "registry_to_sync": lambda: self._route_registry_to_sync(payload, source=source, target=target_instance, logical_time=logical_time),
            "sync_to_registry": lambda: self._route_sync_to_registry(payload),
            "sync_to_communication": lambda: self._route_sync_to_communication(payload, logical_time=logical_time),
            "communication_to_sync": lambda: self._route_communication_to_sync(payload),
            "execution_to_substrate": lambda: self._route_execution_to_substrate(payload, source=source, logical_time=logical_time),
            "execution_to_registry": lambda: self._route_execution_to_registry(payload, source=source, logical_time=logical_time),
            "execution_to_communication": lambda: self._route_execution_to_communication(payload, source=source, logical_time=logical_time),
            "substrate_to_registry": lambda: self._route_substrate_to_registry(payload),
            "substrate_to_communication": lambda: self._route_substrate_to_communication(payload, logical_time=logical_time),
        }[route_name]()

        context["result"] = result
        self._run_global_verification("post", route_table[route_name], context)
        self._run_global_safety("post", route_table[route_name], context)
        if isinstance(span, dict) and "span_id" in span:
            self.telemetry.end_span(
                span_id=str(span["span_id"]),
                logical_time=int(logical_time),
                attributes={"status": "ok"},
            )
        self._emit_telemetry(
            level="INFO",
            subsystem="engine",
            operation="route",
            message="engine route executed",
            logical_time=int(logical_time),
            metadata={"route_name": route_name, "source_instance": source, "visibility": {"mode": "public", "exported": True}},
        )
        return result

    def route_cross_instance(
        self,
        route_name: str,
        payload: Any,
        *,
        remote_instance_id: str,
        remote_version: str,
        logical_time: int = 0,
        expected_signer_id: str | None = None,
    ) -> Any:
        self._ensure_phase({"ready", "started"}, operation="route_cross_instance")
        self._verify_remote_identity(remote_instance_id)
        self._verify_remote_version(remote_version)
        self._emit_telemetry(
            level="INFO",
            subsystem="engine",
            operation="route_cross_instance",
            message="cross-instance route invoked",
            logical_time=int(logical_time),
            metadata={
                "route_name": route_name,
                "remote_instance_id": remote_instance_id,
                "remote_version": remote_version,
                "visibility": {"mode": "public", "exported": True},
            },
        )

        if route_name == "remote_registry_sync":
            return self.route("sync_to_registry", payload, logical_time=logical_time, source_instance=remote_instance_id)
        if route_name == "remote_execution_envelope":
            if not isinstance(payload, dict) or "local_envelope" not in payload or "remote_claim" not in payload:
                raise EngineCrossInstanceError(
                    code="E-SUT-ENG-XI-ROUTE",
                    message="remote execution route payload is malformed",
                )
            self.state.execution_runtime.verify_cross_instance_claim(payload["local_envelope"], payload["remote_claim"])
            return {"status": "accepted"}
        if route_name == "remote_substrate_access":
            if not isinstance(payload, dict):
                raise EngineCrossInstanceError(
                    code="E-SUT-ENG-XI-ROUTE",
                    message="remote substrate payload must be a mapping",
                )
            substrate_type = str(payload.get("substrate_type", "tool"))
            runtime_key = "tool_runtime" if substrate_type == "tool" else "memory_runtime"
            runtime = self.state.substrate_runtime.get(runtime_key)
            if runtime_key == "tool_runtime":
                return runtime.resolve(
                    str(payload.get("substrate_id", "")),
                    requester_instance=remote_instance_id,
                    requested_version=payload.get("requested_version"),
                    required_capability=payload.get("required_capability"),
                    cross_instance_reference=payload.get("cross_instance_reference"),
                    allow_private=False,
                )
            return runtime.resolve(
                str(payload.get("substrate_id", "")),
                requester_instance=remote_instance_id,
                access_mode=str(payload.get("access_mode", "read")),
                requested_version=payload.get("requested_version"),
                cross_instance_reference=payload.get("cross_instance_reference"),
                allow_private=False,
            )
        if route_name == "remote_communication_envelope":
            verifier = self.state.communication_runtime["verifier"]
            return verifier.verify_envelope(
                payload,
                require_signature=True,
                expected_signer_id=expected_signer_id,
            ).to_dict()

        raise EngineCrossInstanceError(
            code="E-SUT-ENG-XI-ROUTE",
            message="unsupported cross-instance route",
            details={"route_name": route_name},
        )

    def start(self) -> EngineState:
        if self.state.phase not in {"ready", "stopped"}:
            raise EngineLifecycleError(
                code="E-SUT-ENG-LIFECYCLE",
                message="cannot start from phase",
                details={"phase": self.state.phase},
            )
        self.state.mark_started()
        self._emit_telemetry(
            level="INFO",
            subsystem="engine",
            operation="start",
            message="engine started",
            logical_time=self.state.lifecycle_clock,
            metadata={"phase": self.state.phase, "visibility": {"mode": "public", "exported": True}},
        )
        return self.state

    def stop(self) -> EngineState:
        if self.state.phase not in {"started", "ready", "loaded", "verified"}:
            raise EngineLifecycleError(
                code="E-SUT-ENG-LIFECYCLE",
                message="cannot stop from phase",
                details={"phase": self.state.phase},
            )
        self.state.mark_stopped()
        self._emit_telemetry(
            level="INFO",
            subsystem="engine",
            operation="stop",
            message="engine stopped",
            logical_time=self.state.lifecycle_clock,
            metadata={"phase": self.state.phase, "visibility": {"mode": "public", "exported": True}},
        )
        return self.state

    def reset(self) -> EngineState:
        self.state = EngineState()
        self._emit_telemetry(
            level="INFO",
            subsystem="engine",
            operation="reset",
            message="engine reset",
            logical_time=0,
            metadata={"phase": self.state.phase, "visibility": {"mode": "public", "exported": True}},
        )
        return self.state

    def export_telemetry_otlp(self, transport: Any | None = None) -> dict[str, Any]:
        exporter = OTELExporter(transport=transport)
        return exporter.export(
            logs=list(self.telemetry.logger.events),
            metrics=self.telemetry.metrics.snapshot(),
            spans=list(self.telemetry.tracer.completed_spans),
        )

    def export_telemetry_metrics(self, mode: str = "prometheus", *, allow_distributed: bool = False) -> str:
        exporter = PrometheusExporter(enable_distributed_exposure=allow_distributed)
        return exporter.render_text(self.telemetry.metrics.snapshot(), mode=mode)

    def _ensure_phase(self, allowed: set[str], *, operation: str) -> None:
        if self.state.phase not in allowed:
            raise EngineLifecycleError(
                code="E-SUT-ENG-LIFECYCLE",
                message="invalid lifecycle transition",
                details={"operation": operation, "phase": self.state.phase, "allowed": sorted(allowed)},
            )

    def _mark_loaded_phase(self) -> None:
        if self.state.phase != "loaded":
            self.state.mark_loaded()

    def _verify_wiring(self) -> None:
        required = {
            "registry_hub": self.state.registry_hub,
            "communication_runtime": self.state.communication_runtime,
            "sync_runtime": self.state.sync_runtime,
            "substrate_runtime": self.state.substrate_runtime,
            "execution_runtime": self.state.execution_runtime,
        }
        missing = [name for name, value in required.items() if value is None]
        if missing:
            raise EngineBootstrapError(
                code="E-SUT-ENG-WIRING-MISSING",
                message="engine wiring incomplete",
                details={"missing": sorted(missing)},
            )

    def _verify_safety_runtime(self) -> None:
        expected = {"registry", "communication", "sync", "substrate", "execution", "global"}
        safety_runtime = self.state.safety_runtime or {}
        present = set(safety_runtime.keys()) if isinstance(safety_runtime, dict) else set()
        if present != expected:
            raise EngineSafetyError(
                code="E-SUT-ENG-WIRING-SAFETY",
                message="global safety runtime is incomplete",
                details={"expected": sorted(expected), "present": sorted(present)},
            )

    def _verify_verification_hooks(self) -> None:
        expected_keys = {"registry", "communication", "sync", "substrate", "execution", "global"}
        hooks = self.state.verification_hooks
        present = set(hooks.keys()) if isinstance(hooks, dict) else set()
        if present != expected_keys:
            raise EngineVerificationError(
                code="E-SUT-ENG-WIRING-VERIFY",
                message="global verification hooks are incomplete",
                details={"expected": sorted(expected_keys), "present": sorted(present)},
            )
        for key in sorted(expected_keys):
            bucket = hooks.get(key, [])
            if not isinstance(bucket, list) or len(bucket) < 2:
                raise EngineVerificationError(
                    code="E-SUT-ENG-WIRING-VERIFY",
                    message="verification hook phases are incomplete",
                    details={"subsystem": key},
                )

    def _build_route_table(self) -> dict[str, str]:
        return {
            "cluster_execution": "execution",
            "communication_to_sync": "sync",
            "ir_transform_execution": "execution",
            "ir_to_execution": "execution",
            "scena_to_ir_execution": "execution",
            "ir_to_scena_execution": "execution",
            "persona_to_scena_execution": "execution",
            "scena_to_persona_execution": "execution",
            "execution_to_communication": "execution",
            "execution_to_registry": "execution",
            "execution_to_substrate": "execution",
            "registry_to_sync": "registry",
            "substrate_to_communication": "substrate",
            "substrate_to_registry": "substrate",
            "sync_to_communication": "sync",
            "sync_to_registry": "sync",
        }

    def _invoke_subsystem(self, subsystem: str, operation: str, context: dict[str, Any], loader: Any) -> Any:
        merged_context = {"subsystem": subsystem, "operation": operation, **dict(context)}
        self._run_global_safety("pre", subsystem, merged_context)
        self._run_global_verification("pre", subsystem, merged_context)
        try:
            result = loader()
        except Exception as exc:
            raise EngineRoutingError(
                code="E-SUT-ENG-WIRING-ROUTE",
                message="subsystem operation failed",
                details={"subsystem": subsystem, "operation": operation, "error": str(exc)},
            ) from exc
        merged_context["result"] = result
        self._run_global_verification("post", subsystem, merged_context)
        self._run_global_safety("post", subsystem, merged_context)

        if operation == "load":
            if subsystem == "registry":
                self.state.registry_hub = result
            elif subsystem == "communication":
                self.state.communication_runtime = result
            elif subsystem == "sync":
                self.state.sync_runtime = result
            elif subsystem == "substrate":
                self.state.substrate_runtime = result
            elif subsystem == "execution":
                self.state.execution_runtime = result
        return result

    def _run_global_safety(self, phase: str, subsystem: str, context: dict[str, Any]) -> None:
        runtime = self.state.safety_runtime or {}
        global_hook = runtime.get("global")
        subsystem_hook = runtime.get(subsystem)
        hooks = [global_hook, subsystem_hook]
        for hook in hooks:
            if hook is None:
                continue
            try:
                hook({"phase": phase, **context})
            except Exception as exc:
                self._emit_telemetry(
                    level="ERROR",
                    subsystem="engine",
                    operation="global_safety",
                    message="global safety rejected operation",
                    logical_time=int(context.get("logical_time", 0)),
                    metadata={"phase": phase, "subsystem": subsystem, "error": str(exc), "visibility": {"mode": "public", "exported": True}},
                )
                raise EngineSafetyError(
                    code="E-SUT-ENG-SAFETY",
                    message="global safety enforcement rejected operation",
                    details={"phase": phase, "subsystem": subsystem, "error": str(exc)},
                ) from exc

    def _run_global_verification(self, phase: str, subsystem: str, context: dict[str, Any]) -> None:
        hooks = self.state.verification_hooks or {}
        global_hooks = hooks.get("global", [])
        subsystem_hooks = hooks.get(subsystem, [])
        target_index = 0 if phase == "pre" else 1
        to_run: list[Any] = []
        if len(global_hooks) > target_index:
            to_run.append(global_hooks[target_index])
        if len(subsystem_hooks) > target_index:
            to_run.append(subsystem_hooks[target_index])
        for hook in to_run:
            try:
                hook({"phase": phase, **context})
            except Exception as exc:
                self._emit_telemetry(
                    level="ERROR",
                    subsystem="engine",
                    operation="global_verification",
                    message="global verification rejected operation",
                    logical_time=int(context.get("logical_time", 0)),
                    metadata={"phase": phase, "subsystem": subsystem, "error": str(exc), "visibility": {"mode": "public", "exported": True}},
                )
                raise EngineVerificationError(
                    code="E-SUT-ENG-VERIFY",
                    message="global verification rejected operation",
                    details={"phase": phase, "subsystem": subsystem, "error": str(exc)},
                ) from exc

    def _verify_remote_identity(self, remote_instance_id: str) -> None:
        if not remote_instance_id:
            raise EngineCrossInstanceError(
                code="E-SUT-ENG-XI-IDENTITY",
                message="remote instance identity is required",
            )

    def _verify_remote_version(self, remote_version: str) -> None:
        if not isinstance(remote_version, str) or len(remote_version.split(".")) < 2:
            raise EngineCrossInstanceError(
                code="E-SUT-ENG-XI-VERSION",
                message="remote version is invalid",
                details={"remote_version": remote_version},
            )

    def _route_registry_to_sync(
        self,
        payload: Any,
        *,
        source: str,
        target: str | None,
        logical_time: int,
    ) -> Any:
        if not isinstance(payload, dict):
            raise EngineRoutingError(
                code="E-SUT-ENG-ROUTE-MALFORMED",
                message="registry_to_sync payload must be a mapping",
            )
        family = str(payload.get("family", "workspace"))
        entries = list(payload.get("entries", []))
        return self.state.sync_runtime.push_explicit(
            source,
            family,
            entries,
            target=target,
            logical_time=logical_time,
            include_checkpoint=bool(payload.get("include_checkpoint", False)),
        )

    def _route_sync_to_registry(self, payload: Any) -> Any:
        if not isinstance(payload, list):
            raise EngineRoutingError(
                code="E-SUT-ENG-ROUTE-MALFORMED",
                message="sync_to_registry payload must be list of messages",
            )
        return self.state.sync_runtime.dispatch(payload)

    def _route_sync_to_communication(self, payload: Any, *, logical_time: int) -> Any:
        from ..communication.envelope import CommunicationEnvelope

        message = payload
        if hasattr(message, "to_registry_payload"):
            payload_data = message.to_registry_payload()
        elif isinstance(payload, dict):
            payload_data = payload
        else:
            raise EngineRoutingError(
                code="E-SUT-ENG-ROUTE-MALFORMED",
                message="sync_to_communication payload is invalid",
            )
        envelope = CommunicationEnvelope.build(
            payload=payload_data,
            metadata={
                "visibility": {"mode": "public", "exported": True},
                "transport": {"channel": "sync", "kind": "local"},
            },
            provenance={"source_instance": str(payload_data.get("source", "local")), "source_component": "sync"},
            timing_metadata={"logical_time": logical_time},
            safety_metadata={"enforcement_profile": "integration", "privacy_mode": "public"},
        )
        signed = self.state.communication_runtime["signer"].sign_envelope(
            envelope,
            require_signature=True,
            signer_id="sutarti.engine.sync",
        )
        self.state.communication_runtime["verifier"].verify_envelope(
            signed,
            require_signature=True,
            expected_signer_id="sutarti.engine.sync",
        )
        return self.state.communication_runtime["transport"].send(signed)

    def _route_communication_to_sync(self, payload: Any) -> Any:
        from ..communication.envelope import CommunicationEnvelope
        from ..sync.sync_messages import SyncMessage

        verifier = self.state.communication_runtime["verifier"]
        envelope = verifier.verify_envelope(payload, require_signature=True)
        if not isinstance(envelope, CommunicationEnvelope):
            raise EngineRoutingError(
                code="E-SUT-ENG-ROUTE-MALFORMED",
                message="communication_to_sync envelope is invalid",
            )
        body = envelope.payload
        if not isinstance(body, dict):
            raise EngineRoutingError(
                code="E-SUT-ENG-ROUTE-MALFORMED",
                message="communication payload must be a mapping",
            )
        message = SyncMessage(
            mode=str(body.get("mode", "push")),
            message_type=str(body.get("message_type", "registry_delta")),
            source=str(body.get("source", envelope.provenance.get("source_instance", "local"))),
            target=body.get("target"),
            family=str(body.get("family", "workspace")),
            entries=list(body.get("entries", [])),
            registry_id=str(body.get("registry_id", "")),
            payload=dict(body.get("payload", {})),
            provenance=dict(body.get("metadata", {}).get("provenance", {})),
            timing_metadata=dict(body.get("metadata", {}).get("timing_metadata", {})),
            metadata=dict(body.get("metadata", {})),
        ).canonicalize().sign()
        return self.state.sync_runtime.dispatch([message])

    def _route_execution_to_substrate(self, payload: Any, *, source: str, logical_time: int) -> Any:
        return self._execute_persona_aware(payload, logical_time=logical_time, requester_instance=source)

    def _route_cluster_execution(self, payload: Any, *, source: str, logical_time: int) -> Any:
        return self._execute_persona_aware(payload, logical_time=logical_time, requester_instance=source)

    def _route_ir_to_execution(self, payload: Any, *, source: str, logical_time: int) -> Any:
        return self._execute_persona_aware(payload, logical_time=logical_time, requester_instance=source)

    def _route_scena_to_ir_execution(self, payload: Any, *, source: str, logical_time: int) -> Any:
        return self._execute_persona_aware(payload, logical_time=logical_time, requester_instance=source)

    def _route_ir_to_scena_execution(self, payload: Any, *, source: str, logical_time: int) -> Any:
        return self._execute_persona_aware(payload, logical_time=logical_time, requester_instance=source)

    def _route_persona_to_scena_execution(self, payload: Any, *, source: str, logical_time: int) -> Any:
        return self._execute_persona_aware(payload, logical_time=logical_time, requester_instance=source)

    def _route_scena_to_persona_execution(self, payload: Any, *, source: str, logical_time: int) -> Any:
        body = dict(payload) if isinstance(payload, dict) else {}
        if not str(body.get("persona_id", "")).strip() and not str(body.get("scena_persona_id", "")).strip():
            scena_id = str(body.get("scena_id", "")).strip()
            if scena_id and self.state.scena_registry is not None:
                contract = self.state.scena_registry.lookup(scena_id)
                persona_ids = sorted(
                    str(node.canonical_projection().get("node_metadata", {}).get("persona_id", "")).strip()
                    for node in contract.scena_nodes
                    if node.node_type == "persona_invoke"
                    and str(node.canonical_projection().get("node_metadata", {}).get("persona_id", "")).strip()
                )
                if persona_ids:
                    body["scena_persona_id"] = persona_ids[0]
        body.pop("persona_id", None)
        return self._execute_persona_aware(body, logical_time=logical_time, requester_instance=source)

    def _route_ir_transform_execution(self, payload: Any, *, source: str, logical_time: int) -> Any:
        if not isinstance(payload, dict):
            raise EngineRoutingError(
                code="E-SUT-ENG-ROUTE-MALFORMED",
                message="ir_transform_execution payload must be a mapping",
            )
        ir_id = str(payload.get("ir_id", "")).strip()
        if not ir_id:
            raise EngineRoutingError(
                code="E-SUT-ENG-ROUTE-MALFORMED",
                message="ir_transform_execution requires ir_id",
            )
        if self.state.ir_registry is None or self.state.ir_transform_runtime is None:
            raise EngineBootstrapError(
                code="E-SUT-ENG-WIRING-EXECUTION",
                message="ir transform runtime is not loaded",
            )
        contract = self.state.ir_registry.lookup(ir_id)
        transformed, report = self.state.ir_transform_runtime.apply_to_contract(contract)
        return {
            "ir_id": transformed.ir_id,
            "ir_hash": transformed.ir_hash,
            "ir_contract": transformed.canonical_projection(),
            "ir_transform": report.to_dict(),
        }

    def _route_execution_to_registry(self, payload: Any, *, source: str, logical_time: int) -> Any:
        return self._execute_persona_aware(payload, registry_hub=self.state.registry_hub, logical_time=logical_time, requester_instance=source)

    def _route_execution_to_communication(self, payload: Any, *, source: str, logical_time: int) -> Any:
        from ..communication.envelope import CommunicationEnvelope

        execution_result = self._execute_persona_aware(payload, logical_time=logical_time, requester_instance=source)
        envelope = CommunicationEnvelope.build(
            payload=execution_result["envelope"],
            metadata={
                "visibility": {"mode": "public", "exported": True},
                "transport": {"channel": "execution", "kind": "local"},
            },
            provenance={"source_instance": source, "source_component": "execution"},
            timing_metadata={"logical_time": logical_time},
            safety_metadata={"enforcement_profile": "integration", "privacy_mode": "public"},
        )
        signed = self.state.communication_runtime["signer"].sign_envelope(
            envelope,
            require_signature=True,
            signer_id="sutarti.engine.execution",
        )
        self.state.communication_runtime["verifier"].verify_envelope(
            signed,
            require_signature=True,
            expected_signer_id="sutarti.engine.execution",
        )
        sent = self.state.communication_runtime["transport"].send(signed)
        return {
            "execution": execution_result,
            "communication_envelope": sent,
        }

    def _route_substrate_to_registry(self, payload: Any) -> Any:
        if not isinstance(payload, dict):
            raise EngineRoutingError(
                code="E-SUT-ENG-ROUTE-MALFORMED",
                message="substrate_to_registry payload must be a mapping",
            )
        family = str(payload.get("family", "workspace"))
        entry_id = str(payload.get("entry_id", ""))
        if not entry_id:
            raise EngineRoutingError(
                code="E-SUT-ENG-ROUTE-MALFORMED",
                message="entry_id is required for substrate_to_registry route",
            )
        resolution = self.state.registry_hub.lookup(
            family,
            entry_id,
            requester_instance=self.state.registry_hub.local_instance_id,
            allow_private=True,
        )
        resolved = resolution.get("resolved", {}) if isinstance(resolution, dict) else {}
        if not isinstance(resolved, dict):
            return resolution
        return {
            "registry_id": str(resolved.get("registry_id", entry_id)),
            "registry_version": str(resolved.get("registry_version", resolved.get("version", ""))),
            "instance_id": str(resolved.get("instance_id", self.state.registry_hub.local_instance_id)),
            "metadata": dict(resolved.get("metadata", {})) if isinstance(resolved.get("metadata", {}), dict) else {},
            "resolution": resolution,
        }

    def _route_substrate_to_communication(self, payload: Any, *, logical_time: int) -> Any:
        from ..communication.envelope import CommunicationEnvelope

        if not isinstance(payload, dict):
            raise EngineRoutingError(
                code="E-SUT-ENG-ROUTE-MALFORMED",
                message="substrate_to_communication payload must be a mapping",
            )
        substrate_type = str(payload.get("substrate_type", "tool"))
        substrate_id = str(payload.get("substrate_id", ""))
        if substrate_type == "tool":
            resolved = self.state.substrate_runtime["tool_runtime"].resolve(
                substrate_id,
                requester_instance=self.state.registry_hub.local_instance_id,
                allow_private=True,
            )
        else:
            resolved = self.state.substrate_runtime["memory_runtime"].resolve(
                substrate_id,
                requester_instance=self.state.registry_hub.local_instance_id,
                access_mode=str(payload.get("access_mode", "read")),
                allow_private=True,
            )
        envelope = CommunicationEnvelope.build(
            payload=resolved,
            metadata={
                "visibility": {"mode": "public", "exported": True},
                "transport": {"channel": "substrate", "kind": "local"},
            },
            provenance={"source_instance": self.state.registry_hub.local_instance_id, "source_component": "substrate"},
            timing_metadata={"logical_time": logical_time},
            safety_metadata={"enforcement_profile": "integration", "privacy_mode": "public"},
        )
        signed = self.state.communication_runtime["signer"].sign_envelope(
            envelope,
            require_signature=True,
            signer_id="sutarti.engine.substrate",
        )
        self.state.communication_runtime["verifier"].verify_envelope(
            signed,
            require_signature=True,
            expected_signer_id="sutarti.engine.substrate",
        )
        return self.state.communication_runtime["transport"].send(signed)

    def _load_registry_hub(self) -> Any:
        self.state.chorais_runtime_hub = self._load_chorais_runtime_hub()
        from ..registry.hub import RegistryHubRuntime

        return RegistryHubRuntime(
            chorais_runtime_hub=self.state.chorais_runtime_hub,
            delegation_mode=self._delegation_mode(),
            telemetry=self.telemetry,
        )

    def _load_communication_runtime(self) -> Any:
        from ..communication.envelope import CommunicationEnvelope
        from ..communication.serializer import CanonicalSerializer
        from ..communication.signer import CanonicalSigner
        from ..communication.transport import LoopbackTransport
        from ..communication.verifier import CanonicalVerifier

        return {
            "envelope": CommunicationEnvelope.build(payload={}, metadata={}, provenance=None),
            "serializer": CanonicalSerializer(),
            "signer": CanonicalSigner(),
            "transport": LoopbackTransport(),
            "verifier": CanonicalVerifier(),
        }

    def _load_sync_runtime(self) -> Any:
        from ..communication.signer import CanonicalSigner
        from ..communication.transport import LoopbackTransport
        from ..communication.verifier import CanonicalVerifier
        from ..sync.sync_engine import SyncEngineRuntime

        communication = self.state.communication_runtime or {}
        return SyncEngineRuntime(
            hub=self.state.registry_hub,
            transport=communication.get("transport") or LoopbackTransport(),
            signer=communication.get("signer") or CanonicalSigner(),
            verifier=communication.get("verifier") or CanonicalVerifier(),
        )

    def _load_substrate_runtime(self) -> Any:
        from ..substrate.compatibility import CompatibilityChecker
        from ..substrate.memory_runtime import MemoryRuntime
        from ..substrate.substrate_state import SubstrateState
        from ..substrate.tool_runtime import ToolRuntime

        communication = self.state.communication_runtime or {}
        compatibility = CompatibilityChecker()
        return {
            "state": SubstrateState(),
            "tool_runtime": ToolRuntime(
                local_instance_id=self.state.registry_hub.local_instance_id,
                registry_hub=self.state.registry_hub,
                compatibility=compatibility,
            ),
            "memory_runtime": MemoryRuntime(
                local_instance_id=self.state.registry_hub.local_instance_id,
                registry_hub=self.state.registry_hub,
                compatibility=compatibility,
            ),
            "compatibility": compatibility,
            "communication": {
                "signer": communication.get("signer"),
                "verifier": communication.get("verifier"),
                "transport": communication.get("transport"),
            },
        }

    def _load_execution_runtime(self) -> Any:
        from ..communication.signer import CanonicalSigner
        from ..communication.verifier import CanonicalVerifier
        from ..execution.envelope_builder import ExecutionEnvelopeBuilder
        from ..execution.executor import ExecutorRuntime

        communication = self.state.communication_runtime or {}
        self.state.chorais_execution_engine = self._load_chorais_execution_engine()
        return ExecutorRuntime(
            local_instance_id=self.state.registry_hub.local_instance_id,
            registry_hub=self.state.registry_hub,
            substrate_runtime=self.state.substrate_runtime,
            sync_runtime=self.state.sync_runtime,
            communication_runtime=communication,
            signer=communication.get("signer") or CanonicalSigner(),
            verifier=communication.get("verifier") or CanonicalVerifier(),
            envelope_builder=ExecutionEnvelopeBuilder(
                delegation_mode=self._delegation_mode(),
                telemetry=self.telemetry,
            ),
            chorais_runtime_hub=self.state.chorais_runtime_hub,
            chorais_execution_engine=self.state.chorais_execution_engine,
            delegation_mode=self._delegation_mode(),
        )

    def _load_chorais_runtime_hub(self) -> Any:
        from chorais.cluster.registry import ClusterRegistry
        from chorais.execution.hub import RuntimeRegistryHub
        from chorais.governor.registry import GovernorRegistry
        from chorais.ingress.registry import IngressRegistry
        from chorais.memory.registry import MemoryRegistry
        from chorais.persona.registry import PersonaRegistry
        from chorais.providers.registry import ProviderRegistry
        from chorais.safety.registry import SafetyRegistry

        return RuntimeRegistryHub(
            providers=ProviderRegistry(),
            memory=MemoryRegistry(),
            safety=SafetyRegistry(),
            ingress=IngressRegistry(),
            governors=GovernorRegistry(),
            personas=PersonaRegistry(),
            clusters=ClusterRegistry(),
        )

    def _load_chorais_execution_engine(self) -> Any:
        if self.state.chorais_runtime_hub is None:
            return None
        from chorais.runtime.execution_engine import ExecutionEngine

        return ExecutionEngine(
            provider_registry=self.state.chorais_runtime_hub,
            registry_hub=self.state.chorais_runtime_hub,
        )

    def _load_persona_registry(self) -> Any:
        from ...persona import PersonaRegistry

        registry = PersonaRegistry(telemetry=self.telemetry)
        registry.load_from_memory(self._default_persona_definition())
        return registry

    def _load_persona_adapter(self) -> Any:
        from ...persona import PersonaExecutionAdapter

        return PersonaExecutionAdapter(
            registry=self.state.persona_registry,
            memory=self.state.persona_memory,
            scena=self.state.scena_adapter,
            ir_registry=self.state.ir_registry,
            ir_execution_mapper=self.state.ir_execution_mapper,
            persona_scena_runtime=self.state.persona_scena_runtime,
            cluster_registry=self.state.cluster_registry,
            cluster_adapter=self.state.cluster_adapter,
        )

    def _load_persona_memory(self) -> Any:
        from ...persona import PersonaMemoryAdapter

        return PersonaMemoryAdapter(telemetry=self.telemetry)

    def _load_scena_registry(self) -> Any:
        from ...scena import ScenaRegistry

        registry = ScenaRegistry(telemetry=self.telemetry)
        registry.load_from_memory(self._default_scena_definition())
        return registry

    def _load_scena_adapter(self) -> Any:
        from ...scena import ScenaExecutionAdapter

        return ScenaExecutionAdapter(
            registry=self.state.scena_registry,
            graph_builder=self.state.scena_graph_builder,
            transition_engine=self.state.scena_transition_engine,
            telemetry=self.telemetry,
            ir_registry=self.state.ir_registry,
            ir_execution_mapper=self.state.ir_execution_mapper,
            persona_scena_runtime=self.state.persona_scena_runtime,
            scena_ir_runtime=self.state.scena_ir_runtime,
            cluster_registry=self.state.cluster_registry,
            cluster_adapter=self.state.cluster_adapter,
        )

    def _load_scena_ir_runtime(self) -> Any:
        from ...scena_ir import ScenaIRIntegrationRuntime

        return ScenaIRIntegrationRuntime(telemetry=self.telemetry)

    def _load_persona_scena_runtime(self) -> Any:
        from ...persona_scena import PersonaScenaIntegrationRuntime

        return PersonaScenaIntegrationRuntime(telemetry=self.telemetry)

    def _load_scena_graph_builder(self) -> Any:
        from ...scena import ScenaGraphBuilder

        return ScenaGraphBuilder(telemetry=self.telemetry)

    def _load_scena_transition_engine(self) -> Any:
        from ...scena import ScenaTransitionEngine

        return ScenaTransitionEngine()

    def _load_cluster_registry(self) -> Any:
        from ...cluster import ClusterRegistry

        registry = ClusterRegistry(telemetry=self.telemetry)
        registry.load_from_memory(self._default_cluster_definition())
        return registry

    def _load_cluster_adapter(self) -> Any:
        from ...cluster import ClusterAdapter

        return ClusterAdapter(
            registry=self.state.cluster_registry,
            telemetry=self.telemetry,
            execution_runtime=self.state.cluster_execution_runtime,
        )

    def _load_cluster_execution_runtime(self) -> Any:
        from ...cluster import ClusterExecutionRuntime

        return ClusterExecutionRuntime(
            registry=self.state.cluster_registry,
            telemetry=self.telemetry,
        )

    def _load_ir_registry(self) -> Any:
        from ...ir import IRRegistry

        registry = IRRegistry(telemetry=self.telemetry, transformer=self.state.ir_transform_runtime)
        registry.load_from_memory(self._default_ir_definition())
        return registry

    def _load_ir_transform_runtime(self) -> Any:
        from ...ir import IRTransformRuntime

        return IRTransformRuntime(telemetry=self.telemetry)

    def _load_ir_scena_mapper(self) -> Any:
        from ...ir import IRScenaMapper

        return IRScenaMapper(
            telemetry=self.telemetry,
            transformer=self.state.ir_transform_runtime,
            scena_registry=self.state.scena_registry,
            scena_ir_runtime=self.state.scena_ir_runtime,
        )

    def _load_ir_persona_mapper(self) -> Any:
        from ...ir import IRPersonaMapper

        return IRPersonaMapper(telemetry=self.telemetry, transformer=self.state.ir_transform_runtime)

    def _load_ir_execution_mapper(self) -> Any:
        from ...ir import IRExecutionMapper

        return IRExecutionMapper(
            telemetry=self.telemetry,
            transformer=self.state.ir_transform_runtime,
            scena_mapper=self.state.ir_scena_mapper,
            persona_mapper=self.state.ir_persona_mapper,
            cluster_adapter=self.state.cluster_adapter,
        )

    def _default_persona_definition(self) -> dict[str, Any]:
        return {
            "persona_id": "sutarti.bootstrap",
            "persona_version": "1.0.0",
            "persona_name": "Sutarti Bootstrap Persona",
            "persona_description": "Deterministic bootstrap persona for single-persona execution.",
            "capabilities": ["execute"],
            "constraints": ["deterministic_only", "single_persona"],
            "safety_rules": [
                "require_capability_execute",
                "require_deterministic_execution",
                "require_public_metadata",
                "require_version_match",
            ],
            "verification_rules": [
                "verify_contract_hash",
                "verify_execution_request",
            ],
            "metadata": {
                "lane": "sutarti",
                "semantic_name": "persona.implementation.bootstrap",
                "visibility": {"mode": "public", "exported": True},
            },
        }

    def _default_scena_definition(self) -> dict[str, Any]:
        return {
            "scena_id": "sutarti.bootstrap.scena",
            "scena_version": "1.0.0",
            "scena_type": "flow",
            "scena_visibility": "public",
            "scena_metadata": {
                "scena_description": "Deterministic bootstrap scena for single-surface execution.",
                "scena_tags": ["bootstrap", "sutarti"],
                "scena_capabilities": ["execute"],
                "scena_constraints": ["deterministic_only", "single_path"],
                "scena_telemetry_metadata": {
                    "lane": "sutarti",
                    "semantic_name": "scena.implementation.bootstrap",
                    "visibility": {"mode": "public", "exported": True},
                },
            },
            "scena_nodes": [
                {"node_id": "start.bootstrap", "node_type": "start", "node_metadata": {}},
                {
                    "node_id": "map.bootstrap",
                    "node_type": "mapping",
                    "node_metadata": {"mapping": {"bootstrap": "ready", "lane": "sutarti"}},
                },
                {"node_id": "end.bootstrap", "node_type": "end", "node_metadata": {}},
            ],
            "scena_transitions": {
                "start.bootstrap": {"next": "map.bootstrap"},
                "map.bootstrap": {"next": "end.bootstrap"},
            },
        }

    def _default_ir_definition(self) -> dict[str, Any]:
        return {
            "ir_id": "sutarti.bootstrap.ir",
            "ir_version": "1.0.0",
            "ir_type": "mapping",
            "ir_visibility": "public",
            "ir_metadata": {
                "ir_description": "Deterministic bootstrap IR for single-surface execution.",
                "ir_tags": ["bootstrap", "sutarti"],
                "ir_capabilities": ["execute"],
                "ir_constraints": ["deterministic_only", "single_path"],
                "ir_telemetry_metadata": {
                    "lane": "sutarti",
                    "semantic_name": "ir.implementation.bootstrap",
                    "visibility": {"mode": "public", "exported": True},
                },
            },
            "ir_nodes": [
                {"node_id": "start.ir", "node_type": "start", "node_metadata": {}},
                {"node_id": "map.ir", "node_type": "mapping", "node_metadata": {"mapping": {"ir": "ready", "lane": "sutarti"}}},
                {"node_id": "end.ir", "node_type": "end", "node_metadata": {}},
            ],
            "ir_edges": [
                {"source": "start.ir", "transition": "next", "target": "map.ir"},
                {"source": "map.ir", "transition": "next", "target": "end.ir"},
            ],
            "ir_payload": {"visibility": {"mode": "public", "exported": True}},
        }

    def _default_cluster_definition(self) -> dict[str, Any]:
        return {
            "cluster_id": "sutarti.bootstrap.cluster",
            "cluster_version": "1.0.0",
            "routing_strategy": "stable_hash",
            "allow_cycles": False,
            "cluster_metadata": {
                "cluster_description": "Deterministic bootstrap cluster for sutarti runtime execution.",
                "cluster_tags": ["bootstrap", "sutarti", "cluster"],
                "cluster_capabilities": ["route", "execute"],
                "cluster_constraints": ["deterministic_only"],
                "cluster_telemetry_metadata": {
                    "lane": "sutarti",
                    "semantic_name": "cluster.implementation.bootstrap",
                    "visibility": {"mode": "public", "exported": True},
                },
            },
            "nodes": [
                {
                    "node_id": "cluster.primary",
                    "node_role": "primary",
                    "node_capabilities": ["execute", "execute_persona", "execute_scena", "execute_ir"],
                    "node_constraints": ["deterministic_only"],
                    "node_metadata": {"weight": 100, "zone": "core"},
                },
                {
                    "node_id": "cluster.worker.1",
                    "node_role": "worker",
                    "node_capabilities": ["execute", "execute_ir", "execute_scena"],
                    "node_constraints": ["deterministic_only"],
                    "node_metadata": {"weight": 50, "zone": "edge"},
                },
                {
                    "node_id": "cluster.gateway",
                    "node_role": "gateway",
                    "node_capabilities": ["execute", "execute_persona"],
                    "node_constraints": ["deterministic_only"],
                    "node_metadata": {"weight": 75, "zone": "ingress"},
                },
            ],
            "edges": [
                {"source": "cluster.primary", "target": "cluster.worker.1"},
                {"source": "cluster.primary", "target": "cluster.gateway"},
                {"source": "cluster.gateway", "target": "cluster.worker.1"},
            ],
        }

    def _execute_persona_aware(
        self,
        payload: Any,
        *,
        registry_hub: Any | None = None,
        logical_time: int,
        requester_instance: str,
    ) -> Any:
        body = payload if isinstance(payload, dict) else {}
        raw_cluster_context = body.get("cluster")
        cluster_context: dict[str, Any] | None = dict(raw_cluster_context) if isinstance(raw_cluster_context, dict) and raw_cluster_context else None
        cluster_request = dict(body.get("cluster_request", {})) if isinstance(body.get("cluster_request", {}), dict) else {}
        cluster_id = str(cluster_request.get("cluster_id", body.get("cluster_id", ""))).strip()
        if cluster_context is None and cluster_id:
            if self.state.cluster_registry is None or self.state.cluster_adapter is None:
                raise EngineBootstrapError(
                    code="E-SUT-ENG-WIRING-EXECUTION",
                    message="cluster bootstrap runtime is not loaded",
                )
            self.state.cluster_registry.lookup(cluster_id)
            route_kind = str(cluster_request.get("route_kind", "mixed") or "mixed")
            cluster_context = self.state.cluster_adapter.route_request(
                cluster_id=cluster_id,
                request={
                    "cluster_id": cluster_id,
                    "route_kind": route_kind,
                    "persona_id": str(body.get("persona_id", "")).strip(),
                    "scena_id": str(body.get("scena_id", "")).strip(),
                    "ir_id": str(body.get("ir_id", "")).strip(),
                    "execution_id": str(body.get("execution_id", "")).strip(),
                    "scheduling_strategy": str(cluster_request.get("scheduling_strategy", "")).strip(),
                    "failover_strategy": str(cluster_request.get("failover_strategy", "")).strip(),
                    "retry_strategy": str(cluster_request.get("retry_strategy", "")).strip(),
                    "load_balancing_strategy": str(cluster_request.get("load_balancing_strategy", "")).strip(),
                    "max_attempts": int(cluster_request.get("max_attempts", 2) or 2),
                    "metadata": dict(cluster_request.get("metadata", {})) if isinstance(cluster_request.get("metadata", {}), dict) else {},
                },
                logical_time=int(logical_time),
                source="engine",
            )
        ir_id = str(body.get("ir_id", "")).strip()
        ir_contract = None
        mapped: dict[str, Any] | None = None
        if ir_id:
            if self.state.ir_registry is None or self.state.ir_execution_mapper is None:
                raise EngineBootstrapError(
                    code="E-SUT-ENG-WIRING-EXECUTION",
                    message="ir bootstrap runtime is not loaded",
                )
            ir_contract = self.state.ir_registry.lookup(ir_id)
            mapped = self.state.ir_execution_mapper.map_request(
                ir_contract,
                cluster_request={
                    "cluster_id": str(cluster_context.get("cluster_id", "")),
                    "metadata": {"visibility": {"mode": "public", "exported": True}},
                    "logical_time": int(logical_time),
                    "delegation_mode": self._delegation_mode(),
                }
                if isinstance(cluster_context, dict)
                else None,
            )
            body = {**mapped, **body}
        delegated = self._delegate_local_execution_to_chorais(
            body,
            logical_time=int(logical_time),
            requester_instance=requester_instance,
            cluster_context=cluster_context,
            ir_contract=ir_contract,
            ir_execution_request=mapped,
        )
        if delegated is not None:
            return delegated
        steps = list(body.get("steps", []))
        persona_id = body.get("persona_id")
        scena_id = body.get("scena_id")
        if not persona_id and scena_id:
            if self.state.scena_adapter is None or self.state.scena_registry is None:
                raise EngineBootstrapError(
                    code="E-SUT-ENG-WIRING-EXECUTION",
                    message="scena bootstrap runtime is not loaded",
                )
            execution = self.state.scena_adapter.execute(
                self.state.execution_runtime,
                scena_id=str(scena_id),
                scena_version=str(body.get("scena_version", "")) or None,
                logical_time=int(logical_time),
                requester_instance=requester_instance,
                registry_hub=registry_hub,
                metadata=dict(body.get("scena_metadata", {})) if isinstance(body.get("scena_metadata", {}), dict) else {},
                decision_inputs=(
                    dict(body.get("decision_inputs", {}))
                    if isinstance(body.get("decision_inputs", {}), dict)
                    else dict(body.get("scena_decision_inputs", {})) if isinstance(body.get("scena_decision_inputs", {}), dict) else {}
                ),
                persona_id=(str(body.get("persona_id", "")) or str(body.get("scena_persona_id", "")) or None),
                persona_adapter=self.state.persona_adapter,
                ir_request={"ir_id": ir_contract.ir_id} if ir_contract is not None else None,
                cluster_context=cluster_context,
            )
            self._emit_telemetry(
                level="INFO",
                subsystem="execution",
                operation="scena_execute",
                message="scena execution executed",
                logical_time=int(logical_time),
                metadata={
                    "scena_id": str(scena_id),
                    "requester_instance": requester_instance,
                    "visibility": {"mode": "public", "exported": True},
                },
                execution_id=str(execution.get("execution_id", "")) or None,
                envelope_id=str(execution.get("envelope", {}).get("envelope_id", "")) if isinstance(execution.get("envelope"), dict) else None,
                lineage=dict(execution.get("lineage", {})) if isinstance(execution.get("lineage", {}), dict) else None,
            )
            if ir_contract is not None:
                execution["ir_id"] = ir_contract.ir_id
                execution["ir_hash"] = ir_contract.ir_hash
                execution["ir_execution_request"] = mapped
            if cluster_context is not None:
                execution["cluster"] = dict(cluster_context)
            return execution
        if not persona_id:
            execution = self.state.execution_runtime.execute(
                steps,
                registry_hub=registry_hub,
                logical_time=logical_time,
                requester_instance=requester_instance,
            )
            envelope = execution.get("envelope")
            if isinstance(envelope, dict) and (cluster_context is not None or ir_contract is not None):
                adapted = dict(envelope)
                input_metadata = dict(adapted.get("input_metadata", {}))
                safety_metadata = dict(adapted.get("safety_metadata", {}))
                metadata_block = dict(adapted.get("metadata", {}))
                if ir_contract is not None:
                    ir_block = {
                        "ir_id": ir_contract.ir_id,
                        "ir_hash": ir_contract.ir_hash,
                        "ir_version": ir_contract.ir_version,
                        "ir_type": ir_contract.ir_type,
                    }
                    input_metadata["ir"] = ir_block
                    metadata_block["ir"] = ir_block
                    safety_metadata["ir_id"] = ir_contract.ir_id
                    safety_metadata["ir_hash"] = ir_contract.ir_hash
                if cluster_context is not None:
                    input_metadata["cluster"] = dict(cluster_context)
                    metadata_block["cluster"] = dict(cluster_context)
                    safety_metadata["cluster_id"] = str(cluster_context.get("cluster_id", ""))
                    safety_metadata["cluster_hash"] = str(cluster_context.get("cluster_hash", ""))
                    safety_metadata["cluster_node_id"] = str(cluster_context.get("node_id", ""))
                adapted["input_metadata"] = self.state.execution_runtime.envelope_builder._canonicalize_mapping(input_metadata)
                adapted["safety_metadata"] = self.state.execution_runtime.envelope_builder._canonicalize_mapping(safety_metadata)
                adapted["metadata"] = self.state.execution_runtime.envelope_builder._canonicalize_mapping(metadata_block)
                projection = self.state.execution_runtime.envelope_builder.canonical_projection(adapted)
                claim_hash = self.state.execution_runtime.signer.canonical_hash(projection, apply_redaction=False)
                chorais_hash = ""
                if isinstance(adapted.get("metadata", {}), dict):
                    chorais_hash = str(adapted["metadata"].get("chorais_identity_hash", "")).strip()
                canonical_hash = chorais_hash or claim_hash
                adapted["envelope_id"] = canonical_hash[:24]
                adapted["claim_hash"] = canonical_hash
                adapted["signature"] = canonical_hash
                self.state.execution_runtime.envelope_builder.verify(adapted, local_instance_id=self.state.execution_runtime.local_instance_id)
                execution["envelope"] = self.state.execution_runtime.envelope_builder._canonicalize_mapping(adapted)
            if ir_contract is not None:
                execution["ir_id"] = ir_contract.ir_id
                execution["ir_hash"] = ir_contract.ir_hash
                execution["ir_execution_request"] = mapped
            if cluster_context is not None:
                execution["cluster"] = dict(cluster_context)
            return execution
        if self.state.persona_adapter is None or self.state.persona_registry is None:
            raise EngineBootstrapError(
                code="E-SUT-ENG-WIRING-EXECUTION",
                message="persona bootstrap runtime is not loaded",
            )
        execution = self.state.persona_adapter.execute(
            self.state.execution_runtime,
            persona_id=str(persona_id),
            persona_version=str(body.get("persona_version", "")) or None,
            steps=steps,
            registry_hub=registry_hub,
            logical_time=int(logical_time),
            requester_instance=requester_instance,
            metadata=dict(body.get("persona_metadata", {})) if isinstance(body.get("persona_metadata", {}), dict) else {},
            memory_operations=list(body.get("persona_memory_operations", [])) if isinstance(body.get("persona_memory_operations", []), list) else [],
            scena_request={
                "scena_id": str(scena_id),
                "scena_version": str(body.get("scena_version", "")) or None,
                "metadata": dict(body.get("scena_metadata", {})) if isinstance(body.get("scena_metadata", {}), dict) else {},
                "decision_inputs": dict(body.get("scena_decision_inputs", {})) if isinstance(body.get("scena_decision_inputs", {}), dict) else {},
                "logical_time": int(logical_time),
            }
            if scena_id
            else None,
            ir_request={"ir_id": ir_contract.ir_id} if ir_contract is not None else None,
            cluster_context=cluster_context,
        )
        self._emit_telemetry(
            level="INFO",
            subsystem="execution",
            operation="persona_execute",
            message="persona execution executed",
            logical_time=int(logical_time),
            metadata={
                "persona_id": str(persona_id),
                "requester_instance": requester_instance,
                "visibility": {"mode": "public", "exported": True},
            },
            execution_id=str(execution.get("execution_id", "")) or None,
            envelope_id=str(execution.get("envelope", {}).get("envelope_id", "")) if isinstance(execution.get("envelope"), dict) else None,
            lineage=dict(execution.get("lineage", {})) if isinstance(execution.get("lineage", {}), dict) else None,
        )
        if ir_contract is not None:
            execution["ir_id"] = ir_contract.ir_id
            execution["ir_hash"] = ir_contract.ir_hash
            execution["ir_execution_request"] = mapped
        if cluster_context is not None:
            execution["cluster"] = dict(cluster_context)
        return execution

    def _delegate_local_execution_to_chorais(
        self,
        body: dict[str, Any],
        *,
        logical_time: int,
        requester_instance: str,
        cluster_context: dict[str, Any] | None,
        ir_contract: Any | None,
        ir_execution_request: dict[str, Any] | None,
    ) -> dict[str, Any] | None:
        from ..communication.envelope import CommunicationEnvelope

        engine = self.state.chorais_execution_engine
        persona_id = str(body.get("persona_id", "")).strip()
        scena_id = str(body.get("scena_id", "")).strip()
        ir_id = str(body.get("ir_id", "")).strip()
        if not persona_id and not scena_id and not ir_id:
            return None

        target = "persona" if persona_id else "scena" if scena_id else "ir"
        self.telemetry.emit_delegation_attempt(
            operation="delegation.attempt",
            logical_time=int(logical_time),
            component=target,
            mode=self._delegation_mode(),
            metadata={
                "requester_instance": requester_instance,
                "target": target,
            },
            lineage={"requester_instance": requester_instance, "target": target},
        )

        if engine is None:
            return self._handle_delegation_failure(
                code="E-SUT-DELEGATION-EXECUTION",
                message="chorais execution engine unavailable",
                details={
                    "target": target,
                    "requester_instance": requester_instance,
                    "logical_time": int(logical_time),
                },
            )

        try:
            if persona_id:
                from chord.ir.types import PersonaIR

                persona_ir = PersonaIR(
                    name=persona_id,
                    version=str(body.get("persona_version", "1.0.0") or "1.0.0"),
                    cognition={},
                    config={
                        "source": "sutarti",
                        "delegation": "chorais",
                        "requester_instance": requester_instance,
                    },
                )
                chorais_result = engine.execute_persona(persona_ir, {"steps": list(body.get("steps", []))})
            elif scena_id:
                chorais_result = engine.execute_scena(
                    run_id=scena_id,
                    initial_context=dict(body.get("decision_inputs", {})) if isinstance(body.get("decision_inputs", {}), dict) else {},
                )
            else:
                return self._handle_delegation_failure(
                    code="E-SUT-DELEGATION-IR",
                    message="ir delegation surface unavailable",
                    details={
                        "target": "ir",
                        "ir_id": ir_id,
                        "requester_instance": requester_instance,
                        "logical_time": int(logical_time),
                    },
                )
        except Exception as exc:
            return self._handle_delegation_failure(
                code="E-SUT-DELEGATION-EXECUTION",
                message="chorais delegation failed",
                details={
                    "target": target,
                    "requester_instance": requester_instance,
                    "error": str(exc),
                    "logical_time": int(logical_time),
                },
            )

        chorais_result_dict = self._stable_mapping(chorais_result)
        has_execution_shape = bool(
            str(chorais_result_dict.get("execution_id", chorais_result_dict.get("run_id", ""))).strip()
        )
        if not has_execution_shape:
            return self._handle_delegation_failure(
                code="E-SUT-DELEGATION-EXECUTION",
                message="chorais delegation returned incompatible execution shape",
                details={
                    "target": target,
                    "requester_instance": requester_instance,
                    "logical_time": int(logical_time),
                },
            )
        chorais_identity, chorais_replay, chorais_provenance = self._extract_chorais_delegation_metadata(chorais_result_dict)
        envelope = CommunicationEnvelope.build(
            payload={"chorais_result": chorais_result_dict},
            metadata={
                "delegation": {
                    "local_execution": "chorais",
                    "governance": "chorais",
                    "identity_replay": "chorais",
                    "registry": "chorais",
                },
                "chorais_identity": chorais_identity,
                "chorais_replay": chorais_replay,
                "chorais_provenance": chorais_provenance,
                "visibility": {"mode": "public", "exported": True},
                "transport": {"channel": "execution", "kind": "delegated"},
            },
            provenance={
                "source_instance": requester_instance,
                "source_component": "sutarti.engine.runtime",
                "delegated_component": "chorais.runtime.execution_engine",
            },
            timing_metadata={"logical_time": int(logical_time)},
            safety_metadata={"enforcement_profile": "delegated", "privacy_mode": "public"},
            strict_delegation=self._delegation_is_strict(),
            delegation_component="identity_replay",
        )

        self.telemetry.emit_delegation_success(
            operation="delegation.success",
            logical_time=int(logical_time),
            component=target,
            mode=self._delegation_mode(),
            execution_id=str(chorais_result_dict.get("run_id", chorais_result_dict.get("execution_id", ""))) or None,
            envelope_id=str(getattr(envelope, "envelope_id", "")) or None,
            metadata={"target": target},
            lineage={"requester_instance": requester_instance, "target": target},
        )

        envelope_payload = envelope.to_dict() if hasattr(envelope, "to_dict") else envelope
        envelope_id = ""
        if isinstance(envelope_payload, dict):
            envelope_id = str(envelope_payload.get("envelope_id", ""))
        if not envelope_id:
            envelope_id = str(getattr(envelope, "envelope_id", ""))

        delegated = {
            "execution_id": str(chorais_result_dict.get("run_id", chorais_result_dict.get("execution_id", ""))) or envelope_id,
            "delegation": {
                "local_execution": "chorais",
                "mode": "authoritative",
            },
            "chorais_result": chorais_result_dict,
            "lineage": {
                "source": requester_instance,
                "delegate": "chorais",
                "logical_time": int(logical_time),
            },
            "envelope": envelope_payload,
        }
        if persona_id:
            delegated["persona_id"] = persona_id
        if scena_id:
            delegated["scena_id"] = scena_id
        if ir_id:
            delegated["ir_id"] = ir_id
        if ir_contract is not None:
            delegated["ir_id"] = ir_contract.ir_id
            delegated["ir_hash"] = ir_contract.ir_hash
        if ir_execution_request is not None:
            delegated["ir_execution_request"] = ir_execution_request
        if cluster_context is not None:
            delegated["cluster"] = dict(cluster_context)
        return delegated

    def _delegation_mode(self) -> str:
        configured = getattr(self.config, "delegation_mode", "permissive")
        metadata_mode = None
        if isinstance(getattr(self.config, "metadata", None), dict):
            metadata_mode = self.config.metadata.get("delegation_mode")
        mode = str(metadata_mode or configured or "permissive").lower()
        if mode not in {"strict", "permissive"}:
            return "permissive"
        return mode

    def _delegation_is_strict(self) -> bool:
        return self._delegation_mode() == "strict"

    def _handle_delegation_failure(
        self,
        *,
        code: str,
        message: str,
        details: dict[str, Any],
    ) -> None:
        target = str(details.get("target", "execution"))
        self.telemetry.emit_delegation_failure(
            operation="delegation.failure",
            logical_time=int(details.get("logical_time", 0) or 0),
            component=target,
            mode=self._delegation_mode(),
            error=message,
            metadata=dict(details),
            lineage={"target": target},
        )
        if self._delegation_is_strict():
            raise DelegationError(code=code, message=message, details=details)
        warnings.warn(f"{message}; falling back to Sutarti local execution", RuntimeWarning, stacklevel=2)
        return None

    def _stable_mapping(self, value: Any) -> dict[str, Any]:
        if isinstance(value, dict):
            return dict(value)
        if hasattr(value, "to_dict") and callable(value.to_dict):
            mapped = value.to_dict()
            if isinstance(mapped, dict):
                return dict(mapped)
        if hasattr(value, "__dict__") and isinstance(value.__dict__, dict):
            return dict(value.__dict__)
        return {"value": value}

    def _extract_chorais_delegation_metadata(self, result: dict[str, Any]) -> tuple[dict[str, Any], dict[str, Any], dict[str, Any]]:
        metadata = result.get("metadata", {}) if isinstance(result.get("metadata", {}), dict) else {}
        identity = metadata.get("identity_contract", {}) if isinstance(metadata.get("identity_contract", {}), dict) else {}
        replay = metadata.get("replay", {}) if isinstance(metadata.get("replay", {}), dict) else {}
        provenance = metadata.get("provenance", {}) if isinstance(metadata.get("provenance", {}), dict) else {}

        if not identity and isinstance(result.get("identity_contract", {}), dict):
            identity = dict(result.get("identity_contract", {}))
        if not replay and isinstance(result.get("replay", {}), dict):
            replay = dict(result.get("replay", {}))
        if not provenance and isinstance(result.get("provenance", {}), dict):
            provenance = dict(result.get("provenance", {}))

        return identity, replay, provenance

    def _load_safety_runtime(self) -> Any:
        return {
            "registry": self._registry_safety_hook,
            "communication": self._communication_safety_hook,
            "sync": self._sync_safety_hook,
            "substrate": self._substrate_safety_hook,
            "execution": self._execution_safety_hook,
            "global": self._global_safety_hook,
        }

    def _build_verification_hooks(self) -> dict[str, list[Any]]:
        return {
            "registry": [self._registry_pre_verify, self._registry_post_verify],
            "communication": [self._communication_pre_verify, self._communication_post_verify],
            "sync": [self._sync_pre_verify, self._sync_post_verify],
            "substrate": [self._substrate_pre_verify, self._substrate_post_verify],
            "execution": [self._execution_pre_verify, self._execution_post_verify],
            "global": [self._global_pre_verify, self._global_post_verify],
        }

    def _registry_safety_hook(self, payload: Any) -> None:
        return None

    def _communication_safety_hook(self, payload: Any) -> None:
        return None

    def _sync_safety_hook(self, payload: Any) -> None:
        return None

    def _substrate_safety_hook(self, payload: Any) -> None:
        return None

    def _execution_safety_hook(self, payload: Any) -> None:
        return None

    def _global_safety_hook(self, payload: Any) -> None:
        if not isinstance(payload, dict):
            raise EngineSafetyError(
                code="E-SUT-ENG-SAFETY",
                message="safety payload must be a mapping",
            )
        logical_time = payload.get("logical_time")
        if logical_time is not None and (not isinstance(logical_time, int) or logical_time < 0):
            raise EngineSafetyError(
                code="E-SUT-ENG-SAFETY",
                message="logical_time must be non-negative integer",
            )
        return None

    def _registry_pre_verify(self, payload: Any) -> None:
        return None

    def _registry_post_verify(self, payload: Any) -> None:
        return None

    def _communication_pre_verify(self, payload: Any) -> None:
        return None

    def _communication_post_verify(self, payload: Any) -> None:
        return None

    def _sync_pre_verify(self, payload: Any) -> None:
        return None

    def _sync_post_verify(self, payload: Any) -> None:
        return None

    def _substrate_pre_verify(self, payload: Any) -> None:
        return None

    def _substrate_post_verify(self, payload: Any) -> None:
        return None

    def _execution_pre_verify(self, payload: Any) -> None:
        return None

    def _execution_post_verify(self, payload: Any) -> None:
        return None

    def _global_pre_verify(self, payload: Any) -> None:
        if not isinstance(payload, dict):
            raise EngineVerificationError(
                code="E-SUT-ENG-VERIFY",
                message="verification payload must be a mapping",
            )
        return None

    def _global_post_verify(self, payload: Any) -> None:
        return None

    def _emit_telemetry(
        self,
        *,
        level: str,
        subsystem: str,
        operation: str,
        message: str,
        logical_time: int,
        metadata: dict[str, Any] | None = None,
        execution_id: str | None = None,
        envelope_id: str | None = None,
        lineage: dict[str, Any] | None = None,
    ) -> None:
        self.telemetry.emit_log(
            level=level,
            subsystem=subsystem,
            operation=operation,
            message=message,
            logical_time=int(logical_time),
            metadata=metadata or {"visibility": {"mode": "public", "exported": True}},
            safety_metadata={"privacy_mode": "public"},
            execution_id=execution_id,
            envelope_id=envelope_id,
            lineage=lineage,
        )
        self.telemetry.increment_counter(
            "sutarti_engine_events_total",
            labels={"subsystem": subsystem.replace("-", "_"), "operation": operation.replace("-", "_")},
        )


__all__ = ["SutartiEngine"]
