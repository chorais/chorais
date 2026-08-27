from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from ..engine.communication.signer import CanonicalSigner


@dataclass(slots=True)
class ScenaIREnvelopeBuilder:
    signer: CanonicalSigner = field(default_factory=CanonicalSigner)

    def build(
        self,
        *,
        scena_id: str,
        ir_id: str,
        scena_metadata: dict[str, Any],
        ir_metadata: dict[str, Any],
        scena_transition_metadata: dict[str, Any],
        ir_transform_metadata: dict[str, Any],
    ) -> dict[str, Any]:
        envelope = {
            "scena_id": str(scena_id),
            "ir_id": str(ir_id),
            "scena_metadata": self._canonicalize_mapping(scena_metadata),
            "ir_metadata": self._canonicalize_mapping(ir_metadata),
            "scena_transition_metadata": self._canonicalize_mapping(scena_transition_metadata),
            "ir_transform_metadata": self._canonicalize_mapping(ir_transform_metadata),
        }
        envelope_hash = self.signer.canonical_hash(envelope, apply_redaction=False)
        return {**envelope, "envelope_hash": envelope_hash}

    def _canonicalize_mapping(self, mapping: dict[str, Any]) -> dict[str, Any]:
        canonical: dict[str, Any] = {}
        for key in sorted(mapping.keys(), key=lambda item: str(item)):
            value = mapping[key]
            if isinstance(value, dict):
                canonical[str(key)] = self._canonicalize_mapping(value)
            elif isinstance(value, list):
                canonical[str(key)] = [self._canonicalize_list_value(item) for item in value]
            else:
                canonical[str(key)] = value
        return canonical

    def _canonicalize_list_value(self, value: Any) -> Any:
        if isinstance(value, dict):
            return self._canonicalize_mapping(value)
        if isinstance(value, list):
            return [self._canonicalize_list_value(item) for item in value]
        return value


__all__ = ["ScenaIREnvelopeBuilder"]
