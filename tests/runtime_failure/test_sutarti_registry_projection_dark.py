from __future__ import annotations

import pytest

from sutarti.engine.communication.signer import CanonicalSigner
from sutarti.engine.registry.errors import RegistryVerificationError
from sutarti.engine.registry.hub import RegistryHubRuntime


def test_dark_sync_rejects_non_exported_claim() -> None:
    runtime = RegistryHubRuntime(local_instance_id="sut-local")
    signer = CanonicalSigner()
    claim = {
        "version": "1.0.0",
        "instance_id": "remote-x",
        "authoritative_rank": 9,
        "capabilities": ["execute"],
        "metadata": {"distributed": {}, "integrity": {}},
        "privacy": {"mode": "public", "exported": False},
    }
    signed_claim = signer.sign_claim(claim, signer_id="sutarti.remote.dark")

    with pytest.raises(RegistryVerificationError) as exc:
        runtime.sync(
            {
                "family": "personas",
                "entry_id": "persona.secret",
                "claim": signed_claim,
            }
        )

    assert exc.value.envelope.code == "E-SUT-REG-PROJECTION-PRIVACY"


def test_dark_strict_fails_closed_when_governance_delegation_unavailable() -> None:
    runtime = RegistryHubRuntime(local_instance_id="sut-local", delegation_mode="strict")

    with pytest.raises(RegistryVerificationError) as exc:
        runtime.lookup("providers", "provider.alpha", requester_instance="remote-y")

    assert exc.value.envelope.code == "E-SUT-REG-GOVERNANCE-DELEGATION"


def test_dark_sync_rejects_unsigned_claim() -> None:
    runtime = RegistryHubRuntime(local_instance_id="sut-local")

    with pytest.raises(RegistryVerificationError) as exc:
        runtime.sync(
            {
                "family": "personas",
                "entry_id": "persona.unsigned",
                "claim": {
                    "version": "1.0.0",
                    "instance_id": "remote-z",
                    "authoritative_rank": 1,
                    "capabilities": ["execute"],
                    "metadata": {"distributed": {}, "integrity": {}},
                    "privacy": {"mode": "public", "exported": True},
                },
            }
        )

    assert exc.value.envelope.code == "E-SUT-REG-PROJECTION-INTEGRITY"


def test_dark_sync_rejects_disallowed_local_metadata_domains() -> None:
    runtime = RegistryHubRuntime(local_instance_id="sut-local")
    signer = CanonicalSigner()
    claim = {
        "version": "1.0.0",
        "instance_id": "remote-z",
        "authoritative_rank": 1,
        "capabilities": ["execute"],
        "metadata": {"distributed": {}, "integrity": {}, "governance": {"profile": "leak"}},
        "privacy": {"mode": "public", "exported": True},
    }
    signed_claim = signer.sign_claim(claim, signer_id="sutarti.remote.dark")

    with pytest.raises(RegistryVerificationError) as exc:
        runtime.sync(
            {
                "family": "personas",
                "entry_id": "persona.injected",
                "claim": signed_claim,
            }
        )

    assert exc.value.envelope.code == "E-SUT-REG-PROJECTION-METADATA"
