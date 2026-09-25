"""
Governance Denial Simulator — CEIT-2.8.9
Simulates governance denials, RBAC failures, policy enforcement,
trust rank collapses, posture degradation, and compliance violations.
"""

from dataclasses import dataclass, field, asdict
from datetime import datetime, timezone
from typing import Dict, List, Set, Optional
import uuid
import json


class DenialType:
    """Governance denial type constants."""
    RBAC_DENIAL = "rbac_denial"
    PERMISSION_REVOCATION = "permission_revocation"
    TRUST_RANK_COLLAPSE = "trust_rank_collapse"
    POSTURE_COLLAPSE = "posture_collapse"
    COMPLIANCE_VIOLATION_STORM = "compliance_violation_storm"
    GOVERNANCE_OVERRIDE_FAILURE = "governance_override_failure"
    GOVERNANCE_DRIFT = "governance_drift"
    GOVERNANCE_CORRUPTION = "governance_corruption"


class DenialStatus:
    """Denial status constants."""
    CREATING = "creating"
    ACTIVE = "active"
    RESOLVING = "resolving"
    RESOLVED = "resolved"
    FAILED = "failed"


@dataclass(frozen=True)
class DenialPolicy:
    """Policy for governance denial."""
    denial_id: str
    denial_type: str
    affected_operations: List[str]  # e.g., ["provider:routing:read", "provider:governance:write"]
    affected_nodes: List[str]
    denial_rate_percent: int  # 0-100: % of requests to deny
    duration_seconds: int
    cascade_denials: bool = False  # Deny operations triggered by denied operations
    created_at: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat().replace('+00:00', 'Z'))
    
    def to_json(self) -> str:
        """Deterministic JSON serialization."""
        return json.dumps(asdict(self), sort_keys=True)


@dataclass(frozen=True)
class GovernanceViolation:
    """Individual governance violation."""
    violation_id: str
    denial_id: str
    violation_type: str
    timestamp_utc: str
    operation: str  # e.g., "provider:routing:read"
    node_id: Optional[str]
    reason: str
    severity: str  # info, warn, critical
    
    def to_json(self) -> str:
        """Deterministic JSON serialization."""
        return json.dumps(asdict(self), sort_keys=True)


@dataclass(frozen=True)
class DenialEvent:
    """Event triggered by governance denial."""
    event_id: str
    denial_id: str
    event_type: str  # denial_activated, denial_request_denied, denial_cascaded, denial_resolved
    timestamp_utc: str
    affected_operations: List[str]
    affected_nodes: List[str]
    total_denials_issued: int
    severity: str  # info, warn, critical
    description: str
    
    def to_json(self) -> str:
        """Deterministic JSON serialization."""
        return json.dumps(asdict(self), sort_keys=True)


@dataclass
class DenialRecoveryMetrics:
    """Metrics on denial recovery."""
    denial_id: str
    recovery_start_time: str
    recovery_end_time: Optional[str]
    operations_restored: int
    permissions_reinstated: int
    trust_rank_restored: bool
    posture_restored: bool
    total_recovery_time_ms: Optional[int]
    cascading_denials_triggered: int
    recovery_success: bool
    recovery_obstacles: List[str]


class GovernanceDenialSimulator:
    """Simulates governance denials and compliance violations."""
    
    def __init__(self):
        """Initialize governance denial simulator."""
        self.denials: Dict[str, DenialPolicy] = {}
        self.denial_status: Dict[str, str] = {}
        self.violations: Dict[str, List[GovernanceViolation]] = {}
        self.denial_events: Dict[str, List[DenialEvent]] = {}
        self.denial_recovery: Dict[str, DenialRecoveryMetrics] = {}
        self.operation_denial_map: Dict[str, Set[str]] = {}  # operation → denial IDs
        self.node_denial_map: Dict[str, Set[str]] = {}  # node → denial IDs
        self.denial_request_count: Dict[str, int] = {}  # denial_id → count
    
    def create_rbac_denial(
        self,
        affected_operations: List[str],
        affected_nodes: List[str],
        duration_seconds: int,
        denial_rate_percent: int = 100,
        cascade_denials: bool = False,
    ) -> DenialPolicy:
        """Create RBAC denial scenario."""
        denial_id = f"denial_{uuid.uuid4().hex[:12]}"
        
        denial = DenialPolicy(
            denial_id=denial_id,
            denial_type=DenialType.RBAC_DENIAL,
            affected_operations=affected_operations,
            affected_nodes=affected_nodes,
            denial_rate_percent=denial_rate_percent,
            duration_seconds=duration_seconds,
            cascade_denials=cascade_denials,
        )
        
        self.denials[denial_id] = denial
        self.denial_status[denial_id] = DenialStatus.CREATING
        self.violations[denial_id] = []
        self.denial_events[denial_id] = []
        self.denial_request_count[denial_id] = 0
        
        # Register operations
        for op in affected_operations:
            if op not in self.operation_denial_map:
                self.operation_denial_map[op] = set()
            self.operation_denial_map[op].add(denial_id)
        
        # Register nodes
        for node in affected_nodes:
            if node not in self.node_denial_map:
                self.node_denial_map[node] = set()
            self.node_denial_map[node].add(denial_id)
        
        return denial
    
    def create_trust_rank_collapse(
        self,
        affected_nodes: List[str],
        duration_seconds: int,
    ) -> DenialPolicy:
        """Create trust rank collapse scenario."""
        denial_id = f"denial_{uuid.uuid4().hex[:12]}"
        
        denial = DenialPolicy(
            denial_id=denial_id,
            denial_type=DenialType.TRUST_RANK_COLLAPSE,
            affected_operations=["provider:governance:read", "provider:certification:read"],
            affected_nodes=affected_nodes,
            denial_rate_percent=100,
            duration_seconds=duration_seconds,
            cascade_denials=True,
        )
        
        self.denials[denial_id] = denial
        self.denial_status[denial_id] = DenialStatus.CREATING
        self.violations[denial_id] = []
        self.denial_events[denial_id] = []
        self.denial_request_count[denial_id] = 0
        
        for op in denial.affected_operations:
            if op not in self.operation_denial_map:
                self.operation_denial_map[op] = set()
            self.operation_denial_map[op].add(denial_id)
        
        for node in affected_nodes:
            if node not in self.node_denial_map:
                self.node_denial_map[node] = set()
            self.node_denial_map[node].add(denial_id)
        
        return denial
    
    def create_compliance_violation_storm(
        self,
        affected_operations: List[str],
        affected_nodes: List[str],
        duration_seconds: int,
        violation_rate_percent: int = 50,
    ) -> DenialPolicy:
        """Create compliance violation storm scenario."""
        denial_id = f"denial_{uuid.uuid4().hex[:12]}"
        
        denial = DenialPolicy(
            denial_id=denial_id,
            denial_type=DenialType.COMPLIANCE_VIOLATION_STORM,
            affected_operations=affected_operations,
            affected_nodes=affected_nodes,
            denial_rate_percent=violation_rate_percent,
            duration_seconds=duration_seconds,
            cascade_denials=True,
        )
        
        self.denials[denial_id] = denial
        self.denial_status[denial_id] = DenialStatus.CREATING
        self.violations[denial_id] = []
        self.denial_events[denial_id] = []
        self.denial_request_count[denial_id] = 0
        
        for op in affected_operations:
            if op not in self.operation_denial_map:
                self.operation_denial_map[op] = set()
            self.operation_denial_map[op].add(denial_id)
        
        for node in affected_nodes:
            if node not in self.node_denial_map:
                self.node_denial_map[node] = set()
            self.node_denial_map[node].add(denial_id)
        
        return denial
    
    async def activate_denial(self, denial_id: str) -> DenialEvent:
        """Activate denial scenario."""
        if denial_id not in self.denials:
            raise ValueError(f"Denial {denial_id} not found")
        
        denial = self.denials[denial_id]
        self.denial_status[denial_id] = DenialStatus.ACTIVE
        
        now = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
        event = DenialEvent(
            event_id=f"event_{uuid.uuid4().hex[:12]}",
            denial_id=denial_id,
            event_type="denial_activated",
            timestamp_utc=now,
            affected_operations=denial.affected_operations,
            affected_nodes=denial.affected_nodes,
            total_denials_issued=0,
            severity="critical",
            description=f"Governance denial {denial.denial_type} activated on {len(denial.affected_nodes)} nodes",
        )
        
        self.denial_events[denial_id].append(event)
        return event
    
    async def check_operation_allowed(
        self,
        operation: str,
        node_id: Optional[str] = None,
    ) -> tuple[bool, Optional[GovernanceViolation]]:
        """Check if operation is allowed under current denials."""
        import random
        
        # Cascading denials deny ANY operation on affected nodes
        if node_id:
            for denial_id in sorted(self.node_denial_map.get(node_id, set())):
                if self.denial_status.get(denial_id) != DenialStatus.ACTIVE:
                    continue
                
                denial = self.denials[denial_id]
                if not denial.cascade_denials:
                    continue
                
                if random.randint(0, 99) < denial.denial_rate_percent:
                    self.denial_request_count[denial_id] = self.denial_request_count.get(denial_id, 0) + 1
                    
                    now = datetime.now(timezone.utc).isoformat().replace('+00:00', 'Z')
                    violation = GovernanceViolation(
                        violation_id=f"vio_{uuid.uuid4().hex[:12]}",
                        denial_id=denial_id,
                        violation_type=denial.denial_type,
                        timestamp_utc=now,
                        operation=operation,
                        node_id=node_id,
                        reason=f"Cascading governance denial {denial.denial_type} active on node",
                        severity="warn",
                    )
                    
                    self.violations[denial_id].append(violation)
                    return False, violation
        
        if operation not in self.operation_denial_map:
            return True, None
        
        for denial_id in self.operation_denial_map[operation]:
            if self.denial_status.get(denial_id) != DenialStatus.ACTIVE:
                continue
            
            denial = self.denials[denial_id]
            
            # Check node match
            if node_id and node_id not in denial.affected_nodes:
                continue
            
            # Check denial rate
            if random.randint(0, 99) < denial.denial_rate_percent:
                self.denial_request_count[denial_id] = self.denial_request_count.get(denial_id, 0) + 1
                
                now = datetime.now(timezone.utc).isoformat().replace('+00:00', 'Z')
                violation = GovernanceViolation(
                    violation_id=f"vio_{uuid.uuid4().hex[:12]}",
                    denial_id=denial_id,
                    violation_type=denial.denial_type,
                    timestamp_utc=now,
                    operation=operation,
                    node_id=node_id,
                    reason=f"Governance denial {denial.denial_type} active",
                    severity="warn",
                )
                
                self.violations[denial_id].append(violation)
                return False, violation
        
        return True, None
    
    async def resolve_denial(self, denial_id: str) -> tuple[DenialEvent, DenialRecoveryMetrics]:
        """Begin resolving denial scenario."""
        if denial_id not in self.denials:
            raise ValueError(f"Denial {denial_id} not found")
        
        self.denial_status[denial_id] = DenialStatus.RESOLVING
        
        denial = self.denials[denial_id]
        now = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
        
        event = DenialEvent(
            event_id=f"event_{uuid.uuid4().hex[:12]}",
            denial_id=denial_id,
            event_type="denial_resolving",
            timestamp_utc=now,
            affected_operations=denial.affected_operations,
            affected_nodes=denial.affected_nodes,
            total_denials_issued=self.denial_request_count.get(denial_id, 0),
            severity="warn",
            description=f"Governance denial {denial_id} resolving",
        )
        
        self.denial_events[denial_id].append(event)
        
        # Create recovery metrics
        recovery = DenialRecoveryMetrics(
            denial_id=denial_id,
            recovery_start_time=now,
            recovery_end_time=None,
            operations_restored=0,
            permissions_reinstated=0,
            trust_rank_restored=False,
            posture_restored=False,
            total_recovery_time_ms=None,
            cascading_denials_triggered=len([v for v in self.violations.get(denial_id, []) if denial.cascade_denials]),
            recovery_success=False,
            recovery_obstacles=[],
        )
        
        self.denial_recovery[denial_id] = recovery
        
        return event, recovery
    
    async def complete_resolution(self, denial_id: str) -> DenialEvent:
        """Complete denial resolution."""
        if denial_id not in self.denials:
            raise ValueError(f"Denial {denial_id} not found")
        
        self.denial_status[denial_id] = DenialStatus.RESOLVED
        
        denial = self.denials[denial_id]
        now = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
        
        event = DenialEvent(
            event_id=f"event_{uuid.uuid4().hex[:12]}",
            denial_id=denial_id,
            event_type="denial_resolved",
            timestamp_utc=now,
            affected_operations=denial.affected_operations,
            affected_nodes=denial.affected_nodes,
            total_denials_issued=self.denial_request_count.get(denial_id, 0),
            severity="info",
            description=f"Governance denial {denial_id} fully resolved; operations restored",
        )
        
        self.denial_events[denial_id].append(event)
        
        # Update recovery metrics
        if denial_id in self.denial_recovery:
            recovery = self.denial_recovery[denial_id]
            start_ms = int(datetime.fromisoformat(recovery.recovery_start_time.replace('Z', '+00:00')).timestamp() * 1000)
            end_ms = int(datetime.fromisoformat(now.replace('Z', '+00:00')).timestamp() * 1000)
            
            self.denial_recovery[denial_id] = DenialRecoveryMetrics(
                denial_id=denial_id,
                recovery_start_time=recovery.recovery_start_time,
                recovery_end_time=now,
                operations_restored=len(denial.affected_operations),
                permissions_reinstated=len(denial.affected_nodes),
                trust_rank_restored=True,
                posture_restored=True,
                total_recovery_time_ms=end_ms - start_ms,
                cascading_denials_triggered=recovery.cascading_denials_triggered,
                recovery_success=True,
                recovery_obstacles=recovery.recovery_obstacles,
            )
        
        return event
    
    def get_denials_for_operation(self, operation: str) -> List[DenialPolicy]:
        """Get all active denials affecting an operation."""
        if operation not in self.operation_denial_map:
            return []
        
        return [
            self.denials[d] for d in self.operation_denial_map[operation]
            if self.denial_status.get(d) == DenialStatus.ACTIVE
        ]
    
    def get_denials_for_node(self, node_id: str) -> List[DenialPolicy]:
        """Get all active denials affecting a node."""
        if node_id not in self.node_denial_map:
            return []
        
        return [
            self.denials[d] for d in self.node_denial_map[node_id]
            if self.denial_status.get(d) == DenialStatus.ACTIVE
        ]
    
    async def list_active_denials(self) -> List[DenialPolicy]:
        """List all active denial scenarios."""
        return [
            d for d in self.denials.values()
            if self.denial_status.get(d.denial_id) == DenialStatus.ACTIVE
        ]


# Global singleton
_denial_simulator: Optional[GovernanceDenialSimulator] = None

def get_denial_simulator() -> GovernanceDenialSimulator:
    """Get global governance denial simulator."""
    global _denial_simulator
    if _denial_simulator is None:
        _denial_simulator = GovernanceDenialSimulator()
    return _denial_simulator

def reset_denial_simulator() -> None:
    """Reset global governance denial simulator for testing."""
    global _denial_simulator
    _denial_simulator = GovernanceDenialSimulator()
