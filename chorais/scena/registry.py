"""ScenaRegistry — X.8.1.K canonical registry for scena lifecycle artifacts.

Stores scenas as first-class RegistryEntry objects, keyed by run_id.
Lifecycle and storage-tier semantics are defined in ADR-0058.
Diagnostics code space: X7Cxx.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import Any, ClassVar, Mapping

from chorais.registry.base_registry import BaseCategoryRegistry
from chorais.registry_entry_boundary_adapter import (
    BoundaryContext,
    RegistryEntry,
    attach_boundary_metadata,
    construct_registry_entry,
)


# ---------------------------------------------------------------------------
# Lifecycle model (ADR-0058)
# ---------------------------------------------------------------------------


class ScenaLifecycleState(str, Enum):
    """Valid lifecycle states for a scena (ADR-0058 §2)."""

    PENDING = "PENDING"
    ACTIVE = "ACTIVE"
    FAILED = "FAILED"
    GREEN_END = "GREEN_END"
    ARCHIVED = "ARCHIVED"
    PURGED = "PURGED"


class ScenaStorageTier(str, Enum):
    """Storage tier labels (ADR-0058 §3)."""

    HOT = "HOT"
    WARM = "WARM"
    COLD = "COLD"


# Allowed one-way transitions (ADR-0058 §4).
_ALLOWED_TRANSITIONS: dict[ScenaLifecycleState, frozenset[ScenaLifecycleState]] = {
    ScenaLifecycleState.PENDING: frozenset({ScenaLifecycleState.ACTIVE}),
    ScenaLifecycleState.ACTIVE: frozenset({
        ScenaLifecycleState.GREEN_END,
        ScenaLifecycleState.FAILED,
    }),
    ScenaLifecycleState.GREEN_END: frozenset({ScenaLifecycleState.ARCHIVED}),
    ScenaLifecycleState.FAILED: frozenset({ScenaLifecycleState.ARCHIVED}),
    ScenaLifecycleState.ARCHIVED: frozenset({
        ScenaLifecycleState.PURGED,
        ScenaLifecycleState.ACTIVE,  # replay promotion (creates new scena)
    }),
    ScenaLifecycleState.PURGED: frozenset(),
}


# ---------------------------------------------------------------------------
# ScenaConfig — structured scena definition (registry adapter payload)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class ScenaConfig:
    """Immutable identity and configuration record for a single scena run.

    Fields are defined by ADR-0058 §1 and are immutable once created.
    """

    run_id: str
    assembly_id: str
    parameters_hash: str
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    owner: str = "system"
    # PC-2 fail-closed versioning (ADR-0151): a scena declares its version;
    # there is no silent default. The default keeps dataclass field-order
    # compatibility; construction without an explicit version fails closed.
    version: str = ""
    posture: str = "default"

    def __post_init__(self) -> None:
        if not isinstance(self.version, str) or not self.version.strip():
            raise ScenaMetadataError(
                f"ScenaConfig '{self.run_id}' declares no version; "
                "an explicit non-empty version is required "
                "(fail-closed versioning, ADR-0151)"
            )


# ---------------------------------------------------------------------------
# ScenaCapabilityContract
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class ScenaCapabilityContract:
    """Describes scena-level capabilities and resource expectations."""

    required_providers: frozenset[str] = field(default_factory=frozenset)
    required_personas: frozenset[str] = field(default_factory=frozenset)
    required_pipes: frozenset[str] = field(default_factory=frozenset)
    required_posture: str | None = None
    supports_streaming: bool = False
    input_schema: str | None = None
    output_schema: str | None = None


# ---------------------------------------------------------------------------
# Error types
# ---------------------------------------------------------------------------


class ScenaNotFoundError(KeyError):
    """Raised when a scena run_id is not present in the HOT registry."""

    def __init__(self, run_id: str) -> None:
        self.run_id = run_id
        super().__init__(f"Scena '{run_id}' is not registered in the HOT tier")


class ScenaMetadataError(ValueError):
    """Raised when scena metadata extensions are structurally invalid."""


class ScenaTransitionError(ValueError):
    """Raised when a state transition is not permitted by ADR-0058 §4."""


@dataclass(slots=True)
class ScenaStoredArtifact:
    """Serialized scena payload used for non-HOT storage tiers."""

    config: ScenaConfig
    capabilities: ScenaCapabilityContract | None
    metadata_extensions: dict[str, Any]


# ---------------------------------------------------------------------------
# ScenaRegistry
# ---------------------------------------------------------------------------


class ScenaRegistry(BaseCategoryRegistry["ScenaConfig", "ScenaCapabilityContract"]):
    """Registry for HOT-tier scena entries.

    Each entry is keyed by run_id (ADR-0058 §1 mandates run_id as the
    canonical key). No two scenas may share a run_id.
    """

    category_name: ClassVar[str] = "scenas"
    _entry_category: ClassVar[str] = "scena"
    _required_metadata_domains: ClassVar[tuple[str, ...]] = (
        "governance_contract",
        "security_contract",
        "provenance_contract",
        "federation_contract",
        "precedence_contract",
        "scena_lifecycle_contract",
    )

    def __init__(self) -> None:
        super().__init__()
        self._warm_store: dict[str, ScenaStoredArtifact] = {}
        self._cold_store: dict[str, ScenaStoredArtifact] = {}

    # ------------------------------------------------------------------
    # Registration
    # ------------------------------------------------------------------

    def register(
        self,
        name: str,
        adapter: ScenaConfig,
        *,
        capabilities: ScenaCapabilityContract | None = None,
        metadata_extensions: dict[str, Any] | None = None,
        boundary: str = "scena_registry_registration",
        source: str = "scena_registry",
        namespace: str = "scena",
        identity_version: str | None = None,
    ) -> None:
        if name in self._entries:
            raise ScenaMetadataError(
                f"Scena run_id '{name}' is already registered; "
                "replay must create a new scena with a new run_id (ADR-0058 §1)"
            )
        meta = dict(metadata_extensions or {})
        meta.setdefault(
            "scena_lifecycle_contract",
            {"state": ScenaLifecycleState.PENDING.value, "storage_tier": ScenaStorageTier.HOT.value},
        )
        super().register(
            name,
            adapter,
            capabilities=capabilities,
            metadata_extensions=meta,
            boundary=boundary,
            source=source,
            namespace=namespace,
            identity_version=identity_version,
        )

    def _declared_identity_version(
        self,
        *,
        name: str,
        adapter: ScenaConfig,
        metadata_extensions: dict[str, Any],
    ) -> str | None:
        """Scenas declare their identity version on the ScenaConfig itself;
        run_id keys stay versionless (see D-REAL-CHO-5 ambiguity A1)."""
        del name, metadata_extensions
        if isinstance(adapter, ScenaConfig):
            return str(adapter.version or "").strip() or None
        return None

    def ingest_scena(
        self,
        name: str,
        adapter: ScenaConfig,
        *,
        capabilities: ScenaCapabilityContract | None = None,
        metadata_extensions: dict[str, Any] | None = None,
        boundary: str = "scena_registry_ingestion",
        source: str = "scena_ingestion",
        namespace: str = "scena",
    ) -> ScenaStorageTier:
        """Ingest a scena from any source and materialize per ADR-0058 rules."""
        if name in self._entries or name in self._warm_store or name in self._cold_store:
            raise ScenaMetadataError(
                f"Scena run_id '{name}' already exists; registration conflict is not allowed"
            )

        meta = dict(metadata_extensions or {})
        self._validate_capabilities(capabilities)
        self._validate_metadata_extensions(meta)
        lifecycle = self._ensure_lifecycle_metadata(meta)
        target_tier = self._resolve_materialization_tier(meta, source=source)

        if target_tier == ScenaStorageTier.HOT:
            self.register(
                name,
                adapter,
                capabilities=capabilities,
                metadata_extensions=meta,
                boundary=boundary,
                source=source,
                namespace=namespace,
            )
            return ScenaStorageTier.HOT

        artifact = ScenaStoredArtifact(
            config=adapter,
            capabilities=capabilities,
            metadata_extensions=meta,
        )
        if target_tier == ScenaStorageTier.WARM:
            self._warm_store[name] = artifact
            lifecycle["storage_tier"] = ScenaStorageTier.WARM.value
            return ScenaStorageTier.WARM

        self._cold_store[name] = artifact
        lifecycle["storage_tier"] = ScenaStorageTier.COLD.value
        return ScenaStorageTier.COLD

    # ------------------------------------------------------------------
    # Retrieval
    # ------------------------------------------------------------------

    def get(self, name: str) -> ScenaConfig:
        try:
            return super().get(name)
        except KeyError as exc:
            raise ScenaNotFoundError(name) from exc

    def get_entry(self, name: str) -> RegistryEntry:
        try:
            return super().get_entry(name)
        except KeyError as exc:
            raise ScenaNotFoundError(name) from exc

    def list(self) -> list[str]:
        """Protocol alias for listing registered scena run IDs."""
        return sorted(self._adapters)

    def capabilities(self, name: str) -> ScenaCapabilityContract | None:
        """Protocol alias for scena capability lookup."""
        cached = self._capabilities.get(name)
        if cached is not None:
            return cached

        entry = self._entries.get(name)
        if entry is not None:
            contract = entry.metadata_extensions.get("capabilities_contract")
            if isinstance(contract, ScenaCapabilityContract):
                self._set_capabilities(name, contract)
                return contract
        return None

    def get_scena(self, run_id: str) -> ScenaConfig:
        """Return the ScenaConfig for the given run_id."""
        entry = self.get_entry(run_id)
        adapter = entry.adapter_config.get("adapter")
        if not isinstance(adapter, ScenaConfig):
            raise ScenaNotFoundError(run_id)
        return adapter

    # ------------------------------------------------------------------
    # Lifecycle operations (ADR-0058 §4)
    # ------------------------------------------------------------------

    def archive_scena(self, run_id: str) -> None:
        """Transition the scena to ARCHIVED state (ADR-0058 §4)."""
        self._transition(run_id, ScenaLifecycleState.ARCHIVED)

    def purge_scena(self, run_id: str) -> None:
        """Transition the scena to PURGED state and remove from HOT tier."""
        self._transition(run_id, ScenaLifecycleState.PURGED)
        del self._entries[run_id]
        self._adapters.pop(run_id, None)
        self._capabilities.pop(run_id, None)
        self._metadata_extensions.pop(run_id, None)

    def promote_scena(self, run_id: str) -> None:
        """Replay promotion marker — marks the archived scena as replay-eligible.

        Per ADR-0058 §4: promotion does not mutate the original scena.  The
        caller is responsible for creating a new ScenaConfig with a new run_id.
        This method updates the lifecycle metadata to indicate the scena was
        promoted for replay inspection.
        """
        if run_id in self._warm_store or run_id in self._cold_store:
            artifact = self._warm_store.pop(run_id, None) or self._cold_store.pop(run_id, None)
            assert artifact is not None
            lifecycle = self._ensure_lifecycle_metadata(artifact.metadata_extensions)
            state = ScenaLifecycleState(lifecycle.get("state", ScenaLifecycleState.ARCHIVED.value))
            if state != ScenaLifecycleState.ARCHIVED:
                raise ScenaTransitionError(
                    f"Scena '{run_id}' cannot be promoted for replay from state '{state.value}'; "
                    "must be ARCHIVED"
                )
            lifecycle["replay_eligible"] = True
            lifecycle["storage_tier"] = ScenaStorageTier.HOT.value
            self.register(
                run_id,
                artifact.config,
                capabilities=artifact.capabilities,
                metadata_extensions=artifact.metadata_extensions,
                boundary="scena_registry_promotion",
                source="scena_promotion",
                namespace="scena",
            )
            return

        entry = self.get_entry(run_id)
        lifecycle = dict(entry.metadata_extensions.get("scena_lifecycle_contract", {}))
        state = ScenaLifecycleState(lifecycle.get("state", ScenaLifecycleState.ARCHIVED.value))
        if state != ScenaLifecycleState.ARCHIVED:
            raise ScenaTransitionError(
                f"Scena '{run_id}' cannot be promoted for replay from state '{state.value}'; "
                "must be ARCHIVED"
            )
        lifecycle["replay_eligible"] = True
        lifecycle["storage_tier"] = ScenaStorageTier.HOT.value
        entry.metadata_extensions["scena_lifecycle_contract"] = lifecycle

    def _transition(self, run_id: str, target: ScenaLifecycleState) -> None:
        entry = self.get_entry(run_id)
        lifecycle = dict(entry.metadata_extensions.get("scena_lifecycle_contract", {}))
        current_value = lifecycle.get("state", ScenaLifecycleState.PENDING.value)
        try:
            current = ScenaLifecycleState(current_value)
        except ValueError:
            current = ScenaLifecycleState.PENDING
        allowed = _ALLOWED_TRANSITIONS.get(current, frozenset())
        if target not in allowed:
            raise ScenaTransitionError(
                f"Scena '{run_id}': transition {current.value} → {target.value} is not permitted "
                "(ADR-0058 §4)"
            )
        lifecycle["state"] = target.value
        if target == ScenaLifecycleState.ARCHIVED:
            lifecycle["storage_tier"] = ScenaStorageTier.WARM.value
        if target == ScenaLifecycleState.PURGED:
            lifecycle["storage_tier"] = ScenaStorageTier.COLD.value
        entry.metadata_extensions["scena_lifecycle_contract"] = lifecycle

    def warm_entries(self) -> list[str]:
        return sorted(self._warm_store)

    def cold_entries(self) -> list[str]:
        return sorted(self._cold_store)

    # ------------------------------------------------------------------
    # Persistence — X.8.1.M
    # ------------------------------------------------------------------

    def persist_to_store(self, run_id: str, store: Any, *, governance_context: Any = None) -> Any:
        """Serialize the HOT-tier scena and write it to the given persistence store.

        Returns the resulting ScenaRecord with its canonical_hash.

        Raises:
            ScenaNotFoundError — run_id is not in the HOT tier.
            ScenaPersistenceError — serialization or store write failed.
        """
        from chorais.scena.persistence import (  # lazy — avoids circular import
            RetrievalGovernanceContext,
            persist_scena_artifact,
        )

        entry = self.get_entry(run_id)
        adapter = entry.adapter_config.get("adapter")
        if not isinstance(adapter, ScenaConfig):
            raise ScenaNotFoundError(run_id)
        caps = self.capabilities(run_id)
        meta = dict(entry.metadata_extensions)
        artifact = ScenaStoredArtifact(config=adapter, capabilities=caps, metadata_extensions=meta)
        ctx = governance_context if governance_context is not None else RetrievalGovernanceContext()
        return persist_scena_artifact(artifact, store, run_id=run_id, governance_context=ctx)

    def load_from_store(self, run_id: str, store: Any, *, governance_context: Any = None) -> Any:
        """Load scena from WARM/COLD store, verify integrity, and materialize into HOT tier.

        Delegates to ``promote_scena_from_store`` from the persistence module.

        Returns the ScenaRecord loaded from the store.
        """
        from chorais.scena.persistence import (  # lazy — avoids circular import
            promote_scena_from_store,
        )

        return promote_scena_from_store(run_id, store, self, governance_context=governance_context)

    def _ensure_lifecycle_metadata(self, metadata_extensions: dict[str, Any]) -> dict[str, Any]:
        lifecycle = metadata_extensions.get("scena_lifecycle_contract")
        if isinstance(lifecycle, Mapping):
            materialized = dict(lifecycle)
        else:
            materialized = {
                "state": ScenaLifecycleState.PENDING.value,
                "storage_tier": ScenaStorageTier.HOT.value,
            }
        materialized.setdefault("state", ScenaLifecycleState.PENDING.value)
        materialized.setdefault("storage_tier", ScenaStorageTier.HOT.value)
        metadata_extensions["scena_lifecycle_contract"] = materialized
        return materialized

    def _resolve_materialization_tier(self, metadata_extensions: dict[str, Any], *, source: str) -> ScenaStorageTier:
        lifecycle = self._ensure_lifecycle_metadata(metadata_extensions)
        state_raw = str(lifecycle.get("state", ScenaLifecycleState.PENDING.value))
        tier_hint_raw = str(lifecycle.get("storage_tier", ScenaStorageTier.HOT.value))
        try:
            state = ScenaLifecycleState(state_raw)
        except ValueError:
            state = ScenaLifecycleState.PENDING
        try:
            tier_hint = ScenaStorageTier(tier_hint_raw)
        except ValueError:
            tier_hint = ScenaStorageTier.HOT

        materialization = metadata_extensions.get("materialization_contract")
        materialization_map = dict(materialization) if isinstance(materialization, Mapping) else {}
        force_hot = bool(materialization_map.get("force_hot", False))
        inspection_hot = bool(materialization_map.get("require_governance_inspection", False))
        replay_hot = bool(materialization_map.get("immediate_replay", False))
        chain_hot = bool(materialization_map.get("referenced_by_active_chain", False))
        governance = metadata_extensions.get("governance_contract")
        governance_map = dict(governance) if isinstance(governance, Mapping) else {}
        governance_hot = bool(governance_map.get("require_hot_presence", False))

        if state in {ScenaLifecycleState.PENDING, ScenaLifecycleState.ACTIVE}:
            return ScenaStorageTier.HOT
        if source == "runtime_creation":
            return ScenaStorageTier.HOT
        if any((force_hot, inspection_hot, replay_hot, chain_hot, governance_hot)):
            return ScenaStorageTier.HOT
        if state == ScenaLifecycleState.PURGED:
            return ScenaStorageTier.COLD
        if state == ScenaLifecycleState.ARCHIVED:
            return ScenaStorageTier.COLD if tier_hint == ScenaStorageTier.COLD else ScenaStorageTier.WARM
        if tier_hint in {ScenaStorageTier.WARM, ScenaStorageTier.COLD}:
            return tier_hint
        return ScenaStorageTier.WARM

    # ------------------------------------------------------------------
    # BaseCategoryRegistry hooks
    # ------------------------------------------------------------------

    def _build_entry(
        self,
        *,
        name: str,
        adapter: ScenaConfig,
        capabilities: ScenaCapabilityContract | None,
        metadata_extensions: dict[str, Any],
        boundary: str,
        source: str,
        namespace: str,
        identity_version: str,
    ) -> RegistryEntry:
        entry = construct_registry_entry(
            {
                "name": name,
                "version": identity_version,
                "adapter": adapter,
            },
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
        if capabilities is not None:
            entry.metadata_extensions["capabilities_contract"] = capabilities
        return entry

    def _validate_capabilities(self, capabilities: ScenaCapabilityContract | None) -> None:
        if capabilities is None:
            return
        if not isinstance(capabilities, ScenaCapabilityContract):
            raise ScenaMetadataError(
                "capabilities must be a ScenaCapabilityContract instance"
            )

    def _diagnostic_code(self, short_code: str) -> str:
        return "X7C" + short_code

    def _validate_metadata_extensions(self, metadata_extensions: dict[str, Any]) -> None:
        if not isinstance(metadata_extensions, dict):
            raise ScenaMetadataError("Scena metadata_extensions must be a dict")

        for domain in self._required_metadata_domains:
            if domain not in metadata_extensions:
                self.attach_diagnostic(
                    {
                        "code": self._diagnostic_code("01"),
                        "severity": "warning",
                        "boundary": "scena_registry_registration",
                        "category": self.category_name,
                        "entry_id": "*",
                        "message": f"Missing required scena metadata domain: {domain}",
                        "details": {"domain": domain},
                    }
                )

        lifecycle = metadata_extensions.get("scena_lifecycle_contract")
        if lifecycle is not None:
            if isinstance(lifecycle, Mapping):
                state_value = lifecycle.get("state")
                if state_value is not None:
                    valid_states = {s.value for s in ScenaLifecycleState}
                    if state_value not in valid_states:
                        raise ScenaMetadataError(
                            f"scena_lifecycle_contract.state '{state_value}' is not a valid "
                            f"ScenaLifecycleState; must be one of {sorted(valid_states)}"
                        )
            elif not hasattr(lifecycle, "state"):
                raise ScenaMetadataError(
                    "scena_lifecycle_contract must be a Mapping or expose a .state attribute"
                )

        security = metadata_extensions.get("security_contract")
        if isinstance(security, Mapping):
            if "trust_level" not in security:
                raise ScenaMetadataError("security_contract requires trust_level")
        elif security is not None and not hasattr(security, "trust_level"):
            raise ScenaMetadataError(
                "security_contract must expose trust_level"
            )
