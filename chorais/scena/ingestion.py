"""X.8.1.L canonical scena creation and ingestion helpers.

All scena sources converge through parse -> validate -> construct -> metadata -> register.
Lifecycle/storage semantics are delegated to ADR-0058 and enforced by ScenaRegistry.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from hashlib import sha256
from json import dumps
from typing import Any, Callable, Mapping
from uuid import uuid4

from chorais.scena.registry import (
    ScenaCapabilityContract,
    ScenaConfig,
)


RegisterScenaFn = Callable[
    [
        str,
        ScenaConfig,
        ScenaCapabilityContract | None,
        dict[str, Any],
        str,
        str,
    ],
    Any,
]

AttachDiagnosticFn = Callable[[dict[str, Any]], None]


@dataclass(slots=True)
class GovernanceContext:
    """Context and policy inputs for scena creation/ingestion."""

    register_scena: RegisterScenaFn
    attach_diagnostic: AttachDiagnosticFn | None = None
    source_type: str = "runtime"
    source_id: str = "runtime"
    source_uri: str = "runtime://create"
    trust_level: str = "authorized"
    posture: str = "default"
    allow_scena_creation: bool = True
    allowed_assemblies: set[str] | None = None
    forbidden_parameter_keys: set[str] = field(default_factory=set)
    registry_hub: Any | None = None


def create_scena(
    assembly_id: str,
    parameters: dict[str, Any],
    *,
    owner: str,
    workspace_id: str | None,
    governance_context: GovernanceContext,
    version: str,
) -> str:
    """Creates a new scena, assigns a run_id, constructs metadata, and registers it.

    PC-2 fail-closed versioning (ADR-0151): the scena version is declared by
    the caller; there is no silent default.
    """
    _validate_creation_inputs(
        assembly_id=assembly_id,
        parameters=parameters,
        governance_context=governance_context,
        entry_id=assembly_id,
        boundary="runtime_scena_creation",
    )

    run_id = str(uuid4())
    now = datetime.now(timezone.utc)
    params_hash = _compute_parameters_hash(parameters)
    config = ScenaConfig(
        run_id=run_id,
        assembly_id=assembly_id,
        parameters_hash=params_hash,
        created_at=now,
        owner=owner,
        version=version,
        posture=governance_context.posture,
    )
    caps = _build_capabilities(parameters)
    metadata = _build_metadata_extensions(
        run_id=run_id,
        assembly_id=assembly_id,
        parameters=parameters,
        owner=owner,
        workspace_id=workspace_id,
        governance_context=governance_context,
        state="PENDING",
        storage_tier="HOT",
    )
    if governance_context.registry_hub is not None:
        evaluate_creation = getattr(governance_context.registry_hub, "evaluate_scena_creation", None)
        if callable(evaluate_creation):
            evaluate_creation(
                run_id=run_id,
                config=config,
                capabilities=caps,
                metadata_extensions=metadata,
                workspace_id=workspace_id,
                posture=governance_context.posture,
                security_level=governance_context.trust_level,
            )
    governance_context.register_scena(
        run_id,
        config,
        caps,
        metadata,
        "runtime_scena_creation",
        "runtime_creation",
    )
    return run_id


def ingest_scena_payload(
    payload: Mapping[str, Any],
    *,
    governance_context: GovernanceContext,
    source_type: str,
    source_id: str,
    source_uri: str,
    boundary: str,
) -> str:
    """Ingest scena payload from workspace/stdlib/plugin/runtime source."""
    assembly_id = str(payload.get("assembly_id", "")).strip()
    if not assembly_id:
        raise ValueError("Scena payload requires assembly_id")

    parameters_raw = payload.get("parameters", {})
    if not isinstance(parameters_raw, Mapping):
        raise ValueError("Scena payload parameters must be a mapping")
    parameters = dict(parameters_raw)

    owner = str(payload.get("owner", "system")).strip() or "system"
    workspace_id_value = payload.get("workspace_id")
    workspace_id = str(workspace_id_value) if workspace_id_value is not None else None

    run_id = str(payload.get("run_id", "")).strip() or str(uuid4())
    created_at_raw = payload.get("created_at")
    created_at = created_at_raw if isinstance(created_at_raw, datetime) else datetime.now(timezone.utc)

    _validate_creation_inputs(
        assembly_id=assembly_id,
        parameters=parameters,
        governance_context=governance_context,
        entry_id=run_id,
        boundary=boundary,
    )

    config = ScenaConfig(
        run_id=run_id,
        assembly_id=assembly_id,
        parameters_hash=_compute_parameters_hash(parameters),
        created_at=created_at,
        owner=owner,
        # Fail-closed (ADR-0151): an absent version raises via ScenaConfig.
        version=str(payload.get("version") or ""),
        posture=str(payload.get("posture", governance_context.posture)),
    )

    caps = _build_capabilities(payload.get("capabilities") or parameters)

    lifecycle_raw = payload.get("scena_lifecycle_contract")
    lifecycle = dict(lifecycle_raw) if isinstance(lifecycle_raw, Mapping) else {}
    state = str(lifecycle.get("state", payload.get("state", "PENDING")))
    storage_tier = str(lifecycle.get("storage_tier", payload.get("storage_tier", "HOT")))

    metadata = _build_metadata_extensions(
        run_id=run_id,
        assembly_id=assembly_id,
        parameters=parameters,
        owner=owner,
        workspace_id=workspace_id,
        governance_context=GovernanceContext(
            register_scena=governance_context.register_scena,
            attach_diagnostic=governance_context.attach_diagnostic,
            source_type=source_type,
            source_id=source_id,
            source_uri=source_uri,
            trust_level=governance_context.trust_level,
            posture=governance_context.posture,
            allow_scena_creation=governance_context.allow_scena_creation,
            allowed_assemblies=governance_context.allowed_assemblies,
            forbidden_parameter_keys=set(governance_context.forbidden_parameter_keys),
            registry_hub=governance_context.registry_hub,
        ),
        state=state,
        storage_tier=storage_tier,
    )

    for key in (
        "governance_contract",
        "security_contract",
        "provenance_contract",
        "federation_contract",
        "precedence_contract",
        "scena_lifecycle_contract",
        "materialization_contract",
    ):
        candidate = payload.get(key)
        if isinstance(candidate, Mapping):
            metadata[key].update(dict(candidate))

    if governance_context.registry_hub is not None:
        evaluate_ingestion = getattr(
            governance_context.registry_hub,
            "evaluate_scena_ingestion_materialization",
            None,
        )
        if callable(evaluate_ingestion):
            evaluate_ingestion(
                operation="scena_ingestion",
                run_id=run_id,
                config=config,
                capabilities=caps,
                metadata_extensions=metadata,
                workspace_id=workspace_id,
                posture=governance_context.posture,
                security_level=governance_context.trust_level,
            )

    governance_context.register_scena(
        run_id,
        config,
        caps,
        metadata,
        boundary,
        f"{source_type}_ingestion",
    )
    return run_id


def _compute_parameters_hash(parameters: Mapping[str, Any]) -> str:
    serialized = dumps(parameters, sort_keys=True, separators=(",", ":"), default=str)
    return "sha256:" + sha256(serialized.encode("utf-8")).hexdigest()


def _build_capabilities(source: Mapping[str, Any] | None) -> ScenaCapabilityContract:
    src = dict(source or {})
    return ScenaCapabilityContract(
        required_providers=frozenset(str(item) for item in src.get("required_providers", [])),
        required_personas=frozenset(str(item) for item in src.get("required_personas", [])),
        required_pipes=frozenset(str(item) for item in src.get("required_pipes", [])),
        required_posture=str(src.get("required_posture")) if src.get("required_posture") is not None else None,
        supports_streaming=bool(src.get("supports_streaming", False)),
        input_schema=str(src.get("input_schema")) if src.get("input_schema") is not None else None,
        output_schema=str(src.get("output_schema")) if src.get("output_schema") is not None else None,
    )


def _build_metadata_extensions(
    *,
    run_id: str,
    assembly_id: str,
    parameters: Mapping[str, Any],
    owner: str,
    workspace_id: str | None,
    governance_context: GovernanceContext,
    state: str,
    storage_tier: str,
) -> dict[str, Any]:
    workspace = workspace_id or "workspace"
    source_type = governance_context.source_type
    source_id = governance_context.source_id
    source_uri = governance_context.source_uri
    layer = {
        "runtime": "runtime_hub",
        "workspace": "workspace_overlay",
        "stdlib": "stdlib_default",
        "plugin": "plugin_override",
    }.get(source_type, "runtime_hub")

    return {
        "governance_contract": {
            "owner": owner,
            "assembly_id": assembly_id,
            "workspace_id": workspace,
            "posture": governance_context.posture,
            "allow_scena_creation": governance_context.allow_scena_creation,
            "parameter_keys": sorted(str(k) for k in parameters.keys()),
        },
        "security_contract": {
            "trust_level": governance_context.trust_level,
            "source_type": source_type,
            "workspace_id": workspace,
            "immutable": True,
        },
        "provenance_contract": {
            "source_type": source_type,
            "source_id": source_id,
            "source_uri": source_uri,
            "workspace_id": workspace,
            "owner": owner,
            "assembly_id": assembly_id,
        },
        "federation_contract": {
            "source_id": source_id,
            "source_type": source_type,
            "source_uri": source_uri,
            "trust_level": governance_context.trust_level,
            "precedence_policy": "local-default",
            "conflict_policy": "local-default",
            "federation_boundary": "local",
            "extension_points": [],
            "source_lineage": [source_id],
        },
        "precedence_contract": {
            "layer": layer,
            "source_type": source_type,
            "overlay_depth": 0,
            "override_flags": {"source_loaded": True},
            "precedence_policy": "authoritative",
            "federation_precedence": None,
        },
        "scena_lifecycle_contract": {
            "state": state,
            "storage_tier": storage_tier,
        },
        "materialization_contract": {
            "force_hot": state in {"PENDING", "ACTIVE"},
            "require_governance_inspection": False,
            "immediate_replay": False,
            "referenced_by_active_chain": False,
        },
        "scena_identity_contract": {
            "run_id": run_id,
            "assembly_id": assembly_id,
            "owner": owner,
        },
    }


def _validate_creation_inputs(
    *,
    assembly_id: str,
    parameters: Mapping[str, Any],
    governance_context: GovernanceContext,
    entry_id: str,
    boundary: str,
) -> None:
    if not governance_context.allow_scena_creation:
        _emit_diag(
            governance_context,
            code="X7C20",
            severity="error",
            boundary=boundary,
            entry_id=entry_id,
            message="Scena creation blocked by governance policy",
            details={"assembly_id": assembly_id},
        )
        raise PermissionError("Scena creation is disabled by governance policy")

    if governance_context.allowed_assemblies is not None and assembly_id not in governance_context.allowed_assemblies:
        _emit_diag(
            governance_context,
            code="X7C21",
            severity="error",
            boundary=boundary,
            entry_id=entry_id,
            message="Assembly is not allowed by governance policy",
            details={"assembly_id": assembly_id},
        )
        raise PermissionError(f"Assembly '{assembly_id}' is not allowed")

    forbidden = sorted(key for key in parameters if key in governance_context.forbidden_parameter_keys)
    if forbidden:
        _emit_diag(
            governance_context,
            code="X7C22",
            severity="error",
            boundary=boundary,
            entry_id=entry_id,
            message="Scena parameters contain forbidden governance keys",
            details={"forbidden_keys": forbidden},
        )
        raise PermissionError("Scena parameters violate governance policy")

    source = governance_context.source_type.lower()
    trust = governance_context.trust_level.lower()
    posture = governance_context.posture.lower()
    if source == "plugin" and trust in {"untrusted", "guest"} and posture in {"high_trust", "strict"}:
        _emit_diag(
            governance_context,
            code="X7C30",
            severity="error",
            boundary=boundary,
            entry_id=entry_id,
            message="Untrusted plugin scena is blocked in high-trust posture",
            details={"source_type": source, "trust_level": trust, "posture": posture},
        )
        raise PermissionError("Untrusted plugin scena blocked by security posture")


def _emit_diag(
    context: GovernanceContext,
    *,
    code: str,
    severity: str,
    boundary: str,
    entry_id: str,
    message: str,
    details: dict[str, Any],
) -> None:
    if context.attach_diagnostic is None:
        return
    context.attach_diagnostic(
        {
            "code": code,
            "severity": severity,
            "boundary": boundary,
            "category": "scenas",
            "entry_id": entry_id,
            "message": message,
            "details": details,
        }
    )
