from __future__ import annotations

from dataclasses import asdict
from dataclasses import dataclass, field
from typing import Any

from .errors import CommunicationContractError
from .serializer import CanonicalSerializer


def _canonical_envelope_id(payload: dict[str, Any]) -> str:
    metadata = payload.get("metadata", {}) if isinstance(payload.get("metadata", {}), dict) else {}
    chorais_identity_hash = metadata.get("chorais_identity_hash")
    if isinstance(chorais_identity_hash, str) and chorais_identity_hash:
        return f"env-{chorais_identity_hash[:24]}"
    serializer = CanonicalSerializer()
    projection = serializer.canonical_projection(payload)
    raw_hash = serializer.serialize(projection, apply_redaction=False).hex()
    return f"env-{raw_hash[:24]}"


@dataclass(slots=True)
class CommunicationEnvelope:
    envelope_id: str
    envelope_version: str = "1.0"
    payload: Any = None
    metadata: dict[str, Any] = field(default_factory=dict)
    provenance: dict[str, Any] = field(default_factory=dict)
    timing_metadata: dict[str, Any] = field(default_factory=dict)
    safety_metadata: dict[str, Any] = field(default_factory=dict)
    signature_block: dict[str, Any] = field(default_factory=dict)

    @classmethod
    def build(
        cls,
        *,
        payload: Any,
        metadata: dict[str, Any] | None = None,
        provenance: dict[str, Any] | None = None,
        timing_metadata: dict[str, Any] | None = None,
        safety_metadata: dict[str, Any] | None = None,
        envelope_version: str = "1.0",
        strict_delegation: bool = False,
        delegation_component: str | None = None,
    ) -> "CommunicationEnvelope":
        metadata_block = dict(metadata or {})
        chorais_identity = metadata_block.get("chorais_identity", {}) if isinstance(metadata_block.get("chorais_identity", {}), dict) else {}
        if "hash" in chorais_identity and "chorais_identity_hash" not in metadata_block:
            metadata_block["chorais_identity_hash"] = str(chorais_identity.get("hash", ""))
        if strict_delegation:
            delegation = metadata_block.get("delegation", {}) if isinstance(metadata_block.get("delegation", {}), dict) else {}
            identity_replay_required = delegation_component == "identity_replay" or str(delegation.get("identity_replay", "")).lower() == "chorais"
            if identity_replay_required and not str(metadata_block.get("chorais_identity_hash", "")).strip():
                raise CommunicationContractError(
                    code="E-SUT-DELEGATION-IDENTITY",
                    message="identity delegation strict mode requires chorais_identity_hash",
                )
        provenance_block = cls._canonical_provenance(provenance)
        timing_block = cls._canonical_timing_metadata(timing_metadata)
        safety_block = cls._canonical_safety_metadata(safety_metadata)
        baseline = {
            "envelope_version": envelope_version,
            "payload": payload,
            "metadata": metadata_block,
            "provenance": provenance_block,
            "timing_metadata": timing_block,
            "safety_metadata": safety_block,
            "signature_block": {},
        }
        envelope_id = _canonical_envelope_id(baseline)
        return cls(
            envelope_id=envelope_id,
            envelope_version=envelope_version,
            payload=payload,
            metadata=metadata_block,
            provenance=provenance_block,
            timing_metadata=timing_block,
            safety_metadata=safety_block,
            signature_block={},
        )

    @staticmethod
    def _canonical_provenance(provenance: dict[str, Any] | None) -> dict[str, Any]:
        data = dict(provenance or {})
        source_instance = str(data.get("source_instance", "local"))
        source_component = str(data.get("source_component", "communication"))
        return {
            "source_instance": source_instance,
            "source_component": source_component,
            "lineage": str(data.get("lineage", f"{source_instance}:{source_component}")),
        }

    @staticmethod
    def _canonical_timing_metadata(timing_metadata: dict[str, Any] | None) -> dict[str, Any]:
        data = dict(timing_metadata or {})
        logical_time = data.get("logical_time", 0)
        if not isinstance(logical_time, int) or logical_time < 0:
            raise CommunicationContractError(
                code="E-SUT-SAFE-COMM-ENVELOPE",
                message="logical_time must be a non-negative integer",
            )
        return {
            "logical_time": logical_time,
            "freshness_window": int(data.get("freshness_window", 0)),
            "replay_counter": int(data.get("replay_counter", 0)),
        }

    @staticmethod
    def _canonical_safety_metadata(safety_metadata: dict[str, Any] | None) -> dict[str, Any]:
        data = dict(safety_metadata or {})
        return {
            "enforcement_profile": str(data.get("enforcement_profile", "default")),
            "privacy_mode": str(data.get("privacy_mode", "private")),
            "safety_flags": list(data.get("safety_flags", [])),
        }

    def canonical_projection(self) -> dict[str, Any]:
        serializer = CanonicalSerializer()
        projection = {
            "envelope_id": self.envelope_id,
            "envelope_version": self.envelope_version,
            "payload": self.payload,
            "metadata": self.metadata,
            "provenance": self.provenance,
            "timing_metadata": self.timing_metadata,
            "safety_metadata": self.safety_metadata,
        }
        return serializer.canonical_projection(projection)

    def canonical_message(self) -> dict[str, Any]:
        serializer = CanonicalSerializer()
        message = self.canonical_projection()
        message["signature_block"] = serializer.canonicalize(dict(self.signature_block), apply_redaction=False)
        return serializer.canonical_projection(message)

    def validate(self) -> None:
        if not self.envelope_id.startswith("env-"):
            raise CommunicationContractError(
                code="E-SUT-SAFE-COMM-ENVELOPE",
                message="envelope_id is malformed",
            )
        if self.envelope_version != "1.0":
            raise CommunicationContractError(
                code="E-SUT-SAFE-COMM-ENVELOPE",
                message="unsupported envelope_version",
                details={"envelope_version": self.envelope_version},
            )
        if not isinstance(self.metadata, dict):
            raise CommunicationContractError(
                code="E-SUT-SAFE-COMM-ENVELOPE",
                message="metadata must be a mapping",
            )
        if not isinstance(self.provenance, dict):
            raise CommunicationContractError(
                code="E-SUT-SAFE-COMM-ENVELOPE",
                message="provenance must be a mapping",
            )
        if not isinstance(self.timing_metadata, dict):
            raise CommunicationContractError(
                code="E-SUT-SAFE-COMM-ENVELOPE",
                message="timing_metadata must be a mapping",
            )
        if not isinstance(self.safety_metadata, dict):
            raise CommunicationContractError(
                code="E-SUT-SAFE-COMM-ENVELOPE",
                message="safety_metadata must be a mapping",
            )

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


__all__ = ["CommunicationEnvelope"]
