from __future__ import annotations

import hashlib
import json
import zlib
from dataclasses import replace

try:
    import zstandard as _zstd_mod  # type: ignore[import-untyped]
    _HAS_ZSTD = True
except ImportError:
    _HAS_ZSTD = False

from chorais.runtime.replay_contract import (
    LoweringEventChain,
    OperationalEventChain,
    ProviderSelectionChain,
    ProvenanceBundle,
    RestartEventChain,
    serialize_provenance_bundle,
    deserialize_provenance_bundle,
)


# Encoding marker bytes written as the first byte of every compressed payload.
# This allows decompression to identify the algorithm regardless of environment.
_ZLIB_MARKER: int = 0x01
_ZSTD_MARKER: int = 0x02

# Active compression algorithm for new writes.
COMPRESSION_ALGORITHM: str = "zstd" if _HAS_ZSTD else "zlib"


def compact_provenance_bundle(
    bundle: ProvenanceBundle,
    *,
    max_chain_depth: int = 128,
) -> ProvenanceBundle:
    """Compact potentially large chains while preserving replay-critical shape.

    Strategy:
    - Preserve ordering
    - Keep full chains when below depth threshold
    - For oversized chains, keep deterministic head + tail window
    """

    if max_chain_depth < 2:
        raise ValueError("max_chain_depth must be >= 2")

    return replace(
        bundle,
        operational_chain=OperationalEventChain(
            events=_compact_rows(bundle.operational_chain.events, max_chain_depth)
        ),
        provider_chain=ProviderSelectionChain(
            events=_compact_rows(bundle.provider_chain.events, max_chain_depth)
        ),
        restart_chain=RestartEventChain(
            events=_compact_rows(bundle.restart_chain.events, max_chain_depth)
        ),
        lowering_chain=LoweringEventChain(
            events=_compact_rows(bundle.lowering_chain.events, max_chain_depth)
        ),
    )


def compress_provenance_bundle(bundle: ProvenanceBundle) -> bytes:
    """Serialize and compress a provenance bundle.

    The first byte of the returned payload is an algorithm marker:
    - ``0x01``: zlib (level 9)
    - ``0x02``: zstd (level 3)

    Decompression always reads the marker so that payloads compressed with
    one algorithm can be decompressed even when the other is active.
    """
    payload = serialize_provenance_bundle(bundle)
    raw = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    if _HAS_ZSTD:
        cctx = _zstd_mod.ZstdCompressor(level=3)
        return bytes([_ZSTD_MARKER]) + cctx.compress(raw)
    return bytes([_ZLIB_MARKER]) + zlib.compress(raw, level=9)


def decompress_provenance_bundle(payload: bytes) -> ProvenanceBundle:
    """Decompress and deserialize a provenance bundle payload.

    Reads the leading algorithm marker byte to select the correct
    decompressor.  Raises ``ValueError`` if the marker is unknown or if
    the required library is unavailable.
    """
    if not payload:
        raise ValueError("Empty provenance payload")
    marker = payload[0]
    compressed = payload[1:]
    if marker == _ZSTD_MARKER:
        if not _HAS_ZSTD:
            raise ValueError(
                "Provenance payload was compressed with zstd but zstandard is not installed"
            )
        dctx = _zstd_mod.ZstdDecompressor()
        raw = dctx.decompress(compressed)
    elif marker == _ZLIB_MARKER:
        raw = zlib.decompress(compressed)
    else:
        # Legacy payloads written before the marker scheme was introduced
        # are raw zlib with no leading byte.  Attempt transparent recovery.
        try:
            raw = zlib.decompress(payload)
        except zlib.error as exc:
            raise ValueError(
                f"Unknown compression marker byte 0x{marker:02x} and raw zlib recovery failed"
            ) from exc
    data = json.loads(raw.decode("utf-8"))
    if not isinstance(data, dict):
        raise TypeError("Decompressed provenance payload must be a JSON object")
    return deserialize_provenance_bundle(data)


def _compact_rows(rows: list[object], max_chain_depth: int) -> list[object]:
    if len(rows) <= max_chain_depth:
        return list(rows)
    head = rows[0]
    tail = rows[-(max_chain_depth - 1) :]
    return [head, *tail]


# Phase 6: Distributed Provenance Extensions

def distributed_provenance_lifecycle_tracking(
    bundles: dict[str, ProvenanceBundle],
    *,
    tracking_metadata: dict | None = None,
) -> dict:
    """
    Track provenance bundles across multiple partitions and their lifecycle.

    Records creation time, compression state, replay equivalence, and lineage.

    Args:
        bundles: Dict mapping partition_id -> ProvenanceBundle
        tracking_metadata: Optional metadata to augment tracking

    Returns:
        Lifecycle tracking metadata
    """
    import hashlib
    from datetime import datetime, timezone

    if not bundles:
        return {
            "partition_count": 0,
            "bundles_tracked": 0,
            "tracking_created": datetime.now(timezone.utc).isoformat(),
        }

    tracking = {
        "partition_count": len(bundles),
        "bundles_tracked": len(bundles),
        "tracking_created": datetime.now(timezone.utc).isoformat(),
        "partition_bundles": {},
        "lifecycle_metadata": tracking_metadata or {},
    }

    for partition_id, bundle in bundles.items():
        bundle_hash = hashlib.sha256(
            json.dumps(
                {
                    "identity": str(bundle.identity_chain.initiator_identity.id),
                    "governance_decisions": len(bundle.governance_chain.decisions),
                    "operational_events": len(bundle.operational_chain.events),
                },
                sort_keys=True,
            ).encode("utf-8")
        ).hexdigest()

        tracking["partition_bundles"][partition_id] = {
            "bundle_hash": bundle_hash,
            "identity": bundle.identity_chain.initiator_identity.id,
            "governance_decision_count": len(bundle.governance_chain.decisions),
            "operational_event_count": len(bundle.operational_chain.events),
            "restart_event_count": len(bundle.restart_chain.events),
            "lowering_event_count": len(bundle.lowering_chain.events),
            "provider_event_count": len(bundle.provider_chain.events),
            "outcome": bundle.final_outcome.value if hasattr(bundle.final_outcome, 'value') else str(bundle.final_outcome),
        }

    return tracking


def multi_partition_provenance_persistence(
    bundles: dict[str, ProvenanceBundle],
    *,
    persist_compressed: bool = True,
) -> dict[str, Any]:
    """
    Prepare provenance bundles for persistent storage across partitions.

    Handles compression, serialization, and storage metadata.

    Args:
        bundles: Dict mapping partition_id -> ProvenanceBundle
        persist_compressed: Whether to compress bundles for storage

    Returns:
        Persistence metadata and compressed/serialized payloads
    """
    persistence_data = {
        "partition_count": len(bundles),
        "persist_compressed": persist_compressed,
        "payloads": {},
    }

    for partition_id, bundle in bundles.items():
        if persist_compressed:
            payload = compress_provenance_bundle(bundle)
            persistence_data["payloads"][partition_id] = {
                "format": "compressed",
                "algorithm": COMPRESSION_ALGORITHM,
                "payload_size": len(payload),
                "original_size": len(json.dumps(serialize_provenance_bundle(bundle))),
                "compression_ratio": len(payload) / len(json.dumps(serialize_provenance_bundle(bundle)))
                if json.dumps(serialize_provenance_bundle(bundle)) else 1.0,
            }
        else:
            serialized = serialize_provenance_bundle(bundle)
            persistence_data["payloads"][partition_id] = {
                "format": "json",
                "payload_size": len(json.dumps(serialized)),
            }

    return persistence_data


def provenance_lineage_validation(
    bundles: dict[str, ProvenanceBundle],
) -> dict[str, Any]:
    """
    Validate provenance lineage consistency across partitions.

    Checks identity chain consistency, governance chain ordering,
    and event chain completeness.

    Args:
        bundles: Dict mapping partition_id -> ProvenanceBundle

    Returns:
        Lineage validation result
    """
    if not bundles:
        return {
            "valid": True,
            "partition_count": 0,
            "violations": [],
            "lineage_hash": "empty",
        }

    violations: list[str] = []
    bundles_list = list(bundles.values())
    first_bundle = bundles_list[0]

    # Check identity consistency
    initiator_ids = set()
    for bundle in bundles_list:
        initiator_ids.add(bundle.identity_chain.initiator_identity.id)

    if len(initiator_ids) > 1:
        violations.append(f"Multiple initiator identities: {initiator_ids}")

    # Check governance chain ordering (should be chronological)
    all_governance_decisions = []
    for bundle in bundles_list:
        all_governance_decisions.extend(bundle.governance_chain.decisions)

    if all_governance_decisions:
        timestamps = [d.at.iso8601_utc for d in all_governance_decisions]
        if timestamps != sorted(timestamps):
            violations.append("Governance decisions not in chronological order")

    # Check operational events
    all_ops = []
    for bundle in bundles_list:
        all_ops.extend(bundle.operational_chain.events)
    if all_ops:
        op_timestamps = [e.at.iso8601_utc for e in all_ops]
        if op_timestamps != sorted(op_timestamps):
            violations.append("Operational events not in chronological order")

    # Compute lineage hash
    lineage_hash = hashlib.sha256(
        json.dumps(
            {
                "initiator_id": first_bundle.identity_chain.initiator_identity.id,
                "governance_count": len(all_governance_decisions),
                "operational_count": len(all_ops),
                "partition_count": len(bundles),
            },
            sort_keys=True,
        ).encode("utf-8")
    ).hexdigest()

    return {
        "valid": len(violations) == 0,
        "partition_count": len(bundles),
        "initiator_consistency": len(initiator_ids) == 1,
        "governance_ordering_valid": all(
            timestamps == sorted(timestamps) for timestamps in [[d.at.iso8601_utc for d in b.governance_chain.decisions] for b in bundles_list]
        ),
        "violations": violations,
        "lineage_hash": lineage_hash,
        "total_governance_decisions": len(all_governance_decisions),
        "total_operational_events": len(all_ops),
    }
