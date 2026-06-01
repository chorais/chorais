from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from ..engine.telemetry.runtime import TelemetryRuntime
from .contracts import ScenaContract
from .errors import ScenaRegistryError
from .verification import ScenaVerifier


@dataclass(slots=True)
class ScenaRegistry:
    verifier: ScenaVerifier = field(default_factory=ScenaVerifier)
    telemetry: TelemetryRuntime | None = None
    contracts: dict[str, ScenaContract] = field(default_factory=dict)

    def load_from_memory(self, definition: dict[str, Any]) -> ScenaContract:
        contract = ScenaContract.from_definition(definition)
        self.verifier.verify_contract(contract)
        existing = self.contracts.get(contract.scena_id)
        if existing is not None and existing.scena_hash != contract.scena_hash:
            raise ScenaRegistryError(
                code="E-SUT-SCENA-REGISTRY",
                message="scena registry hash mismatch",
                details={"scena_id": contract.scena_id},
            )
        self.contracts[contract.scena_id] = contract
        self._emit_load_event(contract, source="memory")
        return contract

    def load_from_disk(self, path: str | Path) -> ScenaContract:
        location = Path(path)
        if not location.exists():
            raise ScenaRegistryError(
                code="E-SUT-SCENA-REGISTRY",
                message="scena contract file does not exist",
                details={"path": str(location)},
            )
        try:
            definition = json.loads(location.read_text(encoding="utf-8"))
        except Exception as exc:
            raise ScenaRegistryError(
                code="E-SUT-SCENA-REGISTRY",
                message="scena contract file is malformed",
                details={"path": str(location)},
            ) from exc
        contract = self.load_from_memory(definition)
        self._emit_load_event(contract, source=str(location))
        return contract

    def lookup(self, scena_id: str) -> ScenaContract:
        contract = self.contracts.get(str(scena_id))
        if contract is None:
            raise ScenaRegistryError(
                code="E-SUT-SCENA-REGISTRY",
                message="scena_id is not registered",
                details={"scena_id": scena_id},
            )
        return contract

    def scena_hash(self, scena_id: str) -> str:
        return self.lookup(scena_id).scena_hash

    def _emit_load_event(self, contract: ScenaContract, *, source: str) -> None:
        if self.telemetry is None:
            return
        self.telemetry.emit_log(
            level="INFO",
            message="scena loaded",
            subsystem="execution",
            operation="scena_load",
            logical_time=0,
            metadata={
                "scena_id": contract.scena_id,
                "scena_version": contract.scena_version,
                "source": source,
                "visibility": {"mode": "public", "exported": True},
            },
            safety_metadata={"privacy_mode": "public"},
        )


__all__ = ["ScenaRegistry"]
