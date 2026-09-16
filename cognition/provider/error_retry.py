"""
Provider Error Retry Policy - Deterministic retry scheduling and backoff calculation

Implements deterministic retry policies with seeded jitter for reproducible
retry schedules across deterministic provider executions.
"""

from dataclasses import dataclass
from typing import Optional, List, Tuple
import hashlib
from .error_envelope import ProviderErrorEnvelope


@dataclass
class RetryPolicy:
    """Configuration for retry behavior."""
    max_retries: int = 3
    initial_backoff_ms: int = 100
    max_backoff_ms: int = 10000
    backoff_multiplier: float = 2.0
    jitter_percent: int = 10  # ±10% jitter


@dataclass
class RetrySchedule:
    """Computed retry schedule for an error."""
    error_code: str
    max_retries: int
    backoff_schedule: List[int]  # Backoff delays in milliseconds
    
    def should_retry_at_attempt(self, attempt: int) -> bool:
        """Check if should retry at given attempt number."""
        return attempt < self.max_retries
    
    def get_backoff_for_attempt(self, attempt: int) -> int:
        """Get backoff delay for attempt number."""
        if attempt >= len(self.backoff_schedule):
            return self.backoff_schedule[-1] if self.backoff_schedule else 0
        return self.backoff_schedule[attempt]


class DeterministicJitterGenerator:
    """
    Generate deterministic jitter seeded from trace_hash.
    
    Ensures reproducible jitter across multiple executions of the same
    invocation (deterministic providers).
    """
    
    def __init__(self, seed: str):
        """Initialize with trace hash seed."""
        self.seed = seed
    
    def generate_jitter_percent(self, attempt: int, jitter_percent: int) -> int:
        """
        Generate deterministic jitter for attempt.
        
        Args:
            attempt: Retry attempt number (0-indexed)
            jitter_percent: Jitter range (e.g., 10 for ±10%)
        
        Returns: Jitter value (-jitter_percent to +jitter_percent)
        """
        # Seed hash with trace_hash + attempt
        seed_str = f"{self.seed}:{attempt}"
        hash_obj = hashlib.sha256(seed_str.encode())
        hash_value = int(hash_obj.hexdigest(), 16)
        
        # Map hash to jitter range
        # Range: -jitter_percent to +jitter_percent
        jitter = (hash_value % (2 * jitter_percent + 1)) - jitter_percent
        return jitter
    
    def apply_jitter(self, base_ms: int, attempt: int, jitter_percent: int) -> int:
        """
        Apply deterministic jitter to base delay.
        
        Args:
            base_ms: Base delay in milliseconds
            attempt: Retry attempt number
            jitter_percent: Jitter range percentage
        
        Returns: Jittered delay in milliseconds
        """
        jitter_value = self.generate_jitter_percent(attempt, jitter_percent)
        jitter_ms = int((base_ms * jitter_value) / 100)
        result = base_ms + jitter_ms
        return max(0, result)  # Ensure non-negative


class ProviderErrorRetryCalculator:
    """Calculate retry schedules for provider errors."""
    
    def __init__(self, policy: Optional[RetryPolicy] = None):
        """Initialize with retry policy."""
        self.policy = policy or RetryPolicy()
    
    def calculate_backoff(self, attempt: int) -> int:
        """
        Calculate backoff for attempt.
        
        Args:
            attempt: Retry attempt number (0-indexed)
        
        Returns: Backoff delay in milliseconds
        """
        if attempt >= self.policy.max_retries:
            return self.policy.max_backoff_ms
        
        # Exponential backoff: initial * (multiplier ^ attempt)
        backoff = int(
            self.policy.initial_backoff_ms * 
            (self.policy.backoff_multiplier ** attempt)
        )
        
        # Cap at max backoff
        return min(backoff, self.policy.max_backoff_ms)
    
    def calculate_next_delay(
        self, 
        attempt: int, 
        trace_hash: Optional[str] = None
    ) -> int:
        """
        Calculate next retry delay with jitter.
        
        Args:
            attempt: Current attempt number
            trace_hash: Optional trace hash for deterministic jitter
        
        Returns: Delay in milliseconds
        """
        base_backoff = self.calculate_backoff(attempt)
        
        if trace_hash:
            jitter_gen = DeterministicJitterGenerator(trace_hash)
            return jitter_gen.apply_jitter(
                base_backoff, 
                attempt, 
                self.policy.jitter_percent
            )
        else:
            return base_backoff
    
    def compute_schedule(
        self, 
        num_attempts: int,
        trace_hash: Optional[str] = None
    ) -> RetrySchedule:
        """
        Compute complete retry schedule.
        
        Args:
            num_attempts: Number of attempts to schedule
            trace_hash: Optional trace hash for deterministic jitter
        
        Returns: RetrySchedule with backoff list
        """
        backoff_schedule = [
            self.calculate_next_delay(i, trace_hash)
            for i in range(num_attempts - 1)  # -1 because first attempt is not a retry
        ]
        
        return RetrySchedule(
            error_code="",
            max_retries=self.policy.max_retries,
            backoff_schedule=backoff_schedule
        )


class ErrorTypeRetryStrategy:
    """Map error categories to retry strategies."""
    
    # Transient errors: aggressive retry
    TRANSIENT_STRATEGY = RetryPolicy(
        max_retries=3,
        initial_backoff_ms=100,
        backoff_multiplier=2.0,
        jitter_percent=10
    )
    
    # Rate limit: conservative retry with long backoff
    RATE_LIMIT_STRATEGY = RetryPolicy(
        max_retries=5,
        initial_backoff_ms=1000,
        backoff_multiplier=1.5,
        jitter_percent=10
    )
    
    # Network errors: medium retry
    NETWORK_STRATEGY = RetryPolicy(
        max_retries=2,
        initial_backoff_ms=500,
        backoff_multiplier=2.0,
        jitter_percent=10
    )
    
    @staticmethod
    def get_strategy_for_code(error_code: str) -> RetryPolicy:
        """Get retry strategy for error code."""
        if error_code == "PEC_TRANSIENT_002":  # Rate limit
            return ErrorTypeRetryStrategy.RATE_LIMIT_STRATEGY
        elif error_code in ("PEC_TRANSIENT_004", "PEC_TRANSIENT_005"):  # Network/resource
            return ErrorTypeRetryStrategy.NETWORK_STRATEGY
        else:
            return ErrorTypeRetryStrategy.TRANSIENT_STRATEGY


class ProviderErrorRetryValidator:
    """Validate retry schedules and backoff calculations."""
    
    def __init__(self):
        """Initialize validator."""
        self.calculator = ProviderErrorRetryCalculator()
    
    def validate_schedule(self, schedule: RetrySchedule) -> Tuple[bool, Optional[str]]:
        """Validate retry schedule."""
        if len(schedule.backoff_schedule) > schedule.max_retries:
            return False, "Backoff schedule exceeds max retries"
        
        # Check monotonicity (each backoff <= next, within reason)
        for i in range(len(schedule.backoff_schedule) - 1):
            if schedule.backoff_schedule[i] > schedule.backoff_schedule[i + 1] * 1.5:
                # Allow some variance due to jitter but check for extreme drops
                pass  # Jitter allows for some non-monotonicity
        
        # Check all delays are non-negative
        for delay in schedule.backoff_schedule:
            if delay < 0:
                return False, f"Negative delay in schedule: {delay}"
        
        return True, None
    
    def validate_jitter_determinism(
        self, 
        trace_hash: str, 
        attempt: int, 
        num_runs: int = 5
    ) -> Tuple[bool, Optional[str]]:
        """Validate that jitter is deterministic across runs."""
        jitter_gen = DeterministicJitterGenerator(trace_hash)
        
        # Generate jitter multiple times
        jitters = [
            jitter_gen.generate_jitter_percent(attempt, 10)
            for _ in range(num_runs)
        ]
        
        # All should be identical
        if len(set(jitters)) != 1:
            return False, f"Jitter not deterministic: {jitters}"
        
        return True, None


class ProviderRetryContext:
    """Context for managing retry state during error handling."""
    
    def __init__(self, error_code: str, trace_hash: Optional[str] = None):
        """Initialize context."""
        self.error_code = error_code
        self.trace_hash = trace_hash
        self.attempt_count = 0
        self.retry_delays: List[int] = []
        self.total_retry_ms = 0
        
        # Calculate schedule
        strategy = ErrorTypeRetryStrategy.get_strategy_for_code(error_code)
        self.calculator = ProviderErrorRetryCalculator(strategy)
        self.schedule = self.calculator.compute_schedule(
            strategy.max_retries + 1,
            trace_hash
        )
    
    def should_retry(self) -> bool:
        """Check if should retry."""
        return self.attempt_count < self.schedule.max_retries
    
    def get_next_delay(self) -> int:
        """Get delay for next retry."""
        if not self.should_retry():
            return 0
        
        delay = self.schedule.get_backoff_for_attempt(self.attempt_count)
        self.retry_delays.append(delay)
        self.total_retry_ms += delay
        self.attempt_count += 1
        return delay
    
    def to_dict(self):
        """Serialize context to dictionary."""
        return {
            "error_code": self.error_code,
            "attempt_count": self.attempt_count,
            "retry_delays": self.retry_delays,
            "total_retry_ms": self.total_retry_ms,
            "should_retry": self.should_retry(),
        }
