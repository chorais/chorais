from __future__ import annotations

import zlib
from dataclasses import replace
import unittest

from chorais.runtime.provenance_lifecycle import (
    COMPRESSION_ALGORITHM,
    _ZLIB_MARKER,
    _ZSTD_MARKER,
    _HAS_ZSTD,
    compact_provenance_bundle,
    compress_provenance_bundle,
    decompress_provenance_bundle,
)
from chorais.runtime.replay_harness import replay_scena
from tests.replay_golden.scenarios import positive_cases


class TestProvenanceLifecycleX5912(unittest.TestCase):
    def test_compaction_compression_roundtrip_replay_equivalence(self) -> None:
        case = positive_cases()[0]
        compacted = compact_provenance_bundle(case.original_provenance, max_chain_depth=128)
        compressed = compress_provenance_bundle(compacted)
        restored = decompress_provenance_bundle(compressed)

        # Ensure lifecycle operations preserve schema and replay-critical shape.
        self.assertEqual(restored.schema_version, compacted.schema_version)
        # Algorithm constant must match the detected environment.
        self.assertIn(COMPRESSION_ALGORITHM, {"zstd", "zlib"})

        _, _, report = replay_scena(case.context, restored)
        self.assertTrue(report.equivalent)
        self.assertGreaterEqual(report.confidence.score, 0.85)

    def test_compression_marker_byte_identifies_algorithm(self) -> None:
        """First byte of every compressed payload must be a known marker."""
        case = positive_cases()[0]
        compressed = compress_provenance_bundle(case.original_provenance)
        self.assertGreater(len(compressed), 1)
        marker = compressed[0]
        self.assertIn(marker, {_ZLIB_MARKER, _ZSTD_MARKER})
        if _HAS_ZSTD:
            self.assertEqual(marker, _ZSTD_MARKER)
        else:
            self.assertEqual(marker, _ZLIB_MARKER)

    def test_zlib_payloads_always_decompressible(self) -> None:
        """Payloads written with the zlib marker must be decompressible on all envs."""
        case = positive_cases()[0]
        from chorais.runtime.replay_contract import serialize_provenance_bundle
        import json
        raw = json.dumps(serialize_provenance_bundle(case.original_provenance), sort_keys=True, separators=(",", ":")).encode("utf-8")
        zlib_payload = bytes([_ZLIB_MARKER]) + zlib.compress(raw, level=9)
        restored = decompress_provenance_bundle(zlib_payload)
        self.assertEqual(restored.schema_version, case.original_provenance.schema_version)

    def test_compaction_reduces_chain_depth_deterministically(self) -> None:
        case = positive_cases()[0]
        operational_events = list(case.original_provenance.operational_chain.events)
        operational_events.extend(operational_events * 200)
        inflated = replace(
            case.original_provenance,
            operational_chain=replace(
                case.original_provenance.operational_chain,
                events=operational_events,
            ),
        )

        compacted = compact_provenance_bundle(inflated, max_chain_depth=64)
        self.assertLessEqual(len(compacted.operational_chain.events), 64)
        self.assertEqual(
            compacted.operational_chain.events[0],
            inflated.operational_chain.events[0],
        )
        self.assertEqual(
            compacted.operational_chain.events[-1],
            inflated.operational_chain.events[-1],
        )


if __name__ == "__main__":
    unittest.main()
