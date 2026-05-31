from __future__ import annotations

from dataclasses import dataclass, field
from typing import Protocol
from typing import Any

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
