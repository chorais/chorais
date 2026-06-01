from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable
from typing import Any

from ..communication.envelope import CommunicationEnvelope
from ..communication.serializer import CanonicalSerializer
from ..communication.signer import CanonicalSigner
from ..communication.verifier import CanonicalVerifier
from ..runtime import SutartiEngine
from ..telemetry import PrometheusExporter
from .errors import (
    LocalServiceError,
    LocalServiceLifecycleError,
    LocalServiceRoutingError,
    LocalServiceSafetyError,
    LocalServiceVerificationError,
)

LocalHook = Callable[[dict[str, Any]], None]


@dataclass(slots=True)
class LocalEngineService:
    engine: SutartiEngine = field(default_factory=SutartiEngine)
    serializer: CanonicalSerializer = field(default_factory=CanonicalSerializer)
    signer: CanonicalSigner = field(default_factory=CanonicalSigner)
    verifier: CanonicalVerifier = field(default_factory=CanonicalVerifier)
    phase: str = "created"
    safety_hooks: dict[str, list[LocalHook]] = field(default_factory=lambda: {"pre": [], "post": []})
    verification_hooks: dict[str, list[LocalHook]] = field(default_factory=lambda: {"pre": [], "post": []})

    def __post_init__(self) -> None:
        self.safety_hooks["pre"].append(self._default_safety_hook)
        self.safety_hooks["post"].append(self._default_safety_hook)
        self.verification_hooks["pre"].append(self._default_verification_hook)
        self.verification_hooks["post"].append(self._default_verification_hook)

    def start(self) -> dict[str, Any]:
        if self.phase not in {"created", "stopped"}:
            raise LocalServiceLifecycleError(
                code="E-SUT-LS-LIFECYCLE",
                message="local service cannot start from phase",
                details={"phase": self.phase},
            )
        self.engine.bootstrap()
        self.phase = "running"
        self.engine.telemetry.emit_log(
            level="INFO",
            subsystem="local-service",
            operation="start",
            message="local service started",
            logical_time=self.engine.state.lifecycle_clock,
            metadata={"visibility": {"mode": "public", "exported": True}},
            safety_metadata={"privacy_mode": "public"},
        )
        self.engine.telemetry.increment_counter("sutarti_local_service_events_total", labels={"operation": "start"})
        return self.status()

    def stop(self) -> dict[str, Any]:
        if self.phase not in {"running", "stopped"}:
            raise LocalServiceLifecycleError(
                code="E-SUT-LS-LIFECYCLE",
                message="local service cannot stop from phase",
                details={"phase": self.phase},
            )
        if self.phase == "running":
            self.engine.stop()
        self.phase = "stopped"
        self.engine.telemetry.emit_log(
            level="INFO",
            subsystem="local-service",
            operation="stop",
            message="local service stopped",
            logical_time=self.engine.state.lifecycle_clock,
            metadata={"visibility": {"mode": "public", "exported": True}},
            safety_metadata={"privacy_mode": "public"},
        )
        self.engine.telemetry.increment_counter("sutarti_local_service_events_total", labels={"operation": "stop"})
        return self.status()

    def reload(self) -> dict[str, Any]:
        if self.phase == "running":
            self.stop()
        self.engine.reset()
        self.phase = "created"
        return self.start()

    def status(self) -> dict[str, Any]:
        return {
            "service_phase": self.phase,
            "engine_phase": self.engine.state.phase,
            "lifecycle_clock": self.engine.state.lifecycle_clock,
            "lifecycle_history": list(self.engine.state.lifecycle_history),
        }

    def metrics_exposition(self, mode: str = "prometheus") -> str:
        exporter = PrometheusExporter(enable_distributed_exposure=False)
        return exporter.render_text(self.engine.telemetry.metrics.snapshot(), mode=mode)

    def execute_step(self, request: CommunicationEnvelope | dict[str, Any]) -> CommunicationEnvelope:
        return self._handle_request("execute_step", request, self._route_execute_step)

    def resolve_registry(self, request: CommunicationEnvelope | dict[str, Any]) -> CommunicationEnvelope:
        return self._handle_request("resolve_registry", request, self._route_resolve_registry)

    def run_sync_cycle(self, request: CommunicationEnvelope | dict[str, Any]) -> CommunicationEnvelope:
        return self._handle_request("run_sync_cycle", request, self._route_run_sync_cycle)

    def invoke_tool(self, request: CommunicationEnvelope | dict[str, Any]) -> CommunicationEnvelope:
        return self._handle_request("invoke_tool", request, self._route_invoke_tool)

    def read_memory(self, request: CommunicationEnvelope | dict[str, Any]) -> CommunicationEnvelope:
        return self._handle_request("read_memory", request, self._route_read_memory)

    def write_memory(self, request: CommunicationEnvelope | dict[str, Any]) -> CommunicationEnvelope:
        return self._handle_request("write_memory", request, self._route_write_memory)

    def register_safety_hook(self, phase: str, hook: LocalHook) -> None:
        if phase not in self.safety_hooks:
            raise LocalServiceSafetyError(
                code="E-SUT-LS-SAFETY-HOOK",
                message="invalid safety hook phase",
                details={"phase": phase},
            )
        self.safety_hooks[phase].append(hook)

    def register_verification_hook(self, phase: str, hook: LocalHook) -> None:
        if phase not in self.verification_hooks:
            raise LocalServiceVerificationError(
                code="E-SUT-LS-VERIFY-HOOK",
                message="invalid verification hook phase",
                details={"phase": phase},
            )
        self.verification_hooks[phase].append(hook)

    def _handle_request(
        self,
        operation: str,
        request: CommunicationEnvelope | dict[str, Any],
        router: Callable[[dict[str, Any], dict[str, Any]], Any],
    ) -> CommunicationEnvelope:
        self._ensure_running(operation)
        envelope = self._parse_request_envelope(operation, request)
        payload = envelope.payload if isinstance(envelope.payload, dict) else {}
        metadata = {
            "request_id": envelope.envelope_id,
            "source_instance": str(envelope.provenance.get("source_instance", self.engine.state.registry_hub.local_instance_id)),
            "logical_time": int(envelope.timing_metadata.get("logical_time", 0)),
            "operation": operation,
        }

        context = {
            "operation": operation,
            "request": envelope.to_dict(),
            **metadata,
        }
        span = self.engine.telemetry.start_span(
            name=f"local_service.{operation}",
            subsystem="local-service",
            operation=operation,
            logical_time=int(metadata["logical_time"]),
            envelope_id=envelope.envelope_id,
            attributes={"source_instance": metadata["source_instance"]},
        )
        self._run_safety("pre", context)
        self._run_verification("pre", context)
        try:
            result = router(payload, metadata)
        except LocalServiceError:
            raise
        except Exception as exc:
            raise LocalServiceRoutingError(
                code="E-SUT-LS-ROUTE-FAILED",
                message="local service routing failed",
                details={"operation": operation, "error": str(exc)},
            ) from exc
        canonical_result = self._normalize_result(result)

        response = self._build_response_envelope(
            operation=operation,
            payload={
                "status": "ok",
                "operation": operation,
                "result": canonical_result,
            },
            request=envelope,
            logical_time=metadata["logical_time"],
        )
        context["response"] = response.to_dict()
        if isinstance(span, dict) and "span_id" in span:
            self.engine.telemetry.end_span(
                span_id=str(span["span_id"]),
                logical_time=int(metadata["logical_time"]),
                attributes={"status": "ok"},
            )
        self.engine.telemetry.emit_log(
            level="INFO",
            subsystem="local-service",
            operation=operation,
            message="local service request handled",
            logical_time=int(metadata["logical_time"]),
            metadata={"request_id": envelope.envelope_id, "visibility": {"mode": "public", "exported": True}},
            safety_metadata={"privacy_mode": "public"},
            envelope_id=envelope.envelope_id,
        )
        self.engine.telemetry.increment_counter(
            "sutarti_local_service_requests_total",
            labels={"operation": operation.replace("-", "_")},
        )
        self._run_verification("post", context)
        self._run_safety("post", context)
        return response

    def _parse_request_envelope(self, operation: str, request: CommunicationEnvelope | dict[str, Any]) -> CommunicationEnvelope:
        try:
            envelope = self.verifier.verify_envelope(
                request,
                require_signature=True,
                expected_signer_id="sutarti.engine.local_service.client",
            )
        except Exception as exc:
            raise LocalServiceVerificationError(
                code="E-SUT-LS-REQUEST-MALFORMED",
                message="request envelope is invalid",
                details={"operation": operation, "error": str(exc)},
            ) from exc

        if envelope.envelope_version != "1.0":
            raise LocalServiceSafetyError(
                code="E-SUT-LS-SAFETY-VERSION",
                message="unsupported request envelope version",
                details={"envelope_version": envelope.envelope_version},
            )

        canonical_payload = self.serializer.canonical_projection(envelope.canonical_message())
        if canonical_payload.get("envelope_id") != envelope.envelope_id:
            raise LocalServiceVerificationError(
                code="E-SUT-LS-REQUEST-MALFORMED",
                message="request envelope canonicalization mismatch",
            )

        self._enforce_local_only(envelope)
        return envelope

    def _enforce_local_only(self, envelope: CommunicationEnvelope) -> None:
        metadata = envelope.metadata if isinstance(envelope.metadata, dict) else {}
        visibility = metadata.get("visibility", {}) if isinstance(metadata, dict) else {}
        transport = metadata.get("transport", {}) if isinstance(metadata, dict) else {}

        if not isinstance(visibility, dict):
            raise LocalServiceSafetyError(
                code="E-SUT-LS-SAFETY-METADATA",
                message="visibility metadata must be a mapping",
            )
        if visibility.get("mode", "private") != "private" or bool(visibility.get("exported", False)):
            raise LocalServiceSafetyError(
                code="E-SUT-LS-SAFETY-PRIVACY",
                message="local service accepts private non-exported envelopes only",
            )

        if not isinstance(transport, dict):
            raise LocalServiceSafetyError(
                code="E-SUT-LS-SAFETY-METADATA",
                message="transport metadata must be a mapping",
            )
        if str(transport.get("kind", "local")) != "local":
            raise LocalServiceSafetyError(
                code="E-SUT-LS-SAFETY-IDENTITY",
                message="local service rejects non-local transport",
            )

    def _build_response_envelope(
        self,
        *,
        operation: str,
        payload: dict[str, Any],
        request: CommunicationEnvelope,
        logical_time: int,
    ) -> CommunicationEnvelope:
        envelope = CommunicationEnvelope.build(
            payload=self.serializer.canonical_projection(payload),
            metadata={
                "visibility": {"mode": "private", "exported": False},
                "transport": {"channel": "local-service", "kind": "local"},
                "operation": operation,
                "request_id": request.envelope_id,
            },
            provenance={
                "source_instance": self.engine.state.registry_hub.local_instance_id,
                "source_component": "local_service",
                "lineage": f"{request.envelope_id}:{operation}",
            },
            timing_metadata={"logical_time": logical_time, "replay_counter": int(request.timing_metadata.get("replay_counter", 0)) + 1},
            safety_metadata={"enforcement_profile": "local_service", "privacy_mode": "private"},
        )
        signed = self.signer.sign_envelope(
            envelope,
            require_signature=True,
            signer_id="sutarti.engine.local_service",
        )
        self.verifier.verify_envelope(
            signed,
            require_signature=True,
            expected_signer_id="sutarti.engine.local_service",
        )
        return signed

    def _route_execute_step(self, payload: dict[str, Any], metadata: dict[str, Any]) -> dict[str, Any]:
        steps = list(payload.get("steps", []))
        result = self.engine.route(
            "execution_to_substrate",
            {"steps": steps},
            logical_time=int(metadata["logical_time"]),
            source_instance=str(metadata["source_instance"]),
        )
        return {
            "ordered_steps": result.get("ordered_steps", []),
            "schedule": result.get("schedule", []),
            "retry_plan": result.get("retry_plan", []),
            "backoff_metadata": result.get("backoff_metadata", {}),
            "lineage": result.get("lineage", {}),
            "envelope": result.get("envelope", {}),
            "resolutions": result.get("resolutions", {}),
            "execution_id": result.get("execution_id", ""),
        }

    def _route_resolve_registry(self, payload: dict[str, Any], metadata: dict[str, Any]) -> dict[str, Any]:
        family = str(payload.get("family", "workspace"))
        entry_id = str(payload.get("entry_id", ""))
        if not entry_id:
            raise LocalServiceRoutingError(
                code="E-SUT-LS-ROUTE-REGISTRY",
                message="entry_id is required for resolve_registry",
            )
        return self.engine.route(
            "substrate_to_registry",
            {"family": family, "entry_id": entry_id},
            logical_time=int(metadata["logical_time"]),
            source_instance=str(metadata["source_instance"]),
        )

    def _route_run_sync_cycle(self, payload: dict[str, Any], metadata: dict[str, Any]) -> Any:
        if "messages" in payload:
            messages = self.engine.route(
                "sync_to_registry",
                list(payload.get("messages", [])),
                logical_time=int(metadata["logical_time"]),
                source_instance=str(metadata["source_instance"]),
            )
            return [item.to_registry_payload() if hasattr(item, "to_registry_payload") else self._normalize_result(item) for item in messages]
        messages = self.engine.route(
            "registry_to_sync",
            {
                "family": str(payload.get("family", "workspace")),
                "entries": list(payload.get("entries", [])),
                "include_checkpoint": bool(payload.get("include_checkpoint", True)),
            },
            logical_time=int(metadata["logical_time"]),
            source_instance=str(metadata["source_instance"]),
            target_instance=payload.get("target_instance"),
        )
        return [item.to_registry_payload() if hasattr(item, "to_registry_payload") else self._normalize_result(item) for item in messages]

    def _route_invoke_tool(self, payload: dict[str, Any], metadata: dict[str, Any]) -> dict[str, Any]:
        tool_id = str(payload.get("tool_id", ""))
        if not tool_id:
            raise LocalServiceRoutingError(
                code="E-SUT-LS-ROUTE-SUBSTRATE",
                message="tool_id is required",
            )
        tool_runtime = self.engine.state.substrate_runtime["tool_runtime"]
        return tool_runtime.resolve(
            tool_id,
            requester_instance=str(metadata["source_instance"]),
            requested_version=payload.get("requested_version"),
            required_capability=str(payload.get("required_capability", "invoke")),
            allow_private=True,
        )

    def _route_read_memory(self, payload: dict[str, Any], metadata: dict[str, Any]) -> dict[str, Any]:
        memory_id = str(payload.get("memory_id", ""))
        if not memory_id:
            raise LocalServiceRoutingError(
                code="E-SUT-LS-ROUTE-SUBSTRATE",
                message="memory_id is required",
            )
        runtime = self.engine.state.substrate_runtime["memory_runtime"]
        return runtime.resolve(
            memory_id,
            requester_instance=str(metadata["source_instance"]),
            access_mode="read",
            requested_version=payload.get("requested_version"),
            allow_private=True,
        )

    def _route_write_memory(self, payload: dict[str, Any], metadata: dict[str, Any]) -> dict[str, Any]:
        memory_id = str(payload.get("memory_id", ""))
        if not memory_id:
            raise LocalServiceRoutingError(
                code="E-SUT-LS-ROUTE-SUBSTRATE",
                message="memory_id is required",
            )
        runtime = self.engine.state.substrate_runtime["memory_runtime"]
        resolved = runtime.resolve(
            memory_id,
            requester_instance=str(metadata["source_instance"]),
            access_mode="write",
            requested_version=payload.get("requested_version"),
            allow_private=True,
        )
        return {
            "status": "accepted",
            "memory": resolved,
            "write_payload": self.serializer.canonical_projection(dict(payload.get("write_payload", {}))),
        }

    def _run_safety(self, phase: str, context: dict[str, Any]) -> None:
        hooks = self.safety_hooks.get(phase)
        if not isinstance(hooks, list) or not hooks:
            raise LocalServiceSafetyError(
                code="E-SUT-LS-SAFETY-HOOK",
                message="missing safety hooks for phase",
                details={"phase": phase},
            )
        for hook in hooks:
            try:
                hook(context)
            except LocalServiceError:
                raise
            except Exception as exc:
                raise LocalServiceSafetyError(
                    code="E-SUT-LS-SAFETY",
                    message="local service safety hook rejected context",
                    details={"phase": phase, "error": str(exc)},
                ) from exc

    def _run_verification(self, phase: str, context: dict[str, Any]) -> None:
        hooks = self.verification_hooks.get(phase)
        if not isinstance(hooks, list) or not hooks:
            raise LocalServiceVerificationError(
                code="E-SUT-LS-VERIFY-HOOK",
                message="missing verification hooks for phase",
                details={"phase": phase},
            )
        for hook in hooks:
            try:
                hook(context)
            except LocalServiceError:
                raise
            except Exception as exc:
                raise LocalServiceVerificationError(
                    code="E-SUT-LS-VERIFY",
                    message="local service verification hook rejected context",
                    details={"phase": phase, "error": str(exc)},
                ) from exc

    def _default_safety_hook(self, context: dict[str, Any]) -> None:
        if not isinstance(context, dict):
            raise LocalServiceSafetyError(
                code="E-SUT-LS-SAFETY",
                message="safety context must be a mapping",
            )
        logical_time = context.get("logical_time")
        if logical_time is not None and (not isinstance(logical_time, int) or logical_time < 0):
            raise LocalServiceSafetyError(
                code="E-SUT-LS-SAFETY",
                message="logical_time must be non-negative integer",
            )

    def _default_verification_hook(self, context: dict[str, Any]) -> None:
        if not isinstance(context, dict):
            raise LocalServiceVerificationError(
                code="E-SUT-LS-VERIFY",
                message="verification context must be a mapping",
            )
        if "operation" not in context:
            raise LocalServiceVerificationError(
                code="E-SUT-LS-VERIFY",
                message="verification context missing operation",
            )

    def _ensure_running(self, operation: str) -> None:
        if self.phase != "running":
            raise LocalServiceLifecycleError(
                code="E-SUT-LS-LIFECYCLE",
                message="local service must be running",
                details={"operation": operation, "phase": self.phase},
            )

    def _normalize_result(self, value: Any) -> Any:
        if hasattr(value, "to_dict") and callable(value.to_dict):
            return self._normalize_result(value.to_dict())
        if isinstance(value, dict):
            return {str(k): self._normalize_result(v) for k, v in sorted(value.items(), key=lambda item: str(item[0]))}
        if isinstance(value, list):
            return [self._normalize_result(item) for item in value]
        if value is None or isinstance(value, (bool, int, float, str)):
            return value
        raise LocalServiceRoutingError(
            code="E-SUT-LS-ROUTE-NONCANONICAL",
            message="route produced non-canonical value type",
            details={"type": type(value).__name__},
        )


__all__ = ["LocalEngineService"]
