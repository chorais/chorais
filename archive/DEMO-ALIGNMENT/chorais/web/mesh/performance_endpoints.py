"""Mesh performance endpoints (CEIT-2.8.5.2).

FastAPI endpoints for performance metrics and dashboard data.
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional

from fastapi import APIRouter, Depends, HTTPException, Query, status

from chorais.web.rbac.enforcer import enforce_permission
from chorais.web.security.envelope import (
    SecurityEnvelopeRequest,
    get_current_envelope,
)

from .models import get_current_mesh_topology
from .performance_models import (
    PerformanceMetric,
    PerformanceMetricType,
    add_performance_metric,
    clear_performance_metrics,
    create_dashboard_from_topology,
    get_node_performance_metrics,
    get_performance_metrics_store,
    compute_node_summary,
)

router = APIRouter(prefix="/api/mesh/performance", tags=["mesh-performance"])


@router.get("/dashboard")
async def get_performance_dashboard(
    envelope: Optional[SecurityEnvelopeRequest] = Depends(get_current_envelope),
) -> Dict[str, Any]:
    """Get mesh performance dashboard.
    
    Returns summary metrics for all nodes and subsystems.
    """
    enforce_permission(envelope, "read")
    
    topology = get_current_mesh_topology()
    if not topology:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No mesh topology loaded",
        )
    
    node_ids = [n.node_id for n in topology.nodes]
    node_names = {n.node_id: n.node_name for n in topology.nodes}
    
    dashboard = create_dashboard_from_topology(
        topology_id=topology.topology_id,
        node_ids=node_ids,
        node_names=node_names,
    )
    
    return dashboard.to_dict()


@router.get("/dashboard/node/{node_id}")
async def get_node_performance(
    node_id: str,
    envelope: Optional[SecurityEnvelopeRequest] = Depends(get_current_envelope),
) -> Dict[str, Any]:
    """Get performance summary for specific node.
    
    Args:
        node_id: Node ID to query
    
    Returns:
        Node performance summary
    """
    enforce_permission(envelope, "read")
    
    topology = get_current_mesh_topology()
    if not topology:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No mesh topology loaded",
        )
    
    # Find node name
    node = next((n for n in topology.nodes if n.node_id == node_id), None)
    if not node:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Node {node_id} not found",
        )
    
    summary = compute_node_summary(node_id, node.node_name)
    return summary.to_dict()


@router.get("/dashboard/node/{node_id}/metrics")
async def get_node_metrics(
    node_id: str,
    subsystem: Optional[str] = Query(None, description="Filter by subsystem"),
    metric_type: Optional[str] = Query(None, description="Filter by metric type"),
    limit: int = Query(100, ge=1, le=1000),
    envelope: Optional[SecurityEnvelopeRequest] = Depends(get_current_envelope),
) -> Dict[str, Any]:
    """Get raw performance metrics for node.
    
    Args:
        node_id: Node ID to query
        subsystem: Optional subsystem filter (routing, schema, certification, fastlane, provenance)
        metric_type: Optional metric type filter (latency, throughput, validation_time, cache_hit_rate, error_rate)
        limit: Maximum number of metrics to return
    
    Returns:
        Dict with metrics list and count
    """
    enforce_permission(envelope, "read")
    
    all_metrics = get_node_performance_metrics(node_id)
    
    # Apply filters
    filtered = all_metrics
    if subsystem:
        filtered = [m for m in filtered if m.subsystem == subsystem]
    if metric_type:
        filtered = [m for m in filtered if m.metric_type.value == metric_type]
    
    # Limit and return
    result_metrics = filtered[-limit:]
    
    return {
        "node_id": node_id,
        "total_metrics": len(all_metrics),
        "filtered_metrics": len(filtered),
        "returned": len(result_metrics),
        "metrics": [m.to_dict() for m in result_metrics],
    }


@router.post("/metrics")
async def record_performance_metric(
    payload: Dict[str, Any],
    envelope: Optional[SecurityEnvelopeRequest] = Depends(get_current_envelope),
) -> Dict[str, Any]:
    """Record new performance metric.
    
    Args:
        payload: Metric data including metric_type, node_id, subsystem, value, unit
    
    Returns:
        Confirmation with metric ID
    """
    enforce_permission(envelope, "write")
    
    try:
        metric_type = PerformanceMetricType(payload["metric_type"])
        metric = PerformanceMetric(
            metric_type=metric_type,
            node_id=payload["node_id"],
            subsystem=payload["subsystem"],
            value=float(payload["value"]),
            unit=payload.get("unit", ""),
            timestamp_utc=payload.get("timestamp_utc", ""),
            sample_count=int(payload.get("sample_count", 1)),
            min_value=float(payload["min_value"]) if "min_value" in payload else None,
            max_value=float(payload["max_value"]) if "max_value" in payload else None,
        )
        add_performance_metric(metric)
        return {
            "status": "recorded",
            "node_id": metric.node_id,
            "subsystem": metric.subsystem,
            "metric_type": metric.metric_type.value,
        }
    except (KeyError, ValueError) as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid metric data: {e}",
        )


@router.get("/subsystems")
async def list_subsystems(
    envelope: Optional[SecurityEnvelopeRequest] = Depends(get_current_envelope),
) -> Dict[str, Any]:
    """List available subsystems and metric types.
    
    Returns:
        Dict with subsystems and metric types
    """
    enforce_permission(envelope, "read")
    
    return {
        "subsystems": [
            "routing",
            "schema",
            "certification",
            "fastlane",
            "provenance",
        ],
        "metric_types": [
            "latency",
            "throughput",
            "validation_time",
            "cache_hit_rate",
            "error_rate",
        ],
    }


@router.delete("/metrics")
async def clear_metrics(
    envelope: Optional[SecurityEnvelopeRequest] = Depends(get_current_envelope),
) -> Dict[str, Any]:
    """Clear all stored performance metrics.
    
    Returns:
        Confirmation
    """
    enforce_permission(envelope, "admin")
    
    clear_performance_metrics()
    return {"status": "cleared"}
