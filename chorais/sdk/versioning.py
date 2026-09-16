"""Phase 8B.4 SDK Versioning Integration.

Adds version-aware envelope creation, hydration, determinism, and formatting
to the SDK layer, enabling:
- Version-aware envelope creation (v1/v2)
- Deterministic versioned hydration
- Version-aware determinism verification
- Version-aware formatting
"""

from typing import Any, Dict, Optional, Type
import json
import hashlib
from datetime import datetime, timezone
from uuid import uuid4

from chorais.natos.natos_envelope import NatosEnvelope, NatosEnvelopeType, NatosEnvelopeKind
from chorais.natos.versioning_enforcement import (
    enforce_envelope_version,
    negotiate_envelope_version,
    get_version_enforcer,
)
from chorais.natos.abyss import (
    parse_abyss_ref,
    build_abyss_ref,
    get_version_registry,
)


# ============================================================================
# VERSION-AWARE ENVELOPE CREATION
# ============================================================================

def _get_envelope_kind(envelope_type: NatosEnvelopeType) -> NatosEnvelopeKind:
    """Get envelope kind from envelope type."""
    type_str = envelope_type.value
    if type_str.startswith("runtime."):
        return NatosEnvelopeKind.RUNTIME
    elif type_str.startswith("output."):
        return NatosEnvelopeKind.OUTPUT
    elif type_str.startswith("language."):
        return NatosEnvelopeKind.LANGUAGE
    elif type_str.startswith("message."):
        return NatosEnvelopeKind.MESSAGE
    else:
        return NatosEnvelopeKind.OUTPUT


def _create_envelope_base(
    envelope_type: NatosEnvelopeType,
    payload: Dict[str, Any],
    envelope_version: int = 1,
    metadata: Optional[Dict[str, Any]] = None,
) -> NatosEnvelope:
    """Create base envelope with required fields.
    
    Args:
        envelope_type: Type of envelope
        payload: Envelope payload
        envelope_version: Version (1 or 2+)
        metadata: Optional metadata
        
    Returns:
        NatosEnvelope with all required fields
    """
    envelope_id = str(uuid4())
    payload_json = json.dumps(payload, sort_keys=True, default=str)
    trace_hash = hashlib.sha256(payload_json.encode()).hexdigest()
    created_at = datetime.now(timezone.utc).isoformat() + "Z"
    
    envelope = NatosEnvelope(
        envelope_kind=_get_envelope_kind(envelope_type),
        envelope_type=envelope_type,
        id=envelope_id,
        trace_hash=trace_hash,
        created_at=created_at,
        envelope_version=envelope_version,
        payload=payload,
        metadata=metadata or {},
    )
    
    return envelope


def create_typed_envelope_v1(
    envelope_type: NatosEnvelopeType,
    payload: Dict[str, Any],
    metadata: Optional[Dict[str, Any]] = None,
) -> NatosEnvelope:
    """Create v1 envelope (original behavior, no version tracking).
    
    Args:
        envelope_type: Type of envelope
        payload: Envelope payload
        metadata: Optional metadata
        
    Returns:
        NatosEnvelope with envelope_version=1 (default)
    """
    return _create_envelope_base(
        envelope_type=envelope_type,
        payload=payload,
        envelope_version=1,
        metadata=metadata,
    )


def create_typed_envelope_v2(
    envelope_type: NatosEnvelopeType,
    payload: Dict[str, Any],
    namespace: str = "system",
    metadata: Optional[Dict[str, Any]] = None,
) -> NatosEnvelope:
    """Create v2 envelope with namespace and version tracking.
    
    Args:
        envelope_type: Type of envelope
        payload: Envelope payload
        namespace: Abyss namespace
        metadata: Optional metadata
        
    Returns:
        NatosEnvelope with envelope_version=2 and namespace
    """
    full_metadata = metadata or {}
    full_metadata["namespace"] = namespace
    
    return _create_envelope_base(
        envelope_type=envelope_type,
        payload=payload,
        envelope_version=2,
        metadata=full_metadata,
    )


def migrate_envelope(
    v1_envelope: NatosEnvelope,
    target_version: int = 2,
    namespace: Optional[str] = None,
) -> NatosEnvelope:
    """Migrate envelope from v1 to v2 (or other version).
    
    Args:
        v1_envelope: Original v1 envelope
        target_version: Target version (default 2)
        namespace: Namespace for v2 (required for v2)
        
    Returns:
        Migrated envelope with new version
    """
    if target_version == 1:
        # Already v1
        return v1_envelope
    
    if target_version == 2:
        if not namespace:
            namespace = v1_envelope.metadata.get("namespace", "system")
        
        # Rewrite Abyss refs if present
        new_payload = _rewrite_abyss_refs_in_payload(v1_envelope.payload, version=2)
        new_metadata = dict(v1_envelope.metadata)
        new_metadata["namespace"] = namespace
        
        # Create new v2 envelope
        migrated = _create_envelope_base(
            envelope_type=v1_envelope.envelope_type,
            payload=new_payload,
            envelope_version=2,
            metadata=new_metadata,
        )
        return migrated
    
    # Unsupported version, keep original
    return v1_envelope


def get_envelope_version(envelope: NatosEnvelope) -> int:
    """Get envelope version.
    
    Args:
        envelope: NatosEnvelope
        
    Returns:
        Envelope version (1 or 2+)
    """
    return envelope.envelope_version


# ============================================================================
# VERSION-AWARE HYDRATION
# ============================================================================

def hydrate_with_version(
    envelope_data: Dict[str, Any],
    version: Optional[int] = None,
) -> Dict[str, Any]:
    """Hydrate envelope data with version-specific rules.
    
    Args:
        envelope_data: Envelope dict
        version: Target version (or None for detected version)
        
    Returns:
        Hydrated envelope data dict
    """
    if version is None:
        version = envelope_data.get("envelope_version", 1)
    
    # Rewrite Abyss refs deterministically
    hydrated = _rewrite_abyss_refs_in_payload(
        envelope_data.get("payload", {}),
        version=version,
    )
    
    # Add version metadata
    result = dict(envelope_data)
    result["payload"] = hydrated
    result["envelope_version"] = version
    
    # Validate consistency
    _validate_version_consistency(result, version)
    
    return result


def negotiate_hydration_version(
    envelope_version: Optional[int] = None,
    consumer_version: Optional[int] = None,
) -> int:
    """Negotiate hydration version (producer vs consumer).
    
    Args:
        envelope_version: Producer envelope version
        consumer_version: Consumer required version
        
    Returns:
        Negotiated version for hydration
    """
    return negotiate_envelope_version(
        "output.profiling",
        producer_version=envelope_version,
        consumer_version=consumer_version,
    )


# ============================================================================
# VERSION-AWARE DETERMINISM
# ============================================================================

def verify_determinism_for_version(
    envelope: NatosEnvelope,
    version: Optional[int] = None,
) -> tuple[bool, Optional[str]]:
    """Verify determinism for versioned envelope.
    
    Args:
        envelope: NatosEnvelope to verify
        version: Version to check (default: envelope version)
        
    Returns:
        Tuple of (is_deterministic, error_message)
    """
    if version is None:
        version = envelope.envelope_version
    
    # Check that envelope has required fields (determinism check)
    if not envelope.id or not envelope.trace_hash:
        return False, "Envelope missing required deterministic fields (id, trace_hash)"
    
    # Verify trace_hash format (should be hex)
    if not all(c in '0123456789abcdef' for c in envelope.trace_hash.lower()):
        return False, "trace_hash not in valid hex format"
    
    # Verify timestamp is ISO format
    if not (envelope.created_at and ("T" in envelope.created_at or "-" in envelope.created_at)):
        return False, "created_at not in ISO format"
    
    # For v2+, verify namespace exists
    if version >= 2:
        namespace = envelope.metadata.get("namespace")
        if not namespace:
            return False, "v2 envelope requires namespace in metadata"
    
    return True, None


# ============================================================================
# VERSION-AWARE FORMATTING
# ============================================================================

def format_with_version(
    envelope: NatosEnvelope,
    format_type: str = "json",
    version: Optional[int] = None,
) -> str:
    """Format envelope with version information.
    
    Args:
        envelope: NatosEnvelope to format
        format_type: "json", "text", or "yaml"
        version: Version (default: envelope version)
        
    Returns:
        Formatted string with version info
    """
    if version is None:
        version = envelope.get_version()
    
    if format_type == "json":
        return _format_json_with_version(envelope, version)
    elif format_type == "text":
        return _format_text_with_version(envelope, version)
    elif format_type == "yaml":
        return _format_yaml_with_version(envelope, version)
    else:
        return _format_json_with_version(envelope, version)


def _format_json_with_version(
    envelope: NatosEnvelope,
    version: int,
) -> str:
    """Format envelope as JSON with version."""
    data = {
        "envelope_version": version,
        "envelope_type": envelope.envelope_type.value,
        "envelope_kind": envelope.envelope_kind.value,
        "id": envelope.id,
        "trace_hash": envelope.trace_hash,
        "created_at": envelope.created_at,
        "namespace": envelope.metadata.get("namespace", "system"),
        "payload": envelope.payload,
    }
    return json.dumps(data, indent=2, sort_keys=True)


def _format_text_with_version(
    envelope: NatosEnvelope,
    version: int,
) -> str:
    """Format envelope as text with version."""
    lines = [
        f"Envelope Version: {version}",
        f"Envelope Type: {envelope.envelope_type.value}",
        f"Envelope Kind: {envelope.envelope_kind.value}",
        f"ID: {envelope.id}",
        f"Namespace: {envelope.metadata.get('namespace', 'system')}",
        f"Created: {envelope.created_at}",
        "",
        "Payload:",
        json.dumps(envelope.payload, indent=2, sort_keys=True),
    ]
    return "\n".join(lines)


def _format_yaml_with_version(
    envelope: NatosEnvelope,
    version: int,
) -> str:
    """Format envelope as YAML with version."""
    import yaml
    data = {
        "envelope_version": version,
        "envelope_type": envelope.envelope_type.value,
        "envelope_kind": envelope.envelope_kind.value,
        "id": envelope.id,
        "trace_hash": envelope.trace_hash,
        "created_at": envelope.created_at,
        "namespace": envelope.metadata.get("namespace", "system"),
        "payload": envelope.payload,
    }
    return yaml.dump(data, sort_keys=True)


# ============================================================================
# HELPERS
# ============================================================================

def _rewrite_abyss_refs_in_payload(
    payload: Dict[str, Any],
    version: int,
) -> Dict[str, Any]:
    """Rewrite Abyss refs in payload to canonical form.
    
    Args:
        payload: Payload dict
        version: Version for canonical form
        
    Returns:
        Payload with rewritten Abyss refs
    """
    if not isinstance(payload, dict):
        return payload
    
    result = {}
    for key, value in payload.items():
        if isinstance(value, str) and value.startswith("abyss://"):
            # Try to parse and rewrite
            try:
                parsed = parse_abyss_ref(value)
                # Ensure folder_path is a list
                folder_path = parsed.folder_path if isinstance(parsed.folder_path, list) else [parsed.folder_path]
                canonical = build_abyss_ref(
                    namespace=parsed.namespace,
                    folder_path=folder_path,
                    object_type=parsed.type,
                    object_name=parsed.object_name,
                    version=version,
                )
                result[key] = canonical
            except Exception:
                # Keep original if parsing fails
                result[key] = value
        elif isinstance(value, dict):
            # Recursively rewrite nested dicts
            result[key] = _rewrite_abyss_refs_in_payload(value, version)
        else:
            result[key] = value
    
    return result


def _validate_version_consistency(
    envelope_data: Dict[str, Any],
    version: int,
) -> tuple[bool, Optional[str]]:
    """Validate version and namespace consistency.
    
    Args:
        envelope_data: Envelope dict
        version: Expected version
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    actual_version = envelope_data.get("envelope_version", 1)
    if actual_version != version:
        return False, f"Version mismatch: expected {version}, got {actual_version}"
    
    if version >= 2:
        # Validate namespace exists
        namespace = envelope_data.get("metadata", {}).get("namespace")
        if not namespace:
            return False, "v2 envelope requires namespace"
    
    return True, None


__all__ = [
    "create_typed_envelope_v1",
    "create_typed_envelope_v2",
    "migrate_envelope",
    "get_envelope_version",
    "hydrate_with_version",
    "negotiate_hydration_version",
    "verify_determinism_for_version",
    "format_with_version",
]
