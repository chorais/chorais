"""X.9 runtime helpers for enforcement integration hooks.

Keeps side-effectful session-log emission out of the pure enforcement contract.
"""

from __future__ import annotations

from copy import deepcopy
from contextvars import ContextVar
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Mapping

from chorais.execution.x9_enforcement_contract import X9EnforcementResult, run_x9_enforcement_gate


X9_DISCOVERY_DIAGNOSTIC_CODE = "X9.E003"
X9_LOADER_DIAGNOSTIC_CODE = "X9.E004"
X9_ENVELOPE_DIAGNOSTIC_CODE = "X9.E005"


_X9_SESSION_LOG_PATH = (
    Path(__file__).resolve().parents[2]
    / "fugue_docs"
    / "session_logs"
    / "tranche-X.9"
    / "2026-05-29-branch-0-x9-session-log.md"
)

_X9_TRACE_STATE: ContextVar[dict[str, Any] | None] = ContextVar("x9_trace_state", default=None)
_X9_REPLAY_ORACLE_REF = "x9.replay.oracle.v1"


def run_x9_gate_with_session_log(
    *,
    call_site: str,
    category: str,
    entry_name: str,
    metadata: Mapping[str, Any] | None,
    extra_context: Mapping[str, Any] | None = None,
) -> X9EnforcementResult:
    context = {
        "call_site": call_site,
        "category": category,
        "entry_name": entry_name,
        **(dict(extra_context) if isinstance(extra_context, Mapping) else {}),
    }
    metadata_map = dict(metadata) if isinstance(metadata, Mapping) else {}
    result = run_x9_enforcement_gate(context, metadata_map)
    canonical_result = _canonicalize_x9_result(
        call_site=call_site,
        category=category,
        entry_name=entry_name,
        metadata=metadata_map,
        result=result,
    )
    decision = _build_enforcement_decision(
        call_site=call_site,
        category=category,
        entry_name=entry_name,
        metadata=metadata_map,
        extra_context=(dict(extra_context) if isinstance(extra_context, Mapping) else {}),
        result=canonical_result,
    )
    _append_trace_decision(decision, canonical_result)
    append_x9_session_log_decision(
        call_site=call_site,
        category=category,
        entry_name=entry_name,
        allowed=canonical_result.allowed,
        reason=canonical_result.reason,
        enforcement_code=canonical_result.enforcement_code,
        diagnostic_code=(
            str(canonical_result.diagnostics[0].get("code"))
            if canonical_result.diagnostics
            else "NONE"
        ),
        diagnostic_message=(
            str(canonical_result.diagnostics[0].get("message"))
            if canonical_result.diagnostics
            else "none"
        ),
        metadata_snapshot=x9_safe_metadata_snapshot(metadata_map),
        trace_envelope_ref=str(decision.get("trace_envelope_ref") or "trace:unbound"),
        replay_oracle_ref=str(decision.get("replay_oracle_ref") or _X9_REPLAY_ORACLE_REF),
    )
    return canonical_result


def begin_x9_trace_collection(*, trace_envelope_ref: str, replay_oracle_ref: str = _X9_REPLAY_ORACLE_REF) -> None:
    _X9_TRACE_STATE.set(
        {
            "trace_envelope_ref": str(trace_envelope_ref).strip() or "trace:unbound",
            "replay_oracle_ref": str(replay_oracle_ref).strip() or _X9_REPLAY_ORACLE_REF,
            "enforcement_decisions": [],
            "enforcement_diagnostics": [],
        }
    )


def end_x9_trace_collection() -> None:
    _X9_TRACE_STATE.set(None)


def get_x9_trace_snapshot() -> dict[str, Any]:
    state = _X9_TRACE_STATE.get()
    if not isinstance(state, Mapping):
        return {
            "trace_envelope_ref": "trace:unbound",
            "replay_oracle_ref": _X9_REPLAY_ORACLE_REF,
            "enforcement_decisions": [],
            "enforcement_diagnostics": [],
        }
    return {
        "trace_envelope_ref": str(state.get("trace_envelope_ref") or "trace:unbound"),
        "replay_oracle_ref": str(state.get("replay_oracle_ref") or _X9_REPLAY_ORACLE_REF),
        "enforcement_decisions": [dict(item) for item in list(state.get("enforcement_decisions") or [])],
        "enforcement_diagnostics": [dict(item) for item in list(state.get("enforcement_diagnostics") or [])],
    }


def replay_x9_enforcement_decision(decision: Mapping[str, Any]) -> dict[str, Any]:
    context = dict(_as_mapping(decision.get("replay_context")))
    metadata = dict(_as_mapping(decision.get("replay_metadata")))
    base_result = run_x9_enforcement_gate(context, metadata)
    canonical = _canonicalize_x9_result(
        call_site=str(context.get("call_site") or "unknown"),
        category=str(context.get("category") or "unknown"),
        entry_name=str(context.get("entry_name") or "unknown"),
        metadata=metadata,
        result=base_result,
    )
    return _build_enforcement_decision(
        call_site=str(context.get("call_site") or "unknown"),
        category=str(context.get("category") or "unknown"),
        entry_name=str(context.get("entry_name") or "unknown"),
        metadata=metadata,
        extra_context={
            key: value
            for key, value in context.items()
            if key not in {"call_site", "category", "entry_name"}
        },
        result=canonical,
        trace_envelope_ref=str(decision.get("trace_envelope_ref") or "trace:unbound"),
        replay_oracle_ref=str(decision.get("replay_oracle_ref") or _X9_REPLAY_ORACLE_REF),
    )


def validate_x9_replay_oracle(
    *,
    enforcement_decisions: list[Mapping[str, Any]] | tuple[Mapping[str, Any], ...],
    enforcement_diagnostics: list[Mapping[str, Any]] | tuple[Mapping[str, Any], ...],
) -> None:
    if not enforcement_decisions:
        raise ValueError("Replay divergence: missing X.9 enforcement decisions")

    replayed_decisions: list[dict[str, Any]] = []
    replayed_diagnostics: list[dict[str, Any]] = []
    for item in enforcement_decisions:
        replayed = replay_x9_enforcement_decision(item)
        replayed_decisions.append(replayed)
        if replayed.get("allowed") is False:
            replayed_diagnostics.extend(list(replayed.get("replay_diagnostics") or []))

    for index, observed in enumerate(enforcement_decisions):
        replayed = replayed_decisions[index]
        for field_name in (
            "enforcement_code",
            "allowed",
            "diagnostic_code",
            "call_site",
            "safe_metadata_snapshot",
        ):
            if _stable(observed.get(field_name)) != _stable(replayed.get(field_name)):
                raise ValueError(
                    f"Replay divergence: X.9 enforcement decision mismatch at index {index} field={field_name}"
                )

    observed_order = [
        (
            str(item.get("call_site") or ""),
            str(item.get("enforcement_code") or ""),
            str(item.get("decision") or ""),
        )
        for item in enforcement_decisions
    ]
    replay_order = [
        (
            str(item.get("call_site") or ""),
            str(item.get("enforcement_code") or ""),
            str(item.get("decision") or ""),
        )
        for item in replayed_decisions
    ]
    if observed_order != replay_order:
        raise ValueError("Replay divergence: X.9 enforcement ordering mismatch")

    observed_diag_hash = _stable_hash([_stable(item) for item in enforcement_diagnostics])
    replay_diag_hash = _stable_hash([_stable(item) for item in replayed_diagnostics])
    if observed_diag_hash != replay_diag_hash:
        raise ValueError("Replay divergence: X.9 enforcement diagnostics mismatch")


def _canonicalize_x9_result(
    *,
    call_site: str,
    category: str,
    entry_name: str,
    metadata: Mapping[str, Any],
    result: X9EnforcementResult,
) -> X9EnforcementResult:
    if result.allowed:
        return X9EnforcementResult(
            allowed=True,
            reason=result.reason,
            diagnostics=[],
            enforcement_code=result.enforcement_code,
        )

    snapshot = x9_safe_metadata_snapshot(metadata)
    diagnostic_code, diagnostic_message = _diagnostic_identity(
        call_site=call_site,
        base_code=result.enforcement_code,
        reason=result.reason,
    )
    canonical_diag = {
        "code": diagnostic_code,
        "severity": "block",
        "message": diagnostic_message,
        "call_site": call_site,
        "enforcement_result": "rejected",
        "safe_metadata_snapshot": snapshot,
        "details": {
            "reason": result.reason,
            "base_enforcement_code": result.enforcement_code,
            "category": category,
            "entry_name": entry_name,
        },
    }
    return X9EnforcementResult(
        allowed=False,
        reason=result.reason,
        diagnostics=[canonical_diag],
        enforcement_code=diagnostic_code,
    )


def _diagnostic_identity(*, call_site: str, base_code: str, reason: str) -> tuple[str, str]:
    if call_site == "discovery":
        return (X9_DISCOVERY_DIAGNOSTIC_CODE, "Discovery rejected due to governed metadata violation")
    if call_site == "loader":
        return (X9_LOADER_DIAGNOSTIC_CODE, "Loader rejected due to governance posture or schema violation")
    if call_site == "envelope":
        return (X9_ENVELOPE_DIAGNOSTIC_CODE, "Envelope rejected due to governance enforcement")
    if call_site in {"persona", "provider"} and (
        base_code == "X9.E002" or "Persona not authorised" in reason
    ):
        return ("X9.E002", "Persona not authorised for provider")
    if base_code == "X9.E001":
        return ("X9.E001", "Missing or incompatible governance_schema_version")
    return (base_code, reason)


def _build_enforcement_decision(
    *,
    call_site: str,
    category: str,
    entry_name: str,
    metadata: Mapping[str, Any],
    extra_context: Mapping[str, Any],
    result: X9EnforcementResult,
    trace_envelope_ref: str | None = None,
    replay_oracle_ref: str | None = None,
) -> dict[str, Any]:
    trace_state = _X9_TRACE_STATE.get()
    diag = dict(result.diagnostics[0]) if result.diagnostics else {}
    trace_ref = (
        str(trace_envelope_ref).strip()
        if isinstance(trace_envelope_ref, str) and trace_envelope_ref.strip()
        else str((trace_state or {}).get("trace_envelope_ref") or "trace:unbound")
    )
    replay_ref = (
        str(replay_oracle_ref).strip()
        if isinstance(replay_oracle_ref, str) and replay_oracle_ref.strip()
        else str((trace_state or {}).get("replay_oracle_ref") or _X9_REPLAY_ORACLE_REF)
    )
    context = {
        "call_site": call_site,
        "category": category,
        "entry_name": entry_name,
        **dict(extra_context),
    }
    return {
        "enforcement_code": result.enforcement_code,
        "allowed": bool(result.allowed),
        "decision": "allowed" if result.allowed else "rejected",
        "reason": result.reason,
        "call_site": call_site,
        "safe_metadata_snapshot": x9_safe_metadata_snapshot(metadata),
        "diagnostic_code": str(diag.get("code") or "NONE"),
        "diagnostic_message": str(diag.get("message") or "none"),
        "category": category,
        "entry_name": entry_name,
        "trace_envelope_ref": trace_ref,
        "replay_oracle_ref": replay_ref,
        "replay_diagnostics": [dict(item) for item in result.diagnostics],
        "replay_context": deepcopy(context),
        "replay_metadata": _stable(metadata),
    }


def _append_trace_decision(decision: Mapping[str, Any], result: X9EnforcementResult) -> None:
    state = _X9_TRACE_STATE.get()
    if not isinstance(state, dict):
        return
    decisions = state.setdefault("enforcement_decisions", [])
    diagnostics = state.setdefault("enforcement_diagnostics", [])
    if isinstance(decisions, list):
        decisions.append(dict(decision))
    if isinstance(diagnostics, list) and result.diagnostics:
        for item in result.diagnostics:
            diagnostics.append(dict(item))


def _as_mapping(value: Any) -> dict[str, Any]:
    if isinstance(value, Mapping):
        return dict(value)
    return {}


def _stable(value: Any) -> Any:
    if isinstance(value, Mapping):
        return {str(key): _stable(item) for key, item in sorted(value.items(), key=lambda row: str(row[0]))}
    if isinstance(value, (list, tuple)):
        return [_stable(item) for item in value]
    return value


def _stable_hash(value: Any) -> str:
    encoded = json.dumps(_stable(value), sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def x9_safe_metadata_snapshot(metadata: Mapping[str, Any] | None) -> dict[str, Any]:
    metadata_map = dict(metadata) if isinstance(metadata, Mapping) else {}
    governance_contract = (
        dict(metadata_map.get("governance_contract"))
        if isinstance(metadata_map.get("governance_contract"), Mapping)
        else {}
    )
    extensions = (
        dict(governance_contract.get("extensions"))
        if isinstance(governance_contract.get("extensions"), Mapping)
        else {}
    )
    governance_schema_version = (
        str(governance_contract.get("governance_schema_version") or "").strip()
        or str(extensions.get("governance_schema_version") or "").strip()
        or str(metadata_map.get("governance_schema_version") or "").strip()
    )
    provider_allowlist = (
        governance_contract.get("provider_allowlist")
        or extensions.get("provider_allowlist")
        or metadata_map.get("provider_allowlist")
    )
    allowlist_count = 0
    if isinstance(provider_allowlist, (list, tuple, set, frozenset)):
        allowlist_count = len([item for item in provider_allowlist if str(item).strip()])
    elif isinstance(provider_allowlist, str) and provider_allowlist.strip():
        allowlist_count = 1
    return {
        "governance_schema_version": governance_schema_version,
        "has_governance_contract": bool(governance_contract),
        "provider_allowlist_count": allowlist_count,
        "metadata_domains": sorted(str(key) for key in metadata_map.keys()),
    }


def append_x9_session_log_decision(
    *,
    call_site: str,
    category: str,
    entry_name: str,
    allowed: bool,
    reason: str,
    enforcement_code: str,
    diagnostic_code: str,
    diagnostic_message: str,
    metadata_snapshot: Mapping[str, Any],
    trace_envelope_ref: str,
    replay_oracle_ref: str,
) -> None:
    timestamp = datetime.now(timezone.utc).isoformat()
    decision = "allowed" if allowed else "rejected"
    payload = {
        "category": category,
        "entry_name": entry_name,
        "metadata": dict(metadata_snapshot),
    }
    line = (
        f"- {timestamp} | enforcement_code={enforcement_code} | decision={decision} "
        f"| reason={reason} | diagnostic_code={diagnostic_code} "
        f"| message={diagnostic_message} | call_site={call_site} "
        f"| trace_envelope_ref={trace_envelope_ref} | replay_oracle_ref={replay_oracle_ref} | metadata_snapshot="
        f"{json.dumps(payload, sort_keys=True, separators=(',', ':'))}\n"
    )
    _X9_SESSION_LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
    with _X9_SESSION_LOG_PATH.open("a", encoding="utf-8") as handle:
        handle.write(line)


__all__ = [
    "X9_DISCOVERY_DIAGNOSTIC_CODE",
    "X9_ENVELOPE_DIAGNOSTIC_CODE",
    "X9_LOADER_DIAGNOSTIC_CODE",
    "begin_x9_trace_collection",
    "end_x9_trace_collection",
    "get_x9_trace_snapshot",
    "append_x9_session_log_decision",
    "replay_x9_enforcement_decision",
    "run_x9_gate_with_session_log",
    "validate_x9_replay_oracle",
    "x9_safe_metadata_snapshot",
]
