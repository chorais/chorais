from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .contracts import PersonaContract
from .errors import PersonaSafetyError, PersonaVerificationError
from .safety import PersonaSafetyEnforcer


@dataclass(slots=True)
class PersonaVerifier:
    safety: PersonaSafetyEnforcer = field(default_factory=PersonaSafetyEnforcer)

    def verify_contract(self, contract: PersonaContract) -> None:
        try:
            if not contract.contract_hash:
                raise ValueError("missing contract_hash")
            self.safety.enforce_contract(contract)
        except PersonaSafetyError:
            raise
        except PersonaVerificationError:
            raise
        except Exception as exc:
            raise PersonaVerificationError(
                code="E-SUT-PER-VERIFY",
                message="persona contract verification failed",
                details={"error": str(exc), "persona_id": getattr(contract, 'persona_id', '')},
            ) from exc

    def verify_execution_request(self, request: dict[str, Any]) -> None:
        if not isinstance(request, dict):
            raise PersonaVerificationError(
                code="E-SUT-PER-VERIFY-REQUEST",
                message="persona execution request must be a mapping",
            )
        persona_id = str(request.get("persona_id", "")).strip()
        if not persona_id:
            raise PersonaVerificationError(
                code="E-SUT-PER-VERIFY-REQUEST",
                message="persona_id is required for persona execution",
            )
        steps = request.get("steps")
        if not isinstance(steps, list) or not steps:
            raise PersonaVerificationError(
                code="E-SUT-PER-VERIFY-REQUEST",
                message="persona execution requires non-empty steps list",
            )
        metadata = request.get("metadata", {}) if isinstance(request.get("metadata", {}), dict) else {}
        self.safety._enforce_metadata_safety(metadata)


__all__ = ["PersonaVerifier"]
