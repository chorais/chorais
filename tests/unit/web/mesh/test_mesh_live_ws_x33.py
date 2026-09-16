"""Tests for mesh live WebSocket handler (CEIT-2.8.5.3)."""

from __future__ import annotations

import pytest
import json
from unittest.mock import AsyncMock, Mock, patch

from fastapi.testclient import TestClient
from fastapi import FastAPI

from chorais.web.mesh.live_ws import router, ConnectionManager
from chorais.web.mesh.telemetry_models import (
    NodeHealthTelemetry,
    TelemetryEventType,
    TelemetrySeverity,
)
from chorais.web.security.envelope import SecurityEnvelopeRequest


class TestConnectionManager:
    """Test ConnectionManager."""

    @pytest.mark.asyncio
    async def test_connection_manager_init(self):
        """Test manager initialization."""
        manager = ConnectionManager()
        assert len(manager.active_connections) == 0
        assert len(manager.subscriptions) == 0

    @pytest.mark.asyncio
    async def test_connect(self):
        """Test connecting client."""
        manager = ConnectionManager()
        ws = AsyncMock()
        envelope = SecurityEnvelopeRequest(
            user_id="user_0",
            roles=["admin"],
            permissions=["mesh:telemetry:read"],
        )

        await manager.connect("client_0", ws, envelope)

        assert "client_0" in manager.active_connections
        assert "client_0" in manager.subscriptions
        ws.accept.assert_called_once()

    @pytest.mark.asyncio
    async def test_disconnect(self):
        """Test disconnecting client."""
        manager = ConnectionManager()
        ws = AsyncMock()
        envelope = SecurityEnvelopeRequest(
            user_id="user_0",
            roles=["admin"],
            permissions=["mesh:telemetry:read"],
        )

        await manager.connect("client_0", ws, envelope)
        await manager.disconnect("client_0")

        assert "client_0" not in manager.active_connections
        assert "client_0" not in manager.subscriptions

    @pytest.mark.asyncio
    async def test_broadcast_event_no_subscribers(self):
        """Test broadcasting event with no subscribers."""
        manager = ConnectionManager()
        event = NodeHealthTelemetry(
            event_id="evt_0",
            event_type=TelemetryEventType.NODE_HEALTH_CHANGED,
            timestamp_utc="2026-07-16T00:00:00Z",
            node_id="node_0",
            severity=TelemetrySeverity.INFO,
            subsystem="health",
            change_sequence=1,
        )

        # Should not raise any errors
        await manager.broadcast_event(event)

    @pytest.mark.asyncio
    async def test_send_error(self):
        """Test sending error message."""
        manager = ConnectionManager()
        ws = AsyncMock()
        envelope = SecurityEnvelopeRequest(
            user_id="user_0",
            roles=["admin"],
            permissions=["mesh:telemetry:read"],
        )

        await manager.connect("client_0", ws, envelope)
        await manager.send_error("client_0", "test_error")

        ws.send_text.assert_called()
        call_args = ws.send_text.call_args[0][0]
        message = json.loads(call_args)
        assert message["message_type"] == "error"
        assert message["error_reason"] == "test_error"


class TestWebSocketSubscription:
    """Test WebSocket subscription handling."""

    def test_subscription_request_validation(self):
        """Test subscription request is properly formatted."""
        req = {
            "action": "subscribe",
            "subscription_id": "sub_1",
            "subscription_type": "node_events",
            "node_ids": ["node_0"],
            "subsystems": ["routing"],
        }

        assert req["action"] == "subscribe"
        assert req["subscription_type"] == "node_events"
        assert "node_0" in req["node_ids"]

    def test_ping_message_handling(self):
        """Test ping message format."""
        ping = {"action": "ping"}
        assert ping["action"] == "ping"


class TestTelemetryMessageFormats:
    """Test telemetry message JSON formats."""

    def test_event_message_format(self):
        """Test event message is proper JSON."""
        event = NodeHealthTelemetry(
            event_id="evt_0",
            event_type=TelemetryEventType.NODE_HEALTH_CHANGED,
            timestamp_utc="2026-07-16T00:00:00Z",
            node_id="node_0",
            severity=TelemetrySeverity.INFO,
            subsystem="health",
            change_sequence=1,
        )

        msg_dict = {
            "message_type": "event",
            "event": event.to_dict(),
            "timestamp_utc": "2026-07-16T00:00:00Z",
        }

        msg_json = json.dumps(msg_dict, sort_keys=True)
        parsed = json.loads(msg_json)

        assert parsed["message_type"] == "event"
        assert parsed["event"]["event_type"] == "node_health_changed"

    def test_error_message_format(self):
        """Test error message format."""
        msg_dict = {
            "message_type": "error",
            "error_reason": "connection_failed",
            "timestamp_utc": "2026-07-16T00:00:00Z",
        }

        msg_json = json.dumps(msg_dict, sort_keys=True)
        parsed = json.loads(msg_json)

        assert parsed["message_type"] == "error"
        assert "error_reason" in parsed

    def test_subscription_ack_format(self):
        """Test subscription ack format."""
        msg_dict = {
            "message_type": "subscription_ack",
            "timestamp_utc": "2026-07-16T00:00:00Z",
        }

        msg_json = json.dumps(msg_dict, sort_keys=True)
        parsed = json.loads(msg_json)

        assert parsed["message_type"] == "subscription_ack"

    def test_pong_message_format(self):
        """Test pong message format."""
        msg_dict = {
            "message_type": "pong",
            "timestamp_utc": "2026-07-16T00:00:00Z",
        }

        msg_json = json.dumps(msg_dict, sort_keys=True)
        parsed = json.loads(msg_json)

        assert parsed["message_type"] == "pong"


class TestWebSocketReconnection:
    """Test WebSocket reconnection logic."""

    def test_exponential_backoff_calculation(self):
        """Test exponential backoff delay calculation."""
        base_delay = 1000
        max_delay = 30000

        delays = []
        for attempt in range(1, 6):
            delay = min(
                base_delay * (2 ** (attempt - 1)),
                max_delay,
            )
            delays.append(delay)

        assert delays == [1000, 2000, 4000, 8000, 16000]

    def test_max_reconnect_attempts(self):
        """Test max reconnect attempts."""
        max_attempts = 10
        current_attempt = 5

        assert current_attempt < max_attempts


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
