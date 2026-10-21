"""X.8.2 evaluator contract package.

A6 boundary (WU-2 §3.3): this package is the registry-admission pipeline. It
never dispatches actions. ``chorais.execution.runtime_evaluator_invocation``
consumes these evaluators inside stage execution; action semantics live on
the execution path, not here.
"""

from chorais.execution.evaluators.contract import (
    BaseEvaluator,
    DiagnosticProvenance,
    EVALUATOR_DIAGNOSTIC_DOMAIN_BY_EVALUATOR,
    EvaluatorContext,
    EvaluatorDiagnosticDomain,
    EvaluatorDiagnostic,
    EvaluatorMetadata,
    EvaluatorResult,
    EvaluatorSeverity,
    EvaluatorSubject,
    ensure_evaluator_contract,
)
from chorais.execution.evaluators.pipeline import (
    CANONICAL_EVALUATOR_ORDER,
    INVOCATION_CONTEXT_ORDER,
    EvaluatorInvocationContext,
    EvaluatorPhase,
    EvaluatorPipelineContractError,
    EvaluatorPipelineTrace,
    expected_evaluator_order,
    run_evaluator_pipeline,
)
from chorais.execution.evaluators.governance import (
    GovernanceEvaluator,
    GovernancePolicy,
    GovernancePosture,
)
from chorais.execution.evaluators.security import (
    SecurityEvaluator,
    SecurityPolicy,
    SecurityPosture,
)
from chorais.execution.evaluators.precedence import (
    PrecedenceEvaluator,
    PrecedencePolicy,
    PrecedenceSourceType,
)
from chorais.execution.evaluators.federation import (
    FederationEvaluator,
    FederationLocation,
    FederationPolicy,
)
from chorais.execution.evaluators.compatibility import (
    CompatibilityEvaluator,
    CompatibilityPolicy,
)
from chorais.execution.evaluators.replay_sealing import (
    ReplaySealingEvaluator,
    ReplaySealingPolicy,
)
from chorais.execution.evaluators.cache import (
    CacheScope,
    CacheStats,
    EvaluatorCacheStore,
    build_cache_scope,
    build_evaluator_cache_key,
    build_pipeline_cache_key,
    canonical_cache_fingerprint,
)
from chorais.execution.evaluators.test_harness import (
    DeterministicInputFactory,
    DiagnosticStabilityValidator,
    HarnessInput,
    HarnessReport,
    HashStabilityValidator,
    MutationGuard,
    assert_diagnostics_sorted_by_code,
    diagnostic_signature,
    run_determinism_harness,
    run_pipeline_replay,
)

__all__ = [
    "BaseEvaluator",
    "CANONICAL_EVALUATOR_ORDER",
    "CompatibilityEvaluator",
    "CompatibilityPolicy",
    "CacheScope",
    "CacheStats",
    "DiagnosticProvenance",
    "DiagnosticStabilityValidator",
    "DeterministicInputFactory",
    "EVALUATOR_DIAGNOSTIC_DOMAIN_BY_EVALUATOR",
    "EvaluatorContext",
    "EvaluatorCacheStore",
    "EvaluatorDiagnosticDomain",
    "EvaluatorDiagnostic",
    "EvaluatorInvocationContext",
    "EvaluatorMetadata",
    "EvaluatorPhase",
    "EvaluatorPipelineContractError",
    "EvaluatorPipelineTrace",
    "EvaluatorResult",
    "EvaluatorSeverity",
    "EvaluatorSubject",
    "FederationEvaluator",
    "FederationLocation",
    "FederationPolicy",
    "GovernanceEvaluator",
    "GovernancePolicy",
    "GovernancePosture",
    "HarnessInput",
    "HarnessReport",
    "HashStabilityValidator",
    "INVOCATION_CONTEXT_ORDER",
    "MutationGuard",
    "PrecedenceEvaluator",
    "PrecedencePolicy",
    "PrecedenceSourceType",
    "ReplaySealingEvaluator",
    "ReplaySealingPolicy",
    "SecurityEvaluator",
    "SecurityPolicy",
    "SecurityPosture",
    "assert_diagnostics_sorted_by_code",
    "build_cache_scope",
    "build_evaluator_cache_key",
    "build_pipeline_cache_key",
    "canonical_cache_fingerprint",
    "diagnostic_signature",
    "ensure_evaluator_contract",
    "expected_evaluator_order",
    "run_determinism_harness",
    "run_pipeline_replay",
    "run_evaluator_pipeline",
]
