from __future__ import annotations

from dataclasses import dataclass

from sutarti.engine.registry.hub import RegistryHubRuntime


@dataclass(slots=True)
class _SemanticVersion:
    major: int
    minor: int
    patch: int


@dataclass(slots=True)
class _Entry:
    id: str
    version: _SemanticVersion
    metadata_extensions: dict[str, object]


class _Hub:
    def __init__(self) -> None:
        self._entries = {
            ("providers", "provider.alpha"): _Entry(
                id="provider.alpha",
                version=_SemanticVersion(2, 1, 0),
                metadata_extensions={
                    "visibility": {"mode": "public", "exported": True},
                    "identity_contract": {"hash": "provider-alpha-hash"},
                    "security_contract": {"trust_level": "trusted"},
                    "governance_contract": {"profile": "default"},
                    "provenance_contract": {"source": "chorais"},
                    "routing": {
                        "cluster_id": "cluster-a",
                        "node_id": "node-1",
                        "routing_strategy": "local-first",
                        "failover_strategy": "single-hop",
                        "retry_strategy": "bounded",
                        "max_attempts": 2,
                    },
                    "capabilities": ["infer"],
                },
            )
        }

    def list_entries(self, category: str) -> list[_Entry]:
        return [entry for (entry_category, _), entry in self._entries.items() if entry_category == category]

    def get_entry(self, category: str, entry_id: str) -> _Entry:
        return self._entries[(category, entry_id)]


def test_golden_registry_projection_is_deterministic() -> None:
    hub = _Hub()
    left = RegistryHubRuntime(local_instance_id="sut-a", chorais_runtime_hub=hub)
    right = RegistryHubRuntime(local_instance_id="sut-a", chorais_runtime_hub=hub)

    left_projection = left.load()
    right_projection = right.load()
    left_lookup = left.lookup("providers", "provider.alpha", capability="infer")
    right_lookup = right.lookup("providers", "provider.alpha", capability="infer")

    assert left_projection == right_projection
    assert left_lookup["resolved"] == right_lookup["resolved"]
    assert left_lookup["resolved"]["metadata"]["distributed"]["routing"]["cluster_id"] == "cluster-a"
    assert left_lookup["resolved"]["metadata"]["distributed"]["envelope"]["schema"] == "sutarti.registry.projection.v1"
