from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from ..communication.signer import CanonicalSigner
from .errors import ExecutionContractError


@dataclass(slots=True)
class ExecutionEnvelopeBuilder:
    signer: CanonicalSigner = field(default_factory=CanonicalSigner)
    delegation_mode: str = "permissive"
    telemetry: Any | None = None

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
        distributed_metadata: dict[str, Any] | None = None,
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
                "distributed": self._canonicalize_mapping(distributed_metadata or {}),
            },
            "instance_id": str(instance_id),
            "contract_version": "1.0",
            "source": "execution",
        }
        chorais_identity = (input_metadata or {}).get("chorais_identity") if isinstance((input_metadata or {}).get("chorais_identity"), dict) else {}
        chorais_identity_hash = str(chorais_identity.get("hash", "")) if isinstance(chorais_identity, dict) else ""
        is_strict = str(self.delegation_mode).lower() == "strict"
        logical_time = int((timing_metadata or {}).get("logical_time", 0) or 0)
        if is_strict and not chorais_identity_hash:
            self._emit_identity_delegation_failure(logical_time=logical_time, execution_id=str(execution_id))
            raise ExecutionContractError(
                code="E-SUT-DELEGATION-IDENTITY",
                message="strict delegation requires chorais identity hash",
            )
        if chorais_identity_hash:
            envelope["metadata"]["chorais_identity_hash"] = chorais_identity_hash
            envelope["metadata"]["chorais_identity"] = self._canonicalize_mapping(chorais_identity)
        chorais_replay = (input_metadata or {}).get("chorais_replay")
        if is_strict and not isinstance(chorais_replay, dict):
            self._emit_replay_delegation_failure(logical_time=logical_time, execution_id=str(execution_id))
            raise ExecutionContractError(
                code="E-SUT-DELEGATION-REPLAY",
                message="strict delegation requires chorais replay metadata",
            )
        if isinstance(chorais_replay, dict):
            envelope["metadata"]["chorais_replay"] = self._canonicalize_mapping(chorais_replay)
        chorais_provenance = (input_metadata or {}).get("chorais_provenance")
        if isinstance(chorais_provenance, dict):
            envelope["metadata"]["chorais_provenance"] = self._canonicalize_mapping(chorais_provenance)
        if chorais_identity_hash and self.telemetry is not None and hasattr(self.telemetry, "emit_delegation_success"):
            try:
                self.telemetry.emit_delegation_success(
                    operation="delegation.success",
                    logical_time=logical_time,
                    component="identity",
                    mode=self.delegation_mode,
                    execution_id=str(execution_id),
                    metadata={
                        "event": "identity.elevation",
                        "chorais_identity_hash": chorais_identity_hash,
                    },
                )
            except Exception:
                pass

        projection = self.canonical_projection(envelope)
        claim_hash = self.signer.canonical_hash(projection, apply_redaction=False)
        canonical_hash = chorais_identity_hash or claim_hash
        envelope["envelope_id"] = canonical_hash[:24]
        envelope["claim_hash"] = canonical_hash
        envelope["signature"] = canonical_hash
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
        expected_canonical = str(
            envelope.get("metadata", {}).get("chorais_identity_hash", expected_hash)
            if isinstance(envelope.get("metadata", {}), dict)
            else expected_hash
        )
        if str(envelope.get("claim_hash", "")) != expected_canonical:
            raise ExecutionContractError(
                code="E-SUT-EXEC-HASH-MISMATCH",
                message="execution envelope hash mismatch",
                details={"expected": expected_canonical, "provided": envelope.get("claim_hash", "")},
            )

        signature = str(envelope.get("signature", ""))
        if self._signature_required(envelope, local_instance_id=local_instance_id) and not signature:
            raise ExecutionContractError(
                code="E-SUT-EXEC-SIGNATURE-MISMATCH",
                message="execution envelope signature required but missing",
            )
        if signature and signature != expected_canonical:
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

    def _emit_identity_delegation_failure(self, *, logical_time: int, execution_id: str) -> None:
        if self.telemetry is None or not hasattr(self.telemetry, "emit_identity_delegation_failure"):
            return
        try:
            self.telemetry.emit_identity_delegation_failure(
                logical_time=int(logical_time),
                error="identity delegation missing chorais identity hash",
                metadata={"execution_id": execution_id, "mode": self.delegation_mode},
            )
        except Exception:
            return

    def _emit_replay_delegation_failure(self, *, logical_time: int, execution_id: str) -> None:
        if self.telemetry is None or not hasattr(self.telemetry, "emit_replay_delegation_failure"):
            return
        try:
            self.telemetry.emit_replay_delegation_failure(
                logical_time=int(logical_time),
                error="replay seal delegation missing chorais replay metadata",
                metadata={"execution_id": execution_id, "mode": self.delegation_mode},
            )
        except Exception:
            return


__all__ = ["ExecutionEnvelopeBuilder"]
