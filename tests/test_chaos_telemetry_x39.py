"""
Chaos Telemetry Tests — CEIT-2.8.9
Tests for WebSocket broadcaster and real-time chaos event streaming.
"""

import pytest
import asyncio
import json
from asyncio import Queue

from chorais.runtime.chaos.telemetry import (
    ChaosTelemetryBroadcaster,
    ChaosEventMetadata,
    ChaosEventSeverity,
    get_chaos_telemetry_broadcaster,
)


@pytest.mark.slow
class TestChaosTelemetryBroadcaster:
    """Test chaos telemetry WebSocket broadcaster."""
    
    def setup_method(self):
        """Setup test environment."""
        self.broadcaster = ChaosTelemetryBroadcaster()
    
    def test_client_registration(self):
        """Test client registration."""
        client_id = "test_client_1"
        
        async def register():
            queue = await self.broadcaster.register_client(client_id)
            return queue
        
        queue = asyncio.run(register())
        
        assert client_id in self.broadcaster.connected_clients
        assert isinstance(queue, Queue)
        assert client_id in self.broadcaster.client_queues
    
    def test_client_unregistration(self):
        """Test client unregistration."""
        client_id = "test_client_1"
        
        async def unregister():
            await self.broadcaster.register_client(client_id)
            assert client_id in self.broadcaster.connected_clients
            await self.broadcaster.unregister_client(client_id)
        
        asyncio.run(unregister())
        
        assert client_id not in self.broadcaster.connected_clients
        assert client_id not in self.broadcaster.client_queues
    
    def test_broadcast_chaos_event(self):
        """Test broadcasting chaos event to clients."""
        client_id_1 = "client_1"
        client_id_2 = "client_2"
        
        async def broadcast():
            await self.broadcaster.register_client(client_id_1)
            await self.broadcaster.register_client(client_id_2)
            
            event = ChaosEventMetadata(
                event_id="evt_1",
                event_type="partition_active",
                scenario_type="mesh_partition",
                severity=ChaosEventSeverity.CRITICAL,
                timestamp="2026-07-16T15:30:00.000000Z",
                description="Test partition activated",
            )
            
            await self.broadcaster.broadcast_chaos_event(event)
            
            # Fetch from client 1 queue
            queue1 = self.broadcaster.client_queues[client_id_1]
            recv1 = await asyncio.wait_for(queue1.get(), timeout=1.0)
            
            # Fetch from client 2 queue
            queue2 = self.broadcaster.client_queues[client_id_2]
            recv2 = await asyncio.wait_for(queue2.get(), timeout=1.0)
            
            return recv1, recv2
        
        recv1, recv2 = asyncio.run(broadcast())
        
        # Both clients should receive the event wrapped in message structure
        assert recv1["type"] == "chaos_event"
        assert recv2["type"] == "chaos_event"
        assert recv1["event"]["event_id"] == "evt_1"
        assert recv2["event"]["event_id"] == "evt_1"
        assert recv1["event"]["event_type"] == "partition_active"
    
    def test_event_metadata_serialization(self):
        """Test event metadata JSON serialization."""
        event = ChaosEventMetadata(
            event_id="evt_test",
            event_type="partition_active",
            scenario_type="mesh_partition",
            severity=ChaosEventSeverity.WARN,
            timestamp="2026-07-16T15:30:00.123456Z",
            description="Test event serialization",
        )
        
        json_str = event.to_json()
        parsed = json.loads(json_str)
        
        assert parsed["event_id"] == "evt_test"
        assert parsed["event_type"] == "partition_active"
        assert parsed["severity"] == "warn"
    
    def test_event_with_additional_metadata(self):
        """Test event with additional metadata fields."""
        event = ChaosEventMetadata(
            event_id="evt_meta",
            event_type="partition_active",
            scenario_type="mesh_partition",
            severity=ChaosEventSeverity.INFO,
            timestamp="2026-07-16T15:30:00.654321Z",
            description="Test with metadata",
            affected_nodes=("node_0", "node_1"),
            latency_spike_ms=500,
        )
        
        json_str = event.to_json()
        parsed = json.loads(json_str)
        
        assert parsed["scenario_type"] == "mesh_partition"
        assert parsed["severity"] == "info"
        assert parsed["latency_spike_ms"] == 500
    
    def test_event_broadcast_order(self):
        """Test events are broadcast in order."""
        client_id = "order_test_client"
        
        async def test_order():
            await self.broadcaster.register_client(client_id)
            
            # Broadcast multiple events
            event_ids = []
            for i in range(5):
                event = ChaosEventMetadata(
                    event_id=f"evt_{i}",
                    event_type="test_event",
                    scenario_type="test",
                    severity=ChaosEventSeverity.INFO,
                    timestamp=f"2026-07-16T15:30:0{i}.000000Z",
                    description=f"Test event {i}",
                )
                event_ids.append(f"evt_{i}")
                await self.broadcaster.broadcast_chaos_event(event)
            
            # Fetch all events
            queue = self.broadcaster.client_queues[client_id]
            events = []
            for i in range(5):
                event = await asyncio.wait_for(queue.get(), timeout=1.0)
                events.append(event)
            
            return events, event_ids
        
        events, event_ids = asyncio.run(test_order())
        
        # Verify order (events are wrapped messages)
        for i, msg in enumerate(events):
            assert msg["event"]["event_id"] == event_ids[i]
    
    def test_disconnected_client_no_broadcast(self):
        """Test disconnected clients don't receive events."""
        client_id = "disconnect_test"
        
        async def test_disconnect():
            queue = await self.broadcaster.register_client(client_id)
            await self.broadcaster.unregister_client(client_id)
            
            # Broadcast event after disconnect
            event = ChaosEventMetadata(
                event_id="evt_disconnect",
                event_type="test",
                scenario_type="test",
                severity=ChaosEventSeverity.INFO,
                timestamp="2026-07-16T15:30:00.000000Z",
                description="Test disconnect",
            )
            await self.broadcaster.broadcast_chaos_event(event)
            
            # Try to receive (should timeout)
            try:
                await asyncio.wait_for(queue.get(), timeout=0.1)
                return False  # Should not reach here
            except asyncio.TimeoutError:
                return True  # Expected timeout
        
        success = asyncio.run(test_disconnect())
        assert success is True
    
    def test_broadcaster_event_history(self):
        """Test broadcaster tracks recent events."""
        async def test_history():
            # Broadcast events
            for i in range(3):
                event = ChaosEventMetadata(
                    event_id=f"hist_evt_{i}",
                    event_type="history_test",
                    scenario_type="test",
                    severity=ChaosEventSeverity.INFO,
                    timestamp=f"2026-07-16T15:30:0{i}.000000Z",
                    description=f"History event {i}",
                )
                await self.broadcaster.broadcast_chaos_event(event)
            
            return self.broadcaster.event_history
        
        history = asyncio.run(test_history())
        
        # Verify history contains recent events
        assert len(history) >= 3
        # History items are dicts, so check the key
        assert history[-1]["event_id"] == "hist_evt_2"
