"""X.8.1.M — Scena persistence, retrieval, and integrity verification.

Defines the canonical persistence spine for scenas:
  - deterministic serialization (ScenaRecord, Section 3)
  - integrity verification and tamper detection (Section 5)
  - replay sealing (ScenaSealRecord, Section 5.2)
  - ScenaPersistenceStore protocol + InMemoryScenaPersistenceStore reference impl
  - load_scena retrieval API with governance/security enforcement (Section 6.1)
  - persist_scena_artifact write helper
  - promote_scena_from_store promotion API (Section 6.2)

Lifecycle and storage-tier semantics are delegated to ADR-0058 and enforced by
ScenaRegistry.  Diagnostics code space: X7Cxx (scena-specific, X7C4x range).
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any, Callable, Protocol, runtime_checkable

from chorais.scena.registry import (
    ScenaCapabilityContract,
    ScenaConfig,
    ScenaLifecycleState,
    ScenaNotFoundError,
    ScenaStorageTier,
    ScenaStoredArtifact,
)


# ---------------------------------------------------------------------------
# Error types
# ---------------------------------------------------------------------------


class ScenaPersistenceError(IOError):
    """Raised when a scena cannot be stored or retrieved from a persistence store."""


class ScenaTamperError(ValueError):
    """Raised when integrity verification detects a canonical hash mismatch."""


# ---------------------------------------------------------------------------
# Canonical serialization format (ticket §3)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class ScenaRecord:
    """Canonical deterministic serialization of a scena (X.8.1.M §3).

    Fields:
      - All values are JSON-safe primitives or plain dicts/lists.
      - No runtime-only objects, no adapter instances, no ephemeral state.
      - ``canonical_hash`` covers all fields except itself and storage-tier
        metadata (see ``_strip_ephemeral_metadata``).
    """

    run_id: str
    assembly_id: str
    parameters_hash: str
    created_at: str                      # ISO-8601 UTC string
    owner: str
    version: str
    scena_config: dict[str, Any]
    capabilities_contract: dict[str, Any]
    metadata_extensions: dict[str, Any]
    canonical_hash: str                  # sha256:<hex> over content fields

    def as_dict(self) -> dict[str, Any]:
        """Return a deterministic JSON-safe representation of this record."""
        return {
            "run_id": self.run_id,
            "assembly_id": self.assembly_id,
            "parameters_hash": self.parameters_hash,
            "created_at": self.created_at,
            "owner": self.owner,
            "version": self.version,
            "scena_config": self.scena_config,
            "capabilities_contract": self.capabilities_contract,
            "metadata_extensions": self.metadata_extensions,
            "canonical_hash": self.canonical_hash,
        }


# ---------------------------------------------------------------------------
# Replay seal (ticket §5.2)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class ScenaSealRecord:
    """Replay sealing record capturing all four canonical hashes (X.8.1.M §5.2).

    Fields:
      - ``scena_hash``    — hash of the full scena content (= ScenaRecord.canonical_hash)
      - ``metadata_hash`` — hash of stripped metadata_extensions
      - ``provenance_hash`` — hash of provenance_contract domain
      - ``lifecycle_hash`` — hash of scena_lifecycle_contract (minus storage_tier)
      - ``sealed_at``     — ISO-8601 UTC sealing timestamp
    """

    run_id: str
    scena_hash: str
    metadata_hash: str
    provenance_hash: str
    lifecycle_hash: str
    sealed_at: str  # ISO-8601 UTC


# ---------------------------------------------------------------------------
# Serialization helpers
# ---------------------------------------------------------------------------


def _stable_json(obj: Any) -> str:
    """Deterministic JSON serialization: sorted keys, compact separators."""
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), default=str)


def _sha256_hex(text: str) -> str:
    return "sha256:" + hashlib.sha256(text.encode("utf-8")).hexdigest()


def _config_to_dict(config: ScenaConfig) -> dict[str, Any]:
    """Convert ScenaConfig to a JSON-safe dict (no runtime objects)."""
    created_at_raw = config.created_at
    if hasattr(created_at_raw, "isoformat"):
        created_at_str = created_at_raw.isoformat()
    else:
        created_at_str = str(created_at_raw)
    return {
        "run_id": config.run_id,
        "assembly_id": config.assembly_id,
        "parameters_hash": config.parameters_hash,
        "created_at": created_at_str,
        "owner": config.owner,
        "version": config.version,
        "posture": config.posture,
    }


def _caps_to_dict(caps: ScenaCapabilityContract | None) -> dict[str, Any]:
    """Convert ScenaCapabilityContract to a JSON-safe dict with sorted collections."""
    if caps is None:
        return {}
    return {
        "required_providers": sorted(caps.required_providers),
        "required_personas": sorted(caps.required_personas),
        "required_pipes": sorted(caps.required_pipes),
        "required_posture": caps.required_posture,
        "supports_streaming": caps.supports_streaming,
        "input_schema": caps.input_schema,
        "output_schema": caps.output_schema,
    }


# Metadata domains excluded entirely from the canonical hash (ticket §5.1).
_EPHEMERAL_DOMAINS: frozenset[str] = frozenset({
    "materialization_contract",
    "persistence_contract",
})

# Fields within scena_lifecycle_contract excluded from the canonical hash.
_EPHEMERAL_LIFECYCLE_FIELDS: frozenset[str] = frozenset({
    "storage_tier",
})


def _strip_ephemeral_metadata(metadata: dict[str, Any]) -> dict[str, Any]:
    """Return metadata with ephemeral/storage-tier fields removed for hashing."""
    result = {}
    for domain, value in metadata.items():
        if domain in _EPHEMERAL_DOMAINS:
            continue
        if domain == "scena_lifecycle_contract" and isinstance(value, dict):
            result[domain] = {
                k: v for k, v in value.items()
                if k not in _EPHEMERAL_LIFECYCLE_FIELDS
            }
        else:
            result[domain] = value
    return result


# ---------------------------------------------------------------------------
# Serialization / hashing public API
# ---------------------------------------------------------------------------


def serialize_scena(
    config: ScenaConfig,
    capabilities: ScenaCapabilityContract | None,
    metadata_extensions: dict[str, Any],
) -> ScenaRecord:
    """Produce a canonical deterministic ScenaRecord with an integrity hash.

    The ``canonical_hash`` covers:
      - core identity fields (run_id, assembly_id, parameters_hash, etc.)
      - scena_config dict
      - capabilities_contract dict
      - metadata_extensions (ephemeral domains/fields stripped per §5.1)

    Serialization is hash-stable for replay sealing.
    """
    config_dict = _config_to_dict(config)
    caps_dict = _caps_to_dict(capabilities)
    meta_for_hash = _strip_ephemeral_metadata(metadata_extensions)

    hash_payload = _stable_json({
        "run_id": config.run_id,
        "assembly_id": config.assembly_id,
        "parameters_hash": config.parameters_hash,
        "created_at": config_dict["created_at"],
        "owner": config.owner,
        "version": config.version,
        "scena_config": config_dict,
        "capabilities_contract": caps_dict,
        "metadata_extensions": meta_for_hash,
    })
    canonical_hash = _sha256_hex(hash_payload)

    return ScenaRecord(
        run_id=config.run_id,
        assembly_id=config.assembly_id,
        parameters_hash=config.parameters_hash,
        created_at=config_dict["created_at"],
        owner=config.owner,
        version=config.version,
        scena_config=config_dict,
        capabilities_contract=caps_dict,
        metadata_extensions=dict(metadata_extensions),
        canonical_hash=canonical_hash,
    )


def compute_canonical_hash(record: ScenaRecord) -> str:
    """Recompute the canonical hash from a ScenaRecord for integrity verification.

    Uses the same algorithm as ``serialize_scena``.  Ephemeral fields are
    stripped before hashing so that storage-tier changes do not invalidate
    the hash.
    """
    meta_for_hash = _strip_ephemeral_metadata(record.metadata_extensions)
    hash_payload = _stable_json({
        "run_id": record.run_id,
        "assembly_id": record.assembly_id,
        "parameters_hash": record.parameters_hash,
        "created_at": record.created_at,
        "owner": record.owner,
        "version": record.version,
        "scena_config": record.scena_config,
        "capabilities_contract": record.capabilities_contract,
        "metadata_extensions": meta_for_hash,
    })
    return _sha256_hex(hash_payload)


def verify_integrity(record: ScenaRecord) -> bool:
    """Return True iff the record's canonical_hash matches a fresh recomputation."""
    return compute_canonical_hash(record) == record.canonical_hash


# ---------------------------------------------------------------------------
# Replay sealing
# ---------------------------------------------------------------------------


def seal_scena(record: ScenaRecord) -> ScenaSealRecord:
    """Produce a replay seal capturing all four canonical hashes (ticket §5.2).

    Hashes:
      - scena_hash      — ScenaRecord.canonical_hash (full content)
      - metadata_hash   — sha256 of stripped metadata_extensions
      - provenance_hash — sha256 of provenance_contract domain
      - lifecycle_hash  — sha256 of scena_lifecycle_contract minus storage_tier
    """
    meta = record.metadata_extensions

    metadata_hash = _sha256_hex(_stable_json(_strip_ephemeral_metadata(meta)))

    provenance_raw = meta.get("provenance_contract", {})
    provenance_hash = _sha256_hex(
        _stable_json(dict(provenance_raw) if isinstance(provenance_raw, dict) else {})
    )

    lifecycle_raw = meta.get("scena_lifecycle_contract", {})
    lifecycle_for_hash = {
        k: v for k, v in (lifecycle_raw if isinstance(lifecycle_raw, dict) else {}).items()
        if k not in _EPHEMERAL_LIFECYCLE_FIELDS
    }
    lifecycle_hash = _sha256_hex(_stable_json(lifecycle_for_hash))

    return ScenaSealRecord(
        run_id=record.run_id,
        scena_hash=record.canonical_hash,
        metadata_hash=metadata_hash,
        provenance_hash=provenance_hash,
        lifecycle_hash=lifecycle_hash,
        sealed_at=datetime.now(timezone.utc).isoformat(),
    )


# ---------------------------------------------------------------------------
# Persistence store protocol + reference implementation
# ---------------------------------------------------------------------------


@runtime_checkable
class ScenaPersistenceStore(Protocol):
    """Abstract storage backend for WARM/COLD scena records."""

    def read(self, run_id: str) -> ScenaRecord | None: ...

    def write(self, run_id: str, record: ScenaRecord) -> None: ...

    def delete(self, run_id: str) -> None: ...

    def exists(self, run_id: str) -> bool: ...


class InMemoryScenaPersistenceStore:
    """Reference in-memory persistence store for testing and runtime use.

    Satisfies the ``ScenaPersistenceStore`` protocol without subclassing.
    """

    def __init__(self) -> None:
        self._records: dict[str, ScenaRecord] = {}

    def read(self, run_id: str) -> ScenaRecord | None:
        return self._records.get(run_id)

    def write(self, run_id: str, record: ScenaRecord) -> None:
        self._records[run_id] = record

    def delete(self, run_id: str) -> None:
        self._records.pop(run_id, None)

    def exists(self, run_id: str) -> bool:
        return run_id in self._records

    def all_run_ids(self) -> list[str]:
        return sorted(self._records)


# ---------------------------------------------------------------------------
# Governance context for retrieval/promotion (ticket §7)
# ---------------------------------------------------------------------------


AttachDiagnosticFn = Callable[[dict[str, Any]], None]


@dataclass(slots=True)
class RetrievalGovernanceContext:
    """Governance and security policy context for scena retrieval and promotion.

    Fields:
      - ``workspace_id``          — requester workspace; None = skip workspace check
      - ``trust_level``           — requester trust level
      - ``posture``               — active security posture
      - ``allow_cross_workspace`` — permit cross-workspace scena retrieval
      - ``allow_untrusted_promotion`` — permit untrusted scenas in high-trust postures
      - ``allow_purged_retrieval`` — permit loading PURGED scenas (audit/admin only)
    """

    attach_diagnostic: AttachDiagnosticFn | None = None
    workspace_id: str | None = None
    trust_level: str = "authorized"
    posture: str = "default"
    allow_cross_workspace: bool = False
    allow_untrusted_promotion: bool = True
    allow_purged_retrieval: bool = False
    registry_hub: Any | None = None


# ---------------------------------------------------------------------------
# Retrieval API (ticket §6.1)
# ---------------------------------------------------------------------------


def load_scena(
    run_id: str,
    store: ScenaPersistenceStore,
    *,
    governance_context: RetrievalGovernanceContext | None = None,
) -> ScenaRecord:
    """Load a scena from WARM or COLD storage and enforce all invariants.

    Pipeline:
      1. Read from store (ScenaPersistenceError on I/O failure).
      2. Verify canonical hash (ScenaTamperError on mismatch).
      3. Block PURGED scena unless ``allow_purged_retrieval`` (PermissionError + X7C43).
      4. Enforce workspace boundary unless ``allow_cross_workspace`` (PermissionError + X7C44).
      5. Enforce trust/posture policy (PermissionError + X7C45).
      6. Return verified ScenaRecord.

    Raises:
        ScenaNotFoundError      — run_id absent from store.
        ScenaTamperError        — integrity check failed; tamper suspected.
        ScenaPersistenceError   — store read raised an unexpected error.
        PermissionError         — governance or security policy blocked retrieval.
    """
    ctx = governance_context or RetrievalGovernanceContext()

    # Step 1: read
    try:
        record = store.read(run_id)
    except Exception as exc:
        _emit_retrieval_diag(
            ctx, "X7C40", "error", run_id, "scena_load",
            "Store read failed during scena retrieval", {"error": str(exc)},
        )
        raise ScenaPersistenceError(
            f"Failed to read scena '{run_id}' from store: {exc}"
        ) from exc

    if record is None:
        _emit_retrieval_diag(
            ctx, "X7C41", "error", run_id, "scena_load",
            "Scena not found in persistence store", {},
        )
        raise ScenaNotFoundError(run_id)

    # Step 2: integrity verification
    if not verify_integrity(record):
        _emit_retrieval_diag(
            ctx, "X7C42", "error", run_id, "scena_load",
            "Scena integrity verification failed — tamper detected",
            {"stored_hash": record.canonical_hash},
        )
        raise ScenaTamperError(
            f"Scena '{run_id}' failed integrity check; canonical hash mismatch (X7C42)"
        )

    if ctx.registry_hub is not None:
        evaluate_retrieval = getattr(ctx.registry_hub, "evaluate_scena_persistence_retrieval", None)
        if callable(evaluate_retrieval):
            evaluate_retrieval(
                operation="scena_retrieval",
                run_id=run_id,
                metadata_extensions=dict(record.metadata_extensions),
                workspace_id=ctx.workspace_id,
                posture=ctx.posture,
                security_level=ctx.trust_level,
                scenario_payload={
                    "run_id": record.run_id,
                    "canonical_hash": record.canonical_hash,
                    "scena_config": dict(record.scena_config),
                },
            )

    # Step 3: PURGED lifecycle block
    lifecycle = record.metadata_extensions.get("scena_lifecycle_contract", {})
    state = str(lifecycle.get("state", "PENDING")) if isinstance(lifecycle, dict) else "PENDING"
    if state == ScenaLifecycleState.PURGED.value and not ctx.allow_purged_retrieval:
        _emit_retrieval_diag(
            ctx, "X7C43", "error", run_id, "scena_load",
            "Retrieval of PURGED scena is blocked", {"state": state},
        )
        raise PermissionError(
            f"Scena '{run_id}' is PURGED and cannot be retrieved (X7C43)"
        )

    # Step 4: workspace boundary
    if ctx.workspace_id is not None:
        governance = record.metadata_extensions.get("governance_contract", {})
        scena_workspace = (
            str(governance.get("workspace_id", ""))
            if isinstance(governance, dict) else ""
        )
        if scena_workspace and scena_workspace != ctx.workspace_id and not ctx.allow_cross_workspace:
            _emit_retrieval_diag(
                ctx, "X7C44", "error", run_id, "scena_load",
                "Cross-workspace scena retrieval blocked by security policy",
                {"scena_workspace": scena_workspace, "requester_workspace": ctx.workspace_id},
            )
            raise PermissionError(
                f"Scena '{run_id}' belongs to workspace '{scena_workspace}'; "
                f"cross-workspace retrieval is not permitted (X7C44)"
            )

    # Step 5: trust/posture
    security = record.metadata_extensions.get("security_contract", {})
    scena_trust = (
        str(security.get("trust_level", "authorized"))
        if isinstance(security, dict) else "authorized"
    )
    posture = ctx.posture.lower()
    if (
        scena_trust in {"untrusted", "guest"}
        and posture in {"high_trust", "strict"}
        and not ctx.allow_untrusted_promotion
    ):
        _emit_retrieval_diag(
            ctx, "X7C45", "error", run_id, "scena_load",
            "Retrieval of untrusted scena blocked in high-trust posture",
            {"trust_level": scena_trust, "posture": ctx.posture},
        )
        raise PermissionError(
            f"Scena '{run_id}' has trust level '{scena_trust}' which is "
            f"blocked in posture '{ctx.posture}' (X7C45)"
        )

    return record


# ---------------------------------------------------------------------------
# Persistence write helper
# ---------------------------------------------------------------------------


def persist_scena_artifact(
    artifact: ScenaStoredArtifact,
    store: ScenaPersistenceStore,
    *,
    run_id: str,
    governance_context: RetrievalGovernanceContext | None = None,
) -> ScenaRecord:
    """Serialize a ScenaStoredArtifact and persist it to the given store.

    Returns the resulting ScenaRecord with its canonical_hash.

    Raises:
        ScenaPersistenceError — if serialization or store write fails.
    """
    ctx = governance_context or RetrievalGovernanceContext()
    try:
        if ctx.registry_hub is not None:
            evaluate_persistence = getattr(ctx.registry_hub, "evaluate_scena_persistence_retrieval", None)
            if callable(evaluate_persistence):
                evaluate_persistence(
                    operation="scena_persistence",
                    run_id=run_id,
                    metadata_extensions=dict(artifact.metadata_extensions),
                    workspace_id=ctx.workspace_id,
                    posture=ctx.posture,
                    security_level=ctx.trust_level,
                    scenario_payload={
                        "run_id": artifact.config.run_id,
                        "assembly_id": artifact.config.assembly_id,
                        "parameters_hash": artifact.config.parameters_hash,
                    },
                )
        record = serialize_scena(
            artifact.config, artifact.capabilities, artifact.metadata_extensions
        )
        store.write(run_id, record)
    except Exception as exc:
        _emit_retrieval_diag(
            ctx, "X7C46", "error", run_id, "scena_persist",
            "Failed to persist scena artifact", {"error": str(exc)},
        )
        raise ScenaPersistenceError(
            f"Failed to persist scena '{run_id}': {exc}"
        ) from exc
    return record


# ---------------------------------------------------------------------------
# Promotion from store (ticket §6.2)
# ---------------------------------------------------------------------------


def promote_scena_from_store(
    run_id: str,
    store: ScenaPersistenceStore,
    registry: Any,
    *,
    governance_context: RetrievalGovernanceContext | None = None,
) -> ScenaRecord:
    """Load, verify, validate, and materialize a scena from WARM/COLD into HOT tier.

    Pipeline (ticket §6.2):
      1. Load + verify + governance check via ``load_scena``.
      2. Validate lifecycle: PURGED scena cannot be promoted.
      3. Reconstruct ``ScenaConfig`` and ``ScenaCapabilityContract`` from record.
      4. Attach ``persistence_contract`` promotion metadata.
      5. Call ``registry.register(...)`` to materialize into HOT tier.

    Raises all errors surfaced by ``load_scena`` plus:
        PermissionError — if the scena is PURGED.
    """
    ctx = governance_context or RetrievalGovernanceContext()

    # Steps 1: load → verify → governance
    record = load_scena(run_id, store, governance_context=ctx)

    # Step 2: lifecycle guard before materialization
    lifecycle = record.metadata_extensions.get("scena_lifecycle_contract", {})
    state = str(lifecycle.get("state", "PENDING")) if isinstance(lifecycle, dict) else "PENDING"
    if state == ScenaLifecycleState.PURGED.value:
        _emit_retrieval_diag(
            ctx, "X7C47", "error", run_id, "scena_promotion",
            "Cannot promote PURGED scena into HOT tier", {"state": state},
        )
        raise PermissionError(
            f"Scena '{run_id}' is PURGED and cannot be promoted into HOT tier (X7C47)"
        )

    # Step 3: reconstruct ScenaConfig from serialized dict
    cfg_dict = dict(record.scena_config)
    created_at_str = str(cfg_dict.get("created_at", ""))
    try:
        created_at = datetime.fromisoformat(created_at_str)
    except (ValueError, TypeError):
        created_at = datetime.now(timezone.utc)

    config = ScenaConfig(
        run_id=record.run_id,
        assembly_id=record.assembly_id,
        parameters_hash=record.parameters_hash,
        created_at=created_at,
        owner=record.owner,
        version=record.version,
        posture=str(cfg_dict.get("posture", "default")),
    )

    # Reconstruct ScenaCapabilityContract from serialized dict
    caps_dict = dict(record.capabilities_contract)
    caps: ScenaCapabilityContract | None
    if caps_dict:
        caps = ScenaCapabilityContract(
            required_providers=frozenset(caps_dict.get("required_providers") or []),
            required_personas=frozenset(caps_dict.get("required_personas") or []),
            required_pipes=frozenset(caps_dict.get("required_pipes") or []),
            required_posture=caps_dict.get("required_posture"),
            supports_streaming=bool(caps_dict.get("supports_streaming", False)),
            input_schema=caps_dict.get("input_schema"),
            output_schema=caps_dict.get("output_schema"),
        )
    else:
        caps = None

    # Step 4: attach promotion metadata
    meta = dict(record.metadata_extensions)
    lifecycle_meta = dict(meta.get("scena_lifecycle_contract", {}))
    lifecycle_meta["storage_tier"] = ScenaStorageTier.HOT.value
    lifecycle_meta["replay_eligible"] = True
    meta["scena_lifecycle_contract"] = lifecycle_meta
    meta["persistence_contract"] = {
        "promoted_from_store": True,
        "canonical_hash": record.canonical_hash,
        "promotion_source": "persistence_store",
    }

    if ctx.registry_hub is not None:
        evaluate_materialization = getattr(ctx.registry_hub, "evaluate_scena_ingestion_materialization", None)
        if callable(evaluate_materialization):
            evaluate_materialization(
                operation="scena_materialization",
                run_id=run_id,
                config=config,
                capabilities=caps,
                metadata_extensions=meta,
                workspace_id=ctx.workspace_id,
                posture=ctx.posture,
                security_level=ctx.trust_level,
            )

    # Step 5: materialize into HOT tier
    registry.register(
        run_id,
        config,
        capabilities=caps,
        metadata_extensions=meta,
        boundary="scena_persistence_promotion",
        source="persistence_promotion",
        namespace="scena",
    )

    return record


# ---------------------------------------------------------------------------
# Internal diagnostic emitter
# ---------------------------------------------------------------------------


def _emit_retrieval_diag(
    ctx: RetrievalGovernanceContext,
    code: str,
    severity: str,
    run_id: str,
    boundary: str,
    message: str,
    details: dict[str, Any],
) -> None:
    if ctx.attach_diagnostic is None:
        return
    ctx.attach_diagnostic({
        "code": code,
        "severity": severity,
        "boundary": boundary,
        "category": "scenas",
        "entry_id": run_id,
        "message": message,
        "details": details,
    })
