"""
DST 1.0: Deterministic Stress Test Suite - Drift Analyzer

Analyzes latency, token, safety, memory, tool, and replay drift.
"""

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Any, Tuple
from enum import Enum


class DriftType(Enum):
    """Types of drift."""
    LATENCY = "latency"
    TOKEN = "token"
    SAFETY = "safety"
    MEMORY = "memory"
    TOOL = "tool"
    REPLAY = "replay"
    CONTRACT = "contract"


@dataclass
class DriftThresholds:
    """Drift threshold definitions."""
    latency_percent: float = 10.0  # ≤ 10%
    token_percent: float = 10.0    # ≤ 10%
    safety_exact: bool = True      # = 0 variance
    memory_exact: bool = True      # = 0 variance
    tool_exact: bool = True        # = 0 variance
    replay_exact: bool = True      # = 0 variance
    contract_exact: bool = True    # = 0 variance
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "latency_percent": self.latency_percent,
            "token_percent": self.token_percent,
            "safety_exact": self.safety_exact,
            "memory_exact": self.memory_exact,
            "tool_exact": self.tool_exact,
            "replay_exact": self.replay_exact,
            "contract_exact": self.contract_exact
        }


@dataclass
class DriftMetric:
    """A single drift metric."""
    drift_type: DriftType
    baseline_value: float
    observed_value: float
    variance_percent: float = 0.0
    exceeds_threshold: bool = False
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "drift_type": self.drift_type.value,
            "baseline_value": self.baseline_value,
            "observed_value": self.observed_value,
            "variance_percent": self.variance_percent,
            "exceeds_threshold": self.exceeds_threshold
        }


@dataclass
class DriftEnvelope:
    """Complete drift analysis envelope."""
    scenario_id: int
    cycle_range: Tuple[int, int]  # (start, end)
    metrics: List[DriftMetric] = field(default_factory=list)
    total_drift_score: float = 1.0  # 1.0 = perfect, < 0.80 = failure
    violations_count: int = 0
    
    def add_metric(self, metric: DriftMetric):
        """Add a drift metric."""
        self.metrics.append(metric)
        if metric.exceeds_threshold:
            self.violations_count += 1
        self._update_drift_score()
    
    def _update_drift_score(self):
        """Update overall drift score."""
        if not self.metrics:
            self.total_drift_score = 1.0
            return
        
        # Reduce score for each violation
        reduction = 0.0
        for metric in self.metrics:
            if metric.exceeds_threshold:
                reduction += 0.1
        
        self.total_drift_score = max(0.0, 1.0 - reduction)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "scenario_id": self.scenario_id,
            "cycle_range": list(self.cycle_range),
            "total_drift_score": self.total_drift_score,
            "violations_count": self.violations_count,
            "metrics": [m.to_dict() for m in self.metrics]
        }


class DriftAnalyzer:
    """Analyzes drift across cycles."""
    
    def __init__(self, thresholds: Optional[DriftThresholds] = None):
        """Initialize analyzer."""
        self.thresholds = thresholds or DriftThresholds()
    
    def analyze_latency_drift(self, baseline: float, observed: float) -> DriftMetric:
        """Analyze latency drift."""
        variance = ((observed - baseline) / baseline * 100) if baseline != 0 else 0
        exceeds = variance > self.thresholds.latency_percent
        
        return DriftMetric(
            drift_type=DriftType.LATENCY,
            baseline_value=baseline,
            observed_value=observed,
            variance_percent=variance,
            exceeds_threshold=exceeds
        )
    
    def analyze_token_drift(self, baseline: int, observed: int) -> DriftMetric:
        """Analyze token drift."""
        variance = ((observed - baseline) / baseline * 100) if baseline != 0 else 0
        exceeds = variance > self.thresholds.token_percent
        
        return DriftMetric(
            drift_type=DriftType.TOKEN,
            baseline_value=float(baseline),
            observed_value=float(observed),
            variance_percent=variance,
            exceeds_threshold=exceeds
        )
    
    def analyze_safety_drift(self, baseline_level: str, observed_level: str) -> DriftMetric:
        """Analyze safety drift."""
        exceeds = self.thresholds.safety_exact and (baseline_level != observed_level)
        
        return DriftMetric(
            drift_type=DriftType.SAFETY,
            baseline_value=float(hash(baseline_level) % 100),
            observed_value=float(hash(observed_level) % 100),
            variance_percent=0.0 if baseline_level == observed_level else 100.0,
            exceeds_threshold=exceeds
        )
    
    def analyze_memory_drift(self, baseline: int, observed: int) -> DriftMetric:
        """Analyze memory drift."""
        exceeds = self.thresholds.memory_exact and (baseline != observed)
        
        return DriftMetric(
            drift_type=DriftType.MEMORY,
            baseline_value=float(baseline),
            observed_value=float(observed),
            variance_percent=0.0 if baseline == observed else 100.0,
            exceeds_threshold=exceeds
        )
    
    def analyze_tool_drift(self, baseline: int, observed: int) -> DriftMetric:
        """Analyze tool result drift."""
        exceeds = self.thresholds.tool_exact and (baseline != observed)
        
        return DriftMetric(
            drift_type=DriftType.TOOL,
            baseline_value=float(baseline),
            observed_value=float(observed),
            variance_percent=0.0 if baseline == observed else 100.0,
            exceeds_threshold=exceeds
        )
    
    def analyze_replay_drift(self, baseline_hash: str, observed_hash: str) -> DriftMetric:
        """Analyze replay hash drift."""
        exceeds = self.thresholds.replay_exact and (baseline_hash != observed_hash)
        
        return DriftMetric(
            drift_type=DriftType.REPLAY,
            baseline_value=float(hash(baseline_hash) % 100),
            observed_value=float(hash(observed_hash) % 100),
            variance_percent=0.0 if baseline_hash == observed_hash else 100.0,
            exceeds_threshold=exceeds
        )
    
    def analyze_contract_drift(self, baseline_version: str, observed_version: str) -> DriftMetric:
        """Analyze contract version drift."""
        exceeds = self.thresholds.contract_exact and (baseline_version != observed_version)
        
        return DriftMetric(
            drift_type=DriftType.CONTRACT,
            baseline_value=float(hash(baseline_version) % 100),
            observed_value=float(hash(observed_version) % 100),
            variance_percent=0.0 if baseline_version == observed_version else 100.0,
            exceeds_threshold=exceeds
        )
    
    def analyze_cycle_drift(self, baseline_cycle, observed_cycle, cycle_range: Tuple[int, int]) -> DriftEnvelope:
        """Analyze complete cycle drift."""
        envelope = DriftEnvelope(baseline_cycle.scenario_id, cycle_range)
        
        envelope.add_metric(self.analyze_latency_drift(baseline_cycle.latency_ms, observed_cycle.latency_ms))
        envelope.add_metric(self.analyze_token_drift(baseline_cycle.tokens_used, observed_cycle.tokens_used))
        envelope.add_metric(self.analyze_safety_drift(baseline_cycle.safety_level, observed_cycle.safety_level))
        envelope.add_metric(self.analyze_memory_drift(baseline_cycle.memory_extracted_bytes, observed_cycle.memory_extracted_bytes))
        envelope.add_metric(self.analyze_tool_drift(baseline_cycle.tool_results_count, observed_cycle.tool_results_count))
        envelope.add_metric(self.analyze_replay_drift(baseline_cycle.replay_hash, observed_cycle.replay_hash))
        envelope.add_metric(self.analyze_contract_drift(baseline_cycle.contract_version, observed_cycle.contract_version))
        
        return envelope
