"""
CCE Contract & Data Models

Authoritative contract:
    docs/design/chorais/cognition-engine-api.md
"""

from dataclasses import dataclass
from typing import TYPE_CHECKING, Any, Mapping, Optional, Sequence

if TYPE_CHECKING:
    from cognition.trace.model import Trace

# ============================================================
# Contract Models (Persona / Cluster)
# ============================================================


@dataclass(frozen=True)
class PersonaModel:
    """
    Canonical persona contract loaded by the Cognition Engine.
    """

    persona_id: str
    version: str
    cognition: Mapping[str, Any]
    config: Mapping[str, Any]
    weights: Mapping[str, float] | None = None
    behaviour_config: Mapping[str, Any] | None = None
    hooks_config: Mapping[str, Any] | None = None
    memory_spec: Mapping[str, Any] | None = None
    governance_spec: Mapping[str, Any] | None = None
    metadata: Mapping[str, Any] | None = None


@dataclass(frozen=True)
class ClusterModel:
    """
    Canonical cluster contract loaded by the Cognition Engine.
    """

    cluster_id: str
    version: str
    cognition: Mapping[str, Any]
    config: Mapping[str, Any]
    persona_ids: Sequence[str] | None = None
    weights: Mapping[str, float] | None = None
    hooks_config: Mapping[str, Any] | None = None
    memory_spec: Mapping[str, Any] | None = None
    governance_spec: Mapping[str, Any] | None = None
    metadata: Mapping[str, Any] | None = None


# ============================================================
# Governance Context
# ============================================================


@dataclass(frozen=True)
class GovernanceContext:
    """
    Governance profile and rights for the current execution.
    """

    profile_id: str
    policy_version: str
    rights: Mapping[str, Any]


# ============================================================
# Execution Context
# ============================================================


@dataclass(frozen=True)
class ExecutionContext:
    """
    ExecutionContext is passed to every subsystem in the Cognition Engine.
    """

    execution_id: str
    request_id: str
    input_payload: Mapping[str, Any]
    user_intent: str
    risk_level: str
    cluster_type: str | None
    governance: GovernanceContext
    determinism_seed: str
    routing_metadata: Mapping[str, str]
    metadata: Mapping[str, Any] | None = None


# ============================================================
# Persona Execution Result
# ============================================================


@dataclass(frozen=True)
class PersonaExecutionResult:
    """
    Output of a single persona execution.
    """

    persona_id: str
    output_payload: Mapping[str, Any]
    metadata: Mapping[str, Any]
    confidence: float | None
    dissent: bool | None
    trace_event_ids: Sequence[str]

    # Additional fields required by consensus, cluster, and governance layers
    behaviour_state: Mapping[str, Any] | None = None
    effective_weights: Mapping[str, float] | None = None
    propagated_metadata: Mapping[str, Any] | None = None
    model_version: Optional[str] = None
    score: Optional[float] = None


# ============================================================
# Consensus Result
# ============================================================


@dataclass(frozen=True)
class ConsensusResult:
    """
    Aggregated ranking of persona outputs.
    """

    ranked_persona_ids: Sequence[str]
    ranked_candidates: Sequence[Mapping[str, Any]]
    veto_triggered: bool
    dissent_ratio: float
    aggregation_mode: str
    rationale: Mapping[str, Any]

    # Additional fields required by cluster prompt builder
    scores: Mapping[str, float] | None = None
    selected_persona_id: Optional[str] = None
    metadata: Mapping[str, Any] | None = None


# ============================================================
# Cluster Execution Result
# ============================================================


@dataclass(frozen=True)
class ClusterExecutionResult:
    """
    Output of the cluster-level execution stage.
    """

    cluster_id: str
    output_type: str
    output_payload: Mapping[str, Any]
    metadata: Mapping[str, Any]
    trace_event_ids: Sequence[str]


# ============================================================
# Final Cognition Result
# ============================================================


@dataclass(frozen=True)
class CognitionExecutionResult:
    """
    Final output returned by the Cognition Engine.
    """

    output_payload: Mapping[str, Any]
    output_type: str
    metadata: Mapping[str, Any]
    trace_hash: str
    trace: "Trace"  # forward reference
