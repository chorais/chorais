from __future__ import annotations

from sutarti.engine.communication.signer import CanonicalSigner
from sutarti.engine.registry.hub import RegistryHubRuntime


def test_distributed_projection_sync_and_lookup_fastlane() -> None:
    runtime = RegistryHubRuntime(local_instance_id="local-a")
    signer = CanonicalSigner()
    claim = {
        "version": "1.0.0",
        "instance_id": "remote-z",
        "authoritative_rank": 5,
        "capabilities": ["execute"],
        "metadata": {"distributed": {}, "integrity": {}},
        "privacy": {"mode": "public", "exported": True},
    }
    signed_claim = signer.sign_claim(claim, signer_id="sutarti.remote.fastlane")
    sync_result = runtime.sync(
        {
            "family": "personas",
            "entry_id": "persona.remote",
            "claim": signed_claim,
        }
    )

    resolved = runtime.lookup("personas", "persona.remote", capability="execute")

    assert sync_result["accepted"] == 1
    assert resolved["resolved"]["instance_id"] == "remote-z"
    assert resolved["distributed_metadata"]["lineage"]["candidate_count"] == 1
