"""Hook execution semantics for node and assembly lifecycle triggers."""

from __future__ import annotations

from datetime import datetime
from typing import Any

from chorais.execution.types import Event, ExecutionContext, ExecutionLogEntry
from chord.ir.types import (
    BooleanIR,
    HeredocIR,
    HookIR,
    InterpolatedStringIR,
    ListIR,
    MapIR,
    NodeIR,
    NullIR,
    NumberIR,
    ReferenceIR,
    StringIR,
    ValueIR,
    EffectiveAssemblyIR,
)


class HookManager:
    """Executes declared hooks and integrates emitted hook events with runtime state."""

    def __init__(self) -> None:
        self.hooks_executed = 0
        self.hook_events_emitted = 0

    def execute_node_hook(
        self,
        node_ir: NodeIR,
        hook_name: str,
        context: ExecutionContext,
        payload: dict[str, Any] | None = None,
    ) -> bool:
        hook_ir = node_ir.hooks.get(hook_name)
        if hook_ir is None:
            return False

        self._execute_hook(
            hook_ir=hook_ir,
            owner=node_ir.id,
            scope="node",
            context=context,
            payload=payload,
        )
        return True

    def execute_assembly_hook(
        self,
        effective_ir: EffectiveAssemblyIR,
        hook_name: str,
        context: ExecutionContext,
        payload: dict[str, Any] | None = None,
    ) -> bool:
        hook_ir = effective_ir.hooks.get(hook_name)
        if hook_ir is None:
            return False

        self._execute_hook(
            hook_ir=hook_ir,
            owner=effective_ir.name,
            scope="assembly",
            context=context,
            payload=payload,
        )
        return True

    def get_hooks_for_node(self, context: ExecutionContext, node_id: str) -> list[Event]:
        return [
            event
            for event in context.events
            if event.node == node_id and event.type == "hook_executed"
        ]

    def get_hooks_for_assembly(
        self,
        context: ExecutionContext,
        assembly_name: str,
    ) -> list[Event]:
        return [
            event
            for event in context.events
            if event.node == assembly_name
            and event.type == "hook_executed"
            and event.data.get("scope") == "assembly"
        ]

    def _execute_hook(
        self,
        hook_ir: HookIR,
        owner: str,
        scope: str,
        context: ExecutionContext,
        payload: dict[str, Any] | None,
    ) -> None:
        body = {key: self._value_ir_to_python(value) for key, value in hook_ir.body.items()}
        hook_payload = {
            "kind": "hook",
            "scope": scope,
            "owner": owner,
            "hook": hook_ir.name,
            "body": body,
        }
        if payload:
            hook_payload.update(payload)

        history = context.metadata.setdefault("hooks_executed", [])
        history.append({"scope": scope, "owner": owner, "hook": hook_ir.name})

        context.record_event(
            Event(
                type="hook_executed",
                timestamp=datetime.now(),
                node=owner,
                data=hook_payload,
            )
        )
        context.log(
            level="INFO",
            message=f"Hook executed: {scope} {owner} -> {hook_ir.name}",
            source="HookManager",
            category="hook",
            action=hook_ir.name,
            metadata=hook_payload,
        )
        self.hooks_executed += 1

        for event_type, event_data in self._extract_emitted_events(body):
            merged_data = {
                "kind": "hook_event",
                "scope": scope,
                "owner": owner,
                "hook": hook_ir.name,
            }
            merged_data.update(event_data)
            context.record_event(
                Event(
                    type=event_type,
                    timestamp=datetime.now(),
                    node=owner,
                    data=merged_data,
                )
            )
            self.hook_events_emitted += 1

    def _extract_emitted_events(self, body: dict[str, Any]) -> list[tuple[str, dict[str, Any]]]:
        emitted: list[tuple[str, dict[str, Any]]] = []
        for key, value in body.items():
            if key.startswith("emit "):
                event_name = key.split(" ", 1)[1].strip()
                if event_name:
                    emitted.append((event_name, value if isinstance(value, dict) else {"value": value}))
            elif key == "emit":
                event_name, payload = self._coerce_emit_value(value)
                if event_name:
                    emitted.append((event_name, payload))
        return emitted

    def _coerce_emit_value(self, value: Any) -> tuple[str | None, dict[str, Any]]:
        if isinstance(value, str):
            return value, {}
        if isinstance(value, dict):
            if "event" in value:
                event_name = str(value["event"])
                payload = {k: v for k, v in value.items() if k != "event"}
                return event_name, payload
        return None, {}

    def _value_ir_to_python(self, value_ir: ValueIR) -> Any:
        if isinstance(value_ir, StringIR):
            return value_ir.value
        if isinstance(value_ir, NumberIR):
            return value_ir.value
        if isinstance(value_ir, BooleanIR):
            return value_ir.value
        if isinstance(value_ir, NullIR):
            return None
        if isinstance(value_ir, ListIR):
            return [self._value_ir_to_python(item) for item in value_ir.items]
        if isinstance(value_ir, MapIR):
            return {
                key: self._value_ir_to_python(item)
                for key, item in value_ir.entries.items()
            }
        if isinstance(value_ir, ReferenceIR):
            return ".".join(value_ir.path)
        if isinstance(value_ir, InterpolatedStringIR):
            return "".join(str(part) for part in value_ir.parts)
        if isinstance(value_ir, HeredocIR):
            return value_ir.content
        return str(value_ir)


__all__ = ["HookManager"]