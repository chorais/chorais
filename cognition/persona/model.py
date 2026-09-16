"""
Persona Model Loader / Wrapper Skeleton

Authoritative contracts:
    - docs/design/chorais/cognition-engine-api.md
"""

from typing import Any, Mapping

from cognition.engine.contracts import PersonaModel
from cognition.engine.exceptions import SchemaViolation


class PersonaDefinition:
    """
    Wrapper for PersonaModel providing optional helper utilities.

    MVP rules:
        - No logic is implemented.
        - All method bodies must raise NotImplementedError().
    """

    def __init__(self, model: PersonaModel) -> None:
        self.model = model

    @staticmethod
    def load_from_dict(data: Mapping[str, Any]) -> PersonaModel:
        """
        Load a PersonaModel from a raw dictionary.

        Returns:
            PersonaModel

        Raises:
            SchemaViolation (if structure is invalid)
        """
        required = ["persona_id", "version", "cognition", "config"]
        for key in required:
            if key not in data:
                raise SchemaViolation(f"Missing required persona field '{key}'")

        if not isinstance(data["persona_id"], str) or not data["persona_id"]:
            raise SchemaViolation("persona_id must be a non-empty string")
        if not isinstance(data["version"], str) or not data["version"]:
            raise SchemaViolation("version must be a non-empty string")
        if not isinstance(data["cognition"], Mapping):
            raise SchemaViolation("cognition must be a mapping")
        if not isinstance(data["config"], Mapping):
            raise SchemaViolation("config must be a mapping")

        weights = data.get("weights")
        if weights is not None and not isinstance(weights, Mapping):
            raise SchemaViolation("weights must be a mapping when provided")

        return PersonaModel(
            persona_id=data["persona_id"],
            version=data["version"],
            cognition=data["cognition"],
            config=data["config"],
            weights=weights,
            behaviour_config=data.get("behaviour_config"),
            hooks_config=data.get("hooks_config"),
            memory_spec=data.get("memory_spec"),
            governance_spec=data.get("governance_spec"),
            metadata=data.get("metadata"),
        )

    def to_dict(self) -> Mapping[str, Any]:
        """
        Convert the persona definition back to a dictionary.

        Returns:
            Mapping[str, Any]
        """
        return {
            "persona_id": self.model.persona_id,
            "version": self.model.version,
            "cognition": dict(self.model.cognition),
            "config": dict(self.model.config),
            "weights": None if self.model.weights is None else dict(self.model.weights),
            "behaviour_config": None
            if self.model.behaviour_config is None
            else dict(self.model.behaviour_config),
            "hooks_config": None if self.model.hooks_config is None else dict(self.model.hooks_config),
            "memory_spec": None if self.model.memory_spec is None else dict(self.model.memory_spec),
            "governance_spec": None
            if self.model.governance_spec is None
            else dict(self.model.governance_spec),
            "metadata": None if self.model.metadata is None else dict(self.model.metadata),
        }
