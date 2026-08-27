"""
Chaos Events WebSocket Handler — CEIT-2.8.9
WebSocket endpoint for streaming real-time chaos events to clients.
"""

from fastapi import WebSocket, APIRouter, status
import json
import uuid

from chorais.runtime.chaos.telemetry import get_chaos_telemetry_broadcaster


router = APIRouter(prefix="/api/chaos", tags=["chaos_telemetry"])


@router.websocket("/events")
async def websocket_chaos_events(websocket: WebSocket):
    """WebSocket endpoint for streaming chaos events."""
    client_id = str(uuid.uuid4())
    
    try:
        await websocket.accept()
        broadcaster = get_chaos_telemetry_broadcaster()
        
        # Register client and get event queue
        event_queue = await broadcaster.register_client(client_id)
        
        # Send initial connection message
        await websocket.send_json({
            "type": "connected",
            "client_id": client_id,
            "message": "Connected to chaos telemetry stream",
        })
        
        # Stream events to client
        while True:
            # Get next event from queue
            event_message = await event_queue.get()
            
            # Send to client
            await websocket.send_json(event_message)
    
    except Exception as e:
        print(f"WebSocket error for client {client_id}: {e}")
    
    finally:
        # Cleanup on disconnect
        broadcaster = get_chaos_telemetry_broadcaster()
        await broadcaster.unregister_client(client_id)
        await websocket.close(code=status.WS_1000_NORMAL_CLOSURE)
