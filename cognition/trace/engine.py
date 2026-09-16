"""
Deterministic Trace Engine Skeleton

Authoritative contracts:
    - docs/design/chorais/cognition-engine-api.md
    - docs/design/chorais/persona-cognition-engine.md
"""

import hashlib
import json
from typing import Any, Mapping

from cognition.engine.exceptions import TraceIntegrityError
from cognition.trace.model import Trace, TraceEntry


class DeterministicTraceEngine:
    """
    DeterministicTraceEngine records trace events and produces a canonical Trace.

    MVP rules:
        - No logic is implemented.
        - All method bodies must raise NotImplementedError().
        - Behaviour must follow persona-cognition-engine.md.
    """

    def record(
        self,
        stage: str,
        subsystem: str,
        event_type: str,
        payload: Mapping[str, Any],
    ) -> str:
        """
        Record a trace event.

        Args:
            stage: Pipeline stage name.
            subsystem: Subsystem emitting the event.
            event_type: Event type identifier.
            payload: Canonicalised event payload.

        Returns:
            The event_id (string) for this event.

        Raises:
            TraceIntegrityError: If event recording fails.
        """
        try:
            if not stage or not subsystem or not event_type:
                raise TraceIntegrityError("stage, subsystem, and event_type are required")
            if not isinstance(payload, Mapping):
                raise TraceIntegrityError("payload must be a mapping")

            canonical_payload = self._canonicalize(payload)
            event_index = len(self._events)
            event_id = f"evt-{event_index:06d}"
            digest = self._event_hash(stage, subsystem, event_type, canonical_payload)

            self._events.append(
                TraceEntry(
                    event_index=event_index,
                    stage=stage,
                    subsystem=subsystem,
                    event_type=event_type,
                    payload=canonical_payload,
                    determinism_hash=digest,
                )
            )
            return event_id
        except TraceIntegrityError:
            raise
        except Exception as exc:  # pragma: no cover - defensive boundary
            raise TraceIntegrityError("trace event recording failed") from exc

    def finalize(self, execution_id: str) -> Trace:
        """
        Finalise the trace and compute its canonical hash.

        Args:
            execution_id: The execution identifier for this run.

        Returns:
            A fully constructed Trace object.

        Raises:
            TraceIntegrityError: If trace finalisation fails.
        """
        try:
            if not execution_id:
                raise TraceIntegrityError("execution_id is required")

            canonical_stream = [
                {
                    "event_index": event.event_index,
                    "stage": event.stage,
                    "subsystem": event.subsystem,
                    "event_type": event.event_type,
                    "payload": self._canonicalize(event.payload),
                    "determinism_hash": event.determinism_hash,
                }
                for event in self._events
            ]
            stream_json = json.dumps(canonical_stream, sort_keys=True, separators=(",", ":"))
            canonical_hash = hashlib.sha256(stream_json.encode("utf-8")).hexdigest()
            return Trace(execution_id=execution_id, events=tuple(self._events), canonical_hash=canonical_hash)
        except TraceIntegrityError:
            raise
        except Exception as exc:  # pragma: no cover - defensive boundary
            raise TraceIntegrityError("trace finalization failed") from exc

    def __init__(self) -> None:
        self._events: list[TraceEntry] = []

    def _event_hash(
        self,
        stage: str,
        subsystem: str,
        event_type: str,
        payload: Mapping[str, Any],
    ) -> str:
        body = {
            "stage": stage,
            "subsystem": subsystem,
            "event_type": event_type,
            "payload": self._canonicalize(payload),
        }
        encoded = json.dumps(body, sort_keys=True, separators=(",", ":")).encode("utf-8")
        return hashlib.sha256(encoded).hexdigest()

    def _canonicalize(self, value: Any) -> Any:
        if isinstance(value, Mapping):
            return {str(k): self._canonicalize(value[k]) for k in sorted(value.keys(), key=str)}
        if isinstance(value, list):
            return [self._canonicalize(v) for v in value]
        if isinstance(value, tuple):
            return [self._canonicalize(v) for v in value]
        return value


TraceEngine = DeterministicTraceEngine
