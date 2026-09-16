"""
CCE Exception Hierarchy

Authoritative contract:
    docs/design/chorais/cognition-engine-api.md
"""


# ============================================================
# Base Error
# ============================================================


class CognitionEngineError(Exception):
    """Base exception for all Cognition Engine errors."""

    pass


# ============================================================
# Schema / IO / Validation Errors
# ============================================================


class SchemaViolation(CognitionEngineError):
    """Raised when schema constraints are violated."""

    pass


class IOConstraintViolation(CognitionEngineError):
    """Raised when persona/cluster IO constraints are violated."""

    pass


class MultiplicityViolation(IOConstraintViolation):
    """Raised when IO multiplicity rules are violated."""

    pass


class DeterminismViolation(CognitionEngineError):
    """Raised when deterministic guarantees are violated."""

    pass


class TraceIntegrityError(CognitionEngineError):
    """Raised when trace structure is invalid."""

    pass


# ============================================================
# Prompt Construction / Builder Errors
# ============================================================


class PromptBuildError(CognitionEngineError):
    """Raised when persona/cluster prompt construction fails."""

    pass


# ============================================================
# Governance / Authority Errors
# ============================================================


class GovernanceViolation(CognitionEngineError):
    """Raised when governance boundaries are violated."""

    pass


class AuthorityViolation(GovernanceViolation):
    """Raised when persona/cluster authority rules are violated."""

    pass


# ============================================================
# Execution Context / Intent / Risk Errors
# ============================================================


class IntentBindingError(CognitionEngineError):
    """Raised when user intent cannot be bound."""

    pass


class RiskComputationError(CognitionEngineError):
    """Raised when risk level cannot be computed."""

    pass


# ============================================================
# Weight / Behaviour / Epistemic Errors
# ============================================================


class WeightCompositionError(CognitionEngineError):
    """Raised when weight composition fails."""

    pass


class BehaviourTriggerError(CognitionEngineError):
    """Raised when behaviour mode triggers fail."""

    pass


class EpistemicOperationViolation(CognitionEngineError):
    """Raised when an epistemic operation violates constraints."""

    pass


# ============================================================
# Consensus / Metadata / Hooks / Memory Errors
# ============================================================


class ConsensusComputationError(CognitionEngineError):
    """Raised when consensus aggregation fails."""

    pass


class MetadataPropagationError(CognitionEngineError):
    """Raised when metadata propagation fails."""

    pass


class HookExecutionError(CognitionEngineError):
    """Raised when persona/cluster hooks fail."""

    pass


class MemoryScopeError(CognitionEngineError):
    """Raised when ephemeral memory allocation fails."""

    pass


# ============================================================
# Signals / Orchestration Errors
# ============================================================


class SignalDispatchError(CognitionEngineError):
    """Raised when signal emission fails."""

    pass


class OrchestrationError(CognitionEngineError):
    """Raised when the execution orchestrator encounters an unrecoverable error."""

    pass
