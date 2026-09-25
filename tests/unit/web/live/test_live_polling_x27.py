"""Tests for polling endpoint (CEIT-2.8.4.5)."""

import pytest
from unittest.mock import AsyncMock, patch
from chorais.web.live import (
    PollingHandler,
    RuntimeSummaryEvent,
    ArtifactsEvent,
    now_iso,
    get_polling_handler,
    reset_polling_handler,
    reset_manager,
)


@pytest.fixture
def handler():
    """Create a fresh handler backed by a fresh feed manager."""
    reset_manager()
    reset_polling_handler()
    hdlr = PollingHandler()
    yield hdlr
    reset_polling_handler()
    reset_manager()


class TestGetLatestEvent:
    """Test retrieving latest event."""
    
    @pytest.mark.asyncio
    async def test_get_latest_event_exists(self, handler):
        """Test getting latest event when it exists."""
        event = RuntimeSummaryEvent('healthy', 0, '1.0', 'prod', now_iso())
        await handler.feed_manager.broadcast_event('runtime_summary', event)
        
        result = await handler.get_latest_event('runtime_summary')
        assert result is not None
    
    @pytest.mark.asyncio
    async def test_get_latest_event_none(self, handler):
        """Test getting latest event when none exists."""
        result = await handler.get_latest_event('nonexistent_channel')
        assert result is None
    
    @pytest.mark.asyncio
    async def test_get_latest_event_serialized(self, handler):
        """Test latest event is serialized as JSON."""
        event = RuntimeSummaryEvent('healthy', 0, '1.0', 'prod', now_iso())
        await handler.feed_manager.broadcast_event('runtime_summary', event)
        
        result = await handler.get_latest_event('runtime_summary')
        assert isinstance(result, str)
        assert 'runtime_summary' in result


class TestChannelStatus:
    """Test channel status retrieval."""
    
    @pytest.mark.asyncio
    async def test_get_channel_status_empty(self, handler):
        """Test channel status when empty."""
        status = await handler.get_channel_status('runtime_summary')
        
        assert status['channel'] == 'runtime_summary'
        assert status['subscribers'] == 0
        assert status['has_event'] is False
        assert status['last_event_time'] is None
    
    @pytest.mark.asyncio
    async def test_get_channel_status_with_event(self, handler):
        """Test channel status with event."""
        ts = now_iso()
        event = RuntimeSummaryEvent('healthy', 0, '1.0', 'prod', ts)
        await handler.feed_manager.broadcast_event('runtime_summary', event)
        
        status = await handler.get_channel_status('runtime_summary')
        
        assert status['channel'] == 'runtime_summary'
        assert status['has_event'] is True
        assert status['last_event_time'] == ts
    
    @pytest.mark.asyncio
    async def test_get_channel_status_with_subscribers(self, handler):
        """Test channel status with subscribers."""
        # Register clients
        for i in range(3):
            await handler.feed_manager.register_client(f'client-{i}')
            await handler.feed_manager.subscribe(f'client-{i}', 'runtime_summary')
        
        status = await handler.get_channel_status('runtime_summary')
        assert status['subscribers'] == 3
    
    @pytest.mark.asyncio
    async def test_get_channel_status_format(self, handler):
        """Test channel status has correct format."""
        status = await handler.get_channel_status('runtime_summary')
        
        assert isinstance(status, dict)
        assert 'channel' in status
        assert 'subscribers' in status
        assert 'has_event' in status
        assert 'last_event_time' in status


class TestMultipleChannels:
    """Test polling with multiple channels."""
    
    @pytest.mark.asyncio
    async def test_get_latest_event_different_channels(self, handler):
        """Test getting latest events from different channels."""
        event1 = RuntimeSummaryEvent('healthy', 0, '1.0', 'prod', now_iso())
        event2 = ArtifactsEvent('artifact-1', 'report.pdf', now_iso(), 2048, 'added', now_iso())
        
        await handler.feed_manager.broadcast_event('runtime_summary', event1)
        await handler.feed_manager.broadcast_event('artifacts', event2)
        
        result1 = await handler.get_latest_event('runtime_summary')
        result2 = await handler.get_latest_event('artifacts')
        
        assert result1 is not None
        assert result2 is not None
        assert 'runtime_summary' in result1
        assert 'artifacts' in result2
    
    @pytest.mark.asyncio
    async def test_channel_status_multiple_channels(self, handler):
        """Test getting status from multiple channels."""
        ts = now_iso()
        event1 = RuntimeSummaryEvent('healthy', 0, '1.0', 'prod', ts)
        event2 = ArtifactsEvent('artifact-1', 'report.pdf', ts, 2048, 'added', ts)
        
        await handler.feed_manager.broadcast_event('runtime_summary', event1)
        await handler.feed_manager.broadcast_event('artifacts', event2)
        
        status1 = await handler.get_channel_status('runtime_summary')
        status2 = await handler.get_channel_status('artifacts')
        
        assert status1['channel'] == 'runtime_summary'
        assert status2['channel'] == 'artifacts'
        assert status1['has_event'] is True
        assert status2['has_event'] is True


class TestPollingFallback:
    """Test polling as fallback when WebSocket fails."""
    
    @pytest.mark.asyncio
    async def test_polling_provides_latest_snapshot(self, handler):
        """Test polling provides latest event snapshot."""
        events = []
        for i in range(5):
            event = RuntimeSummaryEvent('healthy', i, '1.0', 'prod', now_iso())
            await handler.feed_manager.broadcast_event('runtime_summary', event)
            events.append(event)
        
        # Polling should return latest
        result = await handler.get_latest_event('runtime_summary')
        assert result is not None
        assert '4' in result  # Last uptime value
    
    @pytest.mark.asyncio
    async def test_polling_stale_prevention(self, handler):
        """Test polling indicates data staleness via timestamps."""
        import time
        
        ts1 = now_iso()
        event1 = RuntimeSummaryEvent('healthy', 0, '1.0', 'prod', ts1)
        await handler.feed_manager.broadcast_event('runtime_summary', event1)
        
        status = await handler.get_channel_status('runtime_summary')
        assert status['last_event_time'] == ts1
        
        # Wait a bit
        time.sleep(0.1)
        
        # Get status again (without new event)
        status2 = await handler.get_channel_status('runtime_summary')
        # Timestamp should be same (no new event)
        assert status2['last_event_time'] == ts1


class TestConcurrentPolling:
    """Test concurrent polling requests."""
    
    @pytest.mark.asyncio
    async def test_concurrent_get_latest_event(self, handler):
        """Test concurrent polling requests don't interfere."""
        import asyncio
        
        event = RuntimeSummaryEvent('healthy', 0, '1.0', 'prod', now_iso())
        await handler.feed_manager.broadcast_event('runtime_summary', event)
        
        # Send multiple concurrent requests
        tasks = [
            handler.get_latest_event('runtime_summary')
            for _ in range(10)
        ]
        results = await asyncio.gather(*tasks)
        
        # All should succeed
        assert all(r is not None for r in results)
        assert len(results) == 10
    
    @pytest.mark.asyncio
    async def test_concurrent_channel_status(self, handler):
        """Test concurrent status requests."""
        import asyncio
        
        event = RuntimeSummaryEvent('healthy', 0, '1.0', 'prod', now_iso())
        await handler.feed_manager.broadcast_event('runtime_summary', event)
        
        # Send multiple concurrent requests
        tasks = [
            handler.get_channel_status('runtime_summary')
            for _ in range(10)
        ]
        results = await asyncio.gather(*tasks)
        
        # All should succeed
        assert len(results) == 10
        assert all(r['channel'] == 'runtime_summary' for r in results)


class TestErrorCases:
    """Test error handling in polling."""
    
    @pytest.mark.asyncio
    async def test_get_latest_event_invalid_channel(self, handler):
        """Test getting latest event from invalid channel."""
        result = await handler.get_latest_event('!!!invalid!!!channel')
        # Should return None, not raise
        assert result is None
    
    @pytest.mark.asyncio
    async def test_channel_status_invalid_channel(self, handler):
        """Test channel status for invalid channel."""
        status = await handler.get_channel_status('!!!invalid!!!channel')
        # Should return empty status, not raise
        assert status['channel'] == '!!!invalid!!!channel'
        assert status['has_event'] is False


class TestHandler:
    """Test handler creation and lifecycle."""
    
    def test_handler_singleton(self):
        """Test get_polling_handler returns singleton."""
        reset_polling_handler()
        handler1 = get_polling_handler()
        handler2 = get_polling_handler()
        assert handler1 is handler2
    
    @pytest.mark.asyncio
    async def test_handler_feed_manager(self, handler):
        """Test handler has feed manager."""
        assert handler.feed_manager is not None
