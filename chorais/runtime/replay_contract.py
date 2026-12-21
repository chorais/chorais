from __future__ import annotations

from dataclasses import dataclass, field, fields, is_dataclass, replace, asdict
from datetime import datetime, timezone
from enum import Enum
import hashlib
import json
import uuid
from typing import Any, TYPE_CHECKING

from chorais.runtime.admissibility import RuntimeAuditRecord

if TYPE_CHECKING:
    from chord.ir.effective_builder import GovernanceDiagnostic
    # TYPE_CHECKING-only journal reference (EMR-II-A carriage typing). The
    # journal module is never imported at runtime by this contract surface;
    # replay consumes journal records exclusively through the explicit
    # carriage handle carried by the orchestrator.
    from chorais.runtime.accepted_output_journal import AcceptedOutputJournal


REPLAY_SCHEMA_VERSION = "1.0.0"
CONFIDENCE_MODEL_VERSION = "1.0.0"


@dataclass(frozen=True, slots=True)
class CanonicalTimestamp:
    """Canonical UTC timestamp wrapper for replay artifacts."""

    iso8601_utc: str

    @staticmethod
    def from_datetime(value: datetime) -> CanonicalTimestamp:
        return CanonicalTimestamp(iso8601_utc=_to_utc_iso(value))


@dataclass(frozen=True, slots=True)
class IdentityRef:
    id: str
    type: str  # "user" | "service" | "system"


@dataclass(frozen=True, slots=True)
class OwnershipEvent:
    at: CanonicalTimestamp
    from_identity: IdentityRef | None
    to_identity: IdentityRef
    reason: str


@dataclass(frozen=True, slots=True)
class ExecutionIdentityEvent:
    at: CanonicalTimestamp
    identity: IdentityRef
    scope: str  # "scena" | "assembly" | "sub_assembly"
    reason: str


@dataclass(frozen=True, slots=True)
class IdentityChain:
    initiator_identity: IdentityRef
    ownership_events: list[OwnershipEvent] = field(default_factory=list)
    execution_identity_events: list[ExecutionIdentityEvent] = field(default_factory=list)


@dataclass(frozen=True, slots=True)
class GovernanceDecision:
    at: CanonicalTimestamp
    stage: str
    decision: str  # allow | deny | lower | stasis
    reason: str
    diagnostics: list[GovernanceDiagnostic] = field(default_factory=list)


@dataclass(frozen=True, slots=True)
class GovernanceDecisionChain:
    decisions: list[GovernanceDecision] = field(default_factory=list)


@dataclass(frozen=True, slots=True)
class OperationalEvent:
    at: CanonicalTimestamp
    kind: str  # retry | backoff | stasis_enter | stasis_exit | provider_outage
    details: str


@dataclass(frozen=True, slots=True)
class OperationalEventChain:
    events: list[OperationalEvent] = field(default_factory=list)


@dataclass(frozen=True, slots=True)
class RestartEvent:
    at: CanonicalTimestamp
    reason: str
    authorization_level_changed: bool
    details: str


@dataclass(frozen=True, slots=True)
class RestartEventChain:
    events: list[RestartEvent] = field(default_factory=list)


@dataclass(frozen=True, slots=True)
class LoweringEvent:
    at: CanonicalTimestamp
    from_level: str
    to_level: str
    reason: str


@dataclass(frozen=True, slots=True)
class LoweringEventChain:
    events: list[LoweringEvent] = field(default_factory=list)


@dataclass(frozen=True, slots=True)
class ProviderSelectionEvent:
    at: CanonicalTimestamp
    provider_id: str
    model_family: str
    model_name: str
    tools_used: list[str] = field(default_factory=list)
    memory_used: list[str] = field(default_factory=list)
    reason: str = ""


@dataclass(frozen=True, slots=True)
class ProviderSelectionChain:
    events: list[ProviderSelectionEvent] = field(default_factory=list)


@dataclass(frozen=True, slots=True)
class CeilingStateSnapshot:
    recursion_depth: int
    persona_hop_count: int
    cluster_fanout: int
    assembly_depth: int
    chorus_concurrency: int
    scena_parallelism: int
    active_task_count: int
    spawned_persona_count: int
    spawned_cluster_count: int


@dataclass(frozen=True, slots=True)
class ScenaStateSnapshot:
    scena_id: str
    state: str
    restart_count: int
    lowered: bool
    permission_drift_detected: bool


@dataclass(frozen=True, slots=True)
class RetrySchedule:
    attempts: int
    pattern: str  # "fixed" | "exponential" | "custom"
    intervals_ms: list[int]


@dataclass(frozen=True, slots=True)
class BackoffSchedule:
    pattern: str
    intervals_ms: list[int]


@dataclass(frozen=True, slots=True)
class StasisWindow:
    from_ts: CanonicalTimestamp
    to_ts: CanonicalTimestamp
    reason: str


@dataclass(frozen=True, slots=True)
class ProviderSimulationEvent:
    at_attempt: int
    outcome: str  # "success" | "transient_failure" | "permanent_failure" | "rate_limit"
    details: str | None = None


@dataclass(frozen=True, slots=True)
class ProviderSimulationPlan:
    events: list[ProviderSimulationEvent] = field(default_factory=list)


@dataclass(frozen=True, slots=True)
class ReplaySimulationPlan:
    retry_schedule: RetrySchedule
    backoff_schedule: BackoffSchedule
    stasis_windows: list[StasisWindow] = field(default_factory=list)
    provider_simulation: ProviderSimulationPlan = field(default_factory=ProviderSimulationPlan)


@dataclass(frozen=True, slots=True)
class ReplayContext:
    effective_ir_hash: str
    rge_hash: str
    identity_chain: IdentityChain
    ceiling_snapshot: CeilingStateSnapshot
    scena_snapshot: ScenaStateSnapshot
    simulation_plan: ReplaySimulationPlan
    schema_version: str = REPLAY_SCHEMA_VERSION


@dataclass(frozen=True, slots=True)
class AcceptedOutputSelection:
    """Deterministic replay-selection identity for one accepted output.

    The dimensions mirror the EMR-I accepted-output record identity tuple
    MINUS ``execution_id``: the journal's execution scope is fixed by the
    carriage handle, not by the selection. The process-local executor-instance
    anchor is deliberately excluded (EMR-I qualification Q1: it is an
    execution-private registry detail, never a replay-selection identity).

    WS6-C M5 additive identity dimensions (defaulted so every existing
    construction remains valid): ``member_id`` and ``output_index`` select a
    specific WS6-C per-document accepted output. Both ``None`` selects the
    legacy (``record_version == 1``) record shape — no reinterpretation of
    historical selections. ``authored_alias`` is deliberately NOT a selection
    dimension: it is provenance only and never a binding key (WS6-C M3/M5
    contracts).
    """

    stage_id: str
    invocation_index: int
    persona_name: str
    persona_version: str
    input_hash: str
    schema_identity: str | None = None
    member_id: str | None = None
    output_index: int | None = None


@dataclass(frozen=True, slots=True)
class CollectiveOutcomeSelection:
    """Replay-selection identity for one journalled collective outcome
    (WS6-D D6, D6-09).

    Mirrors the collective-outcome record identity tuple MINUS
    ``execution_id``: the journal's execution scope is fixed by the carriage
    handle, not by the selection (same convention as
    ``AcceptedOutputSelection``).

    ``expected_round_count`` is an optional replay assertion over the
    recorded deliberation round count. ``None`` (the default) disables the
    assertion — no historical reinterpretation of records without
    deliberation provenance.
    """

    stage_id: str
    decision_mode: str
    expected_round_count: int | None = None


@dataclass(frozen=True, slots=True)
class ErrorTerminationSelection:
    """Replay-selection identity for one journalled WS7 error-termination
    record (W7-M6 evidence-integrity commission).

    Mirrors the error-termination record identity tuple MINUS
    ``execution_id``: the journal's execution scope is fixed by the carriage
    handle, not by the selection (same convention as
    ``AcceptedOutputSelection`` and ``CollectiveOutcomeSelection``).

    The four identity dimensions are exactly the journal's
    ``lookup_error_termination`` parameters; ``event_sequence`` keeps
    multiple events within one (stage, invocation, kind) scope
    deterministically addressable.
    """

    stage_id: str
    invocation_index: int
    event_kind: str
    event_sequence: int


@dataclass(frozen=True, slots=True)
class AcceptedOutputCarriage:
    """Explicit journal carriage for journal-backed replay (EMR-II-A).

    Carriage-mediated access: the replay surface holds this handle only; it
    never imports or constructs the journal itself. Deliberately NOT a field
    on ``ReplayContext`` (journal instances are not canonical-JSON-serialisable
    and would break ``hash_replay_context`` determinism) and NOT a field on
    ``ReplayResult`` (replay goldens serialise results; an additive None field
    would change every golden payload).

    WS6-D D6 additive: ``collective_outcome_selection`` selects a journalled
    WS6-D collective-outcome record (including valid non-convergence and its
    institutional provenance chain) for replay-harness consumption (D6-09).
    W7-M6 additive: ``error_termination_selection`` selects one journalled
    WS7 error-termination record (``ws7-error-termination:1.0``) for
    replay-harness consumption (evidence-integrity commission). ``selection``
    becomes OPTIONAL so existing accepted-output constructions remain valid;
    a carriage must carry AT LEAST ONE of the three selections — construction
    fails explicitly otherwise (fail-explicit, no silent reinterpretation).
    """

    journal: AcceptedOutputJournal
    selection: AcceptedOutputSelection | None = None
    collective_outcome_selection: CollectiveOutcomeSelection | None = None
    error_termination_selection: ErrorTerminationSelection | None = None

    def __post_init__(self) -> None:
        if (
            self.selection is None
            and self.collective_outcome_selection is None
            and self.error_termination_selection is None
        ):
            raise ValueError(
                "AcceptedOutputCarriage requires at least one selection: "
                "an accepted-output selection, a collective-outcome selection "
                "or an error-termination selection"
            )


class ScenaOutcome(str, Enum):
    SUCCESS = "success"
    FAILED = "failed"
    STASIS = "stasis"
    ABORTED = "aborted"


@dataclass(frozen=True, slots=True)
class ExecutionTraceOverlay:
    admissibility_decision: bool
    diagnostics: list[GovernanceDiagnostic] = field(default_factory=list)


@dataclass(frozen=True, slots=True)
class ReplayResult:
    governance_decisions: GovernanceDecisionChain
    diagnostics: list[GovernanceDiagnostic]
    audit_record: RuntimeAuditRecord
    trace_overlay: ExecutionTraceOverlay
    final_outcome: ScenaOutcome
    schema_version: str = REPLAY_SCHEMA_VERSION


class ReplayMismatchDomain(Enum):
    GOVERNANCE_DECISION = "governance_decision"
    IDENTITY_CHAIN = "identity_chain"
    OPERATIONAL_SEQUENCE = "operational_sequence"
    PROVIDER_SELECTION = "provider_selection"
    CONCURRENCY_DRIFT = "concurrency_drift"
    AUDIT = "audit"
    TRACE = "trace"
    OUTCOME = "outcome"


@dataclass(frozen=True, slots=True)
class ReplayMismatch:
    domain: ReplayMismatchDomain
    description: str
    original_value: object
    replay_value: object


@dataclass(frozen=True, slots=True)
class CanonConfidenceFactor:
    key: str
    weight: float
    contribution: float


@dataclass(frozen=True, slots=True)
class CanonConfidenceDegradation:
    reason: str
    impact: float


@dataclass(frozen=True, slots=True)
class CanonConfidenceScore:
    score: float
    factors: list[CanonConfidenceFactor] = field(default_factory=list)
    degradation_reasons: list[CanonConfidenceDegradation] = field(default_factory=list)
    confidence_model_version: str = CONFIDENCE_MODEL_VERSION


@dataclass(frozen=True, slots=True)
class ReplayEquivalenceReport:
    equivalent: bool
    mismatches: list[ReplayMismatch] = field(default_factory=list)
    confidence: CanonConfidenceScore = field(default_factory=lambda: CanonConfidenceScore(score=0.0))
    original_provenance_hash: str | None = None
    replay_provenance_hash: str | None = None
    provenance_hash_equal: bool | None = None


class ReplayFailureType(Enum):
    REPLAY_ADMISSIBILITY_FAILURE = "replay_admissibility_failure"
    PROVENANCE_MISMATCH = "provenance_mismatch"
    DETERMINISM_VIOLATION = "determinism_violation"
    EQUIVALENCE_FAILURE = "equivalence_failure"
    SIMULATION_FAILURE = "simulation_failure"
    # EMR-II-A: journal-backed replay could not reuse an accepted output
    # (missing, corrupted, incompatible, conflicting or isolation-mismatched
    # record, or a governance refusal on the reuse path). Additive; existing
    # failure classifications unchanged.
    JOURNAL_REUSE_FAILURE = "journal_reuse_failure"


@dataclass(frozen=True, slots=True)
class ReplayFailure:
    type: ReplayFailureType
    diagnostics: list[GovernanceDiagnostic] = field(default_factory=list)


@dataclass(frozen=True, slots=True)
class ProvenanceBundle:
    identity_chain: IdentityChain
    governance_chain: GovernanceDecisionChain
    operational_chain: OperationalEventChain
    restart_chain: RestartEventChain
    lowering_chain: LoweringEventChain
    provider_chain: ProviderSelectionChain
    final_outcome: ScenaOutcome
    canon_confidence: CanonConfidenceScore | None = None
    schema_version: str = REPLAY_SCHEMA_VERSION


def is_replay_schema_compatible(
    source_schema_version: str,
    target_schema_version: str,
) -> bool:
    """Return True when replay schema versions are semver-compatible.

    Contract:
    - 1.0.x <-> 1.0.x compatible
    - 1.1.x -> 1.0.x compatible (new optional fields)
    - differing major versions are incompatible
    """

    source = _parse_semver(source_schema_version)
    target = _parse_semver(target_schema_version)
    if source is None or target is None:
        return False

    source_major, source_minor, _ = source
    target_major, target_minor, _ = target
    if source_major != target_major:
        return False

    if source_major == 1 and source_minor == 1 and target_minor == 0:
        return True

    return source_minor == target_minor


def canonical_json_bytes(payload: object) -> bytes:
    """Canonical JSON serialization for replay/provenance surfaces."""

    normalized = _normalize_for_canonical_json(payload)
    return json.dumps(normalized, sort_keys=True, separators=(",", ":")).encode("utf-8")


def canonical_json(payload: object) -> str:
    return canonical_json_bytes(payload).decode("utf-8")


def canonical_hash(payload: object) -> str:
    return hashlib.sha256(canonical_json_bytes(payload)).hexdigest()


def hash_effective_ir(payload: object) -> str:
    return canonical_hash(payload)


def hash_runtime_governance_envelope(payload: object) -> str:
    return canonical_hash(payload)


def hash_provenance_bundle(bundle: ProvenanceBundle) -> str:
    # Canon confidence is derived from replay evidence; exclude it from
    # provenance identity hashing to keep structural hashes stable.
    return canonical_hash(replace(bundle, canon_confidence=None))


def hash_replay_result(result: ReplayResult) -> str:
    return canonical_hash(serialize_replay_result(result))


def hash_replay_context(context: ReplayContext) -> str:
    return canonical_hash(serialize_replay_context(context))


def serialize_provenance_bundle(bundle: ProvenanceBundle) -> dict[str, object]:
    payload = _normalize_for_canonical_json(bundle)
    if not isinstance(payload, dict):
        raise TypeError("Serialized provenance bundle must be a JSON object")
    return payload


def serialize_replay_result(result: ReplayResult) -> dict[str, object]:
    payload = _normalize_for_canonical_json(result)
    if not isinstance(payload, dict):
        raise TypeError("Serialized replay result must be a JSON object")
    return payload


def serialize_replay_context(context: ReplayContext) -> dict[str, object]:
    payload = _normalize_for_canonical_json(context)
    if not isinstance(payload, dict):
        raise TypeError("Serialized replay context must be a JSON object")
    return payload


def serialize_simulation_plan(plan: ReplaySimulationPlan) -> dict[str, object]:
    payload = _normalize_for_canonical_json(plan)
    if not isinstance(payload, dict):
        raise TypeError("Serialized simulation plan must be a JSON object")
    return payload


def deserialize_provenance_bundle(data: dict[str, object]) -> ProvenanceBundle:
    identity_data = _expect_dict(data, "identity_chain")
    governance_data = _expect_dict(data, "governance_chain")
    operational_data = _expect_dict(data, "operational_chain")
    restart_data = _expect_dict(data, "restart_chain")
    lowering_data = _expect_dict(data, "lowering_chain")
    provider_data = _expect_dict(data, "provider_chain")

    identity_chain = IdentityChain(
        initiator_identity=_identity_ref_from_dict(_expect_dict(identity_data, "initiator_identity")),
        ownership_events=[
            OwnershipEvent(
                at=_timestamp_from_row(row, "at"),
                from_identity=None
                if row.get("from_identity") is None
                else _identity_ref_from_dict(_expect_dict(row, "from_identity")),
                to_identity=_identity_ref_from_dict(_expect_dict(row, "to_identity")),
                reason=_expect_str(row, "reason"),
            )
            for row in _expect_object_list(identity_data, "ownership_events")
        ],
        execution_identity_events=[
            ExecutionIdentityEvent(
                at=_timestamp_from_row(row, "at"),
                identity=_identity_ref_from_dict(_expect_dict(row, "identity")),
                scope=_expect_str(row, "scope"),
                reason=_expect_str(row, "reason"),
            )
            for row in _expect_object_list(identity_data, "execution_identity_events")
        ],
    )

    governance_chain = GovernanceDecisionChain(
        decisions=[
            GovernanceDecision(
                at=_timestamp_from_row(row, "at"),
                stage=_expect_str(row, "stage"),
                decision=_expect_str(row, "decision"),
                reason=_expect_str(row, "reason"),
                diagnostics=[_diagnostic_from_dict(diag) for diag in _expect_object_list(row, "diagnostics")],
            )
            for row in _expect_object_list(governance_data, "decisions")
        ]
    )

    operational_chain = OperationalEventChain(
        events=[
            OperationalEvent(
                at=_timestamp_from_row(row, "at"),
                kind=_expect_str(row, "kind"),
                details=_expect_str(row, "details"),
            )
            for row in _expect_object_list(operational_data, "events")
        ]
    )

    restart_chain = RestartEventChain(
        events=[
            RestartEvent(
                at=_timestamp_from_row(row, "at"),
                reason=_expect_str(row, "reason"),
                authorization_level_changed=bool(row.get("authorization_level_changed", False)),
                details=_expect_str(row, "details"),
            )
            for row in _expect_object_list(restart_data, "events")
        ]
    )

    lowering_chain = LoweringEventChain(
        events=[
            LoweringEvent(
                at=_timestamp_from_row(row, "at"),
                from_level=_expect_str(row, "from_level"),
                to_level=_expect_str(row, "to_level"),
                reason=_expect_str(row, "reason"),
            )
            for row in _expect_object_list(lowering_data, "events")
        ]
    )

    provider_chain = ProviderSelectionChain(
        events=[
            ProviderSelectionEvent(
                at=_timestamp_from_row(row, "at"),
                provider_id=_expect_str(row, "provider_id"),
                model_family=_expect_str(row, "model_family"),
                model_name=_expect_str(row, "model_name"),
                tools_used=[str(item) for item in _expect_scalar_list(row, "tools_used")],
                memory_used=[str(item) for item in _expect_scalar_list(row, "memory_used")],
                reason=_expect_str(row, "reason"),
            )
            for row in _expect_object_list(provider_data, "events")
        ]
    )

    canon_confidence_data = data.get("canon_confidence")
    canon_confidence: CanonConfidenceScore | None = None
    if isinstance(canon_confidence_data, dict):
        canon_confidence = CanonConfidenceScore(
            score=float(canon_confidence_data.get("score", 0.0)),
            factors=[
                CanonConfidenceFactor(
                    key=_expect_str(row, "key"),
                    weight=float(row.get("weight", 0.0)),
                    contribution=float(row.get("contribution", 0.0)),
                )
                for row in _expect_object_list(canon_confidence_data, "factors")
            ],
            degradation_reasons=[
                CanonConfidenceDegradation(
                    reason=_expect_str(row, "reason"),
                    impact=float(row.get("impact", 0.0)),
                )
                for row in _expect_object_list(canon_confidence_data, "degradation_reasons")
            ],
        )

    return ProvenanceBundle(
        identity_chain=identity_chain,
        governance_chain=governance_chain,
        operational_chain=operational_chain,
        restart_chain=restart_chain,
        lowering_chain=lowering_chain,
        provider_chain=provider_chain,
        final_outcome=ScenaOutcome(_expect_str(data, "final_outcome")),
        canon_confidence=canon_confidence,
        schema_version=str(data.get("schema_version", REPLAY_SCHEMA_VERSION)),
    )


def _normalize_for_canonical_json(value: object) -> object:
    if value is None or isinstance(value, (int, bool)):
        return value
    if isinstance(value, float):
        return float(f"{value:.6f}")
    if isinstance(value, str):
        return _normalize_string_scalar(value)
    if isinstance(value, Enum):
        return _normalize_string_scalar(str(value.value))
    if isinstance(value, datetime):
        return _to_utc_iso(value)
    if isinstance(value, CanonicalTimestamp):
        # P2-Stability determinism/trace/docs/cache remediation:
        # preserve canonical timestamp envelope shape for replay goldens.
        return {"iso8601_utc": _normalize_timestamp_string(value.iso8601_utc)}
    if is_dataclass(value):
        return {
            field_info.name: _normalize_for_canonical_json(getattr(value, field_info.name))
            for field_info in fields(value)
        }
    if isinstance(value, dict):
        return {
            str(key): _normalize_for_canonical_json(val)
            for key, val in sorted(value.items(), key=lambda item: str(item[0]))
        }
    if isinstance(value, (list, tuple)):
        return [_normalize_for_canonical_json(item) for item in value]
    if isinstance(value, (set, frozenset)):
        normalized = [_normalize_for_canonical_json(item) for item in value]
        return sorted(normalized, key=lambda item: canonical_json(item))
    return str(value)


def _to_utc_iso(value: datetime) -> str:
    if value.tzinfo is None:
        value = value.replace(tzinfo=timezone.utc)
    else:
        value = value.astimezone(timezone.utc)
    return value.isoformat(timespec="seconds").replace("+00:00", "Z")


def _normalize_timestamp_string(raw: str) -> str:
    try:
        parsed = datetime.fromisoformat(raw.replace("Z", "+00:00"))
    except ValueError:
        return raw
    return _to_utc_iso(parsed)


def _normalize_string_scalar(raw: str) -> str:
    try:
        parsed_uuid = uuid.UUID(raw)
        return str(parsed_uuid)
    except ValueError:
        pass
    return raw


def _parse_semver(raw: str) -> tuple[int, int, int] | None:
    parts = raw.split(".")
    if len(parts) != 3:
        return None
    try:
        major = int(parts[0])
        minor = int(parts[1])
        patch = int(parts[2])
    except ValueError:
        return None
    return major, minor, patch


def _expect_dict(data: dict[str, object], key: str) -> dict[str, object]:
    value = data.get(key)
    if not isinstance(value, dict):
        raise TypeError(f"Expected dict for key '{key}'")
    return value


def _expect_object_list(data: dict[str, object], key: str) -> list[dict[str, object]]:
    value = data.get(key, [])
    if not isinstance(value, list):
        raise TypeError(f"Expected list for key '{key}'")
    rows: list[dict[str, object]] = []
    for item in value:
        if not isinstance(item, dict):
            raise TypeError(f"Expected list of dict for key '{key}'")
        rows.append(item)
    return rows


def _expect_scalar_list(data: dict[str, object], key: str) -> list[object]:
    value = data.get(key, [])
    if not isinstance(value, list):
        raise TypeError(f"Expected list for key '{key}'")
    return value


def _expect_str(data: dict[str, object], key: str) -> str:
    value = data.get(key)
    if not isinstance(value, str):
        raise TypeError(f"Expected string for key '{key}'")
    return value


def _timestamp_from_row(data: dict[str, object], key: str) -> CanonicalTimestamp:
    value = data.get(key)
    if isinstance(value, str):
        return CanonicalTimestamp(value)
    if isinstance(value, dict):
        iso8601_utc = value.get("iso8601_utc")
        if isinstance(iso8601_utc, str):
            return CanonicalTimestamp(iso8601_utc)
    raise TypeError(f"Expected canonical timestamp for key '{key}'")


def _identity_ref_from_dict(data: dict[str, object]) -> IdentityRef:
    return IdentityRef(id=_expect_str(data, "id"), type=_expect_str(data, "type"))


def _diagnostic_from_dict(data: dict[str, object]) -> GovernanceDiagnostic:
    entity = data.get("entity")
    source = data.get("source")
    governance = data.get("governance")
    details = data.get("details")
    if not isinstance(entity, dict):
        entity = {}
    if not isinstance(source, dict):
        source = {}
    if not isinstance(governance, dict):
        governance = {}
    if not isinstance(details, dict):
        details = {}
    diagnostic_cls = _resolve_governance_diagnostic_cls()
    return diagnostic_cls(
        code=str(data.get("code", "unknown")),
        message=str(data.get("message", "unknown")),
        stage=str(data.get("stage", "runtime")),
        entity_kind=str(entity.get("kind", "execution")),
        entity_name_version=str(entity.get("name_version", "<runtime>")),
        source_file=str(source.get("file", "<runtime>")),
        source_span=str(source.get("span", "<runtime>")),
        profiles=tuple(governance.get("profiles", [])),
        posture_ref=governance.get("posture_ref"),
        details={str(k): v for k, v in details.items()},
    )


def _resolve_governance_diagnostic_cls():
    # P2-Stability determinism/trace/docs/cache remediation:
    # resolve lazily to avoid import-order fragility at replay deserialize time.
    from chord.ir.effective_builder import GovernanceDiagnostic

    return GovernanceDiagnostic


# ========================================================================
# CEIT-2.7.0 Phase 3: Distributed Replay & Equivalence
# ========================================================================
# Extended functions for multi-partition replay validation, provenance merging,
# and distributed confidence scoring across execution partitions.


def compare_distributed_provenance_bundles(
    bundles: dict[str, ProvenanceBundle],
    *,
    canonical_bundle: ProvenanceBundle | None = None,
    prior_report: ReplayEquivalenceReport | None = None,
) -> ReplayEquivalenceReport:
    """
    Compare provenance bundles across multiple partitions for equivalence.

    Validates that distributed execution preserved replay invariants by
    comparing provenance chains across all partitions. Uses canonical ordering
    (partition_id descending as tiebreaker) to ensure deterministic comparison.

    Args:
        bundles: Dict mapping partition_id -> ProvenanceBundle from each partition
        canonical_bundle: Expected/original bundle for comparison (optional)
        prior_report: Earlier equivalence report to extend (optional)

    Returns:
        ReplayEquivalenceReport with distributed mismatches and confidence
    """
    if not bundles:
        report = ReplayEquivalenceReport(
            equivalent=False,
            mismatches=[
                ReplayMismatch(
                    domain=ReplayMismatchDomain.AUDIT,
                    description="No provenance bundles provided for comparison",
                    original_value="expected bundles",
                    replay_value="empty dict",
                )
            ],
        )
        return report

    # Canonically order partition IDs (descending, numeric priority)
    canonical_partition_id = sorted(bundles.keys(), key=lambda k: int(k) if k.isdigit() else 0, reverse=True)[0]
    canonical_partition_bundle = bundles[canonical_partition_id]

    mismatches: list[ReplayMismatch] = []
    if prior_report is not None:
        mismatches.extend(prior_report.mismatches)

    # Compare each partition against canonical
    for partition_id, bundle in bundles.items():
        if partition_id == canonical_partition_id:
            continue

        # Compare governance chains
        if canonical_hash(bundle.governance_chain) != canonical_hash(canonical_partition_bundle.governance_chain):
            mismatches.append(
                ReplayMismatch(
                    domain=ReplayMismatchDomain.GOVERNANCE_DECISION,
                    description=f"Governance chain mismatch in partition {partition_id}",
                    original_value=asdict(canonical_partition_bundle.governance_chain),
                    replay_value=asdict(bundle.governance_chain),
                )
            )

        # Compare operational chains
        if canonical_hash(bundle.operational_chain) != canonical_hash(canonical_partition_bundle.operational_chain):
            mismatches.append(
                ReplayMismatch(
                    domain=ReplayMismatchDomain.OPERATIONAL_SEQUENCE,
                    description=f"Operational chain mismatch in partition {partition_id}",
                    original_value=asdict(canonical_partition_bundle.operational_chain),
                    replay_value=asdict(bundle.operational_chain),
                )
            )

        # Compare provider selection chains
        if canonical_hash(bundle.provider_chain) != canonical_hash(canonical_partition_bundle.provider_chain):
            mismatches.append(
                ReplayMismatch(
                    domain=ReplayMismatchDomain.PROVIDER_SELECTION,
                    description=f"Provider selection chain mismatch in partition {partition_id}",
                    original_value=asdict(canonical_partition_bundle.provider_chain),
                    replay_value=asdict(bundle.provider_chain),
                )
            )

        # Compare final outcomes
        if bundle.final_outcome != canonical_partition_bundle.final_outcome:
            mismatches.append(
                ReplayMismatch(
                    domain=ReplayMismatchDomain.OUTCOME,
                    description=f"Final outcome mismatch in partition {partition_id}",
                    original_value=canonical_partition_bundle.final_outcome.value,
                    replay_value=bundle.final_outcome.value,
                )
            )

    # Compare against original/expected bundle if provided
    if canonical_bundle is not None:
        if canonical_hash(canonical_partition_bundle.identity_chain) != canonical_hash(canonical_bundle.identity_chain):
            mismatches.append(
                ReplayMismatch(
                    domain=ReplayMismatchDomain.IDENTITY_CHAIN,
                    description="Identity chain mismatch between canonical partition and original",
                    original_value=asdict(canonical_bundle.identity_chain),
                    replay_value=asdict(canonical_partition_bundle.identity_chain),
                )
            )

    # Compute provenance hashes
    from chorais.runtime.provenance_chain import distributed_provenance_hash, merge_distributed_provenance_bundles

    merged_bundle = merge_distributed_provenance_bundles(bundles, merge_strategy="canonical")
    distributed_hash = distributed_provenance_hash(bundles)
    canonical_reference_hash = hash_provenance_bundle(canonical_bundle) if canonical_bundle else None

    equivalent = len(mismatches) == 0
    return ReplayEquivalenceReport(
        equivalent=equivalent,
        mismatches=mismatches,
        confidence=prior_report.confidence if prior_report else CanonConfidenceScore(score=1.0 if equivalent else 0.0),
        original_provenance_hash=canonical_reference_hash,
        replay_provenance_hash=distributed_hash,
        provenance_hash_equal=(canonical_reference_hash == distributed_hash) if canonical_reference_hash else None,
    )


def distributed_replay_confidence_score(
    bundles: dict[str, ProvenanceBundle],
    *,
    determinism_scores: dict[str, Any] | None = None,
    equivalence_report: ReplayEquivalenceReport | None = None,
) -> CanonConfidenceScore:
    """
    Compute replay confidence score across distributed partitions.

    Integrates distributed provenance equivalence, determinism scores, and
    partition count to produce a final confidence metric for distributed replay.

    Confidence is reduced by:
    - Provenance mismatches across partitions
    - Low determinism scores
    - Missing or divergent partition data
    - Outcome variance across partitions

    Args:
        bundles: Provenance bundles from each partition
        determinism_scores: Dict mapping partition_id -> determinism score (optional)
        equivalence_report: Pre-computed equivalence report (optional)

    Returns:
        CanonConfidenceScore with factors and degradation reasons
    """
    if not bundles:
        return CanonConfidenceScore(
            score=0.0,
            factors=[],
            degradation_reasons=[
                CanonConfidenceDegradation(reason="no_partitions", impact=1.0),
            ],
        )

    factors: list[CanonConfidenceFactor] = []
    degradation_reasons: list[CanonConfidenceDegradation] = []

    # Factor 1: Partition equivalence
    partition_count = len(bundles)
    partition_equivalence_weight = 0.4
    partition_equivalence_factor = 1.0

    # Check outcome consistency
    outcomes = [bundle.final_outcome for bundle in bundles.values()]
    unique_outcomes = len(set(outcomes))
    if unique_outcomes > 1:
        partition_equivalence_factor *= (partition_count - unique_outcomes) / partition_count
        degradation_reasons.append(
            CanonConfidenceDegradation(
                reason=f"outcome_variance: {unique_outcomes} unique outcomes across {partition_count} partitions",
                impact=1.0 - partition_equivalence_factor,
            )
        )

    factors.append(
        CanonConfidenceFactor(
            key="partition_equivalence",
            weight=partition_equivalence_weight,
            contribution=partition_equivalence_factor * partition_equivalence_weight,
        )
    )

    # Factor 2: Provenance hash consistency
    provenance_hash_weight = 0.3
    provenance_hash_factor = 1.0
    if equivalence_report is not None and not equivalence_report.equivalent:
        mismatch_count = len(equivalence_report.mismatches)
        provenance_hash_factor = max(0.0, 1.0 - (mismatch_count / (partition_count + 1)))
        degradation_reasons.append(
            CanonConfidenceDegradation(
                reason=f"provenance_mismatches: {mismatch_count} mismatches detected",
                impact=1.0 - provenance_hash_factor,
            )
        )

    factors.append(
        CanonConfidenceFactor(
            key="provenance_hash_consistency",
            weight=provenance_hash_weight,
            contribution=provenance_hash_factor * provenance_hash_weight,
        )
    )

    # Factor 3: Determinism confidence (from Phase 2)
    determinism_weight = 0.3
    determinism_factor = 1.0
    if determinism_scores:
        determinism_values = [float(score.get("confidence", 0.0)) for score in determinism_scores.values()]
        determinism_factor = sum(determinism_values) / len(determinism_values) if determinism_values else 0.0

        if determinism_factor < 0.95:
            degradation_reasons.append(
                CanonConfidenceDegradation(
                    reason=f"low_determinism_confidence: average {determinism_factor:.2f}",
                    impact=1.0 - determinism_factor,
                )
            )

    factors.append(
        CanonConfidenceFactor(
            key="determinism_confidence",
            weight=determinism_weight,
            contribution=determinism_factor * determinism_weight,
        )
    )

    # Compute final score
    final_score = sum(factor.contribution for factor in factors)
    final_score = max(0.0, min(1.0, final_score))

    return CanonConfidenceScore(
        score=final_score,
        factors=factors,
        degradation_reasons=degradation_reasons,
    )
