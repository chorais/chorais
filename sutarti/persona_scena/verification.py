from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from ..engine.communication.signer import CanonicalSigner
from ..persona.errors import PersonaVerificationError
from ..scena.errors import ScenaVerificationError


@dataclass(slots=True)
class PersonaScenaVerification:
    signer: CanonicalSigner = field(default_factory=CanonicalSigner)

    def verify_persona_to_scena_request(self, request: dict[str, Any]) -> None:
        if not isinstance(request, dict):
            raise PersonaVerificationError(
                code="E-SUT-PER-SCENA-VERIFY",
                message="persona->scena request must be a mapping",
            )
        scena_id = str(request.get("scena_id", "")).strip()
        if not scena_id:
            raise PersonaVerificationError(
                code="E-SUT-PER-SCENA-VERIFY",
                message="persona->scena request requires scena_id",
            )

    def verify_scena_to_persona_request(self, request: dict[str, Any]) -> None:
        if not isinstance(request, dict):
            raise ScenaVerificationError(
                code="E-SUT-SCENA-PER-VERIFY",
                message="scena->persona request must be a mapping",
            )
        persona_id = str(request.get("persona_id", "")).strip()
        if not persona_id:
            raise ScenaVerificationError(
                code="E-SUT-SCENA-PER-VERIFY",
                message="scena->persona request requires persona_id",
            )

    def verify_metadata(self, *, persona_metadata: dict[str, Any], scena_metadata: dict[str, Any]) -> None:
        if not isinstance(persona_metadata, dict) or not isinstance(scena_metadata, dict):
            raise PersonaVerificationError(
                code="E-SUT-PER-SCENA-VERIFY",
                message="persona-scena metadata must be mappings",
            )

    def verify_envelope(self, envelope: dict[str, Any]) -> None:
        if not isinstance(envelope, dict):
            raise PersonaVerificationError(
                code="E-SUT-PER-SCENA-VERIFY",
                message="persona-scena envelope must be a mapping",
            )
        required = {
            "persona_id",
            "scena_id",
            "persona_metadata",
            "scena_metadata",
            "scena_transition_metadata",
            "envelope_hash",
        }
        missing = sorted(field for field in required if field not in envelope)
        if missing:
            raise PersonaVerificationError(
                code="E-SUT-PER-SCENA-VERIFY",
                message="persona-scena envelope is incomplete",
                details={"missing": missing},
            )
        provided_hash = str(envelope.get("envelope_hash", "")).strip()
        payload = {key: envelope[key] for key in sorted(envelope.keys()) if key != "envelope_hash"}
        expected_hash = self.signer.canonical_hash(payload, apply_redaction=False)
        if provided_hash != expected_hash:
            raise PersonaVerificationError(
                code="E-SUT-PER-SCENA-VERIFY",
                message="persona-scena envelope hash mismatch",
                details={"expected": expected_hash, "provided": provided_hash},
            )


__all__ = ["PersonaScenaVerification"]
