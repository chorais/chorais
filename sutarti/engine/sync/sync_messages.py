from __future__ import annotations

from dataclasses import asdict
from dataclasses import dataclass, field
from typing import Any

from ..communication.serializer import CanonicalSerializer
from ..communication.signer import CanonicalSigner
from ..communication.errors import CommunicationContractError
from .errors import SyncContractError

SYNC_MODES: frozenset[str] = frozenset({"push", "pull", "gossip", "event-driven"})
SYNC_MESSAGE_TYPES: frozenset[str] = frozenset(
    {
        "registry_snapshot",
        "registry_delta",
        "registry_ack",
        "registry_revocation",
        "registry_conflict",
        "registry_checkpoint",
    }
)


def _canonical_entries(entries: list[dict[str, Any]]) -> list[dict[str, Any]]:
    serializer = CanonicalSerializer()
    normalized: list[dict[str, Any]] = []
    for entry in entries:
        if not isinstance(entry, dict):
            raise SyncContractError(
                code="E-SUT-SYNC-MESSAGE",
                message="entries must contain mappings only",
            )
        normalized.append(serializer.canonical_projection(entry))
    return sorted(
        normalized,
        key=lambda item: (
            str(item.get("registry_id", "")),
            str(item.get("claim_hash", "")),
            str(item.get("registry_version", "")),
        ),
    )


@dataclass(slots=True)
class SyncMessage:
    mode: str
    message_type: str
    source: str
    target: str | None = None
    family: str = ""
    entries: list[dict[str, Any]] = field(default_factory=list)
    registry_id: str = ""
    payload: dict[str, Any] = field(default_factory=dict)
    provenance: dict[str, Any] = field(default_factory=dict)
    timing_metadata: dict[str, Any] = field(default_factory=dict)
    hops: int = 0
    max_hops: int = 0
    metadata: dict[str, Any] = field(default_factory=dict)
    claim_hash: str = ""
    signature: str = ""
    signer_id: str = ""

    def canonicalize(self) -> "SyncMessage":
        self.validate()
        serializer = CanonicalSerializer()
        self.entries = _canonical_entries(self.entries)
        self.payload = serializer.canonical_projection(dict(self.payload)) if self.payload else {}
        self.metadata = serializer.canonical_projection(dict(self.metadata)) if self.metadata else {}
        self.provenance = serializer.canonical_projection(self._canonical_provenance())
        self.timing_metadata = serializer.canonical_projection(self._canonical_timing())
        return self

    def validate(self) -> None:
        if self.mode not in SYNC_MODES:
            raise SyncContractError(
                code="E-SUT-SAFE-SYNC-CONFLICT",
                message="unsupported sync mode",
                details={"mode": self.mode},
            )
        if self.message_type not in SYNC_MESSAGE_TYPES:
            raise SyncContractError(
                code="E-SUT-SAFE-SYNC-CONFLICT",
                message="unsupported sync message type",
                details={"message_type": self.message_type},
            )
        if not self.source:
            raise SyncContractError(
                code="E-SUT-SAFE-IDENTITY",
                message="source instance is required",
            )
        if self.message_type in {
            "registry_snapshot",
            "registry_delta",
            "registry_revocation",
            "registry_conflict",
            "registry_checkpoint",
        } and not self.family:
            raise SyncContractError(
                code="E-SUT-SAFE-IDENTITY",
                message="family is required for registry sync messages",
                details={"message_type": self.message_type},
            )
        if self.message_type in {"registry_snapshot", "registry_delta"} and not isinstance(self.entries, list):
            raise SyncContractError(
                code="E-SUT-SAFE-METADATA",
                message="entries must be a list",
            )
        if self.message_type in {"registry_revocation", "registry_conflict"} and not self.registry_id:
            raise SyncContractError(
                code="E-SUT-SAFE-SYNC-REVOCATION",
                message="registry_id is required",
                details={"message_type": self.message_type},
            )

    def sign(self, signer_id: str = "sutarti.engine.sync") -> "SyncMessage":
        signer = CanonicalSigner()
        projection = self.canonical_projection()
        digest = signer.canonical_hash(projection, apply_redaction=False)
        self.claim_hash = digest
        self.signer_id = signer_id
        detached = signer.key_manager.sign_payload(
            self._signature_payload(claim_hash=digest, signer_id=signer_id),
            apply_redaction=False,
        )
        self.signature = signer.key_manager.encode_signature(detached)
        return self

    def verify_integrity(self) -> None:
        signer = CanonicalSigner()
        projection = self.canonical_projection()
        expected = signer.canonical_hash(projection, apply_redaction=False)
        if self.claim_hash != expected:
            raise SyncContractError(
                code="E-SUT-SAFE-HASH-MISMATCH",
                message="sync message hash mismatch",
                details={"expected": expected, "actual": self.claim_hash},
            )
        if not self.signature:
            raise SyncContractError(
                code="E-SUT-SAFE-MISSING-SIGNATURE",
                message="sync message signature missing",
            )
        if not self.signer_id:
            raise SyncContractError(
                code="E-SUT-SAFE-MISSING-SIGNATURE",
                message="sync message signer_id missing",
            )
        try:
            _, _, detached = signer.key_manager.decode_signature(self.signature)
        except CommunicationContractError as exc:
            raise SyncContractError(
                code="E-SUT-SAFE-SIGNATURE-MISMATCH",
                message="sync message signature mismatch",
            ) from exc
        valid = signer.key_manager.verify_payload(
            self._signature_payload(claim_hash=expected, signer_id=self.signer_id),
            detached,
            apply_redaction=False,
        )
        if not valid:
            raise SyncContractError(
                code="E-SUT-SAFE-SIGNATURE-MISMATCH",
                message="sync message signature mismatch",
            )

    def canonical_projection(self) -> dict[str, Any]:
        serializer = CanonicalSerializer()
        projection = {
            "mode": self.mode,
            "message_type": self.message_type,
            "source": self.source,
            "target": self.target,
            "family": self.family,
            "entries": _canonical_entries(self.entries),
            "registry_id": self.registry_id,
            "payload": self.payload,
            "provenance": self._canonical_provenance(),
            "timing_metadata": self._canonical_timing(),
            "hops": self.hops,
            "max_hops": self.max_hops,
            "metadata": self.metadata,
        }
        return serializer.canonical_projection(projection)

    def to_registry_payload(self) -> dict[str, Any]:
        payload = {
            "mode": self.mode,
            "message_type": self.message_type,
            "family": self.family,
            "entries": list(self.entries),
            "registry_id": self.registry_id,
            "payload": dict(self.payload),
            "metadata": {
                **dict(self.metadata),
                "provenance": dict(self._canonical_provenance()),
                "timing_metadata": dict(self._canonical_timing()),
            },
            "claim_hash": self.claim_hash,
            "signature": self.signature,
            "signer_id": self.signer_id,
            "source": self.source,
            "target": self.target,
        }
        canonical_payload = CanonicalSerializer().canonical_projection(payload)

        # Registry sync adapter verifies only a canonical subset of fields.
        registry_projection = {
            "mode": canonical_payload.get("mode"),
            "message_type": canonical_payload.get("message_type"),
            "family": canonical_payload.get("family"),
            "entries": canonical_payload.get("entries"),
            "entry": canonical_payload.get("entry"),
            "registry_id": canonical_payload.get("registry_id"),
            "metadata": canonical_payload.get("metadata"),
            "source": canonical_payload.get("source"),
            "target": canonical_payload.get("target"),
            "payload": canonical_payload.get("payload"),
        }
        signer = CanonicalSigner()
        digest = signer.canonical_hash(registry_projection, apply_redaction=False)
        signer_id = self.signer_id or "sutarti.engine.sync"
        detached = signer.key_manager.sign_payload(
            {
                "scope": "registry_sync",
                "claim_hash": digest,
                "signer_id": signer_id,
                "mode": str(registry_projection.get("mode", "")),
                "message_type": str(registry_projection.get("message_type", "")),
                "source": str(registry_projection.get("source", "")),
                "target": str(registry_projection.get("target", "")),
                "family": str(registry_projection.get("family", "")),
                "registry_id": str(registry_projection.get("registry_id", "")),
            },
            apply_redaction=False,
        )
        canonical_payload["claim_hash"] = digest
        canonical_payload["signature"] = signer.key_manager.encode_signature(detached)
        canonical_payload["signer_id"] = signer_id
        return canonical_payload

    def _signature_payload(self, *, claim_hash: str, signer_id: str) -> dict[str, Any]:
        return {
            "scope": "sync_message",
            "claim_hash": claim_hash,
            "signer_id": signer_id,
            "mode": self.mode,
            "message_type": self.message_type,
            "source": self.source,
            "target": self.target,
            "family": self.family,
            "registry_id": self.registry_id,
        }

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    def _canonical_provenance(self) -> dict[str, Any]:
        provenance = dict(self.provenance)
        return {
            "source_instance": str(provenance.get("source_instance", self.source)),
            "target_instance": str(provenance.get("target_instance", self.target or self.source)),
            "lineage": str(provenance.get("lineage", f"{self.source}:{self.message_type}")),
        }

    def _canonical_timing(self) -> dict[str, Any]:
        timing = dict(self.timing_metadata)
        logical_time = timing.get("logical_time", 0)
        cadence = timing.get("cadence", 0)
        if not isinstance(logical_time, int) or logical_time < 0:
            raise SyncContractError(
                code="E-SUT-SAFE-SYNC-CONFLICT",
                message="logical_time must be non-negative integer",
            )
        if not isinstance(cadence, int) or cadence < 0:
            raise SyncContractError(
                code="E-SUT-SAFE-SYNC-CONFLICT",
                message="cadence must be non-negative integer",
            )
        return {
            "logical_time": logical_time,
            "cadence": cadence,
        }


__all__ = ["SYNC_MESSAGE_TYPES", "SYNC_MODES", "SyncMessage"]
