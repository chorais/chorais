"""Sutarti live bridge (AD2-WP3-OPS / ALPHA-DEMO:2).

Connects real Sutarti runtime state to the Chorais live-feed machinery
(`chorais.web.live`) so operator surfaces observe actual execution rather
than fixtures (AP-1). Reuse, not replacement (AP-4): the bridge supplies
real event *sources*; all transport (WS handshake, subscriptions,
throttling, heartbeat, polling fallback) is the existing certified
machinery.

Event sources (all real):

- ``runtime_summary``: derived from ``runtime.get_health()`` (status,
  uptime from the real startup timestamp, version, mode).
- ``artifacts``: real listing of persisted trace artefacts
  (``persist_run_trace_artefact`` output directory, default
  ``outputs/traces/``). Shape matches the dashboard contract
  (``data.artifacts`` list).
- ``executions``:
  - started / failed: translated from real runtime observability events
    (``SutartiRuntime._log_event`` -> ``observability_callbacks``).
  - completed / result-failed: published at the execution route from the
    real result dict (exec identity, trace hash, governance outcomes,
    output). ``trace_hash`` / ``governance_outcomes`` / ``output`` are
    carried only when the execution actually produced them — never
    fabricated when absent (AP-1; plain provider path carries
    ``governance_outcomes == {}`` per ratified D-M5.3-4).

The 10 Hz feed throttle coalesces rapid bursts: for instant mock
executions a started+completed pair may coalesce to the completed event.
Real provider latency makes both visible during demonstration.
"""

from __future__ import annotations

import asyncio
import json
import re
from datetime import datetime
from pathlib import Path
from typing import Any, Optional

from chorais.web.live.events import (
    ArtifactsListEvent,
    ExecutionEvent,
    RuntimeSummaryEvent,
)
from chorais.web.live.manager import get_live_feed_manager
from chorais.web.live.websocket import get_websocket_live_manager

from ..runtime.core import RuntimeObservabilityEvent, SutartiRuntime

_EXEC_ID_PATTERN = re.compile(r"exec-\d+")


def now_iso() -> str:
    """Current UTC timestamp in ISO 8601."""
    return datetime.utcnow().isoformat() + "Z"


class SutartiLiveBridge:
    """Publishes real Sutarti runtime state onto the shared live feed."""

    def __init__(
        self,
        runtime: SutartiRuntime,
        artifacts_dir: str | Path | None = None,
    ) -> None:
        """
        Args:
            runtime: the serving SutartiRuntime (real state source)
            artifacts_dir: trace artefact directory (default
                ``outputs/traces/``, the ``persist_run_trace_artefact``
                default; cwd-rooted posture — servers run from the repo
                root)
        """
        self.runtime = runtime
        self.artifacts_dir = (
            Path(artifacts_dir) if artifacts_dir else Path("outputs/traces")
        )
        self.feed = get_live_feed_manager()
        self._loop: Optional[asyncio.AbstractEventLoop] = None
        # Real observability callback — the runtime invokes this for every
        # _log_event; started/failed execution events originate here.
        runtime.observability_callbacks.append(self._on_observability_event)

    def attach_loop(self, loop: asyncio.AbstractEventLoop) -> None:
        """Capture the serving event loop.

        The observability callback is synchronous and may run inside an
        executor thread (the execute route offloads the blocking runtime
        call); broadcasts are scheduled back onto the serving loop.
        """
        self._loop = loop

    # ---------- real state builders ----------

    def build_runtime_summary(self) -> RuntimeSummaryEvent:
        """Build a runtime summary from real runtime state."""
        health = self.runtime.get_health()
        uptime = 0
        if self.runtime.startup_time:
            try:
                started = datetime.fromisoformat(self.runtime.startup_time)
                uptime = max(0, int((datetime.utcnow() - started).total_seconds()))
            except ValueError:
                uptime = 0
        return RuntimeSummaryEvent(
            status=health.get("health_status", "unknown"),
            uptime=uptime,
            version=self.runtime.version,
            mode=self.runtime.runtime_mode.value,
            timestamp=now_iso(),
        )

    def list_artifacts(self) -> list[dict[str, Any]]:
        """List real persisted trace artefacts."""
        artifacts: list[dict[str, Any]] = []
        if self.artifacts_dir.is_dir():
            for path in sorted(self.artifacts_dir.glob("*.json")):
                stat = path.stat()
                artifacts.append(
                    {
                        "id": path.stem,
                        "name": path.name,
                        "created_at": datetime.utcfromtimestamp(
                            stat.st_mtime
                        ).isoformat()
                        + "Z",
                        "size": stat.st_size,
                    }
                )
        return artifacts

    def get_artifact(self, name: str) -> Optional[dict[str, Any]]:
        """Load a single persisted trace artefact's content.

        Returns ``None`` when the name is unsafe (path traversal, no
        ``.json`` suffix) or the file does not exist — never fabricated
        content (AP-1).
        """
        if not name or Path(name).name != name or not name.endswith(".json"):
            return None
        path = (self.artifacts_dir / name).resolve()
        try:
            path.relative_to(self.artifacts_dir.resolve())
        except ValueError:
            return None
        if not path.is_file():
            return None
        try:
            content = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return None
        stat = path.stat()
        return {
            "id": path.stem,
            "name": path.name,
            "created_at": datetime.utcfromtimestamp(stat.st_mtime).isoformat()
            + "Z",
            "size": stat.st_size,
            "content": content,
        }

    async def publish_runtime_summary(self) -> None:
        await self.feed.broadcast_event(
            "runtime_summary", self.build_runtime_summary()
        )

    async def publish_artifacts(self) -> None:
        await self.feed.broadcast_event(
            "artifacts",
            ArtifactsListEvent(
                artifacts=self.list_artifacts(), timestamp=now_iso()
            ),
        )

    async def publish_initial_state(self) -> None:
        """Publish the real initial snapshot (summary + artifacts).

        Called at app startup so polling consumers receive truthful state
        immediately instead of an empty channel.
        """
        await self.publish_runtime_summary()
        await self.publish_artifacts()

    # ---------- execution events ----------

    def execution_event_from_result(self, result: dict[str, Any]) -> ExecutionEvent:
        """Build the completion/failure event from the real result dict."""
        provider = result.get("provider")
        if isinstance(provider, dict):
            provider = provider.get("provider")
        return ExecutionEvent(
            exec_id=str(result.get("exec_id", "")),
            phase="completed" if result.get("status") == "completed" else "failed",
            node_id=self.runtime.node_id,
            actor_reference=result.get("actor_reference"),
            actor_type=result.get("actor_type"),
            provider=provider if isinstance(provider, str) else None,
            model=result.get("model"),
            status=result.get("status"),
            trace_hash=result.get("trace_hash"),
            governance_outcomes=result.get("governance_outcomes") or None,
            output=result.get("output"),
            error=result.get("error"),
            timestamp=now_iso(),
        )

    def execution_event_from_observability(
        self, event: RuntimeObservabilityEvent
    ) -> Optional[ExecutionEvent]:
        """Translate a real runtime observability event.

        ``runtime.execute`` logs ``Execution {exec_id} started`` (info) on
        entry and ``Execution {exec_id} failed: ...`` (error) on exception;
        exec identity is extracted from those real messages.
        """
        if event.event_type != "execution":
            return None
        match = _EXEC_ID_PATTERN.search(event.message)
        exec_id = match.group(0) if match else ""
        if event.level == "error":
            return ExecutionEvent(
                exec_id=exec_id,
                phase="failed",
                node_id=self.runtime.node_id,
                error=event.message,
                timestamp=now_iso(),
            )
        if event.level == "info":
            params = (event.context or {}).get("params") or {}
            return ExecutionEvent(
                exec_id=exec_id,
                phase="started",
                node_id=self.runtime.node_id,
                actor_reference=params.get("actor_reference"),
                actor_type=params.get("actor_type"),
                provider=params.get("provider"),
                model=params.get("model"),
                timestamp=now_iso(),
            )
        return None

    async def publish_execution_result(self, result: dict[str, Any]) -> None:
        """Publish the real execution outcome and refresh the real
        artifacts snapshot (a new trace artefact may have been persisted)."""
        await self.feed.broadcast_event(
            "executions", self.execution_event_from_result(result)
        )
        await self.publish_artifacts()

    def _on_observability_event(self, event: RuntimeObservabilityEvent) -> None:
        translated = self.execution_event_from_observability(event)
        if translated is None:
            return
        self._schedule_publish("executions", translated)

    def _schedule_publish(self, channel: str, event: Any) -> None:
        loop = self._loop
        if loop is None or not loop.is_running():
            return
        try:
            asyncio.run_coroutine_threadsafe(
                self.feed.broadcast_event(channel, event), loop
            )
        except RuntimeError:
            # Serving loop unavailable — events are still recorded in the
            # runtime observability log; nothing is fabricated.
            pass


__all__ = ["SutartiLiveBridge", "now_iso", "get_websocket_live_manager"]
