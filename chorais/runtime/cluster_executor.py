from __future__ import annotations

import copy
from dataclasses import dataclass, fields as dataclass_fields, is_dataclass
from typing import Any

from chord.ir.types import (
    BooleanIR,
    ClusterEffectiveIR,
    ClusterIR,
    ListIR,
    MapIR,
    NullIR,
    NumberIR,
    PersonaEffectiveIR,
    PersonaIR,
    StringIR,
    ValueIR,
)
from chorais.runtime.errors import (
    ClusterArbitrationError,
    ClusterExecutionError,
    ClusterRoutingError,
    context_snapshot_from_context,
)
from chorais.runtime.persona_executor import (
    PersonaExecutionError,
    PersonaExecutor,
    PersonaResult,
    PersonaSafetyError,
)
from chorais.runtime.parallel_coordinator import (
    Participant,
    ParticipantOutcome,
    ParallelCoordinator,
)


# W2-M1 (WS-2 Cognitive Orchestration Realisation, commission §2 M1-A):
# declared cognition/config carriage from registry payloads. Registry payloads
# are plain declarations; only JSON-able values are converted, and
# non-convertible values are skipped — never fabricated (commission AC-01).
# Consumers merge cognition then config, so config overrides cognition on
# collision; the carriage itself applies no override logic.
def _declared_payload_fields(payload: Any, key: str) -> dict[str, ValueIR]:
    """Convert a declared plain-mapping payload field into ValueIR fields."""
    if not isinstance(payload, dict):
        return {}
    declared = payload.get(key)
    if not isinstance(declared, dict):
        return {}
    fields: dict[str, ValueIR] = {}
    for field_name, value in declared.items():
        converted = _plain_value_to_value_ir(value)
        if converted is not None:
            fields[str(field_name)] = converted
    return fields


def _plain_value_to_value_ir(value: Any) -> ValueIR | None:
    """Convert a plain declaration value to ValueIR, or None when not convertible."""
    if isinstance(value, str):
        return StringIR(value)
    if isinstance(value, bool):
        return BooleanIR(value)
    if isinstance(value, (int, float)):
        return NumberIR(value)
    if value is None:
        return NullIR()
    if isinstance(value, list):
        items: list[ValueIR] = []
        for item in value:
            converted = _plain_value_to_value_ir(item)
            if converted is not None:
                items.append(converted)
        return ListIR(items)
    if isinstance(value, dict):
        entries: dict[str, ValueIR] = {}
        for entry_name, entry_value in value.items():
            converted = _plain_value_to_value_ir(entry_value)
            if converted is not None:
                entries[str(entry_name)] = converted
        return MapIR(entries)
    return None


# W2-M3 (WS-2 strategy and weight metadata realisation, commission M3-B/M3-C):
# render a ValueIR back to its plain declared form for attribution metadata.
# Pure function of the IR — deterministic, never invented, never normalised;
# declared numeric representations are preserved exactly (int stays int,
# float stays float).
def _value_ir_to_plain(value: ValueIR) -> Any:
    if isinstance(value, (StringIR, NumberIR, BooleanIR)):
        return value.value
    if isinstance(value, NullIR):
        return None
    if isinstance(value, ListIR):
        return [_value_ir_to_plain(item) for item in value.items]
    if isinstance(value, MapIR):
        return {str(name): _value_ir_to_plain(entry) for name, entry in value.entries.items()}
    return None


# ---------------------------------------------------------------------------
# W2-M2 (WS-2 bounded managed-path fan-out, commission M2-A/M2-B): worker
# context isolation and deterministic post-join state merge-back. Each member
# executes against an isolated fork of the execution context; the parent
# thread applies each fork's delta against that fork's own pre-dispatch
# snapshot in stable sorted-member order after the join barrier, so parent
# mutation is single-threaded and the projected results stay byte-identical
# to the sequential path. Untracked references (registries, hooks, callables,
# mapping proxies) are snapshotted by reference and protected by identity
# skips; their in-place mutation is outside merge coverage by design.
# ---------------------------------------------------------------------------


class _MissingSentinel:
    """Distinguishes an absent field/entry from a stored ``None`` value."""

    __slots__ = ()

    def __repr__(self) -> str:  # pragma: no cover - diagnostic only
        return "<missing>"


_MISSING = _MissingSentinel()


@dataclass(slots=True)
class _MemberDispatch:
    """Per-member dispatch record, prepared entirely in the parent thread."""

    key: str
    persona_ir: Any
    input_data: Any
    fork_ctx: Any
    fork_exec: Any
    baseline: Any
    fragment: list


def _object_field_map(value: Any) -> dict[str, Any] | None:
    """Return a per-field view of a tracked plain object, or ``None``."""
    if is_dataclass(value):
        return {
            spec.name: getattr(value, spec.name) for spec in dataclass_fields(value)
        }
    attributes = getattr(value, "__dict__", None)
    if attributes:
        return dict(attributes)
    return None


def _snapshot_for_merge(value: Any) -> Any:
    """Capture the mergeable state of ``value`` for post-join merge-back.

    Dicts and lists are snapshotted structurally so per-key and suffix
    deltas can be computed after the join; dataclass instances are
    snapshotted per declared field; every other value — scalars, tuples,
    mapping proxies, registries, hooks, callables, arbitrary objects — is
    stored by reference so unchanged positions are skipped by identity
    during merge-back and shared objects are never reassigned on the parent.
    """
    if isinstance(value, dict):
        return {key: _snapshot_for_merge(item) for key, item in value.items()}
    if isinstance(value, list):
        return [_snapshot_for_merge(item) for item in value]
    if isinstance(value, (str, int, float, bool, bytes, type(None))):
        return value
    if is_dataclass(value):
        return {
            spec.name: _snapshot_for_merge(getattr(value, spec.name))
            for spec in dataclass_fields(value)
        }
    return value


def _snapshot_context_state(context: Any) -> Any:
    """Snapshot an isolated fork context as that member's pre-dispatch baseline.

    The context object itself is always tracked as a node so merge-back can
    walk its fields for every context family (runtime dataclass, plain
    ``__dict__`` object, or dict).
    """
    if isinstance(context, dict):
        return {key: _snapshot_for_merge(item) for key, item in context.items()}
    if is_dataclass(context):
        return {
            spec.name: _snapshot_for_merge(getattr(context, spec.name))
            for spec in dataclass_fields(context)
        }
    attributes = getattr(context, "__dict__", None)
    if attributes:
        return {
            name: _snapshot_for_merge(item)
            for name, item in sorted(attributes.items())
        }
    return context


def _apply_merge_delta(fork_value: Any, baseline_value: Any, parent_value: Any) -> Any:
    """Apply delta(fork_value vs baseline_value) onto parent_value.

    Returns the value the parent position should hold. Parent containers are
    mutated in place; changed leaves return the fork's value for the caller
    to assign. ``fork_value is baseline_value`` (position untouched by the
    fork) and ``parent_value is fork_value`` (already shared) skip all work,
    which is what keeps shared registries, hooks and backends untouched.
    Deleted keys/fields on the fork are never propagated (no-delete rule);
    list prefixes that match the baseline are merged as suffix deltas so
    per-member appends accumulate in sequential order on the parent.
    """
    if fork_value is baseline_value:
        return parent_value
    if parent_value is fork_value:
        return parent_value

    if isinstance(fork_value, list):
        if not isinstance(parent_value, list):
            return fork_value
        baseline_list = baseline_value if isinstance(baseline_value, list) else []
        prefix = len(baseline_list)
        if len(fork_value) >= prefix and fork_value[:prefix] == baseline_list:
            parent_value.extend(fork_value[prefix:])
        else:
            parent_value[:] = fork_value
        return parent_value

    if isinstance(fork_value, dict):
        if not isinstance(parent_value, dict):
            return fork_value
        baseline_map = baseline_value if isinstance(baseline_value, dict) else {}
        for key in sorted(fork_value.keys(), key=str):
            baseline_item = baseline_map.get(key, _MISSING)
            parent_item = parent_value.get(key, _MISSING)
            merged = _apply_merge_delta(fork_value[key], baseline_item, parent_item)
            if merged is not parent_item:
                parent_value[key] = merged
        return parent_value

    if isinstance(baseline_value, dict) and not isinstance(fork_value, (dict, list)):
        # Tracked object node: the baseline recorded per-field snapshots.
        fork_fields = _object_field_map(fork_value)
        if fork_fields is None:
            return fork_value
        if is_dataclass(parent_value):
            assignable = {spec.name for spec in dataclass_fields(parent_value)}
            for name in sorted(fork_fields):
                parent_item = getattr(parent_value, name, _MISSING)
                merged = _apply_merge_delta(
                    fork_fields[name], baseline_value.get(name, _MISSING), parent_item
                )
                if merged is not parent_item and name in assignable:
                    setattr(parent_value, name, merged)
            return parent_value
        parent_attributes = getattr(parent_value, "__dict__", None)
        if parent_attributes is None:
            return fork_value
        for name in sorted(fork_fields):
            parent_item = parent_attributes.get(name, _MISSING)
            merged = _apply_merge_delta(
                fork_fields[name], baseline_value.get(name, _MISSING), parent_item
            )
            if merged is not parent_item:
                setattr(parent_value, name, merged)
        return parent_value

    return fork_value


@dataclass(slots=True)
class ClusterResult:
    output: str
    persona_results: dict[str, PersonaResult]
    arbitration_metadata: dict
    safety_violations: list
    logs: list[str]


class ClusterExecutor:
    """Orchestrates multi-persona cluster execution with default broadcast routing."""

    def __init__(self, persona_executor: PersonaExecutor) -> None:
        self._persona_executor = persona_executor

    def execute(
        self,
        cluster_ir: ClusterIR | ClusterEffectiveIR,
        input_data: Any,
        context: Any,
    ) -> ClusterResult:
        # W2-M3 M3-B/M3-D: declared-metadata admission BEFORE routing and
        # member dispatch — a rejected declaration launches zero member
        # effects (W2-M2-Q4-aligned fail-closed; no blind-retry surface).
        declared_weights = self._declared_metadata_disposition(cluster_ir, context)

        logs: list[str] = []
        safety_violations: list[str] = []

        self._initialize_context(cluster_ir, context, logs)
        routed_personas = self._route_personas(cluster_ir, context)
        if not routed_personas:
            raise ClusterRoutingError(
                "Cluster routing resolved zero personas",
                context_snapshot=context_snapshot_from_context(context),
            )
        self._emit_log(context, logs, f"cluster.routing.broadcast count={len(routed_personas)}")

        persona_results, persona_errors = self._execute_members(
            routed_personas, input_data, context, logs, safety_violations
        )

        selected_key, selected_output = self._arbitrate(persona_results)
        arbitration_metadata = {
            # Honest label (ALPHA-DEMO:2 Priority 4): the default host
            # arbitration is first non-empty output in sorted persona order —
            # not consensus and not "first success". Consensus-into-
            # arbitration wiring is forbidden without its own discipline
            # (O-R10), so the label is corrected rather than the strategy
            # upgraded.
            "strategy": "first_non_empty",
            "selected_persona": selected_key,
            "attempted_personas": sorted(routed_personas.keys()),
            "successful_personas": sorted(persona_results.keys()),
            "failed_personas": sorted(persona_errors.keys()),
        }
        # W2-M3 M3-C/M3-E: declared weight attribution, verbatim and in
        # sorted declared-key order — a pure function of the IR, so member
        # completion order can never influence the projection. Absent
        # declaration fabricates nothing (key absent, not empty).
        if declared_weights is not None:
            arbitration_metadata["declared_weights"] = declared_weights

        self._emit_log(context, logs, f"cluster.arbitration.selected persona={selected_key}")

        return ClusterResult(
            output=selected_output,
            persona_results=persona_results,
            arbitration_metadata=arbitration_metadata,
            safety_violations=safety_violations,
            logs=logs,
        )

    # ------------------------------------------------------------------
    # W2-M2: bounded parallel member fan-out (commission M2-A/M2-B/M2-C).
    # Members execute concurrently on the existing WS-4 ParallelCoordinator
    # pool (one worker per member; the pool bound is the member count — the
    # runtime fan-out ceiling is enforced upstream at the stage boundary by
    # the accepted ceiling evaluation contract and is not raised here).
    # Worker contexts are isolated forks; identity, ordering, results and
    # errors are reconstructed in the parent thread in stable sorted-member
    # order after the join barrier. No deadlines are handed to the
    # coordinator on the managed path (no invented cancellation vocabulary);
    # every participant is terminal at the join barrier.
    # ------------------------------------------------------------------

    def _execute_members(
        self,
        routed_personas: dict[str, PersonaIR | PersonaEffectiveIR],
        input_data: Any,
        context: Any,
        logs: list[str],
        safety_violations: list,
    ) -> tuple[dict[str, PersonaResult], dict[str, Exception]]:
        member_keys = sorted(routed_personas.keys())
        dispatches = [
            self._prepare_member(key, routed_personas[key], input_data, context)
            for key in member_keys
        ]
        participants = [
            Participant(
                key=f"persona:{dispatch.key}",
                authored_order=index,
                work=self._member_work(dispatch),
                deadline_s=None,
            )
            for index, dispatch in enumerate(dispatches)
        ]

        join_result = ParallelCoordinator().join(
            participants, strategy="all", deterministic=True
        )
        records = {record.key: record for record in join_result.records}
        classified = [
            self._classify_record(records.get(f"persona:{dispatch.key}"))
            for dispatch in dispatches
        ]

        abort_index: int | None = None
        abort_error: Exception | None = None
        for index, (kind, outcome) in enumerate(classified):
            if kind == "unexpected":
                abort_index = index
                abort_error = outcome.native_result
                break
            if kind == "coordinator_aborted":
                abort_index = index
                abort_error = self._coordinator_abort_error(
                    dispatches[index], outcome, context
                )
                break

        persona_results: dict[str, PersonaResult] = {}
        persona_errors: dict[str, Exception] = {}
        projected_limit = len(dispatches) if abort_index is None else abort_index + 1

        for index in range(projected_limit):
            dispatch = dispatches[index]
            kind, outcome = classified[index]
            if kind == "result":
                result = outcome.native_result
                persona_results[dispatch.key] = result
                if result.safety_violations:
                    safety_violations.extend(result.safety_violations)
            elif kind == "safety":
                exc = outcome.native_result
                persona_errors[dispatch.key] = exc
                if exc.violations:
                    safety_violations.extend(exc.violations)
            elif kind == "execution":
                persona_errors[dispatch.key] = outcome.native_result
            elif kind == "outcome_unknown":
                # Timeout/refusal projection seam (commission M2-C): a wait
                # expiring or a refusal is not evidence the external effect
                # never happened. Report outcome-unknown through the canonical
                # typed channel; never retry, never fabricate success.
                persona_errors[dispatch.key] = PersonaExecutionError(
                    f"Cluster member '{dispatch.key}' has no accepted outcome: "
                    f"participant status '{outcome.status}' (outcome-unknown, "
                    "not retried)"
                )
            # "unexpected"/"coordinator_aborted" at the cutoff member: its
            # fork state and log fragment are merged below, but the outcome
            # is not projected — the abort raise replaces the collective
            # result, matching sequential propagation semantics. Later
            # members are skipped entirely; their forks may have executed
            # concurrently, so their external effects are not attributed.
            self._apply_member_state(dispatch, context, logs)

        if abort_error is not None:
            raise abort_error
        return persona_results, persona_errors

    def _prepare_member(
        self,
        key: str,
        persona_ir: PersonaIR | PersonaEffectiveIR,
        input_data: Any,
        context: Any,
    ) -> _MemberDispatch:
        fork_ctx = self._isolate_context(context)
        self._share_memory_backend(context, fork_ctx)
        fork_exec = self._fork_persona_executor()
        # The baseline is the fork's own pre-dispatch state: each member's
        # delta is computed against what that member's fork started from, so
        # suffix-delta list merges stay correct for every member
        # independently of the members merged before it.
        return _MemberDispatch(
            key=key,
            persona_ir=persona_ir,
            input_data=input_data,
            fork_ctx=fork_ctx,
            fork_exec=fork_exec,
            baseline=_snapshot_context_state(fork_ctx),
            fragment=[],
        )

    def _isolate_context(self, context: Any) -> Any:
        """Return an isolated fork of the execution context for one worker.

        Uses the context family's own sanctioned copy semantics: ``clone()``
        where the context provides it, otherwise a deep copy for dicts,
        dataclasses and plain ``__dict__`` objects. Anything else is refused
        loudly rather than executed with a shared mutable context.
        """
        clone = getattr(context, "clone", None)
        if callable(clone):
            return clone()
        if isinstance(context, dict):
            return copy.deepcopy(context)
        if is_dataclass(context) or getattr(context, "__dict__", None):
            return copy.deepcopy(context)
        raise ClusterExecutionError(
            "Execution context cannot be safely isolated for bounded parallel fan-out",
            context_snapshot=context_snapshot_from_context(context),
        )

    def _share_memory_backend(self, parent_context: Any, fork_context: Any) -> None:
        """Re-point the fork's memory backend at the parent's shared backend.

        Context copy semantics deep-copy ``memory_context``; leaving the
        copied backend in place would split member memory writes across
        private backends. Sharing the parent's backend keeps write
        accumulation sequential-equivalent on the shared object.
        """
        fork_memory = getattr(fork_context, "memory_context", None)
        parent_memory = getattr(parent_context, "memory_context", None)
        if fork_memory is None or parent_memory is None:
            return
        fork_backend = getattr(fork_memory, "memory_backend", _MISSING)
        parent_backend = getattr(parent_memory, "memory_backend", _MISSING)
        if fork_backend is _MISSING or parent_backend is _MISSING:
            return
        if fork_backend is parent_backend:
            return
        fork_memory.memory_backend = parent_backend

    def _fork_persona_executor(self) -> Any:
        """Return a shallow executor fork sharing registries but not diagnostics."""
        fork_exec = copy.copy(self._persona_executor)
        if getattr(self._persona_executor, "compatibility_diagnostics", None) is not None:
            fork_exec.compatibility_diagnostics = []
        return fork_exec

    def _member_work(self, dispatch: _MemberDispatch):
        """Build the worker callable for one member (runs on a pool thread)."""

        def work() -> ParticipantOutcome:
            self._emit_log(
                dispatch.fork_ctx,
                dispatch.fragment,
                f"cluster.persona.execute.start persona={dispatch.key}",
            )
            try:
                result = dispatch.fork_exec.execute(
                    dispatch.persona_ir, dispatch.input_data, dispatch.fork_ctx
                )
            except PersonaSafetyError as exc:
                self._emit_log(
                    dispatch.fork_ctx,
                    dispatch.fragment,
                    f"cluster.persona.execute.safety_error persona={dispatch.key}",
                )
                return ParticipantOutcome(
                    status="failed",
                    native_result=exc,
                    metadata={"member_key": dispatch.key, "kind": "safety"},
                )
            except PersonaExecutionError as exc:
                self._emit_log(
                    dispatch.fork_ctx,
                    dispatch.fragment,
                    f"cluster.persona.execute.error persona={dispatch.key}",
                )
                return ParticipantOutcome(
                    status="failed",
                    native_result=exc,
                    metadata={"member_key": dispatch.key, "kind": "execution"},
                )
            except Exception as exc:
                # Unexpected member failure: no cluster log line (matches the
                # sequential path); the original exception object is carried
                # for propagation. BaseException escapes to the coordinator,
                # whose conversion is detected post-join by empty metadata.
                return ParticipantOutcome(
                    status="failed",
                    native_result=exc,
                    metadata={"member_key": dispatch.key, "kind": "unexpected"},
                )
            self._emit_log(
                dispatch.fork_ctx,
                dispatch.fragment,
                f"cluster.persona.execute.ok persona={dispatch.key}",
            )
            return ParticipantOutcome(
                status="succeeded",
                native_result=result,
                metadata={"member_key": dispatch.key, "kind": "result"},
            )

        return work

    def _classify_record(self, record: Any) -> tuple[str, Any]:
        """Classify a participant record for post-join projection.

        Executor-produced outcomes always carry ``metadata["kind"]``; the
        coordinator's BaseException conversion discards the work callable's
        result and returns an outcome with empty metadata plus a canonical
        error entry — empty metadata is the only reliable discriminator.
        """
        if record is None or record.outcome is None:
            return ("coordinator_aborted", None)
        outcome = record.outcome
        metadata = outcome.metadata if isinstance(outcome.metadata, dict) else {}
        kind = metadata.get("kind")
        if kind in ("result", "safety", "execution", "unexpected"):
            return (kind, outcome)
        if outcome.status in ("timeout", "abandoned", "refused"):
            return ("outcome_unknown", outcome)
        return ("coordinator_aborted", outcome)

    def _coordinator_abort_error(
        self,
        dispatch: _MemberDispatch,
        outcome: Any,
        context: Any,
    ) -> ClusterExecutionError:
        message = None
        if outcome is not None:
            for error in outcome.errors:
                candidate = (
                    error.get("message")
                    if isinstance(error, dict)
                    else getattr(error, "message", None)
                )
                if candidate:
                    message = candidate
                    break
        if not message:
            message = (
                f"Cluster member '{dispatch.key}' participant work failed "
                "without a recoverable outcome"
            )
        return ClusterExecutionError(
            message,
            context_snapshot=context_snapshot_from_context(context),
        )

    def _apply_member_state(
        self,
        dispatch: _MemberDispatch,
        context: Any,
        logs: list[str],
    ) -> None:
        """Merge one member's fork state back into the parent (parent thread)."""
        logs.extend(dispatch.fragment)
        _apply_merge_delta(dispatch.fork_ctx, dispatch.baseline, context)
        fork_diagnostics = getattr(dispatch.fork_exec, "compatibility_diagnostics", None)
        parent_diagnostics = getattr(
            self._persona_executor, "compatibility_diagnostics", None
        )
        if fork_diagnostics and parent_diagnostics is not None:
            parent_diagnostics.extend(fork_diagnostics)

    def _initialize_context(
        self,
        cluster_ir: ClusterIR | ClusterEffectiveIR,
        context: Any,
        logs: list[str],
    ) -> None:
        metadata = self._ensure_metadata(context)
        metadata["cluster"] = {
            "name": cluster_ir.name,
            "version": cluster_ir.version,
            "profile": getattr(cluster_ir, "profile", None),
        }
        metadata.setdefault("runtime", {})
        self._emit_log(context, logs, "cluster.context.initialized")

    def _route_personas(
        self,
        cluster_ir: ClusterIR | ClusterEffectiveIR,
        context: Any,
    ) -> dict[str, PersonaIR | PersonaEffectiveIR]:
        routed = self._context_persona_bindings(context)
        if routed:
            return routed

        persona_refs = self._extract_persona_refs(cluster_ir)
        if not persona_refs:
            return {}

        routed_from_registry: dict[str, PersonaIR] = {}
        hub = getattr(self._persona_executor, "registry_hub", None)
        registry = getattr(hub, "personas", None) if hub is not None else None
        if registry is None:
            raise ClusterRoutingError(
                "Persona executor does not expose persona registry",
                context_snapshot=context_snapshot_from_context(context),
            )

        for name, version in persona_refs:
            key = f"{name}@{version}"
            try:
                payload = registry.get(key)
            except Exception as exc:
                raise ClusterRoutingError(
                    f"Failed to resolve routed persona {name}@{version}: {exc}",
                    context_snapshot=context_snapshot_from_context(context),
                    underlying=exc,
                ) from exc

            # W2-M1 M1-A: declared cognition from the registry payload is
            # carried into the routed PersonaIR (was `{}`). Provider/model
            # config carriage below is unchanged; the consumer merges config
            # over cognition, so collision semantics are preserved.
            routed_from_registry[key] = PersonaIR(
                name=name,
                version=version,
                cognition=_declared_payload_fields(payload, "cognition"),
                config=self._payload_to_persona_config(payload, registry, key),
                profile="major",
            )

        return routed_from_registry

    def _extract_persona_refs(self, cluster_ir: ClusterIR | ClusterEffectiveIR) -> list[tuple[str, str]]:
        fields: dict[str, ValueIR]
        if isinstance(cluster_ir, ClusterEffectiveIR):
            fields = cluster_ir.fields
        else:
            fields = {}
            fields.update(cluster_ir.cognition)
            fields.update(cluster_ir.config)

        personas_value = fields.get("personas")
        refs: list[tuple[str, str]] = []

        # W2-M1 M1-B: the managed cluster registry payload vocabulary declares
        # its member list under `persona_ids` (e.g. clusters/*.json). Harvest
        # that declared list additively alongside the authored `personas`
        # vocabulary — the declared key is carried verbatim, never renamed.
        # Both vocabularies contribute; routing collapses duplicates by key.
        member_ids_value = fields.get("persona_ids")
        if isinstance(member_ids_value, ListIR):
            for item in member_ids_value.items:
                if isinstance(item, StringIR):
                    refs.append(self._parse_persona_ref(item.value))

        if isinstance(personas_value, ListIR):
            for item in personas_value.items:
                if isinstance(item, StringIR):
                    refs.append(self._parse_persona_ref(item.value))
            return refs

        entry_key = fields.get("key")
        entry_value = fields.get("value")
        if isinstance(entry_key, StringIR) and entry_key.value == "personas" and isinstance(entry_value, StringIR):
            refs.append(self._parse_persona_ref(entry_value.value))

        return refs

    def _parse_persona_ref(self, ref: str) -> tuple[str, str]:
        if "@" not in ref:
            raise ClusterRoutingError(
                f"Invalid persona reference '{ref}'; expected Name@Version",
            )
        name, version = ref.split("@", 1)
        if not name or not version:
            raise ClusterRoutingError(
                f"Invalid persona reference '{ref}'; expected Name@Version",
            )
        return name, version

    def _payload_to_persona_config(
        self,
        payload: dict[str, Any],
        registry: Any,
        key: str,
    ) -> dict[str, ValueIR]:
        config: dict[str, ValueIR] = {}
        mapping = None
        resolver = getattr(registry, "resolve_provider_mapping", None)
        if callable(resolver):
            mapping = resolver(key)

        provider = getattr(mapping, "provider", None)
        model = getattr(mapping, "model", None)

        values = {
            "provider": provider if isinstance(provider, str) else payload.get("provider"),
            "model": model if isinstance(model, str) else payload.get("model"),
        }
        for field, value in values.items():
            if isinstance(value, str):
                config[field] = StringIR(value)
        return config

    def _context_persona_bindings(self, context: Any) -> dict[str, PersonaIR | PersonaEffectiveIR]:
        metadata = self._ensure_metadata(context)
        persona_irs = metadata.get("persona_irs")
        if not isinstance(persona_irs, dict):
            return {}

        routed: dict[str, PersonaIR | PersonaEffectiveIR] = {}
        for key, value in persona_irs.items():
            if isinstance(key, str) and isinstance(value, (PersonaIR, PersonaEffectiveIR)):
                routed[key] = value

        return routed

    def _arbitrate(self, persona_results: dict[str, PersonaResult]) -> tuple[str, str]:
        if not persona_results:
            raise ClusterArbitrationError(
                "No successful persona outputs available for arbitration",
            )

        for persona_key in sorted(persona_results.keys()):
            result = persona_results[persona_key]
            if result.output:
                return persona_key, result.output

        raise ClusterArbitrationError("Arbitration found no non-empty persona output")

    # ------------------------------------------------------------------
    # W2-M3 M3-B/M3-C/M3-D: declared cluster metadata admission and
    # attribution. The managed cluster path supports NO declared strategy
    # vocabulary: its coordinator join ("all") and first_non_empty
    # arbitration are runtime-internal contracts, not declared strategies
    # (AC-01: declared strategy and runtime arbitration are never
    # conflated). Any declared strategy therefore fails typed at admission
    # — never silently interpreted as a different strategy, never routed
    # into the coordinator join, never allowed to alter arbitration.
    # Declared weights are inert metadata: a non-mapping declaration fails
    # typed (the member-to-weight association contract is the mapping
    # shape); a mapping declaration is carried verbatim for sorted-key
    # attribution and never normalised, redistributed, or given voting
    # authority.
    # ------------------------------------------------------------------
    def _declared_metadata_disposition(
        self,
        cluster_ir: ClusterIR | ClusterEffectiveIR,
        context: Any,
    ) -> dict[str, Any] | None:
        if isinstance(cluster_ir, ClusterEffectiveIR):
            fields: dict[str, ValueIR] = dict(cluster_ir.fields)
        else:
            fields = {}
            fields.update(cluster_ir.cognition)
            fields.update(cluster_ir.config)

        strategy_value = fields.get("strategy")
        if strategy_value is not None:
            raise ClusterRoutingError(
                "Cluster declaration declares unsupported execution strategy "
                f"{_value_ir_to_plain(strategy_value)!r}; the managed cluster "
                "path supports no declared strategy vocabulary (its coordinator "
                "join and first_non_empty arbitration are runtime-internal "
                "contracts, not declared strategies)",
                context_snapshot=context_snapshot_from_context(context),
            )

        weights_value = fields.get("weights")
        if weights_value is None:
            return None
        if not isinstance(weights_value, MapIR):
            raise ClusterRoutingError(
                "Cluster declaration declares malformed weights: expected a "
                "mapping of declared member weights, got "
                f"{type(weights_value).__name__}",
                context_snapshot=context_snapshot_from_context(context),
            )
        declared: dict[str, Any] = {}
        for entry_name in sorted(weights_value.entries.keys()):
            declared[str(entry_name)] = _value_ir_to_plain(weights_value.entries[entry_name])
        return declared

    def _ensure_metadata(self, context: Any) -> dict[str, Any]:
        if isinstance(context, dict):
            metadata = context.setdefault("metadata", {})
            if isinstance(metadata, dict):
                return metadata
            raise ClusterExecutionError(
                "Execution context metadata must be a dictionary",
                context_snapshot=context_snapshot_from_context(context),
            )

        metadata = getattr(context, "metadata", None)
        if metadata is None:
            setattr(context, "metadata", {})
            metadata = getattr(context, "metadata")

        if not isinstance(metadata, dict):
            raise ClusterExecutionError(
                "Execution context metadata must be a dictionary",
                context_snapshot=context_snapshot_from_context(context),
            )
        return metadata

    def _emit_log(self, context: Any, logs: list[str], message: str) -> None:
        logs.append(message)
        log_func = getattr(context, "log", None)
        if callable(log_func):
            log_func(level="INFO", message=message, source="ClusterExecutor", category="cluster")


__all__ = [
    "ClusterArbitrationError",
    "ClusterExecutionError",
    "ClusterExecutor",
    "ClusterResult",
    "ClusterRoutingError",
]
