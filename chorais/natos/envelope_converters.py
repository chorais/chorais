"""Envelope Converters — Refactor Existing Envelopes to NatosEnvelope.

Provides factory functions to convert existing Chorais envelope formats
to NatosEnvelope, ensuring determinism and preserving all semantics.
"""

from typing import Any, Dict, Optional
from datetime import datetime, timezone
import hashlib
import json

from .natos_envelope import (
    NatosEnvelope,
    NatosEnvelopeKind,
    NatosEnvelopeType,
    NatosFragment,
    HydrationMode,
)
from .execution_identity import ExecutionIdentity, compute_input_hash, compute_registry_hash


class EnvelopeConverters:
    """Factory methods for converting Chorais envelopes to NatosEnvelope."""

    @staticmethod
    def _compute_trace_hash(data: Dict[str, Any]) -> str:
        """Compute deterministic trace hash."""
        json_str = json.dumps(data, sort_keys=True, default=str)
        return hashlib.sha256(json_str.encode()).hexdigest()

    @staticmethod
    def _compute_envelope_id(kind: str, type_str: str, suffix: str = "") -> str:
        """Compute deterministic envelope ID."""
        components = [kind, type_str, suffix]
        id_str = ":".join(c for c in components if c)
        hash_part = hashlib.sha256(id_str.encode()).hexdigest()[:16]
        return f"natos-{hash_part}"

    @staticmethod
    def _now() -> str:
        """Get current ISO timestamp."""
        return datetime.now(timezone.utc).isoformat()

    # ========================================================================
    # RUNTIME ENVELOPES
    # ========================================================================

    @classmethod
    def runtime_success(
        cls,
        execution_id: str,
        payload: Dict[str, Any],
        trace_data: Optional[Dict[str, Any]] = None,
        fragments: Optional[Dict[str, NatosFragment]] = None,
    ) -> NatosEnvelope:
        """Convert to runtime.success envelope."""
        trace_data = trace_data or {}
        trace_hash = cls._compute_trace_hash(trace_data)
        envelope_id = cls._compute_envelope_id("runtime", "success", execution_id[:8])

        return NatosEnvelope.create(
            envelope_kind=NatosEnvelopeKind.RUNTIME,
            envelope_type=NatosEnvelopeType.RUNTIME_SUCCESS,
            envelope_id=envelope_id,
            trace_hash=trace_hash,
            metadata={
                "execution_id": execution_id,
                "status": "success",
                "generator": "chorais-runtime",
            },
            payload=payload,
            fragments=fragments,
        )

    @classmethod
    def runtime_error(
        cls,
        execution_id: str,
        error_type: str,
        error_message: str,
        error_details: Optional[Dict[str, Any]] = None,
        trace_data: Optional[Dict[str, Any]] = None,
        fragments: Optional[Dict[str, NatosFragment]] = None,
    ) -> NatosEnvelope:
        """Convert to runtime.error envelope."""
        trace_data = trace_data or {}
        trace_hash = cls._compute_trace_hash(trace_data)
        envelope_id = cls._compute_envelope_id("runtime", "error", execution_id[:8])

        return NatosEnvelope.create(
            envelope_kind=NatosEnvelopeKind.RUNTIME,
            envelope_type=NatosEnvelopeType.RUNTIME_ERROR,
            envelope_id=envelope_id,
            trace_hash=trace_hash,
            metadata={
                "execution_id": execution_id,
                "status": "error",
                "error_type": error_type,
                "generator": "chorais-runtime",
            },
            payload={
                "error_message": error_message,
                "error_details": error_details or {},
            },
            fragments=fragments,
        )

    @classmethod
    def runtime_replay(
        cls,
        execution_id: str,
        original_execution_id: str,
        payload: Dict[str, Any],
        trace_data: Optional[Dict[str, Any]] = None,
    ) -> NatosEnvelope:
        """Convert to runtime.replay envelope."""
        trace_data = trace_data or {}
        trace_hash = cls._compute_trace_hash(trace_data)
        envelope_id = cls._compute_envelope_id("runtime", "replay", execution_id[:8])

        return NatosEnvelope.create(
            envelope_kind=NatosEnvelopeKind.RUNTIME,
            envelope_type=NatosEnvelopeType.RUNTIME_REPLAY,
            envelope_id=envelope_id,
            trace_hash=trace_hash,
            metadata={
                "execution_id": execution_id,
                "original_execution_id": original_execution_id,
                "status": "replay",
                "generator": "chorais-runtime",
            },
            payload=payload,
        )

    # ========================================================================
    # LANGUAGE ENVELOPES
    # ========================================================================

    @classmethod
    def language_explain(
        cls,
        execution_id: str,
        target: str,
        explanation: str,
        explanation_data: Optional[Dict[str, Any]] = None,
    ) -> NatosEnvelope:
        """Convert to language.explain envelope."""
        envelope_id = cls._compute_envelope_id("language", "explain", target)

        return NatosEnvelope.create(
            envelope_kind=NatosEnvelopeKind.LANGUAGE,
            envelope_type=NatosEnvelopeType.LANGUAGE_EXPLAIN,
            envelope_id=envelope_id,
            trace_hash="",  # No trace for static explanations
            metadata={
                "execution_id": execution_id,
                "target": target,
                "generator": "chorais-language",
            },
            payload={
                "explanation": explanation,
                **(explanation_data or {}),
            },
        )

    @classmethod
    def language_ir_dump(
        cls,
        execution_id: str,
        ir_data: Dict[str, Any],
    ) -> NatosEnvelope:
        """Convert to language.ir_dump envelope."""
        trace_hash = cls._compute_trace_hash(ir_data)
        envelope_id = cls._compute_envelope_id("language", "ir_dump", execution_id[:8])

        return NatosEnvelope.create(
            envelope_kind=NatosEnvelopeKind.LANGUAGE,
            envelope_type=NatosEnvelopeType.LANGUAGE_IR_DUMP,
            envelope_id=envelope_id,
            trace_hash=trace_hash,
            metadata={
                "execution_id": execution_id,
                "generator": "chorais-ir",
            },
            payload=ir_data,
        )

    @classmethod
    def language_effective_ir_dump(
        cls,
        execution_id: str,
        effective_ir_data: Dict[str, Any],
    ) -> NatosEnvelope:
        """Convert to language.effective_ir_dump envelope."""
        trace_hash = cls._compute_trace_hash(effective_ir_data)
        envelope_id = cls._compute_envelope_id("language", "effective_ir_dump", execution_id[:8])

        return NatosEnvelope.create(
            envelope_kind=NatosEnvelopeKind.LANGUAGE,
            envelope_type=NatosEnvelopeType.LANGUAGE_EFFECTIVE_IR_DUMP,
            envelope_id=envelope_id,
            trace_hash=trace_hash,
            metadata={
                "execution_id": execution_id,
                "generator": "chorais-effective-ir",
            },
            payload=effective_ir_data,
        )

    # ========================================================================
    # REGISTRY ENVELOPES
    # ========================================================================

    @classmethod
    def registry_persona(
        cls,
        execution_id: str,
        persona_id: str,
        persona_data: Dict[str, Any],
    ) -> NatosEnvelope:
        """Convert to registry.persona envelope."""
        trace_hash = cls._compute_trace_hash(persona_data)
        envelope_id = cls._compute_envelope_id("registry", "persona", persona_id)

        return NatosEnvelope.create(
            envelope_kind=NatosEnvelopeKind.REGISTRY,
            envelope_type=NatosEnvelopeType.REGISTRY_PERSONA,
            envelope_id=envelope_id,
            trace_hash=trace_hash,
            metadata={
                "execution_id": execution_id,
                "persona_id": persona_id,
                "generator": "chorais-registry",
            },
            payload=persona_data,
        )

    @classmethod
    def registry_provider(
        cls,
        execution_id: str,
        provider_id: str,
        provider_data: Dict[str, Any],
    ) -> NatosEnvelope:
        """Convert to registry.provider envelope."""
        trace_hash = cls._compute_trace_hash(provider_data)
        envelope_id = cls._compute_envelope_id("registry", "provider", provider_id)

        return NatosEnvelope.create(
            envelope_kind=NatosEnvelopeKind.REGISTRY,
            envelope_type=NatosEnvelopeType.REGISTRY_PROVIDER,
            envelope_id=envelope_id,
            trace_hash=trace_hash,
            metadata={
                "execution_id": execution_id,
                "provider_id": provider_id,
                "generator": "chorais-registry",
            },
            payload=provider_data,
        )

    # ========================================================================
    # OUTPUT ENVELOPES
    # ========================================================================

    @classmethod
    def output_json(
        cls,
        execution_id: str,
        output_data: Dict[str, Any],
    ) -> NatosEnvelope:
        """Convert to output.json envelope."""
        trace_hash = cls._compute_trace_hash(output_data)
        envelope_id = cls._compute_envelope_id("output", "json", execution_id[:8])

        return NatosEnvelope.create(
            envelope_kind=NatosEnvelopeKind.OUTPUT,
            envelope_type=NatosEnvelopeType.OUTPUT_JSON,
            envelope_id=envelope_id,
            trace_hash=trace_hash,
            metadata={
                "execution_id": execution_id,
                "format": "json",
                "generator": "chorais-output",
            },
            payload=output_data,
        )

    @classmethod
    def output_text(
        cls,
        execution_id: str,
        text: str,
    ) -> NatosEnvelope:
        """Convert to output.text envelope."""
        trace_hash = cls._compute_trace_hash({"text": text})
        envelope_id = cls._compute_envelope_id("output", "text", execution_id[:8])

        return NatosEnvelope.create(
            envelope_kind=NatosEnvelopeKind.OUTPUT,
            envelope_type=NatosEnvelopeType.OUTPUT_TEXT,
            envelope_id=envelope_id,
            trace_hash=trace_hash,
            metadata={
                "execution_id": execution_id,
                "format": "text",
                "generator": "chorais-output",
            },
            payload={"text": text},
        )

    # ========================================================================
    # NEW OUTPUT ENVELOPES (PHASE 4)
    # ========================================================================

    @classmethod
    def output_profiling(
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
    ) -> NatosEnvelope:
        """Convert to output.profiling envelope."""
        # Validate inputs
        if total_time_ms <= 0:
            raise ValueError("total_time_ms must be positive")
        if iterations < 1:
            raise ValueError("iterations must be >= 1")
        
        # Sort timing breakdown by key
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
        
        trace_hash = cls._compute_trace_hash(payload)
        envelope_id = cls._compute_envelope_id("output", "profiling", execution_id[:8])
        
        # Add profiling_metadata fragment
        default_fragments = fragments or {}
        if "profiling_metadata" not in default_fragments:
            default_fragments["profiling_metadata"] = NatosFragment(
                fragment_kind="profiling_metadata",
                data={
                    "profile_tool": "chorais-profiler",
                    "environment": "runtime",
                    "timestamp": cls._now(),
                }
            )

        return NatosEnvelope.create(
            envelope_kind=NatosEnvelopeKind.OUTPUT,
            envelope_type=NatosEnvelopeType.OUTPUT_PROFILING,
            envelope_id=envelope_id,
            trace_hash=trace_hash,
            metadata={
                "execution_id": execution_id,
                "type": "profiling",
                "generator": "chorais-profiler",
            },
            payload=payload,
            fragments=default_fragments,
        )

    @classmethod
    def output_governance(
        cls,
        execution_id: str,
        policies: list,
        enforcement_mode: str,
        audit_log: Optional[list] = None,
        compliance_score: Optional[float] = None,
        fragments: Optional[Dict[str, NatosFragment]] = None,
    ) -> NatosEnvelope:
        """Convert to output.governance envelope."""
        # Validate enforcement_mode
        if enforcement_mode not in ("strict", "permissive", "audit"):
            raise ValueError(f"enforcement_mode must be one of (strict, permissive, audit), got {enforcement_mode}")
        
        # Validate compliance_score
        if compliance_score is not None and not (0.0 <= compliance_score <= 1.0):
            raise ValueError(f"compliance_score must be in [0.0, 1.0], got {compliance_score}")
        
        # Sort policies by name
        sorted_policies = sorted(policies, key=lambda p: p.get("name", ""))
        
        # Sort audit log by timestamp if provided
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
        
        trace_hash = cls._compute_trace_hash(payload)
        envelope_id = cls._compute_envelope_id("output", "governance", execution_id[:8])
        
        # Add governance_metadata fragment
        default_fragments = fragments or {}
        if "governance_metadata" not in default_fragments:
            default_fragments["governance_metadata"] = NatosFragment(
                fragment_kind="governance_metadata",
                data={
                    "policy_version": "1.0",
                    "auditor": "chorais-governance",
                    "check_time": cls._now(),
                }
            )

        return NatosEnvelope.create(
            envelope_kind=NatosEnvelopeKind.OUTPUT,
            envelope_type=NatosEnvelopeType.OUTPUT_GOVERNANCE,
            envelope_id=envelope_id,
            trace_hash=trace_hash,
            metadata={
                "execution_id": execution_id,
                "type": "governance",
                "generator": "chorais-governance",
            },
            payload=payload,
            fragments=default_fragments,
        )

    @classmethod
    def output_presence(
        cls,
        execution_id: str,
        nodes: list,
        mesh_topology: Dict[str, Any],
        mesh_status: str,
        fragments: Optional[Dict[str, NatosFragment]] = None,
    ) -> NatosEnvelope:
        """Convert to output.presence envelope."""
        # Sort nodes by node_id
        sorted_nodes = sorted(nodes, key=lambda n: n.get("node_id", ""))
        
        # Sort topology edges if present
        sorted_topology = mesh_topology.copy() if mesh_topology else {}
        if "edges" in sorted_topology:
            sorted_topology["edges"] = sorted(
                sorted_topology["edges"],
                key=lambda e: (e.get("source", ""), e.get("target", ""))
            )
        
        payload = {
            "nodes": sorted_nodes,
            "mesh_topology": sorted_topology,
            "mesh_status": mesh_status,
        }
        
        trace_hash = cls._compute_trace_hash(payload)
        envelope_id = cls._compute_envelope_id("output", "presence", execution_id[:8])
        
        # Add presence_metadata fragment
        default_fragments = fragments or {}
        if "presence_metadata" not in default_fragments:
            default_fragments["presence_metadata"] = NatosFragment(
                fragment_kind="presence_metadata",
                data={
                    "mesh_id": execution_id[:16],
                    "node_count": len(sorted_nodes),
                    "snapshot_time": cls._now(),
                }
            )

        return NatosEnvelope.create(
            envelope_kind=NatosEnvelopeKind.OUTPUT,
            envelope_type=NatosEnvelopeType.OUTPUT_PRESENCE,
            envelope_id=envelope_id,
            trace_hash=trace_hash,
            metadata={
                "execution_id": execution_id,
                "type": "presence",
                "generator": "chorais-presence",
            },
            payload=payload,
            fragments=default_fragments,
        )

    @classmethod
    def output_workspace(
        cls,
        execution_id: str,
        workspace_root: str,
        assets: list,
        manifests: Dict[str, Any],
        overlays: Optional[list] = None,
        fragments: Optional[Dict[str, NatosFragment]] = None,
    ) -> NatosEnvelope:
        """Convert to output.workspace envelope."""
        # Sort assets by path
        sorted_assets = sorted(assets, key=lambda a: a.get("path", ""))
        
        # Sort overlays by name if provided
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
        
        trace_hash = cls._compute_trace_hash(payload)
        envelope_id = cls._compute_envelope_id("output", "workspace", execution_id[:8])
        
        # Add workspace_metadata fragment
        default_fragments = fragments or {}
        if "workspace_metadata" not in default_fragments:
            default_fragments["workspace_metadata"] = NatosFragment(
                fragment_kind="workspace_metadata",
                data={
                    "workspace_version": "1.0",
                    "asset_count": len(sorted_assets),
                    "modified_time": cls._now(),
                }
            )

        return NatosEnvelope.create(
            envelope_kind=NatosEnvelopeKind.OUTPUT,
            envelope_type=NatosEnvelopeType.OUTPUT_WORKSPACE,
            envelope_id=envelope_id,
            trace_hash=trace_hash,
            metadata={
                "execution_id": execution_id,
                "type": "workspace",
                "generator": "chorais-workspace",
            },
            payload=payload,
            fragments=default_fragments,
        )

    @classmethod
    def output_cluster(
        cls,
        execution_id: str,
        cluster_id: str,
        nodes: list,
        mesh_state: Dict[str, Any],
        load_distribution: Dict[str, float],
        fragments: Optional[Dict[str, NatosFragment]] = None,
    ) -> NatosEnvelope:
        """Convert to output.cluster envelope."""
        # Sort nodes by node_id
        sorted_nodes = sorted(nodes, key=lambda n: n.get("node_id", ""))
        
        # Sort load_distribution by node_id
        sorted_load = {k: v for k, v in sorted(load_distribution.items())}
        
        # Sort mesh edges if present
        sorted_mesh = mesh_state.copy() if mesh_state else {}
        if "edges" in sorted_mesh:
            sorted_mesh["edges"] = sorted(
                sorted_mesh["edges"],
                key=lambda e: (e.get("source", ""), e.get("target", ""))
            )
        
        payload = {
            "cluster_id": cluster_id,
            "nodes": sorted_nodes,
            "mesh_state": sorted_mesh,
            "load_distribution": sorted_load,
        }
        
        trace_hash = cls._compute_trace_hash(payload)
        envelope_id = cls._compute_envelope_id("output", "cluster", cluster_id[:16])
        
        # Add cluster_metadata fragment
        default_fragments = fragments or {}
        if "cluster_metadata" not in default_fragments:
            default_fragments["cluster_metadata"] = NatosFragment(
                fragment_kind="cluster_metadata",
                data={
                    "cluster_id": cluster_id,
                    "node_count": len(sorted_nodes),
                    "snapshot_time": cls._now(),
                }
            )

        return NatosEnvelope.create(
            envelope_kind=NatosEnvelopeKind.OUTPUT,
            envelope_type=NatosEnvelopeType.OUTPUT_CLUSTER,
            envelope_id=envelope_id,
            trace_hash=trace_hash,
            metadata={
                "execution_id": execution_id,
                "cluster_id": cluster_id,
                "type": "cluster",
                "generator": "chorais-cluster",
            },
            payload=payload,
            fragments=default_fragments,
        )

    @classmethod
    def output_determinism_check(
        cls,
        execution_id: str,
        check_status: str,
        original_trace_hash: str,
        replay_trace_hash: str,
        trace_hashes_match: bool,
        differences: Optional[list] = None,
        iterations_checked: int = 1,
        fragments: Optional[Dict[str, NatosFragment]] = None,
    ) -> NatosEnvelope:
        """Convert to output.determinism_check envelope."""
        # Validate check_status
        if check_status not in ("passed", "failed", "partial"):
            raise ValueError(f"check_status must be one of (passed, failed, partial), got {check_status}")
        
        # Validate hashes are hex strings
        if not (len(original_trace_hash) == 64 and all(c in "0123456789abcdef" for c in original_trace_hash)):
            raise ValueError(f"original_trace_hash must be 64-char hex, got {original_trace_hash}")
        if not (len(replay_trace_hash) == 64 and all(c in "0123456789abcdef" for c in replay_trace_hash)):
            raise ValueError(f"replay_trace_hash must be 64-char hex, got {replay_trace_hash}")
        
        # Sort differences if provided
        sorted_differences = differences
        if differences:
            sorted_differences = sorted(differences, key=lambda d: d.get("sequence", 0))
        
        payload = {
            "check_status": check_status,
            "original_trace_hash": original_trace_hash,
            "replay_trace_hash": replay_trace_hash,
            "trace_hashes_match": trace_hashes_match,
            "iterations_checked": iterations_checked,
        }
        if sorted_differences:
            payload["differences"] = sorted_differences
        
        trace_hash = cls._compute_trace_hash(payload)
        envelope_id = cls._compute_envelope_id("output", "determinism_check", execution_id[:8])
        
        # Add determinism_metadata fragment
        default_fragments = fragments or {}
        if "determinism_metadata" not in default_fragments:
            default_fragments["determinism_metadata"] = NatosFragment(
                fragment_kind="determinism_metadata",
                data={
                    "check_time": cls._now(),
                    "iterations": iterations_checked,
                }
            )

        return NatosEnvelope.create(
            envelope_kind=NatosEnvelopeKind.OUTPUT,
            envelope_type=NatosEnvelopeType.OUTPUT_DETERMINISM_CHECK,
            envelope_id=envelope_id,
            trace_hash=trace_hash,
            metadata={
                "execution_id": execution_id,
                "type": "determinism_check",
                "generator": "chorais-determinism",
            },
            payload=payload,
            fragments=default_fragments,
        )

    @classmethod
    def output_lineage(
        cls,
        execution_id: str,
        lineage_graph: Dict[str, Any],
        depth: int,
        critical_path: list,
        fragments: Optional[Dict[str, NatosFragment]] = None,
    ) -> NatosEnvelope:
        """Convert to output.lineage envelope."""
        # Sort graph nodes by execution_id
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
        
        trace_hash = cls._compute_trace_hash(payload)
        envelope_id = cls._compute_envelope_id("output", "lineage", execution_id[:8])
        
        # Add lineage_metadata fragment
        default_fragments = fragments or {}
        if "lineage_metadata" not in default_fragments:
            edge_count = len(sorted_graph.get("edges", []))
            default_fragments["lineage_metadata"] = NatosFragment(
                fragment_kind="lineage_metadata",
                data={
                    "depth": depth,
                    "edge_count": edge_count,
                    "critical_path_length": len(critical_path),
                }
            )

        return NatosEnvelope.create(
            envelope_kind=NatosEnvelopeKind.OUTPUT,
            envelope_type=NatosEnvelopeType.OUTPUT_LINEAGE,
            envelope_id=envelope_id,
            trace_hash=trace_hash,
            metadata={
                "execution_id": execution_id,
                "type": "lineage",
                "generator": "chorais-lineage",
            },
            payload=payload,
            fragments=default_fragments,
        )

    @classmethod
    def output_test_results(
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
    ) -> NatosEnvelope:
        """Convert to output.test_results envelope."""
        # Validate counts
        if total != (passed + failed + skipped):
            raise ValueError(f"total ({total}) must equal passed ({passed}) + failed ({failed}) + skipped ({skipped})")
        
        # Validate coverage percentages
        if coverage:
            for key, value in coverage.items():
                if not (0.0 <= value <= 100.0):
                    raise ValueError(f"coverage[{key}] must be in [0.0, 100.0], got {value}")
        
        # Sort errors by test_name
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
        
        trace_hash = cls._compute_trace_hash(payload)
        envelope_id = cls._compute_envelope_id("output", "test_results", execution_id[:8])
        
        # Add test_metadata fragment
        default_fragments = fragments or {}
        if "test_metadata" not in default_fragments:
            default_fragments["test_metadata"] = NatosFragment(
                fragment_kind="test_metadata",
                data={
                    "test_framework": "chorais-test",
                    "run_time": cls._now(),
                }
            )

        return NatosEnvelope.create(
            envelope_kind=NatosEnvelopeKind.OUTPUT,
            envelope_type=NatosEnvelopeType.OUTPUT_TEST_RESULTS,
            envelope_id=envelope_id,
            trace_hash=trace_hash,
            metadata={
                "execution_id": execution_id,
                "test_suite": test_suite,
                "type": "test_results",
                "generator": "chorais-test",
            },
            payload=payload,
            fragments=default_fragments,
        )

    @classmethod
    def output_diagram(
        cls,
        execution_id: str,
        diagram_type: str,
        format: str,
        content: str,
        metadata: Optional[Dict[str, Any]] = None,
        fragments: Optional[Dict[str, NatosFragment]] = None,
    ) -> NatosEnvelope:
        """Convert to output.diagram envelope."""
        payload = {
            "diagram_type": diagram_type,
            "format": format,
            "content": content,
        }
        if metadata:
            payload["metadata"] = metadata
        
        trace_hash = cls._compute_trace_hash(payload)
        envelope_id = cls._compute_envelope_id("output", "diagram", execution_id[:8])
        
        # Add diagram_metadata fragment
        default_fragments = fragments or {}
        if "diagram_metadata" not in default_fragments:
            default_fragments["diagram_metadata"] = NatosFragment(
                fragment_kind="diagram_metadata",
                data={
                    "diagram_tool": "chorais-visualize",
                    "format_version": "1.0",
                    "rendered_time": cls._now(),
                }
            )

        return NatosEnvelope.create(
            envelope_kind=NatosEnvelopeKind.OUTPUT,
            envelope_type=NatosEnvelopeType.OUTPUT_DIAGRAM,
            envelope_id=envelope_id,
            trace_hash=trace_hash,
            metadata={
                "execution_id": execution_id,
                "diagram_type": diagram_type,
                "format": format,
                "type": "diagram",
                "generator": "chorais-visualize",
            },
            payload=payload,
            fragments=default_fragments,
        )

    @classmethod
    def output_runtime_status(
        cls,
        execution_id: str,
        status: str,
        uptime_seconds: int,
        connections: int,
        memory_used_bytes: int,
        memory_max_bytes: int,
        cpu_percent: float,
        request_count: Optional[int] = None,
        fragments: Optional[Dict[str, NatosFragment]] = None,
    ) -> NatosEnvelope:
        """Convert to output.runtime_status envelope."""
        # Validate inputs
        if status not in ("running", "stopped", "degraded"):
            raise ValueError(f"status must be one of (running, stopped, degraded), got {status}")
        if uptime_seconds < 0:
            raise ValueError(f"uptime_seconds must be >= 0, got {uptime_seconds}")
        if memory_used_bytes > memory_max_bytes:
            raise ValueError(f"memory_used_bytes ({memory_used_bytes}) must be <= memory_max_bytes ({memory_max_bytes})")
        if not (0.0 <= cpu_percent <= 100.0):
            raise ValueError(f"cpu_percent must be in [0.0, 100.0], got {cpu_percent}")
        
        payload = {
            "status": status,
            "uptime_seconds": uptime_seconds,
            "connections": connections,
            "memory_used_bytes": memory_used_bytes,
            "memory_max_bytes": memory_max_bytes,
            "cpu_percent": round(cpu_percent, 1),
        }
        if request_count is not None:
            payload["request_count"] = request_count
        
        trace_hash = cls._compute_trace_hash(payload)
        envelope_id = cls._compute_envelope_id("output", "runtime_status", execution_id[:8])
        
        # Add runtime_status_metadata fragment
        default_fragments = fragments or {}
        if "runtime_status_metadata" not in default_fragments:
            default_fragments["runtime_status_metadata"] = NatosFragment(
                fragment_kind="runtime_status_metadata",
                data={
                    "snapshot_time": cls._now(),
                }
            )

        return NatosEnvelope.create(
            envelope_kind=NatosEnvelopeKind.OUTPUT,
            envelope_type=NatosEnvelopeType.OUTPUT_RUNTIME_STATUS,
            envelope_id=envelope_id,
            trace_hash=trace_hash,
            metadata={
                "execution_id": execution_id,
                "status": status,
                "type": "runtime_status",
                "generator": "chorais-runtime",
            },
            payload=payload,
            fragments=default_fragments,
        )

    @classmethod
    def message_event(
        cls,
        execution_id: str,
        event_type: str,
        event_data: Dict[str, Any],
        sequence_number: Optional[int] = None,
        timestamp: Optional[str] = None,
        fragments: Optional[Dict[str, NatosFragment]] = None,
    ) -> NatosEnvelope:
        """Convert to message.event envelope (for streaming JSON-Lines)."""
        payload = {
            "event_type": event_type,
            "event_data": event_data,
        }
        if sequence_number is not None:
            payload["sequence_number"] = sequence_number
        if timestamp is not None:
            payload["timestamp"] = timestamp
        else:
            payload["timestamp"] = cls._now()
        
        trace_hash = cls._compute_trace_hash(payload)
        event_id = f"event-{sequence_number}" if sequence_number is not None else f"event-{len(str(event_data))}"
        envelope_id = cls._compute_envelope_id("message", "event", event_id)
        
        # Add streaming_metadata fragment
        default_fragments = fragments or {}
        if "streaming_metadata" not in default_fragments:
            default_fragments["streaming_metadata"] = NatosFragment(
                fragment_kind="streaming_metadata",
                data={
                    "sequence_number": sequence_number or 0,
                    "format": "json-lines",
                }
            )

        return NatosEnvelope.create(
            envelope_kind=NatosEnvelopeKind.MESSAGE,
            envelope_type=NatosEnvelopeType.MESSAGE_EVENT,
            envelope_id=envelope_id,
            trace_hash=trace_hash,
            metadata={
                "execution_id": execution_id,
                "event_type": event_type,
                "sequence_number": sequence_number or 0,
                "generator": "chorais-streaming",
            },
            payload=payload,
            fragments=default_fragments,
        )

    # ========================================================================
    # MESSAGE ENVELOPES
    # ========================================================================

    @classmethod
    def message_websocket(
        cls,
        execution_id: str,
        message_id: str,
        message_data: Dict[str, Any],
    ) -> NatosEnvelope:
        """Convert to message.websocket envelope."""
        trace_hash = cls._compute_trace_hash(message_data)
        envelope_id = cls._compute_envelope_id("message", "websocket", message_id)

        return NatosEnvelope.create(
            envelope_kind=NatosEnvelopeKind.MESSAGE,
            envelope_type=NatosEnvelopeType.MESSAGE_WEBSOCKET,
            envelope_id=envelope_id,
            trace_hash=trace_hash,
            metadata={
                "execution_id": execution_id,
                "message_id": message_id,
                "generator": "chorais-websocket",
            },
            payload=message_data,
        )

    # ========================================================================
    # CALL ENVELOPES
    # ========================================================================

    @classmethod
    def call_provider(
        cls,
        execution_id: str,
        provider_id: str,
        call_data: Dict[str, Any],
    ) -> NatosEnvelope:
        """Convert to call.provider envelope."""
        trace_hash = cls._compute_trace_hash(call_data)
        envelope_id = cls._compute_envelope_id("call", "provider", provider_id)

        return NatosEnvelope.create(
            envelope_kind=NatosEnvelopeKind.CALL,
            envelope_type=NatosEnvelopeType.CALL_PROVIDER,
            envelope_id=envelope_id,
            trace_hash=trace_hash,
            metadata={
                "execution_id": execution_id,
                "provider_id": provider_id,
                "generator": "chorais-provider",
            },
            payload=call_data,
        )

    @classmethod
    def call_tool(
        cls,
        execution_id: str,
        tool_id: str,
        call_data: Dict[str, Any],
    ) -> NatosEnvelope:
        """Convert to call.tool envelope."""
        trace_hash = cls._compute_trace_hash(call_data)
        envelope_id = cls._compute_envelope_id("call", "tool", tool_id)

        return NatosEnvelope.create(
            envelope_kind=NatosEnvelopeKind.CALL,
            envelope_type=NatosEnvelopeType.CALL_TOOL,
            envelope_id=envelope_id,
            trace_hash=trace_hash,
            metadata={
                "execution_id": execution_id,
                "tool_id": tool_id,
                "generator": "chorais-tool",
            },
            payload=call_data,
        )
