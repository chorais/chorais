"""X.7.2 Provenance Attachment & Merge Integration.

Self-contained provenance attacher to wire X.6.1 provenance contract into
loader/discovery/overlay/effective-IR boundaries without import cycles.

Works with provenance as metadata dicts matching RegistryProvenance schema:
- source: str (stdlib, plugins, workspace, scena, shim, discovery)
- source_type: str (loader, discovery, shim, effective_ir)
- source_uri: str (file path or module path)
- import_chain: tuple[str] (transformation hops)
- transformation_chain: tuple[str] (merge/overlay hops)
- trust_level: str (AUTHORIZED, TRUSTED, UNKNOWN, UNTRUSTED)
- signature_status: str (UNSIGNED, SIGNED, FAILED)
- tamper_status: str (CLEAR, DETECTED, UNKNOWN)
- schema_version: str (typically "1.0.0")
- provenance_version: str (typically "1.0.0")
- provenance_hash: Optional[str] (computed hash or None)
- timestamp: datetime (creation time)
- loader_context: dict (namespace, loader_name, etc.)
- discovery_context: dict (entry_point, package, etc.)
"""

from __future__ import annotations

from dataclasses import dataclass, field, replace, asdict
from datetime import datetime, timezone
from typing import Any, Mapping, MutableMapping, Optional
import hashlib
import json


@dataclass(frozen=True)
class ProvenanceContext:
    """Configuration for provenance attachment."""
    
    source: str  # stdlib, plugins, workspace, scena, shim, discovery
    source_type: str  # loader, discovery, shim, effective_ir
    source_uri: str  # file path or module name
    entry_id: str  # Entry identifier
    version: str  # Entry version
    loader_context: dict[str, Any] = field(default_factory=dict)
    discovery_context: dict[str, Any] = field(default_factory=dict)
    namespace: str = "stdlib"  # default namespace


@dataclass(frozen=True)
class ProvenanceMetadata:
    """Lightweight provenance metadata matching RegistryProvenance schema."""
    
    source: str
    source_type: str
    source_uri: Optional[str] = None
    import_chain: tuple[str, ...] = field(default_factory=tuple)
    transformation_chain: tuple[str, ...] = field(default_factory=tuple)
    trust_level: str = "AUTHORIZED"
    signature_status: str = "UNSIGNED"
    tamper_status: str = "CLEAR"
    schema_version: str = "1.0.0"
    provenance_version: str = "1.0.0"
    provenance_hash: Optional[str] = None
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    loader_context: dict[str, Any] = field(default_factory=dict)
    discovery_context: dict[str, Any] = field(default_factory=dict)
    
    def canonical_payload(self) -> dict[str, Any]:
        """Return canonical payload for hashing (deterministic)."""
        payload = asdict(self)
        # Exclude hash to avoid recursion
        payload["provenance_hash"] = None
        # Timestamp normalized to ISO string for determinism
        if isinstance(payload["timestamp"], datetime):
            payload["timestamp"] = payload["timestamp"].isoformat()
        return payload


@dataclass(frozen=True)
class ProvenanceDiagnostic:
    """Deterministic provenance validation diagnostic."""
    
    code: str  # e.g., "X7200", "X7201"
    severity: str  # "info", "warning", "error"
    source: str  # Provenance source
    source_type: str  # Provenance source_type
    entry_id: str  # Entry identifier
    message: str  # Human-readable message
    details: dict[str, Any] = field(default_factory=dict)


def create_provenance_metadata(
    context: ProvenanceContext,
    existing_provenance: Optional[dict[str, Any]] = None,
) -> dict[str, Any]:
    """
    Create provenance metadata for a registry entry at ingestion.
    
    Args:
        context: ProvenanceContext with source, source_type, source_uri
        existing_provenance: Optional existing provenance to merge with
        
    Returns:
        Provenance dict with canonical schema
    """
    timestamp = datetime.now(timezone.utc)
    
    # Start with existing provenance if provided
    if existing_provenance:
        import_chain = tuple(existing_provenance.get("import_chain", ()))
    else:
        import_chain = ()
    
    # Add entry point to import chain (where this entry was discovered/loaded)
    entry_point = f"{context.source}:{context.source_uri}"
    if entry_point not in import_chain:
        import_chain = import_chain + (entry_point,)
    
    provenance = ProvenanceMetadata(
        source=context.source,
        source_type=context.source_type,
        source_uri=context.source_uri,
        import_chain=import_chain,
        transformation_chain=tuple(existing_provenance.get("transformation_chain", ()) if existing_provenance else ()),
        trust_level=existing_provenance.get("trust_level", "AUTHORIZED") if existing_provenance else "AUTHORIZED",
        signature_status=existing_provenance.get("signature_status", "UNSIGNED") if existing_provenance else "UNSIGNED",
        tamper_status=existing_provenance.get("tamper_status", "CLEAR") if existing_provenance else "CLEAR",
        schema_version=existing_provenance.get("schema_version", "1.0.0") if existing_provenance else "1.0.0",
        provenance_version=existing_provenance.get("provenance_version", "1.0.0") if existing_provenance else "1.0.0",
        timestamp=timestamp,
        loader_context=context.loader_context,
        discovery_context=context.discovery_context,
    )
    
    return asdict(provenance)


def merge_provenance_metadata(
    base: dict[str, Any],
    overlay: dict[str, Any],
    *,
    allow_source_override: bool = False,
    merge_point: str = "unknown",
) -> dict[str, Any]:
    """
    Merge base and overlay provenance using canonical contract rules.
    
    Args:
        base: Base provenance dict
        overlay: Overlay provenance dict
        allow_source_override: If True, overlay source overrides base source
        merge_point: Description of merge location (for diagnostics)
        
    Returns:
        Merged provenance dict
    """
    # Validate source compatibility (shadow mode - no throws)
    if not allow_source_override:
        base_source = base.get("source")
        overlay_source = overlay.get("source")
        if base_source != overlay_source:
            # In shadow mode, warn but proceed
            pass
    
    # Merge chains
    base_import_chain = tuple(base.get("import_chain", ()))
    overlay_import_chain = tuple(overlay.get("import_chain", ()))
    merged_import_chain = _merge_chains(base_import_chain, overlay_import_chain)
    
    base_transform_chain = tuple(base.get("transformation_chain", ()))
    overlay_transform_chain = tuple(overlay.get("transformation_chain", ()))
    merged_transform_chain = _merge_chains(base_transform_chain, overlay_transform_chain)
    
    # Add merge point to transformation chain
    merge_entry = f"{merge_point}@{datetime.now(timezone.utc).isoformat()}"
    merged_transform_chain = merged_transform_chain + (merge_entry,)
    
    # Merge context dicts
    merged_loader_context = {
        **dict(base.get("loader_context", {})),
        **dict(overlay.get("loader_context", {})),
        "merge_point": merge_point,
    }
    merged_discovery_context = {
        **dict(base.get("discovery_context", {})),
        **dict(overlay.get("discovery_context", {})),
    }
    
    return asdict(ProvenanceMetadata(
        source=overlay.get("source") if allow_source_override else base.get("source", overlay.get("source")),
        source_type=overlay.get("source_type", base.get("source_type", "unknown")),
        source_uri=overlay.get("source_uri") or base.get("source_uri"),
        import_chain=merged_import_chain,
        transformation_chain=merged_transform_chain,
        trust_level=overlay.get("trust_level", base.get("trust_level", "AUTHORIZED")),
        signature_status=overlay.get("signature_status", base.get("signature_status", "UNSIGNED")),
        tamper_status=overlay.get("tamper_status", base.get("tamper_status", "CLEAR")),
        schema_version=overlay.get("schema_version", "1.0.0"),
        provenance_version=overlay.get("provenance_version", "1.0.0"),
        timestamp=datetime.now(timezone.utc),
        loader_context=merged_loader_context,
        discovery_context=merged_discovery_context,
    ))


def _merge_chains(
    base: tuple[str, ...],
    overlay: tuple[str, ...],
) -> tuple[str, ...]:
    """Merge two provenance chains, removing duplicates while preserving order."""
    seen = set()
    merged = []
    
    for hop in base:
        if hop not in seen:
            merged.append(hop)
            seen.add(hop)
    
    for hop in overlay:
        if hop not in seen:
            merged.append(hop)
            seen.add(hop)
    
    return tuple(merged)


def validate_provenance_metadata_shadow(
    provenance: dict[str, Any],
    entry_id: str,
) -> list[dict[str, Any]]:
    """
    Validate provenance in shadow mode (never throws, diagnostics only).
    
    Args:
        provenance: Provenance dict
        entry_id: Entry identifier
        
    Returns:
        List of diagnostic dicts (sorted deterministically)
    """
    diagnostics = []
    
    # Check required fields
    source = provenance.get("source")
    source_type = provenance.get("source_type")
    
    if not source:
        diagnostics.append({
            "code": "X7200",
            "severity": "warning",
            "source": "unknown",
            "source_type": source_type or "unknown",
            "entry_id": entry_id,
            "message": "Missing provenance source",
        })
    
    if not source_type:
        diagnostics.append({
            "code": "X7201",
            "severity": "warning",
            "source": source or "unknown",
            "source_type": "unknown",
            "entry_id": entry_id,
            "message": "Missing provenance source_type",
        })
    
    # Check trust level validity
    trust_level = provenance.get("trust_level", "AUTHORIZED")
    valid_trust_levels = {"AUTHORIZED", "TRUSTED", "UNKNOWN", "UNTRUSTED"}
    if trust_level not in valid_trust_levels:
        diagnostics.append({
            "code": "X7202",
            "severity": "warning",
            "source": source or "unknown",
            "source_type": source_type or "unknown",
            "entry_id": entry_id,
            "message": f"Invalid trust_level: {trust_level}",
            "details": {"valid_values": list(valid_trust_levels)},
        })
    
    # Check signature status validity
    sig_status = provenance.get("signature_status", "UNSIGNED")
    valid_sig_statuses = {"UNSIGNED", "SIGNED", "FAILED"}
    if sig_status not in valid_sig_statuses:
        diagnostics.append({
            "code": "X7203",
            "severity": "warning",
            "source": source or "unknown",
            "source_type": source_type or "unknown",
            "entry_id": entry_id,
            "message": f"Invalid signature_status: {sig_status}",
            "details": {"valid_values": list(valid_sig_statuses)},
        })
    
    # Check tamper status validity
    tamper_status = provenance.get("tamper_status", "CLEAR")
    valid_tamper_statuses = {"CLEAR", "DETECTED", "UNKNOWN"}
    if tamper_status not in valid_tamper_statuses:
        diagnostics.append({
            "code": "X7204",
            "severity": "warning",
            "source": source or "unknown",
            "source_type": source_type or "unknown",
            "entry_id": entry_id,
            "message": f"Invalid tamper_status: {tamper_status}",
            "details": {"valid_values": list(valid_tamper_statuses)},
        })
    
    # Check import chain max length
    import_chain = provenance.get("import_chain", ())
    if len(import_chain) > 100:
        diagnostics.append({
            "code": "X7205",
            "severity": "warning",
            "source": source or "unknown",
            "source_type": source_type or "unknown",
            "entry_id": entry_id,
            "message": f"Excessive import_chain length: {len(import_chain)}",
            "details": {"max_length": 100},
        })
    
    # Sort diagnostics deterministically
    diagnostics.sort(
        key=lambda d: (d["code"], d.get("source", ""), d["entry_id"], d["message"])
    )
    
    return diagnostics


def record_provenance_diagnostics(
    target: MutableMapping[str, Any] | object,
    diagnostics: list[dict[str, Any]],
) -> None:
    """
    Record provenance diagnostics on target object or dict.
    
    Args:
        target: Object with provenance_diagnostics list or dict
        diagnostics: List of diagnostic dicts to append
    """
    if not diagnostics:
        return
    
    # Sort diagnostics deterministically
    sorted_diagnostics = sorted(
        diagnostics,
        key=lambda d: (d.get("code", ""), d.get("source", ""), d.get("entry_id", ""), d.get("message", ""))
    )
    
    if isinstance(target, dict):
        if "provenance_diagnostics" not in target:
            target["provenance_diagnostics"] = []
        target["provenance_diagnostics"].extend(sorted_diagnostics)
    else:
        if not hasattr(target, "provenance_diagnostics"):
            target.provenance_diagnostics = []
        target.provenance_diagnostics.extend(sorted_diagnostics)


def compute_provenance_hash(provenance: dict[str, Any]) -> str:
    """
    Compute deterministic hash for provenance metadata.
    
    Args:
        provenance: Provenance dict
        
    Returns:
        Hex digest hash
    """
    # Create canonical payload with hash excluded
    payload = {k: v for k, v in provenance.items() if k != "provenance_hash"}
    
    # Normalize timestamp to ISO string
    if "timestamp" in payload and isinstance(payload["timestamp"], datetime):
        payload["timestamp"] = payload["timestamp"].isoformat()
    
    # Serialize deterministically (sorted keys)
    json_str = json.dumps(payload, sort_keys=True, default=str)
    return hashlib.sha256(json_str.encode()).hexdigest()


def attach_provenance_to_entry(
    entry: dict[str, Any] | object,
    provenance: dict[str, Any],
) -> None:
    """
    Attach provenance metadata to a registry entry.
    
    Args:
        entry: RegistryEntry dict or object
        provenance: Provenance metadata dict
    """
    if isinstance(entry, dict):
        entry["provenance"] = provenance
    else:
        entry.provenance = provenance
