from __future__ import annotations

from .contracts import ScenaContract
from .errors import (
    ScenaContractError,
    ScenaExecutionError,
    ScenaRegistryError,
    ScenaSafetyError,
    ScenaVerificationError,
)
from .flow_control import ScenaFlowController
from .graph_builder import ScenaExecutionGraph, ScenaGraphBuilder
from .graph_schema import ScenaGraphSchema
from .metadata import ScenaMetadata
from .nodes import (
    DecisionNode,
    EndNode,
    ErrorNode,
    IRInvokeNode,
    MapNode,
    PersonaInvokeNode,
    ScenaNode,
    StartNode,
    TransformNode,
)
from .registry import ScenaRegistry
from .safety import ScenaSafetyEnforcer, ScenaSafetyPolicy
from .transition_engine import ScenaTransitionEngine
from .verification import ScenaVerifier


def __getattr__(name: str):
    if name == "ScenaExecutionAdapter":
        from .execution_adapter import ScenaExecutionAdapter

        return ScenaExecutionAdapter
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")

__all__ = [
    "DecisionNode",
    "EndNode",
    "ErrorNode",
    "IRInvokeNode",
    "MapNode",
    "PersonaInvokeNode",
    "ScenaContract",
    "ScenaContractError",
    "ScenaExecutionAdapter",
    "ScenaExecutionGraph",
    "ScenaExecutionError",
    "ScenaFlowController",
    "ScenaGraphBuilder",
    "ScenaGraphSchema",
    "ScenaMetadata",
    "ScenaNode",
    "ScenaRegistry",
    "ScenaRegistryError",
    "ScenaSafetyEnforcer",
    "ScenaSafetyError",
    "ScenaSafetyPolicy",
    "ScenaTransitionEngine",
    "ScenaVerificationError",
    "ScenaVerifier",
    "StartNode",
    "TransformNode",
]