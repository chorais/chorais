from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .contracts import FAMILY_ORDER, canonical_family_name, canonicalize_entry
from .errors import RegistryContractError


@dataclass(slots=True)
class RegistryLoader:
    families: dict[str, dict[str, Any]] = field(default_factory=dict)
    local_instance_id: str = "local"

    def load(self) -> dict[str, dict[str, list[dict[str, Any]]]]:
        loaded: dict[str, dict[str, list[dict[str, Any]]]] = {}

        known: dict[str, str] = {}
        for name in self.families:
            known[canonical_family_name(name)] = name
        ordered_families = [family for family in FAMILY_ORDER if family in known]
        for family in ordered_families:
            source_name = known[family]
            family_payload = self.families[source_name]
            loaded[family] = self._load_family(family, family_payload)

        return loaded

    def _load_family(self, family: str, family_payload: dict[str, Any]) -> dict[str, list[dict[str, Any]]]:
        if not isinstance(family_payload, dict):
            raise RegistryContractError(
                code="E-SUT-REG-ENVELOPE",
                message="family payload must be a mapping",
                details={"family": family},
            )

        loaded: dict[str, list[dict[str, Any]]] = {}
        for entry_key in sorted(family_payload.keys()):
            raw_entry = family_payload[entry_key]
            if not isinstance(raw_entry, dict):
                raise RegistryContractError(
                    code="E-SUT-REG-ENVELOPE",
                    message="registry entry must be a mapping",
                    details={"family": family, "entry_key": entry_key},
                )
            entry = canonicalize_entry(family, raw_entry, local_instance_id=self.local_instance_id)
            loaded.setdefault(entry["registry_id"], []).append(entry)

        for registry_id, versions in loaded.items():
            loaded[registry_id] = sorted(
                versions,
                key=lambda item: (str(item.get("registry_version", "0.0.0")), str(item.get("claim_hash", ""))),
            )
        return loaded


__all__ = ["RegistryLoader"]
