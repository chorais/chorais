from __future__ import annotations

import hashlib
from typing import Any

from .crypto import CommunicationKeyManager
from .envelope import CommunicationEnvelope
from .errors import CommunicationContractError
from .serializer import CanonicalSerializer


class CanonicalSigner:
    def __init__(self) -> None:
        self.serializer = CanonicalSerializer()
        self.key_manager = CommunicationKeyManager()

    def canonical_hash(self, payload: Any, *, apply_redaction: bool = True) -> str:
        return hashlib.sha256(self.serializer.serialize(payload, apply_redaction=apply_redaction)).hexdigest()

    def sign(self, payload: Any, *, apply_redaction: bool = True) -> str:
        raw = self.key_manager.sign_payload(payload, apply_redaction=apply_redaction)
        return self.key_manager.encode_signature(raw)

    def sign_envelope(
        self,
        envelope: CommunicationEnvelope,
        *,
        require_signature: bool = True,
        signer_id: str = "sutarti.engine.communication",
    ) -> CommunicationEnvelope:
        envelope.validate()
        metadata = envelope.metadata if isinstance(envelope.metadata, dict) else {}
        chorais_identity = metadata.get("chorais_identity", {}) if isinstance(metadata.get("chorais_identity", {}), dict) else {}
        chorais_identity_hash = str(metadata.get("chorais_identity_hash", "")).strip()
        if chorais_identity_hash and isinstance(chorais_identity, dict):
            derived = str(chorais_identity.get("hash", "")).strip()
            if derived and derived != chorais_identity_hash:
                raise CommunicationContractError(
                    code="E-SUT-SAFE-COMM-HASH",
                    message="chorais identity hash mismatch",
                )
        metadata_transport = envelope.metadata.get("transport", {}) if isinstance(envelope.metadata, dict) else {}
        if isinstance(metadata_transport, dict) and str(metadata_transport.get("kind", "local")) == "remote":
            envelope.metadata.setdefault("transport", {})
            envelope.metadata["transport"] = self._attach_transport_attestation(
                envelope=envelope,
                signer_id=signer_id,
            )

        projection = envelope.canonical_projection()
        computed_hash = self.canonical_hash(projection, apply_redaction=False)
        claim_hash = chorais_identity_hash or computed_hash
        freshness = self._freshness_block(
            claim_hash=claim_hash,
            signer_id=signer_id,
            logical_time=int(envelope.timing_metadata.get("logical_time", 0)),
            replay_counter=int(envelope.timing_metadata.get("replay_counter", 0)),
        )
        correlation = self._correlation_projection(envelope)
        signature_payload = {
            "claim_hash": claim_hash,
            "signer_id": signer_id,
            "freshness": freshness,
            "correlation": correlation,
        }
        signature = ""
        if require_signature:
            detached = self.key_manager.sign_payload(signature_payload, apply_redaction=False)
            signature = self.key_manager.encode_signature(detached)

        correlation_signature = ""
        if require_signature:
            corr_detached = self.key_manager.sign_payload(
                {
                    "claim_hash": claim_hash,
                    "signer_id": signer_id,
                    "correlation": correlation,
                },
                apply_redaction=False,
            )
            correlation_signature = self.key_manager.encode_signature(corr_detached)

        envelope.signature_block = {
            "claim_hash": claim_hash,
            "signature": signature,
            "required": require_signature,
            "signer_id": signer_id,
            "freshness": freshness,
            "correlation_signature": correlation_signature,
        }
        return envelope

    def verify_envelope_signature(
        self,
        envelope: CommunicationEnvelope,
        *,
        expected_signer_id: str | None = None,
        seen_freshness: set[Any] | None = None,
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
        computed_hash = self.canonical_hash(projection, apply_redaction=False)
        metadata = envelope.metadata if isinstance(envelope.metadata, dict) else {}
        chorais_identity = metadata.get("chorais_identity", {}) if isinstance(metadata.get("chorais_identity", {}), dict) else {}
        chorais_identity_hash = str(metadata.get("chorais_identity_hash", "")).strip()
        if chorais_identity_hash and isinstance(chorais_identity, dict):
            derived = str(chorais_identity.get("hash", "")).strip()
            if derived and derived != chorais_identity_hash:
                raise CommunicationContractError(
                    code="E-SUT-SAFE-COMM-HASH",
                    message="chorais identity hash mismatch",
                )
        expected_hash = str(metadata.get("chorais_identity_hash", computed_hash)).strip() or computed_hash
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

        signer_id = str(signature_block.get("signer_id", ""))
        if expected_signer_id is not None and signer_id != expected_signer_id:
            raise CommunicationContractError(
                code="E-SUT-SAFE-COMM-SIGNATURE",
                message="signer identity mismatch",
                details={"expected": expected_signer_id, "actual": signer_id},
            )

        if signature:
            _, _, detached = self.key_manager.decode_signature(signature)
            candidate_payload = {
                "claim_hash": claim_hash,
                "signer_id": signer_id,
                "freshness": signature_block.get("freshness", {}),
                "correlation": self._correlation_projection(envelope),
            }
            if not self.key_manager.verify_payload(candidate_payload, detached, apply_redaction=False):
                raise CommunicationContractError(
                    code="E-SUT-SAFE-COMM-SIGNATURE",
                    message="signature mismatch",
                )

        transport = envelope.metadata.get("transport", {}) if isinstance(envelope.metadata, dict) else {}
        if isinstance(transport, dict) and str(transport.get("kind", "local")) == "remote":
            self._verify_transport_attestation(
                envelope=envelope,
                signer_id=signer_id,
            )

        freshness = signature_block.get("freshness", {})
        if isinstance(freshness, dict):
            logical_time = int(freshness.get("logical_time", 0))
            replay_counter = int(freshness.get("replay_counter", 0))
            replay_token = str(freshness.get("replay_token", ""))
            expected_replay_token = self._freshness_replay_token(
                claim_hash=claim_hash,
                signer_id=signer_id,
                logical_time=logical_time,
                replay_counter=replay_counter,
                nonce=str(freshness.get("nonce", "")),
            )
            if replay_token != expected_replay_token:
                raise CommunicationContractError(
                    code="E-SUT-SAFE-COMM-SIGNATURE",
                    message="freshness token mismatch",
                )
            token = replay_token or (logical_time, replay_counter)
            if seen_freshness is not None and token in seen_freshness:
                raise CommunicationContractError(
                    code="E-SUT-SAFE-COMM-SIGNATURE",
                    message="replay/freshness token reused",
                    details={"logical_time": logical_time, "replay_counter": replay_counter},
                )
            if seen_freshness is not None:
                seen_freshness.add(token)

        correlation = self._correlation_projection(envelope)
        correlation_signature = str(signature_block.get("correlation_signature", ""))
        if required and not correlation_signature:
            raise CommunicationContractError(
                code="E-SUT-SAFE-COMM-SIGNATURE",
                message="missing correlation signature",
            )
        if correlation_signature:
            _, _, corr_detached = self.key_manager.decode_signature(correlation_signature)
            if not self.key_manager.verify_payload(
                {
                    "claim_hash": claim_hash,
                    "signer_id": signer_id,
                    "correlation": correlation,
                },
                corr_detached,
                apply_redaction=False,
            ):
                raise CommunicationContractError(
                    code="E-SUT-SAFE-COMM-SIGNATURE",
                    message="correlation signature mismatch",
                )

    def sign_claim(self, claim: dict[str, Any], *, signer_id: str) -> dict[str, Any]:
        projection = self.serializer.canonical_projection(dict(claim))
        claim_hash = self.canonical_hash(projection, apply_redaction=False)
        detached = self.key_manager.sign_payload(
            {
                "scope": "registry_projection",
                "claim_hash": claim_hash,
                "signer_id": signer_id,
            },
            apply_redaction=False,
        )
        return {
            **projection,
            "claim_hash": claim_hash,
            "signature": self.key_manager.encode_signature(detached),
            "signer_id": signer_id,
        }

    def verify_claim_signature(self, claim: dict[str, Any]) -> None:
        claim_hash = str(claim.get("claim_hash", "")).strip()
        signature = str(claim.get("signature", "")).strip()
        signer_id = str(claim.get("signer_id", "")).strip()
        if not claim_hash or not signature or not signer_id:
            raise CommunicationContractError(
                code="E-SUT-SAFE-COMM-SIGNATURE",
                message="claim requires claim_hash, signature, and signer_id",
            )
        projection = self.serializer.canonical_projection(
            {k: v for k, v in claim.items() if k not in {"claim_hash", "signature", "signer_id"}}
        )
        computed = self.canonical_hash(projection, apply_redaction=False)
        if computed != claim_hash:
            raise CommunicationContractError(
                code="E-SUT-SAFE-COMM-HASH",
                message="claim hash mismatch",
            )
        _, _, detached = self.key_manager.decode_signature(signature)
        valid = self.key_manager.verify_payload(
            {
                "scope": "registry_projection",
                "claim_hash": claim_hash,
                "signer_id": signer_id,
            },
            detached,
            apply_redaction=False,
        )
        if not valid:
            raise CommunicationContractError(
                code="E-SUT-SAFE-COMM-SIGNATURE",
                message="claim signature mismatch",
            )

    def _freshness_block(
        self,
        *,
        claim_hash: str,
        signer_id: str,
        logical_time: int,
        replay_counter: int,
    ) -> dict[str, Any]:
        nonce_seed = {
            "claim_hash": claim_hash,
            "signer_id": signer_id,
            "logical_time": logical_time,
            "replay_counter": replay_counter,
        }
        nonce = self.canonical_hash(nonce_seed, apply_redaction=False)[:24]
        return {
            "logical_time": logical_time,
            "replay_counter": replay_counter,
            "nonce": nonce,
            "replay_token": self._freshness_replay_token(
                claim_hash=claim_hash,
                signer_id=signer_id,
                logical_time=logical_time,
                replay_counter=replay_counter,
                nonce=nonce,
            ),
        }

    def _freshness_replay_token(
        self,
        *,
        claim_hash: str,
        signer_id: str,
        logical_time: int,
        replay_counter: int,
        nonce: str,
    ) -> str:
        detached = self.key_manager.sign_payload(
            {
                "scope": "freshness",
                "claim_hash": claim_hash,
                "signer_id": signer_id,
                "logical_time": logical_time,
                "replay_counter": replay_counter,
                "nonce": nonce,
            },
            apply_redaction=False,
        )
        return self.key_manager.encode_signature(detached)

    def _correlation_projection(self, envelope: CommunicationEnvelope) -> dict[str, Any]:
        metadata = envelope.metadata if isinstance(envelope.metadata, dict) else {}
        correlation = metadata.get("correlation", {}) if isinstance(metadata.get("correlation", {}), dict) else {}
        correlation_ids = metadata.get("correlation_ids", {}) if isinstance(metadata.get("correlation_ids", {}), dict) else {}
        merged = {
            "correlation": self.serializer.canonical_projection(correlation),
            "correlation_ids": self.serializer.canonical_projection(correlation_ids),
        }
        if not merged["correlation"] and not merged["correlation_ids"]:
            return {}
        return merged

    def _attach_transport_attestation(
        self,
        *,
        envelope: CommunicationEnvelope,
        signer_id: str,
    ) -> dict[str, Any]:
        metadata_transport = envelope.metadata.get("transport", {}) if isinstance(envelope.metadata, dict) else {}
        transport = dict(metadata_transport) if isinstance(metadata_transport, dict) else {}
        transport["kind"] = "remote"
        transport.setdefault("tls_version", "1.3")
        transport.setdefault("mtls", True)
        transport.setdefault("peer_identity", str(envelope.provenance.get("source_instance", "remote")))

        attestation_payload = {
            "scope": "transport",
            "channel": str(transport.get("channel", "")),
            "kind": "remote",
            "tls_version": str(transport.get("tls_version", "")),
            "mtls": bool(transport.get("mtls", False)),
            "peer_identity": str(transport.get("peer_identity", "")),
            "signer_id": signer_id,
            "envelope_id": envelope.envelope_id,
            "logical_time": int(envelope.timing_metadata.get("logical_time", 0)),
            "replay_counter": int(envelope.timing_metadata.get("replay_counter", 0)),
        }
        transport["attestation"] = self.key_manager.sign_transport_attestation(attestation_payload)
        return transport

    def _verify_transport_attestation(
        self,
        *,
        envelope: CommunicationEnvelope,
        signer_id: str,
    ) -> None:
        transport = envelope.metadata.get("transport", {}) if isinstance(envelope.metadata, dict) else {}
        if not isinstance(transport, dict):
            raise CommunicationContractError(
                code="E-SUT-SAFE-COMM-TRANSPORT",
                message="transport metadata must be a mapping",
            )
        attestation = transport.get("attestation", {})
        if not isinstance(attestation, dict):
            raise CommunicationContractError(
                code="E-SUT-SAFE-COMM-TRANSPORT",
                message="remote transport requires cryptographic attestation",
            )
        payload = {
            "scope": "transport",
            "channel": str(transport.get("channel", "")),
            "kind": "remote",
            "tls_version": str(transport.get("tls_version", "")),
            "mtls": bool(transport.get("mtls", False)),
            "peer_identity": str(transport.get("peer_identity", "")),
            "signer_id": signer_id,
            "envelope_id": envelope.envelope_id,
            "logical_time": int(envelope.timing_metadata.get("logical_time", 0)),
            "replay_counter": int(envelope.timing_metadata.get("replay_counter", 0)),
        }
        if not self.key_manager.verify_transport_attestation(payload, attestation):
            raise CommunicationContractError(
                code="E-SUT-SAFE-COMM-TRANSPORT",
                message="remote transport attestation mismatch",
            )


__all__ = ["CanonicalSigner"]
