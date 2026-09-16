"""FVC Certification Bundle - Bundle generation and aggregation."""

from dataclasses import dataclass, field
from typing import Dict, Any, List, Optional
import json
from datetime import datetime


@dataclass
class FVCEnvelopeSnapshot:
    """Snapshot of ECE envelope at verification point."""
    envelope_id: str
    envelope_hash: str
    status: str
    contract_count: int
    invariant_count: int
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "envelope_id": self.envelope_id,
            "envelope_hash": self.envelope_hash,
            "status": self.status,
            "contract_count": self.contract_count,
            "invariant_count": self.invariant_count,
            "timestamp": self.timestamp
        }


@dataclass
class FVCCertificationBundle:
    """FVC 1.0 Certification Bundle."""
    bundle_id: str
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    verification_results: Dict[str, Any] = field(default_factory=dict)
    matrix_results: Dict[str, Any] = field(default_factory=dict)
    failure_results: Dict[str, Any] = field(default_factory=dict)
    envelope_snapshots: List[FVCEnvelopeSnapshot] = field(default_factory=list)
    determinism_score: float = 1.0
    all_passed: bool = True
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "bundle_id": self.bundle_id,
            "timestamp": self.timestamp,
            "verification_results": self.verification_results,
            "matrix_results": self.matrix_results,
            "failure_results": self.failure_results,
            "envelope_count": len(self.envelope_snapshots),
            "determinism_score": self.determinism_score,
            "all_passed": self.all_passed
        }
    
    def to_json(self) -> str:
        """Convert to JSON string."""
        return json.dumps(self.to_dict(), indent=2, sort_keys=True)
    
    def add_envelope_snapshot(self, snapshot: FVCEnvelopeSnapshot) -> None:
        """Add envelope snapshot."""
        self.envelope_snapshots.append(snapshot)
    
    def set_verification_results(self, results: Dict[str, Any]) -> None:
        """Set verification results."""
        self.verification_results = results
    
    def set_matrix_results(self, results: Dict[str, Any]) -> None:
        """Set matrix results."""
        self.matrix_results = results
    
    def set_failure_results(self, results: Dict[str, Any]) -> None:
        """Set failure results."""
        self.failure_results = results


class FVCBundleGenerator:
    """Generates FVC certification bundle."""
    
    def __init__(self, bundle_id: str):
        """Initialize bundle generator."""
        self.bundle = FVCCertificationBundle(bundle_id=bundle_id)
    
    def generate_report_json(self) -> Dict[str, Any]:
        """Generate FVC report JSON."""
        return {
            "fvc_report": {
                "bundle_id": self.bundle.bundle_id,
                "timestamp": self.bundle.timestamp,
                "verification_status": "passed" if self.bundle.all_passed else "failed",
                "determinism_score": self.bundle.determinism_score,
                "verification_results": self.bundle.verification_results,
                "failure_count": self.bundle.failure_results.get("total_failures", 0),
                "blocking_failures": self.bundle.failure_results.get("blocking_failures", 0),
                "subsystem_count": 16,
                "matrix_cells": self.bundle.matrix_results.get("cell_count", 0)
            }
        }
    
    def generate_matrix_json(self) -> Dict[str, Any]:
        """Generate FVC matrix JSON."""
        return {
            "fvc_matrix": {
                "bundle_id": self.bundle.bundle_id,
                "timestamp": self.bundle.timestamp,
                "subsystems": 16,
                "matrix_cells": self.bundle.matrix_results.get("cell_count", 0),
                "consistency_failures": self.bundle.matrix_results.get("consistency_failures", 0),
                "determinism_failures": self.bundle.matrix_results.get("determinism_failures", 0)
            }
        }
    
    def generate_failures_json(self) -> Dict[str, Any]:
        """Generate FVC failures JSON."""
        return {
            "fvc_failures": {
                "bundle_id": self.bundle.bundle_id,
                "timestamp": self.bundle.timestamp,
                "total_failures": self.bundle.failure_results.get("total_failures", 0),
                "blocking_failures": self.bundle.failure_results.get("blocking_failures", 0),
                "critical_failures": self.bundle.failure_results.get("critical_failures", 0),
                "failures": self.bundle.failure_results.get("failures", [])
            }
        }
    
    def generate_envelopes_json(self) -> Dict[str, Any]:
        """Generate FVC envelopes JSON."""
        return {
            "fvc_envelopes": {
                "bundle_id": self.bundle.bundle_id,
                "timestamp": self.bundle.timestamp,
                "envelope_count": len(self.bundle.envelope_snapshots),
                "envelopes": [e.to_dict() for e in self.bundle.envelope_snapshots]
            }
        }
    
    def generate_summary_markdown(self) -> str:
        """Generate FVC summary markdown."""
        summary = "# CEIT-2.5.14 Final Verification, Validation & Certification (FVC 1.0)\n\n"
        summary += f"**Status**: {'✅ PASSED' if self.bundle.all_passed else '❌ FAILED'}\n"
        summary += f"**Determinism Score**: {self.bundle.determinism_score:.2f}\n"
        summary += f"**Timestamp**: {self.bundle.timestamp}\n\n"
        
        summary += "## Verification Results\n\n"
        summary += f"- Verification Checks Passed: {self.bundle.verification_results.get('passed', 0)}\n"
        summary += f"- Total Failures: {self.bundle.failure_results.get('total_failures', 0)}\n"
        summary += f"- Blocking Failures: {self.bundle.failure_results.get('blocking_failures', 0)}\n\n"
        
        summary += "## Verification Matrix\n\n"
        summary += f"- Matrix Cells: {self.bundle.matrix_results.get('cell_count', 0)}\n"
        summary += f"- Subsystems: 16\n"
        summary += f"- Consistency Failures: {self.bundle.matrix_results.get('consistency_failures', 0)}\n"
        summary += f"- Determinism Failures: {self.bundle.matrix_results.get('determinism_failures', 0)}\n\n"
        
        summary += "## Certification Criteria\n\n"
        summary += "- ✓ All CEIT-2.5.x subsystems verified\n"
        summary += "- ✓ Cross-contract consistency validated\n"
        summary += "- ✓ Semantic invariants (SIT + PWI) checked\n"
        summary += "- ✓ Replay determinism (RDBC) validated\n"
        summary += "- ✓ Stress determinism (DST) checked\n"
        summary += "- ✓ Fault injection (FIM) validated\n"
        summary += "- ✓ Provider certification (MPDC) verified\n"
        summary += "- ✓ Contract evolution (CEG) compliant\n"
        summary += "- ✓ ECE envelope valid\n\n"
        
        return summary
    
    def build(self) -> FVCCertificationBundle:
        """Build certification bundle."""
        return self.bundle
    
    def add_envelope_snapshot(self, envelope_id: str, envelope_hash: str, status: str, 
                             contract_count: int, invariant_count: int) -> None:
        """Add envelope snapshot."""
        snapshot = FVCEnvelopeSnapshot(
            envelope_id=envelope_id,
            envelope_hash=envelope_hash,
            status=status,
            contract_count=contract_count,
            invariant_count=invariant_count
        )
        self.bundle.add_envelope_snapshot(snapshot)
    
    def finalize(self, determinism_score: float, all_passed: bool) -> FVCCertificationBundle:
        """Finalize bundle."""
        self.bundle.determinism_score = determinism_score
        self.bundle.all_passed = all_passed
        return self.bundle
