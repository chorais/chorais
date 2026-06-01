from __future__ import annotations

import pytest

from sutarti.engine.execution.executor import ExecutorRuntime
from sutarti.scena import ScenaExecutionAdapter, ScenaRegistry
from sutarti.scena.errors import ScenaContractError, ScenaExecutionError, ScenaSafetyError
from sutarti.scena.graph_schema import ScenaGraphSchema


def _base_scena_definition() -> dict[str, object]:
    return {
        "scena_id": "sutarti.execution.graph.dark",
        "scena_version": "1.0.0",
        "scena_type": "flow",
        "scena_visibility": "public",
        "scena_metadata": {
            "scena_description": "Dark graph scena.",
            "scena_tags": ["graph", "dark"],
            "scena_capabilities": ["execute"],
            "scena_constraints": ["deterministic_only"],
            "scena_telemetry_metadata": {"lane": "sutarti", "visibility": {"mode": "public", "exported": True}},
        },
        "scena_nodes": [
            {"node_id": "start.dark", "node_type": "start", "node_metadata": {}},
            {"node_id": "map.dark", "node_type": "mapping", "node_metadata": {"mapping": {"state": "ok"}}},
            {"node_id": "end.dark", "node_type": "end", "node_metadata": {}},
        ],
        "scena_transitions": {
            "start.dark": {"next": "map.dark"},
            "map.dark": {"next": "end.dark"},
        },
    }


def test_dark_invalid_graph_cycle_rejected() -> None:
    definition = _base_scena_definition()
    definition["scena_transitions"] = {
        "start.dark": {"next": "map.dark"},
        "map.dark": {"next": "start.dark"},
    }

    with pytest.raises(ScenaContractError) as exc:
        ScenaRegistry().load_from_memory(definition)

    assert exc.value.envelope.code == "E-SUT-SCENA-GRAPH"


def test_dark_invalid_graph_unreachable_node_rejected() -> None:
    definition = _base_scena_definition()
    definition["scena_nodes"] = [
        {"node_id": "start.dark", "node_type": "start", "node_metadata": {}},
        {"node_id": "map.dark", "node_type": "mapping", "node_metadata": {"mapping": {"state": "ok"}}},
        {"node_id": "end.dark", "node_type": "end", "node_metadata": {}},
        {"node_id": "dead.dark", "node_type": "mapping", "node_metadata": {"mapping": {"state": "dead"}}},
    ]

    with pytest.raises(ScenaContractError) as exc:
        ScenaRegistry().load_from_memory(definition)

    assert exc.value.envelope.code == "E-SUT-SCENA-GRAPH"


def test_dark_invalid_graph_ambiguous_branch_rejected() -> None:
    with pytest.raises(ScenaContractError) as exc:
        ScenaGraphSchema.from_definition(
            scena_id="sutarti.graph.ambiguous",
            scena_version="1.0.0",
            nodes=["start", "mid", "end"],
            edges=[
                {"source": "start", "transition": "next", "target": "mid"},
                {"source": "start", "transition": "next", "target": "end"},
                {"source": "mid", "transition": "next", "target": "end"},
            ],
            start_node_id="start",
            end_node_ids=["end"],
        )

    assert exc.value.envelope.code == "E-SUT-SCENA-GRAPH"


def test_dark_invalid_decision_branch_rejected() -> None:
    definition = {
        "scena_id": "sutarti.execution.graph.dark.decision",
        "scena_version": "1.0.0",
        "scena_type": "decision",
        "scena_visibility": "public",
        "scena_metadata": {
            "scena_description": "Dark decision scena.",
            "scena_tags": ["graph", "dark", "decision"],
            "scena_capabilities": ["execute"],
            "scena_constraints": ["deterministic_only"],
            "scena_telemetry_metadata": {"lane": "sutarti", "visibility": {"mode": "public", "exported": True}},
        },
        "scena_nodes": [
            {"node_id": "start.d", "node_type": "start", "node_metadata": {}},
            {"node_id": "choose.d", "node_type": "decision", "node_metadata": {"allowed_outcomes": ["allow", "deny"]}},
            {"node_id": "end.d", "node_type": "end", "node_metadata": {}},
        ],
        "scena_transitions": {
            "start.d": {"next": "choose.d"},
            "choose.d": {"allow": "end.d", "deny": "end.d"},
        },
    }
    registry = ScenaRegistry()
    registry.load_from_memory(definition)

    with pytest.raises(ScenaExecutionError) as exc:
        ScenaExecutionAdapter(registry=registry).execute(
            ExecutorRuntime(),
            scena_id="sutarti.execution.graph.dark.decision",
            logical_time=1,
            decision_inputs={"choose.d": "unknown"},
            metadata={"visibility": {"mode": "public", "exported": True}},
        )

    assert exc.value.envelope.code in {"E-SUT-SCENA-BRANCH", "E-SUT-SCENA-EXEC"}


def test_dark_unsafe_graph_operation_rejected() -> None:
    definition = _base_scena_definition()
    definition["scena_visibility"] = "private"

    with pytest.raises(ScenaSafetyError) as exc:
        ScenaRegistry().load_from_memory(definition)

    assert exc.value.envelope.code == "E-SUT-SCENA-SAFETY-VISIBILITY"


def test_dark_tampered_graph_hash_rejected() -> None:
    with pytest.raises(ScenaContractError) as exc:
        ScenaGraphSchema.from_definition(
            scena_id="sutarti.graph.hash",
            scena_version="1.0.0",
            nodes=["start", "end"],
            edges=[{"source": "start", "transition": "next", "target": "end"}],
            start_node_id="start",
            end_node_ids=["end"],
            provided_hash="tampered",
        )

    assert exc.value.envelope.code == "E-SUT-SCENA-GRAPH-HASH"
