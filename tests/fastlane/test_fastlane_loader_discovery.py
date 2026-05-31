from __future__ import annotations

from tests.fastlane._fastlane_helpers import digest, loader_discovery_results


def test_fastlane_loader_trust_and_discovery_enforcement() -> None:
    result = loader_discovery_results()

    assert result["accepted"] is False
    assert result["enforcement_action"] == "block"
    assert any(item["code"] == "X9.E004" for item in result["diagnostics"])


def test_fastlane_loader_registry_metadata_immutable() -> None:
    first = loader_discovery_results()
    second = loader_discovery_results()

    assert first == second
    assert digest(first["security_metadata"]) == digest(second["security_metadata"])
