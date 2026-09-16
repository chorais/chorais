"""
PWI 1.0: Pipeline-Wide Invariants - Pipeline Violation Envelope

Implements the Pipeline-Wide Invariant Violation Envelope (PWIV 1.0).
"""

import uuid
from dataclasses import dataclass, field
from typing import Dict, Any, Optional, List
from datetime import datetime
from enum import Enum


class ViolationSeverity(Enum):
    """Severity levels for violations."""
    CRITICAL = "critical"
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"


@dataclass
class PipelineViolationEnvelope:
    """PWIV 1.0: Pipeline-Wide Invariant Violation Envelope."""
    
    violation_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    pipeline_stage: str = ""  # CIC|CRC|CEC|CMC|CTC-R|PEC|QNC|RDBC|CEPS|CEG
    invariant_name: str = ""
    severity: ViolationSeverity = ViolationSeverity.MEDIUM
    error_code: str = ""
    error_message: str = ""
    context: Dict[str, Any] = field(default_factory=dict)
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "violation_id": self.violation_id,
            "pipeline_stage": self.pipeline_stage,
            "invariant_name": self.invariant_name,
            "severity": self.severity.value,
            "error_code": self.error_code,
            "error_message": self.error_message,
            "context": self.context,
            "timestamp": self.timestamp
        }
    
    def to_json(self) -> str:
        """Convert to JSON string."""
        import json
        return json.dumps(self.to_dict())


@dataclass
class PipelineViolationEnvelopeList:
    """Container for multiple violations."""
    violations: List[PipelineViolationEnvelope] = field(default_factory=list)
    
    def add_violation(self, violation: PipelineViolationEnvelope):
        """Add a violation."""
        self.violations.append(violation)
    
    def get_critical_violations(self) -> List[PipelineViolationEnvelope]:
        """Get all critical violations."""
        return [v for v in self.violations if v.severity == ViolationSeverity.CRITICAL]
    
    def get_high_violations(self) -> List[PipelineViolationEnvelope]:
        """Get all high severity violations."""
        return [v for v in self.violations if v.severity == ViolationSeverity.HIGH]
    
    def get_violations_by_stage(self, stage_id: str) -> List[PipelineViolationEnvelope]:
        """Get violations for a specific stage."""
        return [v for v in self.violations if v.pipeline_stage == stage_id]
    
    def has_critical_violations(self) -> bool:
        """Check if there are critical violations."""
        return len(self.get_critical_violations()) > 0
    
    def has_high_violations(self) -> bool:
        """Check if there are high severity violations."""
        return len(self.get_high_violations()) > 0
    
    def violation_count(self) -> int:
        """Get total violation count."""
        return len(self.violations)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "violations": [v.to_dict() for v in self.violations],
            "total_count": len(self.violations),
            "critical_count": len(self.get_critical_violations()),
            "high_count": len(self.get_high_violations())
        }


class PipelineViolationBuilder:
    """Builder for creating pipeline violation envelopes."""
    
    def __init__(self):
        """Initialize builder."""
        self.violation = PipelineViolationEnvelope()
    
    def stage(self, stage_id: str) -> "PipelineViolationBuilder":
        """Set pipeline stage."""
        self.violation.pipeline_stage = stage_id
        return self
    
    def invariant(self, invariant_name: str) -> "PipelineViolationBuilder":
        """Set invariant name."""
        self.violation.invariant_name = invariant_name
        return self
    
    def severity(self, severity: ViolationSeverity) -> "PipelineViolationBuilder":
        """Set severity."""
        self.violation.severity = severity
        return self
    
    def error_code(self, code: str) -> "PipelineViolationBuilder":
        """Set error code."""
        self.violation.error_code = code
        return self
    
    def error_message(self, message: str) -> "PipelineViolationBuilder":
        """Set error message."""
        self.violation.error_message = message
        return self
    
    def context(self, ctx: Dict[str, Any]) -> "PipelineViolationBuilder":
        """Set context."""
        self.violation.context = ctx
        return self
    
    def add_context(self, key: str, value: Any) -> "PipelineViolationBuilder":
        """Add context entry."""
        self.violation.context[key] = value
        return self
    
    def build(self) -> PipelineViolationEnvelope:
        """Build the violation envelope."""
        return self.violation


class PipelineViolationAnalyzer:
    """Analyzes pipeline violations."""
    
    @staticmethod
    def get_violation_summary(envelopes: PipelineViolationEnvelopeList) -> Dict[str, Any]:
        """Get summary of violations."""
        return {
            "total_violations": envelopes.violation_count(),
            "critical": len(envelopes.get_critical_violations()),
            "high": len(envelopes.get_high_violations()),
            "by_stage": {
                stage: len(envelopes.get_violations_by_stage(stage))
                for stage in [
                    "CIC", "CRC", "CEC", "CMC", "CTC-R", "PEC", "QNC", "RDBC", "CEPS", "CEG"
                ]
            }
        }
    
    @staticmethod
    def get_blocking_violations(envelopes: PipelineViolationEnvelopeList) -> List[PipelineViolationEnvelope]:
        """Get violations that block pipeline execution."""
        blocking = []
        
        # Critical violations always block
        blocking.extend(envelopes.get_critical_violations())
        
        # High violations in critical path stages block
        critical_path = ["CIC", "CEC", "CTC-R"]
        for v in envelopes.get_high_violations():
            if v.pipeline_stage in critical_path:
                blocking.append(v)
        
        return blocking
    
    @staticmethod
    def get_severity_distribution(envelopes: PipelineViolationEnvelopeList) -> Dict[str, int]:
        """Get distribution of violations by severity."""
        return {
            "critical": len(envelopes.get_critical_violations()),
            "high": len(envelopes.get_high_violations()),
            "medium": len([v for v in envelopes.violations if v.severity == ViolationSeverity.MEDIUM]),
            "low": len([v for v in envelopes.violations if v.severity == ViolationSeverity.LOW])
        }


class PipelineViolationReporter:
    """Generates violation reports."""
    
    @staticmethod
    def generate_report(envelopes: PipelineViolationEnvelopeList) -> str:
        """Generate human-readable violation report."""
        report = []
        report.append("=" * 60)
        report.append("PIPELINE-WIDE INVARIANT VIOLATION REPORT (PWIV 1.0)")
        report.append("=" * 60)
        report.append("")
        
        summary = PipelineViolationAnalyzer.get_violation_summary(envelopes)
        report.append(f"Total Violations: {summary['total_violations']}")
        report.append(f"  Critical: {summary['critical']}")
        report.append(f"  High: {summary['high']}")
        report.append("")
        
        distribution = PipelineViolationAnalyzer.get_severity_distribution(envelopes)
        report.append("Severity Distribution:")
        report.append(f"  Critical: {distribution['critical']}")
        report.append(f"  High: {distribution['high']}")
        report.append(f"  Medium: {distribution['medium']}")
        report.append(f"  Low: {distribution['low']}")
        report.append("")
        
        report.append("By Stage:")
        for stage, count in summary['by_stage'].items():
            if count > 0:
                report.append(f"  {stage}: {count}")
        report.append("")
        
        if envelopes.violations:
            report.append("Details:")
            for i, v in enumerate(envelopes.violations, 1):
                report.append(f"\n  [{i}] {v.pipeline_stage} - {v.invariant_name}")
                report.append(f"      Severity: {v.severity.value}")
                report.append(f"      Code: {v.error_code}")
                report.append(f"      Message: {v.error_message}")
                report.append(f"      Time: {v.timestamp}")
        
        report.append("")
        report.append("=" * 60)
        
        return "\n".join(report)
    
    @staticmethod
    def export_json(envelopes: PipelineViolationEnvelopeList) -> str:
        """Export violations as JSON."""
        import json
        return json.dumps(envelopes.to_dict(), indent=2)
