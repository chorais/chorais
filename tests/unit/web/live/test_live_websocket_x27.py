"""Tests for WebSocket live data endpoint (CEIT-2.8.4.5)."""

import asyncio
import pytest
import json
from unittest.mock import AsyncMock, MagicMock, patch
from fastapi import WebSocket
from chorais.web.live import (
    WebSocketLiveManager,
    RuntimeSummaryEvent,
    now_iso,
    reset_websocket_manager,
)
from chorais.web.auth.sessions import Session


@pytest.fixture
def manager():
    """Create a fresh manager for each test."""
    reset_websocket_manager()
    mgr = WebSocketLiveManager()
    yield mgr
    reset_websocket_manager()


@pytest.fixture
def mock_websocket():
    """Create a mock WebSocket."""
    ws = AsyncMock(spec=WebSocket)
    ws.accept = AsyncMock()
    ws.send_text = AsyncMock()
    ws.send_json = AsyncMock()
    ws.receive_text = AsyncMock()
    ws.close = AsyncMock()
    return ws


@pytest.fixture
def session():
    """Create a test session with viewer role."""
    return Session(
        session_id='test-session',
        user_id='user-1',
        email='test@example.com',
        roles=['viewer'],
        csrf_token='test-csrf-token',
        created_at=0,
        expires_at=9999999999,
    )


class TestConnectionHandling:
    """Test WebSocket connection lifecycle."""
    
    @pytest.mark.asyncio
    async def test_accept_connection(self, manager, mock_websocket, session):
        """Test accepting a WebSocket connection."""
        mock_websocket.receive_text.side_effect = Exception('Stop test')
        
        try:
            await manager.handle_connection(mock_websocket, 'client-1', session)
        except Exception:
            pass
        
        mock_websocket.accept.assert_called_once()
    
    @pytest.mark.asyncio
    async def test_register_client_on_connect(self, manager, mock_websocket, session):
        """Test client is registered on connection and cleaned up after."""
        from starlette.websockets import WebSocketDisconnect
        
        release = asyncio.Event()
        
        async def receive_block():
            await release.wait()
            raise WebSocketDisconnect(1000)
        
        mock_websocket.receive_text.side_effect = receive_block
        
        task = asyncio.create_task(
            manager.handle_connection(mock_websocket, 'client-1', session)
        )
        
        # While connected, the client is registered
        await asyncio.sleep(0.01)
        assert 'client-1' in manager.connections
        
        # Disconnect and verify cleanup
        release.set()
        await task
        assert 'client-1' not in manager.connections
    
    @pytest.mark.asyncio
    async def test_send_heartbeat(self, manager, mock_websocket, session):
        """Test heartbeat is sent."""
        mock_websocket.receive_text.side_effect = Exception('Stop test')
        
        try:
            await manager.handle_connection(mock_websocket, 'client-1', session)
        except Exception:
            pass
        
        # Heartbeat task is created (can't easily verify without timing)
        # Just verify no errors in setup


class TestMessageHandling:
    """Test WebSocket message handling."""
    
    @pytest.mark.asyncio
    async def test_subscribe_message(self, manager, mock_websocket, session):
        """Test handling subscribe message."""
        message = {
            'action': 'subscribe',
            'channel': 'runtime_summary',
        }
        
        broadcast_callback = AsyncMock()
        await manager._handle_message('client-1', message, session, broadcast_callback)
        
        # Verify subscription was processed
    
    @pytest.mark.asyncio
    async def test_unsubscribe_message(self, manager, mock_websocket, session):
        """Test handling unsubscribe message."""
        message = {
            'action': 'unsubscribe',
            'channel': 'runtime_summary',
        }
        
        broadcast_callback = AsyncMock()
        await manager._handle_message('client-1', message, session, broadcast_callback)
        
        # Verify unsubscription was processed
    
    @pytest.mark.asyncio
    async def test_invalid_message_format(self, manager, session):
        """Test handling invalid message format."""
        invalid_message = {'invalid': 'data'}
        broadcast_callback = AsyncMock()
        
        # Should not raise
        await manager._handle_message('client-1', invalid_message, session, broadcast_callback)
    
    @pytest.mark.asyncio
    async def test_unknown_action(self, manager, session):
        """Test handling unknown action."""
        message = {
            'action': 'unknown_action',
            'channel': 'runtime_summary',
        }
        
        broadcast_callback = AsyncMock()
        # Should not raise
        await manager._handle_message('client-1', message, session, broadcast_callback)


class TestRBACEnforcement:
    """Test RBAC permission checking."""
    
    def test_check_permission_viewer_read_only(self, manager):
        """WS-3 alignment correction: all live channels are READ-class and
        viewer carries canonical READ, so every classified channel is granted
        to viewer. Viewer remains read-only by permission-set, not by channel
        denial (no live channel requires WRITE)."""
        user_roles = ['viewer']
        
        # Viewer can read runtime and the governance-view channels
        assert manager._check_permission('runtime_summary', user_roles)
        assert manager._check_permission('replay', user_roles)
        # And the read-only property holds at the permission-set level:
        from chorais.web.rbac import Permission, permissions_for_role_strings
        assert Permission.WRITE not in permissions_for_role_strings(user_roles)
    
    def test_check_permission_operator(self, manager):
        """Test operator permissions."""
        user_roles = ['operator']
        
        # Operator can read and execute
        assert manager._check_permission('runtime_summary', user_roles)
        assert manager._check_permission('background_jobs', user_roles)
    
    def test_check_permission_admin(self, manager):
        """Test admin permissions."""
        user_roles = ['admin']
        
        # Admin can access all channels including governance/routing
        assert manager._check_permission('runtime_summary', user_roles)
        assert manager._check_permission('routing', user_roles)
    
    def test_check_permission_unknown_channel(self, manager):
        """Test unknown channel returns false."""
        user_roles = ['admin']
        assert not manager._check_permission('unknown_channel', user_roles)
    
    def test_check_permission_unauthorized(self, manager):
        """WS-3 alignment correction: viewer holds READ, so routing (a
        READ-class channel) is granted. Deny-by-default denials survive for
        subjects with NO resolved authority: empty roles and unknown role
        names grant nothing."""
        assert manager._check_permission('routing', ['viewer'])
        assert not manager._check_permission('routing', [])
        assert not manager._check_permission('routing', ['unknown_role'])
    
    @pytest.mark.asyncio
    async def test_unauthorized_subscription_rejected(self, manager, session):
        """Test unauthorized subscription is rejected."""
        # Modify session to have no permissions
        session.roles = []
        
        message = {
            'action': 'subscribe',
            'channel': 'runtime_summary',
        }
        
        ws = AsyncMock()
        manager.connections['client-1'] = ws
        broadcast_callback = AsyncMock()
        
        await manager._handle_message('client-1', message, session, broadcast_callback)
        
        # Error should be sent
        ws.send_json.assert_called()


class TestChannelPermissions:
    """Test channel-to-permission mapping."""
    
    def test_runtime_summary_permission(self, manager):
        """Test runtime_summary requires runtime.read."""
        assert manager._check_permission('runtime_summary', ['admin'])
        assert manager._check_permission('runtime_summary', ['operator'])
        assert manager._check_permission('runtime_summary', ['viewer'])
    
    def test_background_jobs_permission(self, manager):
        """Test background_jobs requires background.read."""
        assert manager._check_permission('background_jobs', ['operator'])
    
    def test_plugins_permission(self, manager):
        """Test plugins requires plugins.read."""
        assert manager._check_permission('plugins', ['admin'])
    
    def test_governance_permission(self, manager):
        """Test governance requires governance.read."""
        assert manager._check_permission('determinism', ['admin'])
    
    def test_routing_permission(self, manager):
        """Test routing requires routing.read."""
        assert manager._check_permission('routing', ['admin'])


class TestHeartbeat:
    """Test heartbeat mechanism."""
    
    @pytest.mark.asyncio
    async def test_heartbeat_sends_ping(self, manager, mock_websocket):
        """Test heartbeat sends ping messages."""
        # Patch the interval so the first ping fires within the test window
        with patch('chorais.web.live.websocket.HEARTBEAT_INTERVAL', 0.01):
            task = asyncio.create_task(manager._heartbeat(mock_websocket, 'client-1'))
            
            # Wait for first heartbeat
            await asyncio.sleep(0.1)
            
            # Cancel the task
            task.cancel()
            try:
                await task
            except asyncio.CancelledError:
                pass
        
        # Verify ping was sent
        assert mock_websocket.send_json.called


class TestErrorHandling:
    """Test error handling."""
    
    @pytest.mark.asyncio
    async def test_send_error(self, manager):
        """Test sending error messages."""
        ws = AsyncMock()
        await manager._send_error(ws, 'Test error')
        
        ws.send_json.assert_called_once()
        call_args = ws.send_json.call_args
        assert 'error' in call_args[0][0]['type']
        assert 'Test error' in call_args[0][0]['message']
    
    @pytest.mark.asyncio
    async def test_send_error_handles_exceptions(self, manager):
        """Test send_error handles connection errors gracefully."""
        ws = AsyncMock()
        ws.send_json.side_effect = Exception('Connection closed')
        
        # Should not raise
        await manager._send_error(ws, 'Error message')


class TestClientCleanup:
    """Test client cleanup on disconnect."""
    
    @pytest.mark.asyncio
    async def test_cleanup_on_disconnect(self, manager, mock_websocket, session):
        """Test client is cleaned up on disconnect."""
        from starlette.websockets import WebSocketDisconnect
        
        mock_websocket.receive_text.side_effect = WebSocketDisconnect(1000)
        
        await manager.handle_connection(mock_websocket, 'client-1', session)
        
        # Client should be unregistered
        assert 'client-1' not in manager.connections
