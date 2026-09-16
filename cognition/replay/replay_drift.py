"""
RDBC 1.0: Replay Determinism Boundaries Contract - Replay Drift Module

Detects drift in latency, token usage, safety level, memory extraction, and tool results.
"""

from dataclasses import dataclass
from enum import Enum
from typing import Optional, Tuple, List, Dict, Any


class DriftErrorCode(Enum):
    """Drift detection error codes."""
    LATENCY_DRIFT = "RDBC_DRIFT_001"
    TOKEN_USAGE_DRIFT = "RDBC_DRIFT_002"
    SAFETY_MEMORY_TOOL_DRIFT = "RDBC_DRIFT_003"


class DriftType(Enum):
    """Types of drift that can be detected."""
    LATENCY = "latency"
    TOKEN_USAGE = "token_usage"
    SAFETY_LEVEL = "safety_level"
    MEMORY_EXTRACTION = "memory_extraction"
    TOOL_RESULT = "tool_result"


@dataclass
class DriftMetric:
    """Single drift metric."""
    drift_type: DriftType
    original_value: float
    replay_value: float
    variance_threshold: float = 0.1  # 10% default threshold
    
    def compute_variance(self) -> float:
        """Compute variance as percentage."""
        if self.original_value == 0:
            return 0.0 if self.replay_value == 0 else 100.0
        
        variance = abs(self.replay_value - self.original_value) / abs(self.original_value)
        return variance
    
    def exceeds_threshold(self) -> bool:
        """Check if variance exceeds threshold."""
        return self.compute_variance() > self.variance_threshold
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "drift_type": self.drift_type.value,
            "original_value": self.original_value,
            "replay_value": self.replay_value,
            "variance_percent": self.compute_variance() * 100,
            "exceeded_threshold": self.exceeds_threshold()
        }


class LatencyDriftDetector:
    """Detects latency drift."""
    
    @staticmethod
    def detect_latency_drift(
        original_latency_ms: float,
        replay_latency_ms: float,
        threshold_percent: float = 10.0
    ) -> Tuple[bool, Optional[str]]:
        """
        Detect latency drift.
        Returns (has_drift, error_code).
        Threshold default: 10% variance.
        """
        if original_latency_ms <= 0 or replay_latency_ms <= 0:
            return False, None
        
        variance = abs(replay_latency_ms - original_latency_ms) / original_latency_ms
        threshold = threshold_percent / 100.0
        
        if variance > threshold:
            return True, DriftErrorCode.LATENCY_DRIFT.value
        
        return False, None
    
    @staticmethod
    def compute_latency_variance(
        original_latency_ms: float,
        replay_latency_ms: float
    ) -> float:
        """Compute latency variance as percentage."""
        if original_latency_ms <= 0:
            return 0.0
        
        variance = abs(replay_latency_ms - original_latency_ms) / original_latency_ms
        return variance * 100


class TokenUsageDriftDetector:
    """Detects token usage drift."""
    
    @staticmethod
    def detect_token_usage_drift(
        original_tokens: int,
        replay_tokens: int,
        threshold_percent: float = 10.0
    ) -> Tuple[bool, Optional[str]]:
        """
        Detect token usage drift.
        Returns (has_drift, error_code).
        Threshold default: 10% variance.
        """
        if original_tokens <= 0:
            return False, None
        
        variance = abs(replay_tokens - original_tokens) / original_tokens
        threshold = threshold_percent / 100.0
        
        if variance > threshold:
            return True, DriftErrorCode.TOKEN_USAGE_DRIFT.value
        
        return False, None
    
    @staticmethod
    def compute_token_variance(
        original_tokens: int,
        replay_tokens: int
    ) -> float:
        """Compute token variance as percentage."""
        if original_tokens <= 0:
            return 0.0
        
        variance = abs(replay_tokens - original_tokens) / original_tokens
        return variance * 100


class SafetyMemoryToolDriftDetector:
    """Detects drift in safety level, memory extraction, and tool results."""
    
    @staticmethod
    def detect_safety_level_drift(
        original_safety_level: int,
        replay_safety_level: int
    ) -> Tuple[bool, Optional[str]]:
        """
        Detect safety level drift (any change is drift).
        Returns (has_drift, error_code).
        """
        if original_safety_level != replay_safety_level:
            return True, DriftErrorCode.SAFETY_MEMORY_TOOL_DRIFT.value
        
        return False, None
    
    @staticmethod
    def detect_memory_extraction_drift(
        original_memory_count: int,
        replay_memory_count: int
    ) -> Tuple[bool, Optional[str]]:
        """
        Detect memory extraction drift (any count change is drift).
        Returns (has_drift, error_code).
        """
        if original_memory_count != replay_memory_count:
            return True, DriftErrorCode.SAFETY_MEMORY_TOOL_DRIFT.value
        
        return False, None
    
    @staticmethod
    def detect_tool_result_drift(
        original_tool_status: str,
        replay_tool_status: str
    ) -> Tuple[bool, Optional[str]]:
        """
        Detect tool result drift (status mismatch is drift).
        Returns (has_drift, error_code).
        """
        if original_tool_status != replay_tool_status:
            return True, DriftErrorCode.SAFETY_MEMORY_TOOL_DRIFT.value
        
        return False, None


class ComprehensiveDriftDetector:
    """Comprehensive drift detection across all dimensions."""
    
    @staticmethod
    def detect_all_drift(
        original_latency_ms: Optional[float] = None,
        replay_latency_ms: Optional[float] = None,
        original_tokens: Optional[int] = None,
        replay_tokens: Optional[int] = None,
        original_safety_level: Optional[int] = None,
        replay_safety_level: Optional[int] = None,
        original_memory_count: Optional[int] = None,
        replay_memory_count: Optional[int] = None,
        original_tool_status: Optional[str] = None,
        replay_tool_status: Optional[str] = None,
        latency_threshold_percent: float = 10.0,
        token_threshold_percent: float = 10.0
    ) -> Tuple[bool, List[str], float]:
        """
        Detect all types of drift.
        Returns (has_any_drift, error_codes_list, combined_variance).
        """
        error_codes = []
        drift_metrics = []
        
        # Check latency drift
        if original_latency_ms is not None and replay_latency_ms is not None:
            has_drift, error_code = LatencyDriftDetector.detect_latency_drift(
                original_latency_ms, replay_latency_ms, latency_threshold_percent
            )
            if has_drift:
                error_codes.append(error_code)
            variance = LatencyDriftDetector.compute_latency_variance(
                original_latency_ms, replay_latency_ms
            )
            drift_metrics.append(variance)
        
        # Check token usage drift
        if original_tokens is not None and replay_tokens is not None:
            has_drift, error_code = TokenUsageDriftDetector.detect_token_usage_drift(
                original_tokens, replay_tokens, token_threshold_percent
            )
            if has_drift:
                error_codes.append(error_code)
            variance = TokenUsageDriftDetector.compute_token_variance(
                original_tokens, replay_tokens
            )
            drift_metrics.append(variance)
        
        # Check safety/memory/tool drift
        if original_safety_level is not None and replay_safety_level is not None:
            has_drift, error_code = SafetyMemoryToolDriftDetector.detect_safety_level_drift(
                original_safety_level, replay_safety_level
            )
            if has_drift:
                error_codes.append(error_code)
        
        if original_memory_count is not None and replay_memory_count is not None:
            has_drift, error_code = SafetyMemoryToolDriftDetector.detect_memory_extraction_drift(
                original_memory_count, replay_memory_count
            )
            if has_drift:
                error_codes.append(error_code)
        
        if original_tool_status is not None and replay_tool_status is not None:
            has_drift, error_code = SafetyMemoryToolDriftDetector.detect_tool_result_drift(
                original_tool_status, replay_tool_status
            )
            if has_drift:
                error_codes.append(error_code)
        
        # Compute combined variance
        combined_variance = sum(drift_metrics) / len(drift_metrics) if drift_metrics else 0.0
        
        return len(error_codes) > 0, error_codes, combined_variance


class DriftValidator:
    """Validates drift detection results."""
    
    @staticmethod
    def validate_drift_metric(metric: DriftMetric) -> bool:
        """Validate drift metric."""
        if not isinstance(metric, DriftMetric):
            return False
        
        if metric.original_value < 0 or metric.replay_value < 0:
            return False
        
        if not (0.0 <= metric.variance_threshold <= 1.0):
            return False
        
        return True
    
    @staticmethod
    def validate_drift_error_code(error_code: str) -> bool:
        """Validate drift error code."""
        valid_codes = {code.value for code in DriftErrorCode}
        return error_code in valid_codes
