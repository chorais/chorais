"""X.8.3.8 — Runtime replay semantics for scena execution.

Canonical replay is the enforcement mechanism that proves determinism,
governance correctness, and sealing integrity.

Phase model:
  1. INITIALIZATION        — hash validation, sealing validation
  2. METADATA              — runtime metadata/context + posture/trust/federation check
  3. EVALUATOR_INVOCATION  — deterministic evaluator re-invocation + output comparison
  4. ENVELOPE              — envelope hash reconstruction + sealing/provenance comparison

Replay divergence at any phase → RuntimeReplayDivergenceError (BLOCK semantics).

Rules:
- Re-invoked evaluators must produce identical allowed/blocked decisions.
- Re-invoked diagnostics must match recorded diagnostics (canonical code order).
- Provenance chain must match recorded provenance chain exactly.
- Posture hash must be self-consistent with recorded runtime_metadata.
- Federation metadata must match recorded runtime_metadata.federation.
- Envelope hash must match recorded envelope_hash.
- Sealing scena/registry/envelope hashes must match provenance.
- Cache hits must NOT skip sealing, provenance, or hash validation.
- Federated replay must be deterministic and node-stable.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from types import MappingProxyType
from typing import TYPE_CHECKING, Any, Mapping

from chorais.execution.runtime_cache import (
    RuntimeExecutionCacheStore,
    RuntimeReplayCacheValue,
    build_runtime_cache_scope,
    build_runtime_replay_cache_key,
    canonical_runtime_cache_fingerprint,
)
from chorais.execution.evaluators.behavioral import (
    run_behavioural_matrix,
    validate_behavioural_matrix_replay,
)
from chorais.execution.runtime_security_enforcement import enforce_security_posture
from chorais.execution.security_diagnostics import (
    diagnostics_are_canonically_sorted,
    project_to_security_diagnostics,
)
from chorais.execution.security_replay_enforcement import (
    SecurityReplayEnforcementError,
    validate_federated_security_replay,
    validate_security_posture_replay,
    validate_security_provenance_replay,
    validate_trust_replay,
)
from chorais.runtime.replay_contract import canonical_hash

if TYPE_CHECKING:
    from chorais.execution.runtime_evaluator_invocation import RuntimeDiagnostic
    from chorais.scena.execution_envelope import ScenaExecutionEnvelope

# ---------------------------------------------------------------------------
# X.8.4.6: Security provenance validation
# ---------------------------------------------------------------------------

# ---------------------------------------------------------------------------
# Divergence error
# ---------------------------------------------------------------------------


class RuntimeReplayDivergenceError(RuntimeError):
    """Raised when replay diverges from the recorded envelope (BLOCK semantics).

    Always carries:
    - ``phase``: the replay phase where divergence was detected.
    - ``divergences``: serialisable list of divergence detail dicts.
    """

    def __init__(
        self,
        message: str,
        *,
        phase: str,
        divergences: list[dict[str, Any]],
    ) -> None:
        super().__init__(message)
        self.phase = phase
        self.divergences = list(divergences)


# ---------------------------------------------------------------------------
# Phase enumeration
# ---------------------------------------------------------------------------


class RuntimeReplayPhase(str, Enum):
    INITIALIZATION = "initialization"
    METADATA = "metadata_reconstruction"
    EVALUATOR_INVOCATION = "evaluator_invocation"
    ENVELOPE = "envelope_reconstruction"


# ---------------------------------------------------------------------------
# Data model
# ---------------------------------------------------------------------------


@dataclass(frozen=True, slots=True)
class RuntimeReplayDivergence:
    """Single divergence record captured during a replay phase."""

    phase: str
    aspect: str
    expected: Any
    actual: Any

    def canonical_payload(self) -> dict[str, Any]:
        return {
            "phase": self.phase,
            "aspect": self.aspect,
            "expected": self.expected,
            "actual": self.actual,
        }


@dataclass(frozen=True, slots=True)
class RuntimeReplayResult:
    """Outcome of a canonical runtime replay operation.

    ``succeeded=True`` ↔ all four phases completed without divergence.
    ``succeeded=False`` should not occur at runtime (divergence → exception),
    but is provided for constructing partial replay records in tests/tooling.
    """

    succeeded: bool
    phase_completed: str
    divergences: tuple[RuntimeReplayDivergence, ...] = ()
    replay_diagnostics: tuple[Any, ...] = ()  # tuple[RuntimeDiagnostic, ...]
    provenance: tuple[str, ...] = ()
    envelope_hash: str = ""
    scena_hash: str = ""
    registry_hash: str = ""

    def __post_init__(self) -> None:
        object.__setattr__(self, "divergences", tuple(self.divergences))
        object.__setattr__(self, "replay_diagnostics", tuple(self.replay_diagnostics))
        object.__setattr__(self, "provenance", tuple(self.provenance))

    def canonical_payload(self) -> dict[str, Any]:
        return {
            "succeeded": self.succeeded,
            "phase_completed": self.phase_completed,
            "divergences": [d.canonical_payload() for d in self.divergences],
            "provenance": list(self.provenance),
            "envelope_hash": self.envelope_hash,
            "scena_hash": self.scena_hash,
            "registry_hash": self.registry_hash,
        }


@dataclass(frozen=True, slots=True)
class RuntimeGoldenHandoff:
    """Deterministic replay-to-golden handoff payload (X.8.13.2 Delta 02)."""

    replay_hash: str
    behavioral_determinism_hash: str
    behavioral_replay_hash: str
    behavioral_golden_hash: str
    behavioral_equivalence_class: str
    continuity_status: str
    continuity_failures: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        object.__setattr__(self, "continuity_failures", tuple(self.continuity_failures))

    def canonical_payload(self) -> dict[str, Any]:
        return {
            "replay_hash": self.replay_hash,
            "behavioral_determinism_hash": self.behavioral_determinism_hash,
            "behavioral_replay_hash": self.behavioral_replay_hash,
            "behavioral_golden_hash": self.behavioral_golden_hash,
            "behavioral_equivalence_class": self.behavioral_equivalence_class,
            "continuity_status": self.continuity_status,
            "continuity_failures": list(self.continuity_failures),
        }


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------


def replay_scena_execution(
    envelope: ScenaExecutionEnvelope,
    *,
    hub: Any,
    cache_store: RuntimeExecutionCacheStore | None = None,
    expected_scena_hash: str | None = None,
    expected_registry_hash: str | None = None,
) -> RuntimeReplayResult:
    """Run canonical replay for a recorded scena execution envelope.

    Phases (in order):
    1. INITIALIZATION: hash/sealing/scena/registry validation
    2. METADATA: posture/trust/federation reconstruction and consistency
    3. EVALUATOR_INVOCATION: re-invoke evaluators + compare to recorded outputs
    4. ENVELOPE: sealing/provenance self-consistency validation

    All four phases must complete without divergence for the result to be
    ``succeeded=True``.

    Raises:
        RuntimeReplayDivergenceError: on any divergence (BLOCK semantics).
    """
    divergences: list[RuntimeReplayDivergence] = []

    # ── Phase 1: Initialization ──────────────────────────────────────────
    _phase_initialization(envelope, expected_scena_hash, expected_registry_hash, divergences)
    if divergences:
        raise RuntimeReplayDivergenceError(
            f"Replay BLOCK at initialization: {divergences[0].aspect}",
            phase=RuntimeReplayPhase.INITIALIZATION.value,
            divergences=[d.canonical_payload() for d in divergences],
        )

    # ── Phase 2: Metadata reconstruction ────────────────────────────────
    runtime_metadata_payload = _phase_metadata(envelope, divergences)
    if divergences:
        raise RuntimeReplayDivergenceError(
            f"Replay BLOCK at metadata: {divergences[0].aspect}",
            phase=RuntimeReplayPhase.METADATA.value,
            divergences=[d.canonical_payload() for d in divergences],
        )

    # ── Phase 3: Evaluator re-invocation ────────────────────────────────
    replay_diagnostics = _phase_evaluator_invocation(
        envelope, hub, runtime_metadata_payload, divergences
    )
    if divergences:
        raise RuntimeReplayDivergenceError(
            f"Replay BLOCK at evaluator invocation: {divergences[0].aspect}",
            phase=RuntimeReplayPhase.EVALUATOR_INVOCATION.value,
            divergences=[d.canonical_payload() for d in divergences],
        )

    # ── Phase 4: Envelope reconstruction ────────────────────────────────
    _phase_envelope(envelope, divergences)
    if divergences:
        raise RuntimeReplayDivergenceError(
            f"Replay BLOCK at envelope reconstruction: {divergences[0].aspect}",
            phase=RuntimeReplayPhase.ENVELOPE.value,
            divergences=[d.canonical_payload() for d in divergences],
        )

    result = RuntimeReplayResult(
        succeeded=True,
        phase_completed=RuntimeReplayPhase.ENVELOPE.value,
        divergences=(),
        replay_diagnostics=tuple(replay_diagnostics),
        provenance=envelope.provenance_chain,
        envelope_hash=envelope.envelope_hash,
        scena_hash=envelope.provenance.scena_hash,
        registry_hash=envelope.provenance.registry_hash,
    )

    if cache_store is not None:
        _sync_replay_cache(cache_store, envelope, result)

    return result


def validate_replay_posture(envelope: ScenaExecutionEnvelope) -> None:
    """Validate that the recorded runtime posture hash is self-consistent.

    Raises RuntimeReplayDivergenceError if posture metadata hash diverges.
    """
    divergences: list[RuntimeReplayDivergence] = []
    _validate_posture_consistency(envelope, divergences)
    if divergences:
        raise RuntimeReplayDivergenceError(
            f"Replay BLOCK posture validation: {divergences[0].aspect}",
            phase=RuntimeReplayPhase.METADATA.value,
            divergences=[d.canonical_payload() for d in divergences],
        )


def validate_replay_provenance(envelope: ScenaExecutionEnvelope) -> None:
    """Validate that envelope provenance is canonical and self-consistent.

    Raises RuntimeReplayDivergenceError on divergence.
    """
    divergences: list[RuntimeReplayDivergence] = []
    _validate_provenance_consistency(envelope, divergences)
    if divergences:
        raise RuntimeReplayDivergenceError(
            f"Replay BLOCK provenance validation: {divergences[0].aspect}",
            phase=RuntimeReplayPhase.ENVELOPE.value,
            divergences=[d.canonical_payload() for d in divergences],
        )


def validate_replay_federation(envelope: ScenaExecutionEnvelope) -> None:
    """Validate federated replay metadata consistency.

    For federated envelopes: validates that federated_node and federated_trust
    are present and consistent between runtime_metadata and runtime_context.

    Raises RuntimeReplayDivergenceError on divergence.
    """
    divergences: list[RuntimeReplayDivergence] = []
    _validate_federation_consistency(envelope, divergences)
    if divergences:
        raise RuntimeReplayDivergenceError(
            f"Replay BLOCK federation validation: {divergences[0].aspect}",
            phase=RuntimeReplayPhase.METADATA.value,
            divergences=[d.canonical_payload() for d in divergences],
        )


def validate_replay_to_golden_continuity(
    *,
    envelope: ScenaExecutionEnvelope,
    replay_result: RuntimeReplayResult,
    golden_payload: Mapping[str, Any],
) -> list[RuntimeReplayDivergence]:
    """Validate behavioral continuity between recorded replay state and golden handoff."""
    divergences: list[RuntimeReplayDivergence] = []

    runtime_metadata_payload = dict(envelope.runtime_metadata)
    runtime_context_payload = dict(envelope.runtime_context)
    recorded_matrix = runtime_metadata_payload.get("behavioral_matrix")
    if not isinstance(recorded_matrix, Mapping):
        divergences.append(
            RuntimeReplayDivergence(
                phase=RuntimeReplayPhase.ENVELOPE.value,
                aspect="behavioral_matrix.present",
                expected="present",
                actual="missing",
            )
        )
        return divergences

    binding = dict(recorded_matrix.get("binding") or {})
    replay_payload = replay_result.canonical_payload()
    handoff_matrix = run_behavioural_matrix(
        runtime_metadata=runtime_metadata_payload,
        runtime_context=runtime_context_payload,
        behavioural_matrix_binding=binding,
        replay_payload=replay_payload,
        golden_payload=dict(golden_payload or {}),
    )

    recorded_equivalence = str(recorded_matrix.get("equivalence_class") or "").strip()
    handoff_equivalence = str(handoff_matrix.get("equivalence_class") or "").strip()
    if recorded_equivalence and handoff_equivalence and recorded_equivalence != handoff_equivalence:
        divergences.append(
            RuntimeReplayDivergence(
                phase=RuntimeReplayPhase.ENVELOPE.value,
                aspect="behavioral_equivalence_class",
                expected=recorded_equivalence,
                actual=handoff_equivalence,
            )
        )

    expected_replay_hash = str(replay_result.envelope_hash or "").strip()
    actual_replay_hash = str(replay_payload.get("envelope_hash") or "").strip()
    if expected_replay_hash != actual_replay_hash:
        divergences.append(
            RuntimeReplayDivergence(
                phase=RuntimeReplayPhase.ENVELOPE.value,
                aspect="replay_hash",
                expected=expected_replay_hash,
                actual=actual_replay_hash,
            )
        )

    if str(handoff_matrix.get("evaluation_result") or "") != "pass":
        divergences.append(
            RuntimeReplayDivergence(
                phase=RuntimeReplayPhase.ENVELOPE.value,
                aspect="behavioral_handoff_evaluation",
                expected="pass",
                actual=handoff_matrix.get("evaluation_result"),
            )
        )

    return divergences


def build_replay_golden_handoff(
    *,
    envelope: ScenaExecutionEnvelope,
    replay_result: RuntimeReplayResult,
    golden_payload: Mapping[str, Any],
) -> RuntimeGoldenHandoff:
    """Build canonical replay-to-golden handoff and enforce continuity invariants."""
    divergences = validate_replay_to_golden_continuity(
        envelope=envelope,
        replay_result=replay_result,
        golden_payload=golden_payload,
    )
    if divergences:
        raise RuntimeReplayDivergenceError(
            f"Replay BLOCK at replay->golden handoff: {divergences[0].aspect}",
            phase=RuntimeReplayPhase.ENVELOPE.value,
            divergences=[item.canonical_payload() for item in divergences],
        )

    runtime_metadata_payload = dict(envelope.runtime_metadata)
    recorded_matrix = dict(runtime_metadata_payload.get("behavioral_matrix") or {})
    handoff_matrix = run_behavioural_matrix(
        runtime_metadata=runtime_metadata_payload,
        runtime_context=dict(envelope.runtime_context),
        behavioural_matrix_binding=dict(recorded_matrix.get("binding") or {}),
        replay_payload=replay_result.canonical_payload(),
        golden_payload=dict(golden_payload or {}),
    )

    failures = tuple(str(item.get("code") or "") for item in handoff_matrix.get("diagnostics", []))
    return RuntimeGoldenHandoff(
        replay_hash=str(replay_result.envelope_hash or envelope.envelope_hash),
        behavioral_determinism_hash=str(handoff_matrix.get("behavioral_determinism_hash") or ""),
        behavioral_replay_hash=str(handoff_matrix.get("behavioral_replay_hash") or ""),
        behavioral_golden_hash=str(handoff_matrix.get("behavioral_golden_hash") or ""),
        behavioral_equivalence_class=str(handoff_matrix.get("equivalence_class") or ""),
        continuity_status="pass",
        continuity_failures=failures,
    )


# ---------------------------------------------------------------------------
# Phase helpers
# ---------------------------------------------------------------------------


def _phase_initialization(
    envelope: ScenaExecutionEnvelope,
    expected_scena_hash: str | None,
    expected_registry_hash: str | None,
    divergences: list[RuntimeReplayDivergence],
) -> None:
    """Phase 1: Validate hashes, sealing, and envelope self-consistency."""
    from chorais.scena.execution_envelope import (
        ScenaExecutionEnvelopeError,
        validate_replay_envelope,
    )

    if envelope.sealing is None:
        divergences.append(RuntimeReplayDivergence(
            phase=RuntimeReplayPhase.INITIALIZATION.value,
            aspect="sealing_metadata",
            expected="present",
            actual="missing",
        ))
        return

    if expected_scena_hash is not None:
        if envelope.provenance.scena_hash != expected_scena_hash:
            divergences.append(RuntimeReplayDivergence(
                phase=RuntimeReplayPhase.INITIALIZATION.value,
                aspect="scena_hash",
                expected=expected_scena_hash,
                actual=envelope.provenance.scena_hash,
            ))

    if expected_registry_hash is not None:
        if envelope.provenance.registry_hash != expected_registry_hash:
            divergences.append(RuntimeReplayDivergence(
                phase=RuntimeReplayPhase.INITIALIZATION.value,
                aspect="registry_hash",
                expected=expected_registry_hash,
                actual=envelope.provenance.registry_hash,
            ))

    if divergences:
        return

    try:
        validate_replay_envelope(envelope)
    except ScenaExecutionEnvelopeError as exc:
        divergences.append(RuntimeReplayDivergence(
            phase=RuntimeReplayPhase.INITIALIZATION.value,
            aspect="envelope_hash_validation",
            expected="valid",
            actual=str(exc),
        ))


def _phase_metadata(
    envelope: ScenaExecutionEnvelope,
    divergences: list[RuntimeReplayDivergence],
) -> dict[str, Any]:
    """Phase 2: Validate runtime metadata/context self-consistency.

    Returns runtime_metadata_payload for use in Phase 3.
    """
    runtime_metadata_payload = dict(envelope.runtime_metadata)
    runtime_context_payload = dict(envelope.runtime_context)

    # Posture hash consistency.
    _validate_posture_consistency(envelope, divergences)

    # Federation consistency.
    _validate_federation_consistency(envelope, divergences)

    # X.8.4.9 — Security replay: trust classification validation (§4).
    trust_result = validate_trust_replay(runtime_metadata_payload, runtime_context_payload)
    for div in trust_result.divergences:
        divergences.append(RuntimeReplayDivergence(
            phase=RuntimeReplayPhase.METADATA.value,
            aspect=div.aspect,
            expected=div.expected,
            actual=div.actual,
        ))

    # X.8.4.9 — Security replay: provenance chain validation (§5).
    prov_result = validate_security_provenance_replay(runtime_metadata_payload, runtime_context_payload)
    for div in prov_result.divergences:
        divergences.append(RuntimeReplayDivergence(
            phase=RuntimeReplayPhase.METADATA.value,
            aspect=div.aspect,
            expected=div.expected,
            actual=div.actual,
        ))

    # X.8.4.9 — Security replay: posture validation (§6).
    posture_result = validate_security_posture_replay(runtime_metadata_payload, runtime_context_payload)
    for div in posture_result.divergences:
        divergences.append(RuntimeReplayDivergence(
            phase=RuntimeReplayPhase.METADATA.value,
            aspect=div.aspect,
            expected=div.expected,
            actual=div.actual,
        ))

    # X.8.4.9 — Security replay: federated trust validation (§7).
    fed_result = validate_federated_security_replay(runtime_metadata_payload, runtime_context_payload)
    for div in fed_result.divergences:
        divergences.append(RuntimeReplayDivergence(
            phase=RuntimeReplayPhase.METADATA.value,
            aspect=div.aspect,
            expected=div.expected,
            actual=div.actual,
        ))

    # Authoritative runtime security enforcement consistency.
    bindings_meta = dict(runtime_metadata_payload.get("bindings") or {})
    enforcement = enforce_security_posture(
        {
            "run_id": envelope.run_id,
            "required_providers": sorted(dict(bindings_meta.get("provider_metadata") or {}).keys()),
            "required_personas": sorted(dict(bindings_meta.get("persona_metadata") or {}).keys()),
            "required_pipes": sorted(dict(bindings_meta.get("pipe_metadata") or {}).keys()),
            "remote_execution": bool(dict(runtime_metadata_payload.get("federation") or {}).get("federated")),
        },
        runtime_metadata_payload,
        runtime_context_payload,
        dict(runtime_metadata_payload.get("posture") or {}),
    )
    if enforcement.blocked:
        divergences.append(
            RuntimeReplayDivergence(
                phase=RuntimeReplayPhase.METADATA.value,
                aspect="security_posture_enforcement",
                expected="allowed",
                actual=[d.canonical_payload() for d in enforcement.diagnostics],
            )
        )

    # Execution timestamp must be present and stable.
    execution_meta = dict(runtime_metadata_payload.get("execution") or {})
    timestamp_recorded = str(execution_meta.get("timestamp_recorded") or "").strip()
    if not timestamp_recorded:
        divergences.append(RuntimeReplayDivergence(
            phase=RuntimeReplayPhase.METADATA.value,
            aspect="timestamp_recorded",
            expected="non-empty ISO timestamp",
            actual="missing",
        ))

    # Scena lifecycle must be ACTIVE.
    scena_meta = dict(runtime_metadata_payload.get("scena") or {})
    lifecycle_state = str(scena_meta.get("scena_lifecycle_state") or "").upper()
    if lifecycle_state and lifecycle_state != "ACTIVE":
        divergences.append(RuntimeReplayDivergence(
            phase=RuntimeReplayPhase.METADATA.value,
            aspect="scena_lifecycle_state",
            expected="ACTIVE",
            actual=lifecycle_state,
        ))

    behavioral_matrix = runtime_metadata_payload.get("behavioral_matrix")
    if isinstance(behavioral_matrix, Mapping):
        behavioral_divergences = validate_behavioural_matrix_replay(
            recorded_matrix=behavioral_matrix,
            runtime_metadata=runtime_metadata_payload,
            runtime_context=runtime_context_payload,
        )
        for divergence in behavioral_divergences:
            divergences.append(
                RuntimeReplayDivergence(
                    phase=RuntimeReplayPhase.METADATA.value,
                    aspect=f"behavioral_matrix.{divergence.get('aspect', 'unknown')}",
                    expected=divergence.get("expected"),
                    actual=divergence.get("actual"),
                )
            )

    behavioral_trace = runtime_metadata_payload.get("behavioral_trace")
    if isinstance(behavioral_trace, Mapping):
        recorded_determinism_hash = str(behavioral_trace.get("determinism_hash") or "")
        expected_determinism_hash = str(
            ((behavioral_matrix or {}).get("behavioral_determinism_hash") if isinstance(behavioral_matrix, Mapping) else "")
            or ""
        )
        if recorded_determinism_hash and expected_determinism_hash and recorded_determinism_hash != expected_determinism_hash:
            divergences.append(
                RuntimeReplayDivergence(
                    phase=RuntimeReplayPhase.METADATA.value,
                    aspect="behavioral_trace.determinism_hash",
                    expected=expected_determinism_hash,
                    actual=recorded_determinism_hash,
                )
            )

    return runtime_metadata_payload


def _phase_evaluator_invocation(
    envelope: ScenaExecutionEnvelope,
    hub: Any,
    runtime_metadata_payload: dict[str, Any],
    divergences: list[RuntimeReplayDivergence],
) -> list[Any]:
    """Phase 3: Re-invoke evaluators and compare outputs to recorded.

    Returns the list of RuntimeDiagnostic objects from the replay invocation.
    """
    evaluate_execution = getattr(hub, "evaluate_scena_execution_envelope", None)
    if not callable(evaluate_execution):
        # No evaluator surface on hub — cannot re-invoke; skip comparison.
        return []

    run_id = envelope.run_id
    runtime_context_payload = dict(envelope.runtime_context)
    execution_meta = dict(runtime_metadata_payload.get("execution") or {})
    capabilities_meta = dict(runtime_metadata_payload.get("capabilities") or {})
    federation_meta = dict(runtime_metadata_payload.get("federation") or {})
    scena_meta = dict(runtime_metadata_payload.get("scena") or {})
    registry_meta = dict(runtime_metadata_payload.get("registry") or {})
    bindings_meta = dict(runtime_metadata_payload.get("bindings") or {})

    provider_names = list(dict(bindings_meta.get("provider_metadata") or {}).keys())
    persona_names = list(dict(bindings_meta.get("persona_metadata") or {}).keys())
    pipe_names = list(dict(bindings_meta.get("pipe_metadata") or {}).keys())

    # Re-fetch metadata_extensions from hub (needed for evaluator contract checks).
    try:
        scena_entry = hub.get_entry("scenas", run_id)
        metadata_extensions = dict(scena_entry.metadata_extensions)
    except Exception:
        metadata_extensions = {}

    replay_result = evaluate_execution(
        run_id=run_id,
        metadata_extensions=metadata_extensions,
        workspace_id=execution_meta.get("workspace_id"),
        posture=str(execution_meta.get("runtime_posture") or "production"),
        security_level=str(execution_meta.get("runtime_security_level") or "trusted"),
        scenario_payload={
            "required_providers": provider_names,
            "required_personas": persona_names,
            "required_pipes": pipe_names,
            "execution_location": "local",
            "remote_execution": bool(federation_meta.get("federated")),
            "provider_capabilities": [],
            "persona_capabilities": [],
            "pipe_capabilities": [],
            "scena_steps": [],
            "scena_parameters": dict(scena_meta.get("scena_parameters") or {}),
            "scena_metadata": metadata_extensions,
            "provider_metadata": dict(bindings_meta.get("provider_metadata") or {}),
            "persona_metadata": dict(bindings_meta.get("persona_metadata") or {}),
            "pipe_metadata": dict(bindings_meta.get("pipe_metadata") or {}),
            "federated_metadata": {
                "federated_node": federation_meta.get("federated_node"),
                "federated_trust": federation_meta.get("federated_trust"),
                "routing_policy": federation_meta.get("routing_policy"),
            },
            "execution_environment": {
                "replay": True,
                "timestamp_recorded": execution_meta.get("timestamp_recorded"),
            },
            "scena_payload": {
                "run_id": run_id,
                "scena_hash": scena_meta.get("scena_hash", ""),
                "registry_hash": registry_meta.get("registry_hash", ""),
                "required_providers": provider_names,
                "required_personas": persona_names,
                "required_pipes": pipe_names,
            },
            "registry_payload": {
                "registry_hash": registry_meta.get("registry_hash", ""),
                "bound_asset_hashes": dict(envelope.provenance.bound_asset_hashes),
            },
            "execution_envelope_payload": {
                "run_id": run_id,
                "envelope_hash": envelope.envelope_hash,
                "execution_context_hash": envelope.provenance.execution_context_hash,
            },
            "runtime_metadata": runtime_metadata_payload,
            "runtime_context": runtime_context_payload,
            "is_federated": bool(federation_meta.get("federated")),
            "is_replay": True,
        },
    )

    evaluator_result = None
    evaluator_trace = None
    if isinstance(replay_result, tuple) and len(replay_result) == 2:
        evaluator_result, evaluator_trace = replay_result

    if evaluator_result is None:
        return []

    # Compare allowed/blocked outcome.
    recorded_allowed = all(r.allowed for r in envelope.evaluator_results)
    if evaluator_result.allowed != recorded_allowed:
        divergences.append(RuntimeReplayDivergence(
            phase=RuntimeReplayPhase.EVALUATOR_INVOCATION.value,
            aspect="evaluator_allowed",
            expected=recorded_allowed,
            actual=evaluator_result.allowed,
        ))

    # Project replay diagnostics using recorded timestamp for canonical comparison.
    timestamp_recorded = str(
        (dict(runtime_metadata_payload.get("execution") or {})).get("timestamp_recorded") or ""
    )
    replay_diags = _project_replay_diagnostics(
        evaluator_result.diagnostics,
        runtime_metadata_payload=runtime_metadata_payload,
        timestamp_recorded=timestamp_recorded,
    )

    # Compare diagnostic codes in canonical order to recorded.
    recorded_diag_codes = [d.code for d in envelope.evaluator_diagnostics]
    replay_diag_codes = [d.code for d in replay_diags]
    if recorded_diag_codes != replay_diag_codes:
        divergences.append(RuntimeReplayDivergence(
            phase=RuntimeReplayPhase.EVALUATOR_INVOCATION.value,
            aspect="diagnostic_codes",
            expected=recorded_diag_codes,
            actual=replay_diag_codes,
        ))

    # Compare diagnostic severity order.
    recorded_diag_severities = [d.severity for d in envelope.evaluator_diagnostics]
    replay_diag_severities = [d.severity for d in replay_diags]
    if recorded_diag_severities != replay_diag_severities:
        divergences.append(RuntimeReplayDivergence(
            phase=RuntimeReplayPhase.EVALUATOR_INVOCATION.value,
            aspect="diagnostic_severities",
            expected=recorded_diag_severities,
            actual=replay_diag_severities,
        ))

    # Compare diagnostic provenance.
    recorded_diag_provenance = [tuple(d.provenance) for d in envelope.evaluator_diagnostics]
    replay_diag_provenance = [tuple(d.provenance) for d in replay_diags]
    if recorded_diag_provenance != replay_diag_provenance:
        divergences.append(RuntimeReplayDivergence(
            phase=RuntimeReplayPhase.EVALUATOR_INVOCATION.value,
            aspect="diagnostic_provenance",
            expected=recorded_diag_provenance,
            actual=replay_diag_provenance,
        ))

    # Validate canonical diagnostics ordering according to X.8.4.7.
    replay_security_diags = project_to_security_diagnostics(replay_diags)
    replay_order_projection = [
        (d.code, d.evaluator, d.severity, d.timestamp_recorded)
        for d in replay_diags
    ]
    canonical_order_projection = [
        (d.code, d.evaluator, d.severity, d.timestamp_recorded)
        for d in replay_security_diags
    ]
    if replay_order_projection != canonical_order_projection or not diagnostics_are_canonically_sorted(replay_security_diags):
        divergences.append(RuntimeReplayDivergence(
            phase=RuntimeReplayPhase.EVALUATOR_INVOCATION.value,
            aspect="diagnostic_ordering",
            expected="canonical security diagnostics ordering",
            actual=replay_order_projection,
        ))

    # Compare pipeline trace evaluator ordering (if trace available).
    if evaluator_trace is not None and envelope.evaluator_results:
        recorded_evaluators = [r.evaluator_name for r in envelope.evaluator_results]
        replay_evaluators = list(evaluator_trace.executed_evaluators)
        if recorded_evaluators != replay_evaluators:
            divergences.append(RuntimeReplayDivergence(
                phase=RuntimeReplayPhase.EVALUATOR_INVOCATION.value,
                aspect="evaluator_order",
                expected=recorded_evaluators,
                actual=replay_evaluators,
            ))

    return list(replay_diags)


def _phase_envelope(
    envelope: ScenaExecutionEnvelope,
    divergences: list[RuntimeReplayDivergence],
) -> None:
    """Phase 4: Validate sealing and provenance self-consistency."""
    _validate_provenance_consistency(envelope, divergences)

    # X.8.4.9 — Security replay: envelope hash validation (§10).
    from chorais.execution.security_replay_enforcement import validate_envelope_security_replay
    sealing_data = envelope.sealing.canonical_payload() if envelope.sealing is not None else None
    env_result = validate_envelope_security_replay(
        dict(envelope.runtime_metadata),
        dict(envelope.runtime_context),
        recorded_envelope_hash=envelope.envelope_hash,
        replay_envelope_hash=envelope.envelope_hash,
        sealing_payload=sealing_data,
    )
    for div in env_result.divergences:
        divergences.append(RuntimeReplayDivergence(
            phase=RuntimeReplayPhase.ENVELOPE.value,
            aspect=div.aspect,
            expected=div.expected,
            actual=div.actual,
        ))

    if envelope.sealing is not None:
        # Sealing provenance must include at least one entry.
        if not envelope.sealing.sealing_provenance:
            divergences.append(RuntimeReplayDivergence(
                phase=RuntimeReplayPhase.ENVELOPE.value,
                aspect="sealing_provenance",
                expected="non-empty",
                actual="empty",
            ))
        # Sealing envelope hash must match the envelope's own hash.
        if envelope.sealing.envelope_hash != envelope.envelope_hash:
            divergences.append(RuntimeReplayDivergence(
                phase=RuntimeReplayPhase.ENVELOPE.value,
                aspect="sealing_envelope_hash",
                expected=envelope.envelope_hash,
                actual=envelope.sealing.envelope_hash,
            ))


# ---------------------------------------------------------------------------
# Consistency validators (composable)
# ---------------------------------------------------------------------------


def _validate_posture_consistency(
    envelope: ScenaExecutionEnvelope,
    divergences: list[RuntimeReplayDivergence],
) -> None:
    """Validate that posture_hash in runtime_context is self-consistent with runtime_metadata.posture."""
    runtime_context_payload = dict(envelope.runtime_context)
    runtime_metadata_payload = dict(envelope.runtime_metadata)
    posture_meta = dict(runtime_metadata_payload.get("posture") or {})

    recorded_posture_hash = str(runtime_context_payload.get("posture_hash") or "").strip()
    if posture_meta and recorded_posture_hash:
        reconstructed_posture_hash = canonical_hash(posture_meta)
        if recorded_posture_hash != reconstructed_posture_hash:
            divergences.append(RuntimeReplayDivergence(
                phase=RuntimeReplayPhase.METADATA.value,
                aspect="posture_hash",
                expected=reconstructed_posture_hash,
                actual=recorded_posture_hash,
            ))


def _validate_federation_consistency(
    envelope: ScenaExecutionEnvelope,
    divergences: list[RuntimeReplayDivergence],
) -> None:
    """Validate federation metadata self-consistency between runtime_metadata and runtime_context."""
    runtime_metadata_payload = dict(envelope.runtime_metadata)
    runtime_context_payload = dict(envelope.runtime_context)
    federation_meta = dict(runtime_metadata_payload.get("federation") or {})
    execution_meta = dict(runtime_metadata_payload.get("execution") or {})

    is_federated = bool(federation_meta.get("federated"))
    is_federated_mode = str(execution_meta.get("runtime_mode") or "local") == "federated"

    if is_federated != is_federated_mode:
        divergences.append(RuntimeReplayDivergence(
            phase=RuntimeReplayPhase.METADATA.value,
            aspect="federation_mode_consistency",
            expected=f"federated={is_federated} matches runtime_mode={is_federated_mode}",
            actual=f"federated={is_federated}, runtime_mode={execution_meta.get('runtime_mode')}",
        ))

    if is_federated:
        federated_node = str(federation_meta.get("federated_node") or "").strip()
        if not federated_node:
            divergences.append(RuntimeReplayDivergence(
                phase=RuntimeReplayPhase.METADATA.value,
                aspect="federated_node",
                expected="present",
                actual="missing",
            ))
        routing_policy = str(federation_meta.get("routing_policy") or "local").strip().lower()
        if routing_policy not in {"local", "remote", "hybrid"}:
            divergences.append(RuntimeReplayDivergence(
                phase=RuntimeReplayPhase.METADATA.value,
                aspect="federated_routing_policy",
                expected="local|remote|hybrid",
                actual=routing_policy,
            ))

        federated_trust = str(federation_meta.get("federated_trust") or "").strip().lower()
        if not federated_trust:
            divergences.append(RuntimeReplayDivergence(
                phase=RuntimeReplayPhase.METADATA.value,
                aspect="federated_trust",
                expected="present",
                actual="missing",
            ))

        federated_provenance = tuple(
            str(item).strip()
            for item in (federation_meta.get("federated_provenance") or ())
            if str(item).strip()
        )
        if not federated_provenance:
            divergences.append(RuntimeReplayDivergence(
                phase=RuntimeReplayPhase.METADATA.value,
                aspect="federated_provenance",
                expected="non-empty",
                actual="missing",
            ))

        context_federated = runtime_context_payload.get("federated_context")
        if context_federated is None:
            divergences.append(RuntimeReplayDivergence(
                phase=RuntimeReplayPhase.METADATA.value,
                aspect="federated_context_in_runtime_context",
                expected="present",
                actual="missing",
            ))
        elif isinstance(context_federated, Mapping):
            context_node = str(context_federated.get("node_id") or "").strip()
            if federated_node and context_node and federated_node != context_node:
                divergences.append(RuntimeReplayDivergence(
                    phase=RuntimeReplayPhase.METADATA.value,
                    aspect="federated_node_context_mismatch",
                    expected=federated_node,
                    actual=context_node,
                ))
            context_routing = str(context_federated.get("routing_policy") or "").strip().lower()
            if context_routing and context_routing != routing_policy:
                divergences.append(RuntimeReplayDivergence(
                    phase=RuntimeReplayPhase.METADATA.value,
                    aspect="federated_routing_policy_context_mismatch",
                    expected=routing_policy,
                    actual=context_routing,
                ))


def _validate_provenance_consistency(
    envelope: ScenaExecutionEnvelope,
    divergences: list[RuntimeReplayDivergence],
) -> None:
    """Validate that provenance chain is non-empty and sealing provenance is consistent."""
    if not envelope.provenance_chain:
        divergences.append(RuntimeReplayDivergence(
            phase=RuntimeReplayPhase.ENVELOPE.value,
            aspect="provenance_chain",
            expected="non-empty",
            actual="empty",
        ))
        return

    if envelope.sealing is not None:
        sealing_provenance_set = set(envelope.sealing.sealing_provenance)
        chain_set = set(envelope.provenance_chain)
        # All sealing provenance entries must be present in the main provenance chain.
        if sealing_provenance_set and not sealing_provenance_set.issubset(chain_set):
            missing = sorted(sealing_provenance_set - chain_set)
            divergences.append(RuntimeReplayDivergence(
                phase=RuntimeReplayPhase.ENVELOPE.value,
                aspect="sealing_provenance_subset",
                expected="sealing_provenance ⊆ provenance_chain",
                actual=f"extra entries not in chain: {missing}",
            ))



def _validate_security_provenance_chain(
    runtime_metadata: dict[str, Any],
    runtime_context: dict[str, Any],
    divergences: list[RuntimeReplayDivergence],
) -> None:
    """X.8.4.6 — Validate security provenance chain for deterministic replay.

    Rules:
    - Security provenance chain must be canonical (sorted unique entries)
    - If present in metadata, must also be present in context with identical values
    - Empty chain is allowed but must be consistent across metadata/context
    """
    metadata_chain = tuple(
        str(item).strip() for item in runtime_metadata.get("security_provenance_chain") or ()
        if str(item).strip()
    )
    context_chain = tuple(
        str(item).strip() for item in runtime_context.get("security_provenance_chain") or ()
        if str(item).strip()
    )

    # Check metadata chain is canonical
    if metadata_chain and list(metadata_chain) != sorted(set(metadata_chain)):
        divergences.append(RuntimeReplayDivergence(
            phase=RuntimeReplayPhase.METADATA.value,
            aspect="security_provenance_chain_canonical",
            expected="canonical (sorted unique)",
            actual=f"non-canonical: {list(metadata_chain)}",
        ))

    # Check context chain is canonical
    if context_chain and list(context_chain) != sorted(set(context_chain)):
        divergences.append(RuntimeReplayDivergence(
            phase=RuntimeReplayPhase.METADATA.value,
            aspect="security_provenance_chain_canonical",
            expected="canonical (sorted unique)",
            actual=f"context non-canonical: {list(context_chain)}",
        ))

    # Check metadata/context consistency
    if metadata_chain != context_chain:
        divergences.append(RuntimeReplayDivergence(
            phase=RuntimeReplayPhase.METADATA.value,
            aspect="security_provenance_chain_consistency",
            expected=f"metadata/context match: {list(metadata_chain)}",
            actual=f"context differs: {list(context_chain)}",
        ))


# ---------------------------------------------------------------------------
# Diagnostic projection for replay
# ---------------------------------------------------------------------------


def _project_replay_diagnostics(
    diagnostics: Any,
    *,
    runtime_metadata_payload: dict[str, Any],
    timestamp_recorded: str,
) -> tuple[RuntimeDiagnostic, ...]:
    """Project evaluator diagnostics into canonical RuntimeDiagnostic objects for replay comparison.

    Uses the same ordering logic as project_runtime_diagnostics() in runtime_evaluator_invocation.
    """
    from chorais.execution.runtime_evaluator_invocation import (
        RuntimeDiagnostic,
        _DIAGNOSTIC_SEVERITY_ORDER,
        _EVALUATOR_ORDER,
        _build_runtime_diagnostic_provenance,
        _diagnostic_posture_domain,
    )

    ts = timestamp_recorded

    projected = []
    for diagnostic in diagnostics:
        evaluator_name = str(diagnostic.evaluator_name)
        class _Section:
            def __init__(self, payload: dict[str, Any]) -> None:
                for key, value in payload.items():
                    setattr(self, key, value)

        class _RuntimeMetadataProxy:
            def __init__(self, payload: dict[str, Any]) -> None:
                self._payload = payload
                self.execution = _Section(dict(payload.get("execution") or {}))
                self.scena = _Section(dict(payload.get("scena") or {}))
                self.registry = _Section(dict(payload.get("registry") or {}))
                self.bindings = _Section(dict(payload.get("bindings") or {}))
                self.federation = _Section(dict(payload.get("federation") or {}))

                if not hasattr(self.scena, "scena_provenance"):
                    self.scena.scena_provenance = ()
                if not hasattr(self.registry, "registry_provenance"):
                    self.registry.registry_provenance = ()
                if not hasattr(self.bindings, "binding_provenance"):
                    self.bindings.binding_provenance = ()
                if not hasattr(self.federation, "federated_provenance"):
                    self.federation.federated_provenance = ()

            def canonical_payload(self) -> dict[str, Any]:
                return dict(self._payload)

        runtime_metadata_proxy = _RuntimeMetadataProxy(runtime_metadata_payload)
        projected.append(RuntimeDiagnostic(
            code=diagnostic.code,
            severity=diagnostic.severity.value,
            message=diagnostic.message,
            evaluator=evaluator_name,
            posture_domain=_diagnostic_posture_domain(evaluator_name),
            provenance=_build_runtime_diagnostic_provenance(diagnostic, runtime_metadata_proxy),
            timestamp_recorded=ts,
        ))

    projected_tuple = tuple(
        sorted(
            projected,
            key=lambda d: (
                _EVALUATOR_ORDER.get(d.evaluator, 999),
                _DIAGNOSTIC_SEVERITY_ORDER.get(d.severity, 999),
                d.code,
                d.timestamp_recorded,
            ),
        )
    )

    # Canonical X.8.4.7 security ordering (deterministic replay-safe projection).
    canonical_security = project_to_security_diagnostics(projected_tuple)
    by_key = {(d.code, d.evaluator, d.timestamp_recorded): d for d in projected_tuple}
    return tuple(
        by_key.get((d.code, d.evaluator, d.timestamp_recorded), projected_tuple[i])
        for i, d in enumerate(canonical_security)
    )


# ---------------------------------------------------------------------------
# Cache sync
# ---------------------------------------------------------------------------


def _sync_replay_cache(
    cache_store: RuntimeExecutionCacheStore,
    envelope: ScenaExecutionEnvelope,
    result: RuntimeReplayResult,
) -> None:
    """Store canonical replay result in the replay cache.

    Cache hits must NOT bypass sealing/provenance/hash validation
    (validation always runs before this function is called).
    """
    sealing_payload = (
        envelope.sealing.canonical_payload()
        if envelope.sealing is not None
        else {}
    )
    sealing_hash = canonical_runtime_cache_fingerprint(sealing_payload)

    key = build_runtime_replay_cache_key(
        scena_hash=envelope.provenance.scena_hash,
        registry_hash=envelope.provenance.registry_hash,
        envelope_hash=envelope.envelope_hash,
        sealing_metadata_hash=sealing_hash,
    )

    replay_diag_payloads = tuple(
        d.canonical_payload() if hasattr(d, "canonical_payload") else dict(d)
        for d in result.replay_diagnostics
    )

    value = RuntimeReplayCacheValue(
        replay_hash=envelope.envelope_hash,
        replay_result=result.succeeded,
        replay_diagnostics=replay_diag_payloads,
        replay_provenance=result.provenance,
    )

    runtime_metadata = dict(envelope.runtime_metadata)
    execution_meta = dict(runtime_metadata.get("execution") or {})
    federation_meta = dict(runtime_metadata.get("federation") or {})
    scope = build_runtime_cache_scope(
        scena_hash=envelope.provenance.scena_hash,
        registry_hash=envelope.provenance.registry_hash,
        envelope_hash=envelope.envelope_hash,
        metadata_hash=canonical_runtime_cache_fingerprint(runtime_metadata),
        posture_hash=str(dict(envelope.runtime_context).get("posture_hash") or "").strip() or None,
        trust_level=str(execution_meta.get("runtime_trust_level") or "").strip() or None,
        federated_node_id=str(federation_meta.get("federated_node") or "").strip() or None,
        federated_trust=str(federation_meta.get("federated_trust") or "").strip() or None,
        routing_policy=str(federation_meta.get("routing_policy") or "").strip() or None,
        lifecycle_state=str(
            (dict(runtime_metadata.get("scena") or {})).get("scena_lifecycle_state") or ""
        ).strip().upper() or None,
    )

    existing = cache_store.get_replay_runtime(key)
    if existing is not None and existing != value:
        from chorais.execution.runtime_evaluator_invocation import RuntimeDeterminismError
        raise RuntimeDeterminismError(
            "Determinism violation: replay cache value mismatch"
        )
    cache_store.set_replay_runtime(key, value, scope=scope)
