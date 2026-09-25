"""Rate limiting implementation for Chorais Web API (CEIT-2.8.4.7)."""

import time
import hashlib
import json
from typing import Dict, Tuple, Optional
from dataclasses import dataclass, field
from collections import defaultdict
import asyncio
import logging

logger = logging.getLogger(__name__)


@dataclass
class RateLimitConfig:
    """Rate limiting configuration."""
    # Global limits
    requests_per_minute: int = 120
    burst_size: int = 30
    window_seconds: int = 60
    enabled: bool = True
    
    # Per-type limits
    requests_per_minute_session: int = 180  # Sessions allowed higher rate
    requests_per_minute_user: int = 150     # Per-user limits
    requests_per_minute_plugin: int = 100   # Plugin-specific limits
    websocket_messages_per_minute: int = 600  # WebSocket message rate


@dataclass
class TokenBucket:
    """Token bucket for rate limiting."""
    capacity: float  # Max tokens
    tokens: float = field(default_factory=lambda: 0)  # Current tokens
    refill_rate: float = field(default_factory=lambda: 0)  # Tokens per second
    last_refill: float = field(default_factory=time.time)

    def refill(self) -> None:
        """Add tokens based on elapsed time."""
        now = time.time()
        elapsed = now - self.last_refill
        self.tokens = min(self.capacity, self.tokens + elapsed * self.refill_rate)
        self.last_refill = now

    def try_consume(self, tokens: int = 1) -> bool:
        """Attempt to consume tokens."""
        self.refill()
        if self.tokens >= tokens:
            self.tokens -= tokens
            return True
        return False

    def get_remaining(self) -> float:
        """Get remaining tokens."""
        self.refill()
        return self.tokens


class RateLimiter:
    """Rate limiter for API endpoints with multi-tier support."""

    def __init__(self, config: RateLimitConfig):
        """Initialize rate limiter."""
        self.config = config
        # Different buckets for different rate limit types
        self.ip_buckets: Dict[str, TokenBucket] = {}           # Per-IP
        self.session_buckets: Dict[str, TokenBucket] = {}      # Per-session
        self.user_buckets: Dict[str, TokenBucket] = {}         # Per-user
        self.plugin_buckets: Dict[str, TokenBucket] = {}       # Per-plugin
        self.ws_buckets: Dict[str, TokenBucket] = {}           # Per WebSocket connection
        
        self.lock = asyncio.Lock()
        self.audit_logger = None  # Set by middleware
        
        # Store last violation for audit logging
        self.last_violations: Dict[str, float] = defaultdict(float)

    async def check_ip_limit(self, ip: str) -> Tuple[bool, Dict]:
        """Check per-IP rate limit."""
        return await self._check_limit(
            key=ip,
            bucket_dict=self.ip_buckets,
            limit_per_minute=self.config.requests_per_minute,
            burst_size=self.config.burst_size,
            limit_type="ip"
        )

    async def check_session_limit(self, session_id: str) -> Tuple[bool, Dict]:
        """Check per-session rate limit."""
        return await self._check_limit(
            key=session_id,
            bucket_dict=self.session_buckets,
            limit_per_minute=self.config.requests_per_minute_session,
            burst_size=int(self.config.burst_size * 1.5),
            limit_type="session"
        )

    async def check_user_limit(self, user_id: str) -> Tuple[bool, Dict]:
        """Check per-user rate limit."""
        return await self._check_limit(
            key=user_id,
            bucket_dict=self.user_buckets,
            limit_per_minute=self.config.requests_per_minute_user,
            burst_size=int(self.config.burst_size * 1.2),
            limit_type="user"
        )

    async def check_plugin_limit(self, plugin_name: str) -> Tuple[bool, Dict]:
        """Check plugin-specific rate limit."""
        return await self._check_limit(
            key=plugin_name,
            bucket_dict=self.plugin_buckets,
            limit_per_minute=self.config.requests_per_minute_plugin,
            burst_size=int(self.config.burst_size * 0.8),
            limit_type="plugin"
        )

    async def check_websocket_limit(self, connection_id: str) -> Tuple[bool, Dict]:
        """Check WebSocket message rate limit."""
        return await self._check_limit(
            key=connection_id,
            bucket_dict=self.ws_buckets,
            limit_per_minute=self.config.websocket_messages_per_minute,
            burst_size=100,  # Higher burst for WS messages
            limit_type="websocket"
        )

    async def _check_limit(
        self,
        key: str,
        bucket_dict: Dict,
        limit_per_minute: int,
        burst_size: int,
        limit_type: str = "ip"
    ) -> Tuple[bool, Dict]:
        """Generic rate limit check."""
        if not self.config.enabled:
            return True, {}

        async with self.lock:
            if key not in bucket_dict:
                bucket_dict[key] = TokenBucket(
                    capacity=burst_size,
                    tokens=burst_size,
                    refill_rate=limit_per_minute / 60.0,
                )

            bucket = bucket_dict[key]
            allowed = bucket.try_consume()
            
            remaining = int(bucket.get_remaining())
            reset_after = max(1, int(bucket.capacity / (limit_per_minute / 60.0)))

            info = {
                "allowed": allowed,
                "limit": limit_per_minute,
                "remaining": max(0, remaining),
                "reset_after": reset_after,
                "limit_type": limit_type,
            }

            if not allowed:
                # Log violation if not logged recently (prevent spam)
                now = time.time()
                violation_key = f"{limit_type}:{key}"
                if now - self.last_violations[violation_key] > 5:  # Log once per 5s per key
                    logger.warning(f"Rate limit exceeded ({limit_type}): {key}")
                    self.last_violations[violation_key] = now

            return allowed, info

    async def is_allowed(self, key: str) -> Tuple[bool, Dict[str, any]]:
        """Check if request is allowed for key (IP or session). Backward compatible."""
        return await self.check_ip_limit(key)

    def get_status(self, key: str, limit_type: str = "ip") -> Dict[str, any]:
        """Get current rate limit status for key."""
        if limit_type == "session":
            bucket_dict = self.session_buckets
            limit_per_minute = self.config.requests_per_minute_session
        elif limit_type == "user":
            bucket_dict = self.user_buckets
            limit_per_minute = self.config.requests_per_minute_user
        elif limit_type == "plugin":
            bucket_dict = self.plugin_buckets
            limit_per_minute = self.config.requests_per_minute_plugin
        elif limit_type == "websocket":
            bucket_dict = self.ws_buckets
            limit_per_minute = self.config.websocket_messages_per_minute
        else:
            bucket_dict = self.ip_buckets
            limit_per_minute = self.config.requests_per_minute

        if key not in bucket_dict:
            return {
                "limit": limit_per_minute,
                "remaining": limit_per_minute,
                "reset_after": 0,
                "limit_type": limit_type,
            }

        bucket = bucket_dict[key]
        return {
            "limit": limit_per_minute,
            "remaining": max(0, int(bucket.get_remaining())),
            "reset_after": max(0, int(bucket.capacity / (limit_per_minute / 60.0))),
            "limit_type": limit_type,
        }

    async def cleanup_expired(self, max_age_seconds: int = 3600) -> None:
        """Remove old bucket entries (older than max_age)."""
        async with self.lock:
            now = time.time()
            
            for bucket_dict in [self.ip_buckets, self.session_buckets, self.user_buckets, self.plugin_buckets, self.ws_buckets]:
                expired = [
                    key for key, bucket in bucket_dict.items()
                    if now - bucket.last_refill > max_age_seconds
                ]
                for key in expired:
                    del bucket_dict[key]
                
                if expired:
                    logger.info(f"Cleaned up {len(expired)} expired rate limit buckets")

    def get_rate_limit_error(self, reset_after: int) -> Dict:
        """Get deterministic JSON error payload."""
        return {
            "error": "rate_limit_exceeded",
            "retry_after": reset_after,
        }


# Global instance
_rate_limiter: RateLimiter = None


def get_rate_limiter(config: RateLimitConfig = None) -> RateLimiter:
    """Get or create global rate limiter instance."""
    global _rate_limiter
    if _rate_limiter is None:
        _rate_limiter = RateLimiter(config or RateLimitConfig())
    return _rate_limiter


async def reset_rate_limiter() -> None:
    """Reset rate limiter (for testing)."""
    global _rate_limiter
    # Null the singleton so the next get_rate_limiter() call honors a new
    # config; the previous implementation cleared a non-existent ``buckets``
    # attribute and left the stale instance in place.
    _rate_limiter = None
