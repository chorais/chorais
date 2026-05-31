from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from ..communication.signer import CanonicalSigner
from .errors import SubstrateContractError

SUBSTRATE_TYPES: frozenset[str] = frozenset({"tool", "memory"})

_ID_KEY_BY_TYPE: dict[str, str] = {
    "tool": "tool_id",
    "memory": "memory_id",
}

_VERSION_KEY_BY_TYPE: dict[str, str] = {
    "tool": "tool_version",
    "memory": "memory_version",
}

REQUIRED_METADATA_KEYS: tuple[str, ...] = (
    "provenance",
    "lifecycle",
    "visibility",
    "export_policy",
)


@dataclass(slots=True)
class VersionParts:
    major: int
    minor: int
    patch: int


def canonicalize_mapping(value: dict[str, Any]) -> dict[str, Any]:
    output: dict[str, Any] = {}
    for key in sorted(value.keys()):
        item = value[key]
        if isinstance(item, dict):
            output[str(key)] = canonicalize_mapping(item)
        elif isinstance(item, list):
            output[str(key)] = [canonicalize_mapping(v) if isinstance(v, dict) else v for v in item]
        else:
            output[str(key)] = item
    return output


def parse_version(raw: Any, *, code: str) -> VersionParts:
    if not isinstance(raw, str) or not raw:
        raise SubstrateContractError(code=code, message="version is missing or invalid")
    parts = raw.split(".")
    if len(parts) < 2:
        raise SubstrateContractError(code=code, message="version must include major.minor")
    try:
        major = int(parts[0])
        minor = int(parts[1])
        patch = int(parts[2]) if len(parts) > 2 else 0
    except ValueError as exc:
        raise SubstrateContractError(code=code, message="version contains non-numeric components") from exc
    return VersionParts(major=major, minor=minor, patch=patch)


def versions_compatible(candidate: str, requested: str) -> bool:
    left = parse_version(candidate, code="E-SUT-TM-VERIFY-COMPAT-VERSION")
    right = parse_version(requested, code="E-SUT-TM-VERIFY-COMPAT-VERSION")
    return left.major == right.major and left.minor >= right.minor


def canonical_projection(envelope: dict[str, Any]) -> dict[str, Any]:
    projection: dict[str, Any] = {}
    for key in sorted(envelope.keys()):
        if key in {"claim_hash", "signature"}:
            continue
        value = envelope[key]
        if isinstance(value, dict):
            projection[key] = canonicalize_mapping(value)
        elif isinstance(value, list):
            projection[key] = [canonicalize_mapping(v) if isinstance(v, dict) else v for v in value]
        else:
            projection[key] = value
    return projection


def signature_required(envelope: dict[str, Any], *, local_instance_id: str) -> bool:
    metadata = envelope.get("metadata", {})
    visibility = metadata.get("visibility", {}) if isinstance(metadata, dict) else {}
    mode = visibility.get("mode", "private") if isinstance(visibility, dict) else "private"
    source_instance = str(envelope.get("instance_id", local_instance_id))
    return mode != "private" or source_instance != local_instance_id


def validate_required_metadata(metadata: dict[str, Any]) -> None:
    for key in REQUIRED_METADATA_KEYS:
        if key not in metadata:
            raise SubstrateContractError(
                code="E-SUT-TM-VERIFY-TOOL-METADATA-MISSING",
                message="required metadata key missing",
                details={"missing_key": key},
            )


def enforce_privacy(
    envelope: dict[str, Any],
    *,
    local_instance_id: str,
    requester_instance: str | None,
    allow_private: bool = False,
) -> None:
    metadata = envelope.get("metadata", {})
    visibility = metadata.get("visibility", {}) if isinstance(metadata, dict) else {}
    mode = visibility.get("mode", "private") if isinstance(visibility, dict) else "private"
    exported = bool(visibility.get("exported", False)) if isinstance(visibility, dict) else False
    source_instance = str(envelope.get("instance_id", local_instance_id))
    requester = requester_instance or local_instance_id

    if mode == "private" and requester != source_instance and not allow_private:
        raise SubstrateContractError(
            code="E-SUT-TM-VERIFY-PRIVACY-UNAUTHORIZED",
            message="remote visibility of private substrate envelope is not allowed",
            details={"requester_instance": requester, "source_instance": source_instance},
        )

    if mode == "explicit_export" and not exported:
        raise SubstrateContractError(
            code="E-SUT-TM-VERIFY-PRIVACY-MISSING-EXPORT",
            message="explicit export mode requires exported metadata",
            details={"envelope_id": envelope.get("substrate_id", "unknown")},
        )

    if mode not in {"private", "public", "explicit_export"}:
        raise SubstrateContractError(
            code="E-SUT-TM-VERIFY-PRIVACY-LEAK",
            message="unknown visibility mode",
            details={"mode": mode},
        )


def validate_hash_and_signature(envelope: dict[str, Any], *, local_instance_id: str) -> None:
    signer = CanonicalSigner()
    expected_hash = signer.canonical_hash(canonical_projection(envelope), apply_redaction=False)
    provided_hash = envelope.get("claim_hash")
    if provided_hash is not None and provided_hash != expected_hash:
        raise SubstrateContractError(
            code="E-SUT-TM-VERIFY-TOOL-HASH",
            message="claim hash mismatch",
            details={"provided": provided_hash, "expected": expected_hash},
        )
    envelope["claim_hash"] = expected_hash

    provided_signature = envelope.get("signature")
    if signature_required(envelope, local_instance_id=local_instance_id) and not provided_signature:
        raise SubstrateContractError(
            code="E-SUT-TM-VERIFY-TOOL-SIGNATURE",
            message="signature required for this scope",
            details={"substrate_id": envelope.get("substrate_id", "unknown")},
        )
    if provided_signature is not None and provided_signature != expected_hash:
        raise SubstrateContractError(
            code="E-SUT-TM-VERIFY-TOOL-SIGNATURE",
            message="signature mismatch",
            details={"substrate_id": envelope.get("substrate_id", "unknown")},
        )


def canonicalize_envelope(
    substrate_type: str,
    raw: dict[str, Any],
    *,
    local_instance_id: str,
) -> dict[str, Any]:
    if substrate_type not in SUBSTRATE_TYPES:
        raise SubstrateContractError(
            code="E-SUT-TM-VERIFY-COMPAT-CAPABILITY",
            message="unknown substrate type",
            details={"substrate_type": substrate_type},
        )

    envelope = canonicalize_mapping(dict(raw))
    id_key = _ID_KEY_BY_TYPE[substrate_type]
    version_key = _VERSION_KEY_BY_TYPE[substrate_type]

    if id_key not in envelope:
        raise SubstrateContractError(
            code="E-SUT-TM-VERIFY-TOOL-IDENTITY" if substrate_type == "tool" else "E-SUT-TM-VERIFY-MEMORY-IDENTITY",
            message="identity key is missing",
            details={"required_key": id_key},
        )
    if version_key not in envelope:
        raise SubstrateContractError(
            code="E-SUT-TM-VERIFY-TOOL-VERSION" if substrate_type == "tool" else "E-SUT-TM-VERIFY-MEMORY-VERSION",
            message="version key is missing",
            details={"required_key": version_key},
        )

    parse_version(
        str(envelope[version_key]),
        code="E-SUT-TM-VERIFY-TOOL-VERSION" if substrate_type == "tool" else "E-SUT-TM-VERIFY-MEMORY-VERSION",
    )

    metadata = envelope.get("metadata")
    if not isinstance(metadata, dict):
        raise SubstrateContractError(
            code="E-SUT-TM-VERIFY-TOOL-METADATA" if substrate_type == "tool" else "E-SUT-TM-VERIFY-MEMORY-METADATA",
            message="metadata must be a mapping",
        )
    validate_required_metadata(metadata)

    envelope["substrate_type"] = substrate_type
    envelope["substrate_id"] = str(envelope[id_key])
    envelope["substrate_version"] = str(envelope[version_key])
    envelope["instance_id"] = str(envelope.get("instance_id", local_instance_id))
    envelope["contract_version"] = str(envelope.get("contract_version", "1.0"))
    envelope["source"] = str(envelope.get("source", "runtime"))

    enforce_privacy(envelope, local_instance_id=local_instance_id, requester_instance=envelope["instance_id"], allow_private=True)
    validate_hash_and_signature(envelope, local_instance_id=local_instance_id)
    return envelope


def validate_cross_instance_reference(envelope: dict[str, Any], reference: dict[str, Any]) -> None:
    required = (
        "substrate_type",
        "substrate_id",
        "substrate_version",
        "instance_id",
        "claim_hash",
        "signature",
        "export_mode",
    )
    missing = [key for key in required if key not in reference]
    if missing:
        raise SubstrateContractError(
            code="E-SUT-TM-VERIFY-XI-UNRESOLVED",
            message="cross-instance reference is incomplete",
            details={"missing": missing},
        )

    fields = ("substrate_type", "substrate_id", "substrate_version", "instance_id", "claim_hash")
    for key in fields:
        if str(reference[key]) != str(envelope.get(key)):
            code = {
                "substrate_version": "E-SUT-TM-VERIFY-XI-VERSION",
                "claim_hash": "E-SUT-TM-VERIFY-XI-HASH",
            }.get(key, "E-SUT-TM-VERIFY-XI-COMPAT")
            raise SubstrateContractError(
                code=code,
                message="cross-instance reference mismatch",
                details={"field": key, "reference": reference[key], "envelope": envelope.get(key)},
            )

    if str(reference["signature"]) != str(envelope.get("signature", "")):
        raise SubstrateContractError(
            code="E-SUT-TM-VERIFY-XI-SIGNATURE",
            message="cross-instance signature mismatch",
            details={"substrate_id": envelope.get("substrate_id", "unknown")},
        )


def capability_contains(envelope: dict[str, Any], capability: str) -> bool:
    metadata = envelope.get("metadata", {})
    capabilities = metadata.get("capabilities", []) if isinstance(metadata, dict) else []
    return isinstance(capabilities, list) and capability in capabilities


def access_rule_allows(envelope: dict[str, Any], access_mode: str) -> bool:
    metadata = envelope.get("metadata", {})
    access = metadata.get("access", {}) if isinstance(metadata, dict) else {}
    allowed = access.get("allowed_modes", []) if isinstance(access, dict) else []
    return isinstance(allowed, list) and access_mode in allowed


def metadata_compatible(envelope: dict[str, Any], required: dict[str, Any]) -> bool:
    metadata = envelope.get("metadata", {})
    if not isinstance(metadata, dict):
        return False
    for key, value in required.items():
        if metadata.get(key) != value:
            return False
    return True


__all__ = [
    "SUBSTRATE_TYPES",
    "VersionParts",
    "access_rule_allows",
    "capability_contains",
    "canonical_projection",
    "canonicalize_envelope",
    "canonicalize_mapping",
    "enforce_privacy",
    "metadata_compatible",
    "parse_version",
    "signature_required",
    "validate_cross_instance_reference",
    "validate_hash_and_signature",
    "validate_required_metadata",
    "versions_compatible",
]
