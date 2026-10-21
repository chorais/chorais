"""Unit tests for the authoritative state-transition digest chain (ECOS-A WU-3D D4)."""

from __future__ import annotations

from chorais.runtime.executable_plan import ExecutableTransition, PredicateIR
from chorais.runtime.runtime_classes import RuntimeState
from chorais.runtime.state_transition import StateTransitionEngine


def _transition(
    transition_id: str,
    from_stage_id: str,
    to_stage_id: str,
    *,
    kind: str = "always",
    expression: str | None = None,
    raw: str | None = None,
    priority: int = 0,
) -> ExecutableTransition:
    return ExecutableTransition(
        transition_id=transition_id,
        from_stage_id=from_stage_id,
        to_stage_id=to_stage_id,
        predicate_ir=PredicateIR(kind=kind, expression=expression, raw=raw),
        priority=priority,
    )


def test_digest_chain_is_deterministic() -> None:
    state = RuntimeState(current_stage_id="alpha")
    transitions = [
        _transition(
            "t1",
            "alpha",
            "beta",
            kind="conditional",
            expression="outputs.ready == true",
            priority=3,
        ),
        _transition("t2", "beta", "gamma"),
    ]
    engine = StateTransitionEngine()
    first = engine.apply(prior_state=state, transitions=transitions)
    second = engine.apply(prior_state=state, transitions=transitions)
    assert first.transition_digests == second.transition_digests
    assert first.state == second.state
    assert len(first.transition_digests) == 2
    assert first.transition_digests[0] != first.transition_digests[1]


def test_predicate_and_priority_preserved_losslessly() -> None:
    state = RuntimeState(current_stage_id="alpha")
    transitions = [
        _transition(
            "t1",
            "alpha",
            "beta",
            kind="conditional",
            expression="x == 1",
            raw="when x == 1",
            priority=7,
        ),
        _transition("t2", "alpha", "gamma", priority=2),
    ]
    snapshot = StateTransitionEngine().apply(prior_state=state, transitions=transitions)
    assert [record.predicate_kind for record in snapshot.records] == ["conditional", "always"]
    assert [record.predicate_expression for record in snapshot.records] == ["x == 1", None]
    assert [record.predicate_raw for record in snapshot.records] == ["when x == 1", None]
    assert [record.priority for record in snapshot.records] == [7, 2]
    assert [record.from_stage_id for record in snapshot.records] == ["alpha", "alpha"]
    assert [record.to_stage_id for record in snapshot.records] == ["beta", "gamma"]


def test_state_evolution_advances_stage_cursor() -> None:
    state = RuntimeState(current_stage_id="alpha", stage_counter=0)
    transitions = [
        _transition("t1", "alpha", "beta"),
        _transition("t2", "beta", "gamma"),
    ]
    snapshot = StateTransitionEngine().apply(prior_state=state, transitions=transitions)
    assert snapshot.state["current_stage_id"] == "gamma"
    assert snapshot.state["stage_counter"] == 2
    assert snapshot.records[-1].state_digest == snapshot.transition_digests[-1]


def test_chain_is_sensitive_to_transition_semantics() -> None:
    state = RuntimeState(current_stage_id="alpha")
    engine = StateTransitionEngine()
    base = engine.apply(prior_state=state, transitions=[_transition("t1", "alpha", "beta")])
    retargeted = engine.apply(
        prior_state=state,
        transitions=[_transition("t1", "alpha", "beta", priority=5)],
    )
    re_predicate = engine.apply(
        prior_state=state,
        transitions=[_transition("t1", "alpha", "beta", kind="conditional", expression="flag == true")],
    )
    assert base.transition_digests != retargeted.transition_digests
    assert base.transition_digests != re_predicate.transition_digests


def test_empty_transitions_yield_root_only_snapshot() -> None:
    state = RuntimeState(current_stage_id="alpha", stage_counter=4)
    snapshot = StateTransitionEngine().apply(prior_state=state, transitions=[])
    assert snapshot.transition_digests == ()
    assert snapshot.records == ()
    assert snapshot.state["current_stage_id"] == "alpha"
    assert snapshot.state["stage_counter"] == 4