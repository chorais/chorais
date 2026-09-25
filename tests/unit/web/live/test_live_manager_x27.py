"""Tests for LiveFeedManager (CEIT-2.8.4.5)."""

import pytest
import asyncio
from unittest.mock import AsyncMock, MagicMock
from chorais.web.live import (
    LiveFeedManager,
    RuntimeSummaryEvent,
    now_iso,
    reset_manager,
)


@pytest.fixture
def manager():
    """Create a fresh manager for each test."""
    reset_manager()
    mgr = LiveFeedManager()
    yield mgr
    reset_manager()


class TestClientManagement:
    """Test client registration and unregistration."""
    
    @pytest.mark.asyncio
    async def test_register_client(self, manager):
        """Test registering a client."""
        await manager.register_client('client-1')
        assert 'client-1' in manager.clients
    
    @pytest.mark.asyncio
    async def test_unregister_client(self, manager):
        """Test unregistering a client."""
        await manager.register_client('client-1')
        await manager.unregister_client('client-1')
        assert 'client-1' not in manager.clients
    
    @pytest.mark.asyncio
    async def test_register_multiple_clients(self, manager):
        """Test registering multiple clients."""
        for i in range(3):
            await manager.register_client(f'client-{i}')
        assert len(manager.clients) == 3


class TestSubscriptionManagement:
    """Test channel subscriptions."""
    
    @pytest.mark.asyncio
    async def test_subscribe_to_channel(self, manager):
        """Test subscribing to a channel."""
        await manager.register_client('client-1')
        await manager.subscribe('client-1', 'runtime_summary')
        assert 'client-1' in manager.subscriptions['runtime_summary']
    
    @pytest.mark.asyncio
    async def test_unsubscribe_from_channel(self, manager):
        """Test unsubscribing from a channel."""
        await manager.register_client('client-1')
        await manager.subscribe('client-1', 'runtime_summary')
        await manager.unsubscribe('client-1', 'runtime_summary')
        assert 'client-1' not in manager.subscriptions['runtime_summary']
    
    @pytest.mark.asyncio
    async def test_subscribe_multiple_channels(self, manager):
        """Test subscribing to multiple channels."""
        await manager.register_client('client-1')
        channels = ['runtime_summary', 'artifacts', 'background_jobs']
        for channel in channels:
            await manager.subscribe('client-1', channel)
        assert all('client-1' in manager.subscriptions[ch] for ch in channels)
        assert len(manager.subscriptions) == 3


class TestBroadcasting:
    """Test event broadcasting."""
    
    @pytest.mark.asyncio
    async def test_broadcast_event(self, manager):
        """Test broadcasting an event."""
        event = RuntimeSummaryEvent('healthy', 0, '1.0', 'prod', now_iso())
        await manager.broadcast_event('runtime_summary', event)
        # Should not raise
    
    @pytest.mark.asyncio
    async def test_broadcast_callback_registered(self, manager):
        """Test registering broadcast callbacks."""
        callback = AsyncMock()
        await manager.register_broadcast_callback('runtime_summary', callback)
        assert 'runtime_summary' in manager.broadcast_callbacks
    
    @pytest.mark.asyncio
    async def test_broadcast_calls_callback(self, manager):
        """Test broadcast calls registered callback."""
        callback = AsyncMock()
        await manager.register_broadcast_callback('runtime_summary', callback)
        
        # Broadcasts deliver to subscribed clients
        await manager.register_client('client-1')
        await manager.subscribe('client-1', 'runtime_summary')
        
        event = RuntimeSummaryEvent('healthy', 0, '1.0', 'prod', now_iso())
        await manager.broadcast_event('runtime_summary', event)
        
        # Callback should be called
        assert callback.called


class TestThrottling:
    """Test 10 Hz throttling behavior."""
    
    @pytest.mark.asyncio
    async def test_throttle_interval_enforcement(self, manager):
        """Test throttling enforces 100ms minimum interval."""
        event1 = RuntimeSummaryEvent('healthy', 0, '1.0', 'prod', now_iso())
        event2 = RuntimeSummaryEvent('healthy', 1, '1.0', 'prod', now_iso())
        
        # First event broadcasts
        await manager.broadcast_event('runtime_summary', event1)
        
        # Second event (too soon) is queued but not broadcast
        await manager.broadcast_event('runtime_summary', event2)
        
        # Verify latest event is stored
        latest = await manager.get_latest_event('runtime_summary')
        assert latest is not None
    
    @pytest.mark.asyncio
    async def test_burst_coalescing(self, manager):
        """Test burst events are coalesced to latest."""
        callback = AsyncMock()
        await manager.register_broadcast_callback('runtime_summary', callback)
        
        # Send multiple events in quick succession
        for i in range(5):
            event = RuntimeSummaryEvent('healthy', i, '1.0', 'prod', now_iso())
            await manager.broadcast_event('runtime_summary', event)
            await asyncio.sleep(0.001)  # 1ms apart
        
        # Latest event should be event 4
        latest = await manager.get_latest_event('runtime_summary')
        assert latest.uptime == 4
    
    @pytest.mark.asyncio
    async def test_no_event_storm(self, manager):
        """Test throttling prevents event storms."""
        callback = AsyncMock()
        await manager.register_broadcast_callback('runtime_summary', callback)
        
        start_time = asyncio.get_event_loop().time()
        
        # Send 50 events rapidly
        for i in range(50):
            event = RuntimeSummaryEvent('healthy', i, '1.0', 'prod', now_iso())
            await manager.broadcast_event('runtime_summary', event)
        
        # Should complete quickly (throttled)
        end_time = asyncio.get_event_loop().time()
        elapsed = end_time - start_time
        
        # Should be much faster than 50 * 0.1 = 5 seconds
        assert elapsed < 2.0


class TestEventStorage:
    """Test latest event storage and retrieval."""
    
    @pytest.mark.asyncio
    async def test_get_latest_event(self, manager):
        """Test retrieving latest event."""
        event = RuntimeSummaryEvent('healthy', 0, '1.0', 'prod', now_iso())
        await manager.broadcast_event('runtime_summary', event)
        
        latest = await manager.get_latest_event('runtime_summary')
        assert latest is not None
        assert latest.status == 'healthy'
    
    @pytest.mark.asyncio
    async def test_get_latest_event_nonexistent(self, manager):
        """Test retrieving event from nonexistent channel."""
        latest = await manager.get_latest_event('nonexistent_channel')
        assert latest is None
    
    @pytest.mark.asyncio
    async def test_latest_event_updates(self, manager):
        """Test latest event is updated on broadcast."""
        event1 = RuntimeSummaryEvent('healthy', 0, '1.0', 'prod', now_iso())
        await manager.broadcast_event('runtime_summary', event1)
        
        # Wait for throttle interval
        await asyncio.sleep(0.15)
        
        event2 = RuntimeSummaryEvent('degraded', 100, '1.0', 'prod', now_iso())
        await manager.broadcast_event('runtime_summary', event2)
        
        latest = await manager.get_latest_event('runtime_summary')
        assert latest.status == 'degraded'


class TestSubscriberCounting:
    """Test subscriber count tracking."""
    
    @pytest.mark.asyncio
    async def test_get_subscriber_count(self, manager):
        """Test counting subscribers."""
        for i in range(3):
            await manager.register_client(f'client-{i}')
            await manager.subscribe(f'client-{i}', 'runtime_summary')
        
        count = await manager.get_subscriber_count('runtime_summary')
        assert count == 3
    
    @pytest.mark.asyncio
    async def test_subscriber_count_empty_channel(self, manager):
        """Test subscriber count for empty channel."""
        count = await manager.get_subscriber_count('runtime_summary')
        assert count == 0
    
    @pytest.mark.asyncio
    async def test_subscriber_count_after_unsubscribe(self, manager):
        """Test subscriber count after unsubscribe."""
        await manager.register_client('client-1')
        await manager.subscribe('client-1', 'runtime_summary')
        assert await manager.get_subscriber_count('runtime_summary') == 1
        
        await manager.unsubscribe('client-1', 'runtime_summary')
        assert await manager.get_subscriber_count('runtime_summary') == 0


class TestStats:
    """Test statistics gathering."""
    
    @pytest.mark.asyncio
    async def test_get_stats(self, manager):
        """Test getting manager stats."""
        await manager.register_client('client-1')
        await manager.subscribe('client-1', 'runtime_summary')
        
        stats = await manager.get_stats()
        assert 'connected_clients' in stats
        assert 'channels' in stats
        assert 'subscriptions' in stats
        assert stats['connected_clients'] == 1
        assert stats['subscriptions']['runtime_summary'] == 1
    
    @pytest.mark.asyncio
    async def test_stats_with_multiple_subscribers(self, manager):
        """Test stats with multiple subscribers."""
        for i in range(5):
            await manager.register_client(f'client-{i}')
            await manager.subscribe(f'client-{i}', 'runtime_summary')
        
        stats = await manager.get_stats()
        assert stats['connected_clients'] == 5
        assert stats['subscriptions']['runtime_summary'] == 5
