from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from ..engine.telemetry.runtime import TelemetryRuntime
from .errors import IRRegistryError
from .schema import IRSchema
from .transforms import IRTransformRuntime
from .verification import IRVerifier


@dataclass(slots=True)
class IRRegistry:
    verifier: IRVerifier = field(default_factory=IRVerifier)
    telemetry: TelemetryRuntime | None = None
    transformer: IRTransformRuntime = field(default_factory=IRTransformRuntime)
    contracts: dict[str, IRSchema] = field(default_factory=dict)

    def __post_init__(self) -> None:
        self.transformer.set_telemetry(self.telemetry)

    def load_from_memory(self, definition: dict[str, Any]) -> IRSchema:
        contract, transform_report = self.transformer.apply_to_definition(definition)
        self.verifier.verify_contract(contract)
        existing = self.contracts.get(contract.ir_id)
        if existing is not None and existing.ir_hash != contract.ir_hash:
            raise IRRegistryError(
                code="E-SUT-IR-REGISTRY",
                message="ir registry hash mismatch",
                details={"ir_id": contract.ir_id},
            )
        self.contracts[contract.ir_id] = contract
        self._emit_load_event(contract, source="memory", transform_report=transform_report.to_dict())
        return contract

    def update_from_memory(self, definition: dict[str, Any]) -> IRSchema:
        contract = self.load_from_memory(definition)
        self._emit_load_event(
            contract,
            source="memory.update",
            transform_report={
                "ir_id": contract.ir_id,
                "after_hash": contract.ir_hash,
            },
        )
        return contract

    def load_from_disk(self, path: str | Path) -> IRSchema:
        location = Path(path)
        if not location.exists():
            raise IRRegistryError(
                code="E-SUT-IR-REGISTRY",
                message="ir contract file does not exist",
                details={"path": str(location)},
            )
        try:
            definition = json.loads(location.read_text(encoding="utf-8"))
        except Exception as exc:
            raise IRRegistryError(
                code="E-SUT-IR-REGISTRY",
                message="ir contract file is malformed",
                details={"path": str(location)},
            ) from exc
        contract = self.load_from_memory(definition)
        self._emit_load_event(contract, source=str(location), transform_report={"ir_id": contract.ir_id, "after_hash": contract.ir_hash})
        return contract

    def lookup(self, ir_id: str) -> IRSchema:
        contract = self.contracts.get(str(ir_id))
        if contract is None:
            raise IRRegistryError(
                code="E-SUT-IR-REGISTRY",
                message="ir_id is not registered",
                details={"ir_id": ir_id},
            )
        return contract

    def ir_hash(self, ir_id: str) -> str:
        return self.lookup(ir_id).ir_hash

    def _emit_load_event(self, contract: IRSchema, *, source: str, transform_report: dict[str, Any] | None = None) -> None:
        if self.telemetry is None:
            return
        metadata = {
            "ir_id": contract.ir_id,
            "ir_version": contract.ir_version,
            "ir_type": contract.ir_type,
            "source": source,
            "visibility": {"mode": "public", "exported": True},
        }
        if transform_report is not None:
            metadata["transform"] = dict(transform_report)
        self.telemetry.emit_ir_event(
            message="ir loaded",
            operation="ir_load",
            logical_time=0,
            metadata=metadata,
        )


__all__ = ["IRRegistry"]
