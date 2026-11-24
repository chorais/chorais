"""Admission enforcement contract.

This module defines the deterministic admission gate as a pure contract with
no side effects. It was materialised as the "X.9.1 canonical enforcement
contract" during Branch-0 tranche X.9; the ``X9.E00x`` diagnostic-code
namespace is retained as the wire format for correlation with recorded
decision logs.
"""

from __future__ import annotations

from dataclasses import dataclass, field
import re
from typing import Any, Mapping

from chorais.governance_metadata_family import CANONICAL_GOVERNANCE_SCHEMA_VERSION


_SCHEMA_VERSION_RE = re.compile(r"^(?P<family>[a-zA-Z0-9_.-]+):(?P<major>\d+)\.(?P<minor>\d+)\.(?P<patch>\d+)$")


ADMISSION_ENFORCEMENT_CODE = "X9.E001"
ADMISSION_AUTHORIZATION_CODE = "X9.E002"


@dataclass(frozen=True, slots=True)
class AdmissionDecision:
    """Deterministic output of the admission enforcement gate."""

    allowed: bool
    reason: str
    diagnostics: list[dict[str, Any]] = field(default_factory=list)
    enforcement_code: str = ADMISSION_ENFORCEMENT_CODE


def run_admission_gate(
    context: Mapping[str, Any] | None,
    metadata: Mapping[str, Any] | None,
) -> AdmissionDecision:
    """Run the admission enforcement gate deterministically.

    Enforced rule:
    - governance_schema_version must be present and must be greater than or
      equal to the canonical minimum governance schema version.
    """

    context_map = _as_mapping(context)
    metadata_map = _as_mapping(metadata)

    governed = _is_governed_metadata_context(metadata_map)
    if not governed:
        return AdmissionDecision(
            allowed=True,
            reason="governance_schema_version enforcement not required for ungoverned metadata",
            diagnostics=[],
            enforcement_code=ADMISSION_ENFORCEMENT_CODE,
        )

    observed = _extract_governance_schema_version(metadata_map)
    required = CANONICAL_GOVERNANCE_SCHEMA_VERSION

    if not observed:
        reason = "Missing governance_schema_version"
        return _rejected_result(reason=reason, context=context_map, observed_version="")

    observed_parsed = _parse_version_tuple(observed)
    required_parsed = _parse_version_tuple(required)
    if observed_parsed is None or required_parsed is None:
        reason = "Invalid governance_schema_version"
        return _rejected_result(reason=reason, context=context_map, observed_version=observed)

    observed_family, observed_major, observed_minor, observed_patch = observed_parsed
    required_family, required_major, required_minor, required_patch = required_parsed

    allowed = (
        observed_family == required_family
        and (observed_major, observed_minor, observed_patch)
        >= (required_major, required_minor, required_patch)
    )

    if not allowed:
        reason = "governance_schema_version below minimum required"
        return _rejected_result(reason=reason, context=context_map, observed_version=observed)

    requested_provider = str(context_map.get("requested_provider") or "").strip()
    persona_id = str(context_map.get("persona_id") or "").strip()
    allowlist = _extract_provider_allowlist(metadata_map)
    if requested_provider and persona_id and allowlist and requested_provider not in allowlist:
        reason = "Persona not authorised for provider"
        return _rejected_authz_result(
            reason=reason,
            context=context_map,
            requested_provider=requested_provider,
            allowlist=allowlist,
        )

    return AdmissionDecision(
        allowed=True,
        reason="governance_schema_version accepted",
        diagnostics=[],
        enforcement_code=ADMISSION_ENFORCEMENT_CODE,
    )


def _rejected_result(
    *,
    reason: str,
    context: Mapping[str, Any],
    observed_version: str,
) -> AdmissionDecision:
    diag = {
        "code": ADMISSION_ENFORCEMENT_CODE,
        "severity": "block",
        "message": reason,
        "details": {
            "rule": "governance_schema_version_minimum",
            "call_site": str(context.get("call_site") or "unknown"),
            "category": str(context.get("category") or "unknown"),
            "entry_name": str(context.get("entry_name") or "unknown"),
            "observed_governance_schema_version": observed_version,
            "minimum_governance_schema_version": CANONICAL_GOVERNANCE_SCHEMA_VERSION,
        },
    }
    return AdmissionDecision(
        allowed=False,
        reason=reason,
        diagnostics=[diag],
        enforcement_code=ADMISSION_ENFORCEMENT_CODE,
    )


def _rejected_authz_result(
    *,
    reason: str,
    context: Mapping[str, Any],
    requested_provider: str,
    allowlist: list[str],
) -> AdmissionDecision:
    diag = {
        "code": ADMISSION_AUTHORIZATION_CODE,
        "severity": "block",
        "message": reason,
        "details": {
            "rule": "persona_provider_authorization",
            "call_site": str(context.get("call_site") or "unknown"),
            "category": str(context.get("category") or "unknown"),
            "entry_name": str(context.get("entry_name") or "unknown"),
            "persona_id": str(context.get("persona_id") or "unknown"),
            "requested_provider": requested_provider,
            "provider_allowlist": list(allowlist),
        },
    }
    return AdmissionDecision(
        allowed=False,
        reason=reason,
        diagnostics=[diag],
        enforcement_code=ADMISSION_AUTHORIZATION_CODE,
    )


def _extract_governance_schema_version(metadata: Mapping[str, Any]) -> str:
    governance_contract = _as_mapping(metadata.get("governance_contract"))
    extensions = _as_mapping(governance_contract.get("extensions"))

    return (
        str(governance_contract.get("governance_schema_version") or "").strip()
        or str(extensions.get("governance_schema_version") or "").strip()
        or str(metadata.get("governance_schema_version") or "").strip()
    )


def _is_governed_metadata_context(metadata: Mapping[str, Any]) -> bool:
    if bool(str(metadata.get("governance_schema_version") or "").strip()):
        return True

    governance_contract = _as_mapping(metadata.get("governance_contract"))
    if bool(str(governance_contract.get("governance_schema_version") or "").strip()):
        return True

    governed_markers = (
        "governanceId",
        "governance_id",
        "governance_profile_id",
        "posture_ref",
    )
    if any(bool(str(governance_contract.get(marker) or "").strip()) for marker in governed_markers):
        return True

    extensions = _as_mapping(governance_contract.get("extensions"))
    if any(bool(str(extensions.get(marker) or "").strip()) for marker in governed_markers):
        return True

    return bool(_extract_provider_allowlist(metadata))


def _extract_provider_allowlist(metadata: Mapping[str, Any]) -> list[str]:
    governance_contract = _as_mapping(metadata.get("governance_contract"))
    extensions = _as_mapping(governance_contract.get("extensions"))
    values = (
        governance_contract.get("provider_allowlist")
        or extensions.get("provider_allowlist")
        or metadata.get("provider_allowlist")
    )
    if isinstance(values, str):
        text = values.strip()
        return [text] if text else []
    if not isinstance(values, (list, tuple, set, frozenset)):
        return []
    normalized = sorted({str(item).strip() for item in values if str(item).strip()})
    return list(normalized)


def _parse_version_tuple(value: str) -> tuple[str, int, int, int] | None:
    match = _SCHEMA_VERSION_RE.match(str(value).strip())
    if match is None:
        return None
    return (
        match.group("family"),
        int(match.group("major")),
        int(match.group("minor")),
        int(match.group("patch")),
    )


def _as_mapping(value: Mapping[str, Any] | None) -> dict[str, Any]:
    if isinstance(value, Mapping):
        return dict(value)
    return {}


__all__ = [
    "ADMISSION_AUTHORIZATION_CODE",
    "AdmissionDecision",
    "ADMISSION_ENFORCEMENT_CODE",
    "run_admission_gate",
]
