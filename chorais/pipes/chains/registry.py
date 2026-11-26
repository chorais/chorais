from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, ClassVar, Mapping

from chorais.core_identity import normalize_protection_contract
from chorais.pipes.chains.adapters import BranchingChainAdapter, ConditionalChainAdapter, LinearChainAdapter
from chorais.registry.base_registry import BaseCategoryRegistry
from chorais.registry_constants import DEFAULT_WORKSPACE_NAMESPACE
from chorais.registry_entry_boundary_adapter import (
    BoundaryContext,
    RegistryEntry,
    attach_boundary_metadata,
    construct_registry_entry,
)

# Declared Built-In Behaviour (AD-REAL-CHO-02-IDENTITY-EXCEPTIONS-01 §5 A3-B,
# CODIFIED): the estate-supplied Chains Pack v1 carries a declared pack version
# where no external per-member version carrier exists. The pack is the
# declaration surface: member keys declare ``Name@1.0`` exactly, chain metadata
# references the same declared version, and version gazumping is refused.
CHAINS_PACK_V1_VERSION = "1.0"


@dataclass(slots=True)
class PipeChainCapabilityContract:
    supports_streaming: bool = False
    max_hops: int = 16
    allowed_chain_types: tuple[str, ...] = ("linear_chain", "conditional_chain", "branching")
    tags: tuple[str, ...] = field(default_factory=tuple)


class PipeChainMetadataError(ValueError):
    pass


class PipeChainRegistry(BaseCategoryRegistry[object, PipeChainCapabilityContract]):
    category_name: ClassVar[str] = "pipe_chains"
    _entry_category: ClassVar[str] = "pipe_chain"
    _required_metadata_domains: ClassVar[tuple[str, ...]] = (
        "security_contract",
        "provenance_contract",
        "compatibility_contract",
    )

    def register(
        self,
        name: str,
        adapter: object,
        *,
        capabilities: PipeChainCapabilityContract | None = None,
        boundary: str = "runtime_registry_registration",
        source: str = "runtime_registry",
        namespace: str = DEFAULT_WORKSPACE_NAMESPACE,
        metadata_extensions: dict[str, Any] | None = None,
    ) -> None:
        canonical_name = str(name or "").strip()
        if not canonical_name:
            raise PipeChainMetadataError("chain name must be non-empty")

        base_name, _, name_version = canonical_name.partition("@")
        base_name = base_name.strip()
        merged_metadata = dict(metadata_extensions or {})
        chain_contract = dict(merged_metadata.get("chain_contract") or {})
        declared_version = (
            str(merged_metadata.get("chain_version") or "").strip()
            or str(chain_contract.get("version") or "").strip()
        )
        # Fail-closed identity versioning (ADR-0151): a versionless chain name
        # is only usable when the registration declares a chain version.
        version = name_version.strip() or declared_version
        if not version:
            raise PipeChainMetadataError(
                f"chain registration '{canonical_name}' declares no identity version; "
                "expected Name@Version or a declared chain_version "
                "(fail-closed versioning, ADR-0151)"
            )
        if version != CHAINS_PACK_V1_VERSION:
            raise PipeChainMetadataError(
                f"pipe-chain version gazumping is not allowed; only @{CHAINS_PACK_V1_VERSION} is supported"
            )

        for existing_name in self.list():
            existing_base, _, existing_version = existing_name.partition("@")
            if existing_base.strip() == base_name and existing_version.strip() != version:
                raise PipeChainMetadataError("pipe-chain version gazumping is not allowed")

        if chain_contract:
            chain_contract.setdefault("version", version)
            chain_contract.setdefault("name", base_name)
            chain_contract.setdefault("category", "pipe_chain")
            merged_metadata["chain_contract"] = chain_contract

        super().register(
            f"{base_name}@{version}",
            adapter,
            capabilities=capabilities,
            boundary=boundary,
            source=source,
            namespace=namespace,
            metadata_extensions=merged_metadata,
        )

    def _declared_identity_version(
        self,
        *,
        name: str,
        adapter: object,
        metadata_extensions: dict[str, Any],
    ) -> str | None:
        del name, adapter
        text = str(metadata_extensions.get("chain_version") or "").strip()
        if text:
            return text
        chain_contract = metadata_extensions.get("chain_contract")
        if isinstance(chain_contract, Mapping):
            text = str(chain_contract.get("version") or "").strip()
            if text:
                return text
        return None

    def capabilities(self, name: str) -> PipeChainCapabilityContract | None:
        return self.get_capabilities(name)

    def list(self) -> list[str]:
        return sorted(self._entries.keys())

    def list_chains(self) -> list[str]:
        return self.list()

    def _build_entry(
        self,
        *,
        name: str,
        adapter: object,
        capabilities: PipeChainCapabilityContract | None,
        boundary: str,
        source: str,
        namespace: str,
        metadata_extensions: dict[str, Any],
        identity_version: str,
    ) -> RegistryEntry:
        del capabilities
        entry = construct_registry_entry(
            {"name": name, "version": identity_version, "adapter": adapter},
            BoundaryContext(
                boundary=boundary,
                category=self._entry_category,
                namespace=namespace,
                entry_id=name,
                source=source,
                metadata=metadata_extensions,
            ),
        )
        entry = attach_boundary_metadata(
            entry,
            BoundaryContext(
                boundary=boundary,
                category=self._entry_category,
                namespace=namespace,
                entry_id=name,
                source=source,
                metadata=metadata_extensions,
            ),
        )
        entry.metadata_extensions.update(metadata_extensions)
        return entry

    def _validate_capabilities(self, capabilities: PipeChainCapabilityContract | None) -> None:
        if capabilities is None:
            return
        if not isinstance(capabilities, PipeChainCapabilityContract):
            raise TypeError("Pipe chain capabilities must be PipeChainCapabilityContract")

    def _diagnostic_code(self, short_code: str) -> str:
        return "X7B" + short_code

    def _validate_metadata_extensions(self, metadata_extensions: dict[str, Any]) -> None:
        if not isinstance(metadata_extensions, dict):
            raise PipeChainMetadataError("chain metadata_extensions must be dict")

        for domain in self._required_metadata_domains:
            if domain not in metadata_extensions:
                raise PipeChainMetadataError(f"missing required domain: {domain}")

        chain_contract = metadata_extensions.get("chain_contract")
        if not isinstance(chain_contract, Mapping):
            raise PipeChainMetadataError("chain_contract must be mapping")

        if str(chain_contract.get("category") or "").strip().lower() != "pipe_chain":
            raise PipeChainMetadataError("chain_contract.category must be 'pipe_chain'")

        if str(chain_contract.get("version") or "").strip() != CHAINS_PACK_V1_VERSION:
            raise PipeChainMetadataError(f"chain_contract.version must be '{CHAINS_PACK_V1_VERSION}'")

        chain_type = str(chain_contract.get("chain_type") or "").strip().lower()
        if chain_type not in {"linear_chain", "conditional_chain", "branching", "branching_chain"}:
            raise PipeChainMetadataError("chain_type must be linear_chain, conditional_chain, or branching")

        protection = normalize_protection_contract(metadata_extensions.get("protection_contract"))
        if str(protection.get("class") or "").strip().lower() == "protected_core":
            raise PipeChainMetadataError("pipe chains must not be protected_core in v1")

        ordered = metadata_extensions.get("ordered_pipe_list")
        if not isinstance(ordered, list) or any(not str(item).strip() for item in ordered):
            raise PipeChainMetadataError("ordered_pipe_list must be a non-empty list of pipe names")

        if chain_type in {"branching", "branching_chain"}:
            branching_map = metadata_extensions.get("branching_map")
            if not isinstance(branching_map, Mapping) or not branching_map:
                raise PipeChainMetadataError("branching chain requires non-empty branching_map")
            for branch_id, branch_cfg in branching_map.items():
                branch_name = str(branch_id).strip()
                if not branch_name:
                    raise PipeChainMetadataError("branching_map branch ids must be non-empty")
                if not isinstance(branch_cfg, Mapping):
                    raise PipeChainMetadataError("branching_map entries must be mappings")
                branch_pipes = branch_cfg.get("ordered_pipe_list")
                if not isinstance(branch_pipes, list) or any(not str(item).strip() for item in branch_pipes):
                    raise PipeChainMetadataError("each branching_map entry must define ordered_pipe_list")
            merge_strategy = str(metadata_extensions.get("merge_strategy") or "map_by_branch").strip().lower()
            if merge_strategy not in {"map_by_branch", "list_by_branch", "first_non_null"}:
                raise PipeChainMetadataError("merge_strategy must be map_by_branch|list_by_branch|first_non_null")

    def register_chains_pack_v1(self) -> None:
        self.register(
            f"linear_chain@{CHAINS_PACK_V1_VERSION}",
            LinearChainAdapter(),
            capabilities=PipeChainCapabilityContract(tags=("x13.4", "linear_chain")),
            metadata_extensions=self._chain_metadata(
                chain_name="linear_chain",
                chain_type="linear_chain",
                ordered_pipe_list=[f"sanitize@{CHAINS_PACK_V1_VERSION}", f"transform@{CHAINS_PACK_V1_VERSION}"],
            ),
        )
        self.register(
            f"conditional_chain@{CHAINS_PACK_V1_VERSION}",
            ConditionalChainAdapter(),
            capabilities=PipeChainCapabilityContract(tags=("x13.4", "conditional_chain")),
            metadata_extensions=self._chain_metadata(
                chain_name="conditional_chain",
                chain_type="conditional_chain",
                ordered_pipe_list=[f"sanitize@{CHAINS_PACK_V1_VERSION}", f"extract@{CHAINS_PACK_V1_VERSION}"],
                conditions=[
                    {"pipe": f"extract@{CHAINS_PACK_V1_VERSION}", "source": "metadata", "key": "run_extract", "equals": True}
                ],
            ),
        )
        self.register(
            f"branching_chain@{CHAINS_PACK_V1_VERSION}",
            BranchingChainAdapter(),
            capabilities=PipeChainCapabilityContract(tags=("x13.4", "branching_chain")),
            metadata_extensions=self._chain_metadata(
                chain_name="branching_chain",
                chain_type="branching",
                ordered_pipe_list=[f"sanitize@{CHAINS_PACK_V1_VERSION}"],
                branching_map={
                    "alpha": {
                        "ordered_pipe_list": [f"sanitize@{CHAINS_PACK_V1_VERSION}", f"extract@{CHAINS_PACK_V1_VERSION}"],
                        "predicate": {"source": "metadata", "key": "run_alpha", "equals": True},
                    },
                    "beta": {
                        "ordered_pipe_list": [f"sanitize@{CHAINS_PACK_V1_VERSION}", f"transform@{CHAINS_PACK_V1_VERSION}"],
                        "predicate": {"source": "metadata", "key": "run_beta", "equals": True},
                    },
                },
                merge_strategy="map_by_branch",
                branch_order=["alpha", "beta"],
            ),
        )

    @staticmethod
    def _chain_metadata(
        *,
        chain_name: str,
        chain_type: str,
        ordered_pipe_list: list[str],
        conditions: list[dict[str, Any]] | None = None,
        branching_map: dict[str, Any] | None = None,
        merge_strategy: str = "map_by_branch",
        branch_order: list[str] | None = None,
    ) -> dict[str, Any]:
        return {
            "chain_name": chain_name,
            "chain_version": CHAINS_PACK_V1_VERSION,
            "chain_type": chain_type,
            "ordered_pipe_list": list(ordered_pipe_list),
            "branching_map": dict(branching_map or {}),
            "merge_strategy": merge_strategy,
            "branch_order": list(branch_order or []),
            "chain_contract": {
                "category": "pipe_chain",
                "name": chain_name,
                "version": CHAINS_PACK_V1_VERSION,
                "chain_type": chain_type,
                "metadata_schema_ref": "docs/design/capabilities/pipes/contracts/pipe-chain-metadata-schema.md",
                "execution_contract_ref": "docs/design/capabilities/pipes/contracts/pipe-chain-execution-contract.md",
                "governance_contract_ref": "docs/design/capabilities/pipes/contracts/pipe-chain-governance-contract.md",
            },
            "conditions": list(conditions or []),
            "protection_contract": {"class": "overrideable"},
            "compatibility_contract": {
                "compatibility_level": "stable",
                "compatibility_override": None,
                "compatibility_evaluator_inputs": {
                    "category": "pipe_chain",
                    "chain_name": chain_name,
                    "chain_version": CHAINS_PACK_V1_VERSION,
                },
            },
            "precedence_contract": {
                "layer": "runtime_registry_hub",
                "source_type": "runtime",
                "overlay_depth": 0,
                "precedence_policy": "authoritative",
                "no_override_protected_core": True,
            },
            "governance_contract": {
                "governance_schema_version": "chorais-governance:1.0.0",
                "allowed_operations": ["chain_execution"],
                "allowed_registry_categories": ["pipe_chains", "pipes"],
                "allowed_assets": [chain_name],
                "allowed_chain_types": ["linear_chain", "conditional_chain", "branching_chain"],
                "trust_boundary": "internal",
                "retention_policy": {"allow_archive": False, "allow_purge": False},
            },
            "security_contract": {
                "trust_level": "authorized",
                "posture": "open",
                "policy_version": "1.0",
                "allow_cross_workspace": False,
            },
            "federation_contract": {
                "source_type": "runtime",
                "source_id": f"pipe_chain:{chain_name}@{CHAINS_PACK_V1_VERSION}",
                "source_uri": f"runtime://pipe_chains/{chain_name}@{CHAINS_PACK_V1_VERSION}",
                "trust_level": "local",
                "federation_boundary": "local",
                "conflict_policy": "local-default",
            },
            "provenance_contract": {
                "source_type": "runtime",
                "source_id": "x13.4.pipe-chains-pack-v1",
                "source_uri": "runtime://x13.4/pipe-chains-pack-v1",
            },
        }


__all__ = [
    "PipeChainCapabilityContract",
    "PipeChainMetadataError",
    "PipeChainRegistry",
]
