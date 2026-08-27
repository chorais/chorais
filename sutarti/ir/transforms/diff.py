from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from ...engine.communication.signer import CanonicalSigner
from ..schema import IRSchema


@dataclass(frozen=True, slots=True)
class IRDiffEnvelope:
    ir_id: str
    before_hash: str
    after_hash: str
    structural_added_nodes: tuple[str, ...]
    structural_removed_nodes: tuple[str, ...]
    semantic_changed_types: tuple[str, ...]
    metadata_changed_keys: tuple[str, ...]
    payload_changed_keys: tuple[str, ...]
    diff_hash: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "ir_id": self.ir_id,
            "before_hash": self.before_hash,
            "after_hash": self.after_hash,
            "structural_added_nodes": list(self.structural_added_nodes),
            "structural_removed_nodes": list(self.structural_removed_nodes),
            "semantic_changed_types": list(self.semantic_changed_types),
            "metadata_changed_keys": list(self.metadata_changed_keys),
            "payload_changed_keys": list(self.payload_changed_keys),
            "diff_hash": self.diff_hash,
        }


@dataclass(slots=True)
class IRDiffEngine:
    telemetry: Any | None = None
    signer: CanonicalSigner = field(default_factory=CanonicalSigner)

    def diff_contracts(self, before: IRSchema, after: IRSchema) -> IRDiffEnvelope:
        before_nodes = {node.node_id for node in before.ir_nodes}
        after_nodes = {node.node_id for node in after.ir_nodes}
        added_nodes = tuple(sorted(after_nodes - before_nodes))
        removed_nodes = tuple(sorted(before_nodes - after_nodes))

        semantic_changed_types: tuple[str, ...]
        if before.ir_type != after.ir_type:
            semantic_changed_types = tuple(sorted({before.ir_type, after.ir_type}))
        else:
            semantic_changed_types = tuple()

        before_meta = before.ir_metadata.canonical_projection()
        after_meta = after.ir_metadata.canonical_projection()
        metadata_keys = set(before_meta.keys()) | set(after_meta.keys())
        metadata_changed = tuple(sorted(key for key in metadata_keys if before_meta.get(key) != after_meta.get(key)))

        before_payload = dict(before.ir_payload)
        after_payload = dict(after.ir_payload)
        payload_keys = set(before_payload.keys()) | set(after_payload.keys())
        payload_changed = tuple(sorted(key for key in payload_keys if before_payload.get(key) != after_payload.get(key)))

        payload = {
            "ir_id": after.ir_id,
            "before_hash": before.ir_hash,
            "after_hash": after.ir_hash,
            "structural_added_nodes": list(added_nodes),
            "structural_removed_nodes": list(removed_nodes),
            "semantic_changed_types": list(semantic_changed_types),
            "metadata_changed_keys": list(metadata_changed),
            "payload_changed_keys": list(payload_changed),
        }
        diff_hash = self.signer.canonical_hash(payload, apply_redaction=False)
        envelope = IRDiffEnvelope(
            ir_id=after.ir_id,
            before_hash=before.ir_hash,
            after_hash=after.ir_hash,
            structural_added_nodes=added_nodes,
            structural_removed_nodes=removed_nodes,
            semantic_changed_types=semantic_changed_types,
            metadata_changed_keys=metadata_changed,
            payload_changed_keys=payload_changed,
            diff_hash=diff_hash,
        )
        self._emit_event(envelope)
        return envelope

    def _emit_event(self, envelope: IRDiffEnvelope) -> None:
        if self.telemetry is None:
            return
        self.telemetry.emit_ir_event(
            message="ir diff computed",
            operation="ir_diff",
            logical_time=0,
            metadata={
                "ir_id": envelope.ir_id,
                "before_hash": envelope.before_hash,
                "after_hash": envelope.after_hash,
                "diff_hash": envelope.diff_hash,
                "visibility": {"mode": "public", "exported": True},
            },
        )


__all__ = ["IRDiffEngine", "IRDiffEnvelope"]
