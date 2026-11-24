"""Performance evidence surface (AL4-WP-5, DEMO-AL:4).

Evidence-based performance presentation derived exclusively from recorded
runtime evidence (AL4-PERF-AC-1, R-5): execution contexts (real
``started_at``/``completed_at`` timestamps), the observability log (real
event timestamps), the trace-artefact corpus, and registry convergence
freshness. Every displayed figure is either an observed value or an
arithmetic derivation over observed values, labelled with its derivation;
every metric with no runtime producer is declared in the ``unavailable``
register rather than invented (AL4-PERF-AC-8; DA-P1 — no simulated,
mocked, caller-submitted, or fabricated latency/throughput values).
"""

from __future__ import annotations

import json
from datetime import datetime, timedelta
from pathlib import Path
from typing import Any

from ..runtime.core import SutartiRuntime


def _now() -> datetime:
    return datetime.utcnow()


def _now_iso() -> str:
    return _now().isoformat() + "Z"


def _parse_iso(value: Any) -> datetime | None:
    """Parse a recorded ISO timestamp; returns None for absent/unparsable."""
    if not isinstance(value, str) or not value:
        return None
    try:
        return datetime.fromisoformat(value.replace("Z", "+00:00")).replace(tzinfo=None)
    except (TypeError, ValueError):
        return None


def _derive_uptime(runtime: SutartiRuntime) -> Any:
    """Uptime seconds from the real startup timestamp; Unknown when unrecorded."""
    started = _parse_iso(runtime.startup_time)
    if started is None:
        return "unknown"
    return max(0, int((_now() - started).total_seconds()))


def _execution_durations(contexts: dict[str, dict[str, Any]]) -> dict[str, Any]:
    """Observed execution durations from real recorded timestamps.

    Durations exist only for execution contexts that recorded both
    ``started_at`` and ``completed_at``; running and failed contexts have
    no completed timestamp and contribute nothing (no inference). Each
    statistic states its derivation.
    """
    durations: list[float] = []
    for context in contexts.values():
        started = _parse_iso(context.get("started_at"))
        completed = _parse_iso(context.get("completed_at"))
        if started is None or completed is None:
            continue
        durations.append(max(0.0, (completed - started).total_seconds()))

    if not durations:
        return {
            "observed_count": 0,
            "min_seconds": "unknown",
            "max_seconds": "unknown",
            "mean_seconds": "unknown",
            "last_seconds": "unknown",
            "derivation": (
                "completed_at - started_at over execution contexts that "
                "recorded both timestamps; none observed yet"
            ),
        }
    return {
        "observed_count": len(durations),
        "min_seconds": round(min(durations), 6),
        "max_seconds": round(max(durations), 6),
        "mean_seconds": round(sum(durations) / len(durations), 6),
        "last_seconds": round(durations[-1], 6),
        "derivation": (
            "completed_at - started_at over execution contexts that "
            "recorded both timestamps"
        ),
    }


def _execution_summary(runtime: SutartiRuntime) -> dict[str, Any]:
    """Execution evidence from direct runtime state."""
    contexts = getattr(runtime, "active_executions", None)
    if not isinstance(contexts, dict):
        contexts = {}
    statuses: dict[str, int] = {}
    for context in contexts.values():
        status = context.get("status") or "unknown"
        statuses[status] = statuses.get(status, 0) + 1
    started = getattr(runtime, "execution_counter", None)
    return {
        "source": "runtime_state",
        "started_total": int(started) if isinstance(started, int) else "unknown",
        "by_status": dict(sorted(statuses.items())),
        "active": len([c for c in contexts.values() if c.get("status") == "running"]),
        "durations": _execution_durations(contexts),
    }


def _observability_timing(runtime: SutartiRuntime) -> dict[str, Any]:
    """Event timing evidence from the real observability log."""
    events = list(runtime.observability_log)
    timestamps = [e.timestamp for e in events]
    parsed = [t for t in (_parse_iso(ts) for ts in timestamps) if t is not None]

    uptime_seconds = _derive_uptime(runtime)
    rate: Any = "unknown"
    if isinstance(uptime_seconds, int) and uptime_seconds > 0 and events:
        rate = round(len(events) / (uptime_seconds / 60.0), 6)

    hour_ago = _now() - timedelta(hours=1)
    last_hour = sum(1 for t in parsed if t >= hour_ago)

    return {
        "source": "runtime_state",
        "events_total": len(events),
        "first_event_at": events[0].timestamp if events else None,
        "last_event_at": events[-1].timestamp if events else None,
        "events_last_hour": last_hour,
        "events_last_hour_derivation": (
            "count of recorded events whose timestamp falls within the "
            "trailing hour of the current wall clock"
        ),
        "event_rate_per_minute_over_uptime": rate,
        "event_rate_derivation": (
            "events_total / uptime_minutes; unknown when uptime is "
            "unrecorded or no events exist"
        ),
    }


def _trace_corpus(traces_dir: Path | None) -> dict[str, Any]:
    """Trace-artefact corpus evidence (read-only inventory of real files)."""
    if traces_dir is None or not traces_dir.is_dir():
        return {
            "available": False,
            "total_traces": "unknown",
            "newest_created_at": "unknown",
            "note": (
                "Trace corpus root is not present on this host; absence is "
                "reported rather than fabricated."
            ),
        }
    newest: datetime | None = None
    total = 0
    for path in traces_dir.glob("*.json"):
        total += 1
        try:
            created = _parse_iso(json.loads(path.read_text(encoding="utf-8")).get("created_at"))
        except (OSError, json.JSONDecodeError, AttributeError):
            continue
        if created is not None and (newest is None or created > newest):
            newest = created
    return {
        "available": True,
        "total_traces": total,
        "newest_created_at": newest.isoformat() + "Z" if newest else "unknown",
        "note": "Inventory of recorded trace artefacts; no metric is synthesised from them.",
    }


def _convergence_freshness(runtime: SutartiRuntime) -> Any:
    """Freshness of registry convergence evidence (real snapshot timestamp)."""
    getter = getattr(getattr(runtime, "distributed_registry", None), "get_convergence_status", None)
    if getter is None:
        return "unknown"
    try:
        status = getter()
    except Exception:
        return "unknown"
    if not isinstance(status, dict):
        return "unknown"
    # Freshness is the registry's own recorded sync evidence; absent/null
    # renders unknown rather than implying freshness.
    for key in ("last_sync", "snapshot_timestamp"):
        value = status.get(key)
        if value:
            return value
    return "unknown"


def _unavailable_register() -> list[dict[str, str]]:
    """Metrics with no runtime producer — declared, never invented (R-5)."""
    return [
        {
            "metric": "latency_percentiles",
            "reason": "no per-request latency producer exists at the operator origin",
        },
        {
            "metric": "per_route_throughput",
            "reason": "no per-route request-counting producer exists",
        },
        {
            "metric": "resource_utilisation",
            "reason": "no cpu/memory utilisation producer is wired to the origin",
        },
        {
            "metric": "benchmark_results",
            "reason": "no benchmark suite is wired; synthetic benchmarks are excluded by R-5",
        },
        {
            "metric": "saturation_and_error_rates",
            "reason": "no red-metric producer exists; failure counts would require inference",
        },
    ]


def build_performance_evidence(
    runtime: SutartiRuntime, traces_dir: Path | None = None
) -> dict[str, Any]:
    """Build the evidence-based performance summary from real runtime records."""
    return {
        "source": "runtime_evidence",
        "node_id": runtime.node_id,
        "uptime_seconds": _derive_uptime(runtime),
        "executions": _execution_summary(runtime),
        "observability_timing": _observability_timing(runtime),
        "trace_corpus": _trace_corpus(traces_dir),
        "registry_convergence_freshness": _convergence_freshness(runtime),
        "unavailable": _unavailable_register(),
        "timestamp": _now_iso(),
    }
