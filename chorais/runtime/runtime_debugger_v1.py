from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Literal, Mapping, Sequence

from .replay_contract import canonical_hash
from .runtime_classes import RuntimeTraceEvent, to_canonical_dict

BreakpointKind = Literal[
    "scena",
    "ir",
    "effective_ir",
    "evaluator",
    "runtime",
    "distributed",
    "conditional",
    "metadata",
    "error",
]

StepCommand = Literal[
    "step_in",
    "step_out",
    "step_over",
    "step_to_next_evaluator_call",
    "step_to_next_runtime_transition",
    "step_to_next_distributed_event",
    "step_to_error",
]

MismatchDomain = Literal[
    "ordering",
    "metadata",
    "error_chain",
    "distributed",
    "replay_cursor",
]

DebuggerCommand = Literal[
    "debug.start",
    "debug.stop",
    "debug.stepIn",
    "debug.stepOut",
    "debug.stepOver",
    "debug.stepToEvaluatorCall",
    "debug.stepToRuntimeTransition",
    "debug.stepToDistributedEvent",
    "debug.stepToError",
    "debug.addBreakpoint",
    "debug.removeBreakpoint",
    "debug.toggleBreakpoint",
    "debug.captureSnapshot",
    "debug.compareReplay",
    "debug.diffEnvelope",
]


def _canonical(payload: object) -> object:
    if isinstance(payload, Mapping):
        return to_canonical_dict({"value": dict(payload)})["value"]
    return to_canonical_dict({"value": payload})["value"]


def _get_path(payload: Mapping[str, Any], path: str) -> object | None:
    cursor: object = payload
    for component in path.split("."):
        if not isinstance(cursor, Mapping) or component not in cursor:
            return None
        cursor = cursor[component]
    return cursor


def _event_kind(event: RuntimeTraceEvent) -> str:
    return str(event.get("event_kind", ""))


def _event_metadata(event: RuntimeTraceEvent) -> Mapping[str, Any]:
    metadata = event.get("metadata", {})
    if isinstance(metadata, Mapping):
        return metadata
    return {}


def _event_layer(event: RuntimeTraceEvent) -> str:
    metadata = _event_metadata(event)
    explicit_layer = str(metadata.get("layer", "")).strip().lower()
    if explicit_layer:
        return explicit_layer

    kind = _event_kind(event)
    if kind.startswith("runtime") or kind.startswith("stage") or kind.startswith("routing") or kind.startswith("transition"):
        return "runtime"
    if kind.startswith("tool_invocation") or kind in {"tool_result", "memory_read", "memory_write", "memory_search", "memory_delete"}:
        return "evaluator"
    if kind in {"error_raised", "error_handled"}:
        return "runtime"
    return "unknown"


def _event_depth(event: RuntimeTraceEvent) -> int:
    metadata = _event_metadata(event)
    depth_value = metadata.get("stack_depth", metadata.get("recursion_depth", 0))
    try:
        return int(depth_value)
    except (TypeError, ValueError):
        return 0


def _is_distributed_event(event: RuntimeTraceEvent) -> bool:
    metadata = _event_metadata(event)
    distributed_keys = {
        "partition_key",
        "lease_key",
        "commit_key",
        "reconcile_key",
        "replay_collector",
        "partition_id",
        "lease_id",
        "commit_id",
        "reconcile_id",
        "lineage_key",
    }
    if any(key in metadata for key in distributed_keys):
        return True
    kind = str(metadata.get("kind", ""))
    return kind in {
        "partition",
        "lease",
        "commit",
        "reconcile",
        "replay_collector",
        "distributed_error_reconcile",
    }


@dataclass(frozen=True, slots=True)
class Breakpoint:
    breakpoint_id: str
    kind: BreakpointKind
    enabled: bool = True
    stage_id: str | None = None
    event_kind: str | None = None
    metadata_path: str | None = None
    expected_value: object | None = None
    condition: Mapping[str, object] = field(default_factory=dict)
    error_family: str | None = None
    error_code: str | None = None

    def __post_init__(self) -> None:
        if not self.breakpoint_id.strip():
            raise ValueError("breakpoint_id must be non-empty")


@dataclass(frozen=True, slots=True)
class BreakpointHit:
    breakpoint_id: str
    event_index: int
    event_id: str
    kind: BreakpointKind


class BreakpointEngine:
    _PRIORITY: dict[BreakpointKind, int] = {
        "error": 0,
        "scena": 1,
        "ir": 1,
        "effective_ir": 1,
        "evaluator": 1,
        "runtime": 1,
        "distributed": 1,
        "metadata": 2,
        "conditional": 3,
    }

    def __init__(self) -> None:
        self._breakpoints: dict[str, Breakpoint] = {}

    def add(self, breakpoint: Breakpoint) -> None:
        self._breakpoints[breakpoint.breakpoint_id] = breakpoint

    def remove(self, breakpoint_id: str) -> None:
        self._breakpoints.pop(breakpoint_id, None)

    def toggle(self, breakpoint_id: str) -> Breakpoint | None:
        existing = self._breakpoints.get(breakpoint_id)
        if existing is None:
            return None
        updated = Breakpoint(
            breakpoint_id=existing.breakpoint_id,
            kind=existing.kind,
            enabled=not existing.enabled,
            stage_id=existing.stage_id,
            event_kind=existing.event_kind,
            metadata_path=existing.metadata_path,
            expected_value=existing.expected_value,
            condition=dict(existing.condition),
            error_family=existing.error_family,
            error_code=existing.error_code,
        )
        self._breakpoints[breakpoint_id] = updated
        return updated

    def list(self) -> tuple[Breakpoint, ...]:
        return tuple(self._breakpoints[key] for key in sorted(self._breakpoints))

    def matching_hits(self, event: RuntimeTraceEvent, event_index: int) -> tuple[BreakpointHit, ...]:
        hits: list[tuple[int, BreakpointHit]] = []
        for breakpoint in self._breakpoints.values():
            if not breakpoint.enabled:
                continue
            if self._matches(breakpoint, event):
                hit = BreakpointHit(
                    breakpoint_id=breakpoint.breakpoint_id,
                    event_index=event_index,
                    event_id=str(event.get("event_id", "")),
                    kind=breakpoint.kind,
                )
                hits.append((self._PRIORITY[breakpoint.kind], hit))

        hits.sort(key=lambda item: (item[0], item[1].breakpoint_id))
        return tuple(item[1] for item in hits)

    def _matches(self, breakpoint: Breakpoint, event: RuntimeTraceEvent) -> bool:
        metadata = _event_metadata(event)
        kind = _event_kind(event)

        if breakpoint.event_kind and breakpoint.event_kind != kind:
            return False
        if breakpoint.stage_id and str(metadata.get("stage_id", "")) != breakpoint.stage_id:
            return False

        layer = _event_layer(event)

        if breakpoint.kind in {"scena", "ir", "effective_ir", "evaluator", "runtime"}:
            return layer == breakpoint.kind

        if breakpoint.kind == "distributed":
            return _is_distributed_event(event)

        if breakpoint.kind == "metadata":
            if not breakpoint.metadata_path:
                return False
            return _get_path(metadata, breakpoint.metadata_path) == breakpoint.expected_value

        if breakpoint.kind == "conditional":
            for path, expected in sorted(breakpoint.condition.items()):
                if _get_path(metadata, path) != expected:
                    return False
            return True

        if breakpoint.kind == "error":
            if kind not in {"error_raised", "error_handled"}:
                return False
            family = str(metadata.get("error_family", ""))
            code = str(metadata.get("error_code", ""))
            if breakpoint.error_family and not family.startswith(breakpoint.error_family):
                return False
            if breakpoint.error_code and code != breakpoint.error_code:
                return False
            return True

        return False


class SteppingEngine:
    _RUNTIME_TRANSITION_EVENTS = {
        "transition_decision",
        "routing_selected",
        "routing_terminated",
        "routing_observability",
    }

    def next_index(
        self,
        *,
        command: StepCommand,
        current_index: int,
        timeline: Sequence[RuntimeTraceEvent],
        replay_cursor: int = 0,
        blocked_mismatch_indices: set[int] | None = None,
        allow_cross_mismatch: bool = False,
    ) -> int:
        if not timeline:
            return 0

        start = max(0, current_index)
        upper_bound = len(timeline) - 1

        if blocked_mismatch_indices and not allow_cross_mismatch:
            future = sorted(index for index in blocked_mismatch_indices if index > start)
            if future:
                upper_bound = min(upper_bound, future[0])

        if upper_bound <= start:
            return start

        cursor = self._next_by_command(command=command, current_index=start, timeline=timeline, upper_bound=upper_bound)
        return max(replay_cursor, cursor)

    def _next_by_command(
        self,
        *,
        command: StepCommand,
        current_index: int,
        timeline: Sequence[RuntimeTraceEvent],
        upper_bound: int,
    ) -> int:
        if command == "step_in":
            return min(current_index + 1, upper_bound)

        if command == "step_over":
            base_depth = _event_depth(timeline[current_index])
            for idx in range(current_index + 1, upper_bound + 1):
                if _event_depth(timeline[idx]) <= base_depth:
                    return idx
            return upper_bound

        if command == "step_out":
            base_depth = _event_depth(timeline[current_index])
            for idx in range(current_index + 1, upper_bound + 1):
                if _event_depth(timeline[idx]) < base_depth:
                    return idx
            return upper_bound

        if command == "step_to_next_evaluator_call":
            for idx in range(current_index + 1, upper_bound + 1):
                event = timeline[idx]
                if _event_layer(event) == "evaluator" or _event_kind(event) in {"tool_invocation_start", "tool_invocation_provider_call"}:
                    return idx
            return upper_bound

        if command == "step_to_next_runtime_transition":
            for idx in range(current_index + 1, upper_bound + 1):
                if _event_kind(timeline[idx]) in self._RUNTIME_TRANSITION_EVENTS:
                    return idx
            return upper_bound

        if command == "step_to_next_distributed_event":
            for idx in range(current_index + 1, upper_bound + 1):
                if _is_distributed_event(timeline[idx]):
                    return idx
            return upper_bound

        if command == "step_to_error":
            for idx in range(current_index + 1, upper_bound + 1):
                if _event_kind(timeline[idx]) in {"error_raised", "error_handled"}:
                    return idx
            return upper_bound

        return min(current_index + 1, upper_bound)


@dataclass(frozen=True, slots=True)
class SnapshotRecord:
    snapshot_id: str
    domain: Literal["evaluator", "runtime", "distributed", "replay"]
    event_index: int
    checkpoint_kind: str
    payload: Mapping[str, Any]
    digest: str


class StateCaptureEngine:
    _RUNTIME_CHECKPOINTS = {
        "runtime_loop_start": "phase_entry",
        "runtime_loop_terminated": "phase_exit",
        "stage_execution_start": "phase_entry",
        "stage_execution_end": "phase_exit",
        "transition_decision": "transition_commit",
        "routing_selected": "transition_commit",
        "error_raised": "error_emission",
        "error_handled": "recovery_decision",
    }

    _EVALUATOR_CHECKPOINTS = {
        "tool_invocation_start": "evaluator_call",
        "tool_invocation_end": "evaluator_return",
    }

    def capture(
        self,
        *,
        event: RuntimeTraceEvent,
        event_index: int,
        scena_evaluator_envelope: Mapping[str, Any],
        evaluator_runtime_envelope: Mapping[str, Any],
    ) -> tuple[SnapshotRecord, ...]:
        records: list[SnapshotRecord] = []
        kind = _event_kind(event)
        metadata = _event_metadata(event)

        if kind in self._RUNTIME_CHECKPOINTS:
            runtime_payload = {
                "event": dict(event),
                "phase": self._RUNTIME_CHECKPOINTS[kind],
                "execution_intent": dict(evaluator_runtime_envelope.get("execution_intent", {})),
            }
            records.append(self._snapshot("runtime", event_index, self._RUNTIME_CHECKPOINTS[kind], runtime_payload))

        if kind in self._EVALUATOR_CHECKPOINTS:
            evaluator_payload = {
                "event": dict(event),
                "checkpoint": self._EVALUATOR_CHECKPOINTS[kind],
                "scena_evaluator_metadata": dict(scena_evaluator_envelope.get("metadata", {})),
            }
            records.append(self._snapshot("evaluator", event_index, self._EVALUATOR_CHECKPOINTS[kind], evaluator_payload))

        if _is_distributed_event(event):
            distributed_payload = {
                "event": dict(event),
                "distributed": {
                    key: metadata.get(key)
                    for key in sorted(
                        [
                            "partition_key",
                            "lease_key",
                            "commit_key",
                            "reconcile_key",
                            "replay_collector",
                            "partition_id",
                            "lease_id",
                            "commit_id",
                            "reconcile_id",
                            "lineage_key",
                        ]
                    )
                    if key in metadata
                },
            }
            records.append(self._snapshot("distributed", event_index, "distributed_checkpoint", distributed_payload))

        replay_payload = {
            "event": dict(event),
            "replay": dict(evaluator_runtime_envelope.get("metadata", {}).get("replay", {})),
        }
        records.append(self._snapshot("replay", event_index, "replay_alignment", replay_payload))

        return tuple(records)

    def _snapshot(
        self,
        domain: Literal["evaluator", "runtime", "distributed", "replay"],
        event_index: int,
        checkpoint_kind: str,
        payload: Mapping[str, Any],
    ) -> SnapshotRecord:
        normalized_payload = _canonical(payload)
        digest = canonical_hash(normalized_payload)
        snapshot_id = f"{domain}:{event_index}:{checkpoint_kind}"
        return SnapshotRecord(
            snapshot_id=snapshot_id,
            domain=domain,
            event_index=event_index,
            checkpoint_kind=checkpoint_kind,
            payload=normalized_payload if isinstance(normalized_payload, Mapping) else {"value": normalized_payload},
            digest=digest,
        )


@dataclass(frozen=True, slots=True)
class EnvelopeDiffEntry:
    path: str
    left: object | None
    right: object | None


@dataclass(frozen=True, slots=True)
class ReplayAlignmentReport:
    aligned_cursor: int
    mismatch_domains: tuple[MismatchDomain, ...]
    digest_equal: bool
    digest_surfaces: Mapping[str, str]


class ReplayAlignmentEngine:
    def digest_surfaces(self, evaluator_runtime_envelope: Mapping[str, Any]) -> Mapping[str, str]:
        replay = dict(dict(evaluator_runtime_envelope.get("metadata", {})).get("replay", {}))
        determinism_profile = dict(dict(evaluator_runtime_envelope.get("metadata", {})).get("determinism_profile", {}))
        return {
            "semantic_digest": str(replay.get("semantic_digest", determinism_profile.get("semantic_digest", ""))),
            "ordering_digest": str(replay.get("ordering_digest", "")),
            "metadata_digest": str(determinism_profile.get("metadata_digest", "")),
            "transition_vector_digest": str(replay.get("transition_vector_digest", "")),
        }

    def align(
        self,
        *,
        timeline: Sequence[RuntimeTraceEvent],
        replay_event_chain: Sequence[Mapping[str, Any]],
        evaluator_runtime_envelope: Mapping[str, Any],
        prior_equivalence_report: Mapping[str, Any] | None = None,
    ) -> ReplayAlignmentReport:
        aligned_cursor = min(len(timeline), len(replay_event_chain)) - 1
        aligned_cursor = max(0, aligned_cursor)

        mismatch_domains: list[MismatchDomain] = []

        if len(timeline) != len(replay_event_chain):
            mismatch_domains.append("ordering")

        if prior_equivalence_report is not None and not bool(prior_equivalence_report.get("equivalent", True)):
            mismatch_domains.append("replay_cursor")

        digest_surfaces = self.digest_surfaces(evaluator_runtime_envelope)
        digest_equal = all(bool(value) for value in digest_surfaces.values())
        if not digest_equal:
            mismatch_domains.append("metadata")

        for idx in range(min(len(timeline), len(replay_event_chain))):
            left_kind = _event_kind(timeline[idx])
            right_kind = str(replay_event_chain[idx].get("event_kind", ""))
            if left_kind != right_kind:
                mismatch_domains.append("ordering")
                break

        return ReplayAlignmentReport(
            aligned_cursor=aligned_cursor,
            mismatch_domains=tuple(sorted(set(mismatch_domains))),
            digest_equal=digest_equal,
            digest_surfaces=digest_surfaces,
        )

    def diff_envelopes(self, left: Mapping[str, Any], right: Mapping[str, Any]) -> tuple[EnvelopeDiffEntry, ...]:
        left_payload = _canonical(left)
        right_payload = _canonical(right)
        if not isinstance(left_payload, Mapping) or not isinstance(right_payload, Mapping):
            return (EnvelopeDiffEntry(path="$", left=left_payload, right=right_payload),)

        diffs: list[EnvelopeDiffEntry] = []
        self._walk_diff(path="$", left=left_payload, right=right_payload, out=diffs)
        diffs.sort(key=lambda entry: entry.path)
        return tuple(diffs)

    def _walk_diff(self, *, path: str, left: object, right: object, out: list[EnvelopeDiffEntry]) -> None:
        if isinstance(left, Mapping) and isinstance(right, Mapping):
            keys = sorted(set(left.keys()) | set(right.keys()))
            for key in keys:
                self._walk_diff(
                    path=f"{path}.{key}",
                    left=left.get(key),
                    right=right.get(key),
                    out=out,
                )
            return

        if isinstance(left, list) and isinstance(right, list):
            max_len = max(len(left), len(right))
            for idx in range(max_len):
                self._walk_diff(
                    path=f"{path}[{idx}]",
                    left=left[idx] if idx < len(left) else None,
                    right=right[idx] if idx < len(right) else None,
                    out=out,
                )
            return

        if left != right:
            out.append(EnvelopeDiffEntry(path=path, left=left, right=right))


@dataclass(frozen=True, slots=True)
class DistributedLaneEvent:
    lane: str
    event_index: int
    event_id: str
    logical_time: int
    metadata: Mapping[str, Any]


class DistributedDebuggingEngine:
    _LANES = ("partition", "lease", "commit", "reconcile", "replay_collector", "distributed_error_reconcile")

    def build_lineage_lanes(self, timeline: Sequence[RuntimeTraceEvent]) -> Mapping[str, tuple[DistributedLaneEvent, ...]]:
        lanes: dict[str, list[DistributedLaneEvent]] = {lane: [] for lane in self._LANES}

        for idx, event in enumerate(timeline):
            metadata = _event_metadata(event)
            lane = str(metadata.get("kind", ""))
            if lane not in lanes:
                continue
            lanes[lane].append(
                DistributedLaneEvent(
                    lane=lane,
                    event_index=idx,
                    event_id=str(event.get("event_id", "")),
                    logical_time=int(event.get("logical_time", 0)),
                    metadata=_canonical(metadata) if isinstance(_canonical(metadata), Mapping) else {},
                )
            )

        ordered: dict[str, tuple[DistributedLaneEvent, ...]] = {}
        for lane, events in lanes.items():
            events.sort(key=lambda item: (item.logical_time, item.event_id, item.event_index))
            ordered[lane] = tuple(events)
        return ordered

    def distributed_replay_alignment(
        self,
        timeline: Sequence[RuntimeTraceEvent],
        replay_event_chain: Sequence[Mapping[str, Any]],
    ) -> bool:
        timeline_lanes = self.build_lineage_lanes(timeline)
        replay_timeline = [
            {
                "event_id": str(item.get("event_id", "")),
                "event_kind": str(item.get("event_kind", "")),
                "logical_time": int(item.get("logical_time", 0)),
                "metadata": dict(item.get("metadata", {})),
            }
            for item in replay_event_chain
        ]
        replay_lanes = self.build_lineage_lanes(replay_timeline)  # type: ignore[arg-type]

        for lane in self._LANES:
            left = timeline_lanes[lane]
            right = replay_lanes[lane]
            if len(left) != len(right):
                return False
            for idx in range(len(left)):
                if left[idx].event_id != right[idx].event_id:
                    return False
        return True


@dataclass(frozen=True, slots=True)
class EnvelopeInspectionReport:
    envelope_type: Literal["scena_evaluator", "evaluator_runtime", "error"]
    required_fields_present: bool
    missing_fields: tuple[str, ...]
    sections: Mapping[str, Any]


class EnvelopeInspectionEngine:
    def inspect_scena_evaluator(self, envelope: Mapping[str, Any]) -> EnvelopeInspectionReport:
        metadata = dict(envelope.get("metadata", {}))
        required = (
            "schema_version",
            "profile_id",
            "routing_markers",
            "determinism_markers",
            "persona",
            "capability",
            "distributed",
            "replay",
        )
        missing = tuple(field for field in required if field not in metadata)
        return EnvelopeInspectionReport(
            envelope_type="scena_evaluator",
            required_fields_present=len(missing) == 0,
            missing_fields=missing,
            sections=_canonical(metadata) if isinstance(_canonical(metadata), Mapping) else {},
        )

    def inspect_evaluator_runtime(self, envelope: Mapping[str, Any]) -> EnvelopeInspectionReport:
        metadata = dict(envelope.get("metadata", {}))
        required = (
            "determinism_profile",
            "persona",
            "capability",
            "distributed",
            "replay",
        )
        missing = tuple(field for field in required if field not in metadata)
        return EnvelopeInspectionReport(
            envelope_type="evaluator_runtime",
            required_fields_present=len(missing) == 0,
            missing_fields=missing,
            sections=_canonical(metadata) if isinstance(_canonical(metadata), Mapping) else {},
        )

    def inspect_error_envelope(self, envelope: Mapping[str, Any]) -> EnvelopeInspectionReport:
        required = (
            "code",
            "message",
            "origin_phase",
            "transition_id",
            "route_id",
            "determinism_profile_id",
            "metadata",
        )
        missing = tuple(field for field in required if field not in envelope)
        return EnvelopeInspectionReport(
            envelope_type="error",
            required_fields_present=len(missing) == 0,
            missing_fields=missing,
            sections=_canonical(dict(envelope)) if isinstance(_canonical(dict(envelope)), Mapping) else {},
        )


@dataclass(frozen=True, slots=True)
class TimelinePaneModel:
    cursor_index: int
    events: tuple[RuntimeTraceEvent, ...]


@dataclass(frozen=True, slots=True)
class EnvelopePaneModel:
    scena_evaluator: EnvelopeInspectionReport
    evaluator_runtime: EnvelopeInspectionReport


@dataclass(frozen=True, slots=True)
class ReplayPaneModel:
    alignment: ReplayAlignmentReport


@dataclass(frozen=True, slots=True)
class DistributedPaneModel:
    lanes: Mapping[str, tuple[DistributedLaneEvent, ...]]


@dataclass(frozen=True, slots=True)
class ErrorPaneModel:
    recent_error_hits: tuple[BreakpointHit, ...]


@dataclass(frozen=True, slots=True)
class SnapshotPaneModel:
    snapshots: tuple[SnapshotRecord, ...]


@dataclass(frozen=True, slots=True)
class DebuggerPaneBundle:
    timeline: TimelinePaneModel
    envelope: EnvelopePaneModel
    replay: ReplayPaneModel
    distributed: DistributedPaneModel
    error: ErrorPaneModel
    snapshot: SnapshotPaneModel


@dataclass(slots=True)
class RuntimeDebuggerSessionV1:
    timeline: tuple[RuntimeTraceEvent, ...]
    scena_evaluator_envelope: Mapping[str, Any]
    evaluator_runtime_envelope: Mapping[str, Any]
    replay_event_chain: tuple[Mapping[str, Any], ...] = ()
    replay_equivalence_report: Mapping[str, Any] | None = None
    active: bool = False
    cursor_index: int = 0
    replay_cursor: int = 0
    snapshots: list[SnapshotRecord] = field(default_factory=list)
    blocked_mismatch_indices: set[int] = field(default_factory=set)
    recent_error_hits: list[BreakpointHit] = field(default_factory=list)

    breakpoint_engine: BreakpointEngine = field(default_factory=BreakpointEngine)
    stepping_engine: SteppingEngine = field(default_factory=SteppingEngine)
    state_capture_engine: StateCaptureEngine = field(default_factory=StateCaptureEngine)
    replay_alignment_engine: ReplayAlignmentEngine = field(default_factory=ReplayAlignmentEngine)
    distributed_engine: DistributedDebuggingEngine = field(default_factory=DistributedDebuggingEngine)
    envelope_engine: EnvelopeInspectionEngine = field(default_factory=EnvelopeInspectionEngine)

    def __post_init__(self) -> None:
        self.timeline = tuple(self.timeline)
        self.replay_event_chain = tuple(self.replay_event_chain)

    def dispatch(self, command: DebuggerCommand, payload: Mapping[str, Any] | None = None) -> object:
        data = dict(payload or {})

        if command == "debug.start":
            self.active = True
            self.cursor_index = 0
            self.replay_cursor = 0
            self._refresh_blocked_mismatches()
            return self.cursor_index

        if command == "debug.stop":
            self.active = False
            return True

        if command == "debug.stepIn":
            return self._step("step_in", allow_cross_mismatch=bool(data.get("allow_cross_mismatch", False)))
        if command == "debug.stepOut":
            return self._step("step_out", allow_cross_mismatch=bool(data.get("allow_cross_mismatch", False)))
        if command == "debug.stepOver":
            return self._step("step_over", allow_cross_mismatch=bool(data.get("allow_cross_mismatch", False)))
        if command == "debug.stepToEvaluatorCall":
            return self._step("step_to_next_evaluator_call", allow_cross_mismatch=bool(data.get("allow_cross_mismatch", False)))
        if command == "debug.stepToRuntimeTransition":
            return self._step("step_to_next_runtime_transition", allow_cross_mismatch=bool(data.get("allow_cross_mismatch", False)))
        if command == "debug.stepToDistributedEvent":
            return self._step("step_to_next_distributed_event", allow_cross_mismatch=bool(data.get("allow_cross_mismatch", False)))
        if command == "debug.stepToError":
            return self._step("step_to_error", allow_cross_mismatch=bool(data.get("allow_cross_mismatch", False)))

        if command == "debug.addBreakpoint":
            breakpoint = Breakpoint(
                breakpoint_id=str(data["breakpoint_id"]),
                kind=str(data["kind"]),
                enabled=bool(data.get("enabled", True)),
                stage_id=data.get("stage_id"),
                event_kind=data.get("event_kind"),
                metadata_path=data.get("metadata_path"),
                expected_value=data.get("expected_value"),
                condition=dict(data.get("condition", {})),
                error_family=data.get("error_family"),
                error_code=data.get("error_code"),
            )
            self.breakpoint_engine.add(breakpoint)
            return breakpoint

        if command == "debug.removeBreakpoint":
            self.breakpoint_engine.remove(str(data["breakpoint_id"]))
            return True

        if command == "debug.toggleBreakpoint":
            return self.breakpoint_engine.toggle(str(data["breakpoint_id"]))

        if command == "debug.captureSnapshot":
            snapshots = self.state_capture_engine.capture(
                event=self.timeline[self.cursor_index],
                event_index=self.cursor_index,
                scena_evaluator_envelope=self.scena_evaluator_envelope,
                evaluator_runtime_envelope=self.evaluator_runtime_envelope,
            )
            self.snapshots.extend(snapshots)
            return snapshots

        if command == "debug.compareReplay":
            report = self.replay_alignment_engine.align(
                timeline=self.timeline,
                replay_event_chain=self.replay_event_chain,
                evaluator_runtime_envelope=self.evaluator_runtime_envelope,
                prior_equivalence_report=self.replay_equivalence_report,
            )
            self.replay_cursor = report.aligned_cursor
            self._refresh_blocked_mismatches(report=report)
            return report

        if command == "debug.diffEnvelope":
            left = data.get("left", self.scena_evaluator_envelope)
            right = data.get("right", self.evaluator_runtime_envelope)
            if not isinstance(left, Mapping) or not isinstance(right, Mapping):
                raise ValueError("debug.diffEnvelope requires mapping envelopes")
            return self.replay_alignment_engine.diff_envelopes(left, right)

        raise ValueError(f"Unsupported debugger command: {command}")

    def pane_bundle(self) -> DebuggerPaneBundle:
        alignment = self.replay_alignment_engine.align(
            timeline=self.timeline,
            replay_event_chain=self.replay_event_chain,
            evaluator_runtime_envelope=self.evaluator_runtime_envelope,
            prior_equivalence_report=self.replay_equivalence_report,
        )
        return DebuggerPaneBundle(
            timeline=TimelinePaneModel(cursor_index=self.cursor_index, events=self.timeline),
            envelope=EnvelopePaneModel(
                scena_evaluator=self.envelope_engine.inspect_scena_evaluator(self.scena_evaluator_envelope),
                evaluator_runtime=self.envelope_engine.inspect_evaluator_runtime(self.evaluator_runtime_envelope),
            ),
            replay=ReplayPaneModel(alignment=alignment),
            distributed=DistributedPaneModel(lanes=self.distributed_engine.build_lineage_lanes(self.timeline)),
            error=ErrorPaneModel(recent_error_hits=tuple(self.recent_error_hits[-20:])),
            snapshot=SnapshotPaneModel(snapshots=tuple(self.snapshots)),
        )

    def _step(self, command: StepCommand, allow_cross_mismatch: bool) -> int:
        next_index = self.stepping_engine.next_index(
            command=command,
            current_index=self.cursor_index,
            timeline=self.timeline,
            replay_cursor=self.replay_cursor,
            blocked_mismatch_indices=self.blocked_mismatch_indices,
            allow_cross_mismatch=allow_cross_mismatch,
        )
        self.cursor_index = next_index

        hits = self.breakpoint_engine.matching_hits(self.timeline[self.cursor_index], self.cursor_index)
        self.recent_error_hits.extend(hit for hit in hits if hit.kind == "error")
        return self.cursor_index

    def _refresh_blocked_mismatches(self, report: ReplayAlignmentReport | None = None) -> None:
        if report is None:
            report = self.replay_alignment_engine.align(
                timeline=self.timeline,
                replay_event_chain=self.replay_event_chain,
                evaluator_runtime_envelope=self.evaluator_runtime_envelope,
                prior_equivalence_report=self.replay_equivalence_report,
            )
        if report.mismatch_domains:
            self.blocked_mismatch_indices = {report.aligned_cursor + 1}
        else:
            self.blocked_mismatch_indices = set()


__all__ = [
    "Breakpoint",
    "BreakpointEngine",
    "BreakpointHit",
    "BreakpointKind",
    "DebuggerCommand",
    "DebuggerPaneBundle",
    "DistributedDebuggingEngine",
    "DistributedLaneEvent",
    "EnvelopeDiffEntry",
    "EnvelopeInspectionEngine",
    "EnvelopeInspectionReport",
    "ErrorPaneModel",
    "ReplayAlignmentEngine",
    "ReplayAlignmentReport",
    "ReplayPaneModel",
    "RuntimeDebuggerSessionV1",
    "SnapshotPaneModel",
    "SnapshotRecord",
    "StateCaptureEngine",
    "StepCommand",
    "SteppingEngine",
    "TimelinePaneModel",
]
