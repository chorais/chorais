from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .contracts import ScenaContract
from .errors import ScenaSafetyError, ScenaVerificationError
from .safety import ScenaSafetyEnforcer


@dataclass(slots=True)
class ScenaVerifier:
    safety: ScenaSafetyEnforcer = field(default_factory=ScenaSafetyEnforcer)

    def verify_contract(self, contract: ScenaContract) -> None:
        try:
            if not contract.scena_hash:
                raise ValueError("missing scena_hash")
            self.safety.enforce_contract(contract)
        except ScenaSafetyError:
            raise
        except ScenaVerificationError:
            raise
        except Exception as exc:
            raise ScenaVerificationError(
                code="E-SUT-SCENA-VERIFY",
                message="scena contract verification failed",
                details={"error": str(exc), "scena_id": getattr(contract, "scena_id", "")},
            ) from exc

    def verify_execution_request(self, request: dict[str, Any]) -> None:
        if not isinstance(request, dict):
            raise ScenaVerificationError(
                code="E-SUT-SCENA-VERIFY-REQUEST",
                message="scena execution request must be a mapping",
            )
        scena_id = str(request.get("scena_id", "")).strip()
        if not scena_id:
            raise ScenaVerificationError(
                code="E-SUT-SCENA-VERIFY-REQUEST",
                message="scena_id is required for scena execution",
            )
        metadata = request.get("metadata", {}) if isinstance(request.get("metadata", {}), dict) else {}
        self.safety._scan_tokens(metadata)


__all__ = ["ScenaVerifier"]
