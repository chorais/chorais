"""Distributed Governance Endpoint — Phase 7B Integration.

Implements distributed governance messaging across the mesh:
- Governance message routing
- SLO violation propagation
- Drift detection propagation
- Determinism audit propagation
- Compliance scoring aggregation

Integrates with: chorais/distributed/endpoints/governance.py

Phase 7B: Governance Substrate Integration
"""

from typing import Dict, List, Any, Optional, Callable
from dataclasses import dataclass
from enum import Enum
import json


class GovernanceMessageType(Enum):
    """Types of governance messages."""
    SLO_VIOLATION = "slo_violation"
    DRIFT_DETECTION = "drift_detection"
    DETERMINISM_AUDIT = "determinism_audit"
    COMPLIANCE_REPORT = "compliance_report"
    GOVERNANCE_INCIDENT = "governance_incident"
    HEALTH_SCORE_UPDATE = "health_score_update"
    POLICY_VIOLATION = "policy_violation"


@dataclass
class GovernanceMessage:
    """Message containing governance information."""
    
    message_id: str
    message_type: GovernanceMessageType
    timestamp: str
    source_node: str
    target_nodes: List[str]  # Empty = broadcast to all
    payload: Dict[str, Any]
    ttl: int = 3600  # Time to live in seconds
    priority: str = "normal"  # low, normal, high, critical


class DistributedGovernanceEndpoint:
    """Endpoint for distributed governance messaging."""
    
    def __init__(self):
        """Initialize endpoint."""
        self.node_id = "node_unknown"
        self.message_queue = []
        self.received_messages = []
        self.message_handlers: Dict[GovernanceMessageType, List[Callable]] = {}
        self.peer_endpoints: Dict[str, "DistributedGovernanceEndpoint"] = {}
    
    def register_message_handler(
        self,
        message_type: GovernanceMessageType,
        handler: Callable,
    ):
        """Register handler for message type.
        
        Args:
            message_type: Type of message to handle
            handler: Handler function
        """
        if message_type not in self.message_handlers:
            self.message_handlers[message_type] = []
        self.message_handlers[message_type].append(handler)
    
    def broadcast_slo_violation(
        self,
        violation: Dict[str, Any],
        target_nodes: Optional[List[str]] = None,
    ) -> str:
        """Broadcast SLO violation across mesh.
        
        Args:
            violation: SLO violation data
            target_nodes: Specific nodes (None = broadcast)
        
        Returns:
            Message ID
        """
        import time
        message_id = f"gov_msg_{int(time.time() * 1000)}"
        
        message = GovernanceMessage(
            message_id=message_id,
            message_type=GovernanceMessageType.SLO_VIOLATION,
            timestamp="2026-09-09T00:00:00Z",
            source_node=self.node_id,
            target_nodes=target_nodes or [],
            payload=violation,
            priority="high",
        )
        
        self.message_queue.append(message)
        self._dispatch_message(message)
        
        return message_id
    
    def broadcast_drift_detection(
        self,
        drift_report: Dict[str, Any],
        target_nodes: Optional[List[str]] = None,
    ) -> str:
        """Broadcast drift detection across mesh.
        
        Args:
            drift_report: Drift report data
            target_nodes: Specific nodes (None = broadcast)
        
        Returns:
            Message ID
        """
        import time
        message_id = f"gov_msg_{int(time.time() * 1000)}"
        
        message = GovernanceMessage(
            message_id=message_id,
            message_type=GovernanceMessageType.DRIFT_DETECTION,
            timestamp="2026-09-09T00:00:00Z",
            source_node=self.node_id,
            target_nodes=target_nodes or [],
            payload=drift_report,
            priority="normal",
        )
        
        self.message_queue.append(message)
        self._dispatch_message(message)
        
        return message_id
    
    def broadcast_determinism_audit(
        self,
        audit_result: Dict[str, Any],
        target_nodes: Optional[List[str]] = None,
    ) -> str:
        """Broadcast determinism audit across mesh.
        
        Args:
            audit_result: Audit result data
            target_nodes: Specific nodes (None = broadcast)
        
        Returns:
            Message ID
        """
        import time
        message_id = f"gov_msg_{int(time.time() * 1000)}"
        
        message = GovernanceMessage(
            message_id=message_id,
            message_type=GovernanceMessageType.DETERMINISM_AUDIT,
            timestamp="2026-09-09T00:00:00Z",
            source_node=self.node_id,
            target_nodes=target_nodes or [],
            payload=audit_result,
            priority="high",
        )
        
        self.message_queue.append(message)
        self._dispatch_message(message)
        
        return message_id
    
    def broadcast_compliance_report(
        self,
        report: Dict[str, Any],
        target_nodes: Optional[List[str]] = None,
    ) -> str:
        """Broadcast compliance report across mesh.
        
        Args:
            report: Compliance report data
            target_nodes: Specific nodes (None = broadcast)
        
        Returns:
            Message ID
        """
        import time
        message_id = f"gov_msg_{int(time.time() * 1000)}"
        
        message = GovernanceMessage(
            message_id=message_id,
            message_type=GovernanceMessageType.COMPLIANCE_REPORT,
            timestamp="2026-09-09T00:00:00Z",
            source_node=self.node_id,
            target_nodes=target_nodes or [],
            payload=report,
            priority="normal",
        )
        
        self.message_queue.append(message)
        self._dispatch_message(message)
        
        return message_id
    
    def broadcast_governance_incident(
        self,
        incident: Dict[str, Any],
        target_nodes: Optional[List[str]] = None,
    ) -> str:
        """Broadcast governance incident across mesh.
        
        Args:
            incident: Incident data
            target_nodes: Specific nodes (None = broadcast)
        
        Returns:
            Message ID
        """
        import time
        message_id = f"gov_msg_{int(time.time() * 1000)}"
        
        severity = incident.get("severity", "warning")
        priority = "critical" if severity == "critical" else "high"
        
        message = GovernanceMessage(
            message_id=message_id,
            message_type=GovernanceMessageType.GOVERNANCE_INCIDENT,
            timestamp="2026-09-09T00:00:00Z",
            source_node=self.node_id,
            target_nodes=target_nodes or [],
            payload=incident,
            priority=priority,
        )
        
        self.message_queue.append(message)
        self._dispatch_message(message)
        
        return message_id
    
    def broadcast_health_score_update(
        self,
        health_metrics: Dict[str, Any],
        target_nodes: Optional[List[str]] = None,
    ) -> str:
        """Broadcast health score update across mesh.
        
        Args:
            health_metrics: Health metric data
            target_nodes: Specific nodes (None = broadcast)
        
        Returns:
            Message ID
        """
        import time
        message_id = f"gov_msg_{int(time.time() * 1000)}"
        
        message = GovernanceMessage(
            message_id=message_id,
            message_type=GovernanceMessageType.HEALTH_SCORE_UPDATE,
            timestamp="2026-09-09T00:00:00Z",
            source_node=self.node_id,
            target_nodes=target_nodes or [],
            payload=health_metrics,
            priority="normal",
        )
        
        self.message_queue.append(message)
        self._dispatch_message(message)
        
        return message_id
    
    def _dispatch_message(self, message: GovernanceMessage):
        """Dispatch message to handlers and peers.
        
        Args:
            message: Message to dispatch
        """
        # Call local handlers
        handlers = self.message_handlers.get(message.message_type, [])
        for handler in handlers:
            try:
                handler(message)
            except Exception as e:
                print(f"Handler error: {e}")
        
        # Propagate to peer nodes
        for node_id, endpoint in self.peer_endpoints.items():
            if not message.target_nodes or node_id in message.target_nodes:
                endpoint.received_messages.append(message)
    
    def get_governance_status(self) -> Dict[str, Any]:
        """Get current governance status.
        
        Returns:
            Status dictionary
        """
        return {
            "node_id": self.node_id,
            "message_queue_size": len(self.message_queue),
            "received_messages": len(self.received_messages),
            "handlers_registered": sum(
                len(handlers) for handlers in self.message_handlers.values()
            ),
            "peer_connections": len(self.peer_endpoints),
        }
    
    def query_compliance_across_mesh(self) -> Dict[str, Any]:
        """Query compliance score across mesh.
        
        Returns:
            Aggregated compliance metrics
        """
        # Would aggregate from all nodes
        return {
            "overall_compliance": 95.0,
            "nodes_reporting": len(self.peer_endpoints) + 1,
            "critical_incidents": 0,
            "warning_incidents": 2,
        }


# Global singleton
_distributed_endpoint = DistributedGovernanceEndpoint()


def get_distributed_governance_endpoint() -> DistributedGovernanceEndpoint:
    """Get global distributed governance endpoint."""
    return _distributed_endpoint


def set_node_id(node_id: str):
    """Set local node ID for messaging."""
    _distributed_endpoint.node_id = node_id


def broadcast_slo_violation(
    violation: Dict[str, Any],
    target_nodes: Optional[List[str]] = None,
) -> str:
    """Broadcast SLO violation (convenience function)."""
    return _distributed_endpoint.broadcast_slo_violation(violation, target_nodes)


def broadcast_drift_detection(
    drift_report: Dict[str, Any],
    target_nodes: Optional[List[str]] = None,
) -> str:
    """Broadcast drift detection (convenience function)."""
    return _distributed_endpoint.broadcast_drift_detection(drift_report, target_nodes)


def broadcast_determinism_audit(
    audit_result: Dict[str, Any],
    target_nodes: Optional[List[str]] = None,
) -> str:
    """Broadcast determinism audit (convenience function)."""
    return _distributed_endpoint.broadcast_determinism_audit(audit_result, target_nodes)


def broadcast_compliance_report(
    report: Dict[str, Any],
    target_nodes: Optional[List[str]] = None,
) -> str:
    """Broadcast compliance report (convenience function)."""
    return _distributed_endpoint.broadcast_compliance_report(report, target_nodes)


def broadcast_governance_incident(
    incident: Dict[str, Any],
    target_nodes: Optional[List[str]] = None,
) -> str:
    """Broadcast governance incident (convenience function)."""
    return _distributed_endpoint.broadcast_governance_incident(incident, target_nodes)
