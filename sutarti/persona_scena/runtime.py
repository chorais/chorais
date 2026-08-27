from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .envelopes import PersonaScenaEnvelopeBuilder
from .invocation_rules import PersonaToScenaInvocationRules
from .return_rules import ScenaToPersonaReturnRules
from .safety import PersonaScenaSafety
from .validation import PersonaScenaCompatibilityValidator
from .verification import PersonaScenaVerification


@dataclass(slots=True)
class PersonaScenaIntegrationRuntime:
    telemetry: Any | None = None
    validator: PersonaScenaCompatibilityValidator = field(default_factory=PersonaScenaCompatibilityValidator)
    invocation_rules: PersonaToScenaInvocationRules = field(default_factory=PersonaToScenaInvocationRules)
    return_rules: ScenaToPersonaReturnRules = field(default_factory=ScenaToPersonaReturnRules)
    safety: PersonaScenaSafety = field(default_factory=PersonaScenaSafety)
    verification: PersonaScenaVerification = field(default_factory=PersonaScenaVerification)
    envelope_builder: PersonaScenaEnvelopeBuilder = field(default_factory=PersonaScenaEnvelopeBuilder)

    def validate_persona_to_scena(
        self,
        *,
        persona_contract: Any,
        scena_contract: Any,
        scena_request: dict[str, Any],
        persona_metadata: dict[str, Any],
        memory_context: dict[str, Any],
    ) -> None:
        persona_id = str(getattr(persona_contract, "persona_id", ""))
        scena_id = str(getattr(scena_contract, "scena_id", ""))
        try:
            self.verification.verify_persona_to_scena_request(scena_request)
            self._emit_event(
                message="persona-scena verification passed",
                operation="persona_scena_verification",
                metadata={
                    "direction": "persona_to_scena",
                    "persona_id": persona_id,
                    "scena_id": scena_id,
                    "visibility": {"mode": "public", "exported": True},
                },
            )
            self.validator.validate_persona_scena_contracts(persona_contract=persona_contract, scena_contract=scena_contract)
            self._emit_event(
                message="persona-scena compatibility passed",
                operation="persona_scena_compatibility",
                metadata={
                    "direction": "persona_to_scena",
                    "persona_id": persona_id,
                    "scena_id": scena_id,
                    "visibility": {"mode": "public", "exported": True},
                },
            )
            self.invocation_rules.validate_invocation(
                persona_contract=persona_contract,
                scena_contract=scena_contract,
                scena_request=scena_request,
                persona_metadata=persona_metadata,
            )
            self.safety.enforce_persona_to_scena(memory_context=memory_context, scena_request=scena_request)
            self._emit_event(
                message="persona-scena safety passed",
                operation="persona_scena_safety",
                metadata={
                    "direction": "persona_to_scena",
                    "persona_id": persona_id,
                    "scena_id": scena_id,
                    "visibility": {"mode": "public", "exported": True},
                },
            )
            self.verification.verify_metadata(
                persona_metadata=persona_metadata,
                scena_metadata=dict(scena_request.get("metadata", {})) if isinstance(scena_request.get("metadata", {}), dict) else {},
            )
            self._emit_event(
                message="persona->scena invocation validated",
                operation="persona_scena_invoke_validate",
                metadata={
                    "persona_id": persona_id,
                    "scena_id": scena_id,
                    "visibility": {"mode": "public", "exported": True},
                },
            )
        except Exception as exc:
            self._emit_event(
                message="persona-scena integration failed",
                operation="persona_scena_error",
                metadata={
                    "direction": "persona_to_scena",
                    "persona_id": persona_id,
                    "scena_id": scena_id,
                    "error": str(exc),
                    "visibility": {"mode": "public", "exported": True},
                },
            )
            raise

    def validate_scena_to_persona(
        self,
        *,
        scena_contract: Any,
        persona_contract: Any,
        persona_request: dict[str, Any],
        scena_metadata: dict[str, Any],
        transition_metadata: dict[str, Any],
    ) -> None:
        persona_id = str(getattr(persona_contract, "persona_id", ""))
        scena_id = str(getattr(scena_contract, "scena_id", ""))
        try:
            self.verification.verify_scena_to_persona_request(persona_request)
            self._emit_event(
                message="persona-scena verification passed",
                operation="persona_scena_verification",
                metadata={
                    "direction": "scena_to_persona",
                    "persona_id": persona_id,
                    "scena_id": scena_id,
                    "visibility": {"mode": "public", "exported": True},
                },
            )
            self.validator.validate_persona_scena_contracts(persona_contract=persona_contract, scena_contract=scena_contract)
            self._emit_event(
                message="persona-scena compatibility passed",
                operation="persona_scena_compatibility",
                metadata={
                    "direction": "scena_to_persona",
                    "persona_id": persona_id,
                    "scena_id": scena_id,
                    "visibility": {"mode": "public", "exported": True},
                },
            )
            self.return_rules.validate_return(
                scena_contract=scena_contract,
                persona_contract=persona_contract,
                persona_request=persona_request,
                scena_metadata=scena_metadata,
            )
            self.safety.enforce_scena_to_persona(
                transition_metadata=transition_metadata,
                persona_request=persona_request,
            )
            self._emit_event(
                message="persona-scena safety passed",
                operation="persona_scena_safety",
                metadata={
                    "direction": "scena_to_persona",
                    "persona_id": persona_id,
                    "scena_id": scena_id,
                    "visibility": {"mode": "public", "exported": True},
                },
            )
            self.verification.verify_metadata(
                persona_metadata=dict(persona_request.get("metadata", {})) if isinstance(persona_request.get("metadata", {}), dict) else {},
                scena_metadata=scena_metadata,
            )
            self._emit_event(
                message="scena->persona invocation validated",
                operation="scena_persona_return_validate",
                metadata={
                    "scena_id": scena_id,
                    "persona_id": persona_id,
                    "visibility": {"mode": "public", "exported": True},
                },
            )
        except Exception as exc:
            self._emit_event(
                message="persona-scena integration failed",
                operation="persona_scena_error",
                metadata={
                    "direction": "scena_to_persona",
                    "persona_id": persona_id,
                    "scena_id": scena_id,
                    "error": str(exc),
                    "visibility": {"mode": "public", "exported": True},
                },
            )
            raise

    def build_envelope(
        self,
        *,
        persona_id: str,
        scena_id: str,
        persona_metadata: dict[str, Any],
        scena_metadata: dict[str, Any],
        scena_transition_metadata: dict[str, Any],
        persona_memory_metadata: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        envelope = self.envelope_builder.build(
            persona_id=persona_id,
            scena_id=scena_id,
            persona_metadata=persona_metadata,
            scena_metadata=scena_metadata,
            scena_transition_metadata=scena_transition_metadata,
            persona_memory_metadata=persona_memory_metadata,
        )
        self.verification.verify_envelope(envelope)
        self._emit_event(
            message="persona-scena verification passed",
            operation="persona_scena_verification",
            metadata={
                "direction": "envelope",
                "persona_id": str(persona_id),
                "scena_id": str(scena_id),
                "visibility": {"mode": "public", "exported": True},
            },
        )
        self._emit_event(
            message="persona-scena envelope built",
            operation="persona_scena_envelope",
            metadata={
                "persona_id": str(persona_id),
                "scena_id": str(scena_id),
                "envelope_hash": str(envelope["envelope_hash"]),
                "visibility": {"mode": "public", "exported": True},
            },
        )
        return envelope

    def set_telemetry(self, telemetry: Any | None) -> None:
        self.telemetry = telemetry

    def _emit_event(self, *, message: str, operation: str, metadata: dict[str, Any]) -> None:
        if self.telemetry is None:
            return
        emit_fn = getattr(self.telemetry, "emit_persona_scena_event", None)
        if callable(emit_fn):
            emit_fn(
                message=message,
                operation=operation,
                logical_time=0,
                metadata=metadata,
            )
            return
        self.telemetry.emit_log(
            level="INFO",
            message=message,
            subsystem="execution",
            operation=operation,
            logical_time=0,
            metadata=metadata,
            safety_metadata={"privacy_mode": "public"},
        )


__all__ = ["PersonaScenaIntegrationRuntime"]
