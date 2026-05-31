"""Compliance-Grade Attestation Module (X.5.9.20).

Provides Ed25519-based signing and verification for provenance bundles and
canon-confidence payloads.  An attestation is an exportable, self-contained
JSON blob that bundles a canonical hash of the attested artifact together
with a deterministic Ed25519 signature over that hash.

Design notes
------------
- Ed25519 signatures are deterministic (no randomness at signing time), which
  preserves the replay system's determinism property end-to-end.
- The private key is never serialised by this module.  Callers are responsible
  for key storage.  In test contexts, use :func:`generate_key_pair` to create
  ephemeral key pairs.
- Public keys are embedded in attestation bundles as standard base64
  (URL-safe alphabet, no padding) so that verifiers require no pre-shared
  configuration in the common case.
- Attestation bundles are plain dicts / JSON: storage, transmission, and
  further processing are the caller's concern.

Typical production usage
------------------------
::

    from chorais.runtime.attestation import (
        generate_key_pair,
        sign_provenance_bundle,
        verify_attestation,
        serialize_attestation_bundle,
        deserialize_attestation_bundle,
    )

    key_pair = generate_key_pair()

    # Sign after a successful replay run
    attestation = sign_provenance_bundle(provenance_bundle, key_pair.private_key)

    # Serialise for storage or transmission
    payload = serialize_attestation_bundle(attestation)

    # Later: verify
    bundle = deserialize_attestation_bundle(payload)
    ok = verify_attestation(bundle)  # True / False
"""
from __future__ import annotations

import base64
import json
from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any

from cryptography.hazmat.primitives.asymmetric.ed25519 import (
    Ed25519PrivateKey,
    Ed25519PublicKey,
)
from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.serialization import (
    Encoding,
    PublicFormat,
)

from chorais.runtime.replay_contract import (
    CanonConfidenceScore,
    ProvenanceBundle,
    canonical_json,
    hash_provenance_bundle,
    REPLAY_SCHEMA_VERSION,
)


# Attestation format version — bump when the serialised shape changes in a
# backwards-incompatible way.
ATTESTATION_FORMAT_VERSION = "1.0.0"

# Canonical algorithm identifier written into every bundle.
ATTESTATION_ALGORITHM = "Ed25519"


@dataclass(frozen=True, slots=True)
class AttestationKeyPair:
    """An Ed25519 key pair for signing attestations.

    Attributes:
        private_key:  Ed25519 private key (keep secret).
        public_key:   Corresponding public key (safe to share).
        public_key_b64: URL-safe base64 encoding of the raw 32-byte public key.
    """

    private_key: Ed25519PrivateKey
    public_key: Ed25519PublicKey
    public_key_b64: str


@dataclass(frozen=True, slots=True)
class AttestationBundle:
    """A portable, verifiable attestation over a provenance or confidence payload.

    Attributes:
        attested_hash:    Canonical hash of the attested artifact.
        attested_type:    Human-readable label (e.g. ``"provenance_bundle"``).
        schema_version:   Replay schema version at signing time.
        signed_at:        ISO-8601 UTC timestamp of signing.
        algorithm:        Signature algorithm (always ``"Ed25519"``).
        format_version:   Attestation bundle format version.
        signature_b64:    URL-safe base64 Ed25519 signature over the canonical
                          signing payload (see :func:`_signing_payload`).
        public_key_b64:   URL-safe base64 raw 32-byte public key used to sign.
    """

    attested_hash: str
    attested_type: str
    schema_version: str
    signed_at: str
    algorithm: str
    format_version: str
    signature_b64: str
    public_key_b64: str


def generate_key_pair() -> AttestationKeyPair:
    """Generate a fresh Ed25519 key pair for attestation signing.

    In production, the private key should be generated once and stored
    securely (e.g. in a secret manager).  This function is provided for
    testing and key-rotation bootstrapping.
    """
    private_key = Ed25519PrivateKey.generate()
    public_key = private_key.public_key()
    raw_public = public_key.public_bytes(Encoding.Raw, PublicFormat.Raw)
    public_key_b64 = base64.urlsafe_b64encode(raw_public).rstrip(b"=").decode("ascii")
    return AttestationKeyPair(
        private_key=private_key,
        public_key=public_key,
        public_key_b64=public_key_b64,
    )


def sign_provenance_bundle(
    bundle: ProvenanceBundle,
    private_key: Ed25519PrivateKey,
) -> AttestationBundle:
    """Sign a provenance bundle with *private_key* and return an attestation.

    The canonical provenance hash (excluding the mutable ``canon_confidence``
    field) is the value that is signed, ensuring that identical replay inputs
    always produce the same hash and therefore the same signature.
    """
    return _sign(
        canonical_hash_value=hash_provenance_bundle(bundle),
        attested_type="provenance_bundle",
        schema_version=bundle.schema_version,
        private_key=private_key,
    )


def sign_canon_confidence(
    score: CanonConfidenceScore,
    private_key: Ed25519PrivateKey,
    *,
    schema_version: str = REPLAY_SCHEMA_VERSION,
) -> AttestationBundle:
    """Sign a canon-confidence score with *private_key* and return an attestation."""
    from dataclasses import asdict

    score_hash = _hash_dict(
        {
            "score": score.score,
            "confidence_model_version": score.confidence_model_version,
            "factors": [
                {"key": f.key, "weight": f.weight, "contribution": f.contribution}
                for f in score.factors
            ],
        }
    )
    return _sign(
        canonical_hash_value=score_hash,
        attested_type="canon_confidence",
        schema_version=schema_version,
        private_key=private_key,
    )


def verify_attestation(bundle: AttestationBundle) -> bool:
    """Verify an attestation bundle.

    Returns ``True`` if the signature is valid for the recorded hash and
    public key; ``False`` otherwise.  All structural fields (algorithm,
    format version, etc.) are checked before cryptographic verification.

    This function never raises on invalid signatures — it only raises for
    programming errors (e.g. corrupt base64 that cannot be decoded).
    """
    if bundle.algorithm != ATTESTATION_ALGORITHM:
        return False
    if bundle.format_version != ATTESTATION_FORMAT_VERSION:
        return False

    try:
        raw_public = base64.urlsafe_b64decode(bundle.public_key_b64 + "==")
        if len(raw_public) != 32:
            return False
        from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey as _Pub
        public_key = _Pub.from_public_bytes(raw_public)
        payload = _signing_payload(bundle.attested_hash, bundle.attested_type, bundle.signed_at)
        raw_sig = base64.urlsafe_b64decode(bundle.signature_b64 + "==")
        public_key.verify(raw_sig, payload)
        return True
    except InvalidSignature:
        return False
    except Exception:
        return False


def serialize_attestation_bundle(bundle: AttestationBundle) -> dict[str, Any]:
    """Serialise an attestation bundle to a plain JSON-compatible dict."""
    return {
        "attested_hash": bundle.attested_hash,
        "attested_type": bundle.attested_type,
        "schema_version": bundle.schema_version,
        "signed_at": bundle.signed_at,
        "algorithm": bundle.algorithm,
        "format_version": bundle.format_version,
        "signature_b64": bundle.signature_b64,
        "public_key_b64": bundle.public_key_b64,
    }


def deserialize_attestation_bundle(data: dict[str, Any]) -> AttestationBundle:
    """Deserialise an attestation bundle from a plain dict."""
    required = {
        "attested_hash", "attested_type", "schema_version",
        "signed_at", "algorithm", "format_version",
        "signature_b64", "public_key_b64",
    }
    missing = required - data.keys()
    if missing:
        raise ValueError(f"Attestation bundle missing required fields: {sorted(missing)}")
    return AttestationBundle(
        attested_hash=str(data["attested_hash"]),
        attested_type=str(data["attested_type"]),
        schema_version=str(data["schema_version"]),
        signed_at=str(data["signed_at"]),
        algorithm=str(data["algorithm"]),
        format_version=str(data["format_version"]),
        signature_b64=str(data["signature_b64"]),
        public_key_b64=str(data["public_key_b64"]),
    )


# ---------------------------------------------------------------------------
# Internal helpers
# ---------------------------------------------------------------------------


def _sign(
    *,
    canonical_hash_value: str,
    attested_type: str,
    schema_version: str,
    private_key: Ed25519PrivateKey,
) -> AttestationBundle:
    signed_at = datetime.now(tz=timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    payload = _signing_payload(canonical_hash_value, attested_type, signed_at)
    raw_sig = private_key.sign(payload)
    sig_b64 = base64.urlsafe_b64encode(raw_sig).rstrip(b"=").decode("ascii")
    raw_public = private_key.public_key().public_bytes(Encoding.Raw, PublicFormat.Raw)
    pub_b64 = base64.urlsafe_b64encode(raw_public).rstrip(b"=").decode("ascii")
    return AttestationBundle(
        attested_hash=canonical_hash_value,
        attested_type=attested_type,
        schema_version=schema_version,
        signed_at=signed_at,
        algorithm=ATTESTATION_ALGORITHM,
        format_version=ATTESTATION_FORMAT_VERSION,
        signature_b64=sig_b64,
        public_key_b64=pub_b64,
    )


def _signing_payload(attested_hash: str, attested_type: str, signed_at: str) -> bytes:
    """Deterministic bytes signed over: canonical JSON of the signing statement."""
    statement = {
        "attested_hash": attested_hash,
        "attested_type": attested_type,
        "signed_at": signed_at,
        "algorithm": ATTESTATION_ALGORITHM,
        "format_version": ATTESTATION_FORMAT_VERSION,
    }
    return canonical_json(statement).encode("utf-8")


def _hash_dict(d: dict[str, Any]) -> str:
    from chorais.runtime.replay_contract import canonical_hash
    return canonical_hash(d)
