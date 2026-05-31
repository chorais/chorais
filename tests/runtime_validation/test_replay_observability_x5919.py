"""Tests for X.5.9.19 — Replay-Indexed Observability.

Validates that runtime traces can be enriched with replay correlation
metadata, that correlation can be extracted from stored event streams,
and that the replay-indexed observability report carries correct fields.
"""
from __future__ import annotations

import unittest
from typing import Any

from chorais.runtime.replay_observability import (
    REPLAY_ID_KEY,
    PROVENANCE_HASH_KEY,
    SCHEMA_VERSION_KEY,
    ReplayCorrelationMetadata,
    ReplayIndexedObservabilityReport,
    build_replay_indexed_report,
    enrich_trace_event,
    enrich_trace_events,
    extract_replay_correlation,
)
from chorais.runtime.replay_harness import replay_scena
from tests.replay_golden.scenarios import positive_cases


def _sample_event(kind: str = "stage_execution_start", **metadata: Any) -> dict[str, Any]:
    return {"event_kind": kind, "source": "runtime_loop", "metadata": dict(metadata)}


class TestReplayCorrelationMetadata(unittest.TestCase):
    def test_from_provenance_is_deterministic(self) -> None:
        case = positive_cases()[0]
        _, provenance_a, _ = replay_scena(case.context, case.original_provenance)
        _, provenance_b, _ = replay_scena(case.context, case.original_provenance)
        meta_a = ReplayCorrelationMetadata.from_provenance(provenance_a)
        meta_b = ReplayCorrelationMetadata.from_provenance(provenance_b)
        self.assertEqual(meta_a.replay_id, meta_b.replay_id)
        self.assertEqual(meta_a.provenance_hash, meta_b.provenance_hash)

    def test_replay_id_equals_provenance_hash(self) -> None:
        case = positive_cases()[0]
        _, provenance, _ = replay_scena(case.context, case.original_provenance)
        meta = ReplayCorrelationMetadata.from_provenance(provenance)
        self.assertEqual(meta.replay_id, meta.provenance_hash)

    def test_schema_version_carried(self) -> None:
        case = positive_cases()[0]
        _, provenance, _ = replay_scena(case.context, case.original_provenance)
        meta = ReplayCorrelationMetadata.from_provenance(provenance)
        self.assertEqual(meta.schema_version, provenance.schema_version)


class TestTraceEnrichment(unittest.TestCase):
    def _sample_correlation(self) -> ReplayCorrelationMetadata:
        return ReplayCorrelationMetadata(
            replay_id="abc123",
            provenance_hash="abc123",
            schema_version="1.0.0",
        )

    def test_enrich_trace_event_injects_replay_keys(self) -> None:
        event = _sample_event("runtime_loop_start")
        correlation = self._sample_correlation()
        enriched = enrich_trace_event(event, correlation)
        self.assertEqual(enriched["metadata"][REPLAY_ID_KEY], "abc123")
        self.assertEqual(enriched["metadata"][PROVENANCE_HASH_KEY], "abc123")
        self.assertEqual(enriched["metadata"][SCHEMA_VERSION_KEY], "1.0.0")

    def test_enrich_preserves_existing_metadata(self) -> None:
        event = _sample_event("stage_execution_start", stage_id="s1", logical_time=5)
        correlation = self._sample_correlation()
        enriched = enrich_trace_event(event, correlation)
        self.assertEqual(enriched["metadata"]["stage_id"], "s1")
        self.assertEqual(enriched["metadata"]["logical_time"], 5)
        self.assertIn(REPLAY_ID_KEY, enriched["metadata"])

    def test_enrich_non_dict_event_is_returned_unchanged(self) -> None:
        correlation = self._sample_correlation()
        result = enrich_trace_event("not a dict", correlation)  # type: ignore[arg-type]
        self.assertEqual(result, "not a dict")

    def test_enrich_trace_events_all_events_enriched(self) -> None:
        events = [_sample_event(f"event_{i}") for i in range(5)]
        correlation = self._sample_correlation()
        enriched = enrich_trace_events(events, correlation)
        self.assertEqual(len(enriched), 5)
        for e in enriched:
            self.assertIn(REPLAY_ID_KEY, e["metadata"])

    def test_original_event_not_mutated_by_enrichment(self) -> None:
        event = _sample_event("stage_execution_start")
        correlation = self._sample_correlation()
        enrich_trace_event(event, correlation)
        self.assertNotIn(REPLAY_ID_KEY, event.get("metadata", {}))


class TestExtractReplayCorrelation(unittest.TestCase):
    def test_extract_from_enriched_stream(self) -> None:
        correlation = ReplayCorrelationMetadata(
            replay_id="deadbeef",
            provenance_hash="deadbeef",
            schema_version="1.0.0",
        )
        events = enrich_trace_events(
            [_sample_event("runtime_loop_start"), _sample_event("stage_execution_end")],
            correlation,
        )
        recovered = extract_replay_correlation(events)
        self.assertIsNotNone(recovered)
        assert recovered is not None
        self.assertEqual(recovered.replay_id, "deadbeef")
        self.assertEqual(recovered.provenance_hash, "deadbeef")

    def test_extract_returns_none_for_unenriched_stream(self) -> None:
        events = [_sample_event("runtime_loop_start"), _sample_event("stage_execution_end")]
        self.assertIsNone(extract_replay_correlation(events))

    def test_extract_returns_none_for_empty_stream(self) -> None:
        self.assertIsNone(extract_replay_correlation([]))

    def test_extract_uses_first_enriched_event(self) -> None:
        plain = _sample_event("runtime_loop_start")
        correlation = ReplayCorrelationMetadata(
            replay_id="first_hash",
            provenance_hash="first_hash",
            schema_version="1.0.0",
        )
        enriched_first = enrich_trace_event(_sample_event("stage_execution_start"), correlation)
        correlation_second = ReplayCorrelationMetadata(
            replay_id="second_hash",
            provenance_hash="second_hash",
            schema_version="1.0.0",
        )
        enriched_second = enrich_trace_event(_sample_event("stage_execution_end"), correlation_second)
        recovered = extract_replay_correlation([plain, enriched_first, enriched_second])
        assert recovered is not None
        self.assertEqual(recovered.replay_id, "first_hash")


class TestReplayIndexedObservabilityReport(unittest.TestCase):
    def _fake_obs_report(self) -> object:
        class FakeReport:
            total_stages_executed = 3
            total_tool_invocations = 2
            total_memory_operations = 1
            policy_violations = 0
            routing_decisions = 2
            termination_reason = "max_stages_reached"
            logical_time_end = 10
            diagnostics = {"entry_stage_id": "s1"}

        return FakeReport()

    def test_build_report_includes_correlation(self) -> None:
        correlation = ReplayCorrelationMetadata(
            replay_id="cafe",
            provenance_hash="cafe",
            schema_version="1.0.0",
        )
        report = build_replay_indexed_report(
            observability_report=self._fake_obs_report(),
            correlation=correlation,
        )
        self.assertEqual(report.replay_correlation, correlation)
        self.assertEqual(report.total_stages_executed, 3)
        self.assertEqual(report.termination_reason, "max_stages_reached")

    def test_build_report_without_correlation(self) -> None:
        report = build_replay_indexed_report(observability_report=self._fake_obs_report())
        self.assertIsNone(report.replay_correlation)

    def test_replay_correlation_links_trace_to_replay(self) -> None:
        """End-to-end: run replay, enrich trace stream, extract correlation."""
        case = positive_cases()[0]
        _, provenance, _ = replay_scena(case.context, case.original_provenance)
        metadata = ReplayCorrelationMetadata.from_provenance(provenance)

        events = [
            _sample_event("runtime_loop_start"),
            _sample_event("stage_execution_end"),
        ]
        enriched = enrich_trace_events(events, metadata)
        recovered = extract_replay_correlation(enriched)

        self.assertIsNotNone(recovered)
        assert recovered is not None
        self.assertEqual(recovered.replay_id, metadata.replay_id)


if __name__ == "__main__":
    unittest.main()
