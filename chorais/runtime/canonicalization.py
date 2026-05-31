"""X.8.17 Evaluator -> Runtime canonicalization.

Governance-only canonicalization helpers that project evaluator output payloads
into X.8.14 runtime object shapes. This module is intentionally side-effect
free and non-enforcing; X.9.x owns enforcement decisions.

X.8.17R remediation hardens this module to explicit-only canonicalization:
- no implicit persona/cluster inference
- no synthetic governance defaults
- no implicit governance schema version/namespace/policySet defaults
- structural errors for missing required canonical fields
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Mapping

from chorais.governance_metadata_family import (
    ensure_canonical_governance_metadata,
    find_legacy_governance_fields,
)

from .governance_provider_pipe_contract import (
    PipeMetadata,
    ProviderMetadata,
)
from .governance_profile_resolver import validate_runtime_governance_admissibility
from .governance_defaults import (
    resolve_runtime_governance_posture,
    runtime_governance_defaults_from_mapping,
)
from .runtime_classes import (
    ClusterContext,
    PersonaContext,
    PipeRef,
    ProviderRef,
    RuntimeGovernanceMetadata,
    RuntimeStep,
)


class CanonicalizationStructureError(ValueError):
    """Raised when evaluator output is missing required canonical fields."""


@dataclass(frozen=True, slots=True)
class RuntimeCanonicalizationResult:
    """X.8.17 canonicalization output for runtime handoff surfaces."""

    runtimeSteps: tuple[RuntimeStep, ...]


def canonicalize_evaluator_output_to_runtime_steps(
    evaluator_output: Mapping[str, Any],
) -> tuple[RuntimeStep, ...]:
    """X.8.17 canonicalize evaluator output mappings to RuntimeStep objects.

    Input:
    - evaluator output maps (resolved plan/stages + binding metadata).

    Output:
    - canonical X.8.14 RuntimeStep tuple for runtime ingestion.

    Notes:
    - deterministic and side-effect free
    - no allow/deny decisions (enforcement deferred to X.9.x)
    """

    # G3-C1 compatibility surface normalisation: reject legacy governance keys
    # instead of auto-converting mixed metadata families.
    _reject_legacy_governance_fields(evaluator_output, context="evaluator_output")
    governance_profile_id = _require_string(
        evaluator_output,
        "governance_profile_id",
        context="evaluator_output",
    )
    defaults = runtime_governance_defaults_from_mapping(evaluator_output)
    # G-S1 shadow-API remediation: evaluator payload must already be canonical;
    # no shadow compatibility projection is performed at this boundary.
    stage_payloads = _resolve_stage_payloads(evaluator_output)
    runtime_metadata = _require_mapping(
        evaluator_output,
        "runtime_metadata",
        context="evaluator_output",
    )
    _reject_legacy_governance_fields(runtime_metadata, context="evaluator_output.runtime_metadata")
    runtime_governance = runtime_metadata.get("governanceMetadata")
    if runtime_governance is not None and not isinstance(runtime_governance, Mapping):
        raise CanonicalizationStructureError(
            "Missing or invalid mapping 'governanceMetadata' at evaluator_output.runtime_metadata"
        )
    bindings = _require_mapping(
        runtime_metadata,
        "bindings",
        context="evaluator_output.runtime_metadata",
    )
    provider_map = _require_mapping(
        bindings,
        "provider_metadata",
        context="evaluator_output.runtime_metadata.bindings",
    )
    pipe_map = _require_mapping(
        bindings,
        "pipe_metadata",
        context="evaluator_output.runtime_metadata.bindings",
    )

    steps: list[RuntimeStep] = []
    for index, stage_payload in enumerate(stage_payloads):
        stage_context = f"runtime_steps[{index}]"
        stage_map = _as_mapping(stage_payload)
        _reject_legacy_governance_fields(stage_map, context=stage_context)
        step_id = _require_string(
            stage_map,
            "step_id",
            context=stage_context,
        )
        stage_id = _require_string(
            stage_map,
            "stage_id",
            context=stage_context,
        )
        legacy_id = stage_map.get("id")
        if isinstance(legacy_id, str) and legacy_id.strip() and legacy_id.strip() != step_id:
            raise CanonicalizationStructureError(
                f"id/step_id mismatch at {stage_context}: "
                f"id='{legacy_id.strip()}', step_id='{step_id}'"
            )
        stage_governance_profile_id = _require_string(
            stage_map,
            "governance_profile_id",
            context=stage_context,
        )
        if stage_governance_profile_id != governance_profile_id:
            raise CanonicalizationStructureError(
                f"governance_profile_id mismatch at {stage_context}: "
                f"expected '{governance_profile_id}', got '{stage_governance_profile_id}'"
            )

        governance_payload = stage_map.get("governanceMetadata")
        if governance_payload is not None and not isinstance(governance_payload, Mapping):
            raise CanonicalizationStructureError(
                f"governanceMetadata must be a mapping at {stage_context}"
            )

        governance: RuntimeGovernanceMetadata | None = None
        governed_flow = False
        if isinstance(governance_payload, Mapping):
            # G3-R1 runtime context compatibility: explicit governed payloads must
            # already be canonical and cannot be synthesized.
            _reject_legacy_governance_fields(
                governance_payload,
                context=f"{stage_context}.governanceMetadata",
            )
            canonical_governance = ensure_canonical_governance_metadata(
                governance_payload,
                context=f"{stage_context}.governanceMetadata",
            )
            governance = RuntimeGovernanceMetadata(
                governanceId=_require_string(
                    canonical_governance,
                    "governanceId",
                    context=f"{stage_context}.governanceMetadata",
                ),
                governance_schema_version=_require_string(
                    canonical_governance,
                    "governance_schema_version",
                    context=f"{stage_context}.governanceMetadata",
                ),
                namespace=_require_string(
                    canonical_governance,
                    "namespace",
                    context=f"{stage_context}.governanceMetadata",
                ),
                policySet=_require_string(
                    canonical_governance,
                    "policySet",
                    context=f"{stage_context}.governanceMetadata",
                ),
            )
            governed_flow = True
        else:
            posture = resolve_runtime_governance_posture(
                explicit_governance_schema_version=None,
                explicit_governance_metadata=None,
                defaults=defaults,
                governance_profile_id=governance_profile_id,
                namespace="runtime",
                policy_set=governance_profile_id,
            )
            if posture.governance_schema_version:
                canonical_governance = ensure_canonical_governance_metadata(
                    posture.governanceMetadata,
                    context=f"{stage_context}.governanceMetadata",
                )
                governance = RuntimeGovernanceMetadata(
                    governanceId=_require_string(
                        canonical_governance,
                        "governanceId",
                        context=f"{stage_context}.governanceMetadata",
                    ),
                    governance_schema_version=_require_string(
                        canonical_governance,
                        "governance_schema_version",
                        context=f"{stage_context}.governanceMetadata",
                    ),
                    namespace=_require_string(
                        canonical_governance,
                        "namespace",
                        context=f"{stage_context}.governanceMetadata",
                    ),
                    policySet=_require_string(
                        canonical_governance,
                        "policySet",
                        context=f"{stage_context}.governanceMetadata",
                    ),
                )
                governed_flow = True

        if governed_flow and governance is not None and governance.governanceId != governance_profile_id:
            raise CanonicalizationStructureError(
                f"governanceMetadata.governanceId mismatch at {stage_context}: "
                f"expected '{governance_profile_id}', got '{governance.governanceId}'"
            )

        step_namespace = _optional_string(stage_map, "namespace", context=stage_context)
        if step_namespace is None:
            step_namespace = governance.namespace if governance is not None else "runtime"

        persona_id = _require_string(
            stage_map,
            "personaId",
            context=stage_context,
        )
        cluster_id = _require_string(
            stage_map,
            "clusterId",
            context=stage_context,
        )
        provider_ref: ProviderRef | None = None
        provider_name = _optional_string(
            stage_map,
            "providerName",
            context=stage_context,
        )
        if provider_name is not None:
            provider_payload = _require_mapping(
                provider_map,
                provider_name,
                context="evaluator_output.runtime_metadata.bindings.provider_metadata",
            )
            provider_metadata = _build_provider_metadata(
                provider_name=provider_name,
                provider_payload=provider_payload,
                context=f"{stage_context}.providerRef",
            )
            provider_ref = ProviderRef(
                name=provider_name,
                namespace=provider_metadata.namespace,
                metadata=provider_metadata,
            )
            if governance is not None:
                _require_namespace_consistency(
                    expected_namespace=governance.namespace,
                    actual_namespace=provider_ref.namespace,
                    context=f"{stage_context}.providerRef.namespace",
                )

        pipe_ref: PipeRef | None = None
        pipe_name = _optional_string(
            stage_map,
            "pipeName",
            context=stage_context,
        )
        if pipe_name is not None:
            pipe_payload = _require_mapping(
                pipe_map,
                pipe_name,
                context="evaluator_output.runtime_metadata.bindings.pipe_metadata",
            )
            pipe_metadata = _build_pipe_metadata(
                pipe_name=pipe_name,
                pipe_payload=pipe_payload,
                context=f"{stage_context}.pipeRef",
            )
            pipe_ref = PipeRef(
                name=pipe_name,
                namespace=pipe_metadata.namespace,
                metadata=pipe_metadata,
            )
            if governance is not None:
                _require_namespace_consistency(
                    expected_namespace=governance.namespace,
                    actual_namespace=pipe_ref.namespace,
                    context=f"{stage_context}.pipeRef.namespace",
                )

        if governance is not None:
            try:
                validate_runtime_governance_admissibility(
                    governance_profile_id=governance_profile_id,
                    governance_metadata={
                        "governanceId": governance.governanceId,
                        "governance_schema_version": governance.governance_schema_version,
                        "namespace": governance.namespace,
                        "policySet": governance.policySet,
                    },
                    namespace_hint=governance.namespace,
                    provider_name=provider_name,
                    pipe_name=pipe_name,
                    persona_id=persona_id,
                    cluster_id=cluster_id,
                )
            except ValueError as exc:
                raise CanonicalizationStructureError(
                    f"Invalid governance admissibility at {stage_context}: {exc}"
                ) from exc

        persona_context = PersonaContext(
            id=persona_id,
            namespace=step_namespace,
            governanceMetadata=governance,
        )
        cluster_context = ClusterContext(
            id=cluster_id,
            namespace=step_namespace,
            governanceMetadata=governance,
        )

        steps.append(
            RuntimeStep(
                id=step_id,
                stage_id=stage_id,
                namespace=step_namespace,
                governanceMetadata=governance,
                providerRef=provider_ref,
                pipeRef=pipe_ref,
                personaContext=persona_context,
                clusterContext=cluster_context,
            )
        )
    return tuple(steps)


def _reject_legacy_governance_fields(payload: Mapping[str, Any], *, context: str) -> None:
    legacy_fields = find_legacy_governance_fields(payload)
    if legacy_fields:
        raise CanonicalizationStructureError(
            f"Legacy governance fields are not allowed at {context}: {', '.join(legacy_fields)}"
        )


def canonicalize_evaluator_output(
    evaluator_output: Mapping[str, Any],
) -> RuntimeCanonicalizationResult:
    """X.8.17 canonicalization wrapper returning structured runtime payload."""

    return RuntimeCanonicalizationResult(
        runtimeSteps=canonicalize_evaluator_output_to_runtime_steps(evaluator_output)
    )


def _resolve_stage_payloads(evaluator_output: Mapping[str, Any]) -> tuple[Mapping[str, Any], ...]:
    explicit_steps = evaluator_output.get("runtime_steps")
    if isinstance(explicit_steps, (list, tuple)):
        if len(explicit_steps) == 0:
            raise CanonicalizationStructureError(
                "Missing or invalid 'runtime_steps' at evaluator_output"
            )
        return tuple(_as_mapping(item) for item in explicit_steps)
    raise CanonicalizationStructureError(
        "Missing or invalid 'runtime_steps' at evaluator_output"
    )


def _build_provider_metadata(
    *,
    provider_name: str,
    provider_payload: Mapping[str, Any],
    context: str,
) -> ProviderMetadata:
    capability_tags = _require_string_sequence(
        provider_payload,
        "capabilityTags",
        context=context,
    )
    persona_compatibility = _require_string_sequence(
        provider_payload,
        "personaCompatibility",
        context=context,
    )
    cluster_compatibility = _require_optional_string_sequence(
        provider_payload,
        "clusterCompatibility",
        context=context,
    )
    policy_set = _require_string_sequence(
        provider_payload,
        "policySet",
        context=context,
    )

    return ProviderMetadata(
        providerName=provider_name,
        governance_schema_version=_require_string(
            provider_payload,
            "governance_schema_version",
            context=context,
        ),
        namespace=_require_string(
            provider_payload,
            "namespace",
            context=context,
        ),
        governanceId=_require_string(
            provider_payload,
            "governanceId",
            context=context,
        ),
        capabilityTags=capability_tags,
        safetyLevel=_require_safety_level(
            provider_payload,
            "safetyLevel",
            context=context,
        ),
        personaCompatibility=persona_compatibility,
        clusterCompatibility=cluster_compatibility,
        policySet=policy_set,
    )


def _build_pipe_metadata(
    *,
    pipe_name: str,
    pipe_payload: Mapping[str, Any],
    context: str,
) -> PipeMetadata:
    capability_tags = _require_string_sequence(
        pipe_payload,
        "capabilityTags",
        context=context,
    )
    persona_compatibility = _require_string_sequence(
        pipe_payload,
        "personaCompatibility",
        context=context,
    )
    cluster_compatibility = _require_optional_string_sequence(
        pipe_payload,
        "clusterCompatibility",
        context=context,
    )
    policy_set = _require_string_sequence(
        pipe_payload,
        "policySet",
        context=context,
    )

    return PipeMetadata(
        pipeName=pipe_name,
        governance_schema_version=_require_string(
            pipe_payload,
            "governance_schema_version",
            context=context,
        ),
        namespace=_require_string(
            pipe_payload,
            "namespace",
            context=context,
        ),
        governanceId=_require_string(
            pipe_payload,
            "governanceId",
            context=context,
        ),
        capabilityTags=capability_tags,
        safetyLevel=_require_safety_level(
            pipe_payload,
            "safetyLevel",
            context=context,
        ),
        personaCompatibility=persona_compatibility,
        clusterCompatibility=cluster_compatibility,
        policySet=policy_set,
    )


def _tuple_of_strings(value: Any) -> tuple[str, ...] | None:
    if value is None:
        return None
    if not isinstance(value, (list, tuple)):
        return None
    result: list[str] = []
    for item in value:
        if not isinstance(item, str):
            return None
        candidate = item.strip()
        if not candidate:
            return None
        result.append(candidate)
    return tuple(result)


def _as_mapping(value: Any) -> Mapping[str, Any]:
    if isinstance(value, Mapping):
        return value
    raise CanonicalizationStructureError("Runtime step payload must be a mapping")


def _require_namespace_consistency(
    *,
    expected_namespace: str,
    actual_namespace: str,
    context: str,
) -> None:
    if expected_namespace != actual_namespace:
        raise CanonicalizationStructureError(
            f"Namespace mismatch at {context}: expected '{expected_namespace}', got '{actual_namespace}'"
        )


def _require_mapping(source: Mapping[str, Any], key: str, *, context: str) -> Mapping[str, Any]:
    value = source.get(key)
    if isinstance(value, Mapping):
        return value
    raise CanonicalizationStructureError(
        f"Missing or invalid mapping '{key}' at {context}"
    )


def _require_string(source: Mapping[str, Any], key: str, *, context: str) -> str:
    value = source.get(key)
    if isinstance(value, str):
        candidate = value.strip()
        if candidate:
            return candidate
    raise CanonicalizationStructureError(
        f"Missing or invalid string '{key}' at {context}"
    )


def _optional_string(source: Mapping[str, Any], key: str, *, context: str) -> str | None:
    if key not in source:
        return None
    value = source.get(key)
    if value is None:
        return None
    if isinstance(value, str):
        candidate = value.strip()
        if candidate:
            return candidate
    raise CanonicalizationStructureError(
        f"Missing or invalid string '{key}' at {context}"
    )


def _require_string_sequence(
    source: Mapping[str, Any],
    key: str,
    *,
    context: str,
) -> tuple[str, ...]:
    value = source.get(key)
    parsed = _tuple_of_strings(value)
    if parsed is None:
        raise CanonicalizationStructureError(
            f"Missing or invalid string sequence '{key}' at {context}"
        )
    return parsed


def _require_optional_string_sequence(
    source: Mapping[str, Any],
    key: str,
    *,
    context: str,
) -> tuple[str, ...] | None:
    if key not in source:
        raise CanonicalizationStructureError(
            f"Missing required field '{key}' at {context}"
        )
    value = source.get(key)
    if value is None:
        return None
    parsed = _tuple_of_strings(value)
    if parsed is None:
        raise CanonicalizationStructureError(
            f"Invalid optional string sequence '{key}' at {context}"
        )
    return parsed


def _require_safety_level(
    source: Mapping[str, Any],
    key: str,
    *,
    context: str,
) -> str:
    value = _require_string(source, key, context=context)
    if value not in {"safe", "restricted", "forbidden"}:
        raise CanonicalizationStructureError(
            f"Invalid safety level '{key}' at {context}: {value}"
        )
    return value


__all__ = [
    "CanonicalizationStructureError",
    "RuntimeCanonicalizationResult",
    "canonicalize_evaluator_output",
    "canonicalize_evaluator_output_to_runtime_steps",
]
