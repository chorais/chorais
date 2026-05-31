from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from .sync_messages import SyncMessage


@dataclass(slots=True)
class SyncProtocol:
    def build_registry_snapshot(
        self,
        *,
        mode: str,
        source: str,
        family: str,
        entries: list[dict[str, Any]],
        target: str | None = None,
        logical_time: int = 0,
        metadata: dict[str, Any] | None = None,
    ) -> SyncMessage:
        return self._build(
            mode=mode,
            message_type="registry_snapshot",
            source=source,
            target=target,
            family=family,
            entries=entries,
            logical_time=logical_time,
            metadata=metadata,
        )

    def build_registry_delta(
        self,
        *,
        mode: str,
        source: str,
        family: str,
        entries: list[dict[str, Any]],
        target: str | None = None,
        logical_time: int = 0,
        metadata: dict[str, Any] | None = None,
    ) -> SyncMessage:
        return self._build(
            mode=mode,
            message_type="registry_delta",
            source=source,
            target=target,
            family=family,
            entries=entries,
            logical_time=logical_time,
            metadata=metadata,
        )

    def build_registry_ack(
        self,
        *,
        mode: str,
        source: str,
        family: str,
        target: str | None,
        logical_time: int = 0,
        metadata: dict[str, Any] | None = None,
    ) -> SyncMessage:
        return self._build(
            mode=mode,
            message_type="registry_ack",
            source=source,
            target=target,
            family=family,
            entries=[],
            logical_time=logical_time,
            metadata=metadata,
        )

    def build_registry_revocation(
        self,
        *,
        mode: str,
        source: str,
        family: str,
        registry_id: str,
        target: str | None = None,
        logical_time: int = 0,
        metadata: dict[str, Any] | None = None,
    ) -> SyncMessage:
        return self._build(
            mode=mode,
            message_type="registry_revocation",
            source=source,
            target=target,
            family=family,
            entries=[],
            registry_id=registry_id,
            logical_time=logical_time,
            metadata=metadata,
        )

    def build_registry_conflict(
        self,
        *,
        mode: str,
        source: str,
        family: str,
        registry_id: str,
        target: str | None = None,
        logical_time: int = 0,
        metadata: dict[str, Any] | None = None,
    ) -> SyncMessage:
        return self._build(
            mode=mode,
            message_type="registry_conflict",
            source=source,
            target=target,
            family=family,
            entries=[],
            registry_id=registry_id,
            logical_time=logical_time,
            metadata=metadata,
        )

    def build_registry_checkpoint(
        self,
        *,
        mode: str,
        source: str,
        family: str,
        target: str | None = None,
        logical_time: int = 0,
        metadata: dict[str, Any] | None = None,
    ) -> SyncMessage:
        return self._build(
            mode=mode,
            message_type="registry_checkpoint",
            source=source,
            target=target,
            family=family,
            entries=[],
            logical_time=logical_time,
            metadata=metadata,
        )

    def build_push(self, source: str, payload: Any, target: str | None = None) -> SyncMessage:
        normalized = self._normalize_payload(payload)
        return self.build_registry_delta(
            mode="push",
            source=source,
            family=normalized["family"],
            entries=normalized["entries"],
            target=target,
            logical_time=normalized["logical_time"],
            metadata=normalized["metadata"],
        )

    def build_pull(self, source: str, payload: Any, target: str | None = None) -> SyncMessage:
        normalized = self._normalize_payload(payload)
        return self.build_registry_snapshot(
            mode="pull",
            source=source,
            family=normalized["family"],
            entries=normalized["entries"],
            target=target,
            logical_time=normalized["logical_time"],
            metadata=normalized["metadata"],
        )

    def build_gossip(self, source: str, payload: Any, target: str | None = None) -> SyncMessage:
        normalized = self._normalize_payload(payload)
        message = self.build_registry_delta(
            mode="gossip",
            source=source,
            family=normalized["family"],
            entries=normalized["entries"],
            target=target,
            logical_time=normalized["logical_time"],
            metadata=normalized["metadata"],
        )
        message.max_hops = int(normalized["metadata"].get("max_hops", 2)) if isinstance(normalized["metadata"], dict) else 2
        return message

    def build_event(self, source: str, payload: Any, target: str | None = None) -> SyncMessage:
        normalized = self._normalize_payload(payload)
        return self.build_registry_checkpoint(
            mode="event-driven",
            source=source,
            family=normalized["family"],
            target=target,
            logical_time=normalized["logical_time"],
            metadata={
                **normalized["metadata"],
                "events": normalized["entries"],
            },
        )

    def _build(
        self,
        *,
        mode: str,
        message_type: str,
        source: str,
        target: str | None,
        family: str,
        entries: list[dict[str, Any]],
        registry_id: str = "",
        logical_time: int,
        metadata: dict[str, Any] | None,
    ) -> SyncMessage:
        message = SyncMessage(
            mode=mode,
            message_type=message_type,
            source=source,
            target=target,
            family=family,
            entries=list(entries),
            registry_id=registry_id,
            payload={},
            provenance={
                "source_instance": source,
                "target_instance": target or source,
                "lineage": f"{source}:{message_type}",
            },
            timing_metadata={
                "logical_time": logical_time,
                "cadence": 0,
            },
            metadata=dict(metadata or {}),
        )
        return message.canonicalize().sign()

    def _normalize_payload(self, payload: Any) -> dict[str, Any]:
        if isinstance(payload, dict):
            return {
                "family": str(payload.get("family", "")),
                "entries": list(payload.get("entries", [])),
                "logical_time": int(payload.get("logical_time", 0)),
                "metadata": dict(payload.get("metadata", {})),
            }
        return {
            "family": "workspace",
            "entries": [],
            "logical_time": 0,
            "metadata": {"payload": payload},
        }


__all__ = ["SyncProtocol"]
