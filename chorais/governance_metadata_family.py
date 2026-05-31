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
