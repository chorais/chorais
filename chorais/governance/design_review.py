"""Envelope Design Review System — Phase 8.

Implements design review workflow for envelope proposals:
- Envelope proposal template
- Review workflow
- Design review logs
- Approval tracking

Integrates with:
- chorais/governance/compliance_report.py
- chorais/distributed/schema/versioning.py

Phase 8: Envelope Taxonomy Evolution
"""

from typing import Dict, List, Optional
from enum import Enum
from dataclasses import dataclass, field
from datetime import datetime


class ReviewStatus(Enum):
    """Status of a design review."""
    SUBMITTED = "submitted"
    UNDER_REVIEW = "under_review"
    APPROVED = "approved"
    APPROVED_WITH_CONDITIONS = "approved_with_conditions"
    REJECTED = "rejected"
    WITHDRAWN = "withdrawn"


class ReviewDecision(Enum):
    """Final decision on a proposal."""
    APPROVED = "approved"
    REJECTED = "rejected"
    CONDITIONAL = "conditional"
    DEFERRED = "deferred"


@dataclass
class EnvelopeProposal:
    """Proposal for a new or modified envelope type."""
    
    proposal_id: str
    envelope_type_name: str
    version: int
    submitter: str
    submission_date: str
    
    # Proposal details
    description: str = ""
    rationale: str = ""
    use_cases: List[str] = field(default_factory=list)
    
    # Technical details
    fragment_definitions: Dict[str, Dict] = field(default_factory=dict)
    converter_specification: str = ""
    formatter_specification: str = ""
    
    # Storage & Determinism
    abyss_storage_policy: str = ""
    determinism_rules: List[str] = field(default_factory=list)
    canonical_json_rules: str = ""
    
    # Impact Analysis
    slo_impact: str = ""
    governance_impact: str = ""
    versioning_impact: str = ""
    deprecation_impact: str = ""
    backward_compatibility: str = ""
    
    # Review tracking
    assigned_reviewers: List[str] = field(default_factory=list)
    review_comments: List[str] = field(default_factory=list)
    conditions: List[str] = field(default_factory=list)
    
    status: ReviewStatus = ReviewStatus.SUBMITTED
    final_decision: Optional[ReviewDecision] = None


@dataclass
class ReviewComment:
    """Comment on a design review."""
    
    comment_id: str
    proposal_id: str
    reviewer: str
    comment_date: str
    text: str
    category: str = "general"  # general, concern, question, suggestion
    severity: str = "info"     # info, warning, critical
    resolved: bool = False


@dataclass
class DesignReviewLogEnvelope:
    """output.design_review_log envelope."""
    
    envelope_kind: str = "output"
    envelope_type: str = "design_review_log"
    log_id: str = ""
    timestamp: str = "2026-09-09T00:00:00Z"
    
    proposal_id: str = ""
    proposal_type: str = ""  # new_envelope, modified_envelope, deprecation
    
    # Proposal info
    envelope_type_name: str = ""
    version: int = 1
    submitter: str = ""
    submission_date: str = ""
    
    # Review info
    assigned_reviewers: List[str] = field(default_factory=list)
    review_status: str = "submitted"
    review_duration_days: int = 0
    
    # Comments summary
    total_comments: int = 0
    critical_comments: int = 0
    concerns_raised: List[str] = field(default_factory=list)
    suggestions: List[str] = field(default_factory=list)
    
    # Decision
    decision: str = "pending"  # approved, rejected, conditional
    conditions: List[str] = field(default_factory=list)
    decision_date: str = ""
    decision_rationale: str = ""
    
    # Approval metadata
    approved_by: List[str] = field(default_factory=list)
    approval_threshold_met: bool = False
    approval_score: float = 0.0


class DesignReviewManager:
    """Manages envelope design reviews."""
    
    def __init__(self):
        """Initialize review manager."""
        self.proposals: Dict[str, EnvelopeProposal] = {}
        self.comments: Dict[str, List[ReviewComment]] = {}
        self.logs: Dict[str, DesignReviewLogEnvelope] = {}
        self.review_counter = 0
    
    def submit_proposal(
        self,
        envelope_type_name: str,
        version: int,
        submitter: str,
        description: str = "",
    ) -> EnvelopeProposal:
        """Submit a new proposal.
        
        Args:
            envelope_type_name: Name of envelope type
            version: Version number
            submitter: Submitter name
            description: Proposal description
        
        Returns:
            EnvelopeProposal
        """
        self.review_counter += 1
        proposal_id = f"proposal_{self.review_counter:06d}"
        
        proposal = EnvelopeProposal(
            proposal_id=proposal_id,
            envelope_type_name=envelope_type_name,
            version=version,
            submitter=submitter,
            submission_date="2026-09-09T00:00:00Z",
            description=description,
        )
        
        self.proposals[proposal_id] = proposal
        self.comments[proposal_id] = []
        
        return proposal
    
    def assign_reviewers(
        self,
        proposal_id: str,
        reviewers: List[str],
    ) -> bool:
        """Assign reviewers to proposal.
        
        Args:
            proposal_id: Proposal ID
            reviewers: List of reviewer names
        
        Returns:
            True if successful
        """
        if proposal_id not in self.proposals:
            return False
        
        proposal = self.proposals[proposal_id]
        proposal.assigned_reviewers = reviewers
        proposal.status = ReviewStatus.UNDER_REVIEW
        
        return True
    
    def add_review_comment(
        self,
        proposal_id: str,
        reviewer: str,
        text: str,
        category: str = "general",
        severity: str = "info",
    ) -> ReviewComment:
        """Add a comment to a review.
        
        Args:
            proposal_id: Proposal ID
            reviewer: Reviewer name
            text: Comment text
            category: Comment category
            severity: Comment severity
        
        Returns:
            ReviewComment
        """
        comment_id = f"comment_{len(self.comments.get(proposal_id, [])):04d}"
        
        comment = ReviewComment(
            comment_id=comment_id,
            proposal_id=proposal_id,
            reviewer=reviewer,
            comment_date="2026-09-09T00:00:00Z",
            text=text,
            category=category,
            severity=severity,
        )
        
        if proposal_id not in self.comments:
            self.comments[proposal_id] = []
        
        self.comments[proposal_id].append(comment)
        
        # Update proposal comments
        if proposal_id in self.proposals:
            self.proposals[proposal_id].review_comments.append(text)
        
        return comment
    
    def approve_proposal(
        self,
        proposal_id: str,
        approved_by: List[str],
        conditions: Optional[List[str]] = None,
    ) -> bool:
        """Approve a proposal.
        
        Args:
            proposal_id: Proposal ID
            approved_by: List of approver names
            conditions: Approval conditions
        
        Returns:
            True if successful
        """
        if proposal_id not in self.proposals:
            return False
        
        proposal = self.proposals[proposal_id]
        proposal.status = ReviewStatus.APPROVED if not conditions else ReviewStatus.APPROVED_WITH_CONDITIONS
        proposal.final_decision = ReviewDecision.APPROVED
        
        if conditions:
            proposal.conditions = conditions
            proposal.status = ReviewStatus.APPROVED_WITH_CONDITIONS
        
        # Create log
        self._create_review_log(proposal_id, approved_by, "approved")
        
        return True
    
    def reject_proposal(
        self,
        proposal_id: str,
        reasons: List[str],
    ) -> bool:
        """Reject a proposal.
        
        Args:
            proposal_id: Proposal ID
            reasons: Rejection reasons
        
        Returns:
            True if successful
        """
        if proposal_id not in self.proposals:
            return False
        
        proposal = self.proposals[proposal_id]
        proposal.status = ReviewStatus.REJECTED
        proposal.final_decision = ReviewDecision.REJECTED
        proposal.review_comments.extend(reasons)
        
        # Create log
        self._create_review_log(proposal_id, proposal.assigned_reviewers, "rejected")
        
        return True
    
    def defer_proposal(self, proposal_id: str) -> bool:
        """Defer a proposal for later review.
        
        Args:
            proposal_id: Proposal ID
        
        Returns:
            True if successful
        """
        if proposal_id not in self.proposals:
            return False
        
        proposal = self.proposals[proposal_id]
        proposal.final_decision = ReviewDecision.DEFERRED
        
        return True
    
    def _create_review_log(
        self,
        proposal_id: str,
        approved_by: List[str],
        decision: str,
    ) -> DesignReviewLogEnvelope:
        """Create a review log envelope.
        
        Args:
            proposal_id: Proposal ID
            approved_by: Approvers
            decision: Decision (approved, rejected)
        
        Returns:
            DesignReviewLogEnvelope
        """
        if proposal_id not in self.proposals:
            return None
        
        proposal = self.proposals[proposal_id]
        comments = self.comments.get(proposal_id, [])
        
        critical_comments = sum(
            1 for c in comments if c.severity == "critical"
        )
        concerns = [c.text for c in comments if c.category == "concern"]
        suggestions = [c.text for c in comments if c.category == "suggestion"]
        
        log = DesignReviewLogEnvelope(
            log_id=f"log_{proposal_id}",
            proposal_id=proposal_id,
            proposal_type="new_envelope",
            envelope_type_name=proposal.envelope_type_name,
            version=proposal.version,
            submitter=proposal.submitter,
            submission_date=proposal.submission_date,
            assigned_reviewers=proposal.assigned_reviewers,
            review_status=proposal.status.value,
            total_comments=len(comments),
            critical_comments=critical_comments,
            concerns_raised=concerns,
            suggestions=suggestions,
            decision=decision,
            conditions=proposal.conditions,
            decision_date="2026-09-09T00:00:00Z",
            approved_by=approved_by,
            approval_score=0.9 if decision == "approved" else 0.3,
        )
        
        self.logs[proposal_id] = log
        return log
    
    def get_proposal(self, proposal_id: str) -> Optional[EnvelopeProposal]:
        """Get proposal by ID.
        
        Args:
            proposal_id: Proposal ID
        
        Returns:
            EnvelopeProposal or None
        """
        return self.proposals.get(proposal_id)
    
    def get_review_log(self, proposal_id: str) -> Optional[DesignReviewLogEnvelope]:
        """Get review log for proposal.
        
        Args:
            proposal_id: Proposal ID
        
        Returns:
            DesignReviewLogEnvelope or None
        """
        return self.logs.get(proposal_id)
    
    def get_pending_proposals(self) -> List[EnvelopeProposal]:
        """Get all pending proposals.
        
        Returns:
            List of pending proposals
        """
        return [
            p for p in self.proposals.values()
            if p.status == ReviewStatus.SUBMITTED or p.status == ReviewStatus.UNDER_REVIEW
        ]
    
    def get_approved_proposals(self) -> List[EnvelopeProposal]:
        """Get all approved proposals.
        
        Returns:
            List of approved proposals
        """
        return [
            p for p in self.proposals.values()
            if p.status == ReviewStatus.APPROVED or p.status == ReviewStatus.APPROVED_WITH_CONDITIONS
        ]


# Global singleton
_review_manager = DesignReviewManager()


def get_review_manager() -> DesignReviewManager:
    """Get global review manager."""
    return _review_manager


def submit_envelope_proposal(
    envelope_type_name: str,
    version: int,
    submitter: str,
    description: str = "",
) -> EnvelopeProposal:
    """Submit envelope proposal (convenience function)."""
    return get_review_manager().submit_proposal(
        envelope_type_name, version, submitter, description
    )
