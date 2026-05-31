from __future__ import annotations

from typing import Any, Mapping

from ._core import (
    ObservabilityToolV1Base,
    classify_mismatch_domain,
    coerce_mapping,
    coerce_sequence,
    normalize_ordered_values,
    normalize_text,
    record_matches_filters,
    REPLAY_MISMATCH_ORDER,
    sort_rank,
)


class ReplayInspectorV1(ObservabilityToolV1Base):
    tool_name = "replay_inspector_v1"
    display_name = "Replay Inspector v1"

    def analyze(
        self,
        envelope: Mapping[str, Any],
        reference_envelope: Mapping[str, Any] | None = None,
        filters: Mapping[str, Any] | None = None,
    ) -> dict[str, Any]:
        filters = coerce_mapping(filters)
        envelope_data = coerce_mapping(envelope)
        reference_data = coerce_mapping(reference_envelope)
        raw_entries = coerce_sequence(envelope_data.get("replay_chain") or envelope_data.get("events") or envelope_data.get("records"))
        normalized_entries = [normalize_replay_entry(coerce_mapping(entry), index) for index, entry in enumerate(raw_entries)]
        filtered_entries = [
            entry
            for entry in normalized_entries
            if record_matches_filters(entry, filters, ("domain", "name", "mismatch_domain"))
        ]
        alignment_rows = build_alignment_rows(filtered_entries)
        mismatch_rows = build_mismatch_rows(filtered_entries, reference_data)
        rows = mismatch_rows if mismatch_rows else alignment_rows
        return {
            "tool": self.tool_name,
            "status": "ok",
            "version": self.version,
            "columns": ("position", "domain", "mismatch_domain", "status", "expected", "actual"),
            "rows": rows,
            "summary": {
                "entry_count": len(filtered_entries),
                "drift_count": sum(1 for entry in filtered_entries if entry["status"] != "aligned"),
                "mismatch_domains": [row["mismatch_domain"] for row in mismatch_rows],
            },
            "alignment": alignment_rows,
            "mismatches": mismatch_rows,
        }


def normalize_replay_entry(entry: Mapping[str, Any], index: int) -> dict[str, Any]:
    domain = normalize_text(entry.get("domain", entry.get("kind", "unknown"))).lower()
    mismatch_domain = classify_mismatch_domain(entry)
    expected = entry.get("expected", entry.get("reference", entry.get("baseline", None)))
    actual = entry.get("actual", entry.get("observed", entry.get("value", None)))
    status = normalize_text(entry.get("status", entry.get("state", "aligned"))).lower()
    if expected is not None or actual is not None:
        status = "aligned" if expected == actual else "drift"
    return {
        "position": int(entry.get("position", entry.get("index", index))),
        "domain": domain,
        "name": normalize_text(entry.get("name", entry.get("step", f"step-{index}"))),
        "mismatch_domain": mismatch_domain,
        "status": status,
        "expected": expected,
        "actual": actual,
        "message": normalize_text(entry.get("message", entry.get("detail", ""))),
        "raw": dict(entry),
    }


def build_alignment_rows(entries: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return sorted(
        (
            {
                "position": entry["position"],
                "domain": entry["domain"],
                "mismatch_domain": entry["mismatch_domain"],
                "status": entry["status"],
                "expected": entry["expected"],
                "actual": entry["actual"],
            }
            for entry in entries
        ),
        key=lambda row: (row["position"], sort_rank(row["mismatch_domain"], REPLAY_MISMATCH_ORDER), row["domain"].lower()),
    )


def build_mismatch_rows(entries: list[dict[str, Any]], reference_data: Mapping[str, Any]) -> list[dict[str, Any]]:
    reference_entries = coerce_sequence(reference_data.get("replay_chain") or reference_data.get("events") or reference_data.get("records"))
    if not reference_entries:
        return [row for row in build_alignment_rows(entries) if row["status"] != "aligned"]
    reference_normalized = [normalize_replay_entry(coerce_mapping(entry), index) for index, entry in enumerate(reference_entries)]
    row_pairs = []
    for position, entry in enumerate(entries):
        reference_entry = reference_normalized[position] if position < len(reference_normalized) else None
        if reference_entry is None:
            row_pairs.append(
                {
                    "position": entry["position"],
                    "domain": entry["domain"],
                    "mismatch_domain": entry["mismatch_domain"],
                    "status": "drift",
                    "expected": None,
                    "actual": entry["actual"],
                }
            )
            continue
        expected = reference_entry["actual"]
        actual = entry["actual"]
        status = "aligned" if expected == actual else "drift"
        row_pairs.append(
            {
                "position": entry["position"],
                "domain": entry["domain"],
                "mismatch_domain": classify_mismatch_domain({"mismatch_domain": entry["mismatch_domain"] if expected == actual else reference_entry["mismatch_domain"]}),
                "status": status,
                "expected": expected,
                "actual": actual,
            }
        )
    mismatches = [row for row in row_pairs if row["status"] != "aligned"]
    if len(reference_normalized) > len(entries):
        for position in range(len(entries), len(reference_normalized)):
            reference_entry = reference_normalized[position]
            row_pairs.append(
                {
                    "position": reference_entry["position"],
                    "domain": reference_entry["domain"],
                    "mismatch_domain": reference_entry["mismatch_domain"],
                    "status": "drift",
                    "expected": reference_entry["actual"],
                    "actual": None,
                }
            )
        mismatches = [row for row in row_pairs if row["status"] != "aligned"]
    return sorted(mismatches, key=lambda row: (sort_rank(row["mismatch_domain"], REPLAY_MISMATCH_ORDER), row["position"], row["domain"].lower()))
