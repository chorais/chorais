from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .contracts import (
    canonical_family_name,
    choose_precedence,
    enforce_privacy,
    validate_cross_instance_reference,
    version_is_compatible,
)
from .errors import RegistryContractError, RegistryResolutionError


@dataclass(slots=True)
class RegistryResolver:
    entries: dict[str, dict[str, list[dict[str, Any]]]] = field(default_factory=dict)
    local_instance_id: str = "local"

    def resolve(
        self,
        family: str,
        entry_id: str,
        *,
        requested_version: str | None = None,
        capability: str | None = None,
        metadata_requirements: dict[str, Any] | None = None,
        requester_instance: str | None = None,
        cross_instance_reference: dict[str, Any] | None = None,
        allow_private: bool = False,
    ) -> dict[str, Any]:
        family_name = canonical_family_name(family)
        family_entries = self.entries.get(family_name, {})
        if entry_id not in family_entries:
            raise RegistryResolutionError(f"missing registry entry: {family_name}:{entry_id}")

        versions = list(family_entries[entry_id])
        candidates: list[dict[str, Any]] = []
        for entry in versions:
            self._check_identity(entry, family_name, entry_id)
            self._check_version(entry, requested_version)
            self._check_metadata_compatibility(entry, metadata_requirements)
            self._check_capability_compatibility(entry, capability)
            enforce_privacy(
                entry,
                local_instance_id=self.local_instance_id,
                requester_instance=requester_instance,
                allow_private=allow_private,
            )
            if cross_instance_reference is not None:
                validate_cross_instance_reference(entry, cross_instance_reference)
            candidates.append(dict(entry))

        if not candidates:
            raise RegistryContractError(
                code="E-SUT-REG-XI-UNRESOLVED",
                message="no candidate survived deterministic filtering",
                details={"family": family_name, "entry_id": entry_id},
            )

        return choose_precedence(candidates, local_instance_id=self.local_instance_id)

    def _check_identity(self, entry: dict[str, Any], family: str, entry_id: str) -> None:
        if str(entry.get("registry_type")) != family:
            raise RegistryContractError(
                code="E-SUT-REG-IDENTITY",
                message="registry type mismatch",
                details={"expected": family, "actual": entry.get("registry_type")},
            )
        if str(entry.get("registry_id")) != entry_id:
            raise RegistryContractError(
                code="E-SUT-REG-IDENTITY",
                message="registry id mismatch",
                details={"expected": entry_id, "actual": entry.get("registry_id")},
            )

    def _check_version(self, entry: dict[str, Any], requested_version: str | None) -> None:
        if requested_version is None:
            return
        # PC-2 fail-closed versioning (ADR-0151): an entry without a declared
        # registry_version is incompatible — version_is_compatible raises the
        # typed E-SUT-REG-VERSION for the absent version.
        if not version_is_compatible(str(entry.get("registry_version") or ""), requested_version):
            raise RegistryContractError(
                code="E-SUT-REG-VERSION",
                message="incompatible registry version",
                details={
                    "requested": requested_version,
                    "actual": entry.get("registry_version"),
                },
            )

    def _check_metadata_compatibility(
        self,
        entry: dict[str, Any],
        metadata_requirements: dict[str, Any] | None,
    ) -> None:
        if metadata_requirements is None:
            return
        metadata = entry.get("metadata", {})
        if not isinstance(metadata, dict):
            raise RegistryContractError(
                code="E-SUT-REG-METADATA",
                message="entry metadata is invalid",
            )
        for key, expected in metadata_requirements.items():
            if metadata.get(key) != expected:
                raise RegistryContractError(
                    code="E-SUT-REG-XI-COMPAT",
                    message="metadata compatibility mismatch",
                    details={"key": key, "expected": expected, "actual": metadata.get(key)},
                )

    def _check_capability_compatibility(self, entry: dict[str, Any], capability: str | None) -> None:
        if capability is None:
            return
        metadata = entry.get("metadata", {})
        capabilities = metadata.get("capabilities", []) if isinstance(metadata, dict) else []
        if not isinstance(capabilities, list) or capability not in capabilities:
            raise RegistryContractError(
                code="E-SUT-REG-XI-COMPAT",
                message="capability compatibility mismatch",
                details={"capability": capability},
            )


__all__ = ["RegistryResolver"]
