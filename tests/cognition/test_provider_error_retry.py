"""
Tests for Provider Error Retry Policy

Tests retry scheduling, backoff calculation, and deterministic jitter.
"""

import pytest
from cognition.provider.error_retry import (
    RetryPolicy, RetrySchedule, DeterministicJitterGenerator,
    ProviderErrorRetryCalculator, ErrorTypeRetryStrategy,
    ProviderErrorRetryValidator, ProviderRetryContext
)


class TestRetryPolicy:
    """Test retry policy configuration."""
    
    def test_default_retry_policy(self):
        """Create default retry policy."""
        policy = RetryPolicy()
        
        assert policy.max_retries == 3
        assert policy.initial_backoff_ms == 100
        assert policy.backoff_multiplier == 2.0
        assert policy.jitter_percent == 10
    
    def test_custom_retry_policy(self):
        """Create custom retry policy."""
        policy = RetryPolicy(
            max_retries=5,
            initial_backoff_ms=500,
            backoff_multiplier=1.5,
            jitter_percent=20
        )
        
        assert policy.max_retries == 5
        assert policy.initial_backoff_ms == 500
        assert policy.backoff_multiplier == 1.5


class TestRetrySchedule:
    """Test retry schedule computation."""
    
    def test_schedule_creation(self):
        """Create retry schedule."""
        schedule = RetrySchedule(
            error_code="PEC_TRANSIENT_001",
            max_retries=3,
            backoff_schedule=[100, 200, 400]
        )
        
        assert schedule.max_retries == 3
        assert len(schedule.backoff_schedule) == 3
    
    def test_should_retry_at_attempt(self):
        """Check retry at attempt."""
        schedule = RetrySchedule(
            error_code="PEC_TRANSIENT_001",
            max_retries=3,
            backoff_schedule=[100, 200, 400]
        )
        
        assert schedule.should_retry_at_attempt(0) is True
        assert schedule.should_retry_at_attempt(1) is True
        assert schedule.should_retry_at_attempt(2) is True
        assert schedule.should_retry_at_attempt(3) is False
    
    def test_get_backoff_for_attempt(self):
        """Get backoff delay for attempt."""
        schedule = RetrySchedule(
            error_code="PEC_TRANSIENT_001",
            max_retries=3,
            backoff_schedule=[100, 200, 400]
        )
        
        assert schedule.get_backoff_for_attempt(0) == 100
        assert schedule.get_backoff_for_attempt(1) == 200
        assert schedule.get_backoff_for_attempt(2) == 400


class TestDeterministicJitterGenerator:
    """Test deterministic jitter generation."""
    
    def test_jitter_generation_is_deterministic(self):
        """Jitter generation produces same output for same input."""
        seed = "trace_hash_abc123"
        gen1 = DeterministicJitterGenerator(seed)
        gen2 = DeterministicJitterGenerator(seed)
        
        jitter1 = gen1.generate_jitter_percent(0, 10)
        jitter2 = gen2.generate_jitter_percent(0, 10)
        
        assert jitter1 == jitter2
    
    def test_jitter_within_range(self):
        """Jitter is within specified range."""
        gen = DeterministicJitterGenerator("seed")
        jitter_percent = 10
        
        for attempt in range(20):
            jitter = gen.generate_jitter_percent(attempt, jitter_percent)
            assert -jitter_percent <= jitter <= jitter_percent
    
    def test_different_attempts_produce_different_jitter(self):
        """Different attempts produce different jitter values."""
        gen = DeterministicJitterGenerator("seed")
        
        jitter_values = [
            gen.generate_jitter_percent(i, 10)
            for i in range(10)
        ]
        
        # Should have variety (not all same)
        assert len(set(jitter_values)) > 1
    
    def test_apply_jitter_to_base_delay(self):
        """Apply jitter to base delay."""
        gen = DeterministicJitterGenerator("seed")
        base_ms = 1000
        
        result = gen.apply_jitter(base_ms, 0, 10)
        
        # Result should be within 10% of base
        assert 900 <= result <= 1100
        assert result >= 0
    
    def test_jitter_application_deterministic(self):
        """Jitter application is deterministic."""
        seed = "seed"
        base_ms = 1000
        
        gen1 = DeterministicJitterGenerator(seed)
        result1 = gen1.apply_jitter(base_ms, 0, 10)
        
        gen2 = DeterministicJitterGenerator(seed)
        result2 = gen2.apply_jitter(base_ms, 0, 10)
        
        assert result1 == result2


class TestProviderErrorRetryCalculator:
    """Test retry backoff calculation."""
    
    def test_calculate_backoff_exponential(self):
        """Backoff increases exponentially."""
        calculator = ProviderErrorRetryCalculator()
        
        backoff0 = calculator.calculate_backoff(0)
        backoff1 = calculator.calculate_backoff(1)
        backoff2 = calculator.calculate_backoff(2)
        
        assert backoff0 < backoff1 < backoff2
    
    def test_calculate_backoff_respects_max(self):
        """Backoff is capped at maximum."""
        policy = RetryPolicy(
            max_retries=10,
            initial_backoff_ms=100,
            max_backoff_ms=10000,
            backoff_multiplier=10.0
        )
        calculator = ProviderErrorRetryCalculator(policy)
        
        # Very high multiplier would exceed max
        backoff_high = calculator.calculate_backoff(20)
        assert backoff_high <= policy.max_backoff_ms
    
    def test_calculate_next_delay_without_trace_hash(self):
        """Calculate delay without trace hash."""
        calculator = ProviderErrorRetryCalculator()
        
        delay = calculator.calculate_next_delay(0)
        assert delay > 0
    
    def test_calculate_next_delay_with_trace_hash(self):
        """Calculate delay with trace hash (deterministic jitter)."""
        calculator = ProviderErrorRetryCalculator()
        
        delay1 = calculator.calculate_next_delay(0, "trace_hash_123")
        delay2 = calculator.calculate_next_delay(0, "trace_hash_123")
        
        assert delay1 == delay2  # Deterministic
    
    def test_compute_schedule(self):
        """Compute full retry schedule."""
        calculator = ProviderErrorRetryCalculator()
        schedule = calculator.compute_schedule(4)
        
        assert schedule.max_retries == 3
        assert len(schedule.backoff_schedule) == 3


class TestErrorTypeRetryStrategy:
    """Test error-specific retry strategies."""
    
    def test_transient_strategy(self):
        """Transient error retry strategy."""
        strategy = ErrorTypeRetryStrategy.get_strategy_for_code("PEC_TRANSIENT_001")
        
        assert strategy.max_retries == 3
        assert strategy.initial_backoff_ms == 100
    
    def test_rate_limit_strategy(self):
        """Rate limit has longer backoff."""
        strategy = ErrorTypeRetryStrategy.get_strategy_for_code("PEC_TRANSIENT_002")
        
        assert strategy.max_retries == 5
        assert strategy.initial_backoff_ms == 1000  # Longer initial backoff
    
    def test_network_strategy(self):
        """Network error strategy."""
        strategy = ErrorTypeRetryStrategy.get_strategy_for_code("PEC_TRANSIENT_004")
        
        assert strategy.max_retries == 2
        assert strategy.initial_backoff_ms == 500


class TestProviderErrorRetryValidator:
    """Test retry schedule validation."""
    
    def test_validate_valid_schedule(self):
        """Validate correct schedule."""
        validator = ProviderErrorRetryValidator()
        schedule = RetrySchedule(
            error_code="PEC_TRANSIENT_001",
            max_retries=3,
            backoff_schedule=[100, 200, 400]
        )
        
        is_valid, error_msg = validator.validate_schedule(schedule)
        assert is_valid is True
        assert error_msg is None
    
    def test_validate_detects_negative_delay(self):
        """Validator detects negative delays."""
        validator = ProviderErrorRetryValidator()
        schedule = RetrySchedule(
            error_code="PEC_TRANSIENT_001",
            max_retries=3,
            backoff_schedule=[100, -200, 400]
        )
        
        is_valid, error_msg = validator.validate_schedule(schedule)
        assert is_valid is False
        assert "negative" in error_msg.lower()
    
    def test_validate_jitter_determinism(self):
        """Validate jitter is deterministic."""
        validator = ProviderErrorRetryValidator()
        is_valid, error_msg = validator.validate_jitter_determinism(
            "trace_hash_123", 0, num_runs=5
        )
        
        assert is_valid is True
        assert error_msg is None


class TestProviderRetryContext:
    """Test retry context management."""
    
    def test_context_creation(self):
        """Create retry context."""
        context = ProviderRetryContext("PEC_TRANSIENT_001", "trace_hash")
        
        assert context.error_code == "PEC_TRANSIENT_001"
        assert context.attempt_count == 0
        assert context.should_retry() is True
    
    def test_should_retry_respects_limit(self):
        """Context respects max retry limit."""
        context = ProviderRetryContext("PEC_TRANSIENT_001")
        
        for _ in range(3):
            assert context.should_retry() is True
            context.get_next_delay()
        
        assert context.should_retry() is False
    
    def test_get_next_delay(self):
        """Get delay for next retry."""
        context = ProviderRetryContext("PEC_TRANSIENT_001")
        
        delay1 = context.get_next_delay()
        assert delay1 > 0
        assert context.attempt_count == 1
        
        delay2 = context.get_next_delay()
        assert delay2 > 0
        assert context.attempt_count == 2
    
    def test_context_to_dict(self):
        """Serialize context to dict."""
        context = ProviderRetryContext("PEC_TRANSIENT_001")
        context.get_next_delay()
        context.get_next_delay()
        
        result = context.to_dict()
        assert result["error_code"] == "PEC_TRANSIENT_001"
        assert result["attempt_count"] == 2
        assert len(result["retry_delays"]) == 2
        assert result["total_retry_ms"] > 0


class TestDeterministicRetrySchedule:
    """Test deterministic retry scheduling."""
    
    def test_schedule_reproducibility(self):
        """Retry schedule is reproducible with same seed."""
        calculator1 = ProviderErrorRetryCalculator()
        schedule1 = calculator1.compute_schedule(3, "seed_123")
        
        calculator2 = ProviderErrorRetryCalculator()
        schedule2 = calculator2.compute_schedule(3, "seed_123")
        
        assert schedule1.backoff_schedule == schedule2.backoff_schedule
    
    def test_schedule_varies_with_different_seed(self):
        """Schedule varies with different seed."""
        calculator = ProviderErrorRetryCalculator()
        
        schedule1 = calculator.compute_schedule(3, "seed_123")
        schedule2 = calculator.compute_schedule(3, "seed_456")
        
        # Due to jitter, schedules should differ
        assert schedule1.backoff_schedule != schedule2.backoff_schedule
    
    def test_schedule_monotonic_trend(self):
        """Schedule generally increases despite jitter."""
        calculator = ProviderErrorRetryCalculator()
        schedule = calculator.compute_schedule(5, "seed_123")
        
        # First should be less than last on average
        assert schedule.backoff_schedule[0] <= schedule.backoff_schedule[-1]
