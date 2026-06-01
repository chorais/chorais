from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .contracts import PersonaContract
from .errors import PersonaSafetyError


@dataclass(slots=True)
class PersonaSafetyEnforcer:
    forbidden_metadata_tokens: tuple[str, ...] = ("secret", "token", "password", "private", "signature", "claim_hash")
    required_capability: str = "execute"

    def enforce_contract(self, contract: PersonaContract) -> None:
        if self.required_capability not in contract.capabilities:
            raise PersonaSafetyError(
                code="E-SUT-PER-SAFETY-CONTRACT",
                message="persona is missing execute capability",
                details={"persona_id": contract.persona_id},
            )
        self._enforce_metadata_safety(contract.canonical_projection().get("metadata", {}))
        if "unsafe_execution" in contract.safety_rules:
            raise PersonaSafetyError(
                code="E-SUT-PER-SAFETY-CONTRACT",
                message="persona contains forbidden safety rule",
                details={"persona_id": contract.persona_id},
            )

    def enforce_execution_request(self, contract: PersonaContract, request: dict[str, Any]) -> None:
        if not isinstance(request, dict):
            raise PersonaSafetyError(
                code="E-SUT-PER-SAFETY-REQUEST",
                message="persona execution request must be a mapping",
            )
        persona_id = str(request.get("persona_id", ""))
        if persona_id != contract.persona_id:
            raise PersonaSafetyError(
                code="E-SUT-PER-SAFETY-IDENTITY",
                message="persona execution request identity mismatch",
                details={"expected": contract.persona_id, "provided": persona_id},
            )
        requested_version = str(request.get("persona_version", contract.persona_version))
        if requested_version != contract.persona_version:
            raise PersonaSafetyError(
                code="E-SUT-PER-SAFETY-VERSION",
                message="persona execution request version mismatch",
                details={"expected": contract.persona_version, "provided": requested_version},
            )
        requested_capability = str(request.get("required_capability", self.required_capability))
        if requested_capability not in contract.capabilities:
            raise PersonaSafetyError(
                code="E-SUT-PER-SAFETY-CAPABILITY",
                message="persona capability constraint rejected",
                details={"required_capability": requested_capability},
            )
        metadata = request.get("metadata", {}) if isinstance(request.get("metadata", {}), dict) else {}
        self._enforce_metadata_safety(metadata)

    def _enforce_metadata_safety(self, metadata: dict[str, Any]) -> None:
        if not isinstance(metadata, dict):
            raise PersonaSafetyError(
                code="E-SUT-PER-SAFETY-METADATA",
                message="persona metadata must be a mapping",
            )
        visibility = metadata.get("visibility", {}) if isinstance(metadata.get("visibility", {}), dict) else {}
        mode = str(visibility.get("mode", "public"))
        exported = bool(visibility.get("exported", True))
        if mode not in {"public", "explicit_export"} or not exported:
            raise PersonaSafetyError(
                code="E-SUT-PER-SAFETY-PRIVACY",
                message="persona metadata violates privacy/export policy",
                details={"mode": mode, "exported": exported},
            )
        self._scan_tokens(metadata)

    def _scan_tokens(self, value: Any) -> None:
        if isinstance(value, dict):
            for key, item in value.items():
                lowered = str(key).lower()
                if any(token in lowered for token in self.forbidden_metadata_tokens):
                    raise PersonaSafetyError(
                        code="E-SUT-PER-SAFETY-METADATA",
                        message="persona metadata contains forbidden field",
                        details={"field": key},
                    )
                self._scan_tokens(item)
            return
        if isinstance(value, list):
            for item in value:
                self._scan_tokens(item)
            return
        if isinstance(value, str):
            lowered = value.lower()
            if any(token in lowered for token in self.forbidden_metadata_tokens):
                raise PersonaSafetyError(
                    code="E-SUT-PER-SAFETY-METADATA",
                    message="persona metadata contains forbidden token",
                    details={"value": value},
                )


PersonaSafetyPolicy = PersonaSafetyEnforcer


__all__ = ["PersonaSafetyEnforcer", "PersonaSafetyPolicy"]
