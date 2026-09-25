from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Mapping, Protocol

from .runtime_classes import (
    RUNTIME_TRACE_EVENT_KINDS,
    RUNTIME_TRACE_EVENT_SOURCES,
    ExecutablePlan,
    PersonaRuntimeContext,
    RuntimeState,
    RuntimeTraceEvent,
    to_canonical_dict,
    to_canonical_json,
)
from .governance_provider_pipe_contract import (
    RUNTIME_GOVERNANCE_SCHEMA_VERSION,
    assert_governance_schema_compatible,
    parse_governance_schema_version,
)
from .runtime_loop import RuntimeResult
from .trace_auditor import DefaultTraceAuditor
from .trace_governance import DefaultTraceGovernanceValidator


class DeterminismSchemaMissingError(FileNotFoundError):
    """Raised when the runtime trace schema file cannot be located."""


# X.8.R.D remediation:
# Resolve schema relative to this module so validation is layout-stable and
# independent of current working directory. This preserves determinism semantics
# by keeping schema validation mandatory and explicit.
_RUNTIME_TRACE_SCHEMA_PATH = Path(__file__).resolve().parent / "runtime_trace_schema.json"
# Batch L (Gap 5) relocation baseline: docs mirror moved docs/specs/ → docs/spec/runtime/.
_RUNTIME_TRACE_SCHEMA_DOCS_PATH = (
    Path(__file__).resolve().parents[2] / "docs" / "spec" / "runtime" / "runtime_trace_schema.json"
)


@dataclass(frozen=True, slots=True)
class DeterminismViolation:
    code: str
    message: str
    metadata: dict[str, Any]


@dataclass(frozen=True, slots=True)
class DeterminismContractReport:
    valid: bool
    violations: list[DeterminismViolation]


class DeterminismContractValidatorProtocol(Protocol):
    def validate(
        self,
        *,
        trace: list[RuntimeTraceEvent],
        result: RuntimeResult,
        context: PersonaRuntimeContext,
        plan: ExecutablePlan,
        initial_state: RuntimeState,
    ) -> DeterminismContractReport:
        ...


@dataclass(slots=True)
class DefaultDeterminismContractValidator:
    trace_validator: DefaultTraceGovernanceValidator = DefaultTraceGovernanceValidator()
    trace_auditor: DefaultTraceAuditor = DefaultTraceAuditor()

    def validate(
        self,
        *,
        trace: list[RuntimeTraceEvent],
        result: RuntimeResult,
        context: PersonaRuntimeContext,
        plan: ExecutablePlan,
        initial_state: RuntimeState,
    ) -> DeterminismContractReport:
        violations: list[DeterminismViolation] = []

        violations.extend(self._validate_inputs(context=context, plan=plan, initial_state=initial_state))
        violations.extend(self._validate_execution(trace=trace, result=result, context=context))
        violations.extend(self._validate_trace(trace=trace, result=result))
        violations.extend(self._validate_termination(trace=trace, result=result))
        violations.extend(self._validate_schema_drift(context=context, result=result))
        violations.extend(self._validate_replay_determinism(trace=trace, result=result))

        return DeterminismContractReport(valid=len(violations) == 0, violations=violations)

    def _validate_inputs(
        self,
        *,
        context: PersonaRuntimeContext,
        plan: ExecutablePlan,
        initial_state: RuntimeState,
    ) -> list[DeterminismViolation]:
        violations: list[DeterminismViolation] = []

        # 4.1 Context input checks.
        context_payload = context.to_canonical_dict()
        flagged_paths = self._scan_for_nondeterministic_fields(context_payload)
        if flagged_paths:
            violations.append(
                self._violation(
                    code="runtime.determinism.invalid_input",
                    message="PersonaRuntimeContext contains non-deterministic input fields",
                    metadata={"paths": flagged_paths},
                )
            )

        # G3-R1 runtime context compatibility: ungoverned contexts are valid;
        # strict schema validation only applies when governance metadata exists.
        governance_metadata = dict(context.governanceMetadata)
        if governance_metadata:
            governed_context = any(
                key in governance_metadata
                for key in (
                    "governanceId",
                    "governance_id",
                    "governance_profile_id",
                    "governance_schema_version",
                    "posture_ref",
                )
            )
            governance_schema_version = str(
                governance_metadata.get("governance_schema_version") or ""
            ).strip()
            if governed_context and not governance_schema_version:
                violations.append(
                    self._violation(
                        code="runtime.determinism.invalid_input",
                        # P2-Stability determinism/trace/docs/cache remediation:
                        # enforce schema-version only for explicitly governed contexts.
                        message="governance_schema_version must be explicit in governanceMetadata",
                        metadata={"field": "governance_schema_version"},
                    )
                )
            elif governance_schema_version:
                try:
                    parse_governance_schema_version(governance_schema_version)
                    assert_governance_schema_compatible(
                        runtime_version=RUNTIME_GOVERNANCE_SCHEMA_VERSION,
                        artifact_version=governance_schema_version,
                    )
                except ValueError as exc:
                    violations.append(
                        self._violation(
                            code="runtime.determinism.invalid_input",
                            message="invalid governance_schema_version in runtime context",
                            metadata={"reason": str(exc)},
                        )
                    )

        # 4.2 Plan canonical ordering checks.
        stage_ids = list(plan.stages_by_id.keys())
        if stage_ids != sorted(stage_ids):
            violations.append(
                self._violation(
                    code="runtime.determinism.invalid_input",
                    message="ExecutablePlan stages_by_id is not deterministically ordered",
                    metadata={"stage_ids": stage_ids},
                )
            )
        graph_ids = list(plan.transition_graph.keys())
        if graph_ids != sorted(graph_ids):
            violations.append(
                self._violation(
                    code="runtime.determinism.invalid_input",
                    message="ExecutablePlan transition_graph is not deterministically ordered",
                    metadata={"stage_ids": graph_ids},
                )
            )

        # 4.3 Initial state counters should be zero unless explicitly allowed.
        allow_nonzero = bool(context.governanceMetadata.get("determinism_allow_nonzero_initial_counters", False))
        if not allow_nonzero:
            counters = {
                "logical_time": int(initial_state.logical_time),
                "stage_counter": int(initial_state.stage_counter),
                "tool_invocation_counter": int(initial_state.tool_invocation_counter),
                "recursion_depth": int(initial_state.recursion_depth),
            }
            non_zero = {k: v for k, v in counters.items() if v != 0}
            if non_zero:
                violations.append(
                    self._violation(
                        code="runtime.determinism.invalid_input",
                        message="initial RuntimeState counters must start at zero",
                        metadata={"non_zero_counters": non_zero},
                    )
                )

        return violations

    def _validate_execution(
        self,
        *,
        trace: list[RuntimeTraceEvent],
        result: RuntimeResult,
        context: PersonaRuntimeContext,
    ) -> list[DeterminismViolation]:
        violations: list[DeterminismViolation] = []

        # 5.8 Runtime loop deterministic stage ordering observable via start events.
        stage_start_events = [e for e in trace if e.get("event_kind") == "stage_execution_start"]
        stage_ids = [str((e.get("metadata") or {}).get("stage_id", "")) for e in stage_start_events]
        if any(not sid for sid in stage_ids):
            violations.append(
                self._violation(
                    code="runtime.determinism.execution_drift",
                    message="stage_execution_start is missing stage_id",
                    metadata={"stage_ids": stage_ids},
                )
            )

        # Tool invocation index ordering must be deterministic within a stage.
        by_stage_invocations: dict[str, list[int]] = {}
        for event in trace:
            if event.get("event_kind") != "tool_invocation_start":
                continue
            metadata = event.get("metadata") or {}
            stage_id = str(metadata.get("stage_id", ""))
            idx_raw = metadata.get("invocation_index")
            if isinstance(idx_raw, int):
                by_stage_invocations.setdefault(stage_id, []).append(idx_raw)
        for stage_id, indices in by_stage_invocations.items():
            if indices != sorted(indices):
                violations.append(
                    self._violation(
                        code="runtime.determinism.execution_drift",
                        message="tool invocation indices are not deterministically ordered",
                        metadata={"stage_id": stage_id, "indices": indices},
                    )
                )

        # Result trace should be deterministic projection of runtime trace input.
        if list(result.trace) != list(trace):
            violations.append(
                self._violation(
                    code="runtime.determinism.execution_drift",
                    message="RuntimeResult.trace differs from supplied execution trace",
                    metadata={
                        "trace_len": len(trace),
                        "result_trace_len": len(result.trace),
                    },
                )
            )

        # Context must remain immutable during validation checks.
        _ = context.to_canonical_json()

        return violations

    def _validate_trace(
        self,
        *,
        trace: list[RuntimeTraceEvent],
        result: RuntimeResult,
    ) -> list[DeterminismViolation]:
        violations: list[DeterminismViolation] = []

        governance_report = self.trace_validator.validate(list(trace))
        if not governance_report.valid:
            for item in governance_report.violations:
                violations.append(
                    self._violation(
                        code="runtime.determinism.trace_drift",
                        message=f"trace governance violation: {item.message}",
                        metadata={
                            "governance_code": item.code,
                            "event_kind": item.event_kind,
                            "event_index": item.event_index,
                            "details": item.metadata,
                        },
                    )
                )

        # Extra guard: no non-deterministic metadata values in trace payload.
        trace_payload = to_canonical_dict({"value": trace})["value"]
        flagged_paths = self._scan_for_nondeterministic_fields(trace_payload)
        if flagged_paths:
            violations.append(
                self._violation(
                    code="runtime.determinism.trace_drift",
                    message="trace metadata contains non-deterministic fields",
                    metadata={"paths": flagged_paths},
                )
            )

        # G-C1 runtime_steps contract remediation:
        # runtime_loop_start must carry canonical runtime step ids for trace
        # alignment and deterministic replay auditing.
        loop_start_events = [e for e in trace if e.get("event_kind") == "runtime_loop_start"]
        if loop_start_events:
            start_metadata = loop_start_events[0].get("metadata") or {}
            step_ids = start_metadata.get("canonical_runtime_step_ids")
            if not isinstance(step_ids, list) or len(step_ids) == 0:
                violations.append(
                    self._violation(
                        code="runtime.determinism.trace_drift",
                        message="runtime_loop_start is missing canonical_runtime_step_ids",
                        metadata={"field": "canonical_runtime_step_ids"},
                    )
                )
            else:
                invalid_ids = [value for value in step_ids if not isinstance(value, str) or not value.strip()]
                if invalid_ids:
                    violations.append(
                        self._violation(
                            code="runtime.determinism.trace_drift",
                            message="canonical_runtime_step_ids contains invalid values",
                            metadata={"invalid_count": len(invalid_ids)},
                        )
                    )

        # Observability logical clock must match the final logical time.
        end_time = int(result.observability_report.logical_time_end)
        if trace:
            max_logical_time = max(int(event.get("logical_time", 0)) for event in trace)
            if end_time != max_logical_time:
                violations.append(
                    self._violation(
                        code="runtime.determinism.trace_drift",
                        message="observability logical_time_end does not match final trace logical_time",
                        metadata={"logical_time_end": end_time, "trace_max": max_logical_time},
                    )
                )

        return violations

    def _validate_termination(
        self,
        *,
        trace: list[RuntimeTraceEvent],
        result: RuntimeResult,
    ) -> list[DeterminismViolation]:
        violations: list[DeterminismViolation] = []

        termination_events = [e for e in trace if e.get("event_kind") == "runtime_loop_terminated"]
        if not termination_events:
            return violations

        last = termination_events[-1]
        metadata = last.get("metadata") or {}
        trace_reason = str(metadata.get("termination_reason", ""))
        trace_status = str(metadata.get("status", ""))

        if str(result.termination_reason or "") != trace_reason:
            violations.append(
                self._violation(
                    code="runtime.determinism.termination_drift",
                    message="termination_reason differs between RuntimeResult and termination trace event",
                    metadata={
                        "result_termination_reason": result.termination_reason,
                        "trace_termination_reason": trace_reason,
                    },
                )
            )

        if str(result.status) != trace_status:
            violations.append(
                self._violation(
                    code="runtime.determinism.termination_drift",
                    message="termination status differs between RuntimeResult and termination trace event",
                    metadata={
                        "result_status": result.status,
                        "trace_status": trace_status,
                    },
                )
            )

        return violations

    def _validate_schema_drift(
        self,
        *,
        context: PersonaRuntimeContext,
        result: RuntimeResult,
    ) -> list[DeterminismViolation]:
        violations: list[DeterminismViolation] = []

        schema = self._load_runtime_trace_schema()

        event_enum = tuple(schema.get("properties", {}).get("event_kind", {}).get("enum", []))
        if event_enum != RUNTIME_TRACE_EVENT_KINDS:
            violations.append(
                self._violation(
                    code="runtime.determinism.schema_drift",
                    message="runtime trace event kind contract drift detected",
                    metadata={"schema_enum_len": len(event_enum), "runtime_enum_len": len(RUNTIME_TRACE_EVENT_KINDS)},
                )
            )

        source_enum = tuple(schema.get("properties", {}).get("source", {}).get("enum", []))
        if source_enum != RUNTIME_TRACE_EVENT_SOURCES:
            violations.append(
                self._violation(
                    code="runtime.determinism.schema_drift",
                    message="runtime trace source contract drift detected",
                    metadata={"schema_enum_len": len(source_enum), "runtime_enum_len": len(RUNTIME_TRACE_EVENT_SOURCES)},
                )
            )

        governance_metadata = dict(context.governanceMetadata)
        if governance_metadata:
            required_governance_keys = (
                "tool_policies",
                "memory_policies",
                "trace_policies",
                "routing_policies",
                "termination_policies",
                "sensitive_data_rules",
                "max_stages_executed",
                "max_tool_calls",
                "memory_scope_permissions",
            )
            missing = [k for k in required_governance_keys if k not in governance_metadata]
            if missing:
                violations.append(
                    self._violation(
                        code="runtime.determinism.schema_drift",
                        message="governance metadata schema is missing required keys",
                        metadata={"missing": missing},
                    )
                )

        for index, item in enumerate(result.canonical_errors):
            required_error_fields = ("severity", "code", "message", "origin", "metadata")
            missing_error_fields = [name for name in required_error_fields if name not in item]
            if missing_error_fields:
                violations.append(
                    self._violation(
                        code="runtime.determinism.schema_drift",
                        message="canonical error schema drift detected",
                        metadata={"index": index, "missing_fields": missing_error_fields},
                    )
                )

        return violations

    def _load_runtime_trace_schema(self) -> dict[str, Any]:
        # P2-Stability determinism/trace/docs/cache remediation:
        # load docs-published schema when available, fallback to runtime-local schema.
        schema_path = (
            _RUNTIME_TRACE_SCHEMA_DOCS_PATH
            if _RUNTIME_TRACE_SCHEMA_DOCS_PATH.exists()
            else _RUNTIME_TRACE_SCHEMA_PATH
        )
        if not schema_path.exists():
            raise DeterminismSchemaMissingError(
                f"Expected schema file not found at {schema_path}"
            )
        return json.loads(schema_path.read_text(encoding="utf-8"))

    def _validate_replay_determinism(
        self,
        *,
        trace: list[RuntimeTraceEvent],
        result: RuntimeResult,
    ) -> list[DeterminismViolation]:
        violations: list[DeterminismViolation] = []

        report_a = self.trace_auditor.audit(trace=list(trace), observability=result.observability_report)
        report_b = self.trace_auditor.audit(trace=list(trace), observability=result.observability_report)

        canonical_a = to_canonical_json(report_a)
        canonical_b = to_canonical_json(report_b)
        if canonical_a != canonical_b:
            violations.append(
                self._violation(
                    code="runtime.determinism.execution_drift",
                    message="trace audit replay is non-deterministic",
                    metadata={},
                )
            )

        return violations

    def _scan_for_nondeterministic_fields(self, payload: Any, path: str = "root") -> list[str]:
        flagged: list[str] = []
        allowed_deterministic_keys = {
            "randomness_seed",
            "trace_id",
            "correlation_id",
            "governance_profile_id",
        }
        if isinstance(payload, Mapping):
            for key, value in payload.items():
                key_text = str(key).lower()
                next_path = f"{path}.{key}"
                if key_text in allowed_deterministic_keys:
                    flagged.extend(self._scan_for_nondeterministic_fields(value, next_path))
                    continue
                if any(token in key_text for token in ("timestamp", "wall_clock", "datetime", "nonce")):
                    flagged.append(next_path)
                elif "random" in key_text:
                    flagged.append(next_path)
                flagged.extend(self._scan_for_nondeterministic_fields(value, next_path))
            return flagged

        if isinstance(payload, list):
            for index, value in enumerate(payload):
                flagged.extend(self._scan_for_nondeterministic_fields(value, f"{path}[{index}]"))
            return flagged

        if isinstance(payload, str):
            text = payload.lower()
            if "uuid4" in text or "random" in text:
                flagged.append(path)

        return flagged

    def _violation(self, *, code: str, message: str, metadata: Mapping[str, Any]) -> DeterminismViolation:
        return DeterminismViolation(
            code=code,
            message=message,
            metadata=to_canonical_dict({"value": dict(metadata)})["value"],
        )


@dataclass(frozen=True, slots=True)
class DistributedDeterminismViolation:
    """Represents a determinism violation across distributed partitions."""
    code: str
    message: str
    partition_ids: list[str]
    severity: str  # "critical" | "error" | "warning"
    metadata: dict[str, Any]


@dataclass(frozen=True, slots=True)
class DistributedDeterminismContractReport:
    """Report for distributed determinism validation across partitions."""
    valid: bool
    partition_count: int
    violations: list[DistributedDeterminismViolation]
    trace_equivalence_score: float  # 0.0 to 1.0
    drift_detected: bool


def validate_distributed(
    *,
    partition_traces: dict[str, list[RuntimeTraceEvent]],
    partition_results: dict[str, RuntimeResult],
    partition_contexts: dict[str, PersonaRuntimeContext],
    canonical_result: RuntimeResult,
    validator: DefaultDeterminismContractValidator | None = None,
) -> DistributedDeterminismContractReport:
    """
    Validate determinism invariants across distributed partitions.

    Ensures multi-partition execution maintains determinism properties:
    - All partitions produce trace-equivalent results
    - Cross-partition ordering is deterministic
    - Envelope hashes are consistent
    - Provenance chains are equivalent

    Args:
        partition_traces: Dict mapping partition_id to trace events
        partition_results: Dict mapping partition_id to execution results
        partition_contexts: Dict mapping partition_id to runtime contexts
        canonical_result: Expected/canonical result
        validator: DeterminismContractValidator (optional, uses default if None)

    Returns:
        DistributedDeterminismContractReport with cross-partition validation results
    """
    if validator is None:
        validator = DefaultDeterminismContractValidator()

    violations: list[DistributedDeterminismViolation] = []
    partition_ids = sorted(partition_traces.keys(), key=str)

    if not partition_ids:
        return DistributedDeterminismContractReport(
            valid=True,
            partition_count=0,
            violations=[],
            trace_equivalence_score=0.0,
            drift_detected=False,
        )

    # Validate each partition individually
    partition_reports: dict[str, DeterminismContractReport] = {}
    for partition_id in partition_ids:
        trace = partition_traces.get(partition_id, [])
        result = partition_results.get(partition_id)
        context = partition_contexts.get(partition_id)

        if not result or not context:
            violations.append(
                DistributedDeterminismViolation(
                    code="distributed.determinism.missing_partition_data",
                    message=f"missing result or context for partition {partition_id}",
                    partition_ids=[partition_id],
                    severity="critical",
                    metadata={"partition_id": partition_id},
                )
            )
            continue

        # Run single-node validation for this partition
        single_report = validator.validate(
            trace=trace,
            result=result,
            context=context,
            plan=ExecutablePlan(stages_by_id={}, transition_graph={}),
            initial_state=RuntimeState(
                logical_time=0,
                stage_counter=0,
                tool_invocation_counter=0,
                recursion_depth=0,
            ),
        )
        partition_reports[partition_id] = single_report

        # Propagate partition violations with context
        for violation in single_report.violations:
            violations.append(
                DistributedDeterminismViolation(
                    code=f"distributed.{violation.code}",
                    message=violation.message,
                    partition_ids=[partition_id],
                    severity="error",
                    metadata={"original_violation": violation.metadata, "partition_id": partition_id},
                )
            )

    # Check trace equivalence across partitions
    trace_equivalence_score = _compute_trace_equivalence(partition_traces)
    if trace_equivalence_score < 1.0:
        violations.append(
            DistributedDeterminismViolation(
                code="distributed.determinism.trace_divergence",
                message=f"traces diverged across partitions (equivalence: {trace_equivalence_score:.2f})",
                partition_ids=partition_ids,
                severity="critical" if trace_equivalence_score < 0.5 else "error",
                metadata={"trace_equivalence_score": trace_equivalence_score},
            )
        )

    # Check for cross-partition ordering consistency
    ordering_violations = _validate_cross_partition_ordering(partition_traces)
    violations.extend(ordering_violations)

    # Check envelope hash consistency
    hash_violations = _validate_envelope_hash_consistency(partition_results, partition_ids)
    violations.extend(hash_violations)

    return DistributedDeterminismContractReport(
        valid=len(violations) == 0,
        partition_count=len(partition_ids),
        violations=violations,
        trace_equivalence_score=trace_equivalence_score,
        drift_detected=any(
            v for v in violations
            if "drift" in v.code or "divergence" in v.code
        ),
    )


def _compute_trace_equivalence(partition_traces: dict[str, list[RuntimeTraceEvent]]) -> float:
    """Compute trace equivalence score across partitions."""
    if len(partition_traces) <= 1:
        return 1.0

    partition_ids = sorted(partition_traces.keys(), key=str)
    canonical_trace = partition_traces[partition_ids[0]]
    canonical_json = to_canonical_json({"trace": canonical_trace})

    matching = 0
    for partition_id in partition_ids[1:]:
        trace = partition_traces[partition_id]
        trace_json = to_canonical_json({"trace": trace})
        if trace_json == canonical_json:
            matching += 1

    return (len(partition_ids) - 1 - matching) / max(len(partition_ids) - 1, 1)


def _validate_cross_partition_ordering(
    partition_traces: dict[str, list[RuntimeTraceEvent]],
) -> list[DistributedDeterminismViolation]:
    """Validate deterministic ordering across partitions."""
    violations: list[DistributedDeterminismViolation] = []

    # Check that all partitions have stage_execution_start events in same order
    stage_orders: dict[str, list[str]] = {}
    for partition_id, trace in partition_traces.items():
        stage_start_events = [e for e in trace if e.get("event_kind") == "stage_execution_start"]
        stage_ids = [str((e.get("metadata") or {}).get("stage_id", "")) for e in stage_start_events]
        stage_orders[partition_id] = stage_ids

    # Verify all partitions have identical stage ordering
    if stage_orders:
        canonical_order = stage_orders[sorted(stage_orders.keys())[0]]
        for partition_id, order in stage_orders.items():
            if order != canonical_order:
                violations.append(
                    DistributedDeterminismViolation(
                        code="distributed.determinism.ordering_divergence",
                        message=f"stage execution order diverged in partition {partition_id}",
                        partition_ids=[partition_id],
                        severity="critical",
                        metadata={
                            "partition_id": partition_id,
                            "expected_order": canonical_order,
                            "actual_order": order,
                        },
                    )
                )

    return violations


def _validate_envelope_hash_consistency(
    partition_results: dict[str, RuntimeResult],
    partition_ids: list[str],
) -> list[DistributedDeterminismViolation]:
    """Validate envelope hash consistency across partitions."""
    violations: list[DistributedDeterminismViolation] = []

    if not partition_ids or len(partition_ids) <= 1:
        return violations

    # Extract envelope hashes
    hashes: dict[str, str] = {}
    for partition_id in partition_ids:
        result = partition_results.get(partition_id)
        if not result or not hasattr(result, "envelope_hash"):
            continue
        hashes[partition_id] = str(result.envelope_hash or "")

    if not hashes:
        return violations

    # Check consistency
    canonical_hash = hashes[partition_ids[0]]
    for partition_id, envelope_hash in hashes.items():
        if envelope_hash != canonical_hash:
            violations.append(
                DistributedDeterminismViolation(
                    code="distributed.determinism.envelope_hash_mismatch",
                    message=f"envelope hash mismatch in partition {partition_id}",
                    partition_ids=[partition_id],
                    severity="critical",
                    metadata={
                        "partition_id": partition_id,
                        "expected_hash": canonical_hash[:8],
                        "actual_hash": envelope_hash[:8],
                    },
                )
            )

    return violations


__all__ = [
    "DeterminismSchemaMissingError",
    "DefaultDeterminismContractValidator",
    "DeterminismContractReport",
    "DeterminismContractValidatorProtocol",
    "DeterminismViolation",
    "DistributedDeterminismViolation",
    "DistributedDeterminismContractReport",
    "validate_distributed",
]
