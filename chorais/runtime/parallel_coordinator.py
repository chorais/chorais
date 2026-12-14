"""WS-4 L-JOIN: bounded parallel coordination coordinator.

Realises the join-semantics contract ``WS4-D3-JOIN-SEMANTICS-CONTRACT-01`` and
the parallel-execution design ``WS4-D2-PARALLEL-EXECUTION-DESIGN-01`` under
commission ``AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01``
and the binding determination
``AUTHORITY-CHORAIS-MVP-ER-01-WS4-STRATEGY-SEMANTICS-DETERMINATION-01``.

Design commitments (D2 §5–§8, D3 §2–§9):

- **No second scheduler.** One ``ThreadPoolExecutor`` per join scope, created
  and shut down inside the join. Participants execute *existing* code paths
  (supplied by the fan-out loci as callables); the coordinator owns only
  dispatch, deadline enforcement, strategy decisions, deferred cancellation
  and evidence.
- **Barrier semantics.** All scheduling decisions happen at the join point.
  Wall-clock overlap is the only varying quantity.
- **Authored-order determinism.** Merge order is authored source order,
  always. Completion order is recorded as observed evidence but is never
  decision-bearing. Batch completions are processed in authored order
  (deterministic tie-break), so strategy outcomes are stable across runs
  (P4-12) while temporal overlap remains real (WS4-I).
- **Deferred cancellation with bounded drain.** The join decides at the
  strategy completion point; excluded participants continue to natural
  completion within a bounded grace and are recorded as ``abandoned``
  post-join evidence, never aggregated (D3 §4). Forced termination is out of
  scope.
- **Closed vocabularies.** Participant statuses and strategy names are closed
  sets; unknown or malformed strategy names never reach this module — they
  fail loudly at admission (L-ADMIT, D3 §3/§5). The parse helpers below are
  shared with admission so the vocabulary has one authoritative definition.

Participant identity keys follow D3 §2: ``stage:<name>`` (Level-S deferred
stages) and ``tool:<target>#<invocation_index>`` (Level-I block invocations,
index pre-assigned in authored source order by the dispatching locus).
"""

from __future__ import annotations

import re
import time
from concurrent.futures import Future, ThreadPoolExecutor, wait
from dataclasses import dataclass, field
from typing import Any, Callable, Mapping, Sequence

from chorais.runtime.runtime_classes import canonical_error

# ---------------------------------------------------------------------------
# Closed vocabularies (D3 §2–§3)
# ---------------------------------------------------------------------------

STATUS_PENDING = "pending"
STATUS_RUNNING = "running"
STATUS_SUCCEEDED = "succeeded"
STATUS_FAILED = "failed"
STATUS_TIMEOUT = "timeout"
STATUS_REFUSED = "refused"
STATUS_ABANDONED = "abandoned"

#: Statuses that count as participant failure under every strategy.
FAILURE_STATUSES = frozenset({STATUS_FAILED, STATUS_REFUSED, STATUS_TIMEOUT})
#: Statuses that end a participant's decision-relevant lifetime.
TERMINAL_STATUSES = frozenset({STATUS_SUCCEEDED, *FAILURE_STATUSES})

STRATEGY_ALL = "all"
STRATEGY_FIRST = "first"
STRATEGY_ANY = "any"
STRATEGY_NAMED = "named"
STRATEGY_QUORUM = "quorum"

#: Named strategies; ``quorum_<n>`` is parsed separately (D3 §3.2).
STRATEGY_VOCABULARY = frozenset({STRATEGY_ALL, STRATEGY_FIRST, STRATEGY_ANY, STRATEGY_NAMED})

TIMEOUT_MODE_CONTINUE = "continue"
TIMEOUT_MODE_PARTIAL = "partial"
TIMEOUT_MODE_FREEZE = "freeze"
TIMEOUT_MODES = frozenset({TIMEOUT_MODE_CONTINUE, TIMEOUT_MODE_PARTIAL, TIMEOUT_MODE_FREEZE})

_QUORUM_PATTERN = re.compile(r"^quorum_(\d+)$")

# Canonical error codes emitted by the coordinator (D3 §5, §7).
CODE_PARTICIPANT_TIMEOUT = "runtime.join.participant_timeout"
CODE_TIMEOUT_PARTIAL = "runtime.join.timeout_partial"
CODE_TIMEOUT_FREEZE = "runtime.join.timeout_freeze"
CODE_QUORUM_UNATTAINABLE = "runtime.join.quorum_unattainable"
CODE_ALL_PARTICIPANTS_FAILED = "runtime.join.all_participants_failed"
CODE_REQUIRED_PARTICIPANT_FAILED = "runtime.join.required_participant_failed"
CODE_PARTICIPANT_EXCEPTION = "runtime.join.participant_exception"
CODE_INVALID_TIMEOUT_MODE = "runtime.join.invalid_timeout_mode"
CODE_DETERMINISM_VIOLATION = "runtime.join.determinism_violation"

# Admission-level loud codes shared with L-ADMIT (D3 §3.2) so the strategy
# vocabulary has exactly one authoritative parser.
CODE_UNKNOWN_STRATEGY = "scena.materialisation.unknown_parallel_strategy"
CODE_MALFORMED_STRATEGY = "scena.materialisation.malformed_parallel_strategy"
CODE_IMPOSSIBLE_QUORUM = "scena.materialisation.impossible_quorum"

_DECISION_CONTINUE = "continue"
_DECISION_COMPLETE = "complete"
_DECISION_FAIL = "fail"


class StrategyError(ValueError):
    """Loud strategy-vocabulary failure carrying its canonical error code."""

    def __init__(self, code: str, message: str, metadata: Mapping[str, Any]) -> None:
        super().__init__(message)
        self.code = code
        self.metadata = dict(metadata)


def parse_strategy(raw: Any) -> tuple[str, int | None]:
    """Normalise an authored strategy name to ``(strategy, quorum_n)``.

    Case-insensitive per D3 §3.1 (``ALL``/``All``/``all`` → ``all``; lowercase
    authoring is blocked by the lexer, an authoring asymmetry, not a gap).
    Malformed quorum forms fail loudly with
    ``scena.materialisation.malformed_parallel_strategy``; unrecognised names
    fail loudly with ``scena.materialisation.unknown_parallel_strategy``.
    """
    if not isinstance(raw, str) or not raw.strip():
        raise StrategyError(
            CODE_MALFORMED_STRATEGY,
            "parallel strategy must be a non-empty identifier",
            {"authored": raw},
        )
    name = raw.strip().lower()
    if name in STRATEGY_VOCABULARY:
        return name, None
    if name == "quorum" or name.startswith("quorum_"):
        match = _QUORUM_PATTERN.match(name)
        if match is None:
            raise StrategyError(
                CODE_MALFORMED_STRATEGY,
                f"malformed quorum strategy {raw!r}: expected 'quorum_<n>' with "
                "a positive integer suffix (bare 'quorum' carries no n)",
                {"authored": raw},
            )
        n = int(match.group(1))
        if n < 1:
            raise StrategyError(
                CODE_MALFORMED_STRATEGY,
                f"quorum strategy {raw!r} has non-positive quorum n={n}",
                {"authored": raw, "quorum_n": n},
            )
        return STRATEGY_QUORUM, n
    raise StrategyError(
        CODE_UNKNOWN_STRATEGY,
        f"unknown parallel strategy {raw!r}; recognised vocabulary: "
        f"{', '.join(sorted(STRATEGY_VOCABULARY))}, quorum_<n>",
        {"authored": raw},
    )


def assert_quorum_attainable(quorum_n: int, participant_count: int, *, stage_id: str) -> None:
    """Fail loudly at admission when n exceeds the statically known participant count (D3 §3.2, P4-09)."""
    if quorum_n > participant_count:
        raise StrategyError(
            CODE_IMPOSSIBLE_QUORUM,
            f"stage {stage_id!r} declares quorum n={quorum_n} over "
            f"{participant_count} participant(s); the quorum can never be attained",
            {"stage_id": stage_id, "quorum_n": quorum_n, "participant_count": participant_count},
        )


CODE_INVALID_TIMEOUT_MODE = "runtime.join.invalid_timeout_mode"
CODE_INVALID_TIMEOUT_MS = "runtime.join.invalid_timeout_ms"


def resolve_join_deadlines(
    config: Mapping[str, Any],
    *,
    stage_id: str,
    host_timeout_ms: int | None = None,
) -> tuple[str | None, float | None, float | None]:
    """Resolve authored join timeout configuration to join deadlines (D2 §7).

    Returns ``(timeout_mode, participant_deadline_s, scope_deadline_s)``.
    ``continue`` bounds participants individually; ``partial``/``freeze`` bound
    the join scope. An authored timeout without a mode defaults to
    ``continue``. A tighter host policy clamps the authored deadline (the host
    cannot be loosened by authoring); under ``continue`` the clamp lands on the
    participant deadline because the coordinator ignores scope deadlines there.

    Raises :class:`StrategyError` with loud canonical codes
    (``runtime.join.invalid_timeout_mode`` / ``runtime.join.invalid_timeout_ms``)
    on malformed authored values; loci convert these to stage errors.
    """
    timeout_mode: str | None = None
    mode_raw = config.get("timeout_mode")
    if mode_raw is not None:
        timeout_mode = str(mode_raw).strip().lower()
        if timeout_mode not in TIMEOUT_MODES:
            raise StrategyError(
                CODE_INVALID_TIMEOUT_MODE,
                f"stage {stage_id!r} declares invalid timeout mode {mode_raw!r}; "
                f"expected one of {', '.join(sorted(TIMEOUT_MODES))}",
                {"stage_id": stage_id, "timeout_mode": str(mode_raw)},
            )
    participant_deadline_s: float | None = None
    scope_deadline_s: float | None = None
    ms_raw = config.get("timeout_ms")
    authored_ms: int | None = None
    if ms_raw is not None:
        try:
            authored_ms = int(ms_raw)
        except (TypeError, ValueError):
            authored_ms = None
        if authored_ms is None or authored_ms <= 0:
            raise StrategyError(
                CODE_INVALID_TIMEOUT_MS,
                f"stage {stage_id!r} declares invalid timeout_ms {ms_raw!r}; "
                "expected a positive integer",
                {"stage_id": stage_id, "timeout_ms": str(ms_raw)},
            )
        if timeout_mode is None:
            timeout_mode = TIMEOUT_MODE_CONTINUE
        if timeout_mode == TIMEOUT_MODE_CONTINUE:
            participant_deadline_s = authored_ms / 1000.0
        else:
            scope_deadline_s = authored_ms / 1000.0
    if authored_ms is not None and host_timeout_ms is not None and host_timeout_ms < authored_ms:
        if timeout_mode == TIMEOUT_MODE_CONTINUE:
            participant_deadline_s = host_timeout_ms / 1000.0
        else:
            scope_deadline_s = host_timeout_ms / 1000.0
    return timeout_mode, participant_deadline_s, scope_deadline_s


# ---------------------------------------------------------------------------
# Participant model
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class ParticipantOutcome:
    """What a participant's work callable returns.

    ``status`` is one of ``succeeded | failed | refused``; the coordinator
    assigns ``timeout`` and ``abandoned`` itself (closed vocabulary, D3 §2).
    ``native_result`` carries the caller-native result object (e.g. a
    ``StageResult`` or ``ToolInvocationResult`` pair) untouched so fan-out
    loci adapt without the coordinator knowing their shapes.
    """

    status: str
    outputs: Mapping[str, Any] = field(default_factory=dict)
    errors: tuple[Mapping[str, Any], ...] = ()
    events: tuple[Mapping[str, Any], ...] = ()
    native_result: Any = None
    metadata: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if self.status not in ("succeeded", "failed", "refused"):
            raise ValueError(
                "ParticipantOutcome.status must be 'succeeded', 'failed' or 'refused'"
            )


@dataclass(frozen=True)
class Participant:
    """One unit of concurrent work inside a coordination scope (D2 §5.2)."""

    key: str
    authored_order: int
    work: Callable[[], ParticipantOutcome]
    #: Per-participant deadline in seconds, effective under ``continue`` mode;
    #: ``None`` falls back to the join-level ``participant_deadline_s``.
    deadline_s: float | None = None


@dataclass
class ParticipantRecord:
    """Post-join per-participant record, in authored source order."""

    key: str
    authored_order: int
    status: str
    completion_order: int | None = None
    outcome: ParticipantOutcome | None = None
    #: True when the participant was excluded from aggregation (straggler).
    post_join: bool = False
    drain_expired: bool = False


@dataclass(frozen=True)
class JoinDecision:
    """Strategy decision over a participant-status snapshot (D2 §5.3)."""

    kind: str
    stage_status: str = "success"
    winner: str | None = None
    cause: str | None = None
    metadata: Mapping[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class JoinResult:
    """Deterministic join outcome; fan-out loci adapt this to StageResult."""

    status: str
    strategy: str
    quorum_n: int | None
    merged_outputs: Mapping[str, Any]
    records: tuple[ParticipantRecord, ...]
    winner: str | None
    errors: tuple[Mapping[str, Any], ...]
    join_evidence: Mapping[str, Any]
    decision_kind: str
    timeout_partial: bool = False


# ---------------------------------------------------------------------------
# Strategy registry (pure functions over status snapshots, D2 §5.3)
# ---------------------------------------------------------------------------

def _decide_all(
    statuses: Mapping[str, str], required: frozenset[str], quorum_n: int | None
) -> JoinDecision:
    for status in statuses.values():
        if status not in TERMINAL_STATUSES:
            return JoinDecision(kind=_DECISION_CONTINUE)
    stage_status = "success" if all(s == STATUS_SUCCEEDED for s in statuses.values()) else "error"
    return JoinDecision(kind=_DECISION_COMPLETE, stage_status=stage_status)


def _decide_first(
    statuses: Mapping[str, str], required: frozenset[str], quorum_n: int | None
) -> JoinDecision:
    for key, status in statuses.items():
        if status in TERMINAL_STATUSES:
            stage_status = "success" if status == STATUS_SUCCEEDED else "error"
            return JoinDecision(
                kind=_DECISION_COMPLETE,
                stage_status=stage_status,
                winner=key,
                metadata={"winning_status": status},
            )
    return JoinDecision(kind=_DECISION_CONTINUE)


def _decide_any(
    statuses: Mapping[str, str], required: frozenset[str], quorum_n: int | None
) -> JoinDecision:
    for key, status in statuses.items():
        if status == STATUS_SUCCEEDED:
            return JoinDecision(kind=_DECISION_COMPLETE, stage_status="success", winner=key)
    if all(status in TERMINAL_STATUSES for status in statuses.values()):
        return JoinDecision(
            kind=_DECISION_FAIL,
            stage_status="error",
            cause="all_participants_failed",
            metadata={"failed_count": sum(1 for s in statuses.values() if s in FAILURE_STATUSES)},
        )
    return JoinDecision(kind=_DECISION_CONTINUE)


def _decide_named(
    statuses: Mapping[str, str], required: frozenset[str], quorum_n: int | None
) -> JoinDecision:
    if not required:
        # Defensive: an empty required set is nothing-to-wait-for. Admission
        # (L-ADMIT) refuses named strategies with an unresolvable required set.
        return JoinDecision(kind=_DECISION_COMPLETE, stage_status="success")
    # Sorted iteration: which required failure is reported must not depend on
    # frozenset iteration order (P4-12 determinism).
    for key in sorted(required):
        status = statuses.get(key)
        if status is not None and status in FAILURE_STATUSES:
            return JoinDecision(
                kind=_DECISION_FAIL,
                stage_status="error",
                cause="required_participant_failed",
                metadata={"required_participant": key, "required_status": status},
            )
    if all(statuses.get(key) == STATUS_SUCCEEDED for key in required):
        return JoinDecision(kind=_DECISION_COMPLETE, stage_status="success")
    return JoinDecision(kind=_DECISION_CONTINUE)


def _decide_quorum(
    statuses: Mapping[str, str], required: frozenset[str], quorum_n: int | None
) -> JoinDecision:
    n = int(quorum_n or 0)
    successes = sum(1 for status in statuses.values() if status == STATUS_SUCCEEDED)
    if successes >= n:
        return JoinDecision(
            kind=_DECISION_COMPLETE,
            stage_status="success",
            metadata={"quorum_n": n, "success_count": successes},
        )
    remaining_possible = sum(1 for status in statuses.values() if status not in TERMINAL_STATUSES)
    if successes + remaining_possible < n:
        return JoinDecision(
            kind=_DECISION_FAIL,
            stage_status="error",
            cause="quorum_unattainable",
            metadata={"quorum_n": n, "success_count": successes,
                      "remaining_possible": remaining_possible},
        )
    return JoinDecision(kind=_DECISION_CONTINUE)


_STRATEGY_DECIDERS = {
    STRATEGY_ALL: _decide_all,
    STRATEGY_FIRST: _decide_first,
    STRATEGY_ANY: _decide_any,
    STRATEGY_NAMED: _decide_named,
    STRATEGY_QUORUM: _decide_quorum,
}


def decide_join(
    strategy: str,
    statuses: Mapping[str, str],
    *,
    required_set: frozenset[str] = frozenset(),
    quorum_n: int | None = None,
) -> JoinDecision:
    """Evaluate a strategy over a status snapshot (statuses include ``running``)."""
    decider = _STRATEGY_DECIDERS.get(strategy)
    if decider is None:
        raise StrategyError(
            CODE_UNKNOWN_STRATEGY,
            f"strategy {strategy!r} has no registered decider",
            {"strategy": strategy},
        )
    return decider(statuses, frozenset(required_set), quorum_n)


# ---------------------------------------------------------------------------
# Coordinator
# ---------------------------------------------------------------------------


class ParallelCoordinator:
    """Executes a coordination scope: fan-out, deadlines, join decision, drain.

    One instance may serve many sequential joins; a join creates its own
    thread pool and never shares mutable state across participants (D2 §6).
    """

    def __init__(
        self,
        *,
        drain_grace_s: float = 5.0,
        poll_interval_s: float = 0.01,
    ) -> None:
        if drain_grace_s <= 0:
            raise ValueError("drain_grace_s must be > 0")
        if poll_interval_s <= 0:
            raise ValueError("poll_interval_s must be > 0")
        self._drain_grace_s = drain_grace_s
        self._poll_interval_s = poll_interval_s

    # -- public entry -------------------------------------------------------

    def join(
        self,
        participants: Sequence[Participant],
        *,
        strategy: str,
        quorum_n: int | None = None,
        required_set: frozenset[str] = frozenset(),
        timeout_mode: str | None = None,
        scope_deadline_s: float | None = None,
        participant_deadline_s: float | None = None,
        deterministic: bool = False,
    ) -> JoinResult:
        """Run the participants concurrently and decide the join.

        ``strategy`` must already be normalised (``parse_strategy``); ``all``
        is the derived default when no strategy was authored (D3 §3).
        """
        if timeout_mode is not None and timeout_mode not in TIMEOUT_MODES:
            raise StrategyError(
                CODE_INVALID_TIMEOUT_MODE,
                f"invalid timeout mode {timeout_mode!r}; expected one of "
                f"{', '.join(sorted(TIMEOUT_MODES))}",
                {"timeout_mode": timeout_mode},
            )
        order = sorted(participants, key=lambda p: p.authored_order)
        if not order:
            return self._empty_result(strategy, quorum_n, deterministic)

        start = time.monotonic()
        scope_deadline_at = (
            start + scope_deadline_s
            if timeout_mode in (TIMEOUT_MODE_PARTIAL, TIMEOUT_MODE_FREEZE)
            and scope_deadline_s is not None
            else None
        )

        statuses: dict[str, str] = {p.key: STATUS_RUNNING for p in order}
        outcomes: dict[str, ParticipantOutcome] = {}
        completion_order: list[str] = []
        decided_terminal: set[str] = set()
        decision: JoinDecision | None = None

        # shutdown(wait=False): the bounded drain below is the only wait the
        # join performs; straggler threads continue to natural completion
        # outside the join (deferred cancellation, D3 §4).
        pool = ThreadPoolExecutor(
            max_workers=len(order), thread_name_prefix="chorais-ws4-join"
        )
        try:
            dispatch_at: dict[str, float] = {}
            futures: dict[str, Future] = {}
            for participant in order:
                # Fan-out in authored order; each participant runs its work
                # callable on a pool thread. Dispatch itself assigns no
                # decisions — those happen at the join barrier.
                futures[participant.key] = pool.submit(participant.work)
                dispatch_at[participant.key] = time.monotonic()

            while decision is None:
                pending_keys = [p.key for p in order if statuses[p.key] == STATUS_RUNNING]
                if not pending_keys:
                    candidate = decide_join(
                        strategy, statuses, required_set=required_set, quorum_n=quorum_n
                    )
                    decision = candidate  # all-terminal: never a continue here
                    break

                now = time.monotonic()
                wait_timeout = self._nearest_wait_timeout(
                    order,
                    statuses,
                    dispatch_at,
                    timeout_mode=timeout_mode,
                    participant_deadline_s=participant_deadline_s,
                    scope_deadline_at=scope_deadline_at,
                    now=now,
                )
                done, _not_done = wait(
                    [futures[key] for key in pending_keys], timeout=wait_timeout
                )
                done_keys = {key for key in pending_keys if futures[key] in done}

                if done_keys:
                    # Process batch completions in authored order — the
                    # deterministic tie-break for simultaneous finishes.
                    for participant in order:
                        if participant.key not in done_keys:
                            continue
                        outcome = self._resolve_outcome(futures[participant.key])
                        statuses[participant.key] = outcome.status
                        outcomes[participant.key] = outcome
                        completion_order.append(participant.key)
                        decided_terminal.add(participant.key)
                        candidate = decide_join(
                            strategy, statuses, required_set=required_set, quorum_n=quorum_n
                        )
                        if candidate.kind != _DECISION_CONTINUE:
                            decision = candidate
                            break
                    continue

                now = time.monotonic()
                expired = self._expired_participants(
                    order,
                    statuses,
                    dispatch_at,
                    timeout_mode=timeout_mode,
                    participant_deadline_s=participant_deadline_s,
                    now=now,
                )
                if expired:
                    # ``continue`` mode: per-participant deadline expiry is a
                    # participant-terminal timeout; the join continues per its
                    # strategy (D3 §7). The underlying work keeps running and
                    # becomes a drain straggler.
                    for participant in order:
                        if participant.key not in expired:
                            continue
                        statuses[participant.key] = STATUS_TIMEOUT
                        completion_order.append(participant.key)
                        decided_terminal.add(participant.key)
                        candidate = decide_join(
                            strategy, statuses, required_set=required_set, quorum_n=quorum_n
                        )
                        if candidate.kind != _DECISION_CONTINUE:
                            decision = candidate
                            break
                    continue

                if scope_deadline_at is not None and now >= scope_deadline_at:
                    if timeout_mode == TIMEOUT_MODE_PARTIAL:
                        # Complete with the successful subset aggregated
                        # (D3 §7); unfinished participants are drained as
                        # abandoned post-join evidence.
                        decision = JoinDecision(
                            kind=_DECISION_COMPLETE,
                            stage_status="success",
                            metadata={"timeout_partial": True},
                        )
                    else:  # freeze
                        decision = JoinDecision(
                            kind=_DECISION_FAIL,
                            stage_status="error",
                            cause="timeout_freeze",
                            metadata={"scope_deadline_s": scope_deadline_s},
                        )
                    break
                # Spurious wakeup with nothing to do; poll again.
        finally:
            pool.shutdown(wait=False)

        drained = self._drain_stragglers(
            order, statuses, outcomes, completion_order, futures, dispatch_at
        )

        return self._build_result(
            strategy=strategy,
            quorum_n=quorum_n,
            order=order,
            statuses=statuses,
            outcomes=outcomes,
            completion_order=completion_order,
            decided_terminal=decided_terminal,
            decision=decision,
            drained=drained,
            timeout_mode=timeout_mode,
            scope_deadline_s=scope_deadline_s,
            participant_deadline_s=participant_deadline_s,
            deterministic=deterministic,
        )

    # -- deadline helpers ----------------------------------------------------

    def _effective_deadline(
        self,
        participant: Participant,
        *,
        participant_deadline_s: float | None,
        dispatch_at: Mapping[str, float],
    ) -> tuple[str, float] | None:
        deadline_s = participant.deadline_s
        if deadline_s is None:
            deadline_s = participant_deadline_s
        if deadline_s is None:
            return None
        return participant.key, dispatch_at[participant.key] + deadline_s

    def _nearest_wait_timeout(
        self,
        order: Sequence[Participant],
        statuses: Mapping[str, str],
        dispatch_at: Mapping[str, float],
        *,
        timeout_mode: str | None,
        participant_deadline_s: float | None,
        scope_deadline_at: float | None,
        now: float,
    ) -> float:
        candidates: list[float] = []
        if timeout_mode == TIMEOUT_MODE_CONTINUE:
            for participant in order:
                if statuses[participant.key] != STATUS_RUNNING:
                    continue
                deadline = self._effective_deadline(
                    participant,
                    participant_deadline_s=participant_deadline_s,
                    dispatch_at=dispatch_at,
                )
                if deadline is not None:
                    candidates.append(max(deadline[1] - now, 0.0))
        if scope_deadline_at is not None:
            candidates.append(max(scope_deadline_at - now, 0.0))
        if not candidates:
            return self._poll_interval_s
        return max(min(candidates), 0.001)

    def _expired_participants(
        self,
        order: Sequence[Participant],
        statuses: Mapping[str, str],
        dispatch_at: Mapping[str, float],
        *,
        timeout_mode: str | None,
        participant_deadline_s: float | None,
        now: float,
    ) -> list[str]:
        if timeout_mode != TIMEOUT_MODE_CONTINUE:
            return []
        expired: list[str] = []
        for participant in order:
            if statuses[participant.key] != STATUS_RUNNING:
                continue
            deadline = self._effective_deadline(
                participant,
                participant_deadline_s=participant_deadline_s,
                dispatch_at=dispatch_at,
            )
            if deadline is not None and now >= deadline[1]:
                expired.append(participant.key)
        return expired

    # -- outcome / drain helpers ---------------------------------------------

    def _resolve_outcome(self, future: Future) -> ParticipantOutcome:
        try:
            outcome = future.result()
        except BaseException as exc:  # noqa: BLE001 - a raising work callable is a participant failure
            return ParticipantOutcome(
                status=STATUS_FAILED,
                errors=(
                    canonical_error(
                        code=CODE_PARTICIPANT_EXCEPTION,
                        message=f"participant work raised {type(exc).__name__}: {exc}",
                        origin="parallel_coordinator",
                        metadata={"exception_type": type(exc).__name__},
                    ),
                ),
            )
        if not isinstance(outcome, ParticipantOutcome):
            return ParticipantOutcome(
                status=STATUS_FAILED,
                errors=(
                    canonical_error(
                        code=CODE_PARTICIPANT_EXCEPTION,
                        message=(
                            "participant work returned "
                            f"{type(outcome).__name__} instead of ParticipantOutcome"
                        ),
                        origin="parallel_coordinator",
                        metadata={"returned_type": type(outcome).__name__},
                    ),
                ),
            )
        return outcome

    def _drain_stragglers(
        self,
        order: Sequence[Participant],
        statuses: dict[str, str],
        outcomes: dict[str, ParticipantOutcome],
        completion_order: list[str],
        futures: Mapping[str, Future],
        dispatch_at: Mapping[str, float],
    ) -> dict[str, dict[str, Any]]:
        """Bounded drain of post-join stragglers (D3 §4): record, never aggregate."""
        drained: dict[str, dict[str, Any]] = {}
        for participant in order:
            future = futures[participant.key]
            was_timeout = statuses[participant.key] == STATUS_TIMEOUT
            if statuses[participant.key] != STATUS_RUNNING and not was_timeout:
                # Decided terminal at the join barrier; already aggregated or
                # attributed, so no post-join evidence is required.
                continue
            # A straggler whose future completed between the join decision and
            # this drain pass is deliberately *not* skipped: falling through
            # to the bounded wait resolves it immediately and records its
            # post-join outcome, keeping late results attributable (D3 §7)
            # while statuses stay undecided so it is never aggregated.
            deadline = self._effective_deadline(
                participant, participant_deadline_s=None, dispatch_at=dispatch_at
            )
            now = time.monotonic()
            grace = self._drain_grace_s
            if deadline is not None:
                grace = max(min(deadline[1] - now, self._drain_grace_s), 0.0)
            done, _ = wait([future], timeout=grace)
            if done:
                outcome = self._resolve_outcome(future)
                outcomes[participant.key] = outcome
                completion_order.append(participant.key)
                drained[participant.key] = {
                    "post_join": True,
                    "abandoned_outcome": outcome.status,
                    "drain_expired": False,
                }
            else:
                drained[participant.key] = {
                    "post_join": True,
                    "abandoned_outcome": None,
                    "drain_expired": True,
                }
        return drained

    # -- result construction --------------------------------------------------

    def _empty_result(
        self, strategy: str, quorum_n: int | None, deterministic: bool
    ) -> JoinResult:
        return JoinResult(
            status="success",
            strategy=strategy,
            quorum_n=quorum_n,
            merged_outputs={},
            records=(),
            winner=None,
            errors=(),
            join_evidence={
                "join_strategy": strategy,
                "quorum_n": quorum_n,
                "participant_count": 0,
                "decision": {"kind": _DECISION_COMPLETE, "stage_status": "success"},
                "timeout_mode": None,
                "deterministic_asserted": bool(deterministic),
            },
            decision_kind=_DECISION_COMPLETE,
        )

    def _aggregated_keys(
        self,
        strategy: str,
        order: Sequence[Participant],
        statuses: Mapping[str, str],
        decided_terminal: frozenset[str],
        winner: str | None,
    ) -> list[str]:
        """Which participants' outputs aggregate, in authored order (D3 §8)."""
        if strategy in (STRATEGY_FIRST, STRATEGY_ANY):
            return [winner] if winner is not None else []
        aggregated: list[str] = []
        for participant in order:
            key = participant.key
            if statuses[key] != STATUS_SUCCEEDED:
                continue
            if strategy == STRATEGY_NAMED or strategy == STRATEGY_QUORUM:
                # named/quorum aggregate successes decided before the join
                # decision; post-join stragglers are never aggregated.
                if key in decided_terminal:
                    aggregated.append(key)
            else:  # all — everyone terminal before the decision aggregates
                aggregated.append(key)
        return aggregated

    def _build_result(
        self,
        *,
        strategy: str,
        quorum_n: int | None,
        order: Sequence[Participant],
        statuses: Mapping[str, str],
        outcomes: Mapping[str, ParticipantOutcome],
        completion_order: Sequence[str],
        decided_terminal: frozenset[str],
        decision: JoinDecision,
        drained: Mapping[str, Mapping[str, Any]],
        timeout_mode: str | None,
        scope_deadline_s: float | None,
        participant_deadline_s: float | None,
        deterministic: bool,
    ) -> JoinResult:
        winner = decision.winner
        partial = bool(decision.metadata.get("timeout_partial"))

        records: list[ParticipantRecord] = []
        for participant in order:
            key = participant.key
            status = statuses[key]
            record = ParticipantRecord(
                key=key,
                authored_order=participant.authored_order,
                status=status,
                completion_order=(
                    completion_order.index(key) + 1 if key in completion_order else None
                ),
                outcome=outcomes.get(key),
            )
            drain_info = drained.get(key)
            if drain_info is not None:
                record.post_join = True
                record.drain_expired = bool(drain_info.get("drain_expired"))
                if record.outcome is None and drain_info.get("abandoned_outcome") is not None:
                    # A timeout-marked participant whose work finished during
                    # the drain: its native outcome is post-join evidence.
                    record.outcome = outcomes.get(key)
            if status == STATUS_ABANDONED:
                record.post_join = True
            records.append(record)

        # Mark decision-time stragglers abandoned (excluded from aggregation).
        for record in records:
            if record.status == STATUS_RUNNING:
                record.status = STATUS_ABANDONED
                record.post_join = True

        aggregated_keys = self._aggregated_keys(
            strategy, order, statuses, decided_terminal, winner
        )
        merged_outputs: dict[str, Any] = {}
        merged_participants: list[str] = []
        for key in aggregated_keys:
            outcome = outcomes.get(key)
            if outcome is not None:
                merged_outputs.update(dict(outcome.outputs))
                merged_participants.append(key)
        # Failure attribution (D3 §5): every participant failure that was
        # decided before the join decision is aggregated — none hidden under
        # any strategy. Post-join stragglers stay in evidence only.
        aggregated_errors: list[Mapping[str, Any]] = []
        for participant in order:
            key = participant.key
            if key not in decided_terminal or statuses[key] not in FAILURE_STATUSES:
                continue
            outcome = outcomes.get(key)
            if outcome is not None and outcome.errors:
                aggregated_errors.extend(outcome.errors)
            elif statuses[key] == STATUS_TIMEOUT:
                aggregated_errors.append(
                    canonical_error(
                        code=CODE_PARTICIPANT_TIMEOUT,
                        message=(
                            f"participant {key!r} exceeded its "
                            "deadline under timeout mode 'continue'"
                        ),
                        origin="parallel_coordinator",
                        metadata={
                            "participant_key": key,
                            "timeout_mode": timeout_mode,
                            "deadline_s": (
                                participant.deadline_s
                                if participant.deadline_s is not None
                                else participant_deadline_s
                            ),
                        },
                    )
                )

        status = decision.stage_status
        errors: list[Mapping[str, Any]] = list(aggregated_errors)
        if decision.kind == _DECISION_FAIL:
            if decision.cause == "timeout_freeze":
                errors.insert(
                    0,
                    canonical_error(
                        code=CODE_TIMEOUT_FREEZE,
                        message=(
                            "parallel join exceeded its scope deadline under "
                            "timeout mode 'freeze'; the stage fails loudly and "
                            "unfinished participants are recorded as abandoned "
                            "post-join evidence"
                        ),
                        origin="parallel_coordinator",
                        metadata={"scope_deadline_s": scope_deadline_s},
                    ),
                )
            elif decision.cause == "quorum_unattainable":
                errors.insert(
                    0,
                    canonical_error(
                        code=CODE_QUORUM_UNATTAINABLE,
                        message=(
                            f"quorum n={quorum_n} can no longer be attained: "
                            f"remaining possible successes do not reach n"
                        ),
                        origin="parallel_coordinator",
                        metadata=dict(decision.metadata),
                    ),
                )
            elif decision.cause == "all_participants_failed":
                errors.insert(
                    0,
                    canonical_error(
                        code=CODE_ALL_PARTICIPANTS_FAILED,
                        message=(
                            "every participant failed; the 'any' join fails "
                            "with the aggregated participant failures and no "
                            "fallback execution"
                        ),
                        origin="parallel_coordinator",
                        metadata=dict(decision.metadata),
                    ),
                )
            elif decision.cause == "required_participant_failed":
                errors.insert(
                    0,
                    canonical_error(
                        code=CODE_REQUIRED_PARTICIPANT_FAILED,
                        message=(
                            f"required participant {decision.metadata.get('required_participant')!r} "
                            f"terminated with status "
                            f"{decision.metadata.get('required_status')!r}"
                        ),
                        origin="parallel_coordinator",
                        metadata=dict(decision.metadata),
                    ),
                )
        if partial:
            errors.append(
                canonical_error(
                    code=CODE_TIMEOUT_PARTIAL,
                    message=(
                        "parallel join completed with the successful subset "
                        "after its scope deadline under timeout mode 'partial'"
                    ),
                    origin="parallel_coordinator",
                    metadata={"scope_deadline_s": scope_deadline_s},
                    severity="warning",
                )
            )

        if deterministic:
            # The merge loop above aggregates in authored source order; this
            # assertion guards that invariant against future refactorings
            # (e.g. completion-order merges). NB: merged_outputs is keyed by
            # output key, which does not identify participants when targets
            # collide — hence merged_participants, not merged_outputs.
            merge_keys = merged_participants
            authored_success_keys = aggregated_keys
            if merge_keys != authored_success_keys:
                raise StrategyError(
                    CODE_DETERMINISM_VIOLATION,
                    "deterministic join assertion failed: merged output order "
                    "deviates from authored source order",
                    {"merge_order": merge_keys, "authored_order": authored_success_keys},
                )

        join_evidence = self._build_evidence(
            strategy=strategy,
            quorum_n=quorum_n,
            records=records,
            completion_order=completion_order,
            decision=decision,
            timeout_mode=timeout_mode,
            scope_deadline_s=scope_deadline_s,
            participant_deadline_s=participant_deadline_s,
            deterministic=deterministic,
            partial=partial,
            drained=drained,
        )

        return JoinResult(
            status=status,
            strategy=strategy,
            quorum_n=quorum_n,
            merged_outputs=merged_outputs,
            records=tuple(records),
            winner=winner,
            errors=tuple(errors),
            join_evidence=join_evidence,
            decision_kind=decision.kind,
            timeout_partial=partial,
        )

    def _build_evidence(
        self,
        *,
        strategy: str,
        quorum_n: int | None,
        records: Sequence[ParticipantRecord],
        completion_order: Sequence[str],
        decision: JoinDecision,
        timeout_mode: str | None,
        scope_deadline_s: float | None,
        participant_deadline_s: float | None,
        deterministic: bool,
        partial: bool,
        drained: Mapping[str, Mapping[str, Any]],
    ) -> dict[str, Any]:
        """Deterministic join-evidence record (D2 §8): replay reconstructs
        join semantics from this structure; completion order is recorded as
        observed but is never decision-bearing."""
        return {
            "join_strategy": strategy,
            "quorum_n": quorum_n,
            "timeout_mode": timeout_mode,
            "scope_deadline_s": scope_deadline_s,
            "participant_deadline_s": participant_deadline_s,
            "decision": {
                "kind": decision.kind,
                "stage_status": decision.stage_status,
                "cause": decision.cause,
                "winner": decision.winner,
                "metadata": dict(decision.metadata),
            },
            "participants": [
                {
                    "key": record.key,
                    "authored_order": record.authored_order,
                    "terminal_status": record.status,
                    "completion_order": record.completion_order,
                    "post_join": record.post_join,
                    "drain_expired": record.drain_expired,
                    "attribution_codes": sorted(
                        {str(error.get("code") or "") for error in (record.outcome.errors if record.outcome else ())}
                    ),
                }
                for record in records
            ],
            "completion_order_observed": list(completion_order),
            "merge_order": [
                record.key for record in records if record.key in self._merge_members(records)
            ],
            "cancelled_keys": [
                record.key for record in records if record.status == STATUS_ABANDONED
            ],
            "timeout_partial": partial,
            "deterministic_asserted": bool(deterministic),
            "drain": {key: dict(info) for key, info in drained.items()},
        }

    @staticmethod
    def _merge_members(records: Sequence[ParticipantRecord]) -> set[str]:
        return {
            record.key
            for record in records
            if record.status == STATUS_SUCCEEDED and not record.post_join
        }


# ---------------------------------------------------------------------------
# Event merge helper (D2 §6: authored-order logical-time renumbering)
# ---------------------------------------------------------------------------


def merge_participant_events(
    records: Sequence[ParticipantRecord],
    *,
    base_logical_time: int,
    aggregated_keys: Sequence[str],
) -> tuple[list[dict[str, Any]], int]:
    """Merge participant events deterministically in authored source order.

    Each aggregated participant's buffered events are renumbered into the
    global logical-time sequence (participant by participant in authored
    order, within-participant order preserved). Original local times are
    preserved in event metadata (``participant_logical_time``,
    ``participant_key``) so no provenance is destroyed (D2 §6).

    Event identities are renumbered consistently: where the event metadata
    carries a stage id, ``event_id`` is rebuilt from (stage, renumbered
    logical time, kind) so participants never emit colliding identities into
    the shared trace (participant-local numbering survives in
    ``participant_logical_time``).

    Returns ``(events, next_logical_time)``.
    """
    events: list[dict[str, Any]] = []
    logical_time = base_logical_time
    for record in records:
        if record.key not in set(aggregated_keys):
            continue
        outcome = record.outcome
        if outcome is None:
            continue
        for event in outcome.events:
            if not isinstance(event, Mapping):
                continue
            merged = dict(event)
            metadata = dict(merged.get("metadata") or {})
            metadata["participant_key"] = record.key
            metadata["participant_logical_time"] = merged.get("logical_time")
            merged["logical_time"] = logical_time
            stage_id = str(metadata.get("stage_id") or "")
            if stage_id:
                merged["event_id"] = (
                    f"{stage_id}:{logical_time:08d}:{merged.get('event_kind') or ''}"
                )
            merged["metadata"] = metadata
            logical_time += 1
            events.append(merged)
    return events, logical_time
