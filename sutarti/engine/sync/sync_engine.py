from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable
from typing import Any

from ..communication.envelope import CommunicationEnvelope
from ..communication.signer import CanonicalSigner
from ..communication.transport import LoopbackTransport
from ..communication.verifier import CanonicalVerifier
from ..registry.hub import RegistryHubRuntime
from .errors import SyncContractError, SyncSafetyError, SyncVerificationError
from .sync_messages import SyncMessage
from .sync_protocol import SyncProtocol
from .sync_scheduler import SyncScheduler

SyncHook = Callable[[dict[str, Any]], None]


@dataclass(slots=True)
class SyncEngineRuntime:
    hub: RegistryHubRuntime = field(default_factory=RegistryHubRuntime)
    protocol: SyncProtocol = field(default_factory=SyncProtocol)
    scheduler: SyncScheduler = field(default_factory=SyncScheduler)
    transport: LoopbackTransport = field(default_factory=LoopbackTransport)
    signer: CanonicalSigner = field(default_factory=CanonicalSigner)
    verifier: CanonicalVerifier = field(default_factory=CanonicalVerifier)
    local_instance_id: str = "local"
    safety_hooks: dict[str, list[SyncHook]] = field(default_factory=lambda: {"pre": [], "post": []})
    verification_hooks: dict[str, list[SyncHook]] = field(default_factory=lambda: {"pre": [], "post": []})
    event_queue: list[dict[str, Any]] = field(default_factory=list)
    revocation_clock: dict[tuple[str, str], int] = field(default_factory=dict)
    checkpoint_clock: dict[str, int] = field(default_factory=dict)
    seen_freshness: set[tuple[int, int]] = field(default_factory=set)
    envelope_counter: int = 0

    def push(self, source: str, payload: Any, target: str | None = None) -> list[SyncMessage]:
        message = self.protocol.build_push(source, payload, target)
        self._dispatch([message])
        return [message]

    def push_explicit(
        self,
        source: str,
        family: str,
        entries: list[dict[str, Any]],
        *,
        target: str | None = None,
        logical_time: int = 0,
        include_checkpoint: bool = False,
    ) -> list[SyncMessage]:
        messages = [
            self.protocol.build_registry_delta(
                mode="push",
                source=source,
                family=family,
                entries=entries,
                target=target,
                logical_time=logical_time,
                metadata={"trigger": "explicit"},
            )
        ]
        if include_checkpoint:
            messages.append(
                self.protocol.build_registry_checkpoint(
                    mode="push",
                    source=source,
                    family=family,
                    target=target,
                    logical_time=logical_time,
                    metadata={"checkpoint": "required"},
                )
            )
        self._dispatch(messages)
        return messages

    def push_periodic(
        self,
        source: str,
        family: str,
        entries: list[dict[str, Any]],
        *,
        cadence: int,
        logical_time: int,
        target: str | None = None,
    ) -> list[SyncMessage]:
        last = self.checkpoint_clock.get(family, -1)
        if last >= 0 and logical_time - last < cadence:
            return []
        messages = self.push_explicit(
            source,
            family,
            entries,
            target=target,
            logical_time=logical_time,
            include_checkpoint=True,
        )
        self.checkpoint_clock[family] = logical_time
        return messages

    def push_threshold_triggered(
        self,
        source: str,
        family: str,
        entries: list[dict[str, Any]],
        *,
        threshold: int,
        logical_time: int,
        target: str | None = None,
    ) -> list[SyncMessage]:
        if len(entries) < threshold:
            return []
        return self.push_explicit(
            source,
            family,
            entries,
            target=target,
            logical_time=logical_time,
            include_checkpoint=True,
        )

    def pull(self, source: str, payload: Any, target: str | None = None) -> list[SyncMessage]:
        message = self.protocol.build_pull(source, payload, target)
        self._dispatch([message])
        return [message]

    def pull_explicit(
        self,
        source: str,
        family: str,
        remote_entries: list[dict[str, Any]],
        *,
        target: str,
        logical_time: int,
    ) -> list[SyncMessage]:
        message = self.protocol.build_registry_snapshot(
            mode="pull",
            source=source,
            family=family,
            entries=remote_entries,
            target=target,
            logical_time=logical_time,
            metadata={"trigger": "explicit"},
        )
        self._dispatch([message])
        return [message]

    def pull_scheduled(
        self,
        source: str,
        family: str,
        remote_entries: list[dict[str, Any]],
        *,
        target: str,
        logical_time: int,
        cadence: int,
    ) -> list[SyncMessage]:
        self.scheduler.ensure_pull_cadence(source, logical_time, cadence)
        return self.pull_explicit(source, family, remote_entries, target=target, logical_time=logical_time)

    def gossip(self, source: str, payload: Any, target: str | None = None) -> list[SyncMessage]:
        message = self.protocol.build_gossip(source, payload, target)
        self._dispatch([message])
        return [message]

    def gossip_fanout(
        self,
        source: str,
        family: str,
        entries: list[dict[str, Any]],
        *,
        peers: list[str],
        logical_time: int,
        fanout: int,
        max_hops: int,
    ) -> list[SyncMessage]:
        selected = sorted(peers)[:fanout]
        messages: list[SyncMessage] = []
        for peer in selected:
            message = self.protocol.build_registry_delta(
                mode="gossip",
                source=source,
                family=family,
                entries=entries,
                target=peer,
                logical_time=logical_time,
                metadata={"fanout": fanout, "max_hops": max_hops},
            )
            message.max_hops = max_hops
            self.scheduler.ensure_gossip_bounds(message, max_fanout=fanout, max_hops=max_hops)
            messages.append(message)
        self._dispatch(messages)
        return messages

    def event_driven(self, source: str, payload: Any, target: str | None = None) -> list[SyncMessage]:
        message = self.protocol.build_event(source, payload, target)
        self._dispatch([message])
        return [message]

    def dispatch(self, messages: list[SyncMessage]) -> list[SyncMessage]:
        return self._dispatch(messages)

    def enqueue_event(self, event: dict[str, Any]) -> None:
        if not isinstance(event, dict):
            raise SyncContractError(
                code="E-SUT-SAFE-SYNC-CONFLICT",
                message="event must be a mapping",
            )
        self.event_queue.append(dict(event))

    def process_event_queue(self, *, source: str, target: str | None = None) -> list[SyncMessage]:
        ordered_events = self.scheduler.order_events(self.event_queue)
        self.event_queue = []
        messages: list[SyncMessage] = []
        previous: tuple[int, str] | None = None
        for event in ordered_events:
            token = (int(event.get("logical_time", 0)), str(event.get("event_id", "")))
            if previous is not None and token == previous:
                raise SyncSafetyError(
                    code="E-SUT-SAFE-SYNC-CONFLICT",
                    message="duplicate event token rejected",
                    details={"token": token},
                )
            if previous is not None and token < previous:
                raise SyncSafetyError(
                    code="E-SUT-SAFE-SYNC-CONFLICT",
                    message="nondeterministic event ordering detected",
                )
            previous = token
            message = self.protocol.build_event(source, event, target)
            messages.append(message)
        self._dispatch(messages)
        return messages

    def resolve_conflict(
        self,
        *,
        source: str,
        family: str,
        registry_id: str,
        logical_time: int,
        target: str | None = None,
    ) -> SyncMessage:
        message = self.protocol.build_registry_conflict(
            mode="event-driven",
            source=source,
            family=family,
            registry_id=registry_id,
            target=target,
            logical_time=logical_time,
            metadata={"resolver": "deterministic"},
        )
        self._dispatch([message])
        return message

    def propagate_revocation(
        self,
        *,
        source: str,
        family: str,
        registry_id: str,
        logical_time: int,
        retention_until: int,
        target: str | None = None,
    ) -> SyncMessage:
        key = (family, registry_id)
        previous = self.revocation_clock.get(key)
        if previous is not None and logical_time <= previous:
            raise SyncSafetyError(
                code="E-SUT-SAFE-SYNC-REVOCATION",
                message="stale revocation rejected",
                details={"family": family, "registry_id": registry_id, "logical_time": logical_time, "previous": previous},
            )
        self.revocation_clock[key] = logical_time
        message = self.protocol.build_registry_revocation(
            mode="push",
            source=source,
            family=family,
            registry_id=registry_id,
            target=target,
            logical_time=logical_time,
            metadata={
                "tombstone": True,
                "retention_until": retention_until,
            },
        )
        self._dispatch([message])
        return message

    def register_safety_hook(self, phase: str, hook: SyncHook) -> None:
        if phase not in self.safety_hooks:
            raise SyncSafetyError(
                code="E-SUT-SAFE-IDENTITY",
                message="invalid safety hook phase",
                details={"phase": phase},
            )
        self.safety_hooks[phase].append(hook)

    def register_verification_hook(self, phase: str, hook: SyncHook) -> None:
        if phase not in self.verification_hooks:
            raise SyncVerificationError(
                code="E-SUT-SAFE-SYNC-CONFLICT",
                message="invalid verification hook phase",
                details={"phase": phase},
            )
        self.verification_hooks[phase].append(hook)

    def _dispatch(self, messages: list[SyncMessage]) -> list[SyncMessage]:
        ordered = self.scheduler.schedule(messages)
        for message in ordered:
            context = {
                "message": message.to_dict(),
                "mode": message.mode,
                "message_type": message.message_type,
            }
            self._run_safety("pre", context)
            self._run_verification("pre", context)
            self._enforce_safety(message)
            self._verify_message(message)

            comm_envelope = self._to_communication_envelope(message)
            self.transport.send(comm_envelope)

            result = self.hub.sync(message.to_registry_payload())
            context["sync_result"] = result

            ack = self.protocol.build_registry_ack(
                mode=message.mode,
                source=self.local_instance_id,
                family=message.family,
                target=message.source,
                logical_time=int(message.timing_metadata.get("logical_time", 0)),
                metadata={"ack_for": message.message_type, "status": result.get("status", "accepted")},
            )
            self.transport.send(self._to_communication_envelope(ack))
            self._run_verification("post", context)
            self._run_safety("post", context)
        return ordered

    def _to_communication_envelope(self, message: SyncMessage) -> CommunicationEnvelope:
        message.canonicalize().sign()
        self.envelope_counter += 1
        envelope = CommunicationEnvelope.build(
            payload=message.to_registry_payload(),
            metadata={
                "visibility": {
                    "mode": "public",
                    "exported": True,
                },
                "transport": {
                    "channel": "sync",
                    "kind": "local",
                },
            },
            provenance={
                "source_instance": message.source,
                "source_component": "sync",
                "lineage": f"{message.source}:{message.message_type}",
            },
            timing_metadata={
                "logical_time": int(message.timing_metadata.get("logical_time", 0)),
                "replay_counter": self.envelope_counter,
            },
            safety_metadata={
                "enforcement_profile": "sync",
                "privacy_mode": "public",
            },
        )
        signed = self.signer.sign_envelope(envelope, require_signature=True, signer_id="sutarti.engine.sync")
        self.verifier.verify_envelope(
            signed,
            require_signature=True,
            expected_signer_id="sutarti.engine.sync",
            seen_freshness=self.seen_freshness,
        )
        return signed

    def _enforce_safety(self, message: SyncMessage) -> None:
        if message.target is not None and message.source == message.target:
            raise SyncSafetyError(
                code="E-SUT-SAFE-XI-COMPAT",
                message="cross-instance target must differ from source when target is set",
                details={"source": message.source, "target": message.target},
            )
        if message.mode == "gossip":
            self.scheduler.ensure_gossip_bounds(message, max_fanout=int(message.metadata.get("fanout", 1)), max_hops=int(message.max_hops or 2))
        if message.message_type == "registry_revocation":
            key = (message.family, message.registry_id)
            logical_time = int(message.timing_metadata.get("logical_time", 0))
            previous = self.revocation_clock.get(key)
            if previous is not None and logical_time < previous:
                raise SyncSafetyError(
                    code="E-SUT-SAFE-SYNC-REVOCATION",
                    message="stale revocation sequence",
                    details={"current": logical_time, "previous": previous},
                )

    def _verify_message(self, message: SyncMessage) -> None:
        message.canonicalize()
        message.verify_integrity()

    def _run_safety(self, phase: str, context: dict[str, Any]) -> None:
        for hook in self.safety_hooks.get(phase, []):
            try:
                hook(context)
            except Exception as exc:
                raise SyncSafetyError(
                    code="E-SUT-SAFE-SYNC-CONFLICT",
                    message="sync safety hook rejected message",
                    details={"phase": phase, "error": str(exc)},
                ) from exc

    def _run_verification(self, phase: str, context: dict[str, Any]) -> None:
        for hook in self.verification_hooks.get(phase, []):
            try:
                hook(context)
            except Exception as exc:
                raise SyncVerificationError(
                    code="E-SUT-SAFE-SYNC-CONFLICT",
                    message="sync verification hook rejected message",
                    details={"phase": phase, "error": str(exc)},
                ) from exc


__all__ = ["SyncEngineRuntime"]
