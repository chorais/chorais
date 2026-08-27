from __future__ import annotations

from sutarti.engine.communication.signer import CanonicalSigner
from sutarti.engine.registry.hub import RegistryHubRuntime


def test_registry_projection_fastlane_sync_then_resolve() -> None:
    runtime = RegistryHubRuntime(local_instance_id="sut-fast")
    signer = CanonicalSigner()
    claim = {
        "version": "1.4.0",
        "instance_id": "remote-fast",
        "authoritative_rank": 4,
        "capabilities": ["execute"],
        "metadata": {"distributed": {"region": "eu"}, "integrity": {}},
        "privacy": {"mode": "public", "exported": True},
    }
    signed_claim = signer.sign_claim(claim, signer_id="sutarti.remote.fastlane")

    sync_result = runtime.sync(
        {
            "family": "persona",
            "entry_id": "persona.fast",
            "claim": signed_claim,
        }
    )
    resolved = runtime.lookup(
        "personas",
        "persona.fast",
        capability="execute",
        requested_version="1.2.0",
        requester_instance="remote-fast",
    )

    assert sync_result["accepted"] == 1
    assert resolved["resolved"]["instance_id"] == "remote-fast"
    assert resolved["distributed_metadata"]["lineage"]["candidate_count"] == 1
