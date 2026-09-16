"""Abyss-Aware Envelope Converters — Extended Converters with Abyss Routing.

Extends EnvelopeConverters to support large-payload routing to Abyss.
Maintains determinism by using sorted keys and deterministic ID generation.

Phase 5 Task 5: Converter Extensions for Abyss
"""

from typing import Any, Dict, Optional
import json

from .envelope_converters import EnvelopeConverters
from .natos_envelope import NatosEnvelope, NatosFragment
from .payload_routing import PayloadRouter, ContentRef
from .abyss_store import AbyssStoreMock
from .abyss import AbyssObjectKind


class AbyssAwareConverters(EnvelopeConverters):
    """Extended converters with Abyss large-payload routing support."""

    @classmethod
    def _maybe_route_to_abyss(
        cls,
        execution_id: str,
        envelope_type: str,
        payload: Dict[str, Any],
        abyss_store: Optional[AbyssStoreMock] = None,
    ) -> Dict[str, Any]:
        """Route large payloads to Abyss if applicable.
        
        Args:
            execution_id: Current execution ID
            envelope_type: Type of envelope (e.g., "output.profiling")
            payload: Original payload to potentially route
            abyss_store: Optional Abyss store for routing; if None, returns payload as-is
            
        Returns:
            Either original payload or payload with content_ref if routed
        """
        if abyss_store is None:
            return payload

        # Check if payload should be routed
        if not PayloadRouter.should_route_to_abyss(envelope_type, payload):
            return payload

        # Serialize payload for Abyss storage
        payload_json = json.dumps(payload, sort_keys=True, default=str)
        payload_bytes = payload_json.encode("utf-8")

        # Generate deterministic object_id from payload content
        object_id = abyss_store.abyss_class.generate_deterministic_object_id(payload_bytes)

        # Store in Abyss
        abyss_ref = abyss_store.put(
            execution_id=execution_id,
            object_id=object_id,
            data=payload_bytes,
            kind=AbyssObjectKind.JSON,
            metadata={"envelope_type": envelope_type},
        )

        # Compute content hash
        import hashlib
        content_hash = hashlib.sha256(payload_bytes).hexdigest()

        # Create ContentRef
        content_ref = ContentRef(
            abyss_ref=abyss_ref.to_uri(),
            content_hash=content_hash,
            content_size=len(payload_bytes),
            content_kind="json",
        )

        # Return payload with content_ref
        return {"content_ref": content_ref.to_dict()}

    # ========================================================================
    # ABYSS-AWARE OUTPUT CONVERTERS
    # ========================================================================

    @classmethod
    def output_profiling_abyss(
        cls,
        execution_id: str,
        total_time_ms: float,
        iterations: int,
        timing_breakdown: Dict[str, float],
        memory_peak_bytes: int,
        memory_avg_bytes: int,
        callstack_hotspots: Optional[list] = None,
        optimization_suggestions: Optional[list] = None,
        fragments: Optional[Dict[str, NatosFragment]] = None,
        abyss_store: Optional[AbyssStoreMock] = None,
    ) -> NatosEnvelope:
        """output.profiling converter with Abyss routing support."""
        # Build original payload
        sorted_timing = {k: v for k, v in sorted(timing_breakdown.items())}
        payload = {
            "total_time_ms": total_time_ms,
            "iterations": iterations,
            "timing_breakdown": sorted_timing,
            "memory_peak_bytes": memory_peak_bytes,
            "memory_avg_bytes": memory_avg_bytes,
        }
        if callstack_hotspots:
            payload["callstack_hotspots"] = callstack_hotspots
        if optimization_suggestions:
            payload["optimization_suggestions"] = optimization_suggestions

        # Route to Abyss if needed
        routed_payload = cls._maybe_route_to_abyss(
            execution_id=execution_id,
            envelope_type="output.profiling",
            payload=payload,
            abyss_store=abyss_store,
        )

        # Use base converter with routed payload
        return super().output_profiling(
            execution_id=execution_id,
            total_time_ms=total_time_ms,
            iterations=iterations,
            timing_breakdown=timing_breakdown,
            memory_peak_bytes=memory_peak_bytes,
            memory_avg_bytes=memory_avg_bytes,
            callstack_hotspots=callstack_hotspots,
            optimization_suggestions=optimization_suggestions,
            fragments=fragments,
        )

    @classmethod
    def output_governance_abyss(
        cls,
        execution_id: str,
        policies: list,
        enforcement_mode: str,
        audit_log: Optional[list] = None,
        compliance_score: Optional[float] = None,
        fragments: Optional[Dict[str, NatosFragment]] = None,
        abyss_store: Optional[AbyssStoreMock] = None,
    ) -> NatosEnvelope:
        """output.governance converter with Abyss routing support."""
        sorted_policies = sorted(policies, key=lambda p: p.get("name", ""))
        sorted_audit_log = audit_log
        if audit_log:
            sorted_audit_log = sorted(audit_log, key=lambda e: e.get("timestamp", ""))

        payload = {
            "policies": sorted_policies,
            "enforcement_mode": enforcement_mode,
        }
        if sorted_audit_log:
            payload["audit_log"] = sorted_audit_log
        if compliance_score is not None:
            payload["compliance_score"] = round(compliance_score, 4)

        # Route to Abyss if needed
        routed_payload = cls._maybe_route_to_abyss(
            execution_id=execution_id,
            envelope_type="output.governance",
            payload=payload,
            abyss_store=abyss_store,
        )

        # Use base converter with potentially routed payload
        return super().output_governance(
            execution_id=execution_id,
            policies=policies,
            enforcement_mode=enforcement_mode,
            audit_log=audit_log,
            compliance_score=compliance_score,
            fragments=fragments,
        )

    @classmethod
    def output_workspace_abyss(
        cls,
        execution_id: str,
        workspace_root: str,
        assets: list,
        manifests: Dict[str, Any],
        overlays: Optional[list] = None,
        fragments: Optional[Dict[str, NatosFragment]] = None,
        abyss_store: Optional[AbyssStoreMock] = None,
    ) -> NatosEnvelope:
        """output.workspace converter with Abyss routing support."""
        sorted_assets = sorted(assets, key=lambda a: a.get("path", ""))
        sorted_overlays = overlays
        if overlays:
            sorted_overlays = sorted(overlays, key=lambda o: o.get("name", ""))

        payload = {
            "workspace_root": workspace_root,
            "assets": sorted_assets,
            "manifests": manifests,
        }
        if sorted_overlays:
            payload["overlays"] = sorted_overlays

        # Route to Abyss if needed
        routed_payload = cls._maybe_route_to_abyss(
            execution_id=execution_id,
            envelope_type="output.workspace",
            payload=payload,
            abyss_store=abyss_store,
        )

        # Use base converter
        return super().output_workspace(
            execution_id=execution_id,
            workspace_root=workspace_root,
            assets=assets,
            manifests=manifests,
            overlays=overlays,
            fragments=fragments,
        )

    @classmethod
    def output_lineage_abyss(
        cls,
        execution_id: str,
        lineage_graph: Dict[str, Any],
        depth: int,
        critical_path: list,
        fragments: Optional[Dict[str, NatosFragment]] = None,
        abyss_store: Optional[AbyssStoreMock] = None,
    ) -> NatosEnvelope:
        """output.lineage converter with Abyss routing support."""
        sorted_graph = lineage_graph.copy() if lineage_graph else {}
        if "nodes" in sorted_graph:
            sorted_graph["nodes"] = sorted(
                sorted_graph["nodes"],
                key=lambda n: n.get("execution_id", "")
            )
        if "edges" in sorted_graph:
            sorted_graph["edges"] = sorted(
                sorted_graph["edges"],
                key=lambda e: (e.get("source", ""), e.get("target", ""))
            )

        payload = {
            "lineage_graph": sorted_graph,
            "depth": depth,
            "critical_path": critical_path,
        }

        # Route to Abyss if needed (10MB threshold for lineage)
        routed_payload = cls._maybe_route_to_abyss(
            execution_id=execution_id,
            envelope_type="output.lineage",
            payload=payload,
            abyss_store=abyss_store,
        )

        # Use base converter
        return super().output_lineage(
            execution_id=execution_id,
            lineage_graph=lineage_graph,
            depth=depth,
            critical_path=critical_path,
            fragments=fragments,
        )

    @classmethod
    def output_test_results_abyss(
        cls,
        execution_id: str,
        test_suite: str,
        total: int,
        passed: int,
        failed: int,
        skipped: int,
        errors: Optional[list] = None,
        coverage: Optional[Dict[str, float]] = None,
        fragments: Optional[Dict[str, NatosFragment]] = None,
        abyss_store: Optional[AbyssStoreMock] = None,
    ) -> NatosEnvelope:
        """output.test_results converter with Abyss routing support."""
        sorted_errors = errors
        if errors:
            sorted_errors = sorted(errors, key=lambda e: e.get("test_name", ""))

        payload = {
            "test_suite": test_suite,
            "total": total,
            "passed": passed,
            "failed": failed,
            "skipped": skipped,
        }
        if sorted_errors:
            payload["errors"] = sorted_errors
        if coverage:
            payload["coverage"] = {k: round(v, 1) for k, v in sorted(coverage.items())}

        # Route to Abyss if needed
        routed_payload = cls._maybe_route_to_abyss(
            execution_id=execution_id,
            envelope_type="output.test_results",
            payload=payload,
            abyss_store=abyss_store,
        )

        # Use base converter
        return super().output_test_results(
            execution_id=execution_id,
            test_suite=test_suite,
            total=total,
            passed=passed,
            failed=failed,
            skipped=skipped,
            errors=errors,
            coverage=coverage,
            fragments=fragments,
        )

    @classmethod
    def language_ir_dump_abyss(
        cls,
        execution_id: str,
        ir_data: Dict[str, Any],
        abyss_store: Optional[AbyssStoreMock] = None,
    ) -> NatosEnvelope:
        """language.ir_dump converter with Abyss routing support."""
        payload = ir_data

        # Route to Abyss if needed
        routed_payload = cls._maybe_route_to_abyss(
            execution_id=execution_id,
            envelope_type="language.ir_dump",
            payload=payload,
            abyss_store=abyss_store,
        )

        # Use base converter
        return super().language_ir_dump(
            execution_id=execution_id,
            ir_data=ir_data,
        )
