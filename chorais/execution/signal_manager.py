"""
Signal handling for execution lifecycle and custom runtime triggers.

Signals are declared on nodes and assemblies via their ``signals`` blocks.
The runtime treats ``on_start``, ``on_complete``, and ``on_error`` as built-in
lifecycle signals and also supports custom signal emission from backend results.

Each emitted signal is integrated with the event system by recording an
``Event`` whose ``type`` is the signal name. This allows the existing
``EventRouter`` to react to signals without a separate routing system.
"""

from __future__ import annotations

from datetime import datetime
from typing import Any

from chorais.execution.types import Event, ExecutionContext, ExecutionLogEntry
from chord.ir.types import AssemblyEffectiveIR, NodeIR, SignalIR

_BUILTIN_SIGNALS = frozenset({"on_start", "on_complete", "on_error"})


class SignalManager:
    """Emits declared node and assembly signals into execution context."""

    def __init__(self) -> None:
        self.signals_emitted = 0
        self.builtin_signals_emitted = 0
        self.custom_signals_emitted = 0

    def emit_node_signal(
        self,
        node_ir: NodeIR,
        signal_name: str,
        context: ExecutionContext,
        data: dict[str, Any] | None = None,
    ) -> bool:
        """Emit a declared node-level signal. Returns True if emitted."""
        signal_ir = node_ir.signals.get(signal_name)
        if signal_ir is None:
            return False

        self._emit_signal(
            signal_name=signal_name,
            signal_ir=signal_ir,
            owner=node_ir.id,
            scope="node",
            context=context,
            data=data,
        )
        return True

    def emit_assembly_signal(
        self,
        effective_ir: AssemblyEffectiveIR,
        signal_name: str,
        context: ExecutionContext,
        data: dict[str, Any] | None = None,
    ) -> bool:
        """Emit a declared assembly-level signal. Returns True if emitted."""
        signal_ir = effective_ir.signals.get(signal_name)
        if signal_ir is None:
            return False

        self._emit_signal(
            signal_name=signal_name,
            signal_ir=signal_ir,
            owner=effective_ir.name,
            scope="assembly",
            context=context,
            data=data,
        )
        return True

    def emit_custom_node_signals(
        self,
        node_ir: NodeIR,
        result: Any,
        context: ExecutionContext,
    ) -> list[str]:
        """
        Emit custom node signals declared in ``node_ir.signals``.

        Custom signals are extracted from backend output under the optional
        ``signals`` field. Supported payload shapes:

        - ``{"signals": "ready"}``
        - ``{"signals": ["ready", "cache_warmed"]}``
        - ``{"signals": {"ready": {...payload...}}}``
        - ``{"signals": [{"name": "ready", "data": {...}}]}``
        """
        emitted: list[str] = []
        for signal_name, payload in self._extract_custom_signal_specs(result):
            signal_ir = node_ir.signals.get(signal_name)
            if signal_ir is None:
                context.log(
                    level="WARNING",
                    message=(
                        f"Ignoring undeclared custom signal {signal_name!r} "
                        f"from node {node_ir.id}"
                    ),
                    source="SignalManager",
                    category="signal",
                    action="ignored",
                    metadata={"node_id": node_ir.id, "signal": signal_name},
                )
                continue

            self._emit_signal(
                signal_name=signal_name,
                signal_ir=signal_ir,
                owner=node_ir.id,
                scope="node",
                context=context,
                data=payload,
            )
            emitted.append(signal_name)

        return emitted

    def get_signals_for_node(self, context: ExecutionContext, node_id: str) -> list[Event]:
        """Return all emitted signal events for a specific node."""
        return [
            event
            for event in context.events
            if event.node == node_id and event.data.get("kind") == "signal"
        ]

    def get_signals_for_assembly(
        self,
        context: ExecutionContext,
        assembly_name: str,
    ) -> list[Event]:
        """Return all emitted signal events for a specific assembly."""
        return [
            event
            for event in context.events
            if event.node == assembly_name
            and event.data.get("kind") == "signal"
            and event.data.get("scope") == "assembly"
        ]

    def _emit_signal(
        self,
        signal_name: str,
        signal_ir: SignalIR,
        owner: str,
        scope: str,
        context: ExecutionContext,
        data: dict[str, Any] | None,
    ) -> None:
        payload = {
            "kind": "signal",
            "scope": scope,
            "owner": owner,
            "signal": signal_name,
            "description": signal_ir.description,
        }
        if data:
            payload.update(data)

        context.set_signal(self._signal_key(scope, owner, signal_name), payload)
        history = context.metadata.setdefault("signals_emitted", [])
        history.append({"scope": scope, "owner": owner, "signal": signal_name})

        context.record_event(
            Event(
                type=signal_name,
                timestamp=datetime.now(),
                node=owner,
                data=payload,
            )
        )
        context.log(
            level="INFO",
            message=f"Signal emitted: {scope} {owner} -> {signal_name}",
            source="SignalManager",
            category="signal",
            action="emit",
            metadata=payload,
        )

        self.signals_emitted += 1
        if signal_name in _BUILTIN_SIGNALS:
            self.builtin_signals_emitted += 1
        else:
            self.custom_signals_emitted += 1

    def _signal_key(self, scope: str, owner: str, signal_name: str) -> str:
        return f"{scope}:{owner}:{signal_name}"

    def _extract_custom_signal_specs(self, result: Any) -> list[tuple[str, dict[str, Any]]]:
        if not isinstance(result, dict) or "signals" not in result:
            return []

        raw = result["signals"]
        if raw is None:
            return []

        if isinstance(raw, str):
            return [(raw, {})]

        if isinstance(raw, dict):
            if "name" in raw:
                name = str(raw["name"])
                data = raw.get("data") or raw.get("payload") or {}
                return [(name, data if isinstance(data, dict) else {"value": data})]

            result_specs: list[tuple[str, dict[str, Any]]] = []
            for name, payload in raw.items():
                if isinstance(payload, dict):
                    result_specs.append((str(name), payload))
                else:
                    result_specs.append((str(name), {"value": payload}))
            return result_specs

        if isinstance(raw, (list, tuple, set)):
            result_specs = []
            for item in raw:
                if isinstance(item, str):
                    result_specs.append((item, {}))
                elif isinstance(item, dict) and "name" in item:
                    name = str(item["name"])
                    data = item.get("data") or item.get("payload") or {}
                    result_specs.append(
                        (name, data if isinstance(data, dict) else {"value": data})
                    )
            return result_specs

        return []


__all__ = ["SignalManager"]