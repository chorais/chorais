from __future__ import annotations

from dataclasses import dataclass, field
from typing import Protocol
from typing import Any

from .crypto import CommunicationKeyManager
from .envelope import CommunicationEnvelope
from .errors import CommunicationContractError, CommunicationSafetyError


class TransportAdapter(Protocol):
    def send(self, envelope: CommunicationEnvelope) -> CommunicationEnvelope: ...

    def receive(self) -> CommunicationEnvelope | None: ...


_TRANSPORT_METADATA_BLOCKLIST: frozenset[str] = frozenset(
    {
        "socket_fd",
        "tcp_session_id",
        "hop_trace",
        "raw_endpoint",
    }
)


def _sanitize_transport_metadata(envelope: CommunicationEnvelope) -> CommunicationEnvelope:
    transport_metadata = envelope.metadata.get("transport", {}) if isinstance(envelope.metadata, dict) else {}
    if not isinstance(transport_metadata, dict):
        raise CommunicationSafetyError(
            code="E-SUT-SAFE-COMM-TRANSPORT",
            message="transport metadata must be a mapping",
        )

    leaked = sorted(key for key in transport_metadata.keys() if key in _TRANSPORT_METADATA_BLOCKLIST)
    if leaked:
        raise CommunicationSafetyError(
            code="E-SUT-SAFE-COMM-TRANSPORT",
            message="transport metadata leakage detected",
            details={"leaked_keys": leaked},
        )

    safe_transport = {k: transport_metadata[k] for k in sorted(transport_metadata.keys())}
    transport_kind = str(safe_transport.get("kind", "local"))
    if transport_kind == "remote":
        tls_version = str(safe_transport.get("tls_version", "")).strip()
        mtls = bool(safe_transport.get("mtls", False))
        peer_identity = str(safe_transport.get("peer_identity", "")).strip()
        if not tls_version or not mtls or not peer_identity:
            raise CommunicationSafetyError(
                code="E-SUT-SAFE-COMM-TRANSPORT",
                message="remote transport requires tls_version, mtls=true, and peer_identity",
            )

        attestation = safe_transport.get("attestation", {})
        if not isinstance(attestation, dict):
            raise CommunicationSafetyError(
                code="E-SUT-SAFE-COMM-TRANSPORT",
                message="remote transport requires cryptographic attestation",
            )
        key_manager = CommunicationKeyManager()
        signer_id = str(envelope.signature_block.get("signer_id", "")).strip()
        if not signer_id:
            raise CommunicationSafetyError(
                code="E-SUT-SAFE-COMM-TRANSPORT",
                message="transport attestation requires signed envelope context",
            )
        attestation_payload = {
            "scope": "transport",
            "channel": str(safe_transport.get("channel", "")),
            "kind": "remote",
            "tls_version": tls_version,
            "mtls": mtls,
            "peer_identity": peer_identity,
            "signer_id": signer_id,
            "envelope_id": envelope.envelope_id,
            "logical_time": int(envelope.timing_metadata.get("logical_time", 0)),
            "replay_counter": int(envelope.timing_metadata.get("replay_counter", 0)),
        }
        if not key_manager.verify_transport_attestation(attestation_payload, attestation):
            raise CommunicationSafetyError(
                code="E-SUT-SAFE-COMM-TRANSPORT",
                message="remote transport attestation mismatch",
            )
    envelope.metadata["transport"] = safe_transport
    return envelope


@dataclass(slots=True)
class LoopbackTransport:
    inbox: list[CommunicationEnvelope] = field(default_factory=list)
    transport_kind: str = "local"

    def send(self, envelope: Any) -> CommunicationEnvelope:
        if not isinstance(envelope, CommunicationEnvelope):
            raise CommunicationContractError(
                code="E-SUT-SAFE-COMM-TRANSPORT",
                message="transport expects CommunicationEnvelope",
            )
        envelope = _sanitize_transport_metadata(envelope)
        self.inbox.append(envelope)
        return envelope

    def receive(self) -> CommunicationEnvelope | None:
        if not self.inbox:
            return None
        return self.inbox.pop(0)


@dataclass(slots=True)
class RemoteTransport:
    inbox: list[CommunicationEnvelope] = field(default_factory=list)
    transport_kind: str = "remote"

    def send(self, envelope: Any) -> CommunicationEnvelope:
        if not isinstance(envelope, CommunicationEnvelope):
            raise CommunicationContractError(
                code="E-SUT-SAFE-COMM-TRANSPORT",
                message="transport expects CommunicationEnvelope",
            )
        envelope = _sanitize_transport_metadata(envelope)
        envelope.metadata.setdefault("transport", {})
        envelope.metadata["transport"]["kind"] = self.transport_kind
        self.inbox.append(envelope)
        return envelope

    def receive(self) -> CommunicationEnvelope | None:
        if not self.inbox:
            return None
        return self.inbox.pop(0)


def equivalent_across_transports(left: CommunicationEnvelope, right: CommunicationEnvelope) -> bool:
    left_projection = left.canonical_projection()
    right_projection = right.canonical_projection()

    left_transport = left_projection.get("metadata", {}).get("transport", {})
    right_transport = right_projection.get("metadata", {}).get("transport", {})
    if isinstance(left_transport, dict):
        left_transport.pop("kind", None)
    if isinstance(right_transport, dict):
        right_transport.pop("kind", None)

    return left_projection == right_projection


__all__ = [
    "LoopbackTransport",
    "RemoteTransport",
    "TransportAdapter",
    "equivalent_across_transports",
]
