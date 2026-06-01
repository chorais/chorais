from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from ..engine.communication.serializer import CanonicalSerializer
from ..engine.communication.signer import CanonicalSigner
from ..engine.telemetry.runtime import TelemetryRuntime
from .contracts import PersonaContract
from .errors import PersonaRegistryError
from .verification import PersonaVerifier


@dataclass(slots=True)
class PersonaRegistry:
    serializer: CanonicalSerializer = field(default_factory=CanonicalSerializer)
    signer: CanonicalSigner = field(default_factory=CanonicalSigner)
    verifier: PersonaVerifier = field(default_factory=PersonaVerifier)
    telemetry: TelemetryRuntime | None = None
    contracts: dict[str, PersonaContract] = field(default_factory=dict)

    def load_from_memory(self, definition: dict[str, Any]) -> PersonaContract:
        contract = PersonaContract.from_definition(definition)
        self.verifier.verify_contract(contract)
        existing = self.contracts.get(contract.persona_id)
        if existing is not None and existing.contract_hash != contract.contract_hash:
            raise PersonaRegistryError(
                code="E-SUT-PER-REGISTRY",
                message="persona registry hash mismatch",
                details={"persona_id": contract.persona_id},
            )
        self.contracts[contract.persona_id] = contract
        self._emit_load_event(contract, source="memory")
        return contract

    def load_from_disk(self, path: str | Path) -> PersonaContract:
        location = Path(path)
        if not location.exists():
            raise PersonaRegistryError(
                code="E-SUT-PER-REGISTRY",
                message="persona contract file does not exist",
                details={"path": str(location)},
            )
        try:
            definition = json.loads(location.read_text(encoding="utf-8"))
        except Exception as exc:
            raise PersonaRegistryError(
                code="E-SUT-PER-REGISTRY",
                message="persona contract file is malformed",
                details={"path": str(location)},
            ) from exc
        contract = self.load_from_memory(definition)
        self._emit_load_event(contract, source=str(location))
        return contract

    def lookup(self, persona_id: str) -> PersonaContract:
        contract = self.contracts.get(str(persona_id))
        if contract is None:
            raise PersonaRegistryError(
                code="E-SUT-PER-REGISTRY",
                message="persona_id is not registered",
                details={"persona_id": persona_id},
            )
        return contract

    def persona_hash(self, persona_id: str) -> str:
        return self.lookup(persona_id).contract_hash

    def _emit_load_event(self, contract: PersonaContract, *, source: str) -> None:
        if self.telemetry is None:
            return
        self.telemetry.emit_log(
            level="INFO",
            message="persona loaded",
            subsystem="telemetry",
            operation="persona_load",
            logical_time=0,
            metadata={
                "persona_id": contract.persona_id,
                "persona_version": contract.persona_version,
                "source": source,
                "visibility": {"mode": "public", "exported": True},
            },
            safety_metadata={"privacy_mode": "public"},
        )


__all__ = ["PersonaRegistry"]
