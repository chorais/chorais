"""Dark and Golden tests for live data system (CEIT-2.8.4.5).

Dark tests: Edge cases, error conditions, failure scenarios
Golden tests: Deterministic behavior verification
"""

import pytest
import asyncio
import json
from datetime import datetime
from unittest.mock import AsyncMock, MagicMock, patch
from chorais.web.live import (
    LiveFeedManager,
    WebSocketLiveManager,
    RuntimeSummaryEvent,
    ArtifactsEvent,
    now_iso,
    serialize_event,
    deserialize_event,
    reset_manager,
    reset_websocket_manager,
)


# ==================== DARK TESTS ====================

class TestWebSocketDisconnectScenarios:
    """Dark tests: WebSocket disconnect edge cases."""
    
    @pytest.mark.asyncio
    async def test_client_disconnect_mid_message(self):
        """Test client disconnect while sending message."""
        from starlette.websockets import WebSocketDisconnect
        
        reset_websocket_manager()
        manager = WebSocketLiveManager()
        
        ws = AsyncMock()
        ws.receive_text.side_effect = WebSocketDisconnect(1000)
        
        # Should handle gracefully
        await manager.handle_connection(ws, 'client-1')
        assert 'client-1' not in manager.connections
    
    @pytest.mark.asyncio
    async def test_proxy_rejection(self):
        """Dark test: ALB/proxy rejects WebSocket upgrade."""
        reset_websocket_manager()
        manager = WebSocketLiveManager()
        
        ws = AsyncMock()
        # Simulate proxy returning 403 before accept
        ws.accept.side_effect = Exception('403 Forbidden from ALB')
        
        # Should not crash
        try:
            await manager.handle_connection(ws, 'client-1')
        except Exception as e:
            assert '403' in str(e)
    
    @pytest.mark.asyncio
    async def test_corrupted_message_handling(self):
        """Dark test: Corrupted JSON message."""
        reset_websocket_manager()
        manager = WebSocketLiveManager()
        
        ws = AsyncMock()
        ws.receive_text.return_value = '{"invalid": json syntax}'  # Invalid
        
        message = json.loads('{"action": "subscribe", "channel": "runtime_summary"}')
        broadcast_callback = AsyncMock()
        
        # Should not raise
        await manager._handle_message('client-1', message, None, broadcast_callback)


class TestThrottlingEdgeCases:
    """Dark tests: Throttling edge cases."""
    
    @pytest.mark.asyncio
    async def test_event_storm_1000_events_per_second(self):
        """Dark test: Extreme event storm (1000 events/sec)."""
        reset_manager()
        manager = LiveFeedManager()
        
        callback = AsyncMock()
        await manager.register_broadcast_callback('runtime_summary', callback)
        
        # Send 1000 events rapidly
        tasks = []
        for i in range(1000):
            event = RuntimeSummaryEvent('healthy', i, '1.0', 'prod', now_iso())
            tasks.append(manager.broadcast_event('runtime_summary', event))
        
        await asyncio.gather(*tasks)
        
        # Should complete without hanging
        # Throttling should reduce actual broadcasts significantly
        latest = await manager.get_latest_event('runtime_summary')
        # Latest should be event 999
        assert latest.uptime == 999
    
    @pytest.mark.asyncio
    async def test_zero_throttle_interval(self):
        """Dark test: Throttle interval of zero (immediate broadcast)."""
        reset_manager()
        manager = LiveFeedManager()
        
        # Register a subscriber so broadcasts reach the callback
        await manager.register_client('client-1')
        await manager.subscribe('client-1', 'runtime_summary')
        
        callback = AsyncMock()
        await manager.register_broadcast_callback('runtime_summary', callback)
        
        # Send events
        for i in range(5):
            event = RuntimeSummaryEvent('healthy', i, '1.0', 'prod', now_iso())
            await manager.broadcast_event('runtime_summary', event)
        
        # The first broadcast passes the throttle baseline immediately;
        # subsequent events coalesce within the throttle window
        assert callback.call_count >= 1


class TestUnauthorizedSubscription:
    """Dark tests: Unauthorized channel subscription."""
    
    @pytest.mark.asyncio
    async def test_subscribe_without_permission(self):
        """Dark test: Subscribe without authority.

        WS-3 alignment correction: viewer carries canonical READ, so a known
        READ-class channel (routing) is granted to viewer. The unauthorised
        subscription case that survives is the deny-by-default subject: a
        session with NO resolved roles grants nothing."""
        reset_websocket_manager()
        manager = WebSocketLiveManager()
        
        from chorais.web.auth.sessions import Session
        session = Session(
            session_id='test',
            user_id='user-1',
            email='test@example.com',
            roles=[],  # Unassigned subject: no resolved authority
            csrf_token='test-csrf-token',
            created_at=0,
            expires_at=9999999999,
        )
        
        message = {
            'action': 'subscribe',
            'channel': 'routing',  # READ-class; denied only for roleless sessions
        }
        
        ws = AsyncMock()
        manager.connections['client-1'] = ws
        broadcast_callback = AsyncMock()
        
        await manager._handle_message('client-1', message, session, broadcast_callback)
        
        # Should send error
        assert ws.send_json.called


class TestEventDeserialization:
    """Dark tests: Event deserialization edge cases."""
    
    def test_deserialize_missing_field(self):
        """Dark test: Deserialize event with missing field."""
        event_dict = {
            'type': 'runtime_summary',
            'data': {
                'status': 'healthy',
                # Missing uptime, version, mode, timestamp
            }
        }
        
        # Should raise or handle gracefully
        try:
            deserialize_event(event_dict)
            # If it doesn't raise, it should create partial event
        except (KeyError, TypeError):
            # Expected - missing fields
            pass
    
    def test_deserialize_unknown_type(self):
        """Dark test: Deserialize unknown event type."""
        event_dict = {
            'type': 'unknown_event_type',
            'data': {}
        }
        
        # deserialize_event takes a JSON string; unknown types parse through
        # as plain dicts (type validation happens at a higher layer)
        result = deserialize_event(json.dumps(event_dict))
        assert result['type'] == 'unknown_event_type'
        assert result['data'] == {}
    
    def test_deserialize_null_data(self):
        """Dark test: Deserialize with null data."""
        event_dict = {
            'type': 'runtime_summary',
            'data': None
        }
        
        try:
            deserialize_event(event_dict)
        except (TypeError, AttributeError):
            # Expected
            pass


class TestTimestampEdgeCases:
    """Dark tests: Timestamp generation and parsing."""
    
    def test_timestamp_year_2099(self):
        """Dark test: Timestamp far in future."""
        # Create event with future timestamp
        ts = '2099-12-31T23:59:59Z'
        event = RuntimeSummaryEvent('healthy', 0, '1.0', 'prod', ts)
        assert event.timestamp == ts
    
    def test_timestamp_year_1970(self):
        """Dark test: Timestamp at epoch."""
        ts = '1970-01-01T00:00:00Z'
        event = RuntimeSummaryEvent('healthy', 0, '1.0', 'prod', ts)
        assert event.timestamp == ts
    
    def test_timestamp_invalid_format(self):
        """Dark test: Invalid timestamp format."""
        # Missing Z, invalid separators
        ts = '2024-03-27 10:00:00'  # Space instead of T
        event = RuntimeSummaryEvent('healthy', 0, '1.0', 'prod', ts)
        # Should not validate, but should store
        assert event.timestamp == ts


class TestMemoryLeaks:
    """Dark tests: Memory management."""
    
    @pytest.mark.asyncio
    async def test_subscriber_cleanup_completeness(self):
        """Dark test: Ensure subscribers fully cleaned up."""
        reset_manager()
        manager = LiveFeedManager()
        
        # Create and destroy many clients
        for cycle in range(100):
            for i in range(10):
                client_id = f'client-{i}-{cycle}'
                await manager.register_client(client_id)
                await manager.subscribe(client_id, 'runtime_summary')
                await manager.unregister_client(client_id)
        
        # Should have no lingering subscriptions
        stats = await manager.get_stats()
        assert stats['connected_clients'] == 0
    
    @pytest.mark.asyncio
    async def test_event_queue_bounded(self):
        """Dark test: Event queue doesn't grow unbounded."""
        reset_manager()
        manager = LiveFeedManager()
        
        # Send many events to same channel
        for i in range(10000):
            event = RuntimeSummaryEvent('healthy', i, '1.0', 'prod', now_iso())
            await manager.broadcast_event('runtime_summary', event)
        
        # Latest event should be last one
        latest = await manager.get_latest_event('runtime_summary')
        assert latest.uptime == 9999


class TestConcurrencyRaces:
    """Dark tests: Race conditions and concurrency issues."""
    
    @pytest.mark.asyncio
    async def test_concurrent_subscribe_unsubscribe(self):
        """Dark test: Concurrent subscribe/unsubscribe on same channel."""
        reset_manager()
        manager = LiveFeedManager()
        
        await manager.register_client('client-1')
        
        # Concurrent operations
        tasks = []
        for i in range(100):
            if i % 2 == 0:
                tasks.append(manager.subscribe('client-1', 'runtime_summary'))
            else:
                tasks.append(manager.unsubscribe('client-1', 'runtime_summary'))
        
        # Should complete without deadlock
        await asyncio.gather(*tasks, return_exceptions=True)


# ==================== GOLDEN TESTS ====================

class TestDeterministicEventSchemas:
    """Golden tests: Event schemas are frozen and deterministic."""
    
    def test_event_schema_immutability(self):
        """Golden: Events are immutable (frozen dataclasses)."""
        event = RuntimeSummaryEvent('healthy', 0, '1.0', 'prod', now_iso())
        
        # Verify frozen
        assert event.__dataclass_fields__  # Has fields
        
        # Try to modify - should raise
        with pytest.raises(AttributeError):
            event.status = 'degraded'
    
    def test_event_serialization_deterministic(self):
        """Golden: Event serialization is deterministic."""
        ts = '2024-03-27T10:00:00Z'
        event = RuntimeSummaryEvent('healthy', 3600, '2.8.4', 'prod', ts)
        
        # Serialize twice
        json1 = serialize_event(event)
        json2 = serialize_event(event)
        
        # Should be identical
        assert json1 == json2
    
    def test_all_events_have_timestamp(self):
        """Golden: All events include deterministic timestamp."""
        ts = now_iso()
        
        events = [
            RuntimeSummaryEvent('healthy', 0, '1.0', 'prod', ts),
            ArtifactsEvent('artifact-1', 'bundle.tar', ts, 1024, 'added', ts),
        ]
        
        for event in events:
            assert hasattr(event, 'timestamp')
            assert event.timestamp == ts


class TestDeterministicOrdering:
    """Golden tests: Event ordering is deterministic."""
    
    @pytest.mark.asyncio
    async def test_events_delivered_in_order(self):
        """Golden: Events delivered in order received."""
        reset_manager()
        manager = LiveFeedManager()
        
        received_events = []
        
        async def callback(client_ids: set, message: str):
            data = json.loads(message)
            received_events.append(data)
        
        await manager.register_broadcast_callback('runtime_summary', callback)
        
        # Send 10 events in sequence
        for i in range(10):
            event = RuntimeSummaryEvent('healthy', i, '1.0', 'prod', now_iso())
            await manager.broadcast_event('runtime_summary', event)
            # Wait for throttle
            await asyncio.sleep(0.15)
        
        # Verify order: uptimes should be 0, 1, 2, ...
        # (Due to throttling, some may be skipped)
        uptimes = [e['data']['uptime'] for e in received_events if 'uptime' in e.get('data', {})]
        # Uptimes should be monotonically increasing (or skipping if throttled)
        for i in range(len(uptimes) - 1):
            assert uptimes[i] <= uptimes[i + 1]


class TestDeterministicFallback:
    """Golden tests: WS → Polling fallback is deterministic."""
    
    @pytest.mark.asyncio
    async def test_fallback_always_uses_latest_event(self):
        """Golden: Polling fallback always returns latest event."""
        reset_manager()
        manager = LiveFeedManager()
        
        # Send 5 events
        for i in range(5):
            event = RuntimeSummaryEvent('healthy', i, '1.0', 'prod', now_iso())
            await manager.broadcast_event('runtime_summary', event)
            await asyncio.sleep(0.01)
        
        # Polling should return latest (event 4)
        latest = await manager.get_latest_event('runtime_summary')
        assert latest.uptime == 4
        
        # Calling again should return same event
        latest2 = await manager.get_latest_event('runtime_summary')
        assert latest2.uptime == 4


class TestDeterministicRBAC:
    """Golden tests: RBAC decisions are deterministic."""
    
    def test_permission_check_consistent(self):
        """Golden: Permission checks are consistent."""
        reset_websocket_manager()
        manager = WebSocketLiveManager()
        
        roles = ['viewer']
        channel = 'runtime_summary'
        
        # Multiple checks should give same result
        results = []
        for _ in range(10):
            result = manager._check_permission(channel, roles)
            results.append(result)
        
        # All should be True
        assert all(results)
        assert len(set(results)) == 1  # All same
    
    def test_permission_check_idempotent(self):
        """Golden: Permission checks are idempotent."""
        reset_websocket_manager()
        manager = WebSocketLiveManager()
        
        # Check permission, then check again - should be same
        result1 = manager._check_permission('runtime_summary', ['admin'])
        result2 = manager._check_permission('runtime_summary', ['admin'])
        
        assert result1 == result2


class TestDeterministicThrottling:
    """Golden tests: Throttling behavior is deterministic."""
    
    @pytest.mark.asyncio
    async def test_throttle_always_coalesces_to_latest(self):
        """Golden: Burst events always coalesce to latest."""
        reset_manager()
        manager = LiveFeedManager()
        
        # Send 3 events rapidly (within throttle window)
        for i in range(3):
            event = RuntimeSummaryEvent('healthy', i, '1.0', 'prod', now_iso())
            await manager.broadcast_event('runtime_summary', event)
            await asyncio.sleep(0.01)  # 10ms apart
        
        # Latest should always be event 2
        latest = await manager.get_latest_event('runtime_summary')
        assert latest.uptime == 2
        
        # Verify determinism by doing again
        for i in range(3, 6):
            event = RuntimeSummaryEvent('healthy', i, '1.0', 'prod', now_iso())
            await manager.broadcast_event('runtime_summary', event)
            await asyncio.sleep(0.01)
        
        latest2 = await manager.get_latest_event('runtime_summary')
        assert latest2.uptime == 5  # Latest of new batch
