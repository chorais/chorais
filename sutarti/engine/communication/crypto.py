from __future__ import annotations

import base64
import hashlib
import hmac
import os
from dataclasses import dataclass, field
from typing import Any

from .errors import CommunicationContractError
from .serializer import CanonicalSerializer


def _b64url_encode(raw: bytes) -> str:
    return base64.urlsafe_b64encode(raw).rstrip(b"=").decode("ascii")


def _b64url_decode(value: str) -> bytes:
    padding = "=" * ((4 - len(value) % 4) % 4)
    return base64.urlsafe_b64decode((value + padding).encode("ascii"))


@dataclass(slots=True)
class CommunicationKeyManager:
    key_id: str = "sutarti-hmac-v1"
    algorithm: str = "hmac-sha256"
    serializer: CanonicalSerializer = field(init=False)
    _signing_key: bytes = field(init=False, repr=False)

    def __post_init__(self) -> None:
        self.serializer = CanonicalSerializer()
        env_key_id = str(os.getenv("SUTARTI_COMM_SIGNING_KEY_ID", "")).strip()
        if env_key_id:
            self.key_id = env_key_id
        raw_key_b64 = str(os.getenv("SUTARTI_COMM_SIGNING_KEY_B64", "")).strip()
        if raw_key_b64:
            try:
                self._signing_key = _b64url_decode(raw_key_b64)
            except Exception as exc:  # pragma: no cover - defensive fail-closed
                raise CommunicationContractError(
                    code="E-SUT-SAFE-COMM-SIGNATURE",
                    message="invalid SUTARTI_COMM_SIGNING_KEY_B64",
                ) from exc
        else:
            # Deterministic default key for local/dev flows when no external key is provisioned.
            self._signing_key = hashlib.sha256(b"sutarti.communication.default.signing.key.v1").digest()

    def sign_bytes(self, payload: bytes) -> str:
        mac = hmac.new(self._signing_key, payload, digestmod=hashlib.sha256).digest()
        return _b64url_encode(mac)

    def verify_bytes(self, payload: bytes, signature: str) -> bool:
        try:
            expected = self.sign_bytes(payload)
        except Exception:
            return False
        return hmac.compare_digest(expected, signature)

    def sign_payload(self, payload: Any, *, apply_redaction: bool = False) -> str:
        canonical = self.serializer.serialize(payload, apply_redaction=apply_redaction)
        return self.sign_bytes(canonical)

    def verify_payload(self, payload: Any, signature: str, *, apply_redaction: bool = False) -> bool:
        canonical = self.serializer.serialize(payload, apply_redaction=apply_redaction)
        return self.verify_bytes(canonical, signature)

    def encode_signature(self, signature: str) -> str:
        return f"{self.algorithm}:{self.key_id}:{signature}"

    def decode_signature(self, encoded: str) -> tuple[str, str, str]:
        parts = encoded.split(":", 2)
        if len(parts) != 3:
            raise CommunicationContractError(
                code="E-SUT-SAFE-COMM-SIGNATURE",
                message="malformed signature encoding",
            )
        algorithm, key_id, signature = parts
        if algorithm != self.algorithm:
            raise CommunicationContractError(
                code="E-SUT-SAFE-COMM-SIGNATURE",
                message="unsupported signature algorithm",
                details={"algorithm": algorithm},
            )
        if key_id != self.key_id:
            raise CommunicationContractError(
                code="E-SUT-SAFE-COMM-SIGNATURE",
                message="unknown signing key id",
                details={"key_id": key_id},
            )
        return algorithm, key_id, signature

    def sign_transport_attestation(self, payload: dict[str, Any]) -> dict[str, Any]:
        signature = self.sign_payload(payload, apply_redaction=False)
        return {
            "algorithm": self.algorithm,
            "key_id": self.key_id,
            "signature": signature,
        }

    def verify_transport_attestation(self, payload: dict[str, Any], attestation: dict[str, Any]) -> bool:
        algorithm = str(attestation.get("algorithm", ""))
        key_id = str(attestation.get("key_id", ""))
        signature = str(attestation.get("signature", ""))
        if not algorithm or not key_id or not signature:
            return False
        if algorithm != self.algorithm or key_id != self.key_id:
            return False
        return self.verify_payload(payload, signature, apply_redaction=False)


__all__ = ["CommunicationKeyManager"]