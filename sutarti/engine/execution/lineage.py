from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from ..communication.signer import CanonicalSigner
from .errors import ExecutionContractError


@dataclass(slots=True)
class LineageBuilder:
    records: list[dict[str, Any]] = field(default_factory=list)
    signer: CanonicalSigner = field(default_factory=CanonicalSigner)

    def build(
        self,
        payload: Any,
        *,
        execution_id: str,
        logical_time: int,
        source_instance: str,
    ) -> dict[str, Any]:
        if not isinstance(payload, dict):
            raise ExecutionContractError(
                code="E-SUT-EXEC-LINEAGE-METADATA",
                message="lineage payload must be a mapping",
            )
        steps = payload.get("steps", [])
        if not isinstance(steps, list):
            raise ExecutionContractError(
                code="E-SUT-EXEC-LINEAGE-METADATA",
                message="lineage steps must be a list",
            )

        lineage_records: list[dict[str, Any]] = []
        for index, step in enumerate(steps):
            if not isinstance(step, dict):
                raise ExecutionContractError(
                    code="E-SUT-EXEC-LINEAGE-METADATA",
                    message="lineage step must be a mapping",
                )
            step_id = str(step.get("step_id", "")).strip()
            if not step_id:
                raise ExecutionContractError(
                    code="E-SUT-EXEC-LINEAGE-METADATA",
                    message="step_id is required in lineage",
                    details={"index": index},
                )
            step_version = str(step.get("step_version", "1.0.0"))
            parents = sorted(str(item) for item in step.get("depends_on", [])) if isinstance(step.get("depends_on", []), list) else []
            record_projection = {
                "execution_id": execution_id,
                "step_id": step_id,
                "step_version": step_version,
                "index": index,
                "parents": parents,
                "logical_time": logical_time,
            }
            lineage_records.append(
                {
                    "lineage_id": self.signer.canonical_hash(record_projection, apply_redaction=False),
                    **record_projection,
                    "provenance": {
                        "source_instance": source_instance,
                        "source_component": "execution",
                    },
                }
            )

        chain_projection = {
            "execution_id": execution_id,
            "logical_time": logical_time,
            "records": lineage_records,
        }
        chain_hash = self.signer.canonical_hash(chain_projection, apply_redaction=False)
        lineage = {
            "execution_id": execution_id,
            "logical_time": logical_time,
            "records": lineage_records,
            "chain_hash": chain_hash,
        }
        self.records.append(lineage)
        return lineage

    def verify(self, lineage: dict[str, Any]) -> None:
        if not isinstance(lineage, dict):
            raise ExecutionContractError(
                code="E-SUT-EXEC-LINEAGE-METADATA",
                message="lineage must be a mapping",
            )
        records = lineage.get("records")
        if not isinstance(records, list) or not records:
            raise ExecutionContractError(
                code="E-SUT-EXEC-LINEAGE-MISSING",
                message="lineage records are missing",
            )
        expected_projection = {
            "execution_id": str(lineage.get("execution_id", "")),
            "logical_time": int(lineage.get("logical_time", 0)),
            "records": records,
        }
        expected_chain_hash = self.signer.canonical_hash(expected_projection, apply_redaction=False)
        if str(lineage.get("chain_hash", "")) != expected_chain_hash:
            raise ExecutionContractError(
                code="E-SUT-EXEC-LINEAGE-TAMPERED",
                message="lineage chain hash mismatch",
                details={"expected": expected_chain_hash, "provided": lineage.get("chain_hash", "")},
            )


__all__ = ["LineageBuilder"]
