"""Telemetry aggregation surface (AL4-WP-1, DEMO-AL:4).

Truthful telemetry summary derived exclusively from the serving runtime's
own state (AL4-T1). Aggregates the real observability log and execution
state; every unobservable value is reported as ``unknown`` rather than
inferred, and the unmounted engine telemetry estate is reported as
not-wired rather than substituted with synthetic metrics (AL4-T2, AL4-T5;
DA-P1 — truthful absence is preferred to fabricated certainty).
"""

from __future__ import annotations

from datetime import datetime
from typing import Any

from ..runtime.core import SutartiRuntime


def _now_iso() -> str:
    return datetime.utcnow().isoformat() + "Z"


def _derive_uptime(runtime: SutartiRuntime) -> Any:
    """Uptime from the real startup timestamp; Unknown when unrecorded."""
    if not runtime.startup_time:
        return "unknown"
    try:
        started = datetime.fromisoformat(runtime.startup_time)
    except (TypeError, ValueError):
        return "unknown"
    return max(0, int((datetime.utcnow() - started).total_seconds()))


def _counts(events: list[Any], key: str) -> dict[str, int]:
    """Count real events by attribute; only observed values appear."""
    counts: dict[str, int] = {}
    for event in events:
        value = getattr(event, key, None)
        label = str(value) if value is not None else "unknown"
        counts[label] = counts.get(label, 0) + 1
    return dict(sorted(counts.items()))


def _execution_state(runtime: SutartiRuntime) -> dict[str, Any]:
    """Execution activity from direct runtime state — no message parsing."""
    started = getattr(runtime, "execution_counter", None)
    # AL5-WP2 (R-04): "active" means genuinely running executions. Completed
    # records are retained in ``active_executions`` as performance evidence,
    # so the retained-corpus length would overstate activity.
    active = getattr(runtime, "active_execution_count", None)
    return {
        "source": "runtime_state",
        "started_total": int(started) if isinstance(started, int) else "unknown",
        "active": active() if callable(active) else "unknown",
    }


def _engine_telemetry_status() -> dict[str, Any]:
    """Truthful absence of engine telemetry at the operator origin.

    The sutarti engine telemetry subsystem (``sutarti/engine/telemetry``)
    is real governed code, but no engine runtime is reachable from the
    operator origin, so no signal from it is observable here. Following
    the DEMO-AL:1 unknown-state convention, this is declared rather than
    papered over: the origin invents no substitute metrics.
    """
    return {
        "present_at_origin": False,
        "state": "unknown",
        "reason": (
            "The engine telemetry subsystem is not wired to the operator "
            "origin; no truthful runtime source exists for it here. No "
            "metrics are invented."
        ),
        "authority": "AD-DPI-WP1-CLOSE-AND-AL4-OPEN-01 §7 (Telemetry preconditions)",
    }


def build_telemetry_summary(runtime: SutartiRuntime) -> dict[str, Any]:
    """Build a truthful telemetry summary from real runtime state."""
    events = list(runtime.observability_log)
    health = runtime.get_health()

    summary: dict[str, Any] = {
        "source": "runtime_state",
        "node_id": runtime.node_id,
        "health_status": health.get("health_status", "unknown"),
        "uptime_seconds": _derive_uptime(runtime),
        "observability": {
            "source": "runtime_state",
            "total_events": len(events),
            "by_event_type": _counts(events, "event_type"),
            "by_level": _counts(events, "level"),
            "by_component": _counts(events, "component"),
            "last_event_at": events[-1].timestamp if events else "unknown",
            "live_feed_subscribers": len(runtime.observability_callbacks),
        },
        "executions": _execution_state(runtime),
        "engine_telemetry": _engine_telemetry_status(),
        "timestamp": _now_iso(),
    }
    return summary
