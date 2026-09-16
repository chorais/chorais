"""Unified rate limit enforcement across backend, Presence, and distributed subsystems (CEIT-2.8.4.8 STEP 4).

Implements 6-tier rate limiting: IP, SESSION, USER, PLUGIN, WEBSOCKET, DISTRIBUTED.
Uses sliding window algorithm with per-tier configurable limits.
Integrates with SecurityEnvelopeRequest for deterministic enforcement.
"""

import logging
import time
from dataclasses import dataclass, field
from enum import Enum
from typing import Dict, Optional, Tuple
from datetime import datetime, timezone

logger = logging.getLogger(__name__)


class RateLimitTier(Enum):
    """Rate limit tier (6-tier hierarchy)."""

    IP = "ip"
    SESSION = "session"
    USER = "user"
    PLUGIN = "plugin"
    WEBSOCKET = "websocket"
    DISTRIBUTED = "distributed"

    @classmethod
    def from_string(cls, value: str) -> Optional["RateLimitTier"]:
        """Convert string to RateLimitTier."""
        if not value:
            return None
        try:
            return cls(value.lower())
        except ValueError:
            return None


@dataclass(frozen=True)
class RateLimitConfig:
    """Rate limit configuration for a tier."""

    tier: RateLimitTier
    requests_per_window: int  # Max requests in time window
    window_seconds: int  # Time window in seconds
    burst_multiplier: float = 1.5  # Allow burst up to N × normal limit
    enabled: bool = True

    def max_burst(self) -> int:
        """Calculate max burst allowed."""
        return int(self.requests_per_window * self.burst_multiplier)


# Default rate limit configs per tier
DEFAULT_RATE_LIMIT_CONFIGS: Dict[RateLimitTier, RateLimitConfig] = {
    RateLimitTier.IP: RateLimitConfig(
        tier=RateLimitTier.IP,
        requests_per_window=1000,
        window_seconds=60,
        burst_multiplier=1.2,
    ),
    RateLimitTier.SESSION: RateLimitConfig(
        tier=RateLimitTier.SESSION,
        requests_per_window=500,
        window_seconds=60,
        burst_multiplier=1.3,
    ),
    RateLimitTier.USER: RateLimitConfig(
        tier=RateLimitTier.USER,
        requests_per_window=200,
        window_seconds=60,
        burst_multiplier=1.4,
    ),
    RateLimitTier.PLUGIN: RateLimitConfig(
        tier=RateLimitTier.PLUGIN,
        requests_per_window=100,
        window_seconds=60,
        burst_multiplier=1.5,
    ),
    RateLimitTier.WEBSOCKET: RateLimitConfig(
        tier=RateLimitTier.WEBSOCKET,
        requests_per_window=500,
        window_seconds=60,
        burst_multiplier=1.2,
    ),
    RateLimitTier.DISTRIBUTED: RateLimitConfig(
        tier=RateLimitTier.DISTRIBUTED,
        requests_per_window=300,
        window_seconds=60,
        burst_multiplier=1.3,
    ),
}


@dataclass
class RateLimitState:
    """Tracks rate limit state for an identifier (IP, session, user, etc.)."""

    identifier: str
    tier: RateLimitTier
    request_timestamps: list = field(default_factory=list)  # Sliding window
    window_start: float = field(default_factory=time.time)
    total_requests: int = 0  # Cumulative counter
    rejected_count: int = 0
    last_reset: float = field(default_factory=time.time)

    def requests_in_window(self, current_time: float, window_seconds: int) -> int:
        """Count requests in sliding window."""
        cutoff_time = current_time - window_seconds
        # Remove old timestamps
        self.request_timestamps = [ts for ts in self.request_timestamps if ts > cutoff_time]
        return len(self.request_timestamps)

    def add_request(self, current_time: float) -> None:
        """Record a request."""
        self.request_timestamps.append(current_time)
        self.total_requests += 1

    def reject_request(self) -> None:
        """Record a rejected request."""
        self.rejected_count += 1

    def to_dict(self) -> Dict:
        """Serialize to dict."""
        return {
            "identifier": self.identifier,
            "tier": self.tier.value,
            "request_count": self.total_requests,
            "rejected_count": self.rejected_count,
            "requests_in_current_window": len(self.request_timestamps),
            "last_reset": self.last_reset,
        }


class RateLimitEnforcer:
    """Centralized rate limit enforcement engine."""

    def __init__(self, configs: Optional[Dict[RateLimitTier, RateLimitConfig]] = None):
        """Initialize enforcer with configs."""
        self.configs = configs or DEFAULT_RATE_LIMIT_CONFIGS
        self.state_by_identifier: Dict[str, RateLimitState] = {}

    def get_state(self, identifier: str, tier: RateLimitTier) -> RateLimitState:
        """Get or create state for identifier."""
        key = f"{tier.value}:{identifier}"
        if key not in self.state_by_identifier:
            self.state_by_identifier[key] = RateLimitState(identifier=identifier, tier=tier)
        return self.state_by_identifier[key]

    def check_rate_limit(
        self,
        identifier: str,
        tier: RateLimitTier,
        raise_on_failure: bool = True,
    ) -> Tuple[bool, Optional[Dict]]:
        """Check if request is allowed.

        Returns (allowed, details_dict).
        If allowed=False and raise_on_failure=True, raises RateLimitError.
        """
        if tier not in self.configs:
            logger.warning(f"Unknown rate limit tier: {tier}")
            return (True, None)

        config = self.configs[tier]
        if not config.enabled:
            return (True, None)

        current_time = time.time()
        state = self.get_state(identifier, tier)

        # Count requests in current window
        requests_in_window = state.requests_in_window(current_time, config.window_seconds)

        # Check if under limit (with burst allowance)
        allowed = requests_in_window < config.max_burst()

        if allowed:
            state.add_request(current_time)
            logger.debug(
                f"Rate limit OK: {tier.value} {identifier} "
                f"({requests_in_window + 1}/{config.requests_per_window})"
            )
            return (True, None)

        # Rate limit exceeded
        state.reject_request()
        details = {
            "tier": tier.value,
            "identifier": identifier,
            "requests_in_window": requests_in_window,
            "limit": config.requests_per_window,
            "burst_limit": config.max_burst(),
            "window_seconds": config.window_seconds,
            "rejected_count": state.rejected_count,
        }

        if raise_on_failure:
            raise RateLimitError(
                f"Rate limit exceeded for {tier.value} {identifier}: "
                f"{requests_in_window}/{config.max_burst()}"
            )

        return (False, details)

    def check_multi_tier(
        self,
        identifiers: Dict[RateLimitTier, str],
        raise_on_failure: bool = True,
    ) -> Tuple[bool, Optional[Dict]]:
        """Check rate limits across multiple tiers.

        identifiers: {RateLimitTier.IP: "192.168.1.1", RateLimitTier.USER: "user_123", ...}
        Returns (all_allowed, failure_details_dict_or_none).
        """
        failures = {}

        for tier, identifier in identifiers.items():
            allowed, details = self.check_rate_limit(identifier, tier, raise_on_failure=False)
            if not allowed:
                failures[tier.value] = details

        if failures:
            if raise_on_failure:
                raise RateLimitError(f"Multi-tier rate limit exceeded: {failures}")
            return (False, failures)

        return (True, None)

    def get_state_for_identifier(self, identifier: str, tier: RateLimitTier) -> Optional[Dict]:
        """Get current state for identifier."""
        key = f"{tier.value}:{identifier}"
        if key in self.state_by_identifier:
            return self.state_by_identifier[key].to_dict()
        return None

    def reset_state(self, identifier: str, tier: RateLimitTier) -> None:
        """Reset state for identifier (e.g., after ban expires)."""
        key = f"{tier.value}:{identifier}"
        if key in self.state_by_identifier:
            del self.state_by_identifier[key]
            logger.info(f"Reset rate limit state: {tier.value} {identifier}")

    def clear_all(self) -> None:
        """Clear all state (for testing)."""
        self.state_by_identifier.clear()


class RateLimitError(Exception):
    """Raised when rate limit is exceeded."""

    pass


# Global singleton
_global_enforcer: Optional[RateLimitEnforcer] = None


def get_rate_limit_enforcer() -> RateLimitEnforcer:
    """Get or create global enforcer."""
    global _global_enforcer
    if _global_enforcer is None:
        _global_enforcer = RateLimitEnforcer()
    return _global_enforcer


def reset_rate_limit_enforcer() -> None:
    """Reset global enforcer (for testing)."""
    global _global_enforcer
    _global_enforcer = None


# Global helper functions
def check_rate_limit(
    identifier: str,
    tier: RateLimitTier,
    raise_on_failure: bool = True,
) -> bool:
    """Global helper: check rate limit."""
    enforcer = get_rate_limit_enforcer()
    allowed, _ = enforcer.check_rate_limit(identifier, tier, raise_on_failure)
    return allowed


def check_multi_tier_rate_limit(
    identifiers: Dict[RateLimitTier, str],
    raise_on_failure: bool = True,
) -> bool:
    """Global helper: check multi-tier rate limits."""
    enforcer = get_rate_limit_enforcer()
    allowed, _ = enforcer.check_multi_tier(identifiers, raise_on_failure)
    return allowed


def get_rate_limit_state(identifier: str, tier: RateLimitTier) -> Optional[Dict]:
    """Global helper: get rate limit state."""
    enforcer = get_rate_limit_enforcer()
    return enforcer.get_state_for_identifier(identifier, tier)
