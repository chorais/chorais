# AL3-WP2-ARCHIVE-REGISTER.md

**Programme:** DEMO-ALIGNMENT · **Tranche:** DEMO-AL:3 Runtime Alignment
**Work Package:** AL3-WP-2 — Track D (Archive & Preservation Actions)
**Controls:** AL3-P6 (DELETE = PROHIBITED), AL3-P7 (mandatory archive routing), AL3-P13 (restoration guarantee — every record below carries location, ownership history, authority chain, disposition rationale, restoration instructions, capability impact)
**Companion surface:** `archive/DEMO-ALIGNMENT/README.md` § "AL:3 additions"

---

## Part 1 — Estate records

### AR-1 `sutarti/web/websocket_handlers.py`

| Field | Record |
|---|---|
| Original Location | `sutarti/web/websocket_handlers.py` |
| Archive Location | `archive/DEMO-ALIGNMENT/sutarti/web/websocket_handlers.py` |
| Ownership History | HITL-2 (authoring) → DEMO-AL:1 WS-1 (auth-gated mounting) → AD-AL3-WP1-REVIEW-01 Q1 (classify-or-archive ruling) → AL3-WP-2 Track A (archive execution) |
| Authority Chain | AL3-WP2-COMMISSION-01 Track A (A-2) · AD-AL3-WP1-REVIEW-01 Q1 · AD-DEMO-AL3-OPEN-01 · FM-M7 delegated execution |
| Disposition Rationale | The four HITL-2 channels (`/ws/presence`, `/ws/observability`, `/ws/registry`, `/ws/cluster`) had no runtime producer and no strategic consumer. Classify-and-gate would have preserved an unwired surface implying capability the runtime does not produce (DA-P1). `/ws/live` is the retained WS surface: classified `(WS, /ws/live) → READ` with real producers. |
| Restoration Instructions | Copy the file back to `sutarti/web/websocket_handlers.py`; re-add the handler import block and the "WebSocket Endpoints (HITL-2)" registration block to `sutarti/web/api.py` (verbatim text in Part 2.2 below); restore the `TestWebSocketEndpoints` class in `tests/test_hitl_2_presence_websockets.py` (Part 2.1); restore the WS parametrizations in `tests/unit/test_sutarti_operator_security_x146.py`. Reinstatement additionally requires an authority determination and WS-3 preconditions (published `ROUTE_PERMISSIONS` classification per channel, RBAC gate, and — per P7-WP-7 §4 heritage — real runtime producers before presentation). |
| Capability Impact Assessment | Net UNCHANGED. No producer existed; no consumer existed. Operator-visible behaviour unchanged (17/17 HITL-2 tests pass; 378 sutarti unit tests pass). |

Move verified verbatim (no content edits). Git history retains the original path.

### AR-2..AR-8 — Dormant presence client modules (7 files)

| Field | Record (common to all seven) |
|---|---|
| Archive Location | `archive/DEMO-ALIGNMENT/presence/src/lib/…` (mirrored paths below) |
| Ownership History | CAND-0146 D2 wire-compatibility estate (presence SPA clients) → dormant after the WS-1/WS-3 consolidation → AL3-WP-2 Track D archive |
| Authority Chain | AL3-WP2-COMMISSION-01 Track D (R-20 housekeeping) · AD-AL3-WP1-REVIEW-01 (dormant-surface findings) · FM-M7 delegated execution |
| Disposition Rationale | Zero importers in the live tree (verified by repository grep before each move). The four `*_ws.ts` modules targeted the archived `/ws/*` channels; `certification.ts`'s sole importer was its own spec file (archived atomically with it); `presence.ts` and `envelope.ts` had no remaining consumers. Dormant client code with no consumer path implies connectivity that does not exist. |
| Restoration Instructions | Copy each file back to its mirrored path under `presence/src/lib/…`; restore imports where a consumer is re-established. Reinstatement of the `*_ws.ts` clients additionally requires the corresponding WS channel estate (AR-1) and an authority determination. |
| Capability Impact Assessment | Net UNCHANGED — the presence SPA build succeeds with the modules archived (`verify-presence-build-output.txt`, exit 0); no live route consumed them. |

| # | Original Location (mirrored under `archive/DEMO-ALIGNMENT/`) |
|---|---|
| AR-2 | `presence/src/lib/api/presence.ts` |
| AR-3 | `presence/src/lib/live/presence_ws.ts` |
| AR-4 | `presence/src/lib/live/cluster_ws.ts` |
| AR-5 | `presence/src/lib/live/observability_ws.ts` |
| AR-6 | `presence/src/lib/live/registry_ws.ts` |
| AR-7 | `presence/src/lib/security/certification.ts` |
| AR-8 | `presence/src/lib/security/envelope.ts` |
| AR-9 | `presence/tests/certification.spec.ts` (atomic with AR-7) |

### Assessed and retained (explicit non-archive decisions)

| Estate | Finding |
|---|---|
| `presence/src/lib/live/mesh_ws.ts` | WIRED — consumed by `presence/src/routes/mesh/live/+page.svelte`; retained in the live tree |
| `sutarti/web/ws_error_formatter.py` | RETAINED — imported by two retained test files (`tests/test_hitl_3_batch_e_e2e_user_surfaces.py`, `tests/test_hitl_3_batch_e_websocket_errors.py`); not handler-coupled |
| `sutarti/mesh/clustering.py::MeshPropagation` | UNWIRED residual (vacuous-true convergence) — deliberately not edited; recorded in `AL3-WP2-TRUTHFULNESS-CORRECTIONS.md` as a residual available for successor archive routing |

---

## Part 2 — Verbatim preservation (restoration-critical text)

### 2.1 Removed test class — `tests/test_hitl_2_presence_websockets.py`

Withdrawn with the archived estate; preserved verbatim:

```python
class TestWebSocketEndpoints:
    """Tests for WebSocket endpoints."""

    def test_presence_websocket_handler_initialization(self):
        """WebSocket handlers must initialize correctly."""
        from sutarti.web.websocket_handlers import (
            PresenceWebSocketHandler,
            ObservabilityWebSocketHandler,
            RegistryWebSocketHandler,
            ClusterWebSocketHandler,
        )

        handlers = [
            PresenceWebSocketHandler(),
            ObservabilityWebSocketHandler(),
            RegistryWebSocketHandler(),
            ClusterWebSocketHandler(),
        ]

        for handler in handlers:
            assert handler is not None
            assert hasattr(handler, 'connections')
            assert hasattr(handler, 'heartbeat_interval')

    def test_websocket_message_subscription(self):
        """WebSocket handlers must support subscription messages."""
        from sutarti.web.websocket_handlers import PresenceWebSocketHandler

        handler = PresenceWebSocketHandler()

        # Real message surface: connections register via accept_connection and
        # events broadcast to subscribed channels via broadcast_presence_event;
        # inbound message handling lives in the resilience layer, so the old
        # private _handle_message/_send_heartbeat hooks no longer exist.
        assert hasattr(handler, 'accept_connection')
        assert hasattr(handler, 'broadcast_presence_event')
        assert hasattr(handler, 'connections')
        assert handler.heartbeat_interval > 0
```

### 2.2 Removed registration block — `sutarti/web/api.py`

Withdrawn at the Q1 archive; preserved verbatim for restoration:

```python
    # ========== WebSocket Endpoints (HITL-2) ==========

    # Initialize WebSocket handlers
    presence_ws = PresenceWebSocketHandler()
    observability_ws = ObservabilityWebSocketHandler()
    registry_ws = RegistryWebSocketHandler()
    cluster_ws = ClusterWebSocketHandler()

    # WS-1: every /ws/* handshake requires an authenticated operator session
    # (BaseHTTPMiddleware does not cover websocket scopes; the gate is explicit
    # and precedes accept()). Unauthenticated handshakes are rejected 1008.

    @app.websocket("/ws/presence")
    async def websocket_presence(websocket: WebSocket) -> None:
        """WebSocket endpoint for presence live updates."""
        if authenticate_websocket(websocket, store, policy) is None:
            await websocket.close(code=1008)
            return
        await websocket.accept()
        connection_id = str(uuid.uuid4())
        try:
            await presence_ws.accept_connection(websocket, connection_id)
        except WebSocketDisconnect:
            pass

    @app.websocket("/ws/observability")
    async def websocket_observability(websocket: WebSocket) -> None:
        """WebSocket endpoint for observability live updates."""
        if authenticate_websocket(websocket, store, policy) is None:
            await websocket.close(code=1008)
            return
        await websocket.accept()
        connection_id = str(uuid.uuid4())
        try:
            await observability_ws.accept_connection(websocket, connection_id)
        except WebSocketDisconnect:
            pass

    @app.websocket("/ws/registry")
    async def websocket_registry(websocket: WebSocket) -> None:
        """WebSocket endpoint for distributed registry updates."""
        if authenticate_websocket(websocket, store, policy) is None:
            await websocket.close(code=1008)
            return
        await websocket.accept()
        connection_id = str(uuid.uuid4())
        try:
            await registry_ws.accept_connection(websocket, connection_id)
        except WebSocketDisconnect:
            pass

    @app.websocket("/ws/cluster")
    async def websocket_cluster(websocket: WebSocket) -> None:
        """WebSocket endpoint for mesh cluster updates."""
        if authenticate_websocket(websocket, store, policy) is None:
            await websocket.close(code=1008)
            return
        await websocket.accept()
        connection_id = str(uuid.uuid4())
        try:
            await cluster_ws.accept_connection(websocket, connection_id)
        except WebSocketDisconnect:
            pass
```

(The companion import block removed from the same file:
`from .websocket_handlers import (PresenceWebSocketHandler, ObservabilityWebSocketHandler, RegistryWebSocketHandler, ClusterWebSocketHandler)`.)

---

## Part 3 — Prohibition compliance

```text
DELETE = PROHIBITED   → honoured: 9 estates moved verbatim; 0 files destroyed
Historical estate     → preserved: git history + archive copies + this register
Discovery             → all estates discoverable via archive/DEMO-ALIGNMENT/README.md
Restoration           → instructions recorded per estate (Part 1, Part 2)
```
