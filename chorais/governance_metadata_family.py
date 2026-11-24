from __future__ import annotations

from typing import Any, Mapping, TypedDict


CANONICAL_GOVERNANCE_SCHEMA_VERSION = "chorais-governance:1.0.0"


class GovernanceMetadata(TypedDict):
    governanceId: str
    governance_schema_version: str
    namespace: str
    policySet: str


LEGACY_GOVERNANCE_FIELDS: frozenset[str] = frozenset(
    {
        "governance_metadata",
        "governanceMetadataShadow",
        "governance_profile",
        "governanceProfile",
        "governance_tranche",
        "governanceTranche",
        "governanceEnvelope",
    }
)


def find_legacy_governance_fields(payload: Mapping[str, Any]) -> tuple[str, ...]:
    return tuple(sorted(key for key in payload.keys() if str(key) in LEGACY_GOVERNANCE_FIELDS))


def ensure_canonical_governance_metadata(payload: Mapping[str, Any], *, context: str) -> GovernanceMetadata:
    # G3-C1 compatibility surface normalisation: only one governance metadata family is accepted.
    legacy = find_legacy_governance_fields(payload)
    if legacy:
        raise ValueError(
            f"Legacy governance fields are not allowed at {context}: {', '.join(legacy)}"
        )

    required = (
        "governanceId",
        "governance_schema_version",
        "namespace",
        "policySet",
    )
    missing = [name for name in required if not str(payload.get(name) or "").strip()]
    if missing:
        raise ValueError(
            f"Missing canonical governance metadata fields at {context}: {', '.join(missing)}"
        )

    return {
        "governanceId": str(payload["governanceId"]).strip(),
        "governance_schema_version": str(payload["governance_schema_version"]).strip(),
        "namespace": str(payload["namespace"]).strip(),
        "policySet": str(payload["policySet"]).strip(),
    }


# Fields the admission execution-context governance envelope consumes on the runtime
# provider seams — both derivation sites mirror this tuple
# (runtime/persona_executor.py::_build_admission_persona_provider_metadata and
# runtime/provider_runtime.py::_build_admission_provider_metadata).
ADMISSION_CONTEXT_ENVELOPE_FIELDS: tuple[str, ...] = (
    "governance_schema_version",
    "governanceId",
    "governance_profile_id",
    "posture_ref",
)


def build_context_governance_envelope(
    governance_decoration: Mapping[str, Any],
) -> dict[str, Any] | None:
    """N2 production governance ingress: project an authored governance
    decoration onto the admission execution-context envelope shape.

    Batch N ruling (2026-10-06): authoring is opt-in at the
    production-decorated seam — the delegated execution path, which already
    requires governance carriage (CR-08). Emits only canonical envelope field
    names (never legacy governance fields) and requires an authoritative
    ``governance_schema_version``; without one it returns None (no authoring)
    so the CR-08 refusal for ungoverned artefacts stays loud. Enforcement
    itself remains with the admission gate (single enforcement authority) — this
    builder never upgrades or invents governance content.
    """
    envelope: dict[str, Any] = {}
    for field in ADMISSION_CONTEXT_ENVELOPE_FIELDS:
        value = governance_decoration.get(field)
        if value is not None and str(value).strip():
            envelope[field] = str(value).strip()
    allowlist = governance_decoration.get("provider_allowlist")
    if isinstance(allowlist, (list, tuple, set, frozenset)):
        envelope["provider_allowlist"] = [
            str(item).strip() for item in allowlist if str(item).strip()
        ]
    elif isinstance(allowlist, str) and allowlist.strip():
        envelope["provider_allowlist"] = [allowlist.strip()]
    if not str(envelope.get("governance_schema_version") or "").strip():
        return None
    return envelope
