"""X.9.5 deterministic enforcement conformance report generator."""

from __future__ import annotations

from typing import Any, Mapping, Sequence

from chorais.runtime.replay_contract import canonical_hash

_ADMISSION_CODES: tuple[str, ...] = ("X9.E001", "X9.E002", "X9.E003", "X9.E004", "X9.E005")


def generate_admission_conformance_report(
    trace_envelope: Any,
    replay_result: Any,
    enforcement_decisions: Any,
) -> dict[str, Any]:
    """Generate deterministic admission enforcement conformance summary.

    This function is pure and performs no I/O or runtime mutation.
    """
    trace_decisions, trace_diagnostics, recorded_trace_hash = _extract_trace_payload(trace_envelope)
    enforced_decisions = _to_dict_list(enforcement_decisions)
    raw_decisions = enforced_decisions if enforced_decisions else trace_decisions
    effective_decisions = _filter_governed(raw_decisions)
    effective_trace_decisions = _filter_governed(trace_decisions)

    diagnostics_from_decisions = _extract_diagnostics_from_decisions(effective_decisions)
    effective_diagnostics = (
        _extract_diagnostics_from_decisions(effective_trace_decisions)
        if trace_diagnostics
        else diagnostics_from_decisions
    )

    code_counts = _count_codes(effective_decisions, "enforcement_code")
    diagnostics_counts = _count_codes(effective_diagnostics, "code")

    allowed = sum(1 for item in effective_decisions if bool(item.get("allowed")))
    rejected = len(effective_decisions) - allowed

    trace_count_matches = len(effective_trace_decisions) == len(effective_decisions)
    diagnostic_count_matches = len(effective_diagnostics) == len(diagnostics_from_decisions)
    ordering_matches = _decision_order(effective_trace_decisions) == _decision_order(effective_decisions)

    replay_payload = _as_mapping(replay_result)
    replay_trace_match = _replay_matches(
        replay_payload.get("replayed_decisions"),
        trace_decisions,
        fallback=_as_bool(replay_payload.get("replay_matches_trace"), default=True),
    )
    replay_enforcement_match = _replay_matches(
        replay_payload.get("replayed_decisions"),
        effective_decisions,
        fallback=_as_bool(replay_payload.get("replay_matches_enforcement"), default=True),
    )

    computed_trace_hash = canonical_hash(
        {
            "enforcement_decisions": [_stable(item) for item in trace_decisions],
            "enforcement_diagnostics": [_stable(item) for item in trace_diagnostics],
        }
    )
    hash_matches = (
        str(recorded_trace_hash).strip() == ""
        or str(recorded_trace_hash).strip() == computed_trace_hash
    )
    if "hash_matches" in replay_payload:
        hash_matches = hash_matches and bool(replay_payload.get("hash_matches"))

    governance_schema_version = _governance_schema_version(effective_decisions, trace_envelope)

    report = {
        "schema_version": "x9.enforcement.conformance.1",
        "governance_schema_version": governance_schema_version,
        "enforcement_summary": {
            "total_decisions": len(effective_decisions),
            "allowed": allowed,
            "rejected": rejected,
            "by_code": code_counts,
        },
        "diagnostics_summary": {
            "total_diagnostics": len(effective_diagnostics),
            "by_code": diagnostics_counts,
        },
        "trace_alignment": {
            "decision_count_matches": trace_count_matches,
            "diagnostic_count_matches": diagnostic_count_matches,
            "ordering_matches": ordering_matches,
        },
        "replay_alignment": {
            "replay_matches_trace": replay_trace_match,
            "replay_matches_enforcement": replay_enforcement_match,
        },
        "determinism": {
            "hash_matches": hash_matches,
            "deterministic": (
                hash_matches
                and trace_count_matches
                and diagnostic_count_matches
                and ordering_matches
                and replay_trace_match
                and replay_enforcement_match
            ),
        },
        "pipeline_coverage": {
            "hub": _surface_seen(effective_decisions, "hub"),
            "envelope": _surface_seen(effective_decisions, "envelope"),
            "discovery": _surface_seen(effective_decisions, "discovery"),
            "loader": _surface_seen(effective_decisions, "loader"),
            "persona_provider": _surface_seen(effective_decisions, "persona", "provider"),
        },
    }
    return _stable(report)


def _extract_trace_payload(trace_envelope: Any) -> tuple[list[dict[str, Any]], list[dict[str, Any]], str]:
    if hasattr(trace_envelope, "enforcement_decisions"):
        trace_decisions = _to_dict_list(getattr(trace_envelope, "enforcement_decisions"))
        trace_diagnostics = _to_dict_list(getattr(trace_envelope, "enforcement_diagnostics", ()))
        runtime_metadata = _as_mapping(getattr(trace_envelope, "runtime_metadata", {}))
        return trace_decisions, trace_diagnostics, str(runtime_metadata.get("enforcement_trace_hash") or "")

    payload = _as_mapping(trace_envelope)
    trace_decisions = _to_dict_list(payload.get("enforcement_decisions"))
    trace_diagnostics = _to_dict_list(payload.get("enforcement_diagnostics"))
    trace_hash = str(
        payload.get("enforcement_trace_hash")
        or _as_mapping(payload.get("runtime_metadata")).get("enforcement_trace_hash")
        or ""
    )
    return trace_decisions, trace_diagnostics, trace_hash


def _governance_schema_version(decisions: Sequence[Mapping[str, Any]], trace_envelope: Any) -> str:
    for item in decisions:
        snapshot = _as_mapping(item.get("safe_metadata_snapshot"))
        value = str(snapshot.get("governance_schema_version") or "").strip()
        if value:
            return value

    payload = _as_mapping(trace_envelope)
    metadata = _as_mapping(payload.get("runtime_metadata"))
    value = str(metadata.get("governance_schema_version") or "").strip()
    return value


def _extract_diagnostics_from_decisions(decisions: Sequence[Mapping[str, Any]]) -> list[dict[str, Any]]:
    diagnostics: list[dict[str, Any]] = []
    for item in decisions:
        code = str(item.get("diagnostic_code") or "NONE")
        if code in _ADMISSION_CODES:
            diagnostics.append(
                {
                    "code": code,
                    "call_site": str(item.get("call_site") or ""),
                    "message": str(item.get("diagnostic_message") or ""),
                }
            )
    return diagnostics


def _count_codes(items: Sequence[Mapping[str, Any]], field_name: str) -> dict[str, int]:
    counts = {code: 0 for code in _ADMISSION_CODES}
    for item in items:
        code = str(item.get(field_name) or "")
        if code in counts:
            counts[code] += 1
    return counts


def _surface_seen(decisions: Sequence[Mapping[str, Any]], *call_sites: str) -> bool:
    expected = {str(item) for item in call_sites}
    for item in decisions:
        if str(item.get("call_site") or "") in expected:
            return True
    return False


def _is_governed(decision: Mapping[str, Any]) -> bool:
    snapshot = _as_mapping(decision.get("safe_metadata_snapshot"))
    schema_version = str(snapshot.get("governance_schema_version") or "").strip()
    if schema_version:
        return True
    if bool(snapshot.get("has_governance_contract")):
        return True
    try:
        allowlist_count = int(snapshot.get("provider_allowlist_count") or 0)
    except (TypeError, ValueError):
        allowlist_count = 0
    return allowlist_count > 0


def _replay_matches(replayed: Any, expected: Sequence[Mapping[str, Any]], *, fallback: bool) -> bool:
    replayed_list = _filter_governed(_to_dict_list(replayed))
    if not replayed_list:
        return fallback
    if len(replayed_list) != len(expected):
        return False
    return _decision_order(replayed_list) == _decision_order(expected)


def _filter_governed(decisions: Sequence[Mapping[str, Any]]) -> list[dict[str, Any]]:
    return [dict(item) for item in decisions if _is_governed(item)]


def _decision_order(items: Sequence[Mapping[str, Any]]) -> list[tuple[str, str, str]]:
    return [
        (
            str(item.get("call_site") or ""),
            str(item.get("enforcement_code") or ""),
            str(item.get("decision") or ("allowed" if bool(item.get("allowed")) else "rejected")),
        )
        for item in items
    ]


def _as_mapping(value: Any) -> Mapping[str, Any]:
    if isinstance(value, Mapping):
        return value
    return {}


def _to_dict_list(value: Any) -> list[dict[str, Any]]:
    if isinstance(value, Sequence) and not isinstance(value, (str, bytes, bytearray)):
        return [dict(_as_mapping(item)) for item in value]
    return []


def _as_bool(value: Any, *, default: bool) -> bool:
    if isinstance(value, bool):
        return value
    return default


def _stable(value: Any) -> Any:
    if isinstance(value, Mapping):
        return {str(k): _stable(v) for k, v in sorted(value.items(), key=lambda pair: str(pair[0]))}
    if isinstance(value, (list, tuple)):
        return [_stable(item) for item in value]
    return value


__all__ = ["generate_admission_conformance_report"]
