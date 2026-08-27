from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from ..engine.telemetry.runtime import TelemetryRuntime
from .errors import ClusterRegistryError
from .topology import ClusterTopology
from .verification import ClusterVerifier


@dataclass(slots=True)
class ClusterRegistry:
    verifier: ClusterVerifier = field(default_factory=ClusterVerifier)
    telemetry: TelemetryRuntime | None = None
    topologies: dict[str, ClusterTopology] = field(default_factory=dict)

    def load_from_memory(self, definition: dict[str, Any]) -> ClusterTopology:
        topology = ClusterTopology.from_definition(definition)
        self.verifier.verify_topology(topology)
        existing = self.topologies.get(topology.cluster_id)
        if existing is not None and existing.cluster_hash != topology.cluster_hash:
            raise ClusterRegistryError(
                code="E-SUT-CLUSTER-REGISTRY",
                message="cluster registry hash mismatch",
                details={"cluster_id": topology.cluster_id},
            )
        self.topologies[topology.cluster_id] = topology
        self._emit_load_event(topology, source="memory")
        return topology

    def load_from_disk(self, path: str | Path) -> ClusterTopology:
        location = Path(path)
        if not location.exists():
            raise ClusterRegistryError(
                code="E-SUT-CLUSTER-REGISTRY",
                message="cluster definition file does not exist",
                details={"path": str(location)},
            )
        try:
            definition = json.loads(location.read_text(encoding="utf-8"))
        except Exception as exc:
            raise ClusterRegistryError(
                code="E-SUT-CLUSTER-REGISTRY",
                message="cluster definition file is malformed",
                details={"path": str(location)},
            ) from exc
        topology = self.load_from_memory(definition)
        self._emit_load_event(topology, source=str(location))
        return topology

    def lookup(self, cluster_id: str) -> ClusterTopology:
        topology = self.topologies.get(str(cluster_id))
        if topology is None:
            raise ClusterRegistryError(
                code="E-SUT-CLUSTER-REGISTRY",
                message="cluster_id is not registered",
                details={"cluster_id": cluster_id},
            )
        return topology

    def cluster_hash(self, cluster_id: str) -> str:
        return self.lookup(cluster_id).cluster_hash

    def _emit_load_event(self, topology: ClusterTopology, *, source: str) -> None:
        if self.telemetry is None:
            return
        emit_fn = getattr(self.telemetry, "emit_cluster_event", None)
        metadata = {
            "cluster_id": topology.cluster_id,
            "cluster_version": topology.cluster_version,
            "cluster_hash": topology.cluster_hash,
            "source": source,
            "visibility": {"mode": "public", "exported": True},
        }
        if callable(emit_fn):
            emit_fn(message="cluster loaded", operation="cluster_load", logical_time=0, metadata=metadata)
            return
        self.telemetry.emit_log(
            level="INFO",
            message="cluster loaded",
            subsystem="execution",
            operation="cluster_load",
            logical_time=0,
            metadata=metadata,
            safety_metadata={"privacy_mode": "public"},
        )


__all__ = ["ClusterRegistry"]
