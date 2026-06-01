from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from .errors import ScenaExecutionError
from .nodes import ScenaNode


@dataclass(slots=True)
class ScenaBranchingResolver:
    def resolve_transition_key(self, node: ScenaNode, *, request: dict[str, Any]) -> str:
        if node.node_type == "decision":
            return self._decision_transition_key(node=node, request=request)
        if node.node_type in {"persona_invoke", "ir_invoke"}:
            return "next"
        if node.node_type == "error":
            return "error"
        return "next"

    def _decision_transition_key(self, *, node: ScenaNode, request: dict[str, Any]) -> str:
        decision_inputs = request.get("decision_inputs", {}) if isinstance(request.get("decision_inputs", {}), dict) else {}
        value = decision_inputs.get(node.node_id)
        if value is None:
            raise ScenaExecutionError(
                code="E-SUT-SCENA-BRANCH",
                message="decision node missing deterministic branch input",
                details={"node_id": node.node_id},
            )
        if isinstance(value, bool):
            return "true" if value else "false"
        return str(value)

    def validate_branching(self, node: ScenaNode, *, available_transitions: tuple[str, ...], request: dict[str, Any]) -> str:
        transition_key = self.resolve_transition_key(node, request=request)
        if transition_key not in available_transitions:
            raise ScenaExecutionError(
                code="E-SUT-SCENA-BRANCH",
                message="branch transition target is missing",
                details={"node_id": node.node_id, "transition_key": transition_key},
            )
        return transition_key


__all__ = ["ScenaBranchingResolver"]
