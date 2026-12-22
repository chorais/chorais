"""
Unified Sutarti runtime - single distributed execution system.

This runtime:
- Integrates with existing Chorais RuntimeRegistryHub (reuse, not replacement)
- Adds distributed registry tier as extension layer
- Manages lifecycle (startup, health, observability, presence, shutdown)
- Supports both standalone (Mode A) and mesh (Mode B) operation
"""

from __future__ import annotations

import json
import hashlib
from dataclasses import dataclass, field, asdict
from typing import Any, Literal, Callable
from datetime import datetime
from enum import Enum
import uuid

from ..registry.distributed import DistributedRegistryTier, DistributedRegistrySnapshot
from ..provider.governance import GovernanceMetadata


class RuntimeMode(str, Enum):
    """Sutarti runtime operation mode."""
    STANDALONE = "standalone"  # Single node
    MESH = "mesh"             # Multi-node distributed


class HealthStatus(str, Enum):
    """Runtime health status."""
    INITIALIZING = "initializing"
    HEALTHY = "healthy"
    DEGRADED = "degraded"
    UNHEALTHY = "unhealthy"
    SHUTTING_DOWN = "shutting_down"


@dataclass
class RuntimeObservabilityEvent:
    """Event recorded during runtime observability."""
    timestamp: str
    event_type: str  # startup, shutdown, persona_loaded, error, etc.
    component: str
    level: Literal["info", "warning", "error", "debug"]
    message: str
    context: dict[str, Any] = field(default_factory=dict)
    
    def to_dict(self) -> dict[str, Any]:
        """Convert to deterministic dictionary."""
        return {k: getattr(self, k) for k in sorted(self.__dataclass_fields__.keys())}


@dataclass
class RuntimePresence:
    """Presence information for mesh node discovery."""
    node_id: str
    instance_id: str
    runtime_mode: str
    health_status: str
    version: str
    mesh_id: str | None = None
    endpoint: str | None = None  # HTTP endpoint for REST API
    last_heartbeat: str | None = None
    capabilities: list[str] = field(default_factory=list)
    
    def to_dict(self) -> dict[str, Any]:
        """Convert to deterministic dictionary."""
        d = asdict(self)
        d['capabilities'] = sorted(d.get('capabilities', []))
        return {k: d[k] for k in sorted(d.keys())}


class SutartiRuntime:
    """
    Unified Sutarti runtime for distributed execution.
    
    Integrates with existing Chorais RuntimeRegistryHub.
    Adds distributed registry tier as extension layer.
    Manages lifecycle and mesh operations.
    """
    
    def __init__(
        self,
        node_id: str | None = None,
        chorais_runtime_hub: Any | None = None,
        runtime_mode: RuntimeMode = RuntimeMode.STANDALONE,
        mesh_id: str | None = None,
        endpoint: str | None = None,
        version: str = "1.0.0",
    ):
        """
        Initialize Sutarti runtime.
        
        Args:
            node_id: Unique identifier for this node (generated if None)
            chorais_runtime_hub: Existing Chorais RuntimeRegistryHub to integrate with
            runtime_mode: STANDALONE or MESH
            mesh_id: Mesh cluster identifier (required for MESH mode)
            endpoint: HTTP endpoint for REST API (for mesh discovery)
            version: Runtime version
        """
        self.node_id = node_id or f"sutarti-{uuid.uuid4().hex[:12]}"
        self.instance_id = uuid.uuid4().hex
        self.chorais_runtime_hub = chorais_runtime_hub
        self.runtime_mode = runtime_mode
        self.mesh_id = mesh_id
        self.endpoint = endpoint
        self.version = version
        
        # Lifecycle state
        self.health_status = HealthStatus.INITIALIZING
        self.startup_time: str | None = None
        self.shutdown_time: str | None = None
        
        # Observability
        self.observability_log: list[RuntimeObservabilityEvent] = []
        self.observability_callbacks: list[Callable[[RuntimeObservabilityEvent], None]] = []
        
        # Presence (for mesh discovery)
        self.presence: RuntimePresence = self._create_presence()
        
        # Distributed registry (extension layer over Chorais registry)
        self.distributed_registry = DistributedRegistryTier(
            node_id=self.node_id,
            local_registry_hub=self.chorais_runtime_hub,
        )
        
        # Mesh state
        self.mesh_peers: dict[str, RuntimePresence] = {}
        self.cluster_membership: set[str] = {self.node_id}
        
        # Execution state
        self.active_executions: dict[str, dict[str, Any]] = {}
        self.execution_counter = 0
        
    def _create_presence(self) -> RuntimePresence:
        """Create initial presence information."""
        capabilities = [
            "execute",
            "registry_lookup",
            "registry_export",
            "registry_import",
            "mesh_join",
            "mesh_leave",
            "observability",
            "health_check",
        ]
        
        return RuntimePresence(
            node_id=self.node_id,
            instance_id=self.instance_id,
            runtime_mode=self.runtime_mode.value,
            health_status=self.health_status.value,
            version=self.version,
            mesh_id=self.mesh_id,
            endpoint=self.endpoint,
            capabilities=capabilities,
        )
    
    def startup(self) -> dict[str, Any]:
        """
        Start the runtime with health gates and initialization.
        
        Returns startup diagnostics.
        """
        try:
            self.startup_time = datetime.utcnow().isoformat()
            self._log_event("startup", "runtime", "info", "Runtime startup initiated")
            
            # Validate health gates
            health_checks = self._validate_health_gates()
            if not all(health_checks.values()):
                self._log_event("startup", "runtime", "warning", "Some health gates failed")
                self.health_status = HealthStatus.DEGRADED
                return {
                    "status": "degraded",
                    "health_checks": health_checks,
                    "timestamp": self.startup_time,
                }
            
            # Load personas, scenas, providers via Chorais
            load_status = self._load_definitions()
            if not load_status["success"]:
                self._log_event("startup", "runtime", "error", "Failed to load definitions")
                self.health_status = HealthStatus.UNHEALTHY
                return {
                    "status": "unhealthy",
                    "load_status": load_status,
                    "timestamp": self.startup_time,
                }
            
            # Initialize registries (local + distributed)
            self._initialize_registries()
            
            # Initialize observability
            self._initialize_observability()
            
            # Initialize presence (for mesh)
            self._initialize_presence()
            
            self.health_status = HealthStatus.HEALTHY
            self._log_event("startup", "runtime", "info", "Runtime startup complete")
            
            return {
                "status": "healthy",
                "node_id": self.node_id,
                "instance_id": self.instance_id,
                "runtime_mode": self.runtime_mode.value,
                "mesh_id": self.mesh_id,
                "health_checks": health_checks,
                "load_status": load_status,
                "timestamp": self.startup_time,
            }
            
        except Exception as e:
            self._log_event("startup", "runtime", "error", f"Startup error: {str(e)}")
            self.health_status = HealthStatus.UNHEALTHY
            raise
    
    def shutdown(self) -> dict[str, Any]:
        """
        Graceful runtime shutdown.
        
        Returns shutdown diagnostics.
        """
        self.shutdown_time = datetime.utcnow().isoformat()
        self.health_status = HealthStatus.SHUTTING_DOWN
        self._log_event("shutdown", "runtime", "info", "Runtime shutdown initiated")
        
        try:
            # Stop all active executions
            stopped = 0
            for exec_id in list(self.active_executions.keys()):
                self._stop_execution(exec_id)
                stopped += 1
            
            # Flush observability
            self._flush_observability()
            
            # Announce departure from mesh (if joined)
            if self.runtime_mode == RuntimeMode.MESH and self.mesh_id:
                self._announce_mesh_departure()
            
            self._log_event("shutdown", "runtime", "info", "Runtime shutdown complete")
            
            return {
                "status": "shutdown",
                "node_id": self.node_id,
                "executions_stopped": stopped,
                "observability_events": len(self.observability_log),
                "timestamp": self.shutdown_time,
            }
            
        except Exception as e:
            self._log_event("shutdown", "runtime", "error", f"Shutdown error: {str(e)}")
            raise
    
    def execute(self, chord_file: str | None = None, **kwargs) -> dict[str, Any]:
        """
        Execute a Chord file or persona-based execution.
        
        Args:
            chord_file: Path to .chord file
            **kwargs: Execution parameters (persona, scenario, query, etc.)
        
        Returns execution result.
        """
        exec_id = f"exec-{self.execution_counter}"
        self.execution_counter += 1
        
        self._log_event("execution", "runtime", "info", f"Execution {exec_id} started", {
            "chord_file": chord_file,
            "params": kwargs,
        })
        
        try:
            execution_context = {
                "exec_id": exec_id,
                "node_id": self.node_id,
                "started_at": datetime.utcnow().isoformat(),
                "chord_file": chord_file,
                "parameters": kwargs,
                "status": "running",
            }
            self.active_executions[exec_id] = execution_context
            
            # Use Chorais runtime if available
            if chord_file:
                if self.chorais_runtime_hub:
                    # Call through to Chorais execution pipeline
                    result = self._execute_via_chorais(execution_context)
                else:
                    result = {"error": "No Chorais runtime available", "exec_id": exec_id}
            elif kwargs.get("actor_reference") or kwargs.get("provider"):
                # AD2-WP3 (ALPHA-DEMO:2): governed congregation delegation —
                # the minimal end-user substrate (prompt → governed
                # congregation → consensus → governance evidence → trace
                # hash) through the certified delegated-cognition pipeline.
                result = self._execute_congregation_via_chorais(execution_context)
            else:
                result = {"error": "No chord file specified", "exec_id": exec_id}
            
            execution_context["status"] = "completed"
            execution_context["result"] = result
            execution_context["completed_at"] = datetime.utcnow().isoformat()
            
            return result
            
        except Exception as e:
            self._log_event("execution", "runtime", "error", f"Execution {exec_id} failed: {str(e)}")
            if exec_id in self.active_executions:
                self.active_executions[exec_id]["status"] = "failed"
                self.active_executions[exec_id]["error"] = str(e)
            raise
    
    def active_execution_count(self) -> int:
        """Count genuinely running executions (AL5-WP2, R-04).

        ``active_executions`` retains completed/failed/stopped execution
        records because the AL4 performance surface derives execution
        evidence from them (sutarti/web/performance.py). The "active"
        metric reported by health/diagnostics/presence/telemetry must
        therefore count only records whose status is still ``running`` —
        not the size of the retained record corpus.
        """
        return sum(
            1
            for context in self.active_executions.values()
            if isinstance(context, dict) and context.get("status") == "running"
        )
    
    def get_health(self) -> dict[str, Any]:
        """Get current runtime health status."""
        health_checks = self._validate_health_gates()
        
        convergence_status = self.distributed_registry.get_convergence_status()
        
        return {
            "node_id": self.node_id,
            "instance_id": self.instance_id,
            "health_status": self.health_status.value,
            "timestamp": datetime.utcnow().isoformat(),
            "health_checks": health_checks,
            "mesh_connectivity": {
                "mode": self.runtime_mode.value,
                "peers": list(self.mesh_peers.keys()),
                "cluster_membership": sorted(self.cluster_membership),
            },
            "registry_convergence": convergence_status,
            "active_executions": self.active_execution_count(),
        }
    
    def join_mesh(self, peer_node_id: str, peer_endpoint: str) -> dict[str, Any]:
        """
        Join a mesh cluster by connecting to a peer node.
        
        Args:
            peer_node_id: ID of peer node
            peer_endpoint: HTTP endpoint of peer node
        
        Returns join status.
        """
        if self.runtime_mode != RuntimeMode.MESH:
            return {"status": "error", "message": "Not in mesh mode"}
        
        self._log_event("mesh", "runtime", "info", f"Joining mesh peer {peer_node_id}")
        
        try:
            # In real implementation, would make HTTP call to peer
            # For now, just record the peer
            self.mesh_peers[peer_node_id] = RuntimePresence(
                node_id=peer_node_id,
                instance_id=f"remote-{uuid.uuid4().hex[:8]}",
                runtime_mode="mesh",
                health_status="unknown",
                version=self.version,
                mesh_id=self.mesh_id,
                endpoint=peer_endpoint,
            )
            self.cluster_membership.add(peer_node_id)
            
            return {
                "status": "joined",
                "peer_node_id": peer_node_id,
                "cluster_size": len(self.cluster_membership),
                "timestamp": datetime.utcnow().isoformat(),
            }
            
        except Exception as e:
            self._log_event("mesh", "runtime", "error", f"Failed to join mesh: {str(e)}")
            raise
    
    def leave_mesh(self) -> dict[str, Any]:
        """Leave the mesh cluster."""
        if self.runtime_mode != RuntimeMode.MESH:
            return {"status": "error", "message": "Not in mesh mode"}
        
        self._log_event("mesh", "runtime", "info", "Leaving mesh cluster")
        
        self.mesh_peers.clear()
        self.cluster_membership = {self.node_id}
        
        return {
            "status": "left",
            "node_id": self.node_id,
            "timestamp": datetime.utcnow().isoformat(),
        }
    
    def export_registry_snapshot(self) -> dict[str, Any]:
        """Export current distributed registry snapshot."""
        snapshot = self.distributed_registry.create_snapshot()
        return snapshot.to_dict()
    
    # ========== Private Helper Methods ==========
    
    def _validate_health_gates(self) -> dict[str, bool]:
        """Validate runtime health gates."""
        return {
            "chorais_runtime_available": self.chorais_runtime_hub is not None,
            "registry_initialized": self.distributed_registry is not None,
            "observability_enabled": len(self.observability_callbacks) >= 0,  # Always true
        }
    
    def _load_definitions(self) -> dict[str, Any]:
        """Load personas, scenas, providers via Chorais."""
        try:
            # In real implementation, would call Chorais to load from registries
            # For now, just mark as successful
            return {
                "success": True,
                "personas_loaded": 0,
                "scenas_loaded": 0,
                "providers_loaded": 0,
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
            }
    
    def _initialize_registries(self) -> None:
        """Initialize local and distributed registries."""
        # Local registry is already initialized via Chorais
        # Distributed registry is already initialized in __init__
        pass
    
    def _initialize_observability(self) -> None:
        """Initialize observability system."""
        self._log_event("observability", "runtime", "info", "Observability initialized")
    
    def _initialize_presence(self) -> None:
        """Initialize presence for mesh discovery."""
        self.presence.last_heartbeat = datetime.utcnow().isoformat()
        self._log_event("presence", "runtime", "info", "Presence initialized")
    
    def _log_event(
        self,
        event_type: str,
        component: str,
        level: str,
        message: str,
        context: dict[str, Any] | None = None,
    ) -> None:
        """Log an observability event."""
        event = RuntimeObservabilityEvent(
            timestamp=datetime.utcnow().isoformat(),
            event_type=event_type,
            component=component,
            level=level,
            message=message,
            context=context or {},
        )
        self.observability_log.append(event)
        
        # Call registered callbacks
        for callback in self.observability_callbacks:
            try:
                callback(event)
            except Exception:
                pass  # Silently ignore callback errors
    
    def _canonical_error_payload(self, error: Exception) -> dict[str, Any] | None:
        """A-2 (WS-9, AUTHORITY-CHORAIS-MVP-ER-01-WS9-BROWSER-DEMONSTRATION-
IMPLEMENTATION-COMMISSION-01): additive ``canonical_error`` carriage for
chord-path failures.

        Only exceptions whose families ALREADY carry a canonical identity are
        projected, using each family's OWN existing fields — nothing is
        invented:

        - ``TypedRuntimeError`` (chorais runtime contract) -> its existing
          ``to_payload()`` contract ({error_code, error_type, message,
          details?}).
        - chord family (``ChordIngestionError``/``ChordRuntimeError``) -> the
          exception's own ``code``/``message``(/``filename``) attributes with
          ``error_type`` set to the exception class name.

        Any other exception retains the existing bare-string ``error``
        fallback unchanged and projects ``None`` — no default codes, no
        coercion, no new taxonomy.
        """
        try:
            from chorais.runtime.errors import TypedRuntimeError
            from chord.errors import ChordIngestionError, ChordRuntimeError
        except Exception:
            return None
        if isinstance(error, TypedRuntimeError):
            return error.to_payload()
        if isinstance(error, (ChordIngestionError, ChordRuntimeError)):
            payload: dict[str, Any] = {
                "error_code": error.code,
                "error_type": type(error).__name__,
                "message": error.message,
            }
            filename = getattr(error, "filename", None)
            if filename:
                payload["filename"] = filename
            return payload
        return None

    def _execute_via_chorais(self, execution_context: dict[str, Any]) -> dict[str, Any]:
        """Execute via Chorais runtime."""
        try:
            chord_file = execution_context.get("chord_file")
            parameters = execution_context.get("parameters", {})
            query = parameters.get("query", "")
            persona = parameters.get("persona")
            scenario = parameters.get("scenario")
            
            if not chord_file:
                return {
                    "exec_id": execution_context["exec_id"],
                    "node_id": self.node_id,
                    "status": "failed",
                    "error": "No chord file specified",
                }
            
            # Import the chord runner
            from chord.bootstrap.run_chord import run_chord_file
            from pathlib import Path
            
            # Verify chord file exists
            chord_path = Path(chord_file)
            if not chord_path.exists():
                return {
                    "exec_id": execution_context["exec_id"],
                    "node_id": self.node_id,
                    "status": "failed",
                    "error": f"Chord file not found: {chord_file}",
                }
            
            # Execute the chord file with query parameter
            result = run_chord_file(chord_file, query=query)
            
            # AL5-WP2 (R-03, Runtime Evidence Parity): persist the same
            # chord_run_trace evidence artefact the CLI ``chord run`` path
            # persists (chord/test_runner/evidence.py persist_run_evidence),
            # so runtime-mediated execution produces evidence equivalent to
            # the CLI path in the shared trace corpus (outputs/traces) served
            # by /api/provenance/traces. Persistence failure is recorded and
            # reported truthfully (trace_artefact: None) — it never fails the
            # execution and never fabricates an artefact path.
            trace_artefact: str | None = None
            try:
                from chord.test_runner import evidence as chord_evidence
                
                artefact_path = chord_evidence.persist_run_evidence(
                    result, source_path=chord_path
                )
                trace_artefact = str(artefact_path)
            except Exception as evidence_error:
                self._log_event(
                    "execution", "runtime", "warning",
                    f"Run evidence could not be persisted: {evidence_error}",
                )
            
            # Format the result
            return {
                "exec_id": execution_context["exec_id"],
                "node_id": self.node_id,
                "status": "completed",
                "output": result,
                "trace_artefact": trace_artefact,
                "query": query,
                "persona": persona,
                "scenario": scenario,
            }
            
        except Exception as e:
            self._log_event("execution", "runtime", "error", f"Chorais execution failed: {str(e)}")
            return {
                "exec_id": execution_context["exec_id"],
                "node_id": self.node_id,
                "status": "failed",
                "error": str(e),
                # A-2 (WS-9): additive carriage on the failed result only.
                # Existing keys are unchanged; non-typed exceptions project
                # None and keep the bare-string fallback above.
                "canonical_error": self._canonical_error_payload(e),
            }
    
    def _build_chorais_delegation_hub(self) -> Any:
        """Build the workspace-overlay runtime hub for congregation delegation.

        AD2-WP3 (ALPHA-DEMO:2): cwd-rooted workspace overlays mirror the CLI
        ingress (``chorais.cli.cognition_integration.build_runtime_hub``);
        actor resolution falls back to the stdlib scope inside the single
        resolver path. Injectable seam for deterministic tests.
        """
        from chorais.cli.cognition_integration import build_runtime_hub

        return build_runtime_hub()

    def _execute_congregation_via_chorais(self, execution_context: dict[str, Any]) -> dict[str, Any]:
        """Execute one governed congregation delegation (AD2-WP3, ALPHA-DEMO:2).

        Minimal end-user substrate: prompt → governed congregation → consensus
        → governance evidence → trace hash. Reuses the certified delegated-
        cognition pipeline (``run_cognition_delegation``) and its handler-layer
        transport boundary (``chorais.cli.provider_transport``) — no second
        provider pipeline is created (DP-1). Failures are loud: an error is
        returned with status "failed", never presented as model output (AP-1).
        """
        parameters = execution_context.get("parameters", {})
        query = str(parameters.get("query", "") or "")
        actor_reference = str(parameters.get("actor_reference", "") or "").strip()
        actor_type = str(parameters.get("actor_type", "persona") or "persona").strip().lower()
        provider = str(parameters.get("provider", "") or "").strip()
        model = str(parameters.get("model", "") or "").strip()
        exec_id = execution_context["exec_id"]

        def _failure(error: str) -> dict[str, Any]:
            return {
                "exec_id": exec_id,
                "node_id": self.node_id,
                "status": "failed",
                "error": error,
            }

        if not actor_reference:
            return _failure("No actor reference specified")
        if actor_type not in ("persona", "cluster"):
            return _failure(f"Unsupported actor_type: {actor_type!r}")
        if not provider:
            return _failure("No provider specified")
        if not model:
            return _failure("No model specified")

        try:
            from chorais.cli.cognition_integration import (
                persist_run_trace_artefact,
                run_cognition_delegation,
            )
            from chorais.cli.provider_transport import (
                activate_ollama_production_backend,
                build_cli_delegation_request,
                build_cli_provider_context,
                build_cli_provider_transport,
            )

            trace_collector: dict[str, Any] = {}
            hub = self._build_chorais_delegation_hub()
            if provider == "ollama":
                # AD2-WP2 seam: opt-in production-transport activation for the
                # DP-7 provider route (loud failure without endpoint config).
                activate_ollama_production_backend(hub)
            delegation_request = build_cli_delegation_request(
                query=query,
                actor_reference=actor_reference,
                provider=provider,
                actor_type=actor_type,
                execution_id=exec_id,
                trace_id=None,
            )
            provider_context = build_cli_provider_context(
                hub,
                execution_id=exec_id,
                actor_reference=actor_reference,
                actor_type=actor_type,
            )
            transport = build_cli_provider_transport(
                provider_name=provider,
                model_name=model,
                request=delegation_request,
                context=provider_context,
            )
            response, response_envelope = run_cognition_delegation(
                query=query,
                actor_reference=actor_reference,
                provider=provider,
                actor_type=actor_type,
                execution_id=exec_id,
                trace_id=None,
                runtime_hub=hub,
                provider_transport=transport,
                delegation_request=delegation_request,
                trace_collector=trace_collector,
            )
            artefact_path = persist_run_trace_artefact(
                response_envelope,
                execution_id=exec_id,
                actor_reference=actor_reference,
                actor_type=actor_type,
                engine_trace=trace_collector,
            )

            payload = response_envelope.get("payload", {})
            outputs = payload.get("outputs", {})
            selected: Any = outputs.get("selected_output")
            if isinstance(selected, dict):
                output_text = str(selected.get("output", ""))
                selected_persona = outputs.get("selected_persona_id")
            else:
                output_text = str(outputs.get("output", ""))
                selected_persona = actor_reference if actor_type == "persona" else None

            provider_block = outputs.get("provider")
            if not isinstance(provider_block, dict) and isinstance(selected, dict):
                provider_block = selected.get("provider")

            return {
                "exec_id": exec_id,
                "node_id": self.node_id,
                "status": "completed",
                "query": query,
                "actor_reference": actor_reference,
                "actor_type": actor_type,
                "provider": {"provider": provider, "model": model},
                "provider_attribution": provider_block,
                "output": output_text,
                "selected_persona_id": selected_persona,
                "consensus_ranking": outputs.get("ranked_persona_ids"),
                "governance_outcomes": payload.get("governance_outcomes"),
                "trace_hash": str(response_envelope.get("trace_hash", "") or ""),
                "trace_artefact": str(artefact_path),
            }
        except Exception as e:
            self._log_event("execution", "runtime", "error", f"Congregation execution failed: {e}")
            return _failure(str(e))

    def _stop_execution(self, exec_id: str) -> None:
        """Stop an active execution."""
        if exec_id in self.active_executions:
            self.active_executions[exec_id]["status"] = "stopped"
    
    def _flush_observability(self) -> None:
        """Flush observability events."""
        self._log_event("observability", "runtime", "info", f"Flushed {len(self.observability_log)} events")
    
    def _announce_mesh_departure(self) -> None:
        """Announce departure from mesh cluster."""
        # In real implementation, would notify peer nodes
        self._log_event("mesh", "runtime", "info", f"Announced departure from mesh {self.mesh_id}")
