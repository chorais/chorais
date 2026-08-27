from __future__ import annotations

from dataclasses import dataclass

import pytest

from sutarti.engine.registry.errors import RegistryVerificationError
from sutarti.engine.registry.hub import RegistryHubRuntime


@dataclass(slots=True)
class _StubEntry:
    name: str
    version: str
    metadata_extensions: dict[str, object]


@dataclass(slots=True)
class _StubSemanticVersion:
    major: int
    minor: int
    patch: int


class _StubChoraisHub:
    def __init__(self) -> None:
        self._entries = {
            ("personas", "alpha.persona"): _StubEntry(
                name="alpha.persona",
                version=_StubSemanticVersion(1, 2, 3),
                metadata_extensions={
                    "identity_contract": {"hash": "abc123"},
                    "replay": {"counter": 7},
                    "provenance_contract": {"source": "chorais"},
                    "governance_contract": {"profile": "default"},
                    "security_contract": {"trust_level": "trusted"},
                    "capabilities": ["execute"],
                    "visibility": {"mode": "public", "exported": True},
                },
            ),
            ("personas", "beta.private"): _StubEntry(
                name="beta.private",
                version=_StubSemanticVersion(1, 0, 0),
                metadata_extensions={
                    "identity_contract": {"hash": "def456"},
                    "provenance_contract": {"source": "chorais"},
                    "governance_contract": {"profile": "default"},
                    "security_contract": {"trust_level": "trusted"},
                    "capabilities": ["execute"],
                    "visibility": {"mode": "private", "exported": False},
                },
            )
        }

    def list_entries(self, category: str) -> list[_StubEntry]:
        return [entry for (entry_category, _), entry in self._entries.items() if entry_category == category]

    def get_entry(self, category: str, entry_id: str) -> _StubEntry:
        return self._entries[(category, entry_id)]


def test_registry_lookup_prefers_chorais_authority() -> None:
    runtime = RegistryHubRuntime(local_instance_id="sut-local", chorais_runtime_hub=_StubChoraisHub())

    resolved = runtime.lookup("personas", "alpha.persona", capability="execute")

    assert resolved["resolved"]["source"] == "chorais"
    assert resolved["resolved"]["authoritative_rank"] == 100
    assert resolved["resolved"]["metadata"]["distributed"]["projection"]["rules"] == "public_export_only"
    assert "governance" not in resolved["resolved"]["metadata"]
    assert "security" not in resolved["resolved"]["metadata"]
    assert "identity" not in resolved["resolved"]["metadata"]
    assert "provenance" not in resolved["resolved"]["metadata"]
    assert resolved["distributed_metadata"]["conflict_resolution"]["mode"] == "deterministic_authoritative_rank"


def test_registry_lookup_fails_closed_for_private_local_reference() -> None:
    runtime = RegistryHubRuntime(local_instance_id="sut-local", chorais_runtime_hub=_StubChoraisHub())

    with pytest.raises(RegistryVerificationError) as exc:
        runtime.lookup(
            "personas",
            "beta.private",
            capability="execute",
            requester_instance="remote-sutarti",
        )

    assert exc.value.envelope.code == "E-SUT-REG-PROJECTION-UNRESOLVED"


def test_registry_load_only_projects_public_export_entries() -> None:
    runtime = RegistryHubRuntime(local_instance_id="sut-local", chorais_runtime_hub=_StubChoraisHub())

    projection = runtime.load()

    assert "alpha.persona" in projection["personas"]
    assert "beta.private" not in projection["personas"]
