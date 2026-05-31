from __future__ import annotations

from typing import Any, Mapping

from ._core import (
    DETERMINISM_DOMAIN_ORDER,
    ObservabilityToolV1Base,
    classify_determinism_domain,
    coerce_mapping,
    coerce_sequence,
    normalize_ordered_values,
    normalize_text,
    record_matches_filters,
    sort_rank,
)


class DeterminismVisualiserV1(ObservabilityToolV1Base):
    tool_name = "determinism_visualiser_v1"
    display_name = "Determinism Visualiser v1"

    def analyze(
        self,
        envelope: Mapping[str, Any],
        reference_envelope: Mapping[str, Any] | None = None,
        filters: Mapping[str, Any] | None = None,
    ) -> dict[str, Any]:
        filters = coerce_mapping(filters)
        envelope_data = coerce_mapping(envelope)
        reference_data = coerce_mapping(reference_envelope)
        raw_entries = coerce_sequence(envelope_data.get("domains") or envelope_data.get("checks") or envelope_data.get("comparisons") or envelope_data.get("digests"))
        normalized_entries = [normalize_determinism_entry(coerce_mapping(entry), index) for index, entry in enumerate(raw_entries)]
        filtered_entries = [
            entry
            for entry in normalized_entries
            if record_matches_filters(entry, filters, ("domain", "name", "status"))
        ]
        domain_rows = build_determinism_rows(filtered_entries, reference_data)
        rows = domain_rows
        return {
            "tool": self.tool_name,
            "status": "ok",
            "version": self.version,
            "columns": ("domain", "status", "stable", "observed", "reference", "digest"),
            "rows": rows,
            "summary": {
                "domain_count": len(domain_rows),
                "stable_count": sum(1 for row in domain_rows if row["stable"]),
                "drift_count": sum(1 for row in domain_rows if not row["stable"]),
            },
            "stability_matrix": domain_rows,
        }


def normalize_determinism_entry(entry: Mapping[str, Any], index: int) -> dict[str, Any]:
    domain = classify_determinism_domain(entry)
    observed = entry.get("observed", entry.get("value", entry.get("actual", None)))
    reference = entry.get("reference", entry.get("baseline", entry.get("expected", None)))
    digest = entry.get("digest", entry.get("hash", entry.get("signature", None)))
    status = normalize_text(entry.get("status", "stable")).lower()
    if observed is not None or reference is not None:
        status = "stable" if observed == reference else "drift"
    return {
        "index": int(entry.get("index", index)),
        "domain": domain,
        "name": normalize_text(entry.get("name", entry.get("check", f"domain-{index}"))),
        "status": status,
        "stable": status == "stable",
        "observed": observed,
        "reference": reference,
        "digest": digest,
        "raw": dict(entry),
    }


def build_determinism_rows(entries: list[dict[str, Any]], reference_data: Mapping[str, Any]) -> list[dict[str, Any]]:
    reference_entries = coerce_sequence(reference_data.get("domains") or reference_data.get("checks") or reference_data.get("comparisons") or reference_data.get("digests"))
    reference_by_domain = {
        normalize_determinism_entry(coerce_mapping(entry), index)["domain"]: normalize_determinism_entry(coerce_mapping(entry), index)
        for index, entry in enumerate(reference_entries)
    }
    rows: list[dict[str, Any]] = []
    for entry in entries:
        reference_entry = reference_by_domain.get(entry["domain"])
        if reference_entry and entry["reference"] is None:
            entry = {**entry, "reference": reference_entry["observed"], "stable": entry["observed"] == reference_entry["observed"], "status": "stable" if entry["observed"] == reference_entry["observed"] else "drift"}
        rows.append(
            {
                "domain": entry["domain"],
                "status": entry["status"],
                "stable": entry["stable"],
                "observed": entry["observed"],
                "reference": entry["reference"],
                "digest": entry["digest"],
            }
        )
    return sorted(rows, key=lambda row: (sort_rank(row["domain"], DETERMINISM_DOMAIN_ORDER), row["status"], normalize_text(row["digest"]).lower()))
