from __future__ import annotations

from dataclasses import asdict
from dataclasses import is_dataclass
from typing import Any
from typing import Callable

from .envelope import CommunicationEnvelope
from .errors import CommunicationContractError, CommunicationVerificationError
from .serializer import CanonicalSerializer
from .signer import CanonicalSigner

VerificationHook = Callable[[dict[str, Any]], None]


class CanonicalVerifier:
    def __init__(self) -> None:
        self.serializer = CanonicalSerializer()
        self.signer = CanonicalSigner()
        self._hooks: dict[str, list[VerificationHook]] = {"pre": [], "post": []}

    def verify(self, payload: Any, *, expected_hash: str | None = None, expected_signature: str | None = None) -> bool:
        canonical_hash = self.signer.canonical_hash(payload, apply_redaction=False)
        if expected_hash is not None and expected_hash != canonical_hash:
            return False
        if expected_signature is not None:
            if ":" in str(expected_signature):
                try:
                    _, _, detached = self.signer.key_manager.decode_signature(str(expected_signature))
                except CommunicationContractError:
                    return False
                if not self.signer.key_manager.verify_payload(
                    payload,
                    detached,
                    apply_redaction=False,
                ):
                    return False
            elif expected_signature != canonical_hash:
                return False
        return True

    def register_hook(self, phase: str, hook: VerificationHook) -> None:
        if phase not in self._hooks:
            raise CommunicationVerificationError(
                code="E-SUT-SAFE-COMM-ENVELOPE",
                message="invalid verification hook phase",
                details={"phase": phase},
            )
        self._hooks[phase].append(hook)

    def verify_envelope(
        self,
        envelope: CommunicationEnvelope | dict[str, Any],
        *,
        require_signature: bool = True,
        expected_signer_id: str | None = None,
        seen_freshness: set[tuple[int, int]] | None = None,
    ) -> CommunicationEnvelope:
        normalized = self._normalize_envelope(envelope)
        context = {
            "envelope": normalized.to_dict(),
            "require_signature": require_signature,
            "expected_signer_id": expected_signer_id,
        }
        self._run_hooks("pre", context)

        self._verify_serialization(normalized)
        self._verify_envelope_shape(normalized)
        self._verify_privacy_export(normalized)
        self.signer.verify_envelope_signature(
            normalized,
            expected_signer_id=expected_signer_id,
            seen_freshness=seen_freshness,
        )
        if require_signature and not bool(normalized.signature_block.get("signature")):
            raise CommunicationContractError(
                code="E-SUT-SAFE-COMM-SIGNATURE",
                message="signature required but missing",
            )

        context["verified"] = True
        self._run_hooks("post", context)
        return normalized

    def verify_transport_equivalence(
        self,
        left: CommunicationEnvelope | dict[str, Any],
        right: CommunicationEnvelope | dict[str, Any],
    ) -> None:
        left_env = self._normalize_envelope(left)
        right_env = self._normalize_envelope(right)

        left_proj = left_env.canonical_projection()
        right_proj = right_env.canonical_projection()
        left_transport = left_proj.get("metadata", {}).get("transport", {})
        right_transport = right_proj.get("metadata", {}).get("transport", {})
        if isinstance(left_transport, dict):
            left_transport.pop("kind", None)
        if isinstance(right_transport, dict):
            right_transport.pop("kind", None)
        if left_proj != right_proj:
            raise CommunicationContractError(
                code="E-SUT-SAFE-COMM-TRANSPORT",
                message="transport equivalence mismatch",
            )

    def _normalize_envelope(self, envelope: CommunicationEnvelope | dict[str, Any]) -> CommunicationEnvelope:
        if isinstance(envelope, CommunicationEnvelope):
            return envelope
        if is_dataclass(envelope):
            envelope = asdict(envelope)
        if not isinstance(envelope, dict):
            raise CommunicationContractError(
                code="E-SUT-SAFE-COMM-ENVELOPE",
                message="envelope payload must be mapping or CommunicationEnvelope",
            )
        required = {
            "envelope_id",
            "envelope_version",
            "payload",
            "metadata",
            "provenance",
            "timing_metadata",
            "safety_metadata",
            "signature_block",
        }
        missing = sorted(required - set(envelope.keys()))
        if missing:
            raise CommunicationContractError(
                code="E-SUT-SAFE-COMM-ENVELOPE",
                message="missing required envelope fields",
                details={"missing": missing},
            )
        return CommunicationEnvelope(
            envelope_id=str(envelope["envelope_id"]),
            envelope_version=str(envelope["envelope_version"]),
            payload=envelope["payload"],
            metadata=dict(envelope["metadata"]),
            provenance=dict(envelope["provenance"]),
            timing_metadata=dict(envelope["timing_metadata"]),
            safety_metadata=dict(envelope["safety_metadata"]),
            signature_block=dict(envelope["signature_block"]),
        )

    def _verify_serialization(self, envelope: CommunicationEnvelope) -> None:
        canonical_bytes = self.serializer.serialize(envelope.canonical_message(), apply_redaction=False)
        self.serializer.deserialize(canonical_bytes, reject_non_canonical=True)

    def _verify_envelope_shape(self, envelope: CommunicationEnvelope) -> None:
        envelope.validate()

    def _verify_privacy_export(self, envelope: CommunicationEnvelope) -> None:
        visibility = envelope.metadata.get("visibility", {}) if isinstance(envelope.metadata, dict) else {}
        if not isinstance(visibility, dict):
            raise CommunicationContractError(
                code="E-SUT-SAFE-COMM-ENVELOPE",
                message="visibility metadata must be a mapping",
            )
        mode = visibility.get("mode", "private")
        exported = bool(visibility.get("exported", False))
        if mode not in {"private", "public", "explicit_export"}:
            raise CommunicationContractError(
                code="E-SUT-SAFE-COMM-ENVELOPE",
                message="unsupported visibility mode",
                details={"mode": mode},
            )
        if mode == "explicit_export" and not exported:
            raise CommunicationContractError(
                code="E-SUT-SAFE-COMM-ENVELOPE",
                message="explicit_export mode requires exported metadata",
            )

    def _run_hooks(self, phase: str, context: dict[str, Any]) -> None:
        for hook in self._hooks.get(phase, []):
            try:
                hook(context)
            except Exception as exc:
                raise CommunicationVerificationError(
                    code="E-SUT-SAFE-COMM-ENVELOPE",
                    message="verification hook rejected envelope",
                    details={"phase": phase, "error": str(exc)},
                ) from exc


__all__ = ["CanonicalVerifier"]
