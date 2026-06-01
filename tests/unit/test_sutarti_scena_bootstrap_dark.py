from __future__ import annotations

import pytest

from sutarti.engine.execution.executor import ExecutorRuntime
from sutarti.scena import ScenaExecutionAdapter, ScenaRegistry
from sutarti.scena.errors import ScenaContractError, ScenaExecutionError, ScenaSafetyError


def _base_metadata() -> dict[str, object]:
    return {
        "scena_description": "Deterministic dark scena.",
        "scena_tags": ["bootstrap"],
        "scena_capabilities": ["execute"],
        "scena_constraints": ["deterministic_only"],
        "scena_telemetry_metadata": {"lane": "sutarti", "visibility": {"mode": "public", "exported": True}},
    }


def _base_nodes() -> list[dict[str, object]]:
    return [
        {"node_id": "start.dark", "node_type": "start", "node_metadata": {}},
        {"node_id": "map.dark", "node_type": "mapping", "node_metadata": {"mapping": {"state": "ok"}}},
        {"node_id": "end.dark", "node_type": "end", "node_metadata": {}},
    ]


def _base_definition() -> dict[str, object]:
    return {
        "scena_id": "sutarti.bootstrap.scena.dark",
        "scena_version": "1.0.0",
        "scena_type": "flow",
        "scena_visibility": "public",
        "scena_metadata": _base_metadata(),
        "scena_nodes": _base_nodes(),
        "scena_transitions": {
            "start.dark": {"next": "map.dark"},
            "map.dark": {"next": "end.dark"},
        },
    }


def test_dark_invalid_scena_schema_rejected() -> None:
    definition = _base_definition()
    definition["scena_type"] = "nondeterministic"

    with pytest.raises(ScenaContractError) as exc:
        ScenaRegistry().load_from_memory(definition)

    assert exc.value.envelope.code == "E-SUT-SCENA-CONTRACT"


def test_dark_invalid_scena_transition_rejected() -> None:
    definition = _base_definition()
    definition["scena_transitions"] = {
        "start.dark": {"next": "missing.node"},
        "map.dark": {"next": "end.dark"},
    }

    with pytest.raises(ScenaContractError) as exc:
        ScenaRegistry().load_from_memory(definition)

    assert exc.value.envelope.code == "E-SUT-SCENA-CONTRACT"


def test_dark_invalid_scena_node_rejected() -> None:
    definition = _base_definition()
    definition["scena_nodes"] = [
        {"node_id": "start.dark", "node_type": "start", "node_metadata": {}},
        {"node_id": "invoke.bad", "node_type": "persona_invoke", "node_metadata": {"persona_id": "sutarti.bootstrap"}},
        {"node_id": "end.dark", "node_type": "end", "node_metadata": {}},
    ]
    definition["scena_transitions"] = {
        "start.dark": {"next": "invoke.bad"},
        "invoke.bad": {"next": "end.dark"},
    }

    with pytest.raises(ScenaContractError) as exc:
        ScenaRegistry().load_from_memory(definition)

    assert exc.value.envelope.code == "E-SUT-SCENA-NODE"


def test_dark_unsafe_scena_operation_rejected() -> None:
    definition = _base_definition()
    definition["scena_visibility"] = "private"

    with pytest.raises(ScenaSafetyError) as exc:
        ScenaRegistry().load_from_memory(definition)

    assert exc.value.envelope.code == "E-SUT-SCENA-SAFETY-VISIBILITY"


def test_dark_tampered_scena_hash_rejected() -> None:
    with pytest.raises(ScenaContractError) as exc:
        ScenaRegistry().load_from_memory({**_base_definition(), "scena_hash": "tampered"})

    assert exc.value.envelope.code == "E-SUT-SCENA-CONTRACT-HASH"


def test_dark_invalid_scena_decision_input_rejected() -> None:
    definition = {
        "scena_id": "sutarti.bootstrap.scena.decision",
        "scena_version": "1.0.0",
        "scena_type": "decision",
        "scena_visibility": "public",
        "scena_metadata": _base_metadata(),
        "scena_nodes": [
            {"node_id": "start.decide", "node_type": "start", "node_metadata": {}},
            {"node_id": "decide.node", "node_type": "decision", "node_metadata": {"allowed_outcomes": ["allow", "deny"]}},
            {"node_id": "end.decide", "node_type": "end", "node_metadata": {}},
        ],
        "scena_transitions": {
            "start.decide": {"next": "decide.node"},
            "decide.node": {"allow": "end.decide", "deny": "end.decide"},
        },
    }
    registry = ScenaRegistry()
    registry.load_from_memory(definition)

    with pytest.raises(ScenaExecutionError) as exc:
        ScenaExecutionAdapter(registry=registry).execute(
            ExecutorRuntime(),
            scena_id="sutarti.bootstrap.scena.decision",
            logical_time=1,
            metadata={"visibility": {"mode": "public", "exported": True}},
        )

    assert exc.value.envelope.code == "E-SUT-SCENA-EXEC-DECISION"
