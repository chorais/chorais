from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from ..engine.communication.signer import CanonicalSigner


@dataclass(slots=True)
class PersonaScenaEnvelopeBuilder:
    signer: CanonicalSigner = field(default_factory=CanonicalSigner)

    def build(
        self,
        *,
        persona_id: str,
        scena_id: str,
        persona_metadata: dict[str, Any],
        scena_metadata: dict[str, Any],
        scena_transition_metadata: dict[str, Any],
        persona_memory_metadata: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        envelope = {
            "persona_id": str(persona_id),
            "scena_id": str(scena_id),
            "persona_metadata": self._canonicalize_mapping(persona_metadata),
            "scena_metadata": self._canonicalize_mapping(scena_metadata),
            "persona_memory_metadata": self._canonicalize_mapping(persona_memory_metadata or {}),
            "scena_transition_metadata": self._canonicalize_mapping(scena_transition_metadata),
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


__all__ = ["PersonaScenaEnvelopeBuilder"]
