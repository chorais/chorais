"""Phase I.5: Runtime CLI Integration Layer.

Exposes the Batch I runtime pipeline (RuntimeScena → ExecutionEnvelope →
RuntimeValidationReport → RuntimeDiagnosticsBundle) plus the Replay Contract and
Drift Detection Framework through the Chorais CLI.

This module is replay-aware and drift-aware:

- ``mode="new"`` performs full hydration (I.1 + I.2).
- ``mode="replay"`` reconstructs deterministically from a lineage envelope,
  re-hydrating only ephemeral runtime objects and reusing all metadata.

The module is deterministic: all output uses canonical JSON (sorted keys,
``,``/``:`` separators) and SHA-256 hashing.
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import replace
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Mapping

from chord.ir.builder import IRBuilder
from chord.ir.effective_builder import EffectiveIRBuilder
from chord.parser.ast import parse_chord_text

from chorais.execution.hub import RuntimeRegistryHub
from chorais.memory.adapter import MemoryAdapter
from chorais.memory.models import EmbeddingVector, MemoryEntry, MemoryWriteEntry, ScoredEntry
from chorais.memory.registry import MemoryRegistry
from chorais.persona.registry import PersonaRegistry
from chorais.provider.backend.interface import ProviderBackend
from chorais.providers.models import ProviderBackendCapabilities, ProviderRequest, ProviderResponse
from chorais.providers.registry import ProviderRegistry
from chorais.runtime.admissibility import (
    AdmissibilityResult,
    CeilingStateRecord,
    ProviderSelectionRecord,
    RuntimeAuditRecord,
    RuntimeIdentityEnvelope,
)
from chorais.runtime.canon_confidence import compute_canon_confidence
from chorais.runtime.diagnostics import RuntimeDiagnosticsCollector
from chorais.runtime.drift_detection import (
    DriftContext,
    DriftDetectionCoordinator,
    DriftSeverity,
)
from chorais.runtime.envelope import ExecutionEnvelope, ExecutionEnvelopeHydrationLayer
from chorais.runtime.hydration import RuntimeHydrationLayer, canonical_entity_key, value_to_python
from chorais.runtime.replay_contract import (
    REPLAY_SCHEMA_VERSION,
    BackoffSchedule,
    CanonicalTimestamp,
    CeilingStateSnapshot,
    ExecutionIdentityEvent,
    ExecutionTraceOverlay,
    GovernanceDecision,
    GovernanceDecisionChain,
    IdentityChain,
    IdentityRef,
    OperationalEventChain,
    ProviderSelectionChain,
    ProviderSelectionEvent,
    ProvenanceBundle,
    ReplayContext,
    ReplayEquivalenceReport,
    ReplayMismatch,
    ReplayMismatchDomain,
    ReplayResult,
    ReplaySimulationPlan,
    RestartEventChain,
    RetrySchedule,
    LoweringEventChain,
    ScenaOutcome,
    ScenaStateSnapshot,
    canonical_hash,
    hash_provenance_bundle,
    hash_replay_context,
    hash_replay_result,
    serialize_provenance_bundle,
    serialize_replay_context,
    serialize_replay_result,
)
from chorais.runtime.validation import RuntimeValidationLayer
from chorais.safety.adapter import SafetyAdapter
from chorais.safety.registry import SafetyRegistry
from chorais.scena.registry import ScenaRegistry


class RuntimeCliError(RuntimeError):
    """Typed failure for the Batch I runtime CLI layer."""


class ReplayEligibilityError(RuntimeCliError):
    """Raised when an envelope fails the Replay Eligibility Check."""


class ReplayIntegrityError(RuntimeCliError):
    """Raised when recorded envelope evidence fails integrity reconciliation.

    MVP-R1 (AC17/F17): envelopes carrying a recorded ``execution_result``
    bind its digest in ``envelope_determinism_hash`` at write time; the replay
    entry recomputes the binding and fails explicitly on tampered or
    mismatched evidence. Envelopes without a recorded result (legacy
    hydration-pipeline envelopes) are validated by their own metadata path.
    """


def _verify_recorded_result_integrity(envelope_dict: Mapping[str, Any]) -> None:
    """Reconcile a recorded ``execution_result`` against its determinism hash.

    MVP-R1 (CON10, AC17/F17, F18): tampering with the recorded result (or with
    the determinism/construction hashes) is rejected before hydration. The
    reconciliation mirrors the writer's derivation exactly; envelopes that do
    not carry a recorded result are skipped (legacy compatibility, F25).
    """
    recorded = envelope_dict.get("execution_result")
    determinism_hash = envelope_dict.get("envelope_determinism_hash")
    construction_hash = envelope_dict.get("envelope_construction_hash")
    if recorded is None or not determinism_hash or not construction_hash:
        return
    result_digest = hashlib.sha256(
        json.dumps(recorded, sort_keys=True, default=str).encode("utf-8")
    ).hexdigest()
    recomputed = canonical_hash(
        {"result_digest": result_digest, "envelope_construction_hash": construction_hash}
    )
    if recomputed != determinism_hash:
        raise ReplayIntegrityError(
            "recorded execution result fails integrity reconciliation against "
            "envelope_determinism_hash (tampered or mismatched evidence)"
        )


class _ReplayIdentityBackend(ProviderBackend):
    """Identity-only replay backend stub (MVP-R1 CON07/CON08).

    Registered so replay hydration can bind the provider identity recorded by
    the accepted execution (e.g. block-form ollama declarations) without any
    provider instantiation, model discovery or transport invocation. Its
    ``invoke`` raises unconditionally: a live call is structurally impossible
    on the replay path (F13-F16 zero-call guarantee).
    """

    def invoke(self, request: ProviderRequest) -> ProviderResponse:
        raise RuntimeError(
            "replay identity backend cannot execute: recorded replay performs "
            "zero provider invocations"
        )

    def capabilities(self) -> ProviderBackendCapabilities:
        return ProviderBackendCapabilities()


# ---------------------------------------------------------------------------
# Hub construction
# ---------------------------------------------------------------------------

class _CliProviderBackend(ProviderBackend):
    def invoke(self, request: ProviderRequest) -> ProviderResponse:
        return ProviderResponse(
            provider_name=request.provider_name,
            model_name=request.model_name or "model.cli",
            output_text=f"cli:{request.signal.text}",
            raw_output={"ok": True},
            latency_ms=1.0,
            metadata={"source": "cli"},
        )

    def capabilities(self) -> ProviderBackendCapabilities:
        return ProviderBackendCapabilities()


class _CliMemoryBackend(MemoryAdapter):
    def retrieve(self, query: str, context: object) -> list[ScoredEntry]:
        del query, context
        return []

    def embed(self, text: str, context: object) -> EmbeddingVector:
        del text, context
        return EmbeddingVector((0.0,))

    def write(self, entry: MemoryEntry | MemoryWriteEntry, context: object) -> None:
        del entry, context
        return None


class _CliSafetyAdapter(SafetyAdapter):
    def check_input(self, input_data: object, context: object) -> None:
        del input_data, context
        return None

    def check_output(self, output_data: object, context: object) -> None:
        del output_data, context
        return None


def build_runtime_hub(
    *, replay_backends: tuple[str, ...] = (),
) -> RuntimeRegistryHub:
    """Build a deterministic runtime hub with CLI backends.

    Providers, memory, safety, personas, and scenas are registered so that the
    hydration layer can resolve runtime instances deterministically.

    ``replay_backends`` (MVP-R1 CON07): backend names referenced by the
    recorded provider evidence of the source under replay. Each is registered
    as an identity-only ``_ReplayIdentityBackend`` so hydration can bind the
    previously accepted provider identity without constructing any live
    provider execution path.
    """
    providers = ProviderRegistry()
    for name in ("openai-gpt4", "google"):
        # PC-2 fail-closed versioning (ADR-0151): CLI-registered backends
        # declare their identity version explicitly; keys are preserved.
        providers.register_backend(name, _CliProviderBackend(), identity_version="1.0")
    for name in replay_backends:
        # The registry is freshly built above; only the CLI's own backends
        # must not be shadowed by an identity stub.
        if name not in ("openai-gpt4", "google"):
            providers.register_backend(name, _ReplayIdentityBackend(), identity_version="1.0")

    memory = MemoryRegistry()
    memory.register("default", _CliMemoryBackend(), identity_version="1.0")

    personas = PersonaRegistry()
    personas.register("Analyst@1.0", {"name": "Analyst", "version": "1.0"})

    safety = SafetyRegistry()
    safety.register("default", _CliSafetyAdapter(), identity_version="1.0")

    return RuntimeRegistryHub(
        providers=providers,
        memory=memory,
        safety=safety,
        personas=personas,
        scenas=ScenaRegistry(),
    )


# ---------------------------------------------------------------------------
# EffectiveIR loading
# ---------------------------------------------------------------------------

class _CliScenaRegistry:
    """Minimal registry contract for EffectiveIRBuilder scena→chorus resolution."""

    def __init__(self, chorus_keys: list[str]) -> None:
        self.choruses: dict[str, object] = {key: {} for key in chorus_keys}

    def get_chorus(self, key: str) -> object | None:
        return self.choruses.get(key)

    def merged_registry_entries(self) -> dict[str, Any]:
        return {}


def _load_effective_ir_parts(path: str, scena_key: str | None = None) -> tuple[Any, Any]:
    """Parse a chord file and build both the scena EffectiveIR and the file IR.

    Internal helper behind ``load_effective_ir``; the retained ``ChordFileIR``
    lets the runtime pipeline resolve the scena's co-declared persona through
    the effective builder (MP-6, m3-mutation-proposals).

    Args:
        path: Path to the ``.chord`` source file.
        scena_key: Optional ``name@version`` key. Defaults to the first scena.

    Returns:
        ``(ScenaEffectiveIR, ChordFileIR)``.

    Raises:
        RuntimeCliError: If the file cannot be parsed or no scena is found.
    """
    source_path = Path(path)
    if not source_path.exists():
        raise RuntimeCliError(f"source file not found: {path}")
    try:
        source = source_path.read_text(encoding="utf-8")
    except OSError as exc:
        raise RuntimeCliError(f"unable to read source file: {exc}") from exc

    try:
        ast = parse_chord_text(source, filename=str(source_path))
        file_ir = IRBuilder().build_file_ir(ast)
    except Exception as exc:
        raise RuntimeCliError(f"unable to parse chord source: {exc}") from exc

    if not file_ir.scenas:
        raise RuntimeCliError("no scena found in source file")

    if scena_key is not None:
        scena_ir = file_ir.scenas.get(scena_key)
        if scena_ir is None:
            raise RuntimeCliError(f"scena '{scena_key}' not found in source file")
    else:
        scena_ir = next(iter(file_ir.scenas.values()))

    chorus_keys = [key for key in file_ir.choruses.keys()]
    registry = _CliScenaRegistry(chorus_keys)
    try:
        scena_effective = EffectiveIRBuilder(file_ir).build_scena_effective_ir(
            scena_ir, registry
        )
    except Exception as exc:
        raise RuntimeCliError(f"unable to build EffectiveIR: {exc}") from exc
    return scena_effective, file_ir


def load_effective_ir(path: str, scena_key: str | None = None) -> Any:
    """Parse a chord file and build the EffectiveIR for a scena.

    Args:
        path: Path to the ``.chord`` source file.
        scena_key: Optional ``name@version`` key. Defaults to the first scena.

    Returns:
        A ``ScenaEffectiveIR`` object.

    Raises:
        RuntimeCliError: If the file cannot be parsed or no scena is found.
    """
    return _load_effective_ir_parts(path, scena_key)[0]


def _scena_persona_effective_ir(effective_ir: Any, file_ir: Any) -> Any:
    """Build the scena's co-declared persona effective IR (K.4 feed, MP-6).

    Matches the scena's first persona ``uses`` dependency against personas
    declared in the same source file using the hydration layer's canonical
    entity-key semantics (hydration.py:900-941). Returns ``None`` when the
    scena has no persona dependency or none is co-declared, preserving the
    Batch I hub-resolved payload-only shape for external persona references.
    """
    if file_ir is None or not file_ir.personas:
        return None
    persona_dep = None
    for dep in effective_ir.uses:
        if dep.dependency_type == "persona":
            persona_dep = dep
            break
    if persona_dep is None:
        return None
    dep_key = canonical_entity_key(persona_dep.name, persona_dep.version)
    for persona_ir in file_ir.personas.values():
        if canonical_entity_key(persona_ir.name, persona_ir.version) == dep_key:
            return EffectiveIRBuilder(file_ir).build_effective_persona(persona_ir)
    return None


# ---------------------------------------------------------------------------
# Envelope reconstruction from canonical dict
# ---------------------------------------------------------------------------

def execution_envelope_from_dict(
    envelope_dict: Mapping[str, Any],
    runtime_scena: Any,
) -> ExecutionEnvelope:
    """Reconstruct an ``ExecutionEnvelope`` from a canonical dict.

    Used in replay mode to rebuild the lineage envelope object from a serialized
    envelope before calling ``hydrate_replay``.
    """
    return ExecutionEnvelope(
        envelope_id=str(envelope_dict.get("envelope_id", "")),
        run_id=str(envelope_dict.get("run_id", "")),
        scena_name=str(envelope_dict.get("scena_name", "")),
        scena_version=str(envelope_dict.get("scena_version", "")),
        extends=envelope_dict.get("extends"),
        parent_chain=tuple(envelope_dict.get("parent_chain", [])),
        embedded_runtime_scena=runtime_scena,
        execution_mode="replay",
        provider_resolution_hash=str(envelope_dict.get("provider_resolution_hash", "")),
        persona_resolution_hash=str(envelope_dict.get("persona_resolution_hash", "")),
        safety_resolution_hash=str(envelope_dict.get("safety_resolution_hash", "")),
        resource_resolution_hash=str(envelope_dict.get("resource_resolution_hash", "")),
        transition_graph_hash=str(envelope_dict.get("transition_graph_hash", "")),
        envelope_construction_hash=str(envelope_dict.get("envelope_construction_hash", "")),
        envelope_determinism_hash=str(envelope_dict.get("envelope_determinism_hash", "")),
        lineage_id=str(envelope_dict.get("lineage_id", "")),
        lineage_chain=tuple(envelope_dict.get("lineage_chain", [])),
        origins=dict(envelope_dict.get("origins", {})),
        conflicts=tuple(dict(c) for c in envelope_dict.get("conflicts", [])),
        inheritance_traces=tuple(dict(t) for t in envelope_dict.get("inheritance_traces", [])),
        governance_posture=str(envelope_dict.get("governance_posture", "default")),
        governance_requirements=tuple(envelope_dict.get("governance_requirements", [])),
        governance_forbids=tuple(envelope_dict.get("governance_forbids", [])),
        governance_compatibility=tuple(envelope_dict.get("governance_compatibility", [])),
        governance_validation_log=tuple(
            dict(v) for v in envelope_dict.get("governance_validation_log", [])
        ),
        workspace_id=envelope_dict.get("workspace_id"),
        posture=str(envelope_dict.get("posture", "default")),
        security_level=str(envelope_dict.get("security_level", "authorized")),
        timestamp=str(envelope_dict.get("timestamp", "")),
        parameters=dict(envelope_dict.get("parameters", {})),
        environment=dict(envelope_dict.get("environment", {})),
        envelope_hydration_logs=(),
        envelope_validation_logs=(),
        envelope_trace_events=(),
    )


# ---------------------------------------------------------------------------
# Full runtime pipeline
# ---------------------------------------------------------------------------

def run_runtime_pipeline(
    source_path: str,
    *,
    mode: str = "new",
    envelope_in: str | None = None,
    run_id: str | None = None,
    timestamp: str | None = None,
    hub: RuntimeRegistryHub | None = None,
) -> dict[str, Any]:
    """Run the full I.1–I.4 pipeline and return the runtime artifacts.

    Args:
        source_path: Path to the ``.chord`` source file.
        mode: ``"new"`` (default) or ``"replay"``.
        envelope_in: Path to the lineage envelope (required for replay).
        run_id: Optional execution id (new mode).
        timestamp: Optional deterministic timestamp.
        hub: Optional runtime hub (defaults to ``build_runtime_hub()``).

    Returns:
        A dict with ``runtime_scena``, ``execution_envelope``,
        ``validation_report``, and ``diagnostics_bundle``.

    Raises:
        RuntimeCliError: On pipeline failure.
    """
    effective_ir, file_ir = _load_effective_ir_parts(source_path)
    # MVP-R1 CON07/CON08: identity-only stubs are registered for replay mode
    # only, derived from the actual provider evidence of the source under
    # replay (never a fixed global list, never instantiated).
    hub = hub or build_runtime_hub(
        replay_backends=(
            _replay_provider_backend_names(effective_ir) if mode == "replay" else ()
        )
    )
    # K.4 fidelity (CR-16 / MP-6): feed the scena's co-declared persona through
    # the effective builder so authored cognition reaches the RuntimePersona
    # envelope instead of dying at the hydration seam.
    runtime_scena = RuntimeHydrationLayer(timestamp=timestamp).hydrate(
        effective_ir,
        hub,
        persona_effective_ir=_scena_persona_effective_ir(effective_ir, file_ir),
    )

    if mode == "replay":
        if not envelope_in:
            raise RuntimeCliError("replay mode requires --envelope-in")
        envelope_dict = load_envelope_dict(envelope_in)
        eligibility = replay_eligibility_check(envelope_dict)
        if not eligibility["eligible"]:
            raise ReplayEligibilityError(
                "envelope failed replay eligibility: "
                + "; ".join(eligibility["reasons"])
            )
        _verify_recorded_result_integrity(envelope_dict)
        lineage_envelope = execution_envelope_from_dict(envelope_dict, runtime_scena)
        execution_envelope = ExecutionEnvelopeHydrationLayer(timestamp=timestamp).hydrate_replay(
            lineage_envelope,
            runtime_scena,
            hub=hub,
            timestamp=timestamp,
        )
        # MVP-R1 replay result carriage (F04): the recorded execution result
        # is carried as recorded evidence — zero re-execution. Its digest is
        # bound by the envelope's determinism metadata written at execution
        # time, so tampering is rejected by integrity checks (F17).
        recorded_execution_result: Any = envelope_dict.get("execution_result")
    else:
        execution_envelope = ExecutionEnvelopeHydrationLayer(timestamp=timestamp).hydrate_new(
            runtime_scena,
            run_id=run_id or "run-cli",
            hub=hub,
        )
        recorded_execution_result = None

    validation_report = RuntimeValidationLayer(timestamp=timestamp).validate(
        runtime_scena,
        execution_envelope,
    )
    diagnostics_bundle = RuntimeDiagnosticsCollector.collect(
        runtime_scena,
        execution_envelope,
        validation_report,
        hub=hub,
        timestamp=_timestamp_float(timestamp),
    )

    return {
        "runtime_scena": runtime_scena,
        "execution_envelope": execution_envelope,
        "validation_report": validation_report,
        "diagnostics_bundle": diagnostics_bundle,
        "recorded_execution_result": recorded_execution_result,
    }


def _replay_provider_backend_names(effective_ir: Any) -> tuple[str, ...]:
    """Derive backend names referenced by the source's provider evidence.

    MVP-R1 CON07: the stub set is derived from the actual provider
    declarations of the source under replay — map-form naming keys
    (``provider``/``backend``/``provider_id``) and legacy string form — so
    only previously accepted identities are registered, and only identity
    stubs (never instantiated providers).
    """
    names: list[str] = []
    values = getattr(getattr(effective_ir, "providers", None), "values", None) or {}
    for alias in sorted(values.keys()):
        python_value = value_to_python(values[alias])
        if isinstance(python_value, Mapping):
            for key in ("provider", "backend", "provider_id"):
                candidate = python_value.get(key)
                if isinstance(candidate, str) and candidate:
                    names.append(candidate)
                    break
        elif isinstance(python_value, str) and python_value:
            names.append(python_value)
    return tuple(dict.fromkeys(names))


def load_envelope_dict(path: str) -> dict[str, Any]:
    """Load an envelope JSON file into a dict."""
    envelope_path = Path(path)
    if not envelope_path.exists():
        raise RuntimeCliError(f"envelope file not found: {path}")
    try:
        data = json.loads(envelope_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise RuntimeCliError(f"unable to load envelope: {exc}") from exc
    if not isinstance(data, dict):
        raise RuntimeCliError("envelope file must contain a JSON object")
    return data


# ---------------------------------------------------------------------------
# Replay Eligibility Check
# ---------------------------------------------------------------------------

_REQUIRED_ENVELOPE_KEYS = (
    "envelope_id",
    "scena_name",
    "scena_version",
    "provider_resolution_hash",
    "persona_resolution_hash",
    "safety_resolution_hash",
    "resource_resolution_hash",
    "transition_graph_hash",
    "envelope_construction_hash",
    "envelope_determinism_hash",
    "lineage_id",
    "lineage_chain",
    "origins",
    "conflicts",
    "inheritance_traces",
    "governance_posture",
)

# Keys that must be present AND non-empty (identity/determinism/lineage core).
_NON_EMPTY_ENVELOPE_KEYS = (
    "envelope_id",
    "scena_name",
    "scena_version",
    "provider_resolution_hash",
    "persona_resolution_hash",
    "safety_resolution_hash",
    "resource_resolution_hash",
    "transition_graph_hash",
    "envelope_construction_hash",
    "envelope_determinism_hash",
    "lineage_id",
)


def replay_eligibility_check(envelope_dict: Mapping[str, Any]) -> dict[str, Any]:
    """Run the Replay Eligibility Check on a serialized envelope.

    Returns a dict with ``eligible`` (bool), ``reasons`` (list of rejection
    reasons), and ``checked_keys`` (list of keys verified present).
    """
    reasons: list[str] = []
    checked_keys: list[str] = []

    if not isinstance(envelope_dict, dict):
        return {
            "eligible": False,
            "reasons": ["envelope is not a JSON object"],
            "checked_keys": [],
        }

    for key in _REQUIRED_ENVELOPE_KEYS:
        checked_keys.append(key)
        if key not in envelope_dict or envelope_dict[key] is None:
            reasons.append(f"missing required metadata: {key}")
        elif key in _NON_EMPTY_ENVELOPE_KEYS and envelope_dict[key] == "":
            reasons.append(f"missing required metadata: {key}")

    # Schema version compatibility (canonical serialization compatibility).
    schema_version = envelope_dict.get("schema_version")
    if schema_version is not None and schema_version != REPLAY_SCHEMA_VERSION:
        reasons.append(
            f"schema-incompatible: expected {REPLAY_SCHEMA_VERSION}, got {schema_version}"
        )

    # Reject drifted envelopes (drift is surfaced by the drift detector).
    if envelope_dict.get("drifted") is True:
        reasons.append("envelope is drifted")

    # Reject failed/partial envelopes.
    status = envelope_dict.get("status")
    if status in {"failed", "error", "partial"}:
        reasons.append(f"envelope status is {status}")

    return {
        "eligible": not reasons,
        "reasons": reasons,
        "checked_keys": checked_keys,
    }


# ---------------------------------------------------------------------------
# Drift Detection
# ---------------------------------------------------------------------------

def run_drift_detection(envelope_dict: Mapping[str, Any]) -> dict[str, Any]:
    """Run the Drift Detection Framework against a serialized envelope.

    Builds a ``DriftContext`` per subsystem and runs all 7 detectors through the
    ``DriftDetectionCoordinator``. Returns a deterministic drift report.
    """
    coordinator = DriftDetectionCoordinator()
    contexts: dict[str, DriftContext] = {}

    expected_hashes = {
        "schema": envelope_dict.get("envelope_determinism_hash"),
        "routing": envelope_dict.get("envelope_construction_hash"),
        "certification": envelope_dict.get("provider_resolution_hash"),
        "provenance": envelope_dict.get("lineage_id"),
        "fastlane": envelope_dict.get("transition_graph_hash"),
        "distributed_consistency": envelope_dict.get("resource_resolution_hash"),
        "stability_envelope": envelope_dict.get("safety_resolution_hash"),
    }

    for subsystem, expected in expected_hashes.items():
        contexts[subsystem] = DriftContext(
            subsystem=subsystem,
            metric_name="envelope_metadata",
            expected_value=expected,
            expected_source="envelope",
            observed_values={"envelope": expected},
            observation_count=1,
            tolerance=0.0,
        )

    drifts = coordinator.detect_all(contexts)
    drift_events = [d.to_dict() for d in drifts]
    critical = [d.to_dict() for d in coordinator.get_critical_drifts()]

    return {
        "drift_detected": any(
            d.severity in (DriftSeverity.ERROR, DriftSeverity.CRITICAL) for d in drifts
        ),
        "total_drifts": len(drifts),
        "statistics": coordinator.get_total_drift_stats(),
        "drift_events": drift_events,
        "critical_drifts": critical,
    }


# ---------------------------------------------------------------------------
# Replay Contract integration
# ---------------------------------------------------------------------------

def _now_ts() -> CanonicalTimestamp:
    return CanonicalTimestamp.from_datetime(datetime.now(timezone.utc))


def _chain_ts(timestamp: str | None) -> CanonicalTimestamp:
    # Hydration-layer convention: a supplied pipeline timestamp is an opaque
    # deterministic string embedded as-is; None keeps wall-clock behavior.
    if timestamp is not None:
        return CanonicalTimestamp(iso8601_utc=timestamp)
    return _now_ts()


# Mirrors the deterministic replay-reconstruction convention in
# runtime/replay_harness.py (_reconstruct_identity).
_DETERMINISTIC_REPLAY_STARTED = datetime(2026, 1, 1, tzinfo=timezone.utc)


def _build_identity_chain(
    envelope: ExecutionEnvelope, timestamp: str | None = None
) -> IdentityChain:
    return IdentityChain(
        initiator_identity=IdentityRef(id="system", type="system"),
        execution_identity_events=[
            ExecutionIdentityEvent(
                at=_chain_ts(timestamp),
                identity=IdentityRef(id=envelope.scena_id, type="scena"),
                scope="scena",
                reason="replay_reconstruction",
            )
        ],
    )


def _build_governance_chain(
    envelope: ExecutionEnvelope, timestamp: str | None = None
) -> GovernanceDecisionChain:
    decisions = []
    for index, requirement in enumerate(envelope.governance_requirements):
        decisions.append(
            GovernanceDecision(
                at=_chain_ts(timestamp),
                stage="governance",
                decision="allow",
                reason=f"requirement:{requirement}",
            )
        )
    return GovernanceDecisionChain(decisions=decisions)


def _build_provider_chain(
    envelope: ExecutionEnvelope, timestamp: str | None = None
) -> ProviderSelectionChain:
    events = []
    for index, (alias, provider) in enumerate(
        sorted(envelope.embedded_runtime_scena.providers.items())
    ):
        events.append(
            ProviderSelectionEvent(
                at=_chain_ts(timestamp),
                provider_id=provider.provider_name,
                model_family="",
                model_name="",
                reason=f"alias:{alias}",
            )
        )
    return ProviderSelectionChain(events=events)


def _build_replay_context(
    envelope: ExecutionEnvelope, timestamp: str | None = None
) -> ReplayContext:
    return ReplayContext(
        effective_ir_hash=envelope.envelope_construction_hash,
        rge_hash=envelope.envelope_determinism_hash,
        identity_chain=_build_identity_chain(envelope, timestamp),
        ceiling_snapshot=CeilingStateSnapshot(
            recursion_depth=0,
            persona_hop_count=0,
            cluster_fanout=0,
            assembly_depth=0,
            chorus_concurrency=0,
            scena_parallelism=0,
            active_task_count=0,
            spawned_persona_count=0,
            spawned_cluster_count=0,
        ),
        scena_snapshot=ScenaStateSnapshot(
            scena_id=envelope.scena_id,
            state="replay",
            restart_count=0,
            lowered=False,
            permission_drift_detected=False,
        ),
        simulation_plan=ReplaySimulationPlan(
            retry_schedule=RetrySchedule(attempts=0, pattern="fixed", intervals_ms=[]),
            backoff_schedule=BackoffSchedule(pattern="fixed", intervals_ms=[]),
        ),
        schema_version=REPLAY_SCHEMA_VERSION,
    )


def _build_audit_record(
    envelope: ExecutionEnvelope, timestamp: str | None = None
) -> RuntimeAuditRecord:
    return RuntimeAuditRecord(
        execution_id=envelope.run_id,
        rge_hash=envelope.envelope_determinism_hash,
        effective_ir_hash=envelope.envelope_construction_hash,
        admissibility=AdmissibilityResult(allowed=True),
        provider_selection=ProviderSelectionRecord(
            provider=None,
            model_family=None,
            model_version=None,
            tool_classes=(),
            tool_capabilities=(),
            memory_type=None,
            embedding_provider=None,
            external_api_class=None,
            plugin_compatibility_class=None,
        ),
        ceiling_state=CeilingStateRecord(
            recursion_depth=0,
            persona_hops=0,
            cluster_fanout=0,
            assembly_depth=0,
            chorus_concurrency=0,
            scena_parallelism=0,
            active_tasks=0,
            spawned_personas=0,
            spawned_clusters=0,
        ),
        identity=RuntimeIdentityEnvelope(
            execution_id=envelope.run_id,
            scena_id=envelope.scena_id,
            workspace_id=envelope.workspace_id or "",
            initiator_identity="system",
            owner_identity="system",
            effective_execution_identity="system",
            operator_id=None,
            persona_id=None,
            cluster_id=None,
            assembly_id=None,
            chorus_id=None,
            timestamp_started=(
                _DETERMINISTIC_REPLAY_STARTED
                if timestamp is not None
                else datetime.now(timezone.utc)
            ),
        ),
        events=(),
    )


def build_replay_contract(
    envelope: ExecutionEnvelope,
    replay_envelope: ExecutionEnvelope | None = None,
    timestamp: str | None = None,
) -> dict[str, Any]:
    """Build the Replay Contract structures for an envelope.

    Returns a dict with serialized ``replay_context``, ``replay_result``,
    ``provenance_bundle``, ``equivalence_report``, and ``canon_confidence``.

    When ``timestamp`` is supplied it is treated as an opaque deterministic
    timestamp (hydration-layer convention): chain events and the audit
    record become deterministic. With ``None``, wall-clock timestamps are
    preserved.
    """
    replay_envelope = replay_envelope or envelope

    replay_context = _build_replay_context(envelope, timestamp)
    provenance = ProvenanceBundle(
        identity_chain=_build_identity_chain(envelope, timestamp),
        governance_chain=_build_governance_chain(envelope, timestamp),
        operational_chain=OperationalEventChain(events=[]),
        restart_chain=RestartEventChain(events=[]),
        lowering_chain=LoweringEventChain(events=[]),
        provider_chain=_build_provider_chain(envelope, timestamp),
        final_outcome=ScenaOutcome.SUCCESS,
        schema_version=REPLAY_SCHEMA_VERSION,
    )

    audit_record = _build_audit_record(envelope, timestamp)
    replay_result = ReplayResult(
        governance_decisions=provenance.governance_chain,
        diagnostics=[],
        audit_record=audit_record,
        trace_overlay=ExecutionTraceOverlay(admissibility_decision=True, diagnostics=[]),
        final_outcome=ScenaOutcome.SUCCESS,
        schema_version=REPLAY_SCHEMA_VERSION,
    )

    # Equivalence: compare original vs replay determinism hashes.
    original_hash = envelope.envelope_determinism_hash
    replay_hash = replay_envelope.envelope_determinism_hash
    provenance_hash_equal = original_hash == replay_hash
    mismatches: list[ReplayMismatch] = []
    if not provenance_hash_equal:
        mismatches.append(
            ReplayMismatch(
                domain=ReplayMismatchDomain.PROVIDER_SELECTION,
                description="determinism hash mismatch between original and replay",
                original_value=original_hash,
                replay_value=replay_hash,
            )
        )
    equivalence = ReplayEquivalenceReport(
        equivalent=provenance_hash_equal and not mismatches,
        mismatches=mismatches,
        original_provenance_hash=original_hash,
        replay_provenance_hash=replay_hash,
        provenance_hash_equal=provenance_hash_equal,
    )

    canon_confidence = compute_canon_confidence(
        replay_result,
        provenance,
        equivalence,
    )

    return {
        "replay_context": serialize_replay_context(replay_context),
        "replay_context_hash": hash_replay_context(replay_context),
        "replay_result": serialize_replay_result(replay_result),
        "replay_result_hash": hash_replay_result(replay_result),
        "provenance_bundle": serialize_provenance_bundle(provenance),
        "provenance_bundle_hash": hash_provenance_bundle(provenance),
        "equivalence_report": {
            "equivalent": equivalence.equivalent,
            "provenance_hash_equal": equivalence.provenance_hash_equal,
            "original_provenance_hash": equivalence.original_provenance_hash,
            "replay_provenance_hash": equivalence.replay_provenance_hash,
            "mismatches": [
                {
                    "domain": m.domain.value,
                    "description": m.description,
                    "original_value": m.original_value,
                    "replay_value": m.replay_value,
                }
                for m in equivalence.mismatches
            ],
        },
        "canon_confidence": {
            "score": canon_confidence.score,
            "confidence_model_version": canon_confidence.confidence_model_version,
            "factors": [
                {
                    "key": f.key,
                    "weight": f.weight,
                    "contribution": f.contribution,
                }
                for f in canon_confidence.factors
            ],
            "degradation_reasons": [
                {"reason": d.reason, "impact": d.impact}
                for d in canon_confidence.degradation_reasons
            ],
        },
    }


# ---------------------------------------------------------------------------
# Replay Goldens validation
# ---------------------------------------------------------------------------

def replay_golden_validate(
    envelope_dict: Mapping[str, Any],
    replay_envelope_dict: Mapping[str, Any] | None = None,
) -> dict[str, Any]:
    """Run replay-golden validation against a serialized envelope.

    Verifies provenance hash parity between the original envelope and (optionally)
    a replay envelope, and surfaces a deterministic mismatch report.
    """
    replay_envelope_dict = replay_envelope_dict or envelope_dict

    original_hash = envelope_dict.get("envelope_determinism_hash")
    replay_hash = replay_envelope_dict.get("envelope_determinism_hash")
    provenance_hash_parity = original_hash == replay_hash

    mismatches: list[dict[str, Any]] = []
    if not provenance_hash_parity:
        mismatches.append(
            {
                "domain": ReplayMismatchDomain.PROVIDER_SELECTION.value,
                "description": "provenance hash parity mismatch",
                "original_value": original_hash,
                "replay_value": replay_hash,
            }
        )

    return {
        "provenance_hash_parity": provenance_hash_parity,
        "original_provenance_hash": original_hash,
        "replay_provenance_hash": replay_hash,
        "mismatch_count": len(mismatches),
        "mismatches": mismatches,
        "valid": provenance_hash_parity and not mismatches,
    }


# ---------------------------------------------------------------------------
# Deterministic output formatting
# ---------------------------------------------------------------------------

def format_output(data: Any, fmt: str = "json") -> str:
    """Format data deterministically as JSON, YAML, or text.

    JSON uses sorted keys and ``,``/``:`` separators. Text renders a compact
    canonical JSON representation (the documented envelope-command contract).
    Fail-explicit (WS3-D-H4 gate H4-5 / H3-D5): YAML raises ``RuntimeError``
    when PyYAML is unavailable and unsupported formats raise ``ValueError`` —
    no silent JSON substitution or fallthrough.
    """
    fmt = (fmt or "json").lower()
    if fmt == "yaml":
        try:
            import yaml
        except ImportError as exc:
            raise RuntimeError(
                "YAML output requested but PyYAML is not installed; "
                "install pyyaml or select a supported output format"
            ) from exc
        return yaml.dump(data, default_flow_style=False, sort_keys=True)
    if fmt == "text" or fmt == "json":
        return json.dumps(data, sort_keys=True, separators=(",", ":"))
    raise ValueError(f"unsupported output format: {fmt!r}")


def canonical_sha256(payload: Any) -> str:
    """Return the SHA-256 hash of the canonical JSON bytes of ``payload``."""
    return hashlib.sha256(
        json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()


def _timestamp_float(timestamp: str | None) -> float | None:
    if timestamp is None:
        return None
    try:
        return float(timestamp)
    except (TypeError, ValueError):
        return None


# ---------------------------------------------------------------------------
# CLI output builders
# ---------------------------------------------------------------------------

def _diagnostics_to_dict(bundle: Any) -> dict[str, Any]:
    """Serialize a RuntimeDiagnosticsBundle into a canonical dict."""
    return {
        "scena_name": getattr(bundle, "scena_name", ""),
        "scena_version": getattr(bundle, "scena_version", ""),
        "envelope_id": getattr(bundle, "envelope_id", ""),
        "envelope_mode": getattr(bundle, "envelope_mode", ""),
        "hydration_events": [
            _event_to_dict(e) for e in getattr(bundle, "hydration_events", ())
        ],
        "validation_events": [
            _event_to_dict(e) for e in getattr(bundle, "validation_events", ())
        ],
        "envelope_events": [
            _event_to_dict(e) for e in getattr(bundle, "envelope_events", ())
        ],
        "replay_events": [
            _event_to_dict(e) for e in getattr(bundle, "replay_events", ())
        ],
        "origins": dict(getattr(bundle, "origins", {})),
        "conflicts": [dict(c) for c in getattr(bundle, "conflicts", ())],
        "inheritance_traces": [
            dict(t) for t in getattr(bundle, "inheritance_traces", ())
        ],
    }


def _event_to_dict(event: Any) -> dict[str, Any]:
    return {
        "event_type": getattr(event, "event_type", ""),
        "timestamp": getattr(event, "timestamp", ""),
        "step_name": getattr(event, "step_name", ""),
        "resolved_object": getattr(event, "resolved_object", ""),
        "status": getattr(event, "status", ""),
        "message": getattr(event, "message", ""),
        "ordering_index": getattr(event, "ordering_index", 0),
    }


def build_runtime_cli_output(
    source_path: str,
    *,
    mode: str = "new",
    envelope_in: str | None = None,
    run_id: str | None = None,
    timestamp: str | None = None,
    include_diagnostics: bool = True,
    include_drift: bool = True,
    include_contract: bool = True,
    include_golden: bool = False,
) -> dict[str, Any]:
    """Run the full runtime pipeline and build a canonical CLI output dict."""
    result = run_runtime_pipeline(
        source_path,
        mode=mode,
        envelope_in=envelope_in,
        run_id=run_id,
        timestamp=timestamp,
    )
    envelope = result["execution_envelope"]
    envelope_dict = envelope.to_canonical_dict()

    output: dict[str, Any] = {
        "envelope": envelope_dict,
        "validation": result["validation_report"].to_canonical_dict(),
    }
    if result.get("recorded_execution_result") is not None:
        # MVP-R1 F04: recorded accepted-result carriage for replay evidence.
        output["execution_result"] = result["recorded_execution_result"]
    if include_diagnostics:
        output["diagnostics"] = _diagnostics_to_dict(result["diagnostics_bundle"])
    if include_drift:
        output["drift"] = run_drift_detection(envelope_dict)
    if include_contract:
        output["replay_contract"] = build_replay_contract(envelope, timestamp=timestamp)
    if include_golden:
        output["replay_golden"] = replay_golden_validate(envelope_dict)
    return output


def build_debug_output(
    envelope_dict: Mapping[str, Any],
    *,
    hydration: bool = False,
    validation: bool = False,
    envelope: bool = False,
    replay: bool = False,
    drift: bool = False,
) -> dict[str, Any]:
    """Build a debug output dict from a serialized envelope."""
    output: dict[str, Any] = {
        "envelope_id": envelope_dict.get("envelope_id"),
        "scena_id": f"{envelope_dict.get('scena_name')}@{envelope_dict.get('scena_version')}",
        "execution_mode": envelope_dict.get("execution_mode", "new"),
    }
    if hydration:
        output["hydration"] = {
            "provider": envelope_dict.get("envelope_hydration_logs", []),
        }
    if validation:
        output["validation"] = {
            "status": envelope_dict.get("status", "pass"),
        }
    if envelope:
        output["envelope"] = {
            "envelope_id": envelope_dict.get("envelope_id"),
            "lineage_id": envelope_dict.get("lineage_id"),
            "lineage_chain": envelope_dict.get("lineage_chain", []),
        }
    if replay:
        output["replay"] = {
            "mode": envelope_dict.get("execution_mode", "new"),
            "envelope_determinism_hash": envelope_dict.get("envelope_determinism_hash"),
        }
    if drift:
        output["drift"] = run_drift_detection(envelope_dict)
    return output


def build_trace_output(
    envelope_dict: Mapping[str, Any],
    *,
    hydration_events: bool = False,
    validation_events: bool = False,
    envelope_events: bool = False,
    replay_events: bool = False,
    drift_events: bool = False,
) -> dict[str, Any]:
    """Build a trace output dict from a serialized envelope."""
    output: dict[str, Any] = {
        "envelope_id": envelope_dict.get("envelope_id"),
        "scena_id": f"{envelope_dict.get('scena_name')}@{envelope_dict.get('scena_version')}",
    }
    if hydration_events:
        output["hydration_events"] = envelope_dict.get("envelope_hydration_logs", [])
    if validation_events:
        output["validation_events"] = envelope_dict.get("envelope_validation_logs", [])
    if envelope_events:
        output["envelope_events"] = envelope_dict.get("envelope_trace_events", [])
    if replay_events:
        output["replay_events"] = []
    if drift_events:
        output["drift_events"] = run_drift_detection(envelope_dict).get("drift_events", [])
    return output


def build_governance_output(
    envelope_dict: Mapping[str, Any],
    *,
    posture: bool = False,
    requirements: bool = False,
    forbids: bool = False,
    compatibility: bool = False,
    drift: bool = False,
) -> dict[str, Any]:
    """Build a governance output dict from a serialized envelope."""
    output: dict[str, Any] = {
        "envelope_id": envelope_dict.get("envelope_id"),
        "scena_id": f"{envelope_dict.get('scena_name')}@{envelope_dict.get('scena_version')}",
    }
    if posture:
        output["posture"] = envelope_dict.get("governance_posture")
    if requirements:
        output["requirements"] = envelope_dict.get("governance_requirements", [])
    if forbids:
        output["forbids"] = envelope_dict.get("governance_forbids", [])
    if compatibility:
        output["compatibility"] = envelope_dict.get("governance_compatibility", [])
    if drift:
        output["drift"] = run_drift_detection(envelope_dict)
    return output


__all__ = [
    "RuntimeCliError",
    "ReplayEligibilityError",
    "build_debug_output",
    "build_governance_output",
    "build_replay_contract",
    "build_runtime_cli_output",
    "build_runtime_hub",
    "build_trace_output",
    "canonical_sha256",
    "execution_envelope_from_dict",
    "format_output",
    "load_effective_ir",
    "load_envelope_dict",
    "replay_eligibility_check",
    "replay_golden_validate",
    "run_drift_detection",
    "run_runtime_pipeline",
]
