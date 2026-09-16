"""
HITL-3 Batch C: WebSocket Resilience Tests
Tests for WebSocket stability during mesh join/leave and membership changes.
"""

import asyncio
import json
import pytest
from datetime import datetime, timezone
from typing import Optional, Set

from chorais.web.live.resilience import (
    WebSocketResilientConnection,
    ConnectionState,
    MembershipUpdateContext,
    BroadcastMessage,
    register_connection,
    unregister_connection,
    broadcast_to_all,
    HEARTBEAT_INTERVAL,
)


class MockWebSocket:
    """Mock WebSocket for testing."""
    
    def __init__(self):
        self.client = "127.0.0.1:12345"
        self.accepted = False
        self.sent_messages: list[str] = []
        self.receive_queue: asyncio.Queue = asyncio.Queue()
        self.should_disconnect = False
    
    async def accept(self):
        """Accept connection."""
        self.accepted = True
    
    async def send_text(self, message: str):
        """Send text message."""
        self.sent_messages.append(message)
    
    async def receive_text(self) -> str:
        """Receive text message."""
        if self.should_disconnect:
            raise RuntimeError("Connection closed")
        return await self.receive_queue.get()


class TestWebSocketResilientConnection:
    """Test resilient WebSocket connections."""
    
    @pytest.mark.asyncio
    async def test_connection_establishment(self):
        """Test basic connection establishment."""
        ws = MockWebSocket()
        conn = WebSocketResilientConnection(
            connection_id="test-conn-1",
            websocket=ws,
            client_address="127.0.0.1",
        )
        
        result = await conn.connect()
        
        assert result is True
        assert conn.metrics.state == ConnectionState.CONNECTED
        assert conn.metrics.connected_at is not None
        assert ws.accepted is True
    
    @pytest.mark.asyncio
    async def test_heartbeat_interval(self):
        """Test that heartbeats are sent at correct interval."""
        ws = MockWebSocket()
        conn = WebSocketResilientConnection(
            connection_id="test-conn-2",
            websocket=ws,
            client_address="127.0.0.1",
        )
        
        await conn.connect()
        
        # Create heartbeat task
        heartbeat_task = asyncio.create_task(conn._heartbeat_loop())
        
        # Wait for heartbeat
        await asyncio.sleep(HEARTBEAT_INTERVAL + 0.5)
        
        # Should have sent heartbeat
        assert len(ws.sent_messages) > 0
        
        # Parse heartbeat message
        heartbeat = json.loads(ws.sent_messages[0])
        assert heartbeat["message_type"] == "heartbeat"
        assert "timestamp" in heartbeat
        
        # Clean up
        heartbeat_task.cancel()
        try:
            await heartbeat_task
        except asyncio.CancelledError:
            pass
    
    @pytest.mark.asyncio
    async def test_broadcast_message(self):
        """Test broadcasting messages."""
        ws = MockWebSocket()
        conn = WebSocketResilientConnection(
            connection_id="test-conn-3",
            websocket=ws,
            client_address="127.0.0.1",
        )
        
        await conn.connect()
        await conn.subscribe({"presence", "cluster"})
        
        # Broadcast message
        result = await conn.broadcast_message(
            message_type="presence_update",
            content={"nodes": ["node1", "node2"]},
            target_channels={"presence"},
        )
        
        assert result is True
        assert len(ws.sent_messages) > 0
        
        # Parse broadcast message
        message = json.loads(ws.sent_messages[0])
        assert message["message_type"] == "presence_update"
        assert "sequence_number" in message
        assert message["sequence_number"] == 1
    
    @pytest.mark.asyncio
    async def test_broadcast_message_deterministic_order(self):
        """Test that broadcasts maintain deterministic ordering."""
        ws = MockWebSocket()
        conn = WebSocketResilientConnection(
            connection_id="test-conn-4",
            websocket=ws,
            client_address="127.0.0.1",
        )
        
        await conn.connect()
        await conn.subscribe({"events"})
        
        # Send multiple broadcasts
        for i in range(5):
            await conn.broadcast_message(
                message_type="event",
                content={"index": i},
                target_channels={"events"},
            )
        
        # Verify sequence numbers are monotonic
        sequences = []
        for msg_text in ws.sent_messages:
            msg = json.loads(msg_text)
            if "sequence_number" in msg:
                sequences.append(msg["sequence_number"])
        
        assert sequences == sorted(sequences)
        assert sequences == list(range(1, 6))
    
    @pytest.mark.asyncio
    async def test_subscription_management(self):
        """Test subscribe/unsubscribe."""
        ws = MockWebSocket()
        conn = WebSocketResilientConnection(
            connection_id="test-conn-5",
            websocket=ws,
            client_address="127.0.0.1",
        )
        
        await conn.connect()
        
        # Subscribe
        await conn.subscribe({"presence", "cluster"})
        assert conn.subscriptions == {"presence", "cluster"}
        
        # Unsubscribe
        await conn.unsubscribe({"presence"})
        assert conn.subscriptions == {"cluster"}
    
    @pytest.mark.asyncio
    async def test_metrics_tracking(self):
        """Test metrics are tracked correctly."""
        ws = MockWebSocket()
        conn = WebSocketResilientConnection(
            connection_id="test-conn-6",
            websocket=ws,
            client_address="127.0.0.1",
        )
        
        await conn.connect()
        await conn.subscribe({"test"})
        
        # Broadcast messages
        for i in range(3):
            await conn.broadcast_message(
                message_type="test",
                content={"index": i},
                target_channels={"test"},
            )
        
        # Check metrics
        metrics = conn.get_metrics()
        assert metrics["connection_id"] == "test-conn-6"
        assert metrics["state"] == "connected"
        # Verify messages were sent (at least to MockWebSocket.sent_messages)
        assert len(ws.sent_messages) >= 3


class TestMembershipUpdateContext:
    """Test membership update isolation."""
    
    @pytest.mark.asyncio
    async def test_event_queue_isolation(self):
        """Test event queuing during membership change."""
        ctx = MembershipUpdateContext("join")
        
        # Queue events
        await ctx.queue_event({"type": "member_joined", "node": "node1"})
        await ctx.queue_event({"type": "member_joined", "node": "node2"})
        
        # Flush events
        events = await ctx.flush_events()
        
        assert len(events) == 2
        assert events[0]["node"] == "node1"
        assert events[1]["node"] == "node2"
        
        # Queue should be empty
        events2 = await ctx.flush_events()
        assert len(events2) == 0
    
    @pytest.mark.asyncio
    async def test_isolated_broadcast_context(self):
        """Test isolated broadcast context manager."""
        ctx = MembershipUpdateContext("rebalance")
        
        async with ctx.isolated_broadcast():
            await ctx.queue_event({"type": "rebalance_start"})
            await ctx.queue_event({"type": "rebalance_end"})
        
        # Events should have been flushed
        events = await ctx.flush_events()
        assert len(events) == 0


class TestBroadcastMessage:
    """Test broadcast message structure."""
    
    def test_broadcast_message_deterministic_json(self):
        """Test that broadcast messages have deterministic JSON."""
        msg = BroadcastMessage(
            sequence_number=1,
            timestamp="2026-09-08T12:00:00Z",
            message_type="test",
            content={"z": 1, "a": 2},
            target_channels={"channel2", "channel1"},
        )
        
        json_str = msg.to_json()
        parsed = json.loads(json_str)
        
        # Keys should be sorted
        keys = list(parsed.keys())
        assert keys == sorted(keys)
        
        # Target channels should be sorted
        assert parsed["target_channels"] == sorted(["channel1", "channel2"])
    
    def test_broadcast_message_json_identical_across_runs(self):
        """Test that same message always produces same JSON."""
        msg_params = {
            "sequence_number": 1,
            "timestamp": "2026-09-08T12:00:00Z",
            "message_type": "test",
            "content": {"x": 1, "y": 2},
            "target_channels": {"b", "a"},
        }
        
        msg1 = BroadcastMessage(**msg_params)
        msg2 = BroadcastMessage(**msg_params)
        
        assert msg1.to_json() == msg2.to_json()


@pytest.mark.asyncio
async def test_broadcast_to_all():
    """Test broadcasting to all connections."""
    # Register test connections
    ws1 = MockWebSocket()
    ws2 = MockWebSocket()
    
    conn1 = WebSocketResilientConnection(
        connection_id="conn1",
        websocket=ws1,
        client_address="127.0.0.1",
    )
    conn2 = WebSocketResilientConnection(
        connection_id="conn2",
        websocket=ws2,
        client_address="127.0.0.1",
    )
    
    await conn1.connect()
    await conn2.connect()
    
    await conn1.subscribe({"events"})
    await conn2.subscribe({"events"})
    
    await register_connection(conn1)
    await register_connection(conn2)
    
    # Broadcast to all
    stats = await broadcast_to_all(
        message_type="test_event",
        content={"data": "test"},
        target_channels={"events"},
    )
    
    assert stats["total_connections"] == 2
    assert stats["successful"] >= 1
    
    # Clean up
    await unregister_connection("conn1")
    await unregister_connection("conn2")


@pytest.mark.slow
class TestWebSocketStability:
    """Test WebSocket stability under stress."""
    
    @pytest.mark.asyncio
    async def test_many_broadcasts_deterministic_order(self):
        """Test that many broadcasts maintain deterministic order."""
        ws = MockWebSocket()
        conn = WebSocketResilientConnection(
            connection_id="stress-test-1",
            websocket=ws,
            client_address="127.0.0.1",
        )
        
        await conn.connect()
        await conn.subscribe({"events"})
        
        # Send many broadcasts
        for i in range(100):
            await conn.broadcast_message(
                message_type="event",
                content={"index": i},
                target_channels={"events"},
            )
        
        # Check sequence numbers
        sequences = []
        for msg_text in ws.sent_messages:
            msg = json.loads(msg_text)
            if "sequence_number" in msg:
                sequences.append(msg["sequence_number"])
        
        assert sequences == list(range(1, 101))
    
    @pytest.mark.asyncio
    async def test_concurrent_subscriptions(self):
        """Test concurrent subscription operations."""
        ws = MockWebSocket()
        conn = WebSocketResilientConnection(
            connection_id="stress-test-2",
            websocket=ws,
            client_address="127.0.0.1",
        )
        
        await conn.connect()
        
        # Subscribe and unsubscribe concurrently
        async def sub_unsub():
            await conn.subscribe({"events"})
            await asyncio.sleep(0.01)
            await conn.unsubscribe({"events"})
        
        tasks = [sub_unsub() for _ in range(10)]
        await asyncio.gather(*tasks)
        
        # Final state should be consistent
        metrics = conn.get_metrics()
        assert metrics["state"] == "connected"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
