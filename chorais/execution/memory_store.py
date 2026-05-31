"""
Memory store — processes node memory read/write/update/clear operations.

Each node may declare a ``memory`` block in its NodeIR.  Every entry in that
block maps a *slot name* (the dict key) to a ``StringIR`` whose value names
the operation to perform:

    ``"read"``   — Read the slot from execution memory before the node runs.
                   The value is stored in
                   ``context.metadata["memory_reads"][node_id][slot]`` so the
                   downstream backend (or test) can inspect what was injected.

    ``"write"``  — After successful execution, set the slot to the node's
                   output, replacing any previous value.

    ``"update"`` — After successful execution, update the slot with the node's
                   output.  When both the existing slot value and the node
                   output are dicts the two are *merged* (output wins on
                   collision); otherwise the slot is overwritten.

    ``"clear"``  — After successful execution, remove the slot from memory
                   (no-op if the slot is absent).

Usage inside SyncExecutionEngine::

    memory_store = MemoryStore()

    # Before executing the node:
    memory_store.apply_pre_execution(node_ir, context)

    # Execute the node …

    # After the node succeeds:
    memory_store.apply_post_execution(node_ir, context, context.node_outputs.get(node_id))
"""

from __future__ import annotations

from datetime import datetime
from typing import Any

from chorais.execution.types import Event, ExecutionContext
from chord.ir.types import NodeIR, StringIR

_VALID_OPS: frozenset[str] = frozenset({"read", "write", "update", "clear"})


class MemoryOperationError(Exception):
    """Raised when a memory block entry is misconfigured."""

    def __init__(self, node_id: str, slot: str, message: str) -> None:
        self.node_id = node_id
        self.slot = slot
        super().__init__(f"Node {node_id!r}, slot {slot!r}: {message}")


class MemoryStore:
    """
    Processes memory read/write/update/clear operations for node execution.

    The MemoryStore interprets a node's ``memory`` block (``NodeIR.memory``)
    and applies the requested operations against ``ExecutionContext.memory``
    at the appropriate point in the node lifecycle.

    Counters track total operations performed across all nodes for the
    lifetime of this store instance.
    """

    def __init__(self) -> None:
        self.reads_performed: int = 0
        self.writes_performed: int = 0
        self.updates_performed: int = 0
        self.clears_performed: int = 0

    # ------------------------------------------------------------------
    # Primitive operations
    # ------------------------------------------------------------------

    def read(self, context: ExecutionContext, key: str) -> Any:
        """Return the current value of *key* from execution memory (``None`` if absent)."""
        return context.get_memory(key)

    def write(self, context: ExecutionContext, key: str, value: Any) -> None:
        """Set *key* in execution memory to *value*, replacing any existing entry."""
        context.set_memory(key, value)
        self.writes_performed += 1

    def update(self, context: ExecutionContext, key: str, value: Any) -> None:
        """
        Update *key* in execution memory with *value*.

        If both the existing slot value and *value* are dicts, they are
        merged (new keys/values win on collision).  Otherwise the slot is
        overwritten with *value*.
        """
        existing = context.get_memory(key)
        if isinstance(existing, dict) and isinstance(value, dict):
            context.set_memory(key, {**existing, **value})
        else:
            context.set_memory(key, value)
        self.updates_performed += 1

    def clear(self, context: ExecutionContext, key: str) -> None:
        """Remove *key* from execution memory.  No-op if the key is absent."""
        context.memory.pop(key, None)
        self.clears_performed += 1

    # ------------------------------------------------------------------
    # Lifecycle hooks
    # ------------------------------------------------------------------

    def apply_pre_execution(
        self, node_ir: NodeIR, context: ExecutionContext
    ) -> dict[str, Any]:
        """
        Process ``"read"`` entries in the node's memory block.

        Called **before** the node is executed.  Returns a ``{slot: value}``
        mapping for every read entry.  The same mapping is also stored under
        ``context.metadata["memory_reads"][node_id]`` so downstream components
        can inspect what was surfaced.

        Entries with ops other than ``"read"`` are silently skipped (they are
        handled by :meth:`apply_post_execution`).
        """
        reads: dict[str, Any] = {}

        for slot, value_ir in node_ir.memory.items():
            op = self._extract_op(node_ir.id, slot, value_ir)
            if op != "read":
                continue

            value = context.get_memory(slot)
            reads[slot] = value
            self.reads_performed += 1

            context.log(
                level="INFO",
                message=f"Memory read: node {node_ir.id} slot {slot}",
                source="MemoryStore",
                category="memory",
                action="read",
                metadata={
                    "node_id": node_ir.id,
                    "slot": slot,
                    "found": slot in context.memory,
                    "value": value,
                },
            )
            context.record_event(
                Event(
                    type="memory_read",
                    timestamp=datetime.now(),
                    node=node_ir.id,
                    data={"slot": slot, "found": slot in context.memory},
                )
            )

        if reads:
            node_reads = context.metadata.setdefault("memory_reads", {})
            node_reads[node_ir.id] = reads

        return reads

    def apply_post_execution(
        self,
        node_ir: NodeIR,
        context: ExecutionContext,
        node_output: Any,
    ) -> None:
        """
        Process ``"write"``, ``"update"``, and ``"clear"`` entries.

        Called **after** the node executes successfully.  ``"read"`` entries
        are silently skipped.

        For ``"write"`` and ``"update"`` operations the *node_output* value
        is used as the new memory value.
        """
        for slot, value_ir in node_ir.memory.items():
            op = self._extract_op(node_ir.id, slot, value_ir)

            if op == "read":
                continue

            if op == "write":
                self.write(context, slot, node_output)
                context.log(
                    level="INFO",
                    message=f"Memory write: node {node_ir.id} slot {slot}",
                    source="MemoryStore",
                    category="memory",
                    action="write",
                    metadata={
                        "node_id": node_ir.id,
                        "slot": slot,
                        "value": node_output,
                    },
                )
                context.record_event(
                    Event(
                        type="memory_write",
                        timestamp=datetime.now(),
                        node=node_ir.id,
                        data={"slot": slot, "op": "write"},
                    )
                )

            elif op == "update":
                self.update(context, slot, node_output)
                context.log(
                    level="INFO",
                    message=f"Memory update: node {node_ir.id} slot {slot}",
                    source="MemoryStore",
                    category="memory",
                    action="update",
                    metadata={
                        "node_id": node_ir.id,
                        "slot": slot,
                        "value": context.get_memory(slot),
                    },
                )
                context.record_event(
                    Event(
                        type="memory_update",
                        timestamp=datetime.now(),
                        node=node_ir.id,
                        data={"slot": slot, "op": "update"},
                    )
                )

            elif op == "clear":
                self.clear(context, slot)
                context.log(
                    level="INFO",
                    message=f"Memory clear: node {node_ir.id} slot {slot}",
                    source="MemoryStore",
                    category="memory",
                    action="clear",
                    metadata={
                        "node_id": node_ir.id,
                        "slot": slot,
                    },
                )
                context.record_event(
                    Event(
                        type="memory_clear",
                        timestamp=datetime.now(),
                        node=node_ir.id,
                        data={"slot": slot, "op": "clear"},
                    )
                )

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------

    def _extract_op(self, node_id: str, slot: str, value_ir: Any) -> str:
        """
        Extract and validate the operation name from a memory block entry.

        Expects a ``StringIR`` whose ``.value`` is one of
        ``{"read", "write", "update", "clear"}``.

        Raises:
            MemoryOperationError: If the entry is not a ``StringIR`` or
                contains an unknown operation name.
        """
        if not isinstance(value_ir, StringIR):
            raise MemoryOperationError(
                node_id,
                slot,
                f"expected StringIR with operation name, got {type(value_ir).__name__}",
            )
        op = value_ir.value.lower().strip()
        if op not in _VALID_OPS:
            raise MemoryOperationError(
                node_id,
                slot,
                f"unknown operation {op!r}; valid operations: {sorted(_VALID_OPS)}",
            )
        return op


__all__ = ["MemoryOperationError", "MemoryStore"]
