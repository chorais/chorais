"""
MPDC 1.0: Multi-Provider Determinism Certification - Runtime Integration

Integrates MPDC 1.0 with EE-1.0, PWI, DST, FIM, SIT, RDBC.
"""

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Any, Tuple
from datetime import datetime
from cognition.provider_certification.mpdc_provider_matrix import MPDCMatrix, ProviderType
from cognition.provider_certification.mpdc_provider_profiles import ProviderProfileRegistry, ProviderName
from cognition.provider_certification.mpdc_certification_engine import CertificationEngine
from cognition.provider_certification.mpdc_failure_classifier import FailureClassifier


@dataclass
class MPDCProviderLogEntry:
    """EE-1.0 extension: MPDC provider log entry."""
    provider_pair: str
    origin_provider: str
    target_provider: str
    cycle_count: int
    success: bool
    determinism_score: float
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "provider_pair": self.provider_pair,
            "origin_provider": self.origin_provider,
            "target_provider": self.target_provider,
            "cycle_count": self.cycle_count,
            "success": self.success,
            "determinism_score": self.determinism_score,
            "timestamp": self.timestamp
        }


@dataclass
class MPDCDriftLogEntry:
    """EE-1.0 extension: MPDC drift log entry."""
    provider_pair: str
    latency_drift: float
    token_drift: float
    matching_cycles: int
    total_cycles: int
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "provider_pair": self.provider_pair,
            "latency_drift": self.latency_drift,
            "token_drift": self.token_drift,
            "matching_cycles": self.matching_cycles,
            "total_cycles": self.total_cycles,
            "timestamp": self.timestamp
        }


@dataclass
class MPDCFailureLogEntry:
    """EE-1.0 extension: MPDC failure log entry."""
    failure_id: str
    provider_pair: str
    failure_gate: str
    severity: str
    error_code: str
    error_message: str
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "failure_id": self.failure_id,
            "provider_pair": self.provider_pair,
            "failure_gate": self.failure_gate,
            "severity": self.severity,
            "error_code": self.error_code,
            "error_message": self.error_message,
            "timestamp": self.timestamp
        }


@dataclass
class MPDCMatrixLogEntry:
    """EE-1.0 extension: MPDC matrix log entry."""
    matrix_id: str
    total_scenarios: int
    certified_providers: int
    failed_providers: int
    avg_determinism_score: float
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "matrix_id": self.matrix_id,
            "total_scenarios": self.total_scenarios,
            "certified_providers": self.certified_providers,
            "failed_providers": self.failed_providers,
            "avg_determinism_score": self.avg_determinism_score,
            "timestamp": self.timestamp
        }


@dataclass
class MPDCProviderLog:
    """EE-1.0 extension: MPDC provider log."""
    entries: List[MPDCProviderLogEntry] = field(default_factory=list)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {"entries": [e.to_dict() for e in self.entries]}


@dataclass
class MPDCDriftLog:
    """EE-1.0 extension: MPDC drift log."""
    entries: List[MPDCDriftLogEntry] = field(default_factory=list)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {"entries": [e.to_dict() for e in self.entries]}


@dataclass
class MPDCFailureLog:
    """EE-1.0 extension: MPDC failure log."""
    entries: List[MPDCFailureLogEntry] = field(default_factory=list)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {"entries": [e.to_dict() for e in self.entries]}


@dataclass
class MPDCMatrixLog:
    """EE-1.0 extension: MPDC matrix log."""
    entries: List[MPDCMatrixLogEntry] = field(default_factory=list)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {"entries": [e.to_dict() for e in self.entries]}


class MPDCExecutor:
    """Orchestrates MPDC 1.0 execution with full pipeline integration."""
    
    def __init__(self):
        """Initialize MPDC executor."""
        self.matrix = MPDCMatrix()
        self.profiles = ProviderProfileRegistry()
        self.engine = CertificationEngine()
        self.classifier = FailureClassifier()
        self.provider_log = MPDCProviderLog()
        self.drift_log = MPDCDriftLog()
        self.failure_log = MPDCFailureLog()
        self.matrix_log = MPDCMatrixLog()
    
    def execute_provider_certification(self, provider_pair: str, origin_provider: str, 
                                      target_provider: str) -> Tuple[bool, Dict[str, Any]]:
        """
        Execute certification for a provider pair.
        Returns (certified, metrics).
        """
        # Execute replay cycles
        drift = self.engine.execute_provider_replay(provider_pair, cycle_count=5000)
        
        # Log provider certification
        provider_entry = MPDCProviderLogEntry(
            provider_pair=provider_pair,
            origin_provider=origin_provider,
            target_provider=target_provider,
            cycle_count=5000,
            success=True,
            determinism_score=drift.determinism_score
        )
        self.provider_log.entries.append(provider_entry)
        
        # Log drift analysis
        drift_entry = MPDCDriftLogEntry(
            provider_pair=provider_pair,
            latency_drift=drift.latency_variance,
            token_drift=drift.token_variance,
            matching_cycles=drift.matching_cycles,
            total_cycles=drift.total_cycles
        )
        self.drift_log.entries.append(drift_entry)
        
        # Detect mismatches
        mismatch = self.engine.detect_mismatches(
            provider_pair, 
            "deterministic" if "openai" in origin_provider or "ollama" in origin_provider else "non_deterministic",
            "deterministic" if "openai" in target_provider or "ollama" in target_provider else "non_deterministic"
        )
        
        # Classify failures
        metrics = {
            "critical_count": 0,
            "high_count": 1 if mismatch.total_mismatches > 0 else 0,
            "deterministic_mismatch": mismatch.deterministic_mismatch,
            "replay_mismatch": mismatch.output_mismatch,
            "drift_violation": False
        }
        
        classification = self.classifier.classify_failures(provider_pair, metrics)
        
        # Log failures
        for failure in classification.failures:
            failure_entry = MPDCFailureLogEntry(
                failure_id=failure.failure_id,
                provider_pair=provider_pair,
                failure_gate=failure.failure_gate.value,
                severity=failure.severity.value,
                error_code=failure.error_code,
                error_message=failure.error_message
            )
            self.failure_log.entries.append(failure_entry)
        
        certified = not classification.certification_blocked
        return certified, metrics
    
    def execute_full_matrix_certification(self) -> Tuple[bool, Dict[str, Any]]:
        """
        Execute full provider matrix certification.
        Returns (all_certified, summary).
        """
        certified_count = 0
        failed_count = 0
        scores = []
        
        for scenario in self.matrix.get_scenarios():
            provider_pair = f"{scenario.origin_provider.value}_to_{scenario.target_provider.value}"
            certified, metrics = self.execute_provider_certification(
                provider_pair,
                scenario.origin_provider.value,
                scenario.target_provider.value
            )
            
            score = self.engine.calculate_provider_score(provider_pair)
            scores.append(score)
            
            if certified:
                certified_count += 1
            else:
                failed_count += 1
        
        # Log matrix execution
        avg_score = sum(scores) / len(scores) if scores else 0.0
        matrix_entry = MPDCMatrixLogEntry(
            matrix_id="MPDC_MATRIX_001",
            total_scenarios=self.matrix.scenario_count(),
            certified_providers=certified_count,
            failed_providers=failed_count,
            avg_determinism_score=avg_score
        )
        self.matrix_log.entries.append(matrix_entry)
        
        summary = {
            "total_scenarios": self.matrix.scenario_count(),
            "certified_providers": certified_count,
            "failed_providers": failed_count,
            "certification_success": failed_count == 0,
            "avg_determinism_score": avg_score,
            "min_determinism_score": min(scores) if scores else 0.0,
            "max_determinism_score": max(scores) if scores else 0.0,
            "provider_log_entries": len(self.provider_log.entries),
            "drift_log_entries": len(self.drift_log.entries),
            "failure_log_entries": len(self.failure_log.entries),
            "matrix_log_entries": len(self.matrix_log.entries)
        }
        
        all_certified = failed_count == 0
        return all_certified, summary
    
    def get_audit_trail(self) -> Dict[str, Any]:
        """Get complete audit trail."""
        return {
            "provider_log": self.provider_log.to_dict(),
            "drift_log": self.drift_log.to_dict(),
            "failure_log": self.failure_log.to_dict(),
            "matrix_log": self.matrix_log.to_dict()
        }
    
    def generate_mpdc_report(self) -> str:
        """Generate MPDC execution report."""
        report = []
        report.append("=" * 70)
        report.append("MULTI-PROVIDER DETERMINISM CERTIFICATION (MPDC 1.0) REPORT")
        report.append("=" * 70)
        report.append("")
        
        report.append("Provider Matrix Summary:")
        report.append(f"  Total Scenarios: {self.matrix.scenario_count()}")
        report.append(f"  Provider Pairs: {len(self.matrix.get_provider_pairs())}")
        report.append("")
        
        drift_summary = self.engine.get_drift_summary()
        report.append("Drift Analysis:")
        report.append(f"  Providers Analyzed: {drift_summary.get('providers_analyzed', 0)}")
        report.append(f"  Avg Determinism Score: {drift_summary.get('avg_determinism_score', 0.0):.3f}")
        report.append(f"  Below Warning (<0.95): {drift_summary.get('providers_below_warning', 0)}")
        report.append(f"  Below Failure (<0.80): {drift_summary.get('providers_below_failure', 0)}")
        report.append(f"  Critical (<0.50): {drift_summary.get('providers_critical', 0)}")
        report.append("")
        
        report.append("Logging Summary:")
        report.append(f"  Provider Log Entries: {len(self.provider_log.entries)}")
        report.append(f"  Drift Log Entries: {len(self.drift_log.entries)}")
        report.append(f"  Failure Log Entries: {len(self.failure_log.entries)}")
        report.append(f"  Matrix Log Entries: {len(self.matrix_log.entries)}")
        report.append("")
        
        if self.failure_log.entries:
            report.append("Failures Detected:")
            for entry in self.failure_log.entries[:10]:
                report.append(f"  [{entry.severity}] {entry.error_code}: {entry.error_message}")
            if len(self.failure_log.entries) > 10:
                report.append(f"  ... and {len(self.failure_log.entries) - 10} more")
        else:
            report.append("No failures detected.")
        
        report.append("")
        report.append("=" * 70)
        
        return "\n".join(report)
