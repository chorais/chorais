"""
Security Analyzer for CEIT‑2.8.0.

Analyzes governance chains, provenance lineages, and security posture.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Mapping, Optional


@dataclass(frozen=True, slots=True)
class SecurityIssue:
    """Single security issue."""
    
    severity: str
    """Severity: critical, high, medium, low."""
    
    issue_type: str
    """Issue type: drift, tampering, posture_violation, replay_mismatch, determinism_failure."""
    
    description: str
    """Issue description."""
    
    details: Mapping[str, Any] = None
    """Issue details."""
    
    def __post_init__(self):
        """Post-init hook."""
        if self.details is None:
            object.__setattr__(self, "details", {})
    
    def to_dict(self) -> Mapping[str, Any]:
        """Convert to dictionary."""
        return {
            "severity": self.severity,
            "issue_type": self.issue_type,
            "description": self.description,
            "details": dict(self.details) if self.details else {},
        }


@dataclass(frozen=True, slots=True)
class GovernanceAudit:
    """Governance chain audit."""
    
    chain_id: str
    """Governance chain ID."""
    
    decision_count: int = 0
    """Number of decisions."""
    
    approved_count: int = 0
    """Number of approved decisions."""
    
    rejected_count: int = 0
    """Number of rejected decisions."""
    
    posture: str = "unknown"
    """Governance posture."""
    
    drift_detected: bool = False
    """Drift detected in chain."""
    
    tampering_detected: bool = False
    """Tampering detected in chain."""
    
    issues: list[SecurityIssue] = None
    """Security issues found."""
    
    def __post_init__(self):
        """Post-init hook."""
        if self.issues is None:
            object.__setattr__(self, "issues", [])
    
    def to_dict(self) -> Mapping[str, Any]:
        """Convert to dictionary."""
        return {
            "chain_id": self.chain_id,
            "decision_count": self.decision_count,
            "approved_count": self.approved_count,
            "rejected_count": self.rejected_count,
            "posture": self.posture,
            "drift_detected": self.drift_detected,
            "tampering_detected": self.tampering_detected,
            "issues": [issue.to_dict() for issue in self.issues],
        }


@dataclass(frozen=True, slots=True)
class ProvenanceAudit:
    """Provenance lineage audit."""
    
    lineage_id: str
    """Provenance lineage ID."""
    
    operation_count: int = 0
    """Number of operations in lineage."""
    
    sealed_operations: int = 0
    """Number of sealed operations."""
    
    drifted_operations: int = 0
    """Number of drifted operations."""
    
    integrity_violations: int = 0
    """Number of integrity violations."""
    
    drift_detected: bool = False
    """Drift detected in lineage."""
    
    issues: list[SecurityIssue] = None
    """Security issues found."""
    
    def __post_init__(self):
        """Post-init hook."""
        if self.issues is None:
            object.__setattr__(self, "issues", [])
    
    def to_dict(self) -> Mapping[str, Any]:
        """Convert to dictionary."""
        return {
            "lineage_id": self.lineage_id,
            "operation_count": self.operation_count,
            "sealed_operations": self.sealed_operations,
            "drifted_operations": self.drifted_operations,
            "integrity_violations": self.integrity_violations,
            "drift_detected": self.drift_detected,
            "issues": [issue.to_dict() for issue in self.issues],
        }


@dataclass(frozen=True, slots=True)
class SecurityScore:
    """Overall security score."""
    
    score: float = 1.0
    """Score 0.0-1.0."""
    
    determinism_score: float = 1.0
    """Determinism score."""
    
    replay_score: float = 1.0
    """Replay score."""
    
    governance_score: float = 1.0
    """Governance score."""
    
    provenance_score: float = 1.0
    """Provenance score."""
    
    registry_score: float = 1.0
    """Registry score."""
    
    def to_dict(self) -> Mapping[str, Any]:
        """Convert to dictionary."""
        return {
            "overall_score": self.score,
            "determinism_score": self.determinism_score,
            "replay_score": self.replay_score,
            "governance_score": self.governance_score,
            "provenance_score": self.provenance_score,
            "registry_score": self.registry_score,
        }


class SecurityAnalyzer:
    """Analyzer for governance and security."""
    
    def __init__(
        self,
        governance_data: Optional[Mapping[str, Any]] = None,
        provenance_data: Optional[Mapping[str, Any]] = None,
        routing_data: Optional[Mapping[str, Any]] = None,
    ):
        """
        Initialize analyzer.
        
        Args:
            governance_data: Governance data
            provenance_data: Provenance data
            routing_data: Routing data
        """
        self.governance_data = governance_data or {}
        self.provenance_data = provenance_data or {}
        self.routing_data = routing_data or {}
    
    def analyze_governance_chain(self, chain_id: str) -> GovernanceAudit:
        """
        Analyze a governance chain.
        
        Args:
            chain_id: Governance chain ID
            
        Returns:
            Governance audit
        """
        chain_data = self.governance_data.get(chain_id, {})
        
        decisions = chain_data.get("decisions", [])
        approved = sum(1 for d in decisions if d.get("approved", False))
        rejected = len(decisions) - approved
        
        # Detect drift
        drift_detected = chain_data.get("drift_detected", False)
        
        # Detect tampering
        tampering_detected = chain_data.get("tampering_detected", False)
        
        # Build issues
        issues = []
        
        if drift_detected:
            issues.append(SecurityIssue(
                severity="high",
                issue_type="drift",
                description="Governance chain drift detected",
                details={"chain_id": chain_id},
            ))
        
        if tampering_detected:
            issues.append(SecurityIssue(
                severity="critical",
                issue_type="tampering",
                description="Governance chain tampering detected",
                details={"chain_id": chain_id},
            ))
        
        return GovernanceAudit(
            chain_id=chain_id,
            decision_count=len(decisions),
            approved_count=approved,
            rejected_count=rejected,
            posture=chain_data.get("posture", "unknown"),
            drift_detected=drift_detected,
            tampering_detected=tampering_detected,
            issues=issues,
        )
    
    def analyze_provenance_lineage(self, lineage_id: str) -> ProvenanceAudit:
        """
        Analyze a provenance lineage.
        
        Args:
            lineage_id: Provenance lineage ID
            
        Returns:
            Provenance audit
        """
        lineage_data = self.provenance_data.get(lineage_id, {})
        
        operations = lineage_data.get("operations", [])
        sealed = sum(1 for op in operations if op.get("sealed", False))
        drifted = sum(1 for op in operations if op.get("drifted", False))
        violations = lineage_data.get("integrity_violations", 0)
        
        # Detect drift
        drift_detected = drifted > 0
        
        # Build issues
        issues = []
        
        if drifted > 0:
            issues.append(SecurityIssue(
                severity="medium",
                issue_type="drift",
                description=f"Provenance drift in {drifted} operations",
                details={"lineage_id": lineage_id, "drifted_count": drifted},
            ))
        
        if violations > 0:
            issues.append(SecurityIssue(
                severity="high",
                issue_type="drift",
                description=f"Integrity violations in provenance lineage",
                details={"lineage_id": lineage_id, "violation_count": violations},
            ))
        
        return ProvenanceAudit(
            lineage_id=lineage_id,
            operation_count=len(operations),
            sealed_operations=sealed,
            drifted_operations=drifted,
            integrity_violations=violations,
            drift_detected=drift_detected,
            issues=issues,
        )
    
    def compute_security_score(self) -> SecurityScore:
        """
        Compute overall security score.
        
        Returns:
            Security score
        """
        # Analyze all governance chains
        gov_chains = self.governance_data.get("chains", {})
        gov_score = 1.0
        if gov_chains:
            total_issues = 0
            for chain_id in gov_chains:
                audit = self.analyze_governance_chain(chain_id)
                total_issues += len(audit.issues)
            gov_score = max(0.0, 1.0 - (total_issues * 0.1))
        
        # Analyze all provenance lineages
        prov_lineages = self.provenance_data.get("lineages", {})
        prov_score = 1.0
        if prov_lineages:
            total_issues = 0
            for lineage_id in prov_lineages:
                audit = self.analyze_provenance_lineage(lineage_id)
                total_issues += len(audit.issues)
            prov_score = max(0.0, 1.0 - (total_issues * 0.1))
        
        # Extract routing scores
        routing_score = self.routing_data.get("score", 1.0)
        determinism_score = self.routing_data.get("determinism_score", 1.0)
        replay_score = self.routing_data.get("replay_score", 1.0)
        registry_score = self.routing_data.get("registry_score", 1.0)
        
        # Compute overall score
        overall = (
            (determinism_score + replay_score + gov_score + prov_score + registry_score) / 5.0
        )
        
        return SecurityScore(
            score=overall,
            determinism_score=determinism_score,
            replay_score=replay_score,
            governance_score=gov_score,
            provenance_score=prov_score,
            registry_score=registry_score,
        )
    
    def generate_audit_report(self) -> Mapping[str, Any]:
        """
        Generate full security audit report.
        
        Returns:
            Audit report
        """
        # Governance audits
        gov_audits = []
        for chain_id in self.governance_data.get("chains", {}):
            audit = self.analyze_governance_chain(chain_id)
            gov_audits.append(audit.to_dict())
        
        # Provenance audits
        prov_audits = []
        for lineage_id in self.provenance_data.get("lineages", {}):
            audit = self.analyze_provenance_lineage(lineage_id)
            prov_audits.append(audit.to_dict())
        
        # Security score
        score = self.compute_security_score()
        
        # Aggregate all issues
        all_issues = []
        for audit in gov_audits:
            all_issues.extend(audit.get("issues", []))
        for audit in prov_audits:
            all_issues.extend(audit.get("issues", []))
        
        # Sort by severity
        severity_order = {"critical": 0, "high": 1, "medium": 2, "low": 3}
        all_issues.sort(key=lambda i: severity_order.get(i.get("severity", "low"), 4))
        
        return {
            "security_score": score.to_dict(),
            "governance_audits": gov_audits,
            "provenance_audits": prov_audits,
            "all_issues": all_issues,
            "issue_count": len(all_issues),
            "critical_count": sum(1 for i in all_issues if i.get("severity") == "critical"),
            "high_count": sum(1 for i in all_issues if i.get("severity") == "high"),
        }
