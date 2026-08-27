from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .envelopes import ScenaIREnvelopeBuilder
from .invocation_rules import ScenaToIRInvocationRules
from .return_rules import IRToScenaReturnRules
from .safety import ScenaIRSafety
from .validation import ScenaIRCompatibilityValidator
from .verification import ScenaIRVerification


@dataclass(slots=True)
class ScenaIRIntegrationRuntime:
    telemetry: Any | None = None
    validator: ScenaIRCompatibilityValidator = field(default_factory=ScenaIRCompatibilityValidator)
    invocation_rules: ScenaToIRInvocationRules = field(default_factory=ScenaToIRInvocationRules)
    return_rules: IRToScenaReturnRules = field(default_factory=IRToScenaReturnRules)
    safety: ScenaIRSafety = field(default_factory=ScenaIRSafety)
    verification: ScenaIRVerification = field(default_factory=ScenaIRVerification)
    envelope_builder: ScenaIREnvelopeBuilder = field(default_factory=ScenaIREnvelopeBuilder)

    def validate_scena_to_ir(
        self,
        *,
        scena_contract: Any,
        ir_contract: Any,
        ir_request: dict[str, Any],
        scena_metadata: dict[str, Any],
        transition_metadata: dict[str, Any],
    ) -> None:
        scena_id = str(getattr(scena_contract, "scena_id", ""))
        ir_id = str(getattr(ir_contract, "ir_id", ""))
        try:
            self.verification.verify_scena_to_ir_request(ir_request)
            self._emit_event("scena-ir verification passed", "scena_ir_verification", {"direction": "scena_to_ir", "scena_id": scena_id, "ir_id": ir_id})
            self.validator.validate_scena_ir_contracts(scena_contract=scena_contract, ir_contract=ir_contract)
            self._emit_event("scena-ir compatibility passed", "scena_ir_compatibility", {"direction": "scena_to_ir", "scena_id": scena_id, "ir_id": ir_id})
            self.invocation_rules.validate_invocation(
                scena_contract=scena_contract,
                ir_contract=ir_contract,
                ir_request=ir_request,
                scena_metadata=scena_metadata,
            )
            self.safety.enforce_scena_to_ir(transition_metadata=transition_metadata, ir_request=ir_request)
            self._emit_event("scena-ir safety passed", "scena_ir_safety", {"direction": "scena_to_ir", "scena_id": scena_id, "ir_id": ir_id})
            self.verification.verify_metadata(
                scena_metadata=scena_metadata,
                ir_metadata=dict(ir_request.get("metadata", {})) if isinstance(ir_request.get("metadata", {}), dict) else {},
            )
            self._emit_event("scena->ir invocation validated", "scena_ir_invoke_validate", {"scena_id": scena_id, "ir_id": ir_id})
        except Exception as exc:
            self._emit_event(
                "scena-ir integration failed",
                "scena_ir_error",
                {"direction": "scena_to_ir", "scena_id": scena_id, "ir_id": ir_id, "error": str(exc)},
            )
            raise

    def validate_ir_to_scena(
        self,
        *,
        ir_contract: Any,
        scena_contract: Any,
        scena_request: dict[str, Any],
        ir_metadata: dict[str, Any],
        ir_payload: dict[str, Any],
    ) -> None:
        scena_id = str(getattr(scena_contract, "scena_id", ""))
        ir_id = str(getattr(ir_contract, "ir_id", ""))
        try:
            self.verification.verify_ir_to_scena_request(scena_request)
            self._emit_event("scena-ir verification passed", "scena_ir_verification", {"direction": "ir_to_scena", "scena_id": scena_id, "ir_id": ir_id})
            self.validator.validate_scena_ir_contracts(scena_contract=scena_contract, ir_contract=ir_contract)
            self._emit_event("scena-ir compatibility passed", "scena_ir_compatibility", {"direction": "ir_to_scena", "scena_id": scena_id, "ir_id": ir_id})
            self.return_rules.validate_return(
                ir_contract=ir_contract,
                scena_contract=scena_contract,
                scena_request=scena_request,
                ir_metadata=ir_metadata,
            )
            self.safety.enforce_ir_to_scena(ir_payload=ir_payload, scena_request=scena_request)
            self._emit_event("scena-ir safety passed", "scena_ir_safety", {"direction": "ir_to_scena", "scena_id": scena_id, "ir_id": ir_id})
            self.verification.verify_metadata(
                scena_metadata=dict(scena_request.get("metadata", {})) if isinstance(scena_request.get("metadata", {}), dict) else {},
                ir_metadata=ir_metadata,
            )
            self._emit_event("ir->scena invocation validated", "ir_scena_return_validate", {"scena_id": scena_id, "ir_id": ir_id})
        except Exception as exc:
            self._emit_event(
                "scena-ir integration failed",
                "scena_ir_error",
                {"direction": "ir_to_scena", "scena_id": scena_id, "ir_id": ir_id, "error": str(exc)},
            )
            raise

    def build_envelope(
        self,
        *,
        scena_id: str,
        ir_id: str,
        scena_metadata: dict[str, Any],
        ir_metadata: dict[str, Any],
        scena_transition_metadata: dict[str, Any],
        ir_transform_metadata: dict[str, Any],
    ) -> dict[str, Any]:
        envelope = self.envelope_builder.build(
            scena_id=scena_id,
            ir_id=ir_id,
            scena_metadata=scena_metadata,
            ir_metadata=ir_metadata,
            scena_transition_metadata=scena_transition_metadata,
            ir_transform_metadata=ir_transform_metadata,
        )
        self.verification.verify_envelope(envelope)
        self._emit_event("scena-ir envelope built", "scena_ir_envelope", {"scena_id": scena_id, "ir_id": ir_id, "envelope_hash": str(envelope["envelope_hash"])})
        return envelope

    def set_telemetry(self, telemetry: Any | None) -> None:
        self.telemetry = telemetry

    def _emit_event(self, message: str, operation: str, metadata: dict[str, Any]) -> None:
        if self.telemetry is None:
            return
        payload = {**dict(metadata), "visibility": {"mode": "public", "exported": True}}
        emit_fn = getattr(self.telemetry, "emit_scena_ir_event", None)
        if callable(emit_fn):
            emit_fn(message=message, operation=operation, logical_time=0, metadata=payload)
            return
        self.telemetry.emit_log(
            level="INFO",
            message=message,
            subsystem="execution",
            operation=operation,
            logical_time=0,
            metadata=payload,
            safety_metadata={"privacy_mode": "public"},
        )


__all__ = ["ScenaIRIntegrationRuntime"]
