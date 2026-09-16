#!/usr/bin/env python3
"""Mesh health validator script (CEIT-2.8.5.2).

Autonomous script to validate mesh topology, node health, certification,
fastlane, and provenance integrity across distributed systems.

Usage:
    python scripts/mesh_health_validator.py [--api-url URL] [--output FILE] [--format json|text]
"""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import dataclass, asdict, field
from datetime import datetime, timezone
from enum import Enum
from typing import Any, Dict, List, Optional, Tuple
from urllib.parse import urljoin
import hashlib

try:
    import httpx
except ImportError:
    httpx = None  # type: ignore


class HealthStatus(str, Enum):
    """Overall health check result."""
    
    PASS = "pass"
    WARN = "warn"
    FAIL = "fail"


@dataclass(frozen=True)
class NodeValidation:
    """Validation result for single node."""
    
    node_id: str
    node_name: str
    status: HealthStatus
    checks: Dict[str, Any] = field(default_factory=dict)
    errors: List[str] = field(default_factory=list)
    warnings: List[str] = field(default_factory=list)
    timestamp_utc: str = ""
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to deterministic dict."""
        return {
            "node_id": self.node_id,
            "node_name": self.node_name,
            "status": self.status.value,
            "checks": dict(self.checks),
            "errors": list(self.errors),
            "warnings": list(self.warnings),
            "timestamp_utc": self.timestamp_utc,
        }


@dataclass(frozen=True)
class TopologyValidation:
    """Validation result for mesh topology."""
    
    topology_id: str
    overall_status: HealthStatus
    total_nodes: int = 0
    healthy_nodes: int = 0
    degraded_nodes: int = 0
    unhealthy_nodes: int = 0
    node_results: List[NodeValidation] = field(default_factory=list)
    routing_checks: Dict[str, Any] = field(default_factory=dict)
    certification_checks: Dict[str, Any] = field(default_factory=dict)
    fastlane_checks: Dict[str, Any] = field(default_factory=dict)
    provenance_checks: Dict[str, Any] = field(default_factory=dict)
    global_errors: List[str] = field(default_factory=list)
    global_warnings: List[str] = field(default_factory=list)
    timestamp_utc: str = ""
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to deterministic dict."""
        return {
            "topology_id": self.topology_id,
            "overall_status": self.overall_status.value,
            "total_nodes": self.total_nodes,
            "healthy_nodes": self.healthy_nodes,
            "degraded_nodes": self.degraded_nodes,
            "unhealthy_nodes": self.unhealthy_nodes,
            "node_results": [n.to_dict() for n in self.node_results],
            "routing_checks": dict(self.routing_checks),
            "certification_checks": dict(self.certification_checks),
            "fastlane_checks": dict(self.fastlane_checks),
            "provenance_checks": dict(self.provenance_checks),
            "global_errors": list(self.global_errors),
            "global_warnings": list(self.global_warnings),
            "timestamp_utc": self.timestamp_utc,
        }


class MeshHealthValidator:
    """Validates mesh topology and all subsystem integrations."""
    
    def __init__(self, api_url: str = "http://localhost:8000"):
        """Initialize validator.
        
        Args:
            api_url: Base API URL for mesh endpoints
        """
        self.api_url = api_url
        self.client = None
        self.timestamp_utc = datetime.now(timezone.utc).isoformat()
    
    def _ensure_client(self) -> None:
        """Ensure HTTP client is initialized."""
        if self.client is None:
            if httpx is None:
                raise RuntimeError("httpx not installed. Install with: pip install httpx")
            self.client = httpx.Client(timeout=10.0)
    
    def _get(self, path: str) -> Optional[Dict[str, Any]]:
        """Make GET request to API endpoint.
        
        Args:
            path: API path (relative to base URL)
        
        Returns:
            Response JSON dict or None on error
        """
        try:
            self._ensure_client()
            url = urljoin(self.api_url, path)
            response = self.client.get(url)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            print(f"Error fetching {path}: {e}", file=sys.stderr)
            return None
    
    def _validate_node_health(self, node_data: Dict[str, Any]) -> Tuple[List[str], List[str]]:
        """Validate single node health.
        
        Args:
            node_data: Node metadata dict
        
        Returns:
            (errors, warnings) tuple
        """
        errors: List[str] = []
        warnings: List[str] = []
        
        # Check required fields
        required_fields = ["node_id", "node_name", "node_health", "node_posture", "node_trust_rank"]
        for field_name in required_fields:
            if field_name not in node_data:
                errors.append(f"Missing required field: {field_name}")
        
        # Validate health enum
        valid_health_values = ["healthy", "degraded", "unhealthy", "unknown"]
        if node_data.get("node_health") not in valid_health_values:
            errors.append(f"Invalid node_health: {node_data.get('node_health')}")
        
        # Validate posture enum
        valid_posture_values = ["production", "staging", "restricted", "audit", "open"]
        if node_data.get("node_posture") not in valid_posture_values:
            errors.append(f"Invalid node_posture: {node_data.get('node_posture')}")
        
        # Validate trust rank enum
        valid_trust_values = ["untrusted", "low", "medium", "high"]
        if node_data.get("node_trust_rank") not in valid_trust_values:
            errors.append(f"Invalid node_trust_rank: {node_data.get('node_trust_rank')}")
        
        # Warn if node is degraded/unhealthy
        if node_data.get("node_health") in ["degraded", "unhealthy"]:
            warnings.append(f"Node health is {node_data.get('node_health')}")
        
        # Check schema version
        schema_version = node_data.get("node_schema_version")
        if schema_version and not _is_semver(schema_version):
            warnings.append(f"Schema version not semantic: {schema_version}")
        
        return errors, warnings
    
    def _validate_node_certification(self, node_data: Dict[str, Any]) -> Tuple[List[str], List[str]]:
        """Validate node certification.
        
        Args:
            node_data: Node metadata dict
        
        Returns:
            (errors, warnings) tuple
        """
        errors: List[str] = []
        warnings: List[str] = []
        
        cert = node_data.get("node_certification")
        if not cert:
            return errors, warnings
        
        # Check certificate status
        valid_cert_status = ["issued", "active", "revoked", "expired", "suspended"]
        if cert.get("status") not in valid_cert_status:
            errors.append(f"Invalid certification status: {cert.get('status')}")
        
        # Warn if certificate is not active
        if cert.get("status") != "active":
            warnings.append(f"Certificate status is {cert.get('status')}")
        
        # Check chain integrity
        if cert.get("chain_length", 0) == 0:
            warnings.append("Certificate chain length is 0")
        
        return errors, warnings
    
    def _validate_node_fastlane(self, node_data: Dict[str, Any]) -> Tuple[List[str], List[str]]:
        """Validate node fastlane cache status.
        
        Args:
            node_data: Node metadata dict
        
        Returns:
            (errors, warnings) tuple
        """
        errors: List[str] = []
        warnings: List[str] = []
        
        fastlane = node_data.get("node_fastlane")
        if not fastlane:
            return errors, warnings
        
        # Check cache status
        valid_cache_status = ["warm", "cold", "degraded"]
        if fastlane.get("cache_status") not in valid_cache_status:
            errors.append(f"Invalid fastlane cache_status: {fastlane.get('cache_status')}")
        
        # Warn if cache is cold
        if fastlane.get("cache_status") == "cold":
            warnings.append("Fastlane cache is cold (not warmed)")
        
        # Warn if degraded
        if fastlane.get("cache_status") == "degraded":
            warnings.append("Fastlane cache is degraded")
        
        # Check hit rate
        hit_rate = fastlane.get("cache_hit_rate", 0.0)
        if hit_rate < 0.5:
            warnings.append(f"Low cache hit rate: {hit_rate:.1%}")
        
        return errors, warnings
    
    def _validate_node_routing(self, node_data: Dict[str, Any]) -> Tuple[List[str], List[str]]:
        """Validate node routing edges and plans.
        
        Args:
            node_data: Node metadata dict
        
        Returns:
            (errors, warnings) tuple
        """
        errors: List[str] = []
        warnings: List[str] = []
        
        # Check edges
        outbound_edges = node_data.get("routing_edges_outbound", [])
        inbound_edges = node_data.get("routing_edges_inbound", [])
        
        if len(outbound_edges) == 0:
            warnings.append("No outbound routing edges (isolated node)")
        
        if len(inbound_edges) == 0:
            warnings.append("No inbound routing edges (unreachable node)")
        
        # Validate edge structure
        for edge in outbound_edges:
            if not edge.get("target_node_id"):
                errors.append("Routing edge missing target_node_id")
            if edge.get("edge_weight", 1.0) <= 0:
                errors.append(f"Invalid edge weight: {edge.get('edge_weight')}")
        
        return errors, warnings
    
    def _validate_node_provenance(self, node_data: Dict[str, Any]) -> Tuple[List[str], List[str]]:
        """Validate node provenance chain.
        
        Args:
            node_data: Node metadata dict
        
        Returns:
            (errors, warnings) tuple
        """
        errors: List[str] = []
        warnings: List[str] = []
        
        provenance = node_data.get("node_provenance")
        if not provenance:
            return errors, warnings
        
        # Check chain completeness
        chain_length = provenance.get("chain_length", 0)
        if chain_length == 0:
            warnings.append("Provenance chain is empty")
        
        # Check entry types
        entry_types = provenance.get("entry_types", [])
        if not entry_types:
            warnings.append("No provenance entry types recorded")
        
        return errors, warnings
    
    async def validate_topology(self) -> TopologyValidation:
        """Validate entire mesh topology.
        
        Returns:
            TopologyValidation result
        """
        # Fetch topology
        topo_data = self._get("/api/mesh/topology")
        if not topo_data:
            return TopologyValidation(
                topology_id="unknown",
                overall_status=HealthStatus.FAIL,
                timestamp_utc=self.timestamp_utc,
                global_errors=["Failed to fetch topology"],
            )
        
        topology_id = topo_data.get("topology_id", "unknown")
        
        # Fetch all nodes
        nodes_data = self._get("/api/mesh/nodes")
        if not nodes_data:
            return TopologyValidation(
                topology_id=topology_id,
                overall_status=HealthStatus.FAIL,
                timestamp_utc=self.timestamp_utc,
                global_errors=["Failed to fetch nodes"],
            )
        
        nodes = nodes_data.get("nodes", [])
        
        # Validate each node
        node_results: List[NodeValidation] = []
        healthy_count = 0
        degraded_count = 0
        unhealthy_count = 0
        
        for node_data in nodes:
            errors: List[str] = []
            warnings: List[str] = []
            checks: Dict[str, Any] = {}
            
            node_id = node_data.get("node_id", "unknown")
            node_name = node_data.get("node_name", "unknown")
            node_health = node_data.get("node_health", "unknown")
            
            # Run all validators
            h_errs, h_warns = self._validate_node_health(node_data)
            errors.extend(h_errs)
            warnings.extend(h_warns)
            checks["health"] = {"passed": len(h_errs) == 0}
            
            c_errs, c_warns = self._validate_node_certification(node_data)
            errors.extend(c_errs)
            warnings.extend(c_warns)
            checks["certification"] = {"passed": len(c_errs) == 0}
            
            f_errs, f_warns = self._validate_node_fastlane(node_data)
            errors.extend(f_errs)
            warnings.extend(f_warns)
            checks["fastlane"] = {"passed": len(f_errs) == 0}
            
            r_errs, r_warns = self._validate_node_routing(node_data)
            errors.extend(r_errs)
            warnings.extend(r_warns)
            checks["routing"] = {"passed": len(r_errs) == 0}
            
            p_errs, p_warns = self._validate_node_provenance(node_data)
            errors.extend(p_errs)
            warnings.extend(p_warns)
            checks["provenance"] = {"passed": len(p_errs) == 0}
            
            # Determine node status
            if errors:
                node_status = HealthStatus.FAIL
            elif warnings:
                node_status = HealthStatus.WARN
            else:
                node_status = HealthStatus.PASS
            
            # Count health states
            if node_health == "healthy":
                healthy_count += 1
            elif node_health == "degraded":
                degraded_count += 1
            elif node_health == "unhealthy":
                unhealthy_count += 1
            
            node_results.append(NodeValidation(
                node_id=node_id,
                node_name=node_name,
                status=node_status,
                checks=checks,
                errors=errors,
                warnings=warnings,
                timestamp_utc=self.timestamp_utc,
            ))
        
        # Determine overall status
        has_failures = any(r.status == HealthStatus.FAIL for r in node_results)
        has_warnings = any(r.status == HealthStatus.WARN for r in node_results)
        
        overall_status = (
            HealthStatus.FAIL if has_failures
            else HealthStatus.WARN if has_warnings
            else HealthStatus.PASS
        )
        
        return TopologyValidation(
            topology_id=topology_id,
            overall_status=overall_status,
            total_nodes=len(nodes),
            healthy_nodes=healthy_count,
            degraded_nodes=degraded_count,
            unhealthy_nodes=unhealthy_count,
            node_results=node_results,
            routing_checks={
                "total_nodes": len(nodes),
                "isolated_nodes": sum(1 for r in node_results if "No outbound" in str(r.warnings)),
            },
            certification_checks={
                "total_nodes": len(nodes),
                "inactive_certificates": sum(1 for n in nodes if n.get("node_certification", {}).get("status") != "active"),
            },
            fastlane_checks={
                "total_nodes": len(nodes),
                "cold_caches": sum(1 for n in nodes if n.get("node_fastlane", {}).get("cache_status") == "cold"),
            },
            provenance_checks={
                "total_nodes": len(nodes),
                "empty_chains": sum(1 for n in nodes if n.get("node_provenance", {}).get("chain_length", 0) == 0),
            },
            timestamp_utc=self.timestamp_utc,
        )
    
    def close(self) -> None:
        """Close HTTP client."""
        if self.client:
            self.client.close()


def _is_semver(version: str) -> bool:
    """Check if string looks like semantic version."""
    parts = version.split(".")
    if len(parts) < 3:
        return False
    try:
        for part in parts[:3]:
            int(part)
        return True
    except ValueError:
        return False


def format_text_report(result: TopologyValidation) -> str:
    """Format validation result as human-readable text.
    
    Args:
        result: TopologyValidation result
    
    Returns:
        Formatted text report
    """
    lines: List[str] = []
    
    status_symbol = {
        HealthStatus.PASS: "✓",
        HealthStatus.WARN: "⚠",
        HealthStatus.FAIL: "✗",
    }
    
    lines.append("")
    lines.append("=" * 80)
    lines.append(f"MESH HEALTH VALIDATION REPORT")
    lines.append("=" * 80)
    lines.append("")
    
    # Overall status
    status_sym = status_symbol.get(result.overall_status, "?")
    lines.append(f"Topology: {result.topology_id}")
    lines.append(f"Status: {status_sym} {result.overall_status.value.upper()}")
    lines.append(f"Timestamp: {result.timestamp_utc}")
    lines.append("")
    
    # Node summary
    lines.append("Node Summary:")
    lines.append(f"  Total: {result.total_nodes}")
    lines.append(f"  Healthy: {result.healthy_nodes}")
    lines.append(f"  Degraded: {result.degraded_nodes}")
    lines.append(f"  Unhealthy: {result.unhealthy_nodes}")
    lines.append("")
    
    # Subsystem checks
    if result.routing_checks:
        lines.append("Routing Checks:")
        for key, value in result.routing_checks.items():
            lines.append(f"  {key}: {value}")
        lines.append("")
    
    if result.certification_checks:
        lines.append("Certification Checks:")
        for key, value in result.certification_checks.items():
            lines.append(f"  {key}: {value}")
        lines.append("")
    
    if result.fastlane_checks:
        lines.append("Fastlane Checks:")
        for key, value in result.fastlane_checks.items():
            lines.append(f"  {key}: {value}")
        lines.append("")
    
    if result.provenance_checks:
        lines.append("Provenance Checks:")
        for key, value in result.provenance_checks.items():
            lines.append(f"  {key}: {value}")
        lines.append("")
    
    # Global errors/warnings
    if result.global_errors:
        lines.append("Global Errors:")
        for error in result.global_errors:
            lines.append(f"  ✗ {error}")
        lines.append("")
    
    if result.global_warnings:
        lines.append("Global Warnings:")
        for warning in result.global_warnings:
            lines.append(f"  ⚠ {warning}")
        lines.append("")
    
    # Per-node results
    if result.node_results:
        lines.append("Node Details:")
        lines.append("-" * 80)
        for node_result in result.node_results:
            status_sym = status_symbol.get(node_result.status, "?")
            lines.append(f"{status_sym} {node_result.node_id} ({node_result.node_name})")
            
            if node_result.errors:
                for error in node_result.errors:
                    lines.append(f"    ✗ {error}")
            
            if node_result.warnings:
                for warning in node_result.warnings:
                    lines.append(f"    ⚠ {warning}")
        lines.append("")
    
    lines.append("=" * 80)
    lines.append("")
    
    return "\n".join(lines)


async def main() -> int:
    """Main entry point.
    
    Returns:
        Exit code (0 for PASS, 1 for WARN, 2 for FAIL)
    """
    parser = argparse.ArgumentParser(
        description="Validate mesh topology health and subsystem integration"
    )
    parser.add_argument(
        "--api-url",
        default="http://localhost:8000",
        help="Base API URL for mesh endpoints (default: http://localhost:8000)",
    )
    parser.add_argument(
        "--output",
        help="Output file for results (default: stdout)",
    )
    parser.add_argument(
        "--format",
        choices=["json", "text"],
        default="text",
        help="Output format (default: text)",
    )
    
    args = parser.parse_args()
    
    # Run validation
    validator = MeshHealthValidator(api_url=args.api_url)
    try:
        result = await validator.validate_topology()
    finally:
        validator.close()
    
    # Format output
    if args.format == "json":
        output = json.dumps(result.to_dict(), indent=2)
    else:
        output = format_text_report(result)
    
    # Write output
    if args.output:
        with open(args.output, "w") as f:
            f.write(output)
        print(f"Results written to {args.output}", file=sys.stderr)
    else:
        print(output)
    
    # Return exit code based on status
    if result.overall_status == HealthStatus.FAIL:
        return 2
    elif result.overall_status == HealthStatus.WARN:
        return 1
    else:
        return 0


if __name__ == "__main__":
    import asyncio
    sys.exit(asyncio.run(main()))
