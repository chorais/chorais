"""
Route Scoring for CEIT‑2.7.1 Distributed Routing.

Scores routes based on determinism, replay equivalence, governance, provenance, and registry consistency.
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field
from typing import Any, Optional

from chorais.routing.route_planner import RoutePlan


@dataclass(frozen=True, slots=True)
class RouteScoreReport:
    """Complete route scoring report."""
    
    route_id: str
    """Route ID being scored."""
    
    determinism_confidence: float = 0.95
    """Determinism confidence (0.0-1.0)."""
    
    replay_confidence: float = 0.95
    """Replay equivalence confidence (0.0-1.0)."""
    
    governance_confidence: float = 0.95
    """Governance decision confidence (0.0-1.0)."""
    
    provenance_confidence: float = 0.95
    """Provenance lineage confidence (0.0-1.0)."""
    
    registry_consistency_confidence: float = 0.95
    """Registry consistency confidence (0.0-1.0)."""
    
    determinism_violations: int = 0
    """Count of determinism constraint violations."""
    
    replay_mismatches: int = 0
    """Count of replay equivalence mismatches."""
    
    governance_violations: int = 0
    """Count of governance constraint violations."""
    
    provenance_integrity_issues: int = 0
    """Count of provenance integrity issues."""
    
    registry_inconsistencies: int = 0
    """Count of registry inconsistencies."""
    
    combined_score: float = 0.90
    """Combined weighted score (0.0-1.0)."""
    
    scoring_details: dict[str, Any] = field(default_factory=dict)
    """Additional scoring details."""
    
    def to_canonical_dict(self) -> dict[str, Any]:
        """Convert to canonical JSON-serializable dict."""
        return {
            "route_id": self.route_id,
            "determinism_confidence": self.determinism_confidence,
            "replay_confidence": self.replay_confidence,
            "governance_confidence": self.governance_confidence,
            "provenance_confidence": self.provenance_confidence,
            "registry_consistency_confidence": self.registry_consistency_confidence,
            "determinism_violations": self.determinism_violations,
            "replay_mismatches": self.replay_mismatches,
            "governance_violations": self.governance_violations,
            "provenance_integrity_issues": self.provenance_integrity_issues,
            "registry_inconsistencies": self.registry_inconsistencies,
            "combined_score": self.combined_score,
            "scoring_details": self.scoring_details,
        }
    
    def canonical_hash(self) -> str:
        """Compute SHA256 hash of canonical representation."""
        canonical = json.dumps(
            self.to_canonical_dict(),
            sort_keys=True,
            separators=(",", ":"),
            ensure_ascii=True,
        )
        return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


class RouteScorer:
    """Scores route plans based on multiple factors."""
    
    def __init__(self, weights: Optional[dict[str, float]] = None):
        """
        Initialize route scorer with optional custom weights.
        
        Args:
            weights: Dict with optional keys:
                - determinism: weight for determinism confidence (default 0.25)
                - replay: weight for replay confidence (default 0.25)
                - governance: weight for governance confidence (default 0.20)
                - provenance: weight for provenance confidence (default 0.15)
                - registry: weight for registry consistency (default 0.15)
        """
        self.weights = weights or {}
        self.default_weights = {
            "determinism": 0.25,
            "replay": 0.25,
            "governance": 0.20,
            "provenance": 0.15,
            "registry": 0.15,
        }
        # Merge custom weights with defaults
        for key in self.default_weights:
            if key not in self.weights:
                self.weights[key] = self.default_weights[key]
    
    def score_route_plan(
        self,
        route_plan: RoutePlan,
        determinism_gate_report: Optional[dict[str, Any]] = None,
        replay_report: Optional[dict[str, Any]] = None,
        governance_report: Optional[dict[str, Any]] = None,
        provenance_report: Optional[dict[str, Any]] = None,
        registry_report: Optional[dict[str, Any]] = None,
    ) -> RouteScoreReport:
        """
        Score a route plan based on multiple factors.
        
        Args:
            route_plan: RoutePlan to score
            determinism_gate_report: Optional determinism report
            replay_report: Optional replay equivalence report
            governance_report: Optional governance report
            provenance_report: Optional provenance report
            registry_report: Optional registry report
        
        Returns:
            RouteScoreReport with detailed scoring
        """
        # Extract confidence scores
        determinism_conf = self._score_determinism(determinism_gate_report)
        replay_conf = self._score_replay(replay_report)
        governance_conf = self._score_governance(governance_report)
        provenance_conf = self._score_provenance(provenance_report)
        registry_conf = self._score_registry(registry_report)
        
        # Count violations
        determinism_violations = self._count_violations(determinism_gate_report, "determinism")
        replay_mismatches = self._count_violations(replay_report, "replay")
        governance_violations = self._count_violations(governance_report, "governance")
        provenance_issues = self._count_violations(provenance_report, "provenance")
        registry_inconsistencies = self._count_violations(registry_report, "registry")
        
        # Compute combined weighted score
        combined_score = (
            self.weights["determinism"] * determinism_conf
            + self.weights["replay"] * replay_conf
            + self.weights["governance"] * governance_conf
            + self.weights["provenance"] * provenance_conf
            + self.weights["registry"] * registry_conf
        )
        
        # Build scoring details
        scoring_details = {
            "determinism_gate_report": determinism_gate_report or {},
            "replay_report": replay_report or {},
            "governance_report": governance_report or {},
            "provenance_report": provenance_report or {},
            "registry_report": registry_report or {},
            "weights": self.weights,
        }
        
        return RouteScoreReport(
            route_id=route_plan.route_id,
            determinism_confidence=determinism_conf,
            replay_confidence=replay_conf,
            governance_confidence=governance_conf,
            provenance_confidence=provenance_conf,
            registry_consistency_confidence=registry_conf,
            determinism_violations=determinism_violations,
            replay_mismatches=replay_mismatches,
            governance_violations=governance_violations,
            provenance_integrity_issues=provenance_issues,
            registry_inconsistencies=registry_inconsistencies,
            combined_score=combined_score,
            scoring_details=scoring_details,
        )
    
    def _score_determinism(self, report: Optional[dict[str, Any]]) -> float:
        """Extract determinism confidence score."""
        if not report:
            return 0.95  # Default high confidence
        return min(1.0, max(0.0, report.get("confidence_score", 0.95)))
    
    def _score_replay(self, report: Optional[dict[str, Any]]) -> float:
        """Extract replay equivalence confidence score."""
        if not report:
            return 0.95
        return min(1.0, max(0.0, report.get("equivalence_confidence", 0.95)))
    
    def _score_governance(self, report: Optional[dict[str, Any]]) -> float:
        """Extract governance confidence score."""
        if not report:
            return 0.95
        # If all chains identical, high confidence; otherwise lower
        if report.get("all_chains_identical", False):
            return 0.99
        # Reduce confidence by number of tamper attempts
        tamper_attempts = report.get("tamper_attempts_detected", 0)
        return max(0.0, 0.95 - (tamper_attempts * 0.10))
    
    def _score_provenance(self, report: Optional[dict[str, Any]]) -> float:
        """Extract provenance confidence score."""
        if not report:
            return 0.95
        # If all lineages identical, high confidence; otherwise lower
        if report.get("all_lineages_identical", False):
            return 0.99
        # Reduce confidence by number of integrity violations
        violations = report.get("integrity_violations", 0)
        return max(0.0, 0.95 - (violations * 0.10))
    
    def _score_registry(self, report: Optional[dict[str, Any]]) -> float:
        """Extract registry consistency confidence score."""
        if not report:
            return 0.95
        # If consistent, high confidence; otherwise lower
        if report.get("consistency_achieved", False):
            return 0.99
        # Reduce confidence by inconsistency count
        inconsistencies = report.get("conflict_count", 0)
        return max(0.0, 0.95 - (inconsistencies * 0.05))
    
    def _count_violations(self, report: Optional[dict[str, Any]], report_type: str) -> int:
        """Count violations in report."""
        if not report:
            return 0
        
        if report_type == "determinism":
            return report.get("inconsistent_partitions", 0)
        elif report_type == "replay":
            return report.get("total_mismatches", 0)
        elif report_type == "governance":
            return report.get("tamper_attempts_detected", 0)
        elif report_type == "provenance":
            return report.get("integrity_violations", 0)
        elif report_type == "registry":
            return report.get("conflict_count", 0)
        
        return 0


def score_route_plan(
    route_plan: RoutePlan,
    determinism_gates_passed: int = 0,
    partition_count: int = 1,
    governance_decisions_consistent: bool = True,
    provenance_lineages_consistent: bool = True,
    registry_consistent: bool = True,
) -> RouteScoreReport:
    """
    Quick route scoring function.
    
    Args:
        route_plan: RoutePlan to score
        determinism_gates_passed: Count of determinism gates that passed
        partition_count: Total number of partitions
        governance_decisions_consistent: Whether all governance decisions match
        provenance_lineages_consistent: Whether all provenance lineages match
        registry_consistent: Whether registry is consistent
    
    Returns:
        RouteScoreReport
    """
    scorer = RouteScorer()
    
    # Build simple reports
    determinism_report = {
        "confidence_score": min(1.0, (determinism_gates_passed / max(1, partition_count))),
        "consistent_partitions": determinism_gates_passed,
    }
    
    governance_report = {
        "all_chains_identical": governance_decisions_consistent,
        "tamper_attempts_detected": 0 if governance_decisions_consistent else 1,
    }
    
    provenance_report = {
        "all_lineages_identical": provenance_lineages_consistent,
        "integrity_violations": 0 if provenance_lineages_consistent else 1,
    }
    
    registry_report = {
        "consistency_achieved": registry_consistent,
        "conflict_count": 0 if registry_consistent else 1,
    }
    
    return scorer.score_route_plan(
        route_plan,
        determinism_gate_report=determinism_report,
        governance_report=governance_report,
        provenance_report=provenance_report,
        registry_report=registry_report,
    )
