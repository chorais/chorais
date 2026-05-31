from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from ..communication.signer import CanonicalSigner
from .errors import ExecutionContractError


@dataclass(slots=True)
class ExecutionEnvelopeBuilder:
    signer: CanonicalSigner = field(default_factory=CanonicalSigner)

    def build(
        self,
        payload: Any,
        *,
        execution_id: str,
        step_id: str,
        step_version: str,
        lineage: dict[str, Any],
        input_metadata: dict[str, Any] | None = None,
        output_metadata: dict[str, Any] | None = None,
        safety_metadata: dict[str, Any] | None = None,
        timing_metadata: dict[str, Any] | None = None,
        retry_metadata: dict[str, Any] | None = None,
        instance_id: str = "local",
        envelope_version: str = "1.0",
    ) -> dict[str, Any]:
        if not isinstance(payload, dict):
            raise ExecutionContractError(
                code="E-SUT-EXEC-ENVELOPE-MALFORMED",
                message="execution payload must be a mapping",
            )
        if not isinstance(lineage, dict):
            raise ExecutionContractError(
                code="E-SUT-EXEC-LINEAGE-MISSING",
                message="lineage metadata must be a mapping",
            )

        envelope = {
            "envelope_version": str(envelope_version),
            "execution_id": str(execution_id),
            "step_id": str(step_id),
            "step_version": str(step_version),
            "input_metadata": self._canonicalize_mapping(input_metadata or {}),
            "output_metadata": self._canonicalize_mapping(output_metadata or {}),
            "lineage_metadata": self._canonicalize_mapping(lineage),
            "safety_metadata": self._canonicalize_mapping(safety_metadata or {}),
            "timing_metadata": self._canonicalize_mapping(timing_metadata or {}),
            "retry_metadata": self._canonicalize_mapping(retry_metadata or {}),
            "payload": self._canonicalize_mapping(payload),
            "metadata": {
                "visibility": {
                    "mode": "private",
                    "exported": False,
                },
            },
            "instance_id": str(instance_id),
            "contract_version": "1.0",
            "source": "execution",
        }
        projection = self.canonical_projection(envelope)
        claim_hash = self.signer.canonical_hash(projection, apply_redaction=False)
        envelope["envelope_id"] = claim_hash[:24]
        envelope["claim_hash"] = claim_hash
        envelope["signature"] = claim_hash
        return self._canonicalize_mapping(envelope)

    def verify(self, envelope: dict[str, Any], *, local_instance_id: str) -> None:
        required = (
            "envelope_id",
            "envelope_version",
            "execution_id",
            "step_id",
            "step_version",
            "input_metadata",
            "output_metadata",
            "lineage_metadata",
            "safety_metadata",
            "timing_metadata",
            "retry_metadata",
            "payload",
            "metadata",
            "instance_id",
            "claim_hash",
            "signature",
        )
        missing = [key for key in required if key not in envelope]
        if missing:
            raise ExecutionContractError(
                code="E-SUT-EXEC-ENVELOPE-MALFORMED",
                message="execution envelope is missing required fields",
                details={"missing": missing},
            )

        projection = self.canonical_projection(envelope)
        expected_hash = self.signer.canonical_hash(projection, apply_redaction=False)
        if str(envelope.get("claim_hash", "")) != expected_hash:
            raise ExecutionContractError(
                code="E-SUT-EXEC-HASH-MISMATCH",
                message="execution envelope hash mismatch",
                details={"expected": expected_hash, "provided": envelope.get("claim_hash", "")},
            )

        signature = str(envelope.get("signature", ""))
        if self._signature_required(envelope, local_instance_id=local_instance_id) and not signature:
            raise ExecutionContractError(
                code="E-SUT-EXEC-SIGNATURE-MISMATCH",
                message="execution envelope signature required but missing",
            )
        if signature and signature != expected_hash:
            raise ExecutionContractError(
                code="E-SUT-EXEC-SIGNATURE-MISMATCH",
                message="execution envelope signature mismatch",
            )

    def canonical_projection(self, envelope: dict[str, Any]) -> dict[str, Any]:
        projection: dict[str, Any] = {}
        for key in sorted(envelope.keys()):
            if key in {"claim_hash", "signature", "envelope_id"}:
                continue
            value = envelope[key]
            if isinstance(value, dict):
                projection[key] = self._canonicalize_mapping(value)
            elif isinstance(value, list):
                projection[key] = [self._canonicalize_mapping(item) if isinstance(item, dict) else item for item in value]
            else:
                projection[key] = value
        return projection

    def _canonicalize_mapping(self, value: dict[str, Any]) -> dict[str, Any]:
        output: dict[str, Any] = {}
        for key in sorted(value.keys()):
            item = value[key]
            if isinstance(item, dict):
                output[str(key)] = self._canonicalize_mapping(item)
            elif isinstance(item, list):
                output[str(key)] = [self._canonicalize_mapping(v) if isinstance(v, dict) else v for v in item]
            else:
                output[str(key)] = item
        return output

    def _signature_required(self, envelope: dict[str, Any], *, local_instance_id: str) -> bool:
        metadata = envelope.get("metadata", {})
        visibility = metadata.get("visibility", {}) if isinstance(metadata, dict) else {}
        mode = visibility.get("mode", "private") if isinstance(visibility, dict) else "private"
        instance_id = str(envelope.get("instance_id", local_instance_id))
        return mode != "private" or instance_id != local_instance_id


__all__ = ["ExecutionEnvelopeBuilder"]
