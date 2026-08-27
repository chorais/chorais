from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .contracts import FAMILY_ORDER, canonical_family_name, canonicalize_entry
from .errors import RegistryContractError
from .registry_projection import UnifiedRegistryProjection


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


@dataclass(slots=True)
class RegistryProjectionLoader:
    projection: UnifiedRegistryProjection
    remote_projection: dict[str, dict[str, list[dict[str, Any]]]] = field(default_factory=dict)

    def load(self) -> dict[str, dict[str, list[dict[str, Any]]]]:
        local_projection = self.projection.load_local_projection()
        merged: dict[str, dict[str, list[dict[str, Any]]]] = {}
        for family in FAMILY_ORDER:
            family_bucket: dict[str, list[dict[str, Any]]] = {}
            local_bucket = local_projection.get(family, {})
            remote_bucket = self.remote_projection.get(family, {})
            for entry_id, claims in local_bucket.items():
                family_bucket.setdefault(entry_id, []).extend(
                    canonicalize_entry(family, claim, local_instance_id=self.projection.local_instance_id)
                    if self._looks_like_contract_entry(family, claim)
                    else dict(claim)
                    for claim in claims
                    if isinstance(claim, dict)
                )
            for entry_id, claims in remote_bucket.items():
                family_bucket.setdefault(entry_id, []).extend(
                    dict(claim) for claim in claims if isinstance(claim, dict)
                )
            if family_bucket:
                merged[family] = family_bucket
        return merged

    def _looks_like_contract_entry(self, family: str, claim: dict[str, Any]) -> bool:
        if not isinstance(claim, dict):
            return False
        family_name = canonical_family_name(family)
        if family_name == "personas":
            return "persona_id" in claim and "persona_version" in claim
        if family_name == "scenas":
            return "scena_id" in claim and "scena_version" in claim
        if family_name == "pipes":
            return "pipe_id" in claim and "pipe_version" in claim
        if family_name == "pipe_chains":
            return "pipe_chain_id" in claim and "pipe_chain_version" in claim
        if family_name == "workspace":
            return "workspace_id" in claim and "workspace_version" in claim
        if family_name == "providers":
            return "provider_id" in claim and "provider_version" in claim
        if family_name == "memory_providers":
            return "memory_provider_id" in claim and "memory_provider_version" in claim
        if family_name == "ingress_providers":
            return "ingress_provider_id" in claim and "ingress_provider_version" in claim
        if family_name == "governor_providers":
            return "governor_provider_id" in claim and "governor_provider_version" in claim
        if family_name == "clusters":
            return "cluster_id" in claim and "cluster_version" in claim
        if family_name == "safety":
            return "safety_rule_id" in claim and "safety_rule_version" in claim
        return False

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


__all__ = ["RegistryLoader", "RegistryProjectionLoader"]
