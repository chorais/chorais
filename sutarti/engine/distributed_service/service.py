from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable
from typing import Any

from ..communication.envelope import CommunicationEnvelope
from ..communication.serializer import CanonicalSerializer
from ..communication.signer import CanonicalSigner
from ..communication.transport import RemoteTransport
from ..communication.verifier import CanonicalVerifier
from ..runtime import SutartiEngine
from ..telemetry import PrometheusExporter
from .errors import (
    DistributedServiceError,
    DistributedServiceLifecycleError,
    DistributedServiceRoutingError,
    DistributedServiceSafetyError,
    DistributedServiceVerificationError,
)

DistributedHook = Callable[[dict[str, Any]], None]


@dataclass(slots=True)
class DistributedEngineService:
    engine: SutartiEngine = field(default_factory=SutartiEngine)
    serializer: CanonicalSerializer = field(default_factory=CanonicalSerializer)
    signer: CanonicalSigner = field(default_factory=CanonicalSigner)
    verifier: CanonicalVerifier = field(default_factory=CanonicalVerifier)
    transport: RemoteTransport = field(default_factory=RemoteTransport)
    phase: str = "created"
    service_id: str = "sutarti.engine.distributed_service"
    bindings: tuple[str, ...] = ("sutarti://127.0.0.1:7000",)
    safety_hooks: dict[str, list[DistributedHook]] = field(default_factory=lambda: {"pre": [], "post": []})
    verification_hooks: dict[str, list[DistributedHook]] = field(default_factory=lambda: {"pre": [], "post": []})
    seen_remote_freshness: set[Any] = field(default_factory=set)

    def __post_init__(self) -> None:
        self.safety_hooks["pre"].append(self._default_safety_hook)
        self.safety_hooks["post"].append(self._default_safety_hook)
        self.verification_hooks["pre"].append(self._default_verification_hook)
        self.verification_hooks["post"].append(self._default_verification_hook)

    def start(self) -> dict[str, Any]:
        if self.phase not in {"created", "stopped"}:
            raise DistributedServiceLifecycleError(
                code="E-SUT-DS-LIFECYCLE",
                message="distributed service cannot start from phase",
                details={"phase": self.phase},
            )
        self.engine.bootstrap()
        self.phase = "running"
        self.engine.telemetry.emit_log(
            level="INFO",
            subsystem="distributed-service",
            operation="start",
            message="distributed service started",
            logical_time=self.engine.state.lifecycle_clock,
            metadata={"service_id": self.service_id, "visibility": {"mode": "public", "exported": True}},
            safety_metadata={"privacy_mode": "public"},
        )
        self.engine.telemetry.increment_counter("sutarti_distributed_service_events_total", labels={"operation": "start"})
        return self.status()

    def stop(self) -> dict[str, Any]:
        if self.phase not in {"running", "stopped"}:
            raise DistributedServiceLifecycleError(
                code="E-SUT-DS-LIFECYCLE",
                message="distributed service cannot stop from phase",
                details={"phase": self.phase},
            )
        if self.phase == "running":
            self.engine.stop()
        self.phase = "stopped"
        self.engine.telemetry.emit_log(
            level="INFO",
            subsystem="distributed-service",
            operation="stop",
            message="distributed service stopped",
            logical_time=self.engine.state.lifecycle_clock,
            metadata={"service_id": self.service_id, "visibility": {"mode": "public", "exported": True}},
            safety_metadata={"privacy_mode": "public"},
        )
        self.engine.telemetry.increment_counter("sutarti_distributed_service_events_total", labels={"operation": "stop"})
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
            "service_id": self.service_id,
            "bindings": list(sorted(self.bindings)),
            "transport_kind": self.transport.transport_kind,
        }

    def metrics_exposition(self, mode: str = "prometheus", *, allow_distributed: bool = False) -> str:
        if not allow_distributed:
            raise DistributedServiceSafetyError(
                code="E-SUT-DS-SAFETY-PRIVACY",
                message="distributed metrics exposition is disabled",
            )
        exporter = PrometheusExporter(enable_distributed_exposure=allow_distributed)
        return exporter.render_text(self.engine.telemetry.metrics.snapshot(), mode=mode)

    def receive_remote_envelope(self, request: CommunicationEnvelope | dict[str, Any]) -> CommunicationEnvelope:
        return self._handle_remote_request("receive_remote_envelope", request, self._route_receive_remote_envelope)

    def send_remote_envelope(self, target: str, envelope: CommunicationEnvelope | dict[str, Any]) -> CommunicationEnvelope:
        self._ensure_running("send_remote_envelope")
        normalized = self._normalize_remote_envelope(envelope, expected_signer_id="sutarti.engine.distributed_service")
        sent = self.transport.send(normalized)
        payload = {
            "status": "ok",
            "operation": "send_remote_envelope",
            "result": {
                "target": target,
                "sent_envelope_id": sent.envelope_id,
            },
        }
        return self._build_response_envelope(
            operation="send_remote_envelope",
            payload=payload,
            request=normalized,
            logical_time=int(sent.timing_metadata.get("logical_time", 0)),
            remote_instance=str(sent.provenance.get("source_instance", "remote")),
        )

    def remote_registry_sync(self, request: CommunicationEnvelope | dict[str, Any]) -> CommunicationEnvelope:
        return self._handle_remote_request("remote_registry_sync", request, self._route_remote_registry_sync)

    def remote_execution(self, request: CommunicationEnvelope | dict[str, Any]) -> CommunicationEnvelope:
        return self._handle_remote_request("remote_execution", request, self._route_remote_execution)

    def remote_substrate_access(self, request: CommunicationEnvelope | dict[str, Any]) -> CommunicationEnvelope:
        return self._handle_remote_request("remote_substrate_access", request, self._route_remote_substrate_access)

    def register_safety_hook(self, phase: str, hook: DistributedHook) -> None:
        if phase not in self.safety_hooks:
            raise DistributedServiceSafetyError(
                code="E-SUT-DS-SAFETY-HOOK",
                message="invalid safety hook phase",
                details={"phase": phase},
            )
        self.safety_hooks[phase].append(hook)

    def register_verification_hook(self, phase: str, hook: DistributedHook) -> None:
        if phase not in self.verification_hooks:
            raise DistributedServiceVerificationError(
                code="E-SUT-DS-VERIFY-HOOK",
                message="invalid verification hook phase",
                details={"phase": phase},
            )
        self.verification_hooks[phase].append(hook)

    def _handle_remote_request(
        self,
        operation: str,
        request: CommunicationEnvelope | dict[str, Any],
        router: Callable[[dict[str, Any], dict[str, Any], CommunicationEnvelope], Any],
    ) -> CommunicationEnvelope:
        self._ensure_running(operation)
        envelope = self._parse_remote_request_envelope(operation, request)
        payload = envelope.payload if isinstance(envelope.payload, dict) else {}

        remote_instance = str(envelope.provenance.get("source_instance", ""))
        remote_version = str(payload.get("remote_version", "1.0"))
        metadata = {
            "request_id": envelope.envelope_id,
            "operation": operation,
            "remote_instance_id": remote_instance,
            "remote_version": remote_version,
            "logical_time": int(envelope.timing_metadata.get("logical_time", 0)),
        }

        context = {
            "request": envelope.to_dict(),
            **metadata,
        }
        span = self.engine.telemetry.start_span(
            name=f"distributed_service.{operation}",
            subsystem="distributed-service",
            operation=operation,
            logical_time=int(metadata["logical_time"]),
            envelope_id=envelope.envelope_id,
            attributes={"remote_instance_id": metadata["remote_instance_id"]},
        )
        self._run_safety("pre", context)
        self._run_verification("pre", context)
        try:
            result = router(payload, metadata, envelope)
        except DistributedServiceError:
            raise
        except Exception as exc:
            raise DistributedServiceRoutingError(
                code="E-SUT-DS-ROUTE-FAILED",
                message="distributed service routing failed",
                details={"operation": operation, "error": str(exc)},
            ) from exc

        response = self._build_response_envelope(
            operation=operation,
            payload={
                "status": "ok",
                "operation": operation,
                "result": self._normalize_result(result),
            },
            request=envelope,
            logical_time=metadata["logical_time"],
            remote_instance=metadata["remote_instance_id"],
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
            subsystem="distributed-service",
            operation=operation,
            message="distributed request handled",
            logical_time=int(metadata["logical_time"]),
            metadata={
                "request_id": envelope.envelope_id,
                "remote_instance_id": metadata["remote_instance_id"],
                "visibility": {"mode": "public", "exported": True},
            },
            safety_metadata={"privacy_mode": "public"},
            envelope_id=envelope.envelope_id,
        )
        self.engine.telemetry.increment_counter(
            "sutarti_distributed_service_requests_total",
            labels={"operation": operation.replace("-", "_")},
        )
        self._run_verification("post", context)
        self._run_safety("post", context)
        return response

    def _parse_remote_request_envelope(self, operation: str, request: CommunicationEnvelope | dict[str, Any]) -> CommunicationEnvelope:
        try:
            envelope = self.verifier.verify_envelope(
                request,
                require_signature=True,
                expected_signer_id="sutarti.engine.distributed_service.client",
                seen_freshness=self.seen_remote_freshness,
            )
        except Exception as exc:
            raise DistributedServiceVerificationError(
                code="E-SUT-DS-REQUEST-MALFORMED",
                message="remote request envelope is invalid",
                details={"operation": operation, "error": str(exc)},
            ) from exc

        if envelope.envelope_version != "1.0":
            raise DistributedServiceSafetyError(
                code="E-SUT-DS-SAFETY-VERSION",
                message="unsupported envelope version",
                details={"envelope_version": envelope.envelope_version},
            )

        canonical_payload = self.serializer.canonical_projection(envelope.canonical_message())
        if canonical_payload.get("envelope_id") != envelope.envelope_id:
            raise DistributedServiceVerificationError(
                code="E-SUT-DS-REQUEST-MALFORMED",
                message="remote request canonicalization mismatch",
            )

        self._enforce_remote_policy(envelope)
        return envelope

    def _normalize_remote_envelope(
        self,
        envelope: CommunicationEnvelope | dict[str, Any],
        *,
        expected_signer_id: str,
    ) -> CommunicationEnvelope:
        try:
            normalized = self.verifier.verify_envelope(
                envelope,
                require_signature=True,
                expected_signer_id=expected_signer_id,
            )
        except Exception as exc:
            raise DistributedServiceVerificationError(
                code="E-SUT-DS-REQUEST-MALFORMED",
                message="remote envelope normalization failed",
                details={"error": str(exc)},
            ) from exc
        self._enforce_remote_policy(normalized)
        return normalized

    def _enforce_remote_policy(self, envelope: CommunicationEnvelope) -> None:
        metadata = envelope.metadata if isinstance(envelope.metadata, dict) else {}
        visibility = metadata.get("visibility", {}) if isinstance(metadata, dict) else {}
        transport = metadata.get("transport", {}) if isinstance(metadata, dict) else {}

        if not isinstance(visibility, dict):
            raise DistributedServiceSafetyError(
                code="E-SUT-DS-SAFETY-METADATA",
                message="visibility metadata must be a mapping",
            )
        mode = str(visibility.get("mode", "private"))
        exported = bool(visibility.get("exported", False))
        if mode not in {"public", "explicit_export"}:
            raise DistributedServiceSafetyError(
                code="E-SUT-DS-SAFETY-PRIVACY",
                message="distributed requests must be public or explicit_export",
                details={"mode": mode},
            )
        if not exported:
            raise DistributedServiceSafetyError(
                code="E-SUT-DS-SAFETY-PRIVACY",
                message="distributed requests must be exported",
            )

        if not isinstance(transport, dict):
            raise DistributedServiceSafetyError(
                code="E-SUT-DS-SAFETY-METADATA",
                message="transport metadata must be a mapping",
            )
        if str(transport.get("kind", "remote")) != "remote":
            raise DistributedServiceSafetyError(
                code="E-SUT-DS-SAFETY-IDENTITY",
                message="distributed service accepts remote transport only",
            )
        tls_version = str(transport.get("tls_version", "")).strip()
        mtls = bool(transport.get("mtls", False))
        peer_identity = str(transport.get("peer_identity", "")).strip()
        attestation = transport.get("attestation", {})
        if not tls_version or not mtls or not peer_identity or not isinstance(attestation, dict):
            raise DistributedServiceSafetyError(
                code="E-SUT-DS-SAFETY-PRIVACY",
                message="distributed service requires tls/mtls transport attestation",
            )

        signature_block = envelope.signature_block if isinstance(envelope.signature_block, dict) else {}
        correlation_signature = str(signature_block.get("correlation_signature", "")).strip()
        if not correlation_signature:
            raise DistributedServiceSafetyError(
                code="E-SUT-DS-SAFETY-PRIVACY",
                message="distributed service requires correlation signature",
            )

    def _build_response_envelope(
        self,
        *,
        operation: str,
        payload: dict[str, Any],
        request: CommunicationEnvelope,
        logical_time: int,
        remote_instance: str,
    ) -> CommunicationEnvelope:
        envelope = CommunicationEnvelope.build(
            payload=self.serializer.canonical_projection(payload),
            metadata={
                "visibility": {"mode": "public", "exported": True},
                "transport": {"channel": "distributed-service", "kind": "remote"},
                "operation": operation,
                "request_id": request.envelope_id,
            },
            provenance={
                "source_instance": self.engine.state.registry_hub.local_instance_id,
                "source_component": "distributed_service",
                "lineage": f"{request.envelope_id}:{operation}",
            },
            timing_metadata={"logical_time": logical_time, "replay_counter": int(request.timing_metadata.get("replay_counter", 0)) + 1},
            safety_metadata={"enforcement_profile": "distributed_service", "privacy_mode": "public"},
        )
        signed = self.signer.sign_envelope(
            envelope,
            require_signature=True,
            signer_id="sutarti.engine.distributed_service",
        )
        self.verifier.verify_envelope(
            signed,
            require_signature=True,
            expected_signer_id="sutarti.engine.distributed_service",
        )
        self.transport.send(signed)
        return signed

    def _route_receive_remote_envelope(
        self,
        payload: dict[str, Any],
        metadata: dict[str, Any],
        envelope: CommunicationEnvelope,
    ) -> Any:
        operation = str(payload.get("operation", ""))
        if operation == "remote_registry_sync":
            return self._route_remote_registry_sync(payload, metadata, envelope)
        if operation == "remote_execution":
            return self._route_remote_execution(payload, metadata, envelope)
        if operation == "remote_substrate_access":
            return self._route_remote_substrate_access(payload, metadata, envelope)
        if operation == "remote_communication_envelope":
            request_envelope = payload.get("envelope")
            if request_envelope is None:
                raise DistributedServiceRoutingError(
                    code="E-SUT-DS-ROUTE-CROSS-INSTANCE",
                    message="remote_communication_envelope operation requires envelope payload",
                )
            return self.engine.route_cross_instance(
                "remote_communication_envelope",
                request_envelope,
                remote_instance_id=metadata["remote_instance_id"],
                remote_version=metadata["remote_version"],
                logical_time=int(metadata["logical_time"]),
                expected_signer_id=str(payload.get("expected_signer_id", "sutarti.engine.sync")),
            )
        raise DistributedServiceRoutingError(
            code="E-SUT-DS-ROUTE-NONDETERMINISTIC",
            message="unknown remote operation",
            details={"operation": operation},
        )

    def _route_remote_registry_sync(
        self,
        payload: dict[str, Any],
        metadata: dict[str, Any],
        envelope: CommunicationEnvelope,
    ) -> Any:
        from ..sync.sync_messages import SyncMessage

        messages = payload.get("messages", [])
        if not isinstance(messages, list):
            raise DistributedServiceRoutingError(
                code="E-SUT-DS-ROUTE-CROSS-INSTANCE",
                message="remote_registry_sync requires messages list",
            )
        normalized_messages: list[SyncMessage] = []
        for message in messages:
            if not isinstance(message, dict):
                raise DistributedServiceRoutingError(
                    code="E-SUT-DS-ROUTE-CROSS-INSTANCE",
                    message="remote_registry_sync messages must be mappings",
                )
            sync_message = SyncMessage(
                mode=str(message.get("mode", "push")),
                message_type=str(message.get("message_type", "registry_delta")),
                source=str(message.get("source", metadata["remote_instance_id"])),
                target=message.get("target"),
                family=str(message.get("family", "workspace")),
                entries=list(message.get("entries", [])),
                registry_id=str(message.get("registry_id", "")),
                payload=dict(message.get("payload", {})) if isinstance(message.get("payload", {}), dict) else {},
                provenance=dict(message.get("provenance", {})) if isinstance(message.get("provenance", {}), dict) else {},
                timing_metadata={
                    "logical_time": int(message.get("logical_time", metadata["logical_time"])),
                    "cadence": int(message.get("cadence", 0)),
                },
                hops=int(message.get("hops", 0)),
                max_hops=int(message.get("max_hops", 0)),
                metadata=dict(message.get("metadata", {})) if isinstance(message.get("metadata", {}), dict) else {},
            )
            normalized_messages.append(sync_message.canonicalize().sign())
        return self.engine.route_cross_instance(
            "remote_registry_sync",
            normalized_messages,
            remote_instance_id=metadata["remote_instance_id"],
            remote_version=metadata["remote_version"],
            logical_time=int(metadata["logical_time"]),
        )

    def _route_remote_execution(
        self,
        payload: dict[str, Any],
        metadata: dict[str, Any],
        envelope: CommunicationEnvelope,
    ) -> Any:
        local_envelope = payload.get("local_envelope")
        remote_claim = payload.get("remote_claim")
        if not isinstance(local_envelope, dict) or not isinstance(remote_claim, dict):
            raise DistributedServiceRoutingError(
                code="E-SUT-DS-ROUTE-CROSS-INSTANCE",
                message="remote_execution requires local_envelope and remote_claim mappings",
            )
        return self.engine.route_cross_instance(
            "remote_execution_envelope",
            {"local_envelope": local_envelope, "remote_claim": remote_claim},
            remote_instance_id=metadata["remote_instance_id"],
            remote_version=metadata["remote_version"],
            logical_time=int(metadata["logical_time"]),
        )

    def _route_remote_substrate_access(
        self,
        payload: dict[str, Any],
        metadata: dict[str, Any],
        envelope: CommunicationEnvelope,
    ) -> Any:
        return self.engine.route_cross_instance(
            "remote_substrate_access",
            payload,
            remote_instance_id=metadata["remote_instance_id"],
            remote_version=metadata["remote_version"],
            logical_time=int(metadata["logical_time"]),
        )

    def _run_safety(self, phase: str, context: dict[str, Any]) -> None:
        hooks = self.safety_hooks.get(phase)
        if not isinstance(hooks, list) or not hooks:
            raise DistributedServiceSafetyError(
                code="E-SUT-DS-SAFETY-HOOK",
                message="missing safety hooks for phase",
                details={"phase": phase},
            )
        for hook in hooks:
            try:
                hook(context)
            except DistributedServiceError:
                raise
            except Exception as exc:
                raise DistributedServiceSafetyError(
                    code="E-SUT-DS-SAFETY",
                    message="distributed safety hook rejected context",
                    details={"phase": phase, "error": str(exc)},
                ) from exc

    def _run_verification(self, phase: str, context: dict[str, Any]) -> None:
        hooks = self.verification_hooks.get(phase)
        if not isinstance(hooks, list) or not hooks:
            raise DistributedServiceVerificationError(
                code="E-SUT-DS-VERIFY-HOOK",
                message="missing verification hooks for phase",
                details={"phase": phase},
            )
        for hook in hooks:
            try:
                hook(context)
            except DistributedServiceError:
                raise
            except Exception as exc:
                raise DistributedServiceVerificationError(
                    code="E-SUT-DS-VERIFY",
                    message="distributed verification hook rejected context",
                    details={"phase": phase, "error": str(exc)},
                ) from exc

    def _default_safety_hook(self, context: dict[str, Any]) -> None:
        if not isinstance(context, dict):
            raise DistributedServiceSafetyError(
                code="E-SUT-DS-SAFETY",
                message="safety context must be a mapping",
            )
        logical_time = context.get("logical_time")
        if logical_time is not None and (not isinstance(logical_time, int) or logical_time < 0):
            raise DistributedServiceSafetyError(
                code="E-SUT-DS-SAFETY",
                message="logical_time must be non-negative integer",
            )
        remote_instance = str(context.get("remote_instance_id", ""))
        local_instance = self.engine.state.registry_hub.local_instance_id if self.engine.state.registry_hub is not None else ""
        if remote_instance and local_instance and remote_instance == local_instance:
            raise DistributedServiceSafetyError(
                code="E-SUT-DS-SAFETY-CROSS-INSTANCE",
                message="distributed calls require distinct remote instance",
            )

    def _default_verification_hook(self, context: dict[str, Any]) -> None:
        if not isinstance(context, dict):
            raise DistributedServiceVerificationError(
                code="E-SUT-DS-VERIFY",
                message="verification context must be a mapping",
            )
        if "operation" not in context:
            raise DistributedServiceVerificationError(
                code="E-SUT-DS-VERIFY",
                message="verification context missing operation",
            )

    def _ensure_running(self, operation: str) -> None:
        if self.phase != "running":
            raise DistributedServiceLifecycleError(
                code="E-SUT-DS-LIFECYCLE",
                message="distributed service must be running",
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
        raise DistributedServiceRoutingError(
            code="E-SUT-DS-ROUTE-NONCANONICAL",
            message="route produced non-canonical value type",
            details={"type": type(value).__name__},
        )


__all__ = ["DistributedEngineService"]
