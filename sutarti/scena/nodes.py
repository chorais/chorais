from __future__ import annotations

from dataclasses import dataclass
from types import MappingProxyType
from typing import Any

from ..engine.communication.serializer import CanonicalSerializer
from .errors import ScenaContractError, ScenaExecutionError
from .metadata import thaw_value


_ALLOWED_NODE_TYPES = frozenset(
    {
        "start",
        "end",
        "decision",
        "mapping",
        "transform",
        "persona_invoke",
        "ir_invoke",
        "error",
    }
)


def _freeze_metadata(value: Any) -> Any:
    if isinstance(value, dict):
        return MappingProxyType({str(key): _freeze_metadata(value[key]) for key in sorted(value.keys(), key=lambda item: str(item))})
    if isinstance(value, list):
        return tuple(_freeze_metadata(item) for item in value)
    if value is None or isinstance(value, (bool, int, float, str)):
        return value
    raise ScenaContractError(
        code="E-SUT-SCENA-NODE",
        message="scena node metadata contains unsupported value type",
        details={"type": type(value).__name__},
    )


@dataclass(frozen=True, slots=True)
class ScenaNode:
    node_id: str
    node_type: str
    node_metadata: MappingProxyType[str, Any]

    @classmethod
    def from_definition(cls, definition: dict[str, Any]) -> "ScenaNode":
        if not isinstance(definition, dict):
            raise ScenaContractError(
                code="E-SUT-SCENA-NODE",
                message="scena node definition must be a mapping",
            )
        serializer = CanonicalSerializer()
        node_id = str(definition.get("node_id", "")).strip()
        node_type = str(definition.get("node_type", "")).strip()
        if not node_id:
            raise ScenaContractError(
                code="E-SUT-SCENA-NODE",
                message="node_id is required",
            )
        if node_type not in _ALLOWED_NODE_TYPES:
            raise ScenaContractError(
                code="E-SUT-SCENA-NODE",
                message="node_type is invalid",
                details={"node_type": node_type},
            )
        metadata_raw = definition.get("node_metadata", {})
        if not isinstance(metadata_raw, dict):
            raise ScenaContractError(
                code="E-SUT-SCENA-NODE",
                message="node_metadata must be a mapping",
            )
        metadata = _freeze_metadata(serializer.canonical_projection(metadata_raw))
        node_class = _NODE_CLASS_BY_TYPE[node_type]
        node = node_class(node_id=node_id, node_type=node_type, node_metadata=metadata)
        node.validate()
        return node

    def validate(self) -> None:
        if any(token in self.node_id.lower() for token in ("random", "time", "uuid")):
            raise ScenaContractError(
                code="E-SUT-SCENA-NODE",
                message="node_id contains nondeterministic token",
                details={"node_id": self.node_id},
            )

    def canonical_projection(self) -> dict[str, Any]:
        return {
            "node_id": self.node_id,
            "node_type": self.node_type,
            "node_metadata": thaw_value(self.node_metadata),
        }

    def transition_key(self, request: dict[str, Any] | None = None) -> str:
        return "next"

    def execute(self, context: dict[str, Any]) -> dict[str, Any]:
        return {"node_id": self.node_id, "node_type": self.node_type, "status": "executed"}


@dataclass(frozen=True, slots=True)
class StartNode(ScenaNode):
    def validate(self) -> None:
        ScenaNode.validate(self)
        if thaw_value(self.node_metadata):
            raise ScenaContractError(
                code="E-SUT-SCENA-NODE",
                message="start node must not contain metadata",
                details={"node_id": self.node_id},
            )


@dataclass(frozen=True, slots=True)
class EndNode(ScenaNode):
    def validate(self) -> None:
        ScenaNode.validate(self)

    def execute(self, context: dict[str, Any]) -> dict[str, Any]:
        return {"node_id": self.node_id, "node_type": self.node_type, "status": "completed"}


@dataclass(frozen=True, slots=True)
class DecisionNode(ScenaNode):
    def validate(self) -> None:
        ScenaNode.validate(self)
        metadata = thaw_value(self.node_metadata)
        outcomes = metadata.get("allowed_outcomes", [])
        if not isinstance(outcomes, list) or not outcomes:
            raise ScenaContractError(
                code="E-SUT-SCENA-NODE",
                message="decision node requires allowed_outcomes",
                details={"node_id": self.node_id},
            )
        if any(any(token in str(item).lower() for token in ("random", "time", "uuid")) for item in outcomes):
            raise ScenaContractError(
                code="E-SUT-SCENA-NODE",
                message="decision node contains nondeterministic outcome",
                details={"node_id": self.node_id},
            )

    def transition_key(self, request: dict[str, Any] | None = None) -> str:
        decision_inputs = request.get("decision_inputs", {}) if isinstance(request, dict) else {}
        value = decision_inputs.get(self.node_id)
        if value is None:
            raise ScenaExecutionError(
                code="E-SUT-SCENA-EXEC-DECISION",
                message="decision node requires deterministic decision input",
                details={"node_id": self.node_id},
            )
        outcome = str(value)
        allowed = thaw_value(self.node_metadata).get("allowed_outcomes", [])
        if outcome not in allowed:
            raise ScenaExecutionError(
                code="E-SUT-SCENA-EXEC-DECISION",
                message="decision outcome is not permitted",
                details={"node_id": self.node_id, "outcome": outcome},
            )
        return outcome

    def execute(self, context: dict[str, Any]) -> dict[str, Any]:
        outcome = self.transition_key(context.get("request", {}))
        return {"node_id": self.node_id, "node_type": self.node_type, "status": "decided", "outcome": outcome}


@dataclass(frozen=True, slots=True)
class MapNode(ScenaNode):
    def validate(self) -> None:
        ScenaNode.validate(self)
        metadata = thaw_value(self.node_metadata)
        mapping = metadata.get("mapping", {})
        if not isinstance(mapping, dict) or not mapping:
            raise ScenaContractError(
                code="E-SUT-SCENA-NODE",
                message="mapping node requires non-empty mapping",
                details={"node_id": self.node_id},
            )

    def execute(self, context: dict[str, Any]) -> dict[str, Any]:
        mapping = thaw_value(self.node_metadata).get("mapping", {})
        output = context.setdefault("scena_output", {})
        for key, value in mapping.items():
            output[str(key)] = value
        return {"node_id": self.node_id, "node_type": self.node_type, "status": "mapped", "output": dict(output)}


@dataclass(frozen=True, slots=True)
class TransformNode(ScenaNode):
    def validate(self) -> None:
        ScenaNode.validate(self)
        metadata = thaw_value(self.node_metadata)
        transforms = metadata.get("transforms", [])
        if not isinstance(transforms, list) or not transforms:
            raise ScenaContractError(
                code="E-SUT-SCENA-NODE",
                message="transform node requires transforms list",
                details={"node_id": self.node_id},
            )
        for transform in transforms:
            if not isinstance(transform, dict):
                raise ScenaContractError(
                    code="E-SUT-SCENA-NODE",
                    message="transform entries must be mappings",
                    details={"node_id": self.node_id},
                )
            if str(transform.get("operation", "")) != "assign":
                raise ScenaContractError(
                    code="E-SUT-SCENA-NODE",
                    message="transform node only supports deterministic assign operation",
                    details={"node_id": self.node_id},
                )

    def execute(self, context: dict[str, Any]) -> dict[str, Any]:
        output = context.setdefault("scena_output", {})
        for transform in thaw_value(self.node_metadata).get("transforms", []):
            output[str(transform.get("target", ""))] = transform.get("value")
        return {"node_id": self.node_id, "node_type": self.node_type, "status": "transformed", "output": dict(output)}


@dataclass(frozen=True, slots=True)
class PersonaInvokeNode(ScenaNode):
    def validate(self) -> None:
        ScenaNode.validate(self)
        metadata = thaw_value(self.node_metadata)
        persona_id = str(metadata.get("persona_id", "")).strip()
        steps = metadata.get("steps", [])
        if not persona_id or not isinstance(steps, list) or not steps:
            raise ScenaContractError(
                code="E-SUT-SCENA-NODE",
                message="persona invoke node requires persona_id and non-empty steps",
                details={"node_id": self.node_id},
            )

    def execute(self, context: dict[str, Any]) -> dict[str, Any]:
        adapter = context.get("persona_adapter")
        executor = context.get("executor")
        if adapter is None or executor is None:
            raise ScenaExecutionError(
                code="E-SUT-SCENA-EXEC-PERSONA",
                message="persona adapter is required for persona invoke node",
                details={"node_id": self.node_id},
            )
        metadata = thaw_value(self.node_metadata)
        result = adapter.execute(
            executor,
            persona_id=str(metadata.get("persona_id", "")),
            persona_version=str(metadata.get("persona_version", "")) or None,
            steps=list(metadata.get("steps", [])),
            logical_time=int(context.get("logical_time", 0)),
            requester_instance=str(context.get("requester_instance", "")) or None,
            registry_hub=context.get("registry_hub"),
            metadata=dict(metadata.get("metadata", {})) if isinstance(metadata.get("metadata", {}), dict) else {},
            memory_operations=list(metadata.get("memory_operations", [])) if isinstance(metadata.get("memory_operations", []), list) else [],
        )
        return {
            "node_id": self.node_id,
            "node_type": self.node_type,
            "status": "persona_invoked",
            "persona_id": result.get("persona_id"),
            "envelope_id": result.get("envelope", {}).get("envelope_id") if isinstance(result.get("envelope"), dict) else None,
        }


@dataclass(frozen=True, slots=True)
class IRInvokeNode(ScenaNode):
    def validate(self) -> None:
        ScenaNode.validate(self)
        ir_reference = str(thaw_value(self.node_metadata).get("ir_reference", "")).strip()
        if not ir_reference:
            raise ScenaContractError(
                code="E-SUT-SCENA-NODE",
                message="ir invoke node requires ir_reference",
                details={"node_id": self.node_id},
            )

    def execute(self, context: dict[str, Any]) -> dict[str, Any]:
        ir_reference = str(thaw_value(self.node_metadata).get("ir_reference", "")).strip()
        return {
            "node_id": self.node_id,
            "node_type": self.node_type,
            "status": "ir_stubbed",
            "ir_reference": ir_reference,
        }


@dataclass(frozen=True, slots=True)
class ErrorNode(ScenaNode):
    def validate(self) -> None:
        ScenaNode.validate(self)
        code = str(thaw_value(self.node_metadata).get("error_code", "")).strip()
        if not code:
            raise ScenaContractError(
                code="E-SUT-SCENA-NODE",
                message="error node requires error_code",
                details={"node_id": self.node_id},
            )

    def execute(self, context: dict[str, Any]) -> dict[str, Any]:
        metadata = thaw_value(self.node_metadata)
        raise ScenaExecutionError(
            code=str(metadata.get("error_code", "E-SUT-SCENA-EXEC-ERROR")),
            message=str(metadata.get("error_message", "error node triggered")),
            details={"node_id": self.node_id},
        )


_NODE_CLASS_BY_TYPE: dict[str, type[ScenaNode]] = {
    "start": StartNode,
    "end": EndNode,
    "decision": DecisionNode,
    "mapping": MapNode,
    "transform": TransformNode,
    "persona_invoke": PersonaInvokeNode,
    "ir_invoke": IRInvokeNode,
    "error": ErrorNode,
}


def node_from_definition(definition: dict[str, Any]) -> ScenaNode:
    return ScenaNode.from_definition(definition)


__all__ = [
    "DecisionNode",
    "EndNode",
    "ErrorNode",
    "IRInvokeNode",
    "MapNode",
    "PersonaInvokeNode",
    "ScenaNode",
    "StartNode",
    "TransformNode",
    "node_from_definition",
]
