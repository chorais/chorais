"""WS-4 L-JOIN coordinator unit tests (in-memory fakes, no probe dependency).

Covers the join-semantics contract WS4-D3: strategy decisions (pure), fan-out
with real temporal overlap, timeout modes, deferred cancellation/drain,
deterministic authored-order merging, evidence structure and closed
vocabularies. Commission P4-03..P4-09 semantics are exercised here at unit
level; the System Probe conformance tests (P4-01..P4-12) execute the same
semantics end-to-end through the canonical runtime.
"""

from __future__ import annotations

import threading
import time

import pytest

from chorais.runtime.parallel_coordinator import (
    CODE_ALL_PARTICIPANTS_FAILED,
    CODE_INVALID_TIMEOUT_MODE,
    CODE_MALFORMED_STRATEGY,
    CODE_PARTICIPANT_EXCEPTION,
    CODE_PARTICIPANT_TIMEOUT,
    CODE_QUORUM_UNATTAINABLE,
    CODE_REQUIRED_PARTICIPANT_FAILED,
    CODE_TIMEOUT_FREEZE,
    CODE_TIMEOUT_PARTIAL,
    CODE_UNKNOWN_STRATEGY,
    Participant,
    ParticipantOutcome,
    ParallelCoordinator,
    StrategyError,
    assert_quorum_attainable,
    decide_join,
    merge_participant_events,
    parse_strategy,
)


def outcome_ok(key: str, value: str = "ok") -> ParticipantOutcome:
    return ParticipantOutcome(
        status="succeeded",
        outputs={key: {"value": value}},
        events=({"event_kind": "participant_event", "logical_time": 1, "metadata": {}},),
    )


def outcome_fail(code: str = "runtime.tool.error") -> ParticipantOutcome:
    return ParticipantOutcome(
        status="failed",
        errors=(
            {"severity": "error", "code": code, "message": "boom", "origin": "fake"},
        ),
    )


def sleep_work(seconds: float, result: ParticipantOutcome) -> ParticipantOutcome:
    def work() -> ParticipantOutcome:
        time.sleep(seconds)
        return result

    return work


# ---------------------------------------------------------------------------
# Strategy vocabulary parsing (D3 §3)
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ("ALL", ("all", None)),
        ("all", ("all", None)),  # unauthorable by lexer, normalisation is total
        ("first", ("first", None)),
        ("ANY", ("any", None)),
        ("Named", ("named", None)),
        ("quorum_2", ("quorum", 2)),
        ("QUORUM_7", ("quorum", 7)),
        (" quorum_3 ", ("quorum", 3)),
    ],
)
def test_parse_strategy_accepts_vocabulary(raw, expected):
    assert parse_strategy(raw) == expected


@pytest.mark.parametrize("raw", ["quorum", "quorum_0", "quorum_x"])
def test_parse_strategy_rejects_malformed(raw):
    with pytest.raises(StrategyError) as excinfo:
        parse_strategy(raw)
    assert excinfo.value.code == CODE_MALFORMED_STRATEGY


@pytest.mark.parametrize("raw", ["winner", "fanout", "race"])
def test_parse_strategy_rejects_unknown(raw):
    with pytest.raises(StrategyError) as excinfo:
        parse_strategy(raw)
    assert excinfo.value.code == CODE_UNKNOWN_STRATEGY


@pytest.mark.parametrize("raw", ["", None])
def test_parse_strategy_rejects_non_identifier(raw):
    with pytest.raises(StrategyError) as excinfo:
        parse_strategy(raw)
    assert excinfo.value.code == CODE_MALFORMED_STRATEGY


def test_impossible_quorum_fails_loudly():
    with pytest.raises(StrategyError) as excinfo:
        assert_quorum_attainable(3, 2, stage_id="S")
    assert excinfo.value.code == "scena.materialisation.impossible_quorum"
    assert_quorum_attainable(2, 2, stage_id="S")  # boundary: attainable


# ---------------------------------------------------------------------------
# Pure strategy decisions (D3 §3)
# ---------------------------------------------------------------------------


def test_decide_all_waits_for_every_participant():
    statuses = {"a": "succeeded", "b": "running", "c": "failed"}
    assert decide_join("all", statuses).kind == "continue"
    statuses["b"] = "succeeded"
    decision = decide_join("all", statuses)
    assert decision.kind == "complete"
    assert decision.stage_status == "error"  # c failed


def test_decide_first_wins_on_first_terminal_in_authored_order():
    statuses = {"a": "succeeded", "b": "succeeded"}
    decision = decide_join("first", statuses)
    assert decision.winner == "a"  # authored-order tie-break
    statuses = {"a": "running", "b": "failed"}
    decision = decide_join("first", statuses)
    assert decision.kind == "complete"
    assert decision.winner == "b"
    assert decision.stage_status == "error"


def test_decide_any_completes_on_first_success_only():
    statuses = {"a": "failed", "b": "running", "c": "running"}
    assert decide_join("any", statuses).kind == "continue"
    statuses["c"] = "succeeded"
    decision = decide_join("any", statuses)
    assert decision.kind == "complete"
    assert decision.winner == "c"
    statuses = {"a": "failed", "b": "refused", "c": "timeout"}
    decision = decide_join("any", statuses)
    assert decision.kind == "fail"
    assert decision.cause == "all_participants_failed"


def test_decide_named_tracks_required_set():
    required = frozenset({"b"})
    statuses = {"a": "running", "b": "succeeded", "c": "running"}
    assert decide_join("named", statuses, required_set=required).kind == "complete"
    statuses = {"a": "running", "b": "failed", "c": "running"}
    decision = decide_join("named", statuses, required_set=required)
    assert decision.kind == "fail"
    assert decision.cause == "required_participant_failed"
    assert decision.metadata["required_participant"] == "b"


def test_decide_named_is_deterministic_over_multiple_failures():
    # frozenset iteration order must not leak into the reported cause.
    decisions = {
        decide_join(
            "named",
            {"a": "failed", "b": "failed"},
            required_set=frozenset({"a", "b"}),
        ).metadata["required_participant"]
        for _ in range(20)
    }
    assert decisions == {"a"}  # sorted required order, deterministic


def test_decide_quorum_completes_and_fails_correctly():
    statuses = {"a": "succeeded", "b": "running", "c": "running"}
    assert decide_join("quorum", statuses, quorum_n=2).kind == "continue"
    statuses["b"] = "succeeded"
    assert decide_join("quorum", statuses, quorum_n=2).kind == "complete"
    statuses = {"a": "failed", "b": "failed", "c": "running"}
    decision = decide_join("quorum", statuses, quorum_n=2)
    assert decision.kind == "fail"
    assert decision.cause == "quorum_unattainable"


# ---------------------------------------------------------------------------
# Coordinator: fan-out, overlap, merge determinism
# ---------------------------------------------------------------------------


def participants_a_b_c(coordinator_results: dict[str, ParticipantOutcome]) -> list[Participant]:
    delays = {"a": 0.15, "b": 0.05, "c": 0.10}
    return [
        Participant(key=key, authored_order=index, work=sleep_work(delays[key], result))
        for index, (key, result) in enumerate(coordinator_results.items())
    ]


def test_join_all_overlaps_in_time_and_merges_in_authored_order():
    coordinator = ParallelCoordinator()
    result = coordinator.join(
        participants_a_b_c({"a": outcome_ok("a", "A"), "b": outcome_ok("b", "B"), "c": outcome_ok("c", "C")}),
        strategy="all",
    )
    assert result.status == "success"
    assert result.strategy == "all"
    # Temporal overlap: staggered 0.15/0.05/0.10 must beat sequential 0.30.
    assert result.records[0].key == "a"
    assert result.merged_outputs == {"a": {"value": "A"}, "b": {"value": "B"}, "c": {"value": "C"}}
    # Merge order is authored order regardless of completion order.
    assert [record.key for record in result.records] == ["a", "b", "c"]
    evidence = result.join_evidence
    assert evidence["merge_order"] == ["a", "b", "c"]
    assert evidence["completion_order_observed"][0] == "b"  # fastest, recorded as evidence
    assert all(record.post_join is False for record in result.records)


def test_join_all_aggregates_every_failure():
    coordinator = ParallelCoordinator()
    result = coordinator.join(
        participants_a_b_c({"a": outcome_fail(), "b": outcome_ok("b"), "c": outcome_fail()}),
        strategy="all",
    )
    assert result.status == "error"
    assert result.merged_outputs == {"b": {"value": "ok"}}
    codes = {error["code"] for error in result.errors}
    assert "runtime.tool.error" in codes
    assert len(result.errors) == 2


def test_join_wall_clock_overlap_beats_sequential():
    coordinator = ParallelCoordinator()
    start = time.monotonic()
    coordinator.join(
        participants_a_b_c({"a": outcome_ok("a"), "b": outcome_ok("b"), "c": outcome_ok("c")}),
        strategy="all",
    )
    elapsed = time.monotonic() - start
    assert elapsed < 0.30  # sequential sum would be 0.30


def test_join_first_completes_on_first_terminal_and_abandons_rest():
    coordinator = ParallelCoordinator()
    result = coordinator.join(
        participants_a_b_c({"a": outcome_ok("a", "A"), "b": outcome_ok("b", "B"), "c": outcome_ok("c", "C")}),
        strategy="first",
    )
    assert result.status == "success"
    assert result.winner == "b"  # b finishes first
    assert result.merged_outputs == {"b": {"value": "B"}}
    abandoned = {record.key for record in result.records if record.post_join}
    assert abandoned == {"a", "c"}
    assert result.join_evidence["decision"]["winner"] == "b"


def test_join_first_completes_on_failure_with_winner_attribution():
    coordinator = ParallelCoordinator()
    result = coordinator.join(
        participants_a_b_c({"a": outcome_ok("a"), "b": outcome_fail(), "c": outcome_ok("c")}),
        strategy="first",
    )
    assert result.status == "error"
    assert result.winner == "b"
    assert result.errors[0]["code"] == "runtime.tool.error"


def test_join_any_continues_past_failures_and_selects_first_success():
    coordinator = ParallelCoordinator()
    # Helper delays: a fails at 0.15, b fails at 0.05, c succeeds at 0.10.
    result = coordinator.join(
        participants_a_b_c(
            {
                "a": outcome_fail(),
                "b": outcome_fail(),
                "c": outcome_ok("c", "C"),
            }
        ),
        strategy="any",
    )
    assert result.status == "success"
    assert result.winner == "c"
    assert result.merged_outputs == {"c": {"value": "C"}}


def test_join_any_fails_aggregated_when_all_fail():
    coordinator = ParallelCoordinator()
    result = coordinator.join(
        participants_a_b_c({"a": outcome_fail(), "b": outcome_fail(), "c": outcome_fail()}),
        strategy="any",
    )
    assert result.status == "error"
    codes = [error["code"] for error in result.errors]
    assert codes[0] == CODE_ALL_PARTICIPANTS_FAILED


def test_join_named_completes_on_required_only():
    coordinator = ParallelCoordinator()
    result = coordinator.join(
        participants_a_b_c({"a": outcome_ok("a", "A"), "b": outcome_ok("b", "B"), "c": outcome_ok("c", "C")}),
        strategy="named",
        required_set=frozenset({"b"}),
    )
    assert result.status == "success"
    assert result.winner is None
    # Non-required participants were still running at the decision: abandoned.
    abandoned = {record.key for record in result.records if record.post_join}
    assert "b" not in abandoned
    assert result.join_evidence["cancelled_keys"] == ["a", "c"]


def test_join_named_fails_when_required_fails():
    coordinator = ParallelCoordinator()
    result = coordinator.join(
        participants_a_b_c({"a": outcome_ok("a"), "b": outcome_fail(), "c": outcome_ok("c")}),
        strategy="named",
        required_set=frozenset({"b"}),
    )
    assert result.status == "error"
    assert result.errors[0]["code"] == CODE_REQUIRED_PARTICIPANT_FAILED
    assert result.errors[0]["metadata"]["required_participant"] == "b"


def test_join_quorum_completes_at_n_and_abandons_excess():
    coordinator = ParallelCoordinator()
    result = coordinator.join(
        participants_a_b_c(
            {
                "a": outcome_ok("a", "A"),
                "b": outcome_ok("b", "B"),
                "c": outcome_ok("c", "C"),
            }
        ),
        strategy="quorum",
        quorum_n=2,
    )
    assert result.status == "success"
    assert result.join_evidence["decision"]["metadata"]["quorum_n"] == 2
    # b (0.05s) and c (0.10s) reach the quorum; a (0.15s) is a straggler.
    assert set(result.merged_outputs) == {"b", "c"}
    assert result.join_evidence["cancelled_keys"] == ["a"]


def test_join_quorum_detects_unattainable_at_runtime():
    coordinator = ParallelCoordinator()
    result = coordinator.join(
        participants_a_b_c(
            {
                "a": outcome_fail(),
                "b": sleep_work(0.02, outcome_fail()),
                "c": outcome_ok("c"),
            }
        ),
        strategy="quorum",
        quorum_n=3,
    )
    assert result.status == "error"
    assert result.errors[0]["code"] == CODE_QUORUM_UNATTAINABLE


# ---------------------------------------------------------------------------
# Timeout modes (D3 §7)
# ---------------------------------------------------------------------------


def test_join_continue_mode_marks_expired_participant_timeout():
    coordinator = ParallelCoordinator()
    result = coordinator.join(
        [
            Participant(key="a", authored_order=0, work=sleep_work(0.30, outcome_ok("a")), deadline_s=0.05),
            Participant(key="b", authored_order=1, work=sleep_work(0.02, outcome_ok("b"))),
        ],
        strategy="all",
        timeout_mode="continue",
    )
    assert result.status == "error"
    timeout_record = next(record for record in result.records if record.key == "a")
    assert timeout_record.status == "timeout"
    codes = [error["code"] for error in result.errors]
    assert CODE_PARTICIPANT_TIMEOUT in codes
    # The expired participant's work kept running; it is drained, not killed.
    assert result.join_evidence["participants"][0]["terminal_status"] == "timeout"


def test_join_partial_mode_completes_with_successful_subset():
    coordinator = ParallelCoordinator()
    result = coordinator.join(
        [
            Participant(key="a", authored_order=0, work=sleep_work(0.02, outcome_ok("a"))),
            Participant(key="b", authored_order=1, work=sleep_work(0.40, outcome_ok("b"))),
        ],
        strategy="all",
        timeout_mode="partial",
        scope_deadline_s=0.10,
    )
    assert result.status == "success"
    assert result.timeout_partial is True
    assert result.merged_outputs == {"a": {"value": "ok"}}
    assert result.errors[-1]["code"] == CODE_TIMEOUT_PARTIAL
    assert result.join_evidence["cancelled_keys"] == ["b"]
    assert result.join_evidence["participants"][1]["drain_expired"] is False


def test_join_freeze_mode_fails_stage_loudly():
    coordinator = ParallelCoordinator()
    result = coordinator.join(
        [
            Participant(key="a", authored_order=0, work=sleep_work(0.02, outcome_ok("a"))),
            Participant(key="b", authored_order=1, work=sleep_work(0.40, outcome_ok("b"))),
        ],
        strategy="all",
        timeout_mode="freeze",
        scope_deadline_s=0.10,
    )
    assert result.status == "error"
    assert result.errors[0]["code"] == CODE_TIMEOUT_FREEZE
    assert result.join_evidence["cancelled_keys"] == ["b"]


def test_join_rejects_invalid_timeout_mode():
    coordinator = ParallelCoordinator()
    with pytest.raises(StrategyError) as excinfo:
        coordinator.join([Participant(key="a", authored_order=0, work=lambda: outcome_ok("a"))],
                         strategy="all", timeout_mode="obliterate")
    assert excinfo.value.code == CODE_INVALID_TIMEOUT_MODE


# ---------------------------------------------------------------------------
# Refusal, exceptions, isolation, evidence
# ---------------------------------------------------------------------------


def test_join_refused_participant_fails_all_join():
    coordinator = ParallelCoordinator()
    refused = ParticipantOutcome(
        status="refused",
        errors=(
            {"severity": "error", "code": "governance.tool_denied", "message": "refused", "origin": "governance"},
        ),
    )
    result = coordinator.join(
        participants_a_b_c({"a": outcome_ok("a"), "b": refused, "c": outcome_ok("c")}),
        strategy="all",
    )
    assert result.status == "error"
    refused_record = next(record for record in result.records if record.key == "b")
    assert refused_record.status == "refused"
    assert "governance.tool_denied" in {error["code"] for error in result.errors}


def test_join_participant_exception_is_recorded_as_failure():
    coordinator = ParallelCoordinator()

    def exploding() -> ParticipantOutcome:
        raise RuntimeError("participant exploded")

    result = coordinator.join(
        [Participant(key="a", authored_order=0, work=exploding)],
        strategy="all",
    )
    assert result.status == "error"
    assert result.errors[0]["code"] == CODE_PARTICIPANT_EXCEPTION


def test_join_participants_have_isolated_thread_state():
    """No shared-mutable-state bleed between participants (Commission §7 smoke)."""
    coordinator = ParallelCoordinator()
    lock = threading.Lock()

    def make_work(key: str, sink: dict[str, str]):
        def work() -> ParticipantOutcome:
            time.sleep(0.02)
            local = {"marker": key}
            time.sleep(0.02)
            with lock:
                sink[key] = local["marker"]
            return outcome_ok(key)

        return work

    sink: dict[str, str] = {}
    result = coordinator.join(
        [
            Participant(key="a", authored_order=0, work=make_work("a", sink)),
            Participant(key="b", authored_order=1, work=make_work("b", sink)),
        ],
        strategy="all",
    )
    assert result.status == "success"
    assert sink == {"a": "a", "b": "b"}


def test_join_empty_participant_set_completes_immediately():
    coordinator = ParallelCoordinator()
    result = coordinator.join([], strategy="all")
    assert result.status == "success"
    assert result.merged_outputs == {}
    assert result.records == ()


def test_join_evidence_is_deterministic_across_runs():
    coordinator = ParallelCoordinator()
    participants = participants_a_b_c(
        {"a": outcome_ok("a"), "b": outcome_ok("b"), "c": outcome_ok("c")}
    )
    stable_fields = []
    for _ in range(3):
        result = coordinator.join(participants, strategy="quorum", quorum_n=2)
        evidence = result.join_evidence
        stable_fields.append(
            (
                evidence["join_strategy"],
                tuple(evidence["merge_order"]),
                evidence["decision"]["metadata"]["quorum_n"],
                tuple(sorted(p["key"] for p in evidence["participants"])),
            )
        )
    assert len(set(stable_fields)) == 1
    # b and c attain the quorum (in authored relative order); a is abandoned.
    assert stable_fields[0][1] == ("b", "c")


def test_join_deterministic_assertion_recorded():
    coordinator = ParallelCoordinator()
    result = coordinator.join(
        participants_a_b_c({"a": outcome_ok("a"), "b": outcome_ok("b")}),
        strategy="all",
        deterministic=True,
    )
    assert result.join_evidence["deterministic_asserted"] is True


# ---------------------------------------------------------------------------
# Event merge helper (D2 §6 renumbering)
# ---------------------------------------------------------------------------


def test_merge_participant_events_renumbers_in_authored_order():
    records = (
        type("R", (), {"key": "a", "outcome": ParticipantOutcome(
            status="succeeded",
            events=(
                {"event_kind": "x", "logical_time": 7, "metadata": {}},
                {"event_kind": "y", "logical_time": 9, "metadata": {}},
            ),
        )})(),
        type("R", (), {"key": "b", "outcome": ParticipantOutcome(
            status="succeeded",
            events=({"event_kind": "z", "logical_time": 3, "metadata": {}},),
        )})(),
    )
    events, next_time = merge_participant_events(records, base_logical_time=100, aggregated_keys=["a", "b"])
    assert [event["event_kind"] for event in events] == ["x", "y", "z"]
    assert [event["logical_time"] for event in events] == [100, 101, 102]
    assert events[0]["metadata"]["participant_key"] == "a"
    assert events[0]["metadata"]["participant_logical_time"] == 7
    assert events[2]["metadata"]["participant_key"] == "b"
    assert next_time == 103


def test_merge_participant_events_renumbers_event_ids_for_shared_stage():
    # Two participants ran against the same stage id with participant-local
    # numbering; merged identities must be rebuilt from global logical time
    # so no two merged events carry the same event_id.
    record_type = type("R", (), {})
    record_a = record_type()
    record_a.key = "a"
    record_a.outcome = ParticipantOutcome(
        status="succeeded",
        events=(
            {"event_id": "s:00000001:tool_start", "event_kind": "tool_start", "logical_time": 1, "metadata": {"stage_id": "s"}},
            {"event_id": "s:00000002:tool_end", "event_kind": "tool_end", "logical_time": 2, "metadata": {"stage_id": "s"}},
        ),
    )
    record_b = record_type()
    record_b.key = "b"
    record_b.outcome = ParticipantOutcome(
        status="succeeded",
        events=(
            {"event_id": "s:00000001:tool_start", "event_kind": "tool_start", "logical_time": 1, "metadata": {"stage_id": "s"}},
        ),
    )
    events, next_time = merge_participant_events(
        (record_a, record_b), base_logical_time=50, aggregated_keys=["a", "b"]
    )
    ids = [event["event_id"] for event in events]
    assert len(ids) == len(set(ids)), "merged event ids must be unique"
    assert ids == [
        "s:00000050:tool_start",
        "s:00000051:tool_end",
        "s:00000052:tool_start",
    ]
    assert events[0]["metadata"]["participant_logical_time"] == 1
    assert next_time == 53


def test_merge_participant_events_preserves_id_when_no_stage_id():
    record = type("R", (), {})()
    record.key = "a"
    record.outcome = ParticipantOutcome(
        status="succeeded",
        events=({"event_id": "legacy-id", "event_kind": "x", "logical_time": 1, "metadata": {}},),
    )
    events, _ = merge_participant_events((record,), base_logical_time=0, aggregated_keys=["a"])
    assert events[0]["event_id"] == "legacy-id"


def test_merge_participant_events_skips_non_aggregated():
    records = (
        type("R", (), {"key": "a", "outcome": ParticipantOutcome(
            status="succeeded", events=({"event_kind": "x", "logical_time": 1, "metadata": {}},),
        )})(),
        type("R", (), {"key": "b", "outcome": ParticipantOutcome(
            status="succeeded", events=({"event_kind": "y", "logical_time": 1, "metadata": {}},),
        )})(),
    )
    events, _ = merge_participant_events(records, base_logical_time=0, aggregated_keys=["b"])
    assert [event["event_kind"] for event in events] == ["y"]
