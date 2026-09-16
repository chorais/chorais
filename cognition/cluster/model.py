"""
Cluster Model Loader / Wrapper Skeleton

Authoritative contracts:
    - docs/design/chorais/cognition-engine-api.md
"""

from typing import Any, Mapping

from cognition.engine.contracts import ClusterModel
from cognition.engine.exceptions import SchemaViolation


class ClusterDefinition:
    """
    Wrapper for ClusterModel providing optional helper utilities.

    MVP rules:
        - No logic is implemented.
        - All method bodies must raise NotImplementedError().
    """

    def __init__(self, model: ClusterModel) -> None:
        self.model = model

    @staticmethod
    def load_from_dict(data: Mapping[str, Any]) -> ClusterModel:
        """
        Load a ClusterModel from a raw dictionary.

        Returns:
            ClusterModel

        Raises:
            SchemaViolation (if structure is invalid)
        """
        required = ["cluster_id", "version", "cognition", "config"]
        for key in required:
            if key not in data:
                raise SchemaViolation(f"Missing required cluster field '{key}'")

        if not isinstance(data["cluster_id"], str) or not data["cluster_id"]:
            raise SchemaViolation("cluster_id must be a non-empty string")
        if not isinstance(data["version"], str) or not data["version"]:
            raise SchemaViolation("version must be a non-empty string")
        if not isinstance(data["cognition"], Mapping):
            raise SchemaViolation("cognition must be a mapping")
        if not isinstance(data["config"], Mapping):
            raise SchemaViolation("config must be a mapping")

        weights = data.get("weights")
        if weights is not None and not isinstance(weights, Mapping):
            raise SchemaViolation("weights must be a mapping when provided")

        persona_ids = data.get("persona_ids")
        if persona_ids is not None and not isinstance(persona_ids, list):
            raise SchemaViolation("persona_ids must be a list when provided")

        return ClusterModel(
            cluster_id=data["cluster_id"],
            version=data["version"],
            cognition=data["cognition"],
            config=data["config"],
            persona_ids=persona_ids,
            weights=weights,
            hooks_config=data.get("hooks_config"),
            memory_spec=data.get("memory_spec"),
            governance_spec=data.get("governance_spec"),
            metadata=data.get("metadata"),
        )

    def to_dict(self) -> Mapping[str, Any]:
        """
        Convert the cluster definition back to a dictionary.

        Returns:
            Mapping[str, Any]
        """
        return {
            "cluster_id": self.model.cluster_id,
            "version": self.model.version,
            "cognition": dict(self.model.cognition),
            "config": dict(self.model.config),
            "persona_ids": None if self.model.persona_ids is None else list(self.model.persona_ids),
            "weights": None if self.model.weights is None else dict(self.model.weights),
            "hooks_config": None if self.model.hooks_config is None else dict(self.model.hooks_config),
            "memory_spec": None if self.model.memory_spec is None else dict(self.model.memory_spec),
            "governance_spec": None
            if self.model.governance_spec is None
            else dict(self.model.governance_spec),
            "metadata": None if self.model.metadata is None else dict(self.model.metadata),
        }
