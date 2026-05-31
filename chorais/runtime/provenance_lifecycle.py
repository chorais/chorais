from __future__ import annotations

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
