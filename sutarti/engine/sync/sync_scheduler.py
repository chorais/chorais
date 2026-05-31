from __future__ import annotations

from dataclasses import dataclass
from dataclasses import field
from typing import Any

from .errors import SyncSafetyError
from .sync_messages import SyncMessage

_MODE_ORDER: dict[str, int] = {
    "push": 0,
    "pull": 1,
    "gossip": 2,
    "event-driven": 3,
}

_MESSAGE_ORDER: dict[str, int] = {
    "registry_snapshot": 0,
    "registry_delta": 1,
    "registry_ack": 2,
    "registry_revocation": 3,
    "registry_conflict": 4,
    "registry_checkpoint": 5,
}


@dataclass(slots=True)
class SyncScheduler:
    last_pull_tick: dict[str, int] = field(default_factory=dict)

    def schedule(self, messages: list[SyncMessage]) -> list[SyncMessage]:
        return sorted(
            messages,
            key=lambda message: (
                int(message.timing_metadata.get("logical_time", 0)),
                _MODE_ORDER.get(message.mode, 99),
                _MESSAGE_ORDER.get(message.message_type, 99),
                message.source,
                message.target or "",
                message.family,
                message.registry_id,
                message.claim_hash,
            ),
        )

    def ensure_pull_cadence(self, source: str, logical_time: int, cadence: int) -> None:
        if cadence < 0:
            raise SyncSafetyError(
                code="E-SUT-SAFE-SYNC-CONFLICT",
                message="cadence must be non-negative",
            )
        if cadence == 0:
            return
        previous = self.last_pull_tick.get(source)
        if previous is not None and logical_time - previous < cadence:
            raise SyncSafetyError(
                code="E-SUT-SAFE-SYNC-CONFLICT",
                message="pull cadence violation",
                details={"source": source, "logical_time": logical_time, "previous": previous, "cadence": cadence},
            )
        self.last_pull_tick[source] = logical_time

    def ensure_gossip_bounds(self, message: SyncMessage, *, max_fanout: int, max_hops: int) -> None:
        fanout = int(message.metadata.get("fanout", 1))
        hops = int(message.hops)
        message_max_hops = int(message.max_hops or max_hops)
        if fanout > max_fanout:
            raise SyncSafetyError(
                code="E-SUT-SAFE-SYNC-CONFLICT",
                message="gossip fanout exceeds bound",
                details={"fanout": fanout, "max_fanout": max_fanout},
            )
        if hops > message_max_hops or hops > max_hops:
            raise SyncSafetyError(
                code="E-SUT-SAFE-SYNC-CONFLICT",
                message="gossip hop limit exceeded",
                details={"hops": hops, "message_max_hops": message_max_hops, "max_hops": max_hops},
            )

    def order_events(self, events: list[dict[str, Any]]) -> list[dict[str, Any]]:
        return sorted(
            events,
            key=lambda event: (
                int(event.get("logical_time", 0)),
                str(event.get("event_id", "")),
                str(event.get("family", "")),
            ),
        )


__all__ = ["SyncScheduler"]
