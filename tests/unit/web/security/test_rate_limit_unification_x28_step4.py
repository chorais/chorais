"""Rate limit unification tests (CEIT-2.8.4.8 Step 4).

Tests unified rate limiting across IP, SESSION, USER, PLUGIN, WEBSOCKET, DISTRIBUTED tiers.
"""

import pytest
import time
from chorais.web.security.rate_limit_unification import (
    RateLimitTier,
    RateLimitConfig,
    RateLimitState,
    RateLimitEnforcer,
    RateLimitError,
    get_rate_limit_enforcer,
    reset_rate_limit_enforcer,
    check_rate_limit,
    check_multi_tier_rate_limit,
    get_rate_limit_state,
    DEFAULT_RATE_LIMIT_CONFIGS,
)


class TestRateLimitTier:
    """Test rate limit tier enum."""

    def test_tier_enum_values(self):
        """Test tier enum has correct values."""
        assert RateLimitTier.IP.value == "ip"
        assert RateLimitTier.SESSION.value == "session"
        assert RateLimitTier.USER.value == "user"
        assert RateLimitTier.PLUGIN.value == "plugin"
        assert RateLimitTier.WEBSOCKET.value == "websocket"
        assert RateLimitTier.DISTRIBUTED.value == "distributed"

    def test_tier_from_string(self):
        """Test converting string to RateLimitTier."""
        assert RateLimitTier.from_string("ip") == RateLimitTier.IP
        assert RateLimitTier.from_string("session") == RateLimitTier.SESSION
        assert RateLimitTier.from_string("user") == RateLimitTier.USER
        assert RateLimitTier.from_string("plugin") == RateLimitTier.PLUGIN
        assert RateLimitTier.from_string("websocket") == RateLimitTier.WEBSOCKET
        assert RateLimitTier.from_string("distributed") == RateLimitTier.DISTRIBUTED
        assert RateLimitTier.from_string("invalid") is None
        assert RateLimitTier.from_string("") is None

    def test_tier_from_string_case_insensitive(self):
        """Test from_string is case-insensitive."""
        assert RateLimitTier.from_string("IP") == RateLimitTier.IP
        assert RateLimitTier.from_string("Session") == RateLimitTier.SESSION
        assert RateLimitTier.from_string("USER") == RateLimitTier.USER


class TestRateLimitConfig:
    """Test rate limit configuration."""

    def test_config_creation(self):
        """Create rate limit config."""
        config = RateLimitConfig(
            tier=RateLimitTier.USER,
            requests_per_window=100,
            window_seconds=60,
            burst_multiplier=1.5,
        )

        assert config.tier == RateLimitTier.USER
        assert config.requests_per_window == 100
        assert config.window_seconds == 60
        assert config.burst_multiplier == 1.5

    def test_config_burst_calculation(self):
        """Test burst limit calculation."""
        config = RateLimitConfig(
            tier=RateLimitTier.IP,
            requests_per_window=1000,
            window_seconds=60,
            burst_multiplier=1.2,
        )

        # Burst should be 1000 * 1.2 = 1200
        assert config.max_burst() == 1200

    def test_default_configs(self):
        """Test default configs are properly defined."""
        assert RateLimitTier.IP in DEFAULT_RATE_LIMIT_CONFIGS
        assert RateLimitTier.SESSION in DEFAULT_RATE_LIMIT_CONFIGS
        assert RateLimitTier.USER in DEFAULT_RATE_LIMIT_CONFIGS
        assert RateLimitTier.PLUGIN in DEFAULT_RATE_LIMIT_CONFIGS
        assert RateLimitTier.WEBSOCKET in DEFAULT_RATE_LIMIT_CONFIGS
        assert RateLimitTier.DISTRIBUTED in DEFAULT_RATE_LIMIT_CONFIGS

        # Verify hierarchy (lower tier should have higher limits)
        assert DEFAULT_RATE_LIMIT_CONFIGS[RateLimitTier.IP].requests_per_window > DEFAULT_RATE_LIMIT_CONFIGS[
            RateLimitTier.PLUGIN
        ].requests_per_window


class TestRateLimitState:
    """Test rate limit state tracking."""

    def test_state_creation(self):
        """Create rate limit state."""
        state = RateLimitState(identifier="user_123", tier=RateLimitTier.USER)

        assert state.identifier == "user_123"
        assert state.tier == RateLimitTier.USER
        assert state.total_requests == 0
        assert state.rejected_count == 0

    def test_add_request(self):
        """Test adding request to state."""
        state = RateLimitState(identifier="user_123", tier=RateLimitTier.USER)

        current_time = time.time()
        state.add_request(current_time)

        assert state.total_requests == 1
        assert len(state.request_timestamps) == 1

    def test_requests_in_window(self):
        """Test counting requests in sliding window."""
        state = RateLimitState(identifier="user_123", tier=RateLimitTier.USER)

        current_time = time.time()

        # Add 5 requests
        for i in range(5):
            state.add_request(current_time - (10 * i))

        # Count in 60s window
        count = state.requests_in_window(current_time, 60)
        assert count == 5

        # Count in 20s window (should only include last 2-3 requests)
        count = state.requests_in_window(current_time, 20)
        assert count <= 5

    def test_reject_request(self):
        """Test recording rejected requests."""
        state = RateLimitState(identifier="user_123", tier=RateLimitTier.USER)

        state.reject_request()
        state.reject_request()

        assert state.rejected_count == 2

    def test_state_to_dict(self):
        """Test serializing state to dict."""
        state = RateLimitState(identifier="user_123", tier=RateLimitTier.USER)
        state.add_request(time.time())
        state.reject_request()

        state_dict = state.to_dict()

        assert state_dict["identifier"] == "user_123"
        assert state_dict["tier"] == "user"
        assert state_dict["request_count"] == 1
        assert state_dict["rejected_count"] == 1


class TestRateLimitEnforcer:
    """Test rate limit enforcer."""

    def teardown_method(self):
        """Reset enforcer after each test."""
        reset_rate_limit_enforcer()

    def test_enforcer_creation(self):
        """Create enforcer with default configs."""
        enforcer = RateLimitEnforcer()

        assert enforcer.configs is not None
        assert RateLimitTier.IP in enforcer.configs

    def test_enforcer_custom_config(self):
        """Create enforcer with custom config."""
        custom_config = {
            RateLimitTier.USER: RateLimitConfig(
                tier=RateLimitTier.USER,
                requests_per_window=50,
                window_seconds=60,
            )
        }

        enforcer = RateLimitEnforcer(configs=custom_config)

        assert enforcer.configs[RateLimitTier.USER].requests_per_window == 50

    def test_get_state_creates_new(self):
        """Test getting state creates new if not exists."""
        enforcer = RateLimitEnforcer()

        state = enforcer.get_state("user_123", RateLimitTier.USER)

        assert state.identifier == "user_123"
        assert state.tier == RateLimitTier.USER

    def test_get_state_returns_existing(self):
        """Test getting state returns existing."""
        enforcer = RateLimitEnforcer()

        state1 = enforcer.get_state("user_123", RateLimitTier.USER)
        state1.total_requests = 42

        state2 = enforcer.get_state("user_123", RateLimitTier.USER)

        assert state2.total_requests == 42
        assert state1 is state2

    def test_check_rate_limit_allowed(self):
        """Test rate limit allows request."""
        enforcer = RateLimitEnforcer()

        # Should allow first request
        allowed, details = enforcer.check_rate_limit(
            "user_123",
            RateLimitTier.USER,
            raise_on_failure=False,
        )

        assert allowed is True
        assert details is None

    def test_check_rate_limit_exceeds(self):
        """Test rate limit exceeds."""
        custom_config = {
            RateLimitTier.USER: RateLimitConfig(
                tier=RateLimitTier.USER,
                requests_per_window=2,
                window_seconds=60,
                burst_multiplier=1.0,  # No burst
            )
        }
        enforcer = RateLimitEnforcer(configs=custom_config)

        # Add requests up to limit
        for i in range(2):
            allowed, _ = enforcer.check_rate_limit("user_123", RateLimitTier.USER, raise_on_failure=False)
            assert allowed is True

        # Next request should be rejected
        allowed, details = enforcer.check_rate_limit("user_123", RateLimitTier.USER, raise_on_failure=False)

        assert allowed is False
        assert details is not None
        assert details["tier"] == "user"

    def test_check_rate_limit_raises_on_failure(self):
        """Test rate limit raises exception when configured."""
        custom_config = {
            RateLimitTier.USER: RateLimitConfig(
                tier=RateLimitTier.USER,
                requests_per_window=1,
                window_seconds=60,
                burst_multiplier=1.0,
            )
        }
        enforcer = RateLimitEnforcer(configs=custom_config)

        # First request allowed
        enforcer.check_rate_limit("user_123", RateLimitTier.USER, raise_on_failure=False)

        # Second request should raise
        with pytest.raises(RateLimitError):
            enforcer.check_rate_limit("user_123", RateLimitTier.USER, raise_on_failure=True)

    def test_check_rate_limit_burst(self):
        """Test burst multiplier."""
        custom_config = {
            RateLimitTier.USER: RateLimitConfig(
                tier=RateLimitTier.USER,
                requests_per_window=10,
                window_seconds=60,
                burst_multiplier=2.0,  # Allow up to 20
            )
        }
        enforcer = RateLimitEnforcer(configs=custom_config)

        # Should allow up to 20 requests
        for i in range(20):
            allowed, _ = enforcer.check_rate_limit("user_123", RateLimitTier.USER, raise_on_failure=False)
            assert allowed is True

        # 21st should fail
        allowed, _ = enforcer.check_rate_limit("user_123", RateLimitTier.USER, raise_on_failure=False)
        assert allowed is False

    def test_check_rate_limit_disabled_tier(self):
        """Test disabled rate limit tier."""
        custom_config = {
            RateLimitTier.USER: RateLimitConfig(
                tier=RateLimitTier.USER,
                requests_per_window=1,
                window_seconds=60,
                enabled=False,  # Disabled
            )
        }
        enforcer = RateLimitEnforcer(configs=custom_config)

        # Even exceeding limit should be allowed when disabled
        for i in range(100):
            allowed, _ = enforcer.check_rate_limit("user_123", RateLimitTier.USER, raise_on_failure=False)
            assert allowed is True

    def test_check_multi_tier(self):
        """Test checking multiple tiers."""
        custom_config = {
            RateLimitTier.IP: RateLimitConfig(
                tier=RateLimitTier.IP,
                requests_per_window=5,
                window_seconds=60,
                burst_multiplier=1.0,
            ),
            RateLimitTier.USER: RateLimitConfig(
                tier=RateLimitTier.USER,
                requests_per_window=10,
                window_seconds=60,
                burst_multiplier=1.0,
            ),
        }
        enforcer = RateLimitEnforcer(configs=custom_config)

        identifiers = {RateLimitTier.IP: "192.168.1.1", RateLimitTier.USER: "user_123"}

        # First request should pass all tiers
        allowed, _ = enforcer.check_multi_tier(identifiers, raise_on_failure=False)
        assert allowed is True

    def test_check_multi_tier_partial_failure(self):
        """Test multi-tier with partial failure."""
        custom_config = {
            RateLimitTier.IP: RateLimitConfig(
                tier=RateLimitTier.IP,
                requests_per_window=1,
                window_seconds=60,
                burst_multiplier=1.0,
            ),
            RateLimitTier.USER: RateLimitConfig(
                tier=RateLimitTier.USER,
                requests_per_window=10,
                window_seconds=60,
                burst_multiplier=1.0,
            ),
        }
        enforcer = RateLimitEnforcer(configs=custom_config)

        identifiers = {RateLimitTier.IP: "192.168.1.1", RateLimitTier.USER: "user_123"}

        # Exhaust IP limit
        enforcer.check_multi_tier(identifiers, raise_on_failure=False)

        # Next call should fail on IP tier
        allowed, details = enforcer.check_multi_tier(identifiers, raise_on_failure=False)

        assert allowed is False
        assert "ip" in details

    def test_reset_state(self):
        """Test resetting state for identifier."""
        enforcer = RateLimitEnforcer()

        # Create some state
        enforcer.get_state("user_123", RateLimitTier.USER).add_request(time.time())

        # Verify state exists
        assert enforcer.get_state_for_identifier("user_123", RateLimitTier.USER) is not None

        # Reset
        enforcer.reset_state("user_123", RateLimitTier.USER)

        # Verify state is gone
        assert enforcer.get_state_for_identifier("user_123", RateLimitTier.USER) is None

    def test_clear_all(self):
        """Test clearing all state."""
        enforcer = RateLimitEnforcer()

        # Create multiple states
        enforcer.get_state("user_123", RateLimitTier.USER)
        enforcer.get_state("192.168.1.1", RateLimitTier.IP)

        # Clear all
        enforcer.clear_all()

        # Verify no state
        assert len(enforcer.state_by_identifier) == 0


class TestGlobalRateLimitHelpers:
    """Test global rate limit helper functions."""

    def teardown_method(self):
        """Reset enforcer after each test."""
        reset_rate_limit_enforcer()

    def test_get_rate_limit_enforcer_singleton(self):
        """Test enforcer is singleton."""
        enforcer1 = get_rate_limit_enforcer()
        enforcer2 = get_rate_limit_enforcer()

        assert enforcer1 is enforcer2

    def test_global_check_rate_limit(self):
        """Test global check_rate_limit helper."""
        enforcer = get_rate_limit_enforcer()
        custom_config = {
            RateLimitTier.USER: RateLimitConfig(
                tier=RateLimitTier.USER,
                requests_per_window=1,
                window_seconds=60,
                burst_multiplier=1.0,
            )
        }
        enforcer.configs = custom_config

        # First call allowed
        assert check_rate_limit("user_123", RateLimitTier.USER, raise_on_failure=False) is True

        # Second call denied
        assert check_rate_limit("user_123", RateLimitTier.USER, raise_on_failure=False) is False

    def test_global_check_multi_tier(self):
        """Test global check_multi_tier_rate_limit helper."""
        identifiers = {RateLimitTier.IP: "192.168.1.1"}

        # Should allow first request
        assert check_multi_tier_rate_limit(identifiers, raise_on_failure=False) is True

    def test_global_get_rate_limit_state(self):
        """Test global get_rate_limit_state helper."""
        enforcer = get_rate_limit_enforcer()
        enforcer.get_state("user_123", RateLimitTier.USER).add_request(time.time())

        state_dict = get_rate_limit_state("user_123", RateLimitTier.USER)

        assert state_dict is not None
        assert state_dict["identifier"] == "user_123"


class TestRateLimitIntegrationScenarios:
    """Test cross-subsystem rate limit scenarios."""

    def teardown_method(self):
        """Reset enforcer after each test."""
        reset_rate_limit_enforcer()

    def test_ip_tier_blocking(self):
        """Test IP tier rate limiting blocks requests."""
        custom_config = {
            RateLimitTier.IP: RateLimitConfig(
                tier=RateLimitTier.IP,
                requests_per_window=3,
                window_seconds=60,
                burst_multiplier=1.0,
            )
        }
        enforcer = RateLimitEnforcer(configs=custom_config)

        ip_address = "192.168.1.100"

        # First 3 should pass
        for i in range(3):
            allowed, _ = enforcer.check_rate_limit(ip_address, RateLimitTier.IP, raise_on_failure=False)
            assert allowed is True

        # 4th should fail
        allowed, details = enforcer.check_rate_limit(ip_address, RateLimitTier.IP, raise_on_failure=False)
        assert allowed is False
        assert details["requests_in_window"] == 3

    def test_per_user_isolation(self):
        """Test rate limits are isolated per user."""
        custom_config = {
            RateLimitTier.USER: RateLimitConfig(
                tier=RateLimitTier.USER,
                requests_per_window=2,
                window_seconds=60,
                burst_multiplier=1.0,
            )
        }
        enforcer = RateLimitEnforcer(configs=custom_config)

        # User 1 uses quota
        for i in range(2):
            enforcer.check_rate_limit("user_1", RateLimitTier.USER, raise_on_failure=False)

        # User 2 should still have quota
        allowed, _ = enforcer.check_rate_limit("user_2", RateLimitTier.USER, raise_on_failure=False)
        assert allowed is True

    def test_distributed_tier_handling(self):
        """Test distributed tier rate limiting."""
        custom_config = {
            RateLimitTier.DISTRIBUTED: RateLimitConfig(
                tier=RateLimitTier.DISTRIBUTED,
                requests_per_window=5,
                window_seconds=60,
                burst_multiplier=1.2,
            )
        }
        enforcer = RateLimitEnforcer(configs=custom_config)

        distributed_id = "distributed_node_1"

        # Should allow up to burst limit
        for i in range(6):  # 5 * 1.2 = 6
            allowed, _ = enforcer.check_rate_limit(distributed_id, RateLimitTier.DISTRIBUTED, raise_on_failure=False)
            assert allowed is True

        # 7th should fail
        allowed, _ = enforcer.check_rate_limit(distributed_id, RateLimitTier.DISTRIBUTED, raise_on_failure=False)
        assert allowed is False

    def test_websocket_tier_handling(self):
        """Test WebSocket tier rate limiting (messages per window)."""
        custom_config = {
            RateLimitTier.WEBSOCKET: RateLimitConfig(
                tier=RateLimitTier.WEBSOCKET,
                requests_per_window=10,
                window_seconds=60,
                burst_multiplier=1.2,
            )
        }
        enforcer = RateLimitEnforcer(configs=custom_config)

        ws_session = "ws_session_abc123"

        # Simulate up to burst limit (10 * 1.2 = 12 messages allowed)
        for i in range(12):
            allowed, _ = enforcer.check_rate_limit(ws_session, RateLimitTier.WEBSOCKET, raise_on_failure=False)
            assert allowed is True

        # 13th+ should fail
        allowed, _ = enforcer.check_rate_limit(ws_session, RateLimitTier.WEBSOCKET, raise_on_failure=False)
        assert allowed is False
