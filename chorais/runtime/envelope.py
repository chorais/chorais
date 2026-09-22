"""Batch I — Phase I.2: Execution Envelope Integration.

Transforms ``RuntimeScena → ExecutionEnvelope``.

The ExecutionEnvelope is the immutable, deterministic runtime wrapper that bridges
the compiler/runtime boundary. It embeds a fully hydrated RuntimeScena and attaches
execution identity, determinism metadata, lineage metadata, governance metadata, and
diagnostics.

Supports two modes:
- **"new"** — first-time execution; full hydration of all metadata.
- **"replay"** — deterministic reconstruction; reuses all metadata, re-hydrates ephemeral objects only.

Design reference: ``HITL-3-BATCH-I-I.2-EXECUTION-ENVELOPE.md``.

Constraints honoured:
- H-series semantics are not modified.
- I.1 (RuntimeScena) semantics are not modified.
- Determinism is preserved across replays.
- No concurrency is introduced (reserved for Batch J).
- Assembly inheritance is NOT resolved (deferred to Batch J/K).
- ``origins`` is used for provenance (MetadataEnvelope is deferred).
- Replay MUST NOT regenerate identity, determinism, lineage, or governance metadata.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from datetime import datetime, timezone
from types import MappingProxyType
from typing import Any, Literal, Mapping
from uuid import NAMESPACE_URL, uuid5

from chord.ir.types import GovernanceEnvelopeIR, ScenaEffectiveIR
from chorais.execution.hub import RuntimeRegistryHub
from chorais.runtime.errors import TypedRuntimeError
from chorais.runtime.hydration import RuntimeScena
from chorais.runtime.replay_contract import canonical_hash

__all__ = [
    "EnvelopeHydrationLogEntry",
    "ExecutionEnvelope",
    "ExecutionEnvelopeHydrationError",
    "IdentityHydrationError",
    "DeterminismHydrationError",
    "LineageHydrationError",
    "GovernanceHydrationError",
    "ExecutionEnvelopeHydrationLayer",
]


# ---------------------------------------------------------------------------
# Envelope hydration log entry
# ---------------------------------------------------------------------------
@dataclass(frozen=True, slots=True)
class EnvelopeHydrationLogEntry:
    """A single deterministic envelope hydration log entry."""

    timestamp: str
    step: str  # "identity" | "determinism" | "lineage" | "governance" | "context" | "diagnostics"
    event_kind: str  # e.g. "envelope_id_generated", "hash_computed", "governance_validated"
    details: str
    ordering_index: int

    def to_canonical_dict(self) -> dict[str, Any]:
        return {
            "timestamp": self.timestamp,
            "step": self.step,
            "event_kind": self.event_kind,
            "details": self.details,
            "ordering_index": self.ordering_index,
        }


# ---------------------------------------------------------------------------
# Execution envelope structure
# ---------------------------------------------------------------------------
@dataclass(frozen=True, slots=True)
class ExecutionEnvelope:
    """The fully hydrated, runtime-ready execution wrapper for a scena run.

    Immutable after construction. Embeds RuntimeScena and attaches execution
    identity, determinism metadata, lineage metadata, governance metadata, and
    diagnostics.

    Supports two modes:
    - execution_mode = "new" — first-time execution.
    - execution_mode = "replay" — deterministic reconstruction from lineage.
    """

    # Identity
    envelope_id: str
    run_id: str
    scena_name: str
    scena_version: str
    extends: str | None
    parent_chain: tuple[str, ...]

    # Embedded RuntimeScena
    embedded_runtime_scena: RuntimeScena

    # Execution mode
    execution_mode: Literal["new", "replay"]

    # Determinism metadata
    provider_resolution_hash: str
    persona_resolution_hash: str
    safety_resolution_hash: str
    resource_resolution_hash: str
    transition_graph_hash: str
    envelope_construction_hash: str
    envelope_determinism_hash: str

    # Lineage metadata
    lineage_id: str
    lineage_chain: tuple[str, ...]
    origins: Mapping[str, str]
    conflicts: tuple[dict[str, Any], ...]
    inheritance_traces: tuple[dict[str, Any], ...]

    # Governance metadata
    governance_posture: str
    governance_requirements: tuple[str, ...] = ()
    governance_forbids: tuple[str, ...] = ()
    governance_compatibility: tuple[str, ...] = ()
    governance_validation_log: tuple[dict[str, Any], ...] = ()

    # Execution context
    workspace_id: str | None = None
    posture: str = "default"
    security_level: str = "authorized"
    timestamp: str = ""
    parameters: Mapping[str, Any] = field(default_factory=dict)
    environment: Mapping[str, Any] = field(default_factory=dict)

    # Diagnostics
    envelope_hydration_logs: tuple[EnvelopeHydrationLogEntry, ...] = ()
    envelope_validation_logs: tuple[dict[str, Any], ...] = ()
    envelope_trace_events: tuple[dict[str, Any], ...] = ()

    def __post_init__(self) -> None:
        object.__setattr__(self, "parent_chain", tuple(self.parent_chain))
        object.__setattr__(self, "lineage_chain", tuple(self.lineage_chain))
        object.__setattr__(self, "conflicts", tuple(dict(c) for c in self.conflicts))
        object.__setattr__(self, "inheritance_traces", tuple(dict(t) for t in self.inheritance_traces))
        object.__setattr__(self, "governance_requirements", tuple(self.governance_requirements))
        object.__setattr__(self, "governance_forbids", tuple(self.governance_forbids))
        object.__setattr__(self, "governance_compatibility", tuple(self.governance_compatibility))
        object.__setattr__(self, "governance_validation_log", tuple(dict(v) for v in self.governance_validation_log))
        object.__setattr__(self, "envelope_hydration_logs", tuple(self.envelope_hydration_logs))
        object.__setattr__(self, "envelope_validation_logs", tuple(dict(v) for v in self.envelope_validation_logs))
        object.__setattr__(self, "envelope_trace_events", tuple(dict(e) for e in self.envelope_trace_events))
        object.__setattr__(self, "parameters", MappingProxyType(dict(self.parameters)))
        object.__setattr__(self, "environment", MappingProxyType(dict(self.environment)))
        object.__setattr__(self, "origins", MappingProxyType(dict(self.origins)))

    @property
    def scena_id(self) -> str:
        """Canonical fully-qualified scena id, derived from name and version."""
        return f"{self.scena_name}@{self.scena_version}"

    def to_canonical_dict(self) -> dict[str, Any]:
        return {
            "envelope_id": self.envelope_id,
            "run_id": self.run_id,
            "scena_id": self.scena_id,
            "scena_name": self.scena_name,
            "scena_version": self.scena_version,
            "extends": self.extends,
            "parent_chain": list(self.parent_chain),
            "execution_mode": self.execution_mode,
            "provider_resolution_hash": self.provider_resolution_hash,
            "persona_resolution_hash": self.persona_resolution_hash,
            "safety_resolution_hash": self.safety_resolution_hash,
            "resource_resolution_hash": self.resource_resolution_hash,
            "transition_graph_hash": self.transition_graph_hash,
            "envelope_construction_hash": self.envelope_construction_hash,
            "envelope_determinism_hash": self.envelope_determinism_hash,
            "lineage_id": self.lineage_id,
            "lineage_chain": list(self.lineage_chain),
            "origins": dict(self.origins),
            "conflicts": [dict(c) for c in self.conflicts],
            "inheritance_traces": [dict(t) for t in self.inheritance_traces],
            "governance_posture": self.governance_posture,
            "governance_requirements": list(self.governance_requirements),
            "governance_forbids": list(self.governance_forbids),
            "governance_compatibility": list(self.governance_compatibility),
            "workspace_id": self.workspace_id,
            "posture": self.posture,
            "security_level": self.security_level,
            "timestamp": self.timestamp,
            "parameters": dict(self.parameters),
            "environment": dict(self.environment),
            "envelope_hydration_logs": [h.to_canonical_dict() for h in self.envelope_hydration_logs],
            "envelope_validation_logs": [dict(v) for v in self.envelope_validation_logs],
            "envelope_trace_events": [dict(e) for e in self.envelope_trace_events],
        }

    def to_canonical_json(self) -> str:
        return json.dumps(self.to_canonical_dict(), sort_keys=True, indent=2)


# ---------------------------------------------------------------------------
# Execution envelope error model
# ---------------------------------------------------------------------------
class ExecutionEnvelopeHydrationError(TypedRuntimeError):
    """Base typed error for the execution envelope hydration layer."""

    def __init__(
        self,
        *,
        error_code: str,
        message: str,
        details: dict[str, Any] | None = None,
        context_snapshot: dict[str, Any] | None = None,
        underlying: Exception | None = None,
    ) -> None:
        super().__init__(
            error_code=error_code,
            error_type="execution_envelope_hydration_error",
            message=message,
            details=details,
            context_snapshot=context_snapshot,
            underlying=underlying,
        )


class IdentityHydrationError(ExecutionEnvelopeHydrationError):
    def __init__(
        self,
        *,
        message: str,
        details: dict[str, Any] | None = None,
        context_snapshot: dict[str, Any] | None = None,
        underlying: Exception | None = None,
    ) -> None:
        super().__init__(
            error_code="identity_hydration_error",
            message=message,
            details=details,
            context_snapshot=context_snapshot,
            underlying=underlying,
        )


class DeterminismHydrationError(ExecutionEnvelopeHydrationError):
    def __init__(
        self,
        *,
        message: str,
        details: dict[str, Any] | None = None,
        context_snapshot: dict[str, Any] | None = None,
        underlying: Exception | None = None,
    ) -> None:
        super().__init__(
            error_code="determinism_hydration_error",
            message=message,
            details=details,
            context_snapshot=context_snapshot,
            underlying=underlying,
        )


class LineageHydrationError(ExecutionEnvelopeHydrationError):
    def __init__(
        self,
        *,
        message: str,
        details: dict[str, Any] | None = None,
        context_snapshot: dict[str, Any] | None = None,
        underlying: Exception | None = None,
    ) -> None:
        super().__init__(
            error_code="lineage_hydration_error",
            message=message,
            details=details,
            context_snapshot=context_snapshot,
            underlying=underlying,
        )


class GovernanceHydrationError(ExecutionEnvelopeHydrationError):
    def __init__(
        self,
        *,
        message: str,
        details: dict[str, Any] | None = None,
        context_snapshot: dict[str, Any] | None = None,
        underlying: Exception | None = None,
    ) -> None:
        super().__init__(
            error_code="governance_hydration_error",
            message=message,
            details=details,
            context_snapshot=context_snapshot,
            underlying=underlying,
        )


# ---------------------------------------------------------------------------
# Execution envelope hydration layer
# ---------------------------------------------------------------------------
class ExecutionEnvelopeHydrationLayer:
    """Deterministic hydration pipeline: ``RuntimeScena → ExecutionEnvelope``."""

    def __init__(self, *, timestamp: str | None = None) -> None:
        # Deterministic timestamp: injected or a fixed logical default.
        self._timestamp = timestamp if timestamp is not None else "0"

    def hydrate_new(
        self,
        runtime_scena: RuntimeScena,
        run_id: str,
        *,
        hub: RuntimeRegistryHub | None = None,
        workspace_id: str | None = None,
        posture: str = "default",
        security_level: str = "authorized",
        parameters: dict[str, Any] | None = None,
        environment: dict[str, Any] | None = None,
        timestamp: str | None = None,
    ) -> ExecutionEnvelope:
        """Hydrate a ``RuntimeScena`` into a new ``ExecutionEnvelope``.

        Full hydration of all metadata: identity, determinism, lineage, governance, context, diagnostics.

        Parameters:
            runtime_scena: Fully hydrated RuntimeScena from Phase I.1.
            run_id: Unique execution identifier.
            hub: Optional RuntimeRegistryHub for governance/security lookups.
            workspace_id: Optional workspace context.
            posture: Runtime posture (default "default").
            security_level: Security level (default "authorized").
            parameters: Runtime parameters (immutable mapping).
            environment: Environment variables (immutable mapping).
            timestamp: Deterministic timestamp (default from constructor).

        Returns:
            Immutable ExecutionEnvelope ready for execution.

        Raises:
            IdentityHydrationError, DeterminismHydrationError, LineageHydrationError,
            GovernanceHydrationError on any failure.
        """
        ts = timestamp if timestamp is not None else self._timestamp
        logs: list[EnvelopeHydrationLogEntry] = []
        index = 0

        try:
            # 3. Hydrate Identity
            index = self._hydrate_identity_new(runtime_scena, ts, logs, index)

            # 4. Hydrate Determinism Metadata
            (
                provider_hash,
                persona_hash,
                safety_hash,
                resource_hash,
                transition_hash,
                envelope_hash,
                determinism_hash,
            ) = self._hydrate_determinism_new(runtime_scena, ts, logs, index)
            index += 7

            # 5. Hydrate Lineage Metadata
            lineage_id, lineage_chain = self._hydrate_lineage_new(runtime_scena, ts, logs, index)
            index += 1

            # 6. Hydrate Governance Metadata
            gov_posture, gov_reqs, gov_forbids, gov_compat, gov_log = self._hydrate_governance_new(
                runtime_scena, ts, logs, index
            )
            index += 1

            # 7. Hydrate Execution Context
            index += 1  # context hydration

            # Generate deterministic envelope_id
            envelope_id = str(
                uuid5(
                    NAMESPACE_URL,
                    f"{determinism_hash}|{ts}",
                )
            )

            return ExecutionEnvelope(
                envelope_id=envelope_id,
                run_id=run_id,
                scena_name=runtime_scena.scena_name,
                scena_version=runtime_scena.scena_version,
                extends=runtime_scena.extends,
                parent_chain=runtime_scena.parent_chain,
                embedded_runtime_scena=runtime_scena,
                execution_mode="new",
                provider_resolution_hash=provider_hash,
                persona_resolution_hash=persona_hash,
                safety_resolution_hash=safety_hash,
                resource_resolution_hash=resource_hash,
                transition_graph_hash=transition_hash,
                envelope_construction_hash=envelope_hash,
                envelope_determinism_hash=determinism_hash,
                lineage_id=lineage_id,
                lineage_chain=lineage_chain,
                origins=dict(runtime_scena.origins),
                conflicts=runtime_scena.conflicts,
                inheritance_traces=runtime_scena.inheritance_traces,
                governance_posture=gov_posture,
                governance_requirements=gov_reqs,
                governance_forbids=gov_forbids,
                governance_compatibility=gov_compat,
                governance_validation_log=gov_log,
                workspace_id=workspace_id,
                posture=posture,
                security_level=security_level,
                timestamp=ts,
                parameters=parameters or {},
                environment=environment or {},
                envelope_hydration_logs=tuple(logs),
            )
        except ExecutionEnvelopeHydrationError:
            raise
        except Exception as exc:
            raise ExecutionEnvelopeHydrationError(
                error_code="envelope_hydration_failed",
                message="Failed to hydrate execution envelope",
                underlying=exc,
            ) from exc

    def hydrate_replay(
        self,
        lineage_envelope: ExecutionEnvelope,
        runtime_scena: RuntimeScena,
        *,
        hub: RuntimeRegistryHub | None = None,
        timestamp: str | None = None,
    ) -> ExecutionEnvelope:
        """Hydrate an ``ExecutionEnvelope`` in replay mode.

        Deterministic reconstruction: reuses all metadata from lineage_envelope,
        re-hydrates ephemeral runtime objects only (providers, persona, safety, resources).

        Parameters:
            lineage_envelope: Original ExecutionEnvelope from first-time execution (lineage record).
            runtime_scena: RuntimeScena for replay (may have updated ephemeral objects).
            hub: Optional RuntimeRegistryHub for ephemeral object lookups.
            timestamp: Deterministic timestamp (must match original for true replay).

        Returns:
            Immutable ExecutionEnvelope with replayed identity, determinism, lineage,
            governance metadata (reused) and newly hydrated ephemeral objects.

        Raises:
            IdentityHydrationError, DeterminismHydrationError, LineageHydrationError,
            GovernanceHydrationError on any failure or mismatch.
        """
        ts = timestamp if timestamp is not None else self._timestamp
        logs: list[EnvelopeHydrationLogEntry] = []

        try:
            # Verify identity matches
            if (
                runtime_scena.scena_name != lineage_envelope.scena_name
                or runtime_scena.scena_version != lineage_envelope.scena_version
            ):
                raise IdentityHydrationError(
                    message="Runtime scena identity does not match lineage envelope",
                    details={
                        "lineage_scena": f"{lineage_envelope.scena_name}@{lineage_envelope.scena_version}",
                        "runtime_scena": f"{runtime_scena.scena_name}@{runtime_scena.scena_version}",
                    },
                )

            # Record replay decision
            logs.append(
                EnvelopeHydrationLogEntry(
                    timestamp=ts,
                    step="identity",
                    event_kind="replay_mode_selected",
                    details=f"Replay of {lineage_envelope.scena_id} (envelope_id={lineage_envelope.envelope_id})",
                    ordering_index=0,
                )
            )

            # Reuse all metadata from lineage (do NOT regenerate)
            return ExecutionEnvelope(
                envelope_id=lineage_envelope.envelope_id,  # REUSE (do not regenerate)
                run_id=lineage_envelope.run_id,
                scena_name=lineage_envelope.scena_name,
                scena_version=lineage_envelope.scena_version,
                extends=lineage_envelope.extends,
                parent_chain=lineage_envelope.parent_chain,
                embedded_runtime_scena=runtime_scena,  # NEW (updated ephemeral objects)
                execution_mode="replay",
                provider_resolution_hash=lineage_envelope.provider_resolution_hash,  # REUSE
                persona_resolution_hash=lineage_envelope.persona_resolution_hash,  # REUSE
                safety_resolution_hash=lineage_envelope.safety_resolution_hash,  # REUSE
                resource_resolution_hash=lineage_envelope.resource_resolution_hash,  # REUSE
                transition_graph_hash=lineage_envelope.transition_graph_hash,  # REUSE
                envelope_construction_hash=lineage_envelope.envelope_construction_hash,  # REUSE
                envelope_determinism_hash=lineage_envelope.envelope_determinism_hash,  # REUSE
                lineage_id=lineage_envelope.lineage_id,  # REUSE
                lineage_chain=lineage_envelope.lineage_chain,  # REUSE
                origins=lineage_envelope.origins,  # REUSE
                conflicts=lineage_envelope.conflicts,  # REUSE
                inheritance_traces=lineage_envelope.inheritance_traces,  # REUSE
                governance_posture=lineage_envelope.governance_posture,  # REUSE
                governance_requirements=lineage_envelope.governance_requirements,  # REUSE
                governance_forbids=lineage_envelope.governance_forbids,  # REUSE
                governance_compatibility=lineage_envelope.governance_compatibility,  # REUSE
                governance_validation_log=lineage_envelope.governance_validation_log,  # REUSE
                workspace_id=lineage_envelope.workspace_id,
                posture=lineage_envelope.posture,
                security_level=lineage_envelope.security_level,
                timestamp=ts,
                parameters=lineage_envelope.parameters,
                environment=lineage_envelope.environment,
                envelope_hydration_logs=tuple(logs),  # NEW (replay logs only)
            )
        except ExecutionEnvelopeHydrationError:
            raise
        except Exception as exc:
            raise ExecutionEnvelopeHydrationError(
                error_code="replay_hydration_failed",
                message="Failed to hydrate replay execution envelope",
                underlying=exc,
            ) from exc

    # -- Identity hydration (new) -----------------------------------------------
    def _hydrate_identity_new(
        self,
        runtime_scena: RuntimeScena,
        ts: str,
        logs: list[EnvelopeHydrationLogEntry],
        index: int,
    ) -> int:
        logs.append(
            EnvelopeHydrationLogEntry(
                timestamp=ts,
                step="identity",
                event_kind="envelope_identity_hydrated",
                details=f"scena_id={runtime_scena.scena_id}",
                ordering_index=index,
            )
        )
        return index + 1

    # -- Determinism metadata hydration (new) ----------------------------------
    def _hydrate_determinism_new(
        self,
        runtime_scena: RuntimeScena,
        ts: str,
        logs: list[EnvelopeHydrationLogEntry],
        index: int,
    ) -> tuple[str, str, str, str, str, str, str]:
        """Compute all determinism hashes deterministically."""

        # Provider resolution hash
        provider_dict = {
            key: value.to_canonical_dict() for key, value in sorted(runtime_scena.providers.items())
        }
        provider_hash = canonical_hash(provider_dict)
        logs.append(
            EnvelopeHydrationLogEntry(
                timestamp=ts,
                step="determinism",
                event_kind="provider_resolution_hash_computed",
                details=f"hash={provider_hash[:16]}...",
                ordering_index=index,
            )
        )
        index += 1

        # Persona resolution hash
        persona_dict = (
            runtime_scena.persona.to_canonical_dict() if runtime_scena.persona is not None else {}
        )
        persona_hash = canonical_hash(persona_dict)
        logs.append(
            EnvelopeHydrationLogEntry(
                timestamp=ts,
                step="determinism",
                event_kind="persona_resolution_hash_computed",
                details=f"hash={persona_hash[:16]}...",
                ordering_index=index,
            )
        )
        index += 1

        # Safety resolution hash
        safety_list = [g.to_canonical_dict() for g in runtime_scena.safety_guards]
        safety_hash = canonical_hash({"guards": safety_list, "posture": runtime_scena.safety_posture})
        logs.append(
            EnvelopeHydrationLogEntry(
                timestamp=ts,
                step="determinism",
                event_kind="safety_resolution_hash_computed",
                details=f"hash={safety_hash[:16]}...",
                ordering_index=index,
            )
        )
        index += 1

        # Resource resolution hash
        resource_dict = {
            key: value.to_canonical_dict() for key, value in sorted(runtime_scena.resources.items())
        }
        resource_hash = canonical_hash(resource_dict)
        logs.append(
            EnvelopeHydrationLogEntry(
                timestamp=ts,
                step="determinism",
                event_kind="resource_resolution_hash_computed",
                details=f"hash={resource_hash[:16]}...",
                ordering_index=index,
            )
        )
        index += 1

        # Transition graph hash
        transition_dict = {
            key: [t.to_canonical_dict() for t in value] for key, value in sorted(runtime_scena.transition_graph.items())
        }
        transition_hash = canonical_hash(transition_dict)
        logs.append(
            EnvelopeHydrationLogEntry(
                timestamp=ts,
                step="determinism",
                event_kind="transition_graph_hash_computed",
                details=f"hash={transition_hash[:16]}...",
                ordering_index=index,
            )
        )
        index += 1

        # Envelope construction hash (combines all component hashes)
        envelope_dict = {
            "provider": provider_hash,
            "persona": persona_hash,
            "safety": safety_hash,
            "resource": resource_hash,
            "transition": transition_hash,
        }
        envelope_hash = canonical_hash(envelope_dict)
        logs.append(
            EnvelopeHydrationLogEntry(
                timestamp=ts,
                step="determinism",
                event_kind="envelope_construction_hash_computed",
                details=f"hash={envelope_hash[:16]}...",
                ordering_index=index,
            )
        )
        index += 1

        # Determinism hash (final canonical hash combining all hashes)
        determinism_dict = {
            "envelope": envelope_hash,
            "timestamp": ts,
        }
        determinism_hash = canonical_hash(determinism_dict)
        logs.append(
            EnvelopeHydrationLogEntry(
                timestamp=ts,
                step="determinism",
                event_kind="envelope_determinism_hash_computed",
                details=f"hash={determinism_hash[:16]}...",
                ordering_index=index,
            )
        )
        index += 1

        return provider_hash, persona_hash, safety_hash, resource_hash, transition_hash, envelope_hash, determinism_hash

    # -- Lineage metadata hydration (new) ----------------------------------------
    def _hydrate_lineage_new(
        self,
        runtime_scena: RuntimeScena,
        ts: str,
        logs: list[EnvelopeHydrationLogEntry],
        index: int,
    ) -> tuple[str, tuple[str, ...]]:
        """Generate lineage identity and chain."""
        lineage_id = f"lineage:{runtime_scena.scena_id}:{ts}"
        lineage_chain = (lineage_id,)
        logs.append(
            EnvelopeHydrationLogEntry(
                timestamp=ts,
                step="lineage",
                event_kind="lineage_identity_created",
                details=f"lineage_id={lineage_id}",
                ordering_index=index,
            )
        )
        return lineage_id, lineage_chain

    # -- Governance metadata hydration (new) -----------------------------------
    def _hydrate_governance_new(
        self,
        runtime_scena: RuntimeScena,
        ts: str,
        logs: list[EnvelopeHydrationLogEntry],
        index: int,
    ) -> tuple[str, tuple[str, ...], tuple[str, ...], tuple[str, ...], tuple[dict[str, Any], ...]]:
        """Extract and validate governance metadata (preliminary)."""
        # Governance envelope is embedded in RuntimeScena (carried from EffectiveIR)
        # For now, we extract posture and basic metadata; full validation is in Phase I.3

        posture = runtime_scena.safety_posture or "default"
        requirements: list[str] = []
        forbids: list[str] = []
        compatibility: list[str] = []
        validation_log: list[dict[str, Any]] = []

        logs.append(
            EnvelopeHydrationLogEntry(
                timestamp=ts,
                step="governance",
                event_kind="governance_posture_resolved",
                details=f"posture={posture}",
                ordering_index=index,
            )
        )

        return (
            posture,
            tuple(sorted(requirements)),
            tuple(sorted(forbids)),
            tuple(sorted(compatibility)),
            tuple(validation_log),
        )
