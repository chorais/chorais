"""Live data routes for the Chorais web app (AD2-WP3.1 / ALPHA-DEMO:2).

Mounts the previously-unmounted ``chorais.web.live`` machinery (W6 wiring
gap): the WebSocket endpoint (``/ws/live``) and the polling fallback
(``GET /api/live/{channel}``).

The web-app process performs no executions, so nothing publishes to the
feed here: the channels are truthful-but-idle (AP-1). Polling returns 204
until a real event exists — no fabricated payloads. Operator
demonstration surfaces are served from the sutarti origin, which publishes
real execution state.
"""

from __future__ import annotations

import uuid

from fastapi import APIRouter, Response, WebSocket

from .manager import get_live_feed_manager
from .polling import get_polling_handler
from .websocket import get_websocket_live_manager

router = APIRouter()


@router.websocket("/ws/live")
async def live_websocket(websocket: WebSocket) -> None:
    """Live data WebSocket.

    The session is extracted from connection state when the auth
    middleware provides one; without a session the RBAC subscription
    check is skipped (demonstration posture — see sutarti/web/live.py).
    """
    try:
        session = websocket.state.session
    except AttributeError:
        session = None
    client_id = websocket.query_params.get("client_id") or (
        f"web-{uuid.uuid4().hex[:12]}"
    )
    await get_websocket_live_manager().handle_connection(
        websocket, client_id, session=session
    )


@router.get("/api/live/{channel}")
async def live_poll(channel: str) -> Response:
    """Polling fallback: last real event on the channel.

    204 when no real event exists yet — never a fabricated payload (AP-1).
    """
    payload = await get_polling_handler().get_latest_event(channel)
    if payload is None:
        return Response(status_code=204)
    return Response(content=payload, media_type="application/json")


__all__ = ["router", "get_live_feed_manager"]
