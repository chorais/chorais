from dataclasses import dataclass, field
from typing import List, Mapping, Optional, Sequence

from cognition.engine.exceptions import TraceIntegrityError


@dataclass(frozen=True)
class TraceEntry:
    event_index: int
    stage: str
    subsystem: str
    event_type: str
    payload: Mapping[str, object]
    determinism_hash: str


@dataclass(frozen=True)
class Trace:
    execution_id: str
    events: Sequence[TraceEntry]
    canonical_hash: str


InvalidTraceError = TraceIntegrityError


@dataclass
class TraceModel:
    """
    Represents the model for handling traces in the Cognition Engine.

    Refer to docs/design/chorais/cognition-engine-api.md for detailed API specifications.
    """

    _traces: dict[str, Trace] = field(default_factory=dict)

    def add_entry(self, entry: TraceEntry) -> None:
        """
        Adds a new trace entry to the model.

        :param entry: The trace entry to add.
        :raises InvalidTraceError: If the entry is invalid.
        """
        if not isinstance(entry, TraceEntry):
            raise InvalidTraceError("entry must be a TraceEntry")
        if entry.event_index < 0:
            raise InvalidTraceError("event_index must be non-negative")

        trace_id = self._derive_trace_id(entry)
        existing = self._traces.get(trace_id)
        if existing is None:
            events: List[TraceEntry] = [entry]
        else:
            events = list(existing.events)
            events.append(entry)

        events.sort(key=lambda e: e.event_index)
        canonical_hash = events[-1].determinism_hash
        self._traces[trace_id] = Trace(execution_id=trace_id, events=tuple(events), canonical_hash=canonical_hash)

    def get_trace(self, trace_id: str) -> Optional[Trace]:
        """
        Retrieves a trace by its ID.

        :param trace_id: The ID of the trace to retrieve.
        :return: The trace if found, otherwise None.
        """
        return self._traces.get(trace_id)

    def list_traces(self) -> List[Trace]:
        """
        Lists all traces in the model.

        :return: A list of all traces.
        """
        return [self._traces[k] for k in sorted(self._traces.keys())]

    def delete_trace(self, trace_id: str) -> None:
        """
        Deletes a trace by its ID.

        :param trace_id: The ID of the trace to delete.
        :raises InvalidTraceError: If the trace does not exist.
        """
        if trace_id not in self._traces:
            raise InvalidTraceError(f"Trace '{trace_id}' does not exist")
        del self._traces[trace_id]

    def _derive_trace_id(self, entry: TraceEntry) -> str:
        payload = entry.payload
        if isinstance(payload, Mapping):
            execution_id = payload.get("execution_id")
            if isinstance(execution_id, str) and execution_id:
                return execution_id
        return f"trace:{entry.stage}:{entry.subsystem}"
