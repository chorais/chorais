from __future__ import annotations

import hashlib
from typing import Any

from .envelope import CommunicationEnvelope
from .errors import CommunicationContractError
from .serializer import CanonicalSerializer


class CanonicalSigner:
    def __init__(self) -> None:
        self.serializer = CanonicalSerializer()

    def canonical_hash(self, payload: Any, *, apply_redaction: bool = True) -> str:
        return hashlib.sha256(self.serializer.serialize(payload, apply_redaction=apply_redaction)).hexdigest()

    def sign(self, payload: Any, *, apply_redaction: bool = True) -> str:
        return self.canonical_hash(payload, apply_redaction=apply_redaction)

    def sign_envelope(
        self,
        envelope: CommunicationEnvelope,
        *,
        require_signature: bool = True,
        signer_id: str = "sutarti.engine.communication",
    ) -> CommunicationEnvelope:
        envelope.validate()
        projection = envelope.canonical_projection()
        claim_hash = self.canonical_hash(projection, apply_redaction=False)
        signature = self.sign(projection, apply_redaction=False) if require_signature else ""
        envelope.signature_block = {
            "claim_hash": claim_hash,
            "signature": signature,
            "required": require_signature,
            "signer_id": signer_id,
            "freshness": {
                "logical_time": envelope.timing_metadata.get("logical_time", 0),
                "replay_counter": envelope.timing_metadata.get("replay_counter", 0),
            },
        }
        return envelope

    def verify_envelope_signature(
        self,
        envelope: CommunicationEnvelope,
        *,
        expected_signer_id: str | None = None,
        seen_freshness: set[tuple[int, int]] | None = None,
    ) -> None:
        envelope.validate()
        signature_block = envelope.signature_block
        if not isinstance(signature_block, dict):
            raise CommunicationContractError(
                code="E-SUT-SAFE-COMM-SIGNATURE",
                message="signature_block must be a mapping",
            )

        required = bool(signature_block.get("required", False))
        signature = str(signature_block.get("signature", ""))
        claim_hash = str(signature_block.get("claim_hash", ""))

        projection = envelope.canonical_projection()
        expected_hash = self.canonical_hash(projection, apply_redaction=False)
        if expected_hash != claim_hash:
            raise CommunicationContractError(
                code="E-SUT-SAFE-COMM-HASH",
                message="envelope hash mismatch",
                details={"expected": expected_hash, "provided": claim_hash},
            )

        if required and not signature:
            raise CommunicationContractError(
                code="E-SUT-SAFE-COMM-SIGNATURE",
                message="signature required but missing",
            )

        if signature and signature != expected_hash:
            raise CommunicationContractError(
                code="E-SUT-SAFE-COMM-SIGNATURE",
                message="signature mismatch",
            )

        signer_id = str(signature_block.get("signer_id", ""))
        if expected_signer_id is not None and signer_id != expected_signer_id:
            raise CommunicationContractError(
                code="E-SUT-SAFE-COMM-SIGNATURE",
                message="signer identity mismatch",
                details={"expected": expected_signer_id, "actual": signer_id},
            )

        freshness = signature_block.get("freshness", {})
        if isinstance(freshness, dict):
            logical_time = int(freshness.get("logical_time", 0))
            replay_counter = int(freshness.get("replay_counter", 0))
            token = (logical_time, replay_counter)
            if seen_freshness is not None and token in seen_freshness:
                raise CommunicationContractError(
                    code="E-SUT-SAFE-COMM-SIGNATURE",
                    message="replay/freshness token reused",
                    details={"logical_time": logical_time, "replay_counter": replay_counter},
                )
            if seen_freshness is not None:
                seen_freshness.add(token)


__all__ = ["CanonicalSigner"]
