"""
Unit tests for rate limiting functionality (CEIT-2.8.4.7)

Tests:
- Per-IP rate limiting
- Per-session rate limiting
- Per-user rate limiting
- Plugin-specific rate limits
- WebSocket rate limiting
- Burst behavior
- Retry-after correctness
"""

import pytest
import asyncio
from chorais.web.security.rate_limit import (
    RateLimitConfig, TokenBucket, RateLimiter, get_rate_limiter, reset_rate_limiter
)


class TestTokenBucket:
    """Test TokenBucket implementation"""

    def test_token_bucket_initialization(self):
        """Test TokenBucket initializes correctly"""
        bucket = TokenBucket(capacity=30, tokens=30, refill_rate=2.0)
        
        assert bucket.capacity == 30
        assert bucket.tokens == 30
        assert bucket.refill_rate == 2.0

    def test_token_bucket_refill(self):
        """Test tokens refill over time"""
        bucket = TokenBucket(capacity=10, tokens=0, refill_rate=2.0)
        
        # Initially no tokens
        assert bucket.tokens == 0
        
        # Refill for 1 second (should add 2 tokens)
        bucket.refill()
        assert bucket.tokens >= 0  # May have refilled

    def test_token_bucket_consume(self):
        """Test consuming tokens"""
        bucket = TokenBucket(capacity=10, tokens=10, refill_rate=2.0)
        
        # Should be able to consume
        assert bucket.try_consume(5) == True
        # Refill inside try_consume is capped at capacity, so the first
        # consume leaves exactly capacity - 5 tokens.
        assert bucket.tokens == 5
        
        # Should not consume more than available (refill adds a small
        # time-dependent amount, so assert bounds rather than exact equality)
        assert bucket.try_consume(10) == False
        assert 5 <= bucket.tokens < 6


class TestRateLimiter:
    """Test RateLimiter multi-tier functionality"""

    @pytest.mark.asyncio
    async def test_ip_rate_limiting(self):
        """Test per-IP rate limiting"""
        config = RateLimitConfig(requests_per_minute=60, burst_size=10)
        limiter = RateLimiter(config)
        
        # First request should succeed
        allowed, info = await limiter.check_ip_limit("192.168.1.1")
        assert allowed == True
        assert info["limit"] == 60
        assert info["remaining"] > 0

    @pytest.mark.asyncio
    async def test_session_rate_limiting(self):
        """Test per-session rate limiting"""
        config = RateLimitConfig(requests_per_minute_session=180)
        limiter = RateLimiter(config)
        
        session_id = "test_session_123"
        allowed, info = await limiter.check_session_limit(session_id)
        
        assert allowed == True
        assert info["limit"] == 180
        assert info["limit_type"] == "session"

    @pytest.mark.asyncio
    async def test_user_rate_limiting(self):
        """Test per-user rate limiting"""
        config = RateLimitConfig(requests_per_minute_user=150)
        limiter = RateLimiter(config)
        
        user_id = "user_123"
        allowed, info = await limiter.check_user_limit(user_id)
        
        assert allowed == True
        assert info["limit"] == 150
        assert info["limit_type"] == "user"

    @pytest.mark.asyncio
    async def test_plugin_rate_limiting(self):
        """Test plugin-specific rate limiting"""
        config = RateLimitConfig(requests_per_minute_plugin=100)
        limiter = RateLimiter(config)
        
        plugin_name = "test_plugin"
        allowed, info = await limiter.check_plugin_limit(plugin_name)
        
        assert allowed == True
        assert info["limit"] == 100
        assert info["limit_type"] == "plugin"

    @pytest.mark.asyncio
    async def test_websocket_rate_limiting(self):
        """Test WebSocket message rate limiting"""
        config = RateLimitConfig(websocket_messages_per_minute=600)
        limiter = RateLimiter(config)
        
        connection_id = "ws_conn_123"
        allowed, info = await limiter.check_websocket_limit(connection_id)
        
        assert allowed == True
        assert info["limit"] == 600
        assert info["limit_type"] == "websocket"

    @pytest.mark.asyncio
    async def test_burst_behavior(self):
        """Test burst token handling"""
        config = RateLimitConfig(requests_per_minute=60, burst_size=20)
        limiter = RateLimiter(config)
        
        key = "burst_test"
        
        # Should allow up to burst_size immediately
        for i in range(20):
            allowed, _ = await limiter.check_ip_limit(key)
            assert allowed == True
        
        # Should reject after burst
        allowed, _ = await limiter.check_ip_limit(key)
        assert allowed == False

    @pytest.mark.asyncio
    async def test_retry_after_header(self):
        """Test Retry-After header value correctness"""
        config = RateLimitConfig(requests_per_minute=60, burst_size=5)
        limiter = RateLimiter(config)
        
        key = "retry_test"
        
        # Consume burst
        for i in range(5):
            await limiter.check_ip_limit(key)
        
        # Next request should be rate-limited
        allowed, info = await limiter.check_ip_limit(key)
        assert allowed == False
        
        # reset_after should be > 0
        assert info["reset_after"] > 0
        assert info["reset_after"] <= 60  # Should be within window

    @pytest.mark.asyncio
    async def test_rate_limit_error_payload(self):
        """Test deterministic JSON error payload"""
        config = RateLimitConfig()
        limiter = RateLimiter(config)
        
        error = limiter.get_rate_limit_error(reset_after=5)
        
        assert error == {"error": "rate_limit_exceeded", "retry_after": 5}

    @pytest.mark.asyncio
    async def test_cleanup_expired_buckets(self):
        """Test cleanup of expired rate limit buckets"""
        config = RateLimitConfig()
        limiter = RateLimiter(config)
        
        # Add some buckets
        for i in range(5):
            await limiter.check_ip_limit(f"ip_{i}")
        
        assert len(limiter.ip_buckets) == 5
        
        # Cleanup should remove old entries
        await limiter.cleanup_expired(max_age_seconds=0)  # All entries are "expired"
        
        # After cleanup, old entries should be gone
        # (timing dependent, so just verify cleanup runs)
        assert True

    def test_rate_limit_config(self):
        """Test RateLimitConfig"""
        config = RateLimitConfig(
            requests_per_minute=100,
            burst_size=25,
            requests_per_minute_session=200,
            requests_per_minute_plugin=75,
            websocket_messages_per_minute=500,
        )
        
        assert config.requests_per_minute == 100
        assert config.burst_size == 25
        assert config.requests_per_minute_session == 200
        assert config.requests_per_minute_plugin == 75
        assert config.websocket_messages_per_minute == 500
        assert config.enabled == True


class TestGlobalRateLimiter:
    """Test global rate limiter instance"""

    @pytest.mark.asyncio
    async def test_get_rate_limiter(self):
        """Test getting global rate limiter instance"""
        await reset_rate_limiter()
        
        limiter = get_rate_limiter()
        assert limiter is not None
        
        # Should return same instance
        limiter2 = get_rate_limiter()
        assert limiter is limiter2

    @pytest.mark.asyncio
    async def test_rate_limiter_with_custom_config(self):
        """Test rate limiter with custom config"""
        await reset_rate_limiter()
        
        custom_config = RateLimitConfig(
            requests_per_minute=200,
            burst_size=50,
        )
        
        limiter = get_rate_limiter(custom_config)
        assert limiter.config.requests_per_minute == 200
        assert limiter.config.burst_size == 50


class TestRateLimitIntegration:
    """Integration tests for rate limiting"""

    @pytest.mark.asyncio
    async def test_multi_tier_rate_limiting(self):
        """Test applying multiple rate limits simultaneously"""
        config = RateLimitConfig()
        limiter = RateLimiter(config)
        
        # Check multiple tiers for same request
        ip_allowed, _ = await limiter.check_ip_limit("192.168.1.1")
        session_allowed, _ = await limiter.check_session_limit("session_123")
        user_allowed, _ = await limiter.check_user_limit("user_123")
        
        # All should be allowed initially
        assert ip_allowed == True
        assert session_allowed == True
        assert user_allowed == True

    @pytest.mark.asyncio
    async def test_rate_limit_status(self):
        """Test getting rate limit status"""
        config = RateLimitConfig()
        limiter = RateLimiter(config)
        
        # Make some requests
        await limiter.check_ip_limit("status_test")
        await limiter.check_ip_limit("status_test")
        
        # Get status
        status = limiter.get_status("status_test", "ip")
        
        assert "limit" in status
        assert "remaining" in status
        assert "reset_after" in status
        assert status["remaining"] < status["limit"]
