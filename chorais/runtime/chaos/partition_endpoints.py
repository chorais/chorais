"""
Partition Simulator Endpoints — CEIT-2.8.9
REST API for partition simulation scenarios.
"""

from fastapi import APIRouter, Depends, status
from pydantic import BaseModel
from typing import List, Dict, Optional

from chorais.web.rbac.enforcer import enforce_permission
from chorais.web.security.envelope import get_current_envelope, SecurityEnvelopeRequest

from chorais.runtime.chaos.partition import get_partition_simulator


router = APIRouter(prefix="/api/chaos/partitions", tags=["partition_simulator"])


class HardPartitionRequest(BaseModel):
    """Request to create hard partition."""
    nodes_group_a: List[str]
    nodes_group_b: List[str]
    duration_seconds: int


class SoftPartitionRequest(BaseModel):
    """Request to create soft partition."""
    nodes_group_a: List[str]
    nodes_group_b: List[str]
    duration_seconds: int
    latency_spike_ms: int = 500
    packet_loss_percent: int = 20


class AsymmetricPartitionRequest(BaseModel):
    """Request to create asymmetric partition."""
    source_nodes: List[str]
    target_nodes: List[str]
    duration_seconds: int


@router.post("/hard", status_code=status.HTTP_201_CREATED)
async def create_hard_partition(
    request: HardPartitionRequest,
    envelope: SecurityEnvelopeRequest = Depends(get_current_envelope),
):
    """Create hard partition (bidirectional block)."""
    enforce_permission(envelope, "chaos:partition:write")
    
    simulator = get_partition_simulator()
    partition = simulator.create_hard_partition(
        nodes_group_a=request.nodes_group_a,
        nodes_group_b=request.nodes_group_b,
        duration_seconds=request.duration_seconds,
    )
    
    return {
        "partition_id": partition.partition_id,
        "partition_type": "hard",
        "affected_nodes": partition.affected_nodes,
        "duration_seconds": partition.duration_seconds,
    }


@router.post("/soft", status_code=status.HTTP_201_CREATED)
async def create_soft_partition(
    request: SoftPartitionRequest,
    envelope: SecurityEnvelopeRequest = Depends(get_current_envelope),
):
    """Create soft partition (degraded connectivity)."""
    enforce_permission(envelope, "chaos:partition:write")
    
    simulator = get_partition_simulator()
    partition = simulator.create_soft_partition(
        nodes_group_a=request.nodes_group_a,
        nodes_group_b=request.nodes_group_b,
        duration_seconds=request.duration_seconds,
        latency_spike_ms=request.latency_spike_ms,
        packet_loss_percent=request.packet_loss_percent,
    )
    
    return {
        "partition_id": partition.partition_id,
        "partition_type": "soft",
        "affected_nodes": partition.affected_nodes,
        "duration_seconds": partition.duration_seconds,
        "latency_spike_ms": partition.latency_spike_ms,
        "packet_loss_percent": partition.packet_loss_percent,
    }


@router.post("/asymmetric", status_code=status.HTTP_201_CREATED)
async def create_asymmetric_partition(
    request: AsymmetricPartitionRequest,
    envelope: SecurityEnvelopeRequest = Depends(get_current_envelope),
):
    """Create asymmetric partition (unidirectional block)."""
    enforce_permission(envelope, "chaos:partition:write")
    
    simulator = get_partition_simulator()
    partition = simulator.create_asymmetric_partition(
        source_nodes=request.source_nodes,
        target_nodes=request.target_nodes,
        duration_seconds=request.duration_seconds,
    )
    
    return {
        "partition_id": partition.partition_id,
        "partition_type": "asymmetric",
        "source_nodes": request.source_nodes,
        "target_nodes": request.target_nodes,
        "duration_seconds": partition.duration_seconds,
    }


@router.post("/{partition_id}/activate")
async def activate_partition(
    partition_id: str,
    envelope: SecurityEnvelopeRequest = Depends(get_current_envelope),
):
    """Activate partition."""
    enforce_permission(envelope, "chaos:partition:write")
    
    simulator = get_partition_simulator()
    event = await simulator.activate_partition(partition_id)
    
    return {
        "partition_id": partition_id,
        "event_id": event.event_id,
        "status": "active",
        "affected_nodes": event.affected_nodes,
        "timestamp_utc": event.timestamp_utc,
    }


@router.post("/{partition_id}/heal")
async def heal_partition(
    partition_id: str,
    envelope: SecurityEnvelopeRequest = Depends(get_current_envelope),
):
    """Begin healing partition."""
    enforce_permission(envelope, "chaos:partition:write")
    
    simulator = get_partition_simulator()
    event, recovery = await simulator.heal_partition(partition_id)
    
    return {
        "partition_id": partition_id,
        "event_id": event.event_id,
        "status": "healing",
        "recovery_start_time": recovery.recovery_start_time,
    }


@router.post("/{partition_id}/complete-healing")
async def complete_healing(
    partition_id: str,
    envelope: SecurityEnvelopeRequest = Depends(get_current_envelope),
):
    """Complete partition healing."""
    enforce_permission(envelope, "chaos:partition:write")
    
    simulator = get_partition_simulator()
    event = await simulator.complete_healing(partition_id)
    
    return {
        "partition_id": partition_id,
        "event_id": event.event_id,
        "status": "healed",
        "timestamp_utc": event.timestamp_utc,
    }


@router.get("/edge/{source}/{target}/is-blocked")
async def check_edge_blocked(
    source: str,
    target: str,
    envelope: SecurityEnvelopeRequest = Depends(get_current_envelope),
):
    """Check if edge is blocked by active partition."""
    enforce_permission(envelope, "chaos:partition:read")
    
    simulator = get_partition_simulator()
    is_blocked = simulator.is_edge_partitioned(source, target)
    latency_spike = simulator.get_partition_latency_spike(source, target)
    
    return {
        "source_node": source,
        "target_node": target,
        "is_blocked": is_blocked,
        "latency_spike_ms": latency_spike,
    }


@router.get("/active")
async def list_active_partitions(
    envelope: SecurityEnvelopeRequest = Depends(get_current_envelope),
):
    """List all active partitions."""
    enforce_permission(envelope, "chaos:partition:read")
    
    simulator = get_partition_simulator()
    partitions = await simulator.list_active_partitions()
    
    return {
        "partitions": [
            {
                "partition_id": p.partition_id,
                "partition_type": p.partition_type,
                "affected_nodes": p.affected_nodes,
                "duration_seconds": p.duration_seconds,
            }
            for p in partitions
        ],
        "total_count": len(partitions),
    }
