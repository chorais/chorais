from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from ..communication.serializer import CanonicalSerializer
from ..communication.signer import CanonicalSigner
from ..communication.errors import CommunicationContractError
from .contracts import canonical_family_name, canonicalize_entry, choose_precedence
from .errors import RegistryContractError

_SYNC_KINDS: frozenset[str] = frozenset({"push", "pull", "gossip", "event-driven"})
_SYNC_MESSAGE_TYPES: frozenset[str] = frozenset(
    {
        "registry_snapshot",
        "registry_delta",
        "registry_ack",
        "registry_revocation",
        "registry_conflict",
        "registry_checkpoint",
    }
)


@dataclass(slots=True)
class RegistrySyncAdapter:
    local_instance_id: str = "local"

    def sync(
        self,
        payload: Any,
        *,
        families: dict[str, dict[str, list[dict[str, Any]]]],
    ) -> dict[str, Any]:
        if not isinstance(payload, dict):
            raise RegistryContractError(
                code="E-SUT-REG-SYNC-CONFLICT",
                message="sync payload must be a mapping",
            )

        mode = str(payload.get("mode", ""))
        message_type = str(payload.get("message_type", ""))
        if mode not in _SYNC_KINDS:
            raise RegistryContractError(
                code="E-SUT-REG-SYNC-CONFLICT",
                message="unsupported sync mode",
                details={"mode": mode},
            )
        if message_type not in _SYNC_MESSAGE_TYPES:
            raise RegistryContractError(
                code="E-SUT-REG-SYNC-CONFLICT",
                message="unsupported sync message type",
                details={"message_type": message_type},
            )

        self._validate_message_integrity(payload)

        if message_type == "registry_snapshot":
            return self._apply_snapshot(payload, families)
        if message_type == "registry_delta":
            return self._apply_delta(payload, families)
        if message_type == "registry_revocation":
            return self._apply_revocation(payload, families)
        if message_type == "registry_conflict":
            return self._apply_conflict(payload, families)

        # Ack/checkpoint are no-op but deterministic.
        return {"status": "accepted", "mode": mode, "message_type": message_type, "changes": 0}

    def _validate_message_integrity(self, payload: dict[str, Any]) -> None:
        serializer = CanonicalSerializer()
        signer = CanonicalSigner()
        expected_hash = payload.get("claim_hash")
        expected_signature = payload.get("signature")
        signer_id = str(payload.get("signer_id", "")).strip()
        message = {
            "mode": payload.get("mode"),
            "message_type": payload.get("message_type"),
            "family": payload.get("family"),
            "entries": payload.get("entries"),
            "entry": payload.get("entry"),
            "registry_id": payload.get("registry_id"),
            "metadata": payload.get("metadata"),
            "source": payload.get("source"),
            "target": payload.get("target"),
            "payload": payload.get("payload"),
        }
        # Canonical serialization is invoked to guarantee deterministic projection.
        serializer.serialize(message)
        if expected_hash is None or expected_signature is None or not signer_id:
            raise RegistryContractError(
                code="E-SUT-REG-SYNC-CONFLICT",
                message="sync message requires claim_hash, signature, and signer_id",
            )

        canonical_hash = signer.canonical_hash(message, apply_redaction=False)
        if str(expected_hash) != canonical_hash:
            raise RegistryContractError(
                code="E-SUT-REG-SYNC-CONFLICT",
                message="sync message hash or signature mismatch",
            )

        try:
            _, _, detached = signer.key_manager.decode_signature(str(expected_signature))
        except CommunicationContractError as exc:
            raise RegistryContractError(
                code="E-SUT-REG-SYNC-CONFLICT",
                message="sync message hash or signature mismatch",
            ) from exc

        signature_payload = {
            "scope": "registry_sync",
            "claim_hash": canonical_hash,
            "signer_id": signer_id,
            "mode": str(message.get("mode", "")),
            "message_type": str(message.get("message_type", "")),
            "source": str(message.get("source", "")),
            "target": str(message.get("target", "")),
            "family": str(message.get("family", "")),
            "registry_id": str(message.get("registry_id", "")),
        }
        if not signer.key_manager.verify_payload(signature_payload, detached, apply_redaction=False):
            raise RegistryContractError(
                code="E-SUT-REG-SYNC-CONFLICT",
                message="sync message hash or signature mismatch",
            )

    def _apply_snapshot(
        self,
        payload: dict[str, Any],
        families: dict[str, dict[str, list[dict[str, Any]]]],
    ) -> dict[str, Any]:
        family = canonical_family_name(str(payload.get("family", "")))
        entries = payload.get("entries")
        if not isinstance(entries, list):
            raise RegistryContractError(
                code="E-SUT-REG-SYNC-CONFLICT",
                message="snapshot entries must be a list",
            )

        new_family: dict[str, list[dict[str, Any]]] = {}
        for entry in sorted(entries, key=lambda item: str(item.get("registry_id", ""))):
            if not isinstance(entry, dict):
                raise RegistryContractError(
                    code="E-SUT-REG-SYNC-CONFLICT",
                    message="snapshot entry must be a mapping",
                )
            normalized = canonicalize_entry(family, entry, local_instance_id=self.local_instance_id)
            new_family.setdefault(normalized["registry_id"], []).append(normalized)
        families[family] = new_family
        return {"status": "applied", "mode": payload.get("mode"), "message_type": "registry_snapshot", "changes": len(entries)}

    def _apply_delta(
        self,
        payload: dict[str, Any],
        families: dict[str, dict[str, list[dict[str, Any]]]],
    ) -> dict[str, Any]:
        family = canonical_family_name(str(payload.get("family", "")))
        entries = payload.get("entries")
        if not isinstance(entries, list):
            raise RegistryContractError(
                code="E-SUT-REG-SYNC-CONFLICT",
                message="delta entries must be a list",
            )

        target = families.setdefault(family, {})
        for entry in sorted(entries, key=lambda item: str(item.get("registry_id", ""))):
            if not isinstance(entry, dict):
                raise RegistryContractError(
                    code="E-SUT-REG-SYNC-CONFLICT",
                    message="delta entry must be a mapping",
                )
            normalized = canonicalize_entry(family, entry, local_instance_id=self.local_instance_id)
            bucket = target.setdefault(normalized["registry_id"], [])
            bucket.append(normalized)
            bucket.sort(key=lambda item: (str(item.get("registry_version", "0.0.0")), str(item.get("claim_hash", ""))))
        return {"status": "applied", "mode": payload.get("mode"), "message_type": "registry_delta", "changes": len(entries)}

    def _apply_revocation(
        self,
        payload: dict[str, Any],
        families: dict[str, dict[str, list[dict[str, Any]]]],
    ) -> dict[str, Any]:
        family = canonical_family_name(str(payload.get("family", "")))
        registry_id = str(payload.get("registry_id", ""))
        if not registry_id:
            raise RegistryContractError(
                code="E-SUT-REG-SYNC-REVOCATION",
                message="revocation requires registry_id",
            )
        target = families.setdefault(family, {})
        entries = target.get(registry_id, [])
        if not entries:
            raise RegistryContractError(
                code="E-SUT-REG-SYNC-REVOCATION",
                message="cannot revoke missing registry entry",
                details={"family": family, "registry_id": registry_id},
            )
        for entry in entries:
            entry["revoked"] = True
            metadata = entry.setdefault("metadata", {})
            if isinstance(metadata, dict):
                metadata["revocation"] = {"status": "tombstoned"}
        return {"status": "applied", "mode": payload.get("mode"), "message_type": "registry_revocation", "changes": len(entries)}

    def _apply_conflict(
        self,
        payload: dict[str, Any],
        families: dict[str, dict[str, list[dict[str, Any]]]],
    ) -> dict[str, Any]:
        family = canonical_family_name(str(payload.get("family", "")))
        registry_id = str(payload.get("registry_id", ""))
        target = families.setdefault(family, {})
        entries = target.get(registry_id, [])
        if len(entries) < 2:
            return {"status": "accepted", "mode": payload.get("mode"), "message_type": "registry_conflict", "changes": 0}

        winner = choose_precedence(entries, local_instance_id=self.local_instance_id)
        target[registry_id] = [winner]
        return {"status": "applied", "mode": payload.get("mode"), "message_type": "registry_conflict", "changes": len(entries) - 1}


__all__ = ["RegistrySyncAdapter"]
