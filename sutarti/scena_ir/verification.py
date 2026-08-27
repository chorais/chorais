from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from ..engine.communication.signer import CanonicalSigner


@dataclass(slots=True)
class ScenaIRVerification:
    signer: CanonicalSigner = field(default_factory=CanonicalSigner)

    def verify_scena_to_ir_request(self, request: dict[str, Any]) -> None:
        from ..scena.errors import ScenaVerificationError

        if not isinstance(request, dict):
            raise ScenaVerificationError(
                code="E-SUT-SCENA-IR-VERIFY",
                message="scena->ir request must be a mapping",
            )
        ir_id = str(request.get("ir_id", "")).strip()
        if not ir_id:
            raise ScenaVerificationError(
                code="E-SUT-SCENA-IR-VERIFY",
                message="scena->ir request requires ir_id",
            )

    def verify_ir_to_scena_request(self, request: dict[str, Any]) -> None:
        from ..ir.errors import IRVerificationError

        if not isinstance(request, dict):
            raise IRVerificationError(
                code="E-SUT-IR-SCENA-VERIFY",
                message="ir->scena request must be a mapping",
            )
        scena_id = str(request.get("scena_id", "")).strip()
        if not scena_id:
            raise IRVerificationError(
                code="E-SUT-IR-SCENA-VERIFY",
                message="ir->scena request requires scena_id",
            )

    def verify_metadata(self, *, scena_metadata: dict[str, Any], ir_metadata: dict[str, Any]) -> None:
        from ..scena.errors import ScenaVerificationError

        if not isinstance(scena_metadata, dict) or not isinstance(ir_metadata, dict):
            raise ScenaVerificationError(
                code="E-SUT-SCENA-IR-VERIFY",
                message="scena-ir metadata must be mappings",
            )

    def verify_envelope(self, envelope: dict[str, Any]) -> None:
        from ..scena.errors import ScenaVerificationError

        if not isinstance(envelope, dict):
            raise ScenaVerificationError(
                code="E-SUT-SCENA-IR-VERIFY",
                message="scena-ir envelope must be a mapping",
            )
        required = {
            "scena_id",
            "ir_id",
            "scena_metadata",
            "ir_metadata",
            "scena_transition_metadata",
            "ir_transform_metadata",
            "envelope_hash",
        }
        missing = sorted(field for field in required if field not in envelope)
        if missing:
            raise ScenaVerificationError(
                code="E-SUT-SCENA-IR-VERIFY",
                message="scena-ir envelope is incomplete",
                details={"missing": missing},
            )
        provided_hash = str(envelope.get("envelope_hash", "")).strip()
        payload = {key: envelope[key] for key in sorted(envelope.keys()) if key != "envelope_hash"}
        expected_hash = self.signer.canonical_hash(payload, apply_redaction=False)
        if provided_hash != expected_hash:
            raise ScenaVerificationError(
                code="E-SUT-SCENA-IR-VERIFY",
                message="scena-ir envelope hash mismatch",
                details={"expected": expected_hash, "provided": provided_hash},
            )


__all__ = ["ScenaIRVerification"]
