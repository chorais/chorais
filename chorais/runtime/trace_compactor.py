from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Protocol

from .runtime_classes import RuntimeTraceEvent, sort_runtime_trace_events, to_canonical_dict
from .trace_governance import DefaultTraceGovernanceValidator


class TraceCompactorProtocol(Protocol):
    def compact(self, events: list[RuntimeTraceEvent]) -> list[RuntimeTraceEvent]:
        ...


@dataclass(slots=True)
class DefaultTraceCompactor:
    governance_validator: DefaultTraceGovernanceValidator = DefaultTraceGovernanceValidator()

    def compact(self, events: list[RuntimeTraceEvent]) -> list[RuntimeTraceEvent]:
        # Pure copy: never mutate caller-owned event objects.
        original = [self._copy_event(event) for event in events]
        working = [self._copy_event(event) for event in events]

        self._attach_stage_group_ids(working)
        removed_indices = self._compact_redundant_tool_wrappers(working)

        compacted = [event for idx, event in enumerate(working) if idx not in removed_indices]
        compacted = sort_runtime_trace_events(compacted)

        # Safety guard: if compaction would violate trace governance, preserve input exactly.
        report = self.governance_validator.validate(compacted)
        if not report.valid:
            return original

        return compacted

    def _attach_stage_group_ids(self, events: list[RuntimeTraceEvent]) -> None:
        stage_run_index: dict[str, int] = {}
        open_groups: dict[str, str] = {}

        for event in events:
            metadata = event.get("metadata")
            if not isinstance(metadata, dict):
                continue
            kind = str(event.get("event_kind", ""))
            stage_id = str(metadata.get("stage_id", ""))
            if not stage_id:
                continue

            if kind == "stage_execution_start":
                index = stage_run_index.get(stage_id, 0) + 1
                stage_run_index[stage_id] = index
                open_groups[stage_id] = f"{stage_id}:{index}"

            group_id = open_groups.get(stage_id)
            if group_id:
                metadata.setdefault("group_id", group_id)

            if kind == "stage_execution_end":
                open_groups.pop(stage_id, None)

    def _compact_redundant_tool_wrappers(self, events: list[RuntimeTraceEvent]) -> set[int]:
        remove: set[int] = set()

        for i in range(len(events)):
            first = events[i]
            if str(first.get("event_kind", "")) != "tool_invocation":
                continue

            first_meta = first.get("metadata") if isinstance(first.get("metadata"), dict) else {}

            stage_id = str(first_meta.get("stage_id", ""))
            tool_id = str(first_meta.get("tool_id", ""))
            if not stage_id or not tool_id:
                continue

            pair_index: int | None = None
            for j in range(i + 1, len(events)):
                candidate = events[j]
                if str(candidate.get("event_kind", "")) != "tool_result":
                    continue
                candidate_meta = candidate.get("metadata") if isinstance(candidate.get("metadata"), dict) else {}
                if str(candidate_meta.get("stage_id", "")) != stage_id:
                    continue
                if str(candidate_meta.get("tool_id", "")) != tool_id:
                    continue
                pair_index = j
                break

            if pair_index is None:
                continue

            second = events[pair_index]

            start_lt = int(first.get("logical_time", 0))
            end_lt = int(second.get("logical_time", 0))
            if end_lt < start_lt:
                continue

            inner = [
                event
                for event in events
                if start_lt < int(event.get("logical_time", 0)) < end_lt
            ]

            # Keep wrappers when violations/errors are present within the span.
            if any(
                str(event.get("event_kind", "")) in {"policy_violation", "error_raised", "tool_invocation_error"}
                for event in inner
            ):
                continue

            second_meta = second.get("metadata") if isinstance(second.get("metadata"), dict) else {}
            if str(second_meta.get("status", "")) != "success":
                continue

            # Attach compaction range metadata to the retained tool_result event.
            end_metadata = second.get("metadata") if isinstance(second.get("metadata"), dict) else {}
            if isinstance(end_metadata, dict):
                # P2-Stability determinism/trace/docs/cache remediation:
                # preserve governance-related metadata from wrapper start event.
                for key, value in first_meta.items():
                    if "governance" in str(key).lower() and key not in end_metadata:
                        end_metadata[key] = self._canonical(value)
                end_metadata["span_compaction"] = self._canonical(
                    {
                        "kind": "tool_invocation",
                        "wrapper_start_event_id": str(first.get("event_id", "")),
                        "wrapper_end_event_id": str(second.get("event_id", "")),
                        "wrapper_start_logical_time": start_lt,
                        "wrapper_end_logical_time": end_lt,
                        "tool_id": tool_id,
                        "stage_id": stage_id,
                    }
                )

            remove.add(i)

        return remove

    def _copy_event(self, event: RuntimeTraceEvent) -> RuntimeTraceEvent:
        copied = dict(event)
        metadata = copied.get("metadata")
        if isinstance(metadata, dict):
            copied["metadata"] = self._canonical(dict(metadata))
        return copied

    def _canonical(self, value: Any) -> dict[str, Any]:
        return to_canonical_dict({"value": value})["value"]


__all__ = [
    "DefaultTraceCompactor",
    "TraceCompactorProtocol",
]
