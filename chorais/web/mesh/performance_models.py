"""Mesh performance metrics models (CEIT-2.8.5.2).

Performance tracking for mesh operations: latency, throughput, validation times.
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import Any, Dict, FrozenSet, List, Optional


class PerformanceMetricType(str, Enum):
    """Type of performance metric."""
    
    LATENCY = "latency"  # milliseconds
    THROUGHPUT = "throughput"  # operations per second
    VALIDATION_TIME = "validation_time"  # milliseconds
    CACHE_HIT_RATE = "cache_hit_rate"  # percentage 0-100
    ERROR_RATE = "error_rate"  # percentage 0-100


@dataclass(frozen=True)
class PerformanceMetric:
    """Single performance metric measurement."""
    
    metric_type: PerformanceMetricType
    node_id: str
    subsystem: str  # "routing", "schema", "certification", "fastlane", "provenance"
    value: float
    unit: str
    timestamp_utc: str
    sample_count: int = 1
    min_value: Optional[float] = None
    max_value: Optional[float] = None
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dict."""
        return {
            "metric_type": self.metric_type.value,
            "node_id": self.node_id,
            "subsystem": self.subsystem,
            "value": self.value,
            "unit": self.unit,
            "timestamp_utc": self.timestamp_utc,
            "sample_count": self.sample_count,
            "min_value": self.min_value,
            "max_value": self.max_value,
        }


@dataclass(frozen=True)
class NodePerformanceSummary:
    """Performance summary for single node."""
    
    node_id: str
    node_name: str
    routing_latency_avg: float = 0.0  # milliseconds
    routing_throughput: float = 0.0  # ops/sec
    schema_validation_time: float = 0.0  # milliseconds
    certification_validation_time: float = 0.0  # milliseconds
    fastlane_hit_rate: float = 0.0  # 0-100%
    provenance_event_time: float = 0.0  # milliseconds
    error_rate: float = 0.0  # 0-100%
    last_updated: str = ""
    sample_count: int = 0
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dict."""
        return {
            "node_id": self.node_id,
            "node_name": self.node_name,
            "routing_latency_avg": self.routing_latency_avg,
            "routing_throughput": self.routing_throughput,
            "schema_validation_time": self.schema_validation_time,
            "certification_validation_time": self.certification_validation_time,
            "fastlane_hit_rate": self.fastlane_hit_rate,
            "provenance_event_time": self.provenance_event_time,
            "error_rate": self.error_rate,
            "last_updated": self.last_updated,
            "sample_count": self.sample_count,
        }


@dataclass(frozen=True)
class MeshPerformanceDashboard:
    """Overall mesh performance dashboard."""
    
    topology_id: str
    total_nodes: int = 0
    avg_routing_latency: float = 0.0
    avg_schema_validation_time: float = 0.0
    avg_certification_validation_time: float = 0.0
    avg_fastlane_hit_rate: float = 0.0
    avg_provenance_event_time: float = 0.0
    avg_error_rate: float = 0.0
    node_summaries: List[NodePerformanceSummary] = field(default_factory=list)
    metrics: List[PerformanceMetric] = field(default_factory=list)
    timestamp_utc: str = ""
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dict."""
        return {
            "topology_id": self.topology_id,
            "total_nodes": self.total_nodes,
            "avg_routing_latency": self.avg_routing_latency,
            "avg_schema_validation_time": self.avg_schema_validation_time,
            "avg_certification_validation_time": self.avg_certification_validation_time,
            "avg_fastlane_hit_rate": self.avg_fastlane_hit_rate,
            "avg_provenance_event_time": self.avg_provenance_event_time,
            "avg_error_rate": self.avg_error_rate,
            "node_summaries": [s.to_dict() for s in self.node_summaries],
            "metrics": [m.to_dict() for m in self.metrics],
            "timestamp_utc": self.timestamp_utc,
        }


# Global context managers for performance metrics store
_performance_metrics_store: Dict[str, List[PerformanceMetric]] = {}


def get_performance_metrics_store() -> Dict[str, List[PerformanceMetric]]:
    """Get global metrics store."""
    return _performance_metrics_store


def clear_performance_metrics() -> None:
    """Clear all stored metrics."""
    global _performance_metrics_store
    _performance_metrics_store.clear()


def add_performance_metric(metric: PerformanceMetric) -> None:
    """Add metric to store.
    
    Args:
        metric: PerformanceMetric to add
    """
    store = get_performance_metrics_store()
    key = f"{metric.node_id}:{metric.subsystem}"
    if key not in store:
        store[key] = []
    store[key].append(metric)


def get_node_performance_metrics(node_id: str) -> List[PerformanceMetric]:
    """Get all metrics for node.
    
    Args:
        node_id: Node ID to query
    
    Returns:
        List of PerformanceMetric
    """
    store = get_performance_metrics_store()
    result: List[PerformanceMetric] = []
    for key, metrics in store.items():
        if key.startswith(node_id + ":"):
            result.extend(metrics)
    return result


def compute_node_summary(node_id: str, node_name: str) -> NodePerformanceSummary:
    """Compute performance summary for node from metrics.
    
    Args:
        node_id: Node ID
        node_name: Node name
    
    Returns:
        NodePerformanceSummary
    """
    metrics = get_node_performance_metrics(node_id)
    
    # Compute averages by metric type
    routing_latencies = [m.value for m in metrics if m.metric_type == PerformanceMetricType.LATENCY and m.subsystem == "routing"]
    routing_latency_avg = sum(routing_latencies) / len(routing_latencies) if routing_latencies else 0.0
    
    routing_throughputs = [m.value for m in metrics if m.metric_type == PerformanceMetricType.THROUGHPUT and m.subsystem == "routing"]
    routing_throughput = sum(routing_throughputs) / len(routing_throughputs) if routing_throughputs else 0.0
    
    schema_validation_times = [m.value for m in metrics if m.subsystem == "schema"]
    schema_validation_time = sum(schema_validation_times) / len(schema_validation_times) if schema_validation_times else 0.0
    
    cert_validation_times = [m.value for m in metrics if m.subsystem == "certification"]
    cert_validation_time = sum(cert_validation_times) / len(cert_validation_times) if cert_validation_times else 0.0
    
    fastlane_hit_rates = [m.value for m in metrics if m.subsystem == "fastlane" and m.metric_type == PerformanceMetricType.CACHE_HIT_RATE]
    fastlane_hit_rate = sum(fastlane_hit_rates) / len(fastlane_hit_rates) if fastlane_hit_rates else 0.0
    
    provenance_times = [m.value for m in metrics if m.subsystem == "provenance"]
    provenance_event_time = sum(provenance_times) / len(provenance_times) if provenance_times else 0.0
    
    error_rates = [m.value for m in metrics if m.metric_type == PerformanceMetricType.ERROR_RATE]
    error_rate = sum(error_rates) / len(error_rates) if error_rates else 0.0
    
    return NodePerformanceSummary(
        node_id=node_id,
        node_name=node_name,
        routing_latency_avg=routing_latency_avg,
        routing_throughput=routing_throughput,
        schema_validation_time=schema_validation_time,
        certification_validation_time=cert_validation_time,
        fastlane_hit_rate=fastlane_hit_rate,
        provenance_event_time=provenance_event_time,
        error_rate=error_rate,
        last_updated=datetime.now(timezone.utc).isoformat(),
        sample_count=len(metrics),
    )


def create_dashboard_from_topology(topology_id: str, node_ids: List[str], node_names: Dict[str, str]) -> MeshPerformanceDashboard:
    """Create performance dashboard from topology.
    
    Args:
        topology_id: Topology ID
        node_ids: List of node IDs
        node_names: Dict mapping node_id to node_name
    
    Returns:
        MeshPerformanceDashboard
    """
    summaries = [
        compute_node_summary(nid, node_names.get(nid, nid))
        for nid in node_ids
    ]
    
    # Compute averages across all nodes
    avg_routing_latency = (
        sum(s.routing_latency_avg for s in summaries) / len(summaries)
        if summaries else 0.0
    )
    avg_schema_validation = (
        sum(s.schema_validation_time for s in summaries) / len(summaries)
        if summaries else 0.0
    )
    avg_cert_validation = (
        sum(s.certification_validation_time for s in summaries) / len(summaries)
        if summaries else 0.0
    )
    avg_fastlane_hit_rate = (
        sum(s.fastlane_hit_rate for s in summaries) / len(summaries)
        if summaries else 0.0
    )
    avg_provenance_time = (
        sum(s.provenance_event_time for s in summaries) / len(summaries)
        if summaries else 0.0
    )
    avg_error_rate = (
        sum(s.error_rate for s in summaries) / len(summaries)
        if summaries else 0.0
    )
    
    # Collect all metrics
    all_metrics: List[PerformanceMetric] = []
    for nid in node_ids:
        all_metrics.extend(get_node_performance_metrics(nid))
    
    return MeshPerformanceDashboard(
        topology_id=topology_id,
        total_nodes=len(node_ids),
        avg_routing_latency=avg_routing_latency,
        avg_schema_validation_time=avg_schema_validation,
        avg_certification_validation_time=avg_cert_validation,
        avg_fastlane_hit_rate=avg_fastlane_hit_rate,
        avg_provenance_event_time=avg_provenance_time,
        avg_error_rate=avg_error_rate,
        node_summaries=summaries,
        metrics=all_metrics,
        timestamp_utc=datetime.now(timezone.utc).isoformat(),
    )
