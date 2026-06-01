from __future__ import annotations

from dataclasses import dataclass, field
from types import MappingProxyType
from typing import Any
import re

from ..engine.communication.serializer import CanonicalSerializer
from ..engine.communication.signer import CanonicalSigner
from .errors import PersonaContractError


_VERSION_PATTERN = re.compile(r"^\d+\.\d+(?:\.\d+)?$")


def _freeze_value(value: Any) -> Any:
    if isinstance(value, dict):
        return MappingProxyType({str(key): _freeze_value(value[key]) for key in sorted(value.keys(), key=lambda item: str(item))})
    if isinstance(value, list):
        return tuple(_freeze_value(item) for item in value)
    if value is None or isinstance(value, (bool, int, float, str)):
        return value
    raise PersonaContractError(
        code="E-SUT-PER-CONTRACT",
        message="persona contract contains non-canonical metadata value",
        details={"type": type(value).__name__},
    )


def _thaw_value(value: Any) -> Any:
    if isinstance(value, MappingProxyType):
        return {str(key): _thaw_value(value[key]) for key in sorted(value.keys())}
    if isinstance(value, tuple):
        return [_thaw_value(item) for item in value]
    return value


@dataclass(frozen=True, slots=True)
class PersonaContract:
    persona_id: str
    persona_version: str
    persona_name: str
    persona_description: str
    capabilities: tuple[str, ...]
    constraints: tuple[str, ...]
    safety_rules: tuple[str, ...]
    verification_rules: tuple[str, ...]
    metadata: MappingProxyType[str, Any]
    contract_hash: str
    serializer: CanonicalSerializer = field(default_factory=CanonicalSerializer, repr=False, compare=False)
    signer: CanonicalSigner = field(default_factory=CanonicalSigner, repr=False, compare=False)

    @classmethod
    def from_definition(cls, definition: dict[str, Any]) -> PersonaContract:
        if not isinstance(definition, dict):
            raise PersonaContractError(
                code="E-SUT-PER-CONTRACT",
                message="persona definition must be a mapping",
            )
        persona_id = str(definition.get("persona_id", "")).strip()
        persona_version = str(definition.get("persona_version", "")).strip()
        persona_name = str(definition.get("persona_name", "")).strip()
        persona_description = str(definition.get("persona_description", "")).strip()
        if not persona_id or not re.match(r"^[a-z][a-z0-9_.-]*$", persona_id):
            raise PersonaContractError(
                code="E-SUT-PER-CONTRACT",
                message="persona_id is invalid",
                details={"persona_id": persona_id},
            )
        if not persona_version or not _VERSION_PATTERN.match(persona_version):
            raise PersonaContractError(
                code="E-SUT-PER-CONTRACT",
                message="persona_version is invalid",
                details={"persona_version": persona_version},
            )
        if not persona_name or not persona_description:
            raise PersonaContractError(
                code="E-SUT-PER-CONTRACT",
                message="persona name and description are required",
            )

        capabilities = cls._normalize_string_list(definition.get("capabilities"), field_name="capabilities")
        constraints = cls._normalize_string_list(definition.get("constraints"), field_name="constraints")
        safety_rules = cls._normalize_string_list(definition.get("safety_rules"), field_name="safety_rules")
        verification_rules = cls._normalize_string_list(definition.get("verification_rules"), field_name="verification_rules")
        metadata_raw = definition.get("metadata", {})
        if not isinstance(metadata_raw, dict):
            raise PersonaContractError(
                code="E-SUT-PER-CONTRACT",
                message="persona metadata must be a mapping",
            )
        serializer = CanonicalSerializer()
        signer = CanonicalSigner()
        metadata = _freeze_value(serializer.canonical_projection(metadata_raw))
        projection = {
            "persona_id": persona_id,
            "persona_version": persona_version,
            "persona_name": persona_name,
            "persona_description": persona_description,
            "capabilities": list(capabilities),
            "constraints": list(constraints),
            "safety_rules": list(safety_rules),
            "verification_rules": list(verification_rules),
            "metadata": _thaw_value(metadata),
        }
        contract_hash = signer.canonical_hash(projection, apply_redaction=False)
        provided_hash = str(definition.get("contract_hash", "")).strip()
        if provided_hash and provided_hash != contract_hash:
            raise PersonaContractError(
                code="E-SUT-PER-CONTRACT-HASH",
                message="persona contract hash mismatch",
                details={"expected": contract_hash, "provided": provided_hash},
            )
        return cls(
            persona_id=persona_id,
            persona_version=persona_version,
            persona_name=persona_name,
            persona_description=persona_description,
            capabilities=capabilities,
            constraints=constraints,
            safety_rules=safety_rules,
            verification_rules=verification_rules,
            metadata=metadata,
            contract_hash=contract_hash,
            serializer=serializer,
            signer=signer,
        )

    @staticmethod
    def _normalize_string_list(value: Any, *, field_name: str) -> tuple[str, ...]:
        if not isinstance(value, list) or not value:
            raise PersonaContractError(
                code="E-SUT-PER-CONTRACT",
                message=f"{field_name} must be a non-empty list",
            )
        normalized = tuple(sorted(str(item).strip() for item in value if str(item).strip()))
        if not normalized:
            raise PersonaContractError(
                code="E-SUT-PER-CONTRACT",
                message=f"{field_name} must contain non-empty strings",
            )
        return normalized

    def canonical_projection(self) -> dict[str, Any]:
        return {
            "persona_id": self.persona_id,
            "persona_version": self.persona_version,
            "persona_name": self.persona_name,
            "persona_description": self.persona_description,
            "capabilities": list(self.capabilities),
            "constraints": list(self.constraints),
            "safety_rules": list(self.safety_rules),
            "verification_rules": list(self.verification_rules),
            "metadata": _thaw_value(self.metadata),
            "contract_hash": self.contract_hash,
        }


__all__ = ["PersonaContract"]
