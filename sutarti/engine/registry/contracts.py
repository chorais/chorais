from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from ..communication.signer import CanonicalSigner
from ..communication.errors import CommunicationContractError
from .errors import RegistryContractError

FAMILY_ORDER: tuple[str, ...] = (
    "personas",
    "scenas",
    "pipes",
    "pipe_chains",
    "workspace",
    "providers",
    "memory_providers",
    "ingress_providers",
    "governor_providers",
    "clusters",
    "safety",
)

FAMILY_ALIASES: dict[str, str] = {
    "persona": "personas",
    "personas": "personas",
    "scena": "scenas",
    "scenas": "scenas",
    "pipe": "pipes",
    "pipes": "pipes",
    "pipe_chain": "pipe_chains",
    "pipe_chains": "pipe_chains",
    "workspace": "workspace",
    "workspaces": "workspace",
    "provider": "providers",
    "providers": "providers",
    "memory_provider": "memory_providers",
    "memory_providers": "memory_providers",
    "ingress_provider": "ingress_providers",
    "ingress_providers": "ingress_providers",
    "governor_provider": "governor_providers",
    "governor_providers": "governor_providers",
    "cluster": "clusters",
    "clusters": "clusters",
    "safety": "safety",
    "safety_rules": "safety",
}

FAMILY_ID_KEYS: dict[str, str] = {
    "personas": "persona_id",
    "scenas": "scena_id",
    "pipes": "pipe_id",
    "pipe_chains": "pipe_chain_id",
    "workspace": "workspace_id",
    "providers": "provider_id",
    "memory_providers": "memory_provider_id",
    "ingress_providers": "ingress_provider_id",
    "governor_providers": "governor_provider_id",
    "clusters": "cluster_id",
    "safety": "safety_rule_id",
}

FAMILY_VERSION_KEYS: dict[str, str] = {
    "personas": "persona_version",
    "scenas": "scena_version",
    "pipes": "pipe_version",
    "pipe_chains": "pipe_chain_version",
    "workspace": "workspace_version",
    "providers": "provider_version",
    "memory_providers": "memory_provider_version",
    "ingress_providers": "ingress_provider_version",
    "governor_providers": "governor_provider_version",
    "clusters": "cluster_version",
    "safety": "safety_rule_version",
}

REQUIRED_METADATA_KEYS: tuple[str, ...] = (
    "provenance",
    "lifecycle",
    "visibility",
    "export_policy",
)

TRANSIENT_METADATA_KEYS: frozenset[str] = frozenset(
    {
        "runtime_nonce",
        "runtime_timestamp",
        "runtime_trace",
    }
)

_HASH_FIELDS_EXCLUDE: frozenset[str] = frozenset({"claim_hash", "signature"})


@dataclass(slots=True)
class VersionParts:
    major: int
    minor: int
    patch: int


def canonical_family_name(name: str) -> str:
    normalized = FAMILY_ALIASES.get(name.strip().lower())
    if normalized is None:
        raise RegistryContractError(
            code="E-SUT-REG-TYPE",
            message="unknown registry family",
            details={"family": name},
        )
    return normalized


def canonicalize_mapping(value: dict[str, Any]) -> dict[str, Any]:
    output: dict[str, Any] = {}
    for key in sorted(value.keys()):
        item = value[key]
        if key in TRANSIENT_METADATA_KEYS:
            continue
        if isinstance(item, dict):
            output[key] = canonicalize_mapping(item)
        elif isinstance(item, list):
            output[key] = [canonicalize_mapping(v) if isinstance(v, dict) else v for v in item]
        else:
            output[key] = item
    return output


def canonical_projection(entry: dict[str, Any]) -> dict[str, Any]:
    projection: dict[str, Any] = {}
    for key in sorted(entry.keys()):
        if key in _HASH_FIELDS_EXCLUDE:
            continue
        value = entry[key]
        if isinstance(value, dict):
            projection[key] = canonicalize_mapping(value)
        elif isinstance(value, list):
            projection[key] = [canonicalize_mapping(v) if isinstance(v, dict) else v for v in value]
        else:
            projection[key] = value
    return projection


def parse_version(raw: Any, *, code: str) -> VersionParts:
    if not isinstance(raw, str) or not raw:
        raise RegistryContractError(code=code, message="version is missing or invalid")
    parts = raw.split(".")
    if len(parts) < 2:
        raise RegistryContractError(code=code, message="version must include major.minor")
    try:
        major = int(parts[0])
        minor = int(parts[1])
        patch = int(parts[2]) if len(parts) > 2 else 0
    except ValueError as exc:
        raise RegistryContractError(code=code, message="version contains non-numeric components") from exc
    return VersionParts(major=major, minor=minor, patch=patch)


def version_is_compatible(candidate: str, requested: str) -> bool:
    candidate_parts = parse_version(candidate, code="E-SUT-REG-VERSION")
    requested_parts = parse_version(requested, code="E-SUT-REG-VERSION")
    return candidate_parts.major == requested_parts.major and candidate_parts.minor >= requested_parts.minor


def validate_required_metadata(metadata: dict[str, Any]) -> None:
    for key in REQUIRED_METADATA_KEYS:
        if key not in metadata:
            raise RegistryContractError(
                code="E-SUT-REG-METADATA-REQUIRED",
                message="required metadata key missing",
                details={"missing_key": key},
            )


def enforce_privacy(
    entry: dict[str, Any],
    *,
    local_instance_id: str,
    requester_instance: str | None,
    allow_private: bool = False,
) -> None:
    metadata = entry.get("metadata", {})
    visibility = metadata.get("visibility", {}) if isinstance(metadata, dict) else {}
    mode = visibility.get("mode", "private") if isinstance(visibility, dict) else "private"
    exported = bool(visibility.get("exported", False)) if isinstance(visibility, dict) else False
    source_instance = str(entry.get("instance_id", local_instance_id))
    requester = requester_instance or local_instance_id

    if mode == "private" and requester != source_instance and not allow_private:
        raise RegistryContractError(
            code="E-SUT-REG-PRIVACY-UNAUTHORIZED",
            message="remote visibility of private entry is not allowed",
            details={"requester_instance": requester, "source_instance": source_instance},
        )

    if mode == "explicit_export" and not exported:
        raise RegistryContractError(
            code="E-SUT-REG-PRIVACY-MISSING-EXPORT",
            message="explicit export mode requires exported metadata",
            details={"entry_id": entry.get("registry_id", "unknown")},
        )

    if mode not in {"private", "public", "explicit_export"}:
        raise RegistryContractError(
            code="E-SUT-REG-PRIVACY-LEAK",
            message="unknown visibility mode",
            details={"mode": mode},
        )


def canonical_hash_for_entry(entry: dict[str, Any]) -> str:
    signer = CanonicalSigner()
    return signer.canonical_hash(canonical_projection(entry))


def signature_required(entry: dict[str, Any], *, local_instance_id: str) -> bool:
    metadata = entry.get("metadata", {})
    visibility = metadata.get("visibility", {}) if isinstance(metadata, dict) else {}
    mode = visibility.get("mode", "private") if isinstance(visibility, dict) else "private"
    source_instance = str(entry.get("instance_id", local_instance_id))
    return mode != "private" or source_instance != local_instance_id


def validate_hash_and_signature(entry: dict[str, Any], *, local_instance_id: str) -> None:
    signer = CanonicalSigner()
    expected_hash = canonical_hash_for_entry(entry)
    provided_hash = entry.get("claim_hash")
    if provided_hash is not None and provided_hash != expected_hash:
        raise RegistryContractError(
            code="E-SUT-REG-HASH-MISMATCH",
            message="claim hash mismatch",
            details={"provided": provided_hash, "expected": expected_hash},
        )

    entry["claim_hash"] = expected_hash

    provided_signature = entry.get("signature")
    requires_signature = signature_required(entry, local_instance_id=local_instance_id)
    signer_id = str(entry.get("signer_id", "")).strip()
    if requires_signature and (not provided_signature or not signer_id):
        raise RegistryContractError(
            code="E-SUT-REG-MISSING-SIGNATURE",
            message="signature and signer_id are required for this scope",
            details={"entry_id": entry.get("registry_id", "unknown")},
        )

    if provided_signature is None:
        return

    if not signer_id:
        raise RegistryContractError(
            code="E-SUT-REG-SIGNATURE-MISMATCH",
            message="signature does not match canonical hash",
            details={"entry_id": entry.get("registry_id", "unknown")},
        )

    try:
        _, _, detached = signer.key_manager.decode_signature(str(provided_signature))
    except CommunicationContractError as exc:
        raise RegistryContractError(
            code="E-SUT-REG-SIGNATURE-MISMATCH",
            message="signature does not match canonical hash",
            details={"entry_id": entry.get("registry_id", "unknown")},
        ) from exc

    signature_payload = {
        "scope": "registry_entry",
        "claim_hash": expected_hash,
        "signer_id": signer_id,
        "registry_type": str(entry.get("registry_type", "")),
        "registry_id": str(entry.get("registry_id", "")),
        "registry_version": str(entry.get("registry_version", "")),
        "instance_id": str(entry.get("instance_id", "")),
    }
    if not signer.key_manager.verify_payload(signature_payload, detached, apply_redaction=False):
        raise RegistryContractError(
            code="E-SUT-REG-SIGNATURE-MISMATCH",
            message="signature does not match canonical hash",
            details={"entry_id": entry.get("registry_id", "unknown")},
        )


def canonicalize_entry(family: str, raw: dict[str, Any], *, local_instance_id: str) -> dict[str, Any]:
    family_name = canonical_family_name(family)
    id_key = FAMILY_ID_KEYS[family_name]
    version_key = FAMILY_VERSION_KEYS[family_name]

    entry = canonicalize_mapping(dict(raw))
    if id_key not in entry:
        raise RegistryContractError(
            code="E-SUT-REG-IDENTITY",
            message="identity key is missing",
            details={"family": family_name, "required_key": id_key},
        )
    if version_key not in entry:
        raise RegistryContractError(
            code="E-SUT-REG-VERSION",
            message="version key is missing",
            details={"family": family_name, "required_key": version_key},
        )

    parse_version(str(entry[version_key]), code="E-SUT-REG-VERSION")

    metadata = entry.get("metadata")
    if not isinstance(metadata, dict):
        raise RegistryContractError(
            code="E-SUT-REG-METADATA",
            message="metadata must be a mapping",
            details={"family": family_name},
        )
    validate_required_metadata(metadata)

    registry_id = str(entry[id_key])
    entry["registry_id"] = registry_id
    entry["registry_type"] = family_name
    entry["registry_version"] = str(entry[version_key])
    entry["instance_id"] = str(entry.get("instance_id", local_instance_id))
    entry["contract_version"] = str(entry.get("contract_version", "1.0"))
    entry["source"] = str(entry.get("source", "runtime"))

    enforce_privacy(entry, local_instance_id=local_instance_id, requester_instance=entry["instance_id"], allow_private=True)
    validate_hash_and_signature(entry, local_instance_id=local_instance_id)
    return entry


def _precedence_rank(entry: dict[str, Any], *, local_instance_id: str) -> tuple[int, int, int, str, str]:
    metadata = entry.get("metadata", {})
    precedence = metadata.get("precedence", {}) if isinstance(metadata, dict) else {}
    authoritative = bool(precedence.get("authoritative", False)) if isinstance(precedence, dict) else False
    precedence_value = int(precedence.get("rank", 0)) if isinstance(precedence, dict) else 0
    instance_id = str(entry.get("instance_id", ""))
    is_local = 1 if instance_id == local_instance_id else 0
    signed = 1 if bool(entry.get("signature")) else 0
    version = parse_version(str(entry.get("registry_version", "0.0.0")), code="E-SUT-REG-VERSION")
    version_score = version.major * 1_000_000 + version.minor * 1_000 + version.patch
    return (
        1 if authoritative else 0,
        is_local,
        signed,
        str(version_score + precedence_value),
        str(entry.get("claim_hash", "")),
    )


def choose_precedence(entries: list[dict[str, Any]], *, local_instance_id: str) -> dict[str, Any]:
    if not entries:
        raise RegistryContractError(
            code="E-SUT-REG-PRECEDENCE",
            message="no entries available for precedence resolution",
        )

    revoked = [entry for entry in entries if bool(entry.get("revoked", False))]
    if revoked:
        raise RegistryContractError(
            code="E-SUT-REG-SYNC-REVOCATION",
            message="entry revoked by explicit revocation",
            details={"registry_id": revoked[0].get("registry_id", "unknown")},
        )

    ordered = sorted(entries, key=lambda item: _precedence_rank(item, local_instance_id=local_instance_id), reverse=True)
    top = ordered[0]
    if len(ordered) > 1 and _precedence_rank(ordered[0], local_instance_id=local_instance_id) == _precedence_rank(
        ordered[1], local_instance_id=local_instance_id
    ):
        top = sorted(
            [ordered[0], ordered[1]],
            key=lambda item: (str(item.get("registry_id", "")), str(item.get("claim_hash", ""))),
        )[0]
    return top


def validate_cross_instance_reference(entry: dict[str, Any], reference: dict[str, Any]) -> None:
    required = (
        "registry_type",
        "registry_id",
        "registry_version",
        "instance_id",
        "claim_hash",
        "signature",
        "export_mode",
    )
    missing = [key for key in required if key not in reference]
    if missing:
        raise RegistryContractError(
            code="E-SUT-REG-XI-UNRESOLVED",
            message="cross-instance reference is incomplete",
            details={"missing": missing},
        )

    for key in ("registry_type", "registry_id", "registry_version", "instance_id", "claim_hash"):
        if str(reference[key]) != str(entry.get(key)):
            code = {
                "registry_version": "E-SUT-REG-XI-VERSION",
                "claim_hash": "E-SUT-REG-XI-HASH",
            }.get(key, "E-SUT-REG-XI-COMPAT")
            raise RegistryContractError(
                code=code,
                message="cross-instance reference mismatch",
                details={"field": key, "reference": reference[key], "entry": entry.get(key)},
            )

    if str(reference["signature"]) != str(entry.get("signature", "")):
        raise RegistryContractError(
            code="E-SUT-REG-XI-SIGNATURE",
            message="cross-instance signature mismatch",
            details={"registry_id": entry.get("registry_id", "unknown")},
        )


__all__ = [
    "FAMILY_ORDER",
    "VersionParts",
    "canonical_family_name",
    "canonical_hash_for_entry",
    "canonicalize_entry",
    "choose_precedence",
    "enforce_privacy",
    "signature_required",
    "validate_cross_instance_reference",
    "validate_hash_and_signature",
    "validate_required_metadata",
    "version_is_compatible",
]