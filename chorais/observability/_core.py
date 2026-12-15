from __future__ import annotations

import json
from collections import defaultdict
from typing import Any, Iterable, Mapping, Sequence

PLACEHOLDER_VERSION = "1.0"

TRACE_DOMAIN_ORDER = ("scena", "evaluator", "runtime", "distributed", "error")
TRACE_REQUIRED_EVENT_FIELDS = ("timestamp", "domain", "index", "kind", "message")
TRACE_REQUIRED_ENVELOPE_FIELDS = (
    "envelope_type",
    "schema_version",
    "cursor",
    "determinism",
    "replay",
    "distributed",
)
PROFILE_DOMAIN_ORDER = ("scena", "evaluator", "runtime", "distributed", "error")
DISTRIBUTED_LANE_ORDER = (
    "partition",
    "lease",
    "commit",
    "reconcile",
    "replay_collector",
    "distributed_error_reconcile",
)
REPLAY_MISMATCH_ORDER = (
    "order",
    "metadata",
    "cursor",
    "alignment",
    "distributed",
    "error",
    "state",
    "semantic",
    "unknown",
)
DETERMINISM_DOMAIN_ORDER = ("scena", "evaluator", "runtime", "distributed", "replay", "error", "metadata")
LINEAGE_RECORD_ORDER = ("node", "edge")


def coerce_mapping(value: Any) -> dict[str, Any]:
    if isinstance(value, Mapping):
        return dict(value)
    return {}


def coerce_sequence(value: Any) -> list[Any]:
    if value is None:
        return []
    if isinstance(value, list):
        return list(value)
    if isinstance(value, tuple):
        return list(value)
    if isinstance(value, set):
        return sorted(value, key=str)
    return [value]


def normalize_text(value: Any, default: str = "") -> str:
    if value is None:
        return default
    return str(value)


def normalize_ordered_values(values: Any) -> list[str]:
    if values is None:
        return []
    if isinstance(values, (list, tuple, set)):
        items = [normalize_text(value).strip() for value in values if normalize_text(value).strip()]
    else:
        item = normalize_text(values).strip()
        items = [item] if item else []
    seen: set[str] = set()
    ordered: list[str] = []
    for item in sorted(items):
        if item not in seen:
            seen.add(item)
            ordered.append(item)
    return ordered


def is_mapping(value: Any) -> bool:
    return isinstance(value, Mapping)


def canonical_json(value: Any, pretty: bool = False) -> str:
    if pretty:
        return json.dumps(value, sort_keys=True, indent=2)
    return json.dumps(value, sort_keys=True, separators=(",", ":"))


def render_table(columns: Sequence[str], rows: Sequence[Mapping[str, Any]]) -> str:
    header = " | ".join(columns)
    lines = [header]
    for row in rows:
        lines.append(" | ".join(render_cell(row.get(column)) for column in columns))
    return "\n".join(lines)


def render_cell(value: Any) -> str:
    if isinstance(value, Mapping):
        return canonical_json(dict(value), pretty=False)
    if isinstance(value, list):
        return canonical_json(value, pretty=False)
    if isinstance(value, tuple):
        return canonical_json(list(value), pretty=False)
    if isinstance(value, bool):
        return "true" if value else "false"
    if value is None:
        return ""
    return str(value)


def sort_rank(value: str, order: Sequence[str]) -> tuple[int, str]:
    normalized = normalize_text(value).lower()
    try:
        return (order.index(normalized), normalized)
    except ValueError:
        return (len(order), normalized)


def classify_domain(value: Any) -> str:
    normalized = normalize_text(value).strip().lower().replace("-", "_").replace(" ", "_")
    if normalized in {"", "unknown", "other"}:
        return "unknown"
    if normalized in {"scena", "scene"}:
        return "scena"
    if normalized in {"evaluator", "evaluation", "eval"}:
        return "evaluator"
    if normalized in {"runtime", "runtime_loop", "loop"}:
        return "runtime"
    if normalized in {"distributed", "sutarti"}:
        return "distributed"
    if normalized in {"replay", "replay_debug"}:
        return "replay"
    if normalized in {"error", "errors", "failure", "failures"}:
        return "error"
    if normalized in {"metadata", "meta"}:
        return "metadata"
    return normalized


def classify_trace_domain(record: Mapping[str, Any]) -> str:
    if "domain" in record:
        return classify_domain(record.get("domain"))
    if record.get("error") or record.get("exception") or record.get("failure"):
        return "error"
    if record.get("distributed") or record.get("lane") or record.get("reconcile_state"):
        return "distributed"
    if record.get("runtime") or record.get("runtime_step") or record.get("phase"):
        return "runtime"
    if record.get("evaluator") or record.get("evaluation") or record.get("step"):
        return "evaluator"
    if record.get("scena") or record.get("stage") or record.get("scene"):
        return "scena"
    return "unknown"


def classify_lane(record: Mapping[str, Any]) -> str:
    if "lane" in record:
        return classify_domain(record.get("lane"))
    kind = normalize_text(record.get("kind")).lower()
    if "partition" in kind:
        return "partition"
    if "lease" in kind:
        return "lease"
    if "commit" in kind:
        return "commit"
    if "reconcile" in kind:
        return "reconcile"
    if "replay" in kind:
        return "replay_collector"
    if "error" in kind:
        return "distributed_error_reconcile"
    return "unknown"


def classify_mismatch_domain(record: Mapping[str, Any]) -> str:
    if "mismatch_domain" in record and record.get("mismatch_domain") is not None:
        return classify_domain(record.get("mismatch_domain"))
    if record.get("order_mismatch"):
        return "order"
    if record.get("metadata_mismatch"):
        return "metadata"
    if record.get("cursor_mismatch"):
        return "cursor"
    if record.get("alignment_mismatch"):
        return "alignment"
    if record.get("distributed_mismatch"):
        return "distributed"
    if record.get("error_mismatch"):
        return "error"
    if record.get("state_mismatch"):
        return "state"
    if record.get("semantic_mismatch"):
        return "semantic"
    if record.get("error") or record.get("exception"):
        return "error"
    return "unknown"


def classify_determinism_domain(record: Mapping[str, Any]) -> str:
    if "domain" in record:
        return classify_domain(record.get("domain"))
    if record.get("replay"):
        return "replay"
    if record.get("distributed"):
        return "distributed"
    if record.get("metadata"):
        return "metadata"
    if record.get("error"):
        return "error"
    return "unknown"


def classify_lineage_record_type(record: Mapping[str, Any]) -> str:
    if "record_type" in record:
        return normalize_text(record.get("record_type")).lower() or "node"
    if record.get("source") is not None and record.get("target") is not None:
        return "edge"
    return "node"


def normalize_timestamp(value: Any, fallback_index: int) -> tuple[int, float | str, str]:
    if value is None:
        return (2, float(fallback_index), normalize_text(fallback_index))
    if isinstance(value, bool):
        return (1, normalize_text(value), normalize_text(value))
    if isinstance(value, (int, float)):
        return (0, float(value), normalize_text(value))
    text = normalize_text(value).strip()
    if not text:
        return (2, float(fallback_index), normalize_text(fallback_index))
    try:
        return (0, float(text), text)
    except ValueError:
        return (1, text, text)


def record_matches_filters(record: Mapping[str, Any], filters: Mapping[str, Any], field_names: Sequence[str]) -> bool:
    for field_name in field_names:
        values = normalize_ordered_values(filters.get(field_name))
        if not values:
            continue
        value = normalize_text(record.get(field_name, record.get(field_name.replace("_", "-")))).lower()
        if value not in values:
            return False
    if filters.get("error"):
        if not (record.get("error") or record.get("exception") or record.get("failure") or classify_domain(record.get("domain")) == "error"):
            return False
    return True


def build_rows_from_mapping(groups: Mapping[str, Sequence[Mapping[str, Any]]], key_name: str) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for key in sorted(groups.keys()):
        rows.append({key_name: key, "count": len(groups[key])})
    return rows


def count_by_key(records: Sequence[Mapping[str, Any]], key_name: str) -> list[dict[str, Any]]:
    counts: dict[str, int] = defaultdict(int)
    for record in records:
        counts[normalize_text(record.get(key_name)).lower() or "unknown"] += 1
    return [{key_name: key, "count": counts[key]} for key in sorted(counts.keys())]


def missing_required_fields(record: Mapping[str, Any], field_names: Sequence[str]) -> list[str]:
    missing: list[str] = []
    for field_name in field_names:
        if field_name not in record or record.get(field_name) is None:
            missing.append(field_name)
    return missing


def validate_trace_envelope_required_fields(envelope: Mapping[str, Any]) -> list[str]:
    missing = missing_required_fields(envelope, TRACE_REQUIRED_ENVELOPE_FIELDS)
    if not missing and normalize_text(envelope.get("envelope_type")).strip().lower() != "trace":
        return ["envelope_type"]
    return missing


class ObservabilityToolV1Base:
    tool_name = "observability_tool_v1"
    display_name = "Observability Tool v1"
    version = PLACEHOLDER_VERSION

    def analyze(
        self,
        envelope: Mapping[str, Any],
        reference_envelope: Mapping[str, Any] | None = None,
        filters: Mapping[str, Any] | None = None,
    ) -> dict[str, Any]:
        raise NotImplementedError

    def render(
        self,
        envelope: Mapping[str, Any],
        fmt: str = "json",
        reference_envelope: Mapping[str, Any] | None = None,
        filters: Mapping[str, Any] | None = None,
    ) -> str:
        result = self.analyze(envelope, reference_envelope=reference_envelope, filters=filters)
        return render_result(result, fmt)


def render_result(result: Mapping[str, Any], fmt: str = "json") -> str:
    """Render an analysis result; fail-explicit for unsupported formats.

    WS3-D-H4 gate H4-5 (H3-D5): an unsupported format raises ``ValueError``
    instead of silently substituting JSON. Callers are argparse-restricted to
    json/table/ndjson, so the raise only fires on programmatic misuse.
    """
    if fmt == "table":
        return render_table(result.get("columns", ("message",)), coerce_sequence(result.get("rows", [])))
    if fmt == "ndjson":
        return canonical_json(dict(result), pretty=False)
    if fmt == "json":
        return canonical_json(dict(result), pretty=True)
    raise ValueError(f"unsupported output format: {fmt!r}")


def error_result(tool_name: str, message: str, details: Mapping[str, Any] | None = None) -> dict[str, Any]:
    detail_payload = coerce_mapping(details)
    rows = [
        {"field": "tool", "value": tool_name},
        {"field": "status", "value": "error"},
        {"field": "message", "value": message},
    ]
    if detail_payload:
        rows.append({"field": "details", "value": detail_payload})
    return {
        "tool": tool_name,
        "status": "error",
        "message": message,
        "version": PLACEHOLDER_VERSION,
        "columns": ("field", "value"),
        "rows": rows,
        "details": detail_payload,
    }
