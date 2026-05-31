from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from .contracts import metadata_compatible, versions_compatible
from .errors import CompatibilityError


@dataclass(slots=True)
class CompatibilityChecker:
    def is_compatible(self, claim: Any, target: Any) -> bool:
        return type(claim) is type(target) or claim == target

    def tool_provider_compatible(self, tool_envelope: dict[str, Any], provider_claim: dict[str, Any]) -> None:
        self._ensure_mapping(tool_envelope, "tool_envelope")
        self._ensure_mapping(provider_claim, "provider_claim")

        tool_version = str(tool_envelope.get("substrate_version", "0.0.0"))
        provider_version = str(provider_claim.get("provider_version", "0.0.0"))
        if not versions_compatible(provider_version, tool_version):
            raise CompatibilityError(
                code="E-SUT-TM-VERIFY-COMPAT-VERSION",
                message="provider version is incompatible with tool envelope",
                details={"provider_version": provider_version, "tool_version": tool_version},
            )

        tool_caps = self._capabilities(tool_envelope)
        provider_caps = self._capabilities(provider_claim)
        if not set(tool_caps).issubset(set(provider_caps)):
            raise CompatibilityError(
                code="E-SUT-TM-VERIFY-COMPAT-CAPABILITY",
                message="provider capability set does not satisfy tool requirements",
                details={"tool_capabilities": tool_caps, "provider_capabilities": provider_caps},
            )

        required_metadata = tool_envelope.get("metadata", {}).get("provider_metadata", {})
        if isinstance(required_metadata, dict) and required_metadata:
            provider_meta = provider_claim.get("metadata", {})
            if not isinstance(provider_meta, dict) or not metadata_compatible({"metadata": provider_meta}, required_metadata):
                raise CompatibilityError(
                    code="E-SUT-TM-VERIFY-COMPAT-PROVIDER",
                    message="provider metadata is incompatible with tool requirements",
                )

    def memory_provider_compatible(
        self,
        memory_envelope: dict[str, Any],
        provider_claim: dict[str, Any],
        *,
        access_mode: str,
    ) -> None:
        self._ensure_mapping(memory_envelope, "memory_envelope")
        self._ensure_mapping(provider_claim, "provider_claim")

        memory_version = str(memory_envelope.get("substrate_version", "0.0.0"))
        provider_version = str(provider_claim.get("provider_version", "0.0.0"))
        if not versions_compatible(provider_version, memory_version):
            raise CompatibilityError(
                code="E-SUT-TM-VERIFY-COMPAT-MEMORY-PROVIDER",
                message="provider version is incompatible with memory envelope",
                details={"provider_version": provider_version, "memory_version": memory_version},
            )

        provider_caps = self._capabilities(provider_claim)
        if access_mode not in provider_caps:
            raise CompatibilityError(
                code="E-SUT-TM-VERIFY-COMPAT-MEMORY-TYPE",
                message="provider access capability is incompatible with requested memory access",
                details={"access_mode": access_mode, "provider_capabilities": provider_caps},
            )

        memory_metadata = memory_envelope.get("metadata", {})
        visibility = memory_metadata.get("visibility", {}) if isinstance(memory_metadata, dict) else {}
        provider_metadata = provider_claim.get("metadata", {})
        provider_visibility = provider_metadata.get("visibility", {}) if isinstance(provider_metadata, dict) else {}
        if isinstance(visibility, dict) and isinstance(provider_visibility, dict):
            if visibility.get("mode", "private") == "private" and provider_visibility.get("mode", "private") != "private":
                raise CompatibilityError(
                    code="E-SUT-TM-VERIFY-COMPAT-MEMORY-PRIVACY",
                    message="provider privacy mode is incompatible with memory envelope privacy",
                )

    def _ensure_mapping(self, value: Any, field_name: str) -> None:
        if not isinstance(value, dict):
            raise CompatibilityError(
                code="E-SUT-TM-VERIFY-COMPAT-CAPABILITY",
                message="compatibility input must be a mapping",
                details={"field": field_name},
            )

    def _capabilities(self, value: dict[str, Any]) -> list[str]:
        metadata = value.get("metadata", {}) if isinstance(value, dict) else {}
        capabilities = metadata.get("capabilities", []) if isinstance(metadata, dict) else []
        if not isinstance(capabilities, list):
            return []
        return [str(item) for item in capabilities]


__all__ = ["CompatibilityChecker"]
