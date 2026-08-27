from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .errors import IRSafetyError, IRVerificationError
from .safety import IRSafetyEnforcer
from .schema import IRSchema


@dataclass(slots=True)
class IRVerifier:
    safety: IRSafetyEnforcer = field(default_factory=IRSafetyEnforcer)

    def verify_contract(self, contract: IRSchema) -> None:
        try:
            if not contract.ir_hash:
                raise ValueError("missing ir_hash")
            self.safety.enforce_contract(contract)
        except IRSafetyError:
            raise
        except IRVerificationError:
            raise
        except Exception as exc:
            raise IRVerificationError(
                code="E-SUT-IR-VERIFY",
                message="ir contract verification failed",
                details={"error": str(exc), "ir_id": getattr(contract, "ir_id", "")},
            ) from exc

    def verify_execution_request(self, request: dict[str, Any]) -> None:
        if not isinstance(request, dict):
            raise IRVerificationError(
                code="E-SUT-IR-VERIFY-REQUEST",
                message="ir execution request must be a mapping",
            )
        ir_id = str(request.get("ir_id", "")).strip()
        if not ir_id:
            raise IRVerificationError(
                code="E-SUT-IR-VERIFY-REQUEST",
                message="ir_id is required for ir execution",
            )
        ir_type = str(request.get("ir_type", "")).strip()
        if not ir_type:
            raise IRVerificationError(
                code="E-SUT-IR-VERIFY-REQUEST",
                message="ir_type is required for ir execution",
            )
        metadata = request.get("metadata", {}) if isinstance(request.get("metadata", {}), dict) else {}
        self.safety._scan_tokens(metadata)


__all__ = ["IRVerifier"]
