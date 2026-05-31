"""Tests for X.5.9.20 — Compliance-Grade Attestation (Ed25519).

Validates key generation, signing, verification, serialisation round-trip,
tamper detection, and type/algorithm filtering.
"""
from __future__ import annotations

import json
import unittest

from chorais.runtime.attestation import (
    ATTESTATION_ALGORITHM,
    ATTESTATION_FORMAT_VERSION,
    AttestationBundle,
    generate_key_pair,
    sign_provenance_bundle,
    sign_canon_confidence,
    verify_attestation,
    serialize_attestation_bundle,
    deserialize_attestation_bundle,
)
from chorais.runtime.replay_harness import replay_scena
from tests.replay_golden.scenarios import positive_cases


class TestKeyGeneration(unittest.TestCase):
    def test_generate_produces_distinct_pairs(self) -> None:
        kp_a = generate_key_pair()
        kp_b = generate_key_pair()
        self.assertNotEqual(kp_a.public_key_b64, kp_b.public_key_b64)

    def test_public_key_b64_is_32_bytes_raw(self) -> None:
        import base64
        kp = generate_key_pair()
        raw = base64.urlsafe_b64decode(kp.public_key_b64 + "==")
        self.assertEqual(len(raw), 32)


class TestSignProvenance(unittest.TestCase):
    def test_sign_returns_attestation_bundle(self) -> None:
        case = positive_cases()[0]
        _, provenance, _ = replay_scena(case.context, case.original_provenance)
        kp = generate_key_pair()
        attestation = sign_provenance_bundle(provenance, kp.private_key)
        self.assertIsInstance(attestation, AttestationBundle)
        self.assertEqual(attestation.attested_type, "provenance_bundle")
        self.assertEqual(attestation.algorithm, ATTESTATION_ALGORITHM)
        self.assertEqual(attestation.format_version, ATTESTATION_FORMAT_VERSION)

    def test_verification_succeeds_for_valid_attestation(self) -> None:
        case = positive_cases()[0]
        _, provenance, _ = replay_scena(case.context, case.original_provenance)
        kp = generate_key_pair()
        attestation = sign_provenance_bundle(provenance, kp.private_key)
        self.assertTrue(verify_attestation(attestation))

    def test_same_provenance_produces_same_hash(self) -> None:
        """Determinism: signing the same bundle twice gives the same attested hash."""
        case = positive_cases()[0]
        kp = generate_key_pair()
        _, prov_a, _ = replay_scena(case.context, case.original_provenance)
        _, prov_b, _ = replay_scena(case.context, case.original_provenance)
        att_a = sign_provenance_bundle(prov_a, kp.private_key)
        att_b = sign_provenance_bundle(prov_b, kp.private_key)
        self.assertEqual(att_a.attested_hash, att_b.attested_hash)


class TestSignCanonConfidence(unittest.TestCase):
    def test_sign_confidence_round_trip(self) -> None:
        case = positive_cases()[0]
        _, _, report = replay_scena(case.context, case.original_provenance)
        kp = generate_key_pair()
        attestation = sign_canon_confidence(report.confidence, kp.private_key)  # type: ignore[attr-defined]
        self.assertEqual(attestation.attested_type, "canon_confidence")
        self.assertTrue(verify_attestation(attestation))


class TestTamperDetection(unittest.TestCase):
    def test_tampered_hash_fails_verification(self) -> None:
        case = positive_cases()[0]
        _, provenance, _ = replay_scena(case.context, case.original_provenance)
        kp = generate_key_pair()
        original = sign_provenance_bundle(provenance, kp.private_key)
        tampered = AttestationBundle(
            attested_hash="000000000000000000000000000000000000000000000000000000000000000000",
            attested_type=original.attested_type,
            schema_version=original.schema_version,
            signed_at=original.signed_at,
            algorithm=original.algorithm,
            format_version=original.format_version,
            signature_b64=original.signature_b64,
            public_key_b64=original.public_key_b64,
        )
        self.assertFalse(verify_attestation(tampered))

    def test_tampered_signature_fails_verification(self) -> None:
        case = positive_cases()[0]
        _, provenance, _ = replay_scena(case.context, case.original_provenance)
        kp = generate_key_pair()
        original = sign_provenance_bundle(provenance, kp.private_key)
        tampered = AttestationBundle(
            attested_hash=original.attested_hash,
            attested_type=original.attested_type,
            schema_version=original.schema_version,
            signed_at=original.signed_at,
            algorithm=original.algorithm,
            format_version=original.format_version,
            signature_b64="AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA",
            public_key_b64=original.public_key_b64,
        )
        self.assertFalse(verify_attestation(tampered))

    def test_wrong_key_fails_verification(self) -> None:
        case = positive_cases()[0]
        _, provenance, _ = replay_scena(case.context, case.original_provenance)
        kp = generate_key_pair()
        kp_other = generate_key_pair()
        original = sign_provenance_bundle(provenance, kp.private_key)
        wrong_key_bundle = AttestationBundle(
            attested_hash=original.attested_hash,
            attested_type=original.attested_type,
            schema_version=original.schema_version,
            signed_at=original.signed_at,
            algorithm=original.algorithm,
            format_version=original.format_version,
            signature_b64=original.signature_b64,
            public_key_b64=kp_other.public_key_b64,  # wrong public key
        )
        self.assertFalse(verify_attestation(wrong_key_bundle))

    def test_unknown_algorithm_fails_verification(self) -> None:
        case = positive_cases()[0]
        _, provenance, _ = replay_scena(case.context, case.original_provenance)
        kp = generate_key_pair()
        original = sign_provenance_bundle(provenance, kp.private_key)
        bad_algo = AttestationBundle(
            attested_hash=original.attested_hash,
            attested_type=original.attested_type,
            schema_version=original.schema_version,
            signed_at=original.signed_at,
            algorithm="HMAC-SHA256",  # wrong algorithm
            format_version=original.format_version,
            signature_b64=original.signature_b64,
            public_key_b64=original.public_key_b64,
        )
        self.assertFalse(verify_attestation(bad_algo))


class TestSerialisationRoundTrip(unittest.TestCase):
    def test_serialise_deserialise_round_trip(self) -> None:
        case = positive_cases()[0]
        _, provenance, _ = replay_scena(case.context, case.original_provenance)
        kp = generate_key_pair()
        original = sign_provenance_bundle(provenance, kp.private_key)
        payload = serialize_attestation_bundle(original)
        restored = deserialize_attestation_bundle(payload)
        self.assertEqual(original, restored)

    def test_serialised_payload_is_json_serialisable(self) -> None:
        case = positive_cases()[0]
        _, provenance, _ = replay_scena(case.context, case.original_provenance)
        kp = generate_key_pair()
        attestation = sign_provenance_bundle(provenance, kp.private_key)
        payload = serialize_attestation_bundle(attestation)
        serialised = json.dumps(payload)
        self.assertIsInstance(serialised, str)

    def test_deserialise_missing_field_raises(self) -> None:
        case = positive_cases()[0]
        _, provenance, _ = replay_scena(case.context, case.original_provenance)
        kp = generate_key_pair()
        attestation = sign_provenance_bundle(provenance, kp.private_key)
        payload = serialize_attestation_bundle(attestation)
        del payload["signature_b64"]
        with self.assertRaises(ValueError):
            deserialize_attestation_bundle(payload)

    def test_verified_after_json_round_trip(self) -> None:
        case = positive_cases()[0]
        _, provenance, _ = replay_scena(case.context, case.original_provenance)
        kp = generate_key_pair()
        attestation = sign_provenance_bundle(provenance, kp.private_key)
        payload = serialize_attestation_bundle(attestation)
        json_str = json.dumps(payload)
        restored = deserialize_attestation_bundle(json.loads(json_str))
        self.assertTrue(verify_attestation(restored))


if __name__ == "__main__":
    unittest.main()
