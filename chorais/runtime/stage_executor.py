from __future__ import annotations

import ast as _python_ast
import re
from dataclasses import dataclass, field
from string import Formatter
from typing import Any, Callable, Mapping, Protocol

from chord.ir.filter_registry import (
    FilterNotFoundError,
    FilterRegistry,
    FilterRegexError,
    FilterRegexGroupError,
    FilterTypeError,
)

# WS5-A (AUTHORITY-CHORAIS-MVP-ER-01-WS5-A-PERSONA-EXECUTION-REALISATION-01):
# the persona IR shape is owned by the chord.ir layer; importing it follows
# the established chord.ir -> chorais.runtime direction. The reserved
# authored-persona carriage key is imported lazily in _execute_persona_stage:
# chord.ir.effective_builder itself imports chorais.runtime.deterministic_merge,
# so a module-level import here would close an initialisation cycle when the
# chord bootstrap chain imports chord.ir before chorais.runtime has loaded.
from chord.ir.types import PersonaIR

from .error_registry import classify_recoverability
from .errors import PersonaExecutionError, PersonaProviderError, PersonaSafetyError
from .executable_plan import ExecutableTransition, PredicateIR, StagePolicy, ToolPolicy
from .memory_adapter import MemoryAdapterProtocol
from .memory_governance import DefaultMemoryGovernanceEnforcer, MemoryGovernanceEnforcerProtocol
from .parallel_coordinator import (
    JoinResult,
    Participant,
    ParticipantOutcome,
    ParallelCoordinator,
    StrategyError,
    assert_quorum_attainable,
    merge_participant_events,
    parse_strategy,
    resolve_join_deadlines,
)
from .predicate_evaluator import PredicateEvaluatorProtocol
from .tool_invoker import ToolInvokerProtocol
from .runtime_classes import (
    CanonicalError,
    ExecutablePlan,
    ExecutableStage,
    PersonaRuntimeContext,
    RuntimeState,
    RuntimeTraceEvent,
    RuntimeTraceEventSource,
    StageResult,
    ToolInvocationRequest,
    ToolInvocationResult,
    canonical_error,
    canonical_payload,
    sort_runtime_trace_events,
    to_canonical_dict,
)
from .structured_consumption import parse_leading_json


# WS-4 L-JOIN: a parallel block stage stashes its join evidence under this
# stage_locals key; ``execute`` pops it into the ``stage_end`` event metadata.
# No new trace event kind is introduced — ``RuntimeTraceEventKind`` is a frozen
# vocabulary and widening it would be a pinned-file vocabulary change.
WS4_JOIN_EVIDENCE_KEY = "__ws4_join_evidence__"

# WS5-A: a persona stage stashes its authored-persona execution provenance
# under this stage_locals key; ``execute`` pops it into the ``stage_end``
# event metadata. Same precedent as the WS-4 join-evidence key above — the
# frozen trace-event vocabulary is unchanged (no new event kind).
WS5A_PERSONA_PROVENANCE_KEY = "__ws5a_persona_provenance__"

# WS5-A Phase P2: authored IO-schema type tokens accepted by the
# materialisation bridge, mapped onto the IOValidator's accepted type
# vocabulary (cognition/prompt_builder/persona.py ``_TYPE_INTERPRETATIONS``
# — the same accepted token set). Unknown tokens pass through verbatim so
# IOValidator raises its own loud ``SchemaViolation`` when the field is
# present; ``list<X>`` element constraints are declarative-only (recorded
# as a note, never enforced at this boundary).
WS5A_IO_SCHEMA_TYPE_TOKENS: dict[str, str] = {
    "string": "string",
    "float": "number",
    "number": "number",
    "int": "integer",
    "integer": "integer",
    "boolean": "boolean",
    "bool": "boolean",
    "object": "object",
    "null": "null",
    "list": "array",
}


class _WS5APersonaDispatchContext:
    """WS5-A canonical persona-dispatch context carrier.

    The existing PersonaExecutor consumes object execution contexts through
    two ``metadata`` surfaces: provider/model selection and overrides
    (``_context_override``) and the X.9 provider-admission envelope under
    ``metadata["governanceMetadata"]``
    (``_build_admission_persona_provider_metadata``). The canonical
    PersonaRuntimeContext carries governance as a top-level attribute, not
    under ``metadata``, so the bridge presents this wrapper: the two
    contract surfaces are composed bridge-side from canonical sources and
    every other attribute read delegates to the wrapped context. No second
    governance mechanism is introduced — the envelope is consumed by the
    existing admission gate.
    """

    def __init__(self, inner: Any, metadata: dict[str, Any]) -> None:
        object.__setattr__(self, "_ws5a_inner", inner)
        object.__setattr__(self, "metadata", metadata)

    def __getattr__(self, name: str) -> Any:
        return getattr(object.__getattribute__(self, "_ws5a_inner"), name)


# WS3-A (commission AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-BINDING-REALISATION-01):
# authored interpolation markers in invocation arguments and prompt templates
# are references requiring resolution through the ratified five-root
# vocabulary (AD-1). Unresolved references fail loudly before the dependent
# operation executes (AD-2 / C-8a); they never serialise as literal marker
# text. MVP-GOV1-01: binding-source eligibility is checked against the
# existing governance metadata — no competing governance authority is
# introduced.
WS3A_MARKER_RE = re.compile(r"\$\{([^{}]*)\}|\{\{([^{}]*)\}\}")
WS3A_BINDING_ROOTS = frozenset({"inputs", "stages", "joins", "memory", "error"})
# Vocabulary-only roots (historical). ``joins`` became operational under
# WS3-B and ``memory`` became operational under WS3-D, so the set is now
# empty. The constant is retained as an accepted WS3-A surface; the memory
# routing lives in ``_ws3a_resolve_reference`` (WS3-D2).
WS3A_VOCABULARY_ONLY_ROOTS = frozenset()
# B-G-1: reserved runtime keys are never author-accessible through
# author-facing bindings, regardless of governance posture.
WS3A_RESERVED_KEYS = frozenset(
    {
        "_policy_state",
        "__last_error__",
        "__memory_ops__",
        "__binding_error__",
        "__tool_call_count__",
        "__ws4_join_evidence__",
        "__ws3b_join_results__",
    }
)

# WS3-B (commission AUTHORITY-CHORAIS-MVP-ER-01-WS3-B-JOIN-RESULT-BINDING-
# REALISATION-01): completed parallel joins record their eligible result
# population under this reserved accumulated-outputs key, keyed by authored
# join identity. Eligibility derives exclusively from coordinator join
# evidence (``merge_order`` / ``decision.winner``) — never from scanning
# accumulated runtime outputs (B-2). The key is reserved: author-facing
# bindings cannot address it; only the ``joins.`` root consumes it.
WS3B_JOIN_RESULTS_KEY = "__ws3b_join_results__"
# Author-facing ``joins.`` result categories (commission §3). The raw join
# record itself is never exposed: no arbitrary runtime-state object becomes
# author-visible merely because it is present internally.
WS3B_JOIN_CATEGORIES = frozenset({"winner", "selected", "participants", "evidence"})
# Plan-stage identity prefix produced by Chord lowering (RC-WS3A-1): authored
# node identity ``X`` lowers to plan stage id ``stage_X``.
WS3B_PLAN_STAGE_PREFIX = "stage_"

# ---------------------------------------------------------------------------
# WS3-D (commission AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-
# AND-OUTPUT-REALISATION-01): governed ``memory.`` root resolution through
# the unchanged WS3-A binding contract, and the absence semantics consumed
# by the ``default``/``exists`` filters (RC-WS3C-1). An authorised-but-
# missing memory value is represented internally by the sentinel below so
# WS3-C filter chains can distinguish absence (commission §8.1) from an
# explicit null value, an empty string/collection, a governance refusal and
# an operational failure. The sentinel never escapes the executor: filter
# chains intercept it in ``_ws3c_apply_chain`` and whole-marker carriage
# normalises it to ``None``.
# ---------------------------------------------------------------------------

@dataclass(frozen=True, slots=True)
class _WS3DMissingValue:
    """Internal marker for an authorised-but-missing memory value.

    Distinct from ``None`` (an explicit null value stored in memory) and
    from any refusal or failure (which propagate as canonical errors and
    are never converted into a value — WS3-D §8.4 safety rule).
    """


_WS3D_MISSING = _WS3DMissingValue()

# ---------------------------------------------------------------------------
# WS3-C (commission AUTHORITY-CHORAIS-MVP-ER-01-WS3-C-INTERPOLATOR-
# REALISATION-01): runtime interpolation-filter consumption. Marker content
# is parsed into (reference path, ordered filter chain) mirroring the
# accepted builder contract (``chord/ir/builder.py::
# _parse_interpolation_content``): top-level pipe split, ``name``/
# ``name(args)`` filter segments, scalar literal arguments. The path
# resolves through the unchanged WS3-A contract; the chain applies via
# FilterRegistry builtins in authored left-to-right order AFTER successful
# resolution. The legacy colon form consumes its format segment(s) as a
# filter chain with the same semantics the effective builder already applies
# at compile time (opening record §3.3). No second resolver and no new
# transformation vocabulary is introduced.
# ---------------------------------------------------------------------------

# Deterministic registry instance seeded with the FilterRegistry builtins
# (same names, same argument convention, same left-to-right order as the
# compile-time contract). Stdlib-only module; import verified non-circular
# at the WS3-C opening gate.
_WS3C_FILTER_REGISTRY = FilterRegistry()

# WS3-D (RC-WS3C-1): ``default`` and ``exists`` are registered in the
# runtime FilterRegistry alongside the builtins. In the runtime chain they
# are almost always intercepted in ``_ws3c_apply_chain`` while the resolved
# value is the WS3-D absence sentinel (a missing memory value); the
# functions below define the non-absent (present-value) contract:
# ``default`` keeps a present value unchanged (null and empty are present
# values and are never silently replaced — ABS-02/03/04) and ``exists``
# reports True for any value that reached the chain. Governance refusals
# and operational failures never reach the chain at all — they propagate
# as canonical errors — so a refusal can never become a successful default
# value (WS3-D §8.4).


def _ws3d_filter_default(value: Any, fallback: Any) -> Any:
    """Present-value contract for ``default``: keep the resolved value."""
    return value


def _ws3d_filter_exists(value: Any) -> bool:
    """Present-value contract for ``exists``: the value exists."""
    return True


_WS3C_FILTER_REGISTRY.register("default", _ws3d_filter_default)
_WS3C_FILTER_REGISTRY.register("exists", _ws3d_filter_exists)

# Accepted authored filter-call grammar: ``name`` or ``name(args)``
# (mirrors ``chord/ir/builder.py::_parse_filter_call_ir``).
WS3C_FILTER_CALL_RE = re.compile(r"^([A-Za-z_][A-Za-z0-9_]*)\s*(?:\((.*)\))?$")


class _WS3CInvalidFilterExpression(Exception):
    """An authored filter segment matches neither accepted call grammar."""

    def __init__(self, segment: str) -> None:
        super().__init__(segment)
        self.segment = segment


def _ws3c_split_top_level(text: str, delimiter: str) -> list[str]:
    """Split on ``delimiter`` outside quotes and parentheses.

    Byte-mirrors ``chord/ir/builder.py::_split_top_level``: quoted regions
    (with backslash escapes) and parenthesised depth are respected so filter
    arguments containing the delimiter survive intact.
    """
    chunks: list[str] = []
    current: list[str] = []
    depth = 0
    quote: str | None = None
    escape_next = False
    for char in text:
        if escape_next:
            current.append(char)
            escape_next = False
            continue
        if quote is not None:
            if char == "\\":
                current.append(char)
                escape_next = True
                continue
            if char == quote:
                quote = None
            current.append(char)
            continue
        if char in ('"', "'"):
            quote = char
            current.append(char)
            continue
        if char == "(":
            depth += 1
            current.append(char)
            continue
        if char == ")":
            depth = max(0, depth - 1)
            current.append(char)
            continue
        if depth == 0 and char == delimiter:
            chunks.append("".join(current))
            current = []
            continue
        current.append(char)
    chunks.append("".join(current))
    return chunks


def _ws3c_parse_filter_argument(argument: str) -> object:
    """Parse one authored filter argument to a primitive value.

    Mirrors ``chord/ir/builder.py::_parse_filter_argument_ir``: quoted
    literal (``ast.literal_eval`` with stripped-quote fallback),
    ``true``/``false``/``null``, int/float (dot → float), bare-word string
    fallback.
    """
    if len(argument) >= 2 and argument[0] == argument[-1] and argument[0] in ('"', "'"):
        try:
            value = _python_ast.literal_eval(argument)
        except (ValueError, SyntaxError):
            return argument[1:-1]
        if isinstance(value, str):
            return value
        return argument[1:-1]
    lowered = argument.lower()
    if lowered == "true":
        return True
    if lowered == "false":
        return False
    if lowered == "null":
        return None
    try:
        if "." in argument:
            return float(argument)
        return int(argument)
    except ValueError:
        return argument


def _ws3c_parse_filter_call(segment: str) -> tuple[str, tuple[object, ...]]:
    """Parse one authored filter segment to ``(name, args)``."""
    match = WS3C_FILTER_CALL_RE.match(segment)
    if match is None:
        raise _WS3CInvalidFilterExpression(segment)
    name = match.group(1)
    raw_args = match.group(2)
    if raw_args is None or not raw_args.strip():
        return name, ()
    args = tuple(
        _ws3c_parse_filter_argument(arg.strip())
        for arg in _ws3c_split_top_level(raw_args, ",")
        if arg.strip()
    )
    return name, args


def _ws3c_parse_marker_content(
    content: str,
) -> tuple[str, list[tuple[str, tuple[object, ...]]]]:
    """Parse marker content into ``(reference path, ordered filter chain)``.

    Mirrors the accepted builder contract: top-level ``|`` split with pipe
    precedence, each later segment a ``name``/``name(args)`` filter call. A
    colon suffix in the base segment consumes its format segment(s) as
    additional filter calls in authored order (suffix chain first, then pipe
    filters — the effective builder's legacy-format handling). Raises
    ``_WS3CInvalidFilterExpression`` for a segment matching neither grammar.
    """
    segments = _ws3c_split_top_level(content, "|")
    base = segments[0].strip() if segments else ""
    chain: list[tuple[str, tuple[object, ...]]] = []
    if ":" in base:
        path, suffix = base.split(":", 1)
        for spec in _ws3c_split_top_level(suffix, "|"):
            spec = spec.strip()
            if spec:
                chain.append(_ws3c_parse_filter_call(spec))
    else:
        path = base
    for segment in segments[1:]:
        segment = segment.strip()
        if segment:
            chain.append(_ws3c_parse_filter_call(segment))
    return path.strip(), chain


class StageExecutor(Protocol):
    def execute(
        self,
        context: PersonaRuntimeContext,
        plan: ExecutablePlan,
        state: RuntimeState,
        stage_id: str,
    ) -> StageResult:
        ...


@dataclass(slots=True)
class DefaultStageExecutor:
    tool_invoker: ToolInvokerProtocol
    memory_adapter: MemoryAdapterProtocol
    predicate_evaluator: PredicateEvaluatorProtocol
    memory_governance: MemoryGovernanceEnforcerProtocol = field(default_factory=DefaultMemoryGovernanceEnforcer)
    # WS5-A: optional persona execution machinery injection (PRM-D1 structural
    # disposition). When unset, a default PersonaExecutor over an empty
    # ProviderRegistry is constructed lazily; adapter lookup then fails loudly
    # rather than silently substituting a provider.
    persona_executor: Any | None = None

    def execute(
        self,
        context: PersonaRuntimeContext,
        plan: ExecutablePlan,
        state: RuntimeState,
        stage_id: str,
    ) -> StageResult:
        stage = plan.stages_by_id.get(stage_id)
        if stage is None:
            return self._result_from_error(
                state=state,
                stage_id=stage_id,
                error=canonical_error(
                    code="runtime.stage.unknown_stage",
                    message=f"Stage {stage_id!r} does not exist in the executable plan",
                    origin="stage_executor",
                    metadata={"stage_id": stage_id},
                ),
            )

        state.current_stage_id = stage_id
        state.stage_counter += 1
        state.memory_deltas.setdefault(stage_id, [])

        stage_limit_error = self._validate_max_stage_count(context, state, stage_id)
        if stage_limit_error is not None:
            return self._result_from_error(state, stage_id, stage_limit_error)

        circuit_breaker_error = self._validate_circuit_breaker(plan, state, stage_id)
        if circuit_breaker_error is not None:
            return self._result_from_error(state, stage_id, circuit_breaker_error)

        state.stage_locals = {"__tool_call_count__": 0}

        events: list[RuntimeTraceEvent] = []
        self._emit_event(
            state,
            events,
            event_kind="stage_start",
            source="stage_executor",
            stage_id=stage_id,
            metadata={"stage_type": stage.stage_type},
        )

        max_retries = self._max_retries_for_stage(plan, stage_id)
        retry_attempt = 0
        body_events: list[RuntimeTraceEvent] = []
        while True:
            state.stage_locals = {"__tool_call_count__": 0}
            try:
                result = self._execute_stage(context, plan, state, stage)
            except Exception as exc:
                error = canonical_error(
                    code="runtime.stage.unexpected_exception",
                    message=str(exc) or exc.__class__.__name__,
                    origin="stage_executor",
                    metadata={
                        "exception_type": exc.__class__.__name__,
                        "stage_id": stage_id,
                        "retry_attempt": retry_attempt,
                    },
                )
                retry_events: list[RuntimeTraceEvent] = []
                self._emit_error(retry_events, state, stage_id, error)
                result = StageResult(status="error", errors=[error], events=retry_events)

            body_events.extend(result.events)
            if self._should_retry(result, retry_attempt, max_retries):
                retry_attempt += 1
                self._emit_event(
                    state,
                    body_events,
                    event_kind="error_handled",
                    source="stage_executor",
                    stage_id=stage_id,
                    metadata={
                        "retry_attempt": retry_attempt,
                        "max_retries": max_retries,
                    },
                )
                continue
            break

        self._record_circuit_breaker_outcome(plan, state, stage_id, result)

        if result.outputs:
            state.accumulated_outputs[stage_id] = canonical_payload(result.outputs)
        if result.errors:
            state.accumulated_outputs["__last_error__"] = result.errors[-1]

        stage_end_metadata: dict[str, Any] = {"status": result.status}
        join_evidence = state.stage_locals.pop(WS4_JOIN_EVIDENCE_KEY, None)
        if join_evidence is not None:
            stage_end_metadata["join_evidence"] = join_evidence
        persona_provenance = state.stage_locals.pop(WS5A_PERSONA_PROVENANCE_KEY, None)
        if persona_provenance is not None:
            stage_end_metadata["persona_provenance"] = persona_provenance
        self._emit_event(
            state,
            events,
            event_kind="stage_end",
            source="stage_executor",
            stage_id=stage_id,
            metadata=stage_end_metadata,
        )

        result.events = sort_runtime_trace_events([*body_events, *events])
        state.stage_locals = {}
        return result

    def _execute_stage(
        self,
        context: PersonaRuntimeContext,
        plan: ExecutablePlan,
        state: RuntimeState,
        stage: ExecutableStage,
    ) -> StageResult:
        # WS-4 L-FANOUT-I (D2 §5): a materialised parallel block stage carries
        # its block invocations exclusively in ``parallel_invocations``.
        # Interception precedes kind dispatch so an unanchored parallel stage
        # (e.g. one that would otherwise silently succeed through the
        # declarative custom-stage walk) is routed to the parallel executor
        # rather than having its authored coordination semantics discarded.
        config_probe = stage.config if isinstance(stage.config, Mapping) else {}
        parallel_invocations = config_probe.get("parallel_invocations")
        # NB: ExecutableStage deep-freezes payload lists into tuples, so the
        # check must accept both list and tuple shapes.
        if isinstance(parallel_invocations, (list, tuple)) and parallel_invocations:
            return self._execute_parallel_block_stage(context, plan, state, stage)

        stage_type = stage.stage_type
        if stage_type == "prompt":
            return self._execute_prompt_stage(context, plan, state, stage)
        if stage_type == "tool":
            return self._execute_tool_stage(context, plan, state, stage)
        if stage_type == "decision":
            return self._execute_decision_stage(context, plan, state, stage)
        if stage_type == "composite":
            return self._execute_composite_stage(context, plan, state, stage)
        if stage_type == "terminal":
            return self._execute_terminal_stage(context, plan, state, stage)
        if stage_type == "error":
            return self._execute_error_stage(context, plan, state, stage)
        if stage_type == "custom":
            return self._execute_custom_stage(stage)
        if stage_type == "persona":
            return self._execute_persona_stage(context, plan, state, stage)

        error = canonical_error(
            code="runtime.stage.unsupported_stage_type",
            message=f"Unsupported stage type {stage_type!r}",
            origin="stage_executor",
            metadata={"stage_id": stage.stage_id, "stage_type": stage_type},
        )
        return StageResult(status="error", errors=[error])

    def _execute_custom_stage(self, stage: ExecutableStage) -> StageResult:
        """Walk a declarative custom stage; fail loudly on executable invocations.

        EBC-1A/1F (WS-1): a custom stage whose config carries non-empty
        ``invocations`` declares executable behaviour that the bootstrap loop
        does not live-execute.  Silent success would discard authored execution
        semantics, so the stage must emit a loud typed diagnostic instead.
        Genuinely declarative custom stages (no invocations) remain successful.
        Loudness keys on invocation presence, never on ``stage_kind`` alone.
        """
        config = stage.config if isinstance(stage.config, Mapping) else {}
        invocations = config.get("invocations") or []
        if invocations:
            return StageResult(
                status="error",
                errors=[
                    canonical_error(
                        code="runtime.stage.invocations_unexecuted",
                        message=(
                            f"Custom stage {stage.stage_id!r} declares "
                            f"{len(invocations)} invocation(s) that the runtime "
                            "does not execute; authored execution semantics are "
                            "not silently discarded"
                        ),
                        origin="stage_executor",
                        metadata={
                            "stage_id": stage.stage_id,
                            "invocation_count": len(invocations),
                        },
                    )
                ],
            )
        return StageResult(status="success")

    def _execute_persona_stage(
        self,
        context: PersonaRuntimeContext,
        plan: ExecutablePlan,
        state: RuntimeState,
        stage: ExecutableStage,
    ) -> StageResult:
        """WS5-A: dispatch a Chord-authored persona stage to the existing
        PersonaExecutor.

        Option A bounded delegation (scoping determination §2): the canonical
        runtime carries the authored persona — attached at lowering as the
        reserved ``__ws5a_authored_persona__`` carriage argument — to the
        existing persona execution machinery. No second persona engine,
        binding resolver or governance mechanism is introduced. WS5-B
        (certified-surface disposition §3.2, surface 2): Level-I parallel
        persona participants reuse this SAME dispatch boundary through
        ``_parallel_persona_work``; non-tool, non-persona parallel rows
        retain their loud failure (EBC-1A).
        """
        # First-use import: see the module-head note — a module-level import
        # of the carriage key would close the effective_builder initialisation
        # cycle (effective_builder -> chorais.runtime -> stage_executor).
        from chord.ir.effective_builder import (
            WS5A_AUTHORED_PERSONA_ARGUMENT_KEY,
        )

        config = stage.config if isinstance(stage.config, Mapping) else {}
        invocations = config.get("invocations") or []
        persona_rows: list[Mapping[str, Any]] = []
        unexecuted_kinds: list[str] = []
        for invocation in invocations:
            if not isinstance(invocation, Mapping):
                unexecuted_kinds.append("unstructured")
                continue
            kind = str(invocation.get("kind") or "")
            if kind != "persona":
                # EBC-1A (WS-1): non-persona rows inside a persona-anchored
                # stage declare executable behaviour the persona dispatcher
                # does not run. Loud refusal before any execution; no silent
                # skip discarding authored execution semantics.
                unexecuted_kinds.append(kind or "untyped")
                continue
            persona_rows.append(invocation)
        if unexecuted_kinds:
            return StageResult(
                status="error",
                errors=[
                    canonical_error(
                        code="runtime.stage.invocations_unexecuted",
                        message=(
                            f"Persona stage {stage.stage_id!r} declares "
                            f"{len(unexecuted_kinds)} non-persona invocation(s) "
                            f"of kind(s) {sorted(set(unexecuted_kinds))} that "
                            "the runtime does not execute; authored execution "
                            "semantics are not silently discarded"
                        ),
                        origin="stage_executor",
                        metadata={
                            "stage_id": stage.stage_id,
                            "invocation_count": len(unexecuted_kinds),
                            "invocation_kinds": sorted(set(unexecuted_kinds)),
                        },
                    )
                ],
            )
        if len(persona_rows) != 1:
            return StageResult(
                status="error",
                errors=[
                    canonical_error(
                        code="runtime.stage.persona_invocation_ambiguous",
                        message=(
                            f"Persona stage {stage.stage_id!r} must declare "
                            f"exactly one persona invocation; found "
                            f"{len(persona_rows)}"
                        ),
                        origin="stage_executor",
                        metadata={
                            "stage_id": stage.stage_id,
                            "persona_row_count": len(persona_rows),
                        },
                    )
                ],
            )
        row = persona_rows[0]
        arguments = dict(row.get("arguments") or {})
        carriage = arguments.pop(WS5A_AUTHORED_PERSONA_ARGUMENT_KEY, None)
        if carriage is None:
            return StageResult(
                status="error",
                errors=[
                    canonical_error(
                        code="runtime.stage.authored_persona_missing",
                        message=(
                            f"Persona stage {stage.stage_id!r} carries no "
                            f"authored persona carriage argument "
                            f"({WS5A_AUTHORED_PERSONA_ARGUMENT_KEY!r}); "
                            "authored identity is not silently replaced by a "
                            "synthetic default persona"
                        ),
                        origin="stage_executor",
                        metadata={
                            "stage_id": stage.stage_id,
                            "carriage_key": WS5A_AUTHORED_PERSONA_ARGUMENT_KEY,
                        },
                    )
                ],
            )
        carriage_type = type(carriage).__name__ if carriage is not None else "None"
        if not isinstance(carriage, Mapping):
            carriage = None
        name = str(carriage.get("name") or "") if carriage else ""
        version = str(carriage.get("version") or "") if carriage else ""
        if not name or not version:
            return StageResult(
                status="error",
                errors=[
                    canonical_error(
                        code="runtime.stage.authored_persona_invalid",
                        message=(
                            f"Persona stage {stage.stage_id!r} carries an "
                            "authored persona carriage argument without "
                            "non-empty string name and version"
                        ),
                        origin="stage_executor",
                        metadata={
                            "stage_id": stage.stage_id,
                            "carriage_key": WS5A_AUTHORED_PERSONA_ARGUMENT_KEY,
                            "carriage_type": carriage_type,
                        },
                    )
                ],
            )

        # P2 carriage fidelity (PA-03): the lowering carriage carries the
        # authored cognition/config maps. Absent entries mean an empty
        # authored map (D2-era minimal carriage); present-but-non-mapping
        # entries are an internal carriage inconsistency and fail loudly.
        carriage_cognition = carriage.get("cognition")
        carriage_config = carriage.get("config")
        if (carriage_cognition is not None and not isinstance(carriage_cognition, Mapping)) or (
            carriage_config is not None and not isinstance(carriage_config, Mapping)
        ):
            return StageResult(
                status="error",
                errors=[
                    canonical_error(
                        code="runtime.stage.authored_persona_carriage_invalid",
                        message=(
                            f"Persona stage {stage.stage_id!r} carries an "
                            "authored persona carriage argument whose "
                            "cognition/config entries are not mappings"
                        ),
                        origin="stage_executor",
                        metadata={
                            "stage_id": stage.stage_id,
                            "carriage_key": WS5A_AUTHORED_PERSONA_ARGUMENT_KEY,
                            "cognition_type": type(carriage_cognition).__name__,
                            "config_type": type(carriage_config).__name__,
                        },
                    )
                ],
            )

        provider_name = str(
            config.get("model_provider_id") or config.get("provider_id") or ""
        )
        if not provider_name:
            bindings = getattr(context, "provider_bindings", None) or {}
            provider_name = str(bindings.get("default") or "")
        if not provider_name:
            # The literal alias is never passed as a provider identity: an
            # unresolvable default is a loud policy failure (PR-05).
            return self._policy_error_result(
                state,
                stage.stage_id,
                origin="provider_adapter",
                code="runtime.policy.provider_missing",
                message="Persona stage requires provider_id or a default provider binding",
            )
        model_name = str(config.get("model_id") or "")

        # P2: the declared response-schema plan is prepared BEFORE any
        # execution side effect (fail-closed); a malformed declared schema
        # never reaches provider dispatch.
        io_schema_plan = self._ws5a_prepare_io_schema(
            carriage_config if isinstance(carriage_config, Mapping) else {},
            stage.stage_id,
        )
        if isinstance(io_schema_plan, StageResult):
            return io_schema_plan

        persona_ir = PersonaIR(
            name=name,
            version=version,
            cognition=dict(carriage_cognition) if isinstance(carriage_cognition, Mapping) else {},
            config=dict(carriage_config) if isinstance(carriage_config, Mapping) else {},
        )

        executor = self.persona_executor
        if executor is None:
            # PRM-D1 structural disposition: no provider backend materialises
            # on the default canonical path, so a self-constructed executor has
            # no adapters; provider resolution then fails loudly at adapter
            # lookup instead of silently substituting a provider.
            from chorais.providers.registry import ProviderRegistry
            from chorais.runtime.persona_executor import PersonaExecutor

            executor = PersonaExecutor(ProviderRegistry())

        # C-8a ordering: the persona execution is the dependent operation, so
        # the stage tool counter is allocated before dispatch.
        self._increment_stage_tool_counter(state)
        invocation_index = int(state.stage_locals.get("__tool_call_count__", 1)) - 1
        # WS5-A SF-4 revalidation (P5 disposition §6): authored persona
        # arguments resolve through the SAME canonical WS-3 marker contract
        # used by the tool/prompt stage paths — the existing
        # _ws3a_resolve_authored_container resolver, no second resolver and no
        # new syntax. Without this, an unresolved ${stages.…} marker would be
        # silently serialised into the persona invocation instead of failing
        # loudly, defeating downstream-consumption conformance (SF4-T4, SF4-T7).
        # Plain non-marker arguments pass through the resolver unchanged, so
        # existing persona behaviour is preserved.
        resolved_arguments, marker_error = self._ws3a_resolve_authored_container(
            arguments,
            context=context,
            state=state,
            stage_id=stage.stage_id,
            invocation_index=invocation_index,
            events=[],
        )
        if marker_error is not None:
            return self._result_from_error(state, stage.stage_id, marker_error)
        arguments = resolved_arguments

        dispatch_metadata: dict[str, Any] = {"provider": provider_name, "overrides": {}}
        if model_name:
            dispatch_metadata["model"] = model_name
        governance_envelope = self._ws5a_persona_governance_metadata(context)
        if governance_envelope is not None:
            dispatch_metadata["governanceMetadata"] = governance_envelope
        provenance: dict[str, Any] = {
            "persona": {"name": name, "version": version},
            "provider": provider_name,
            "model": model_name or None,
            "source": "authored_chord_persona",
            "governance": "governed" if governance_envelope is not None else "ungoverned",
        }
        if governance_envelope is not None:
            provenance["governance_schema_version"] = governance_envelope["governance_schema_version"]
        persona_context = _WS5APersonaDispatchContext(context, dispatch_metadata)

        diagnostics_before = len(getattr(executor, "compatibility_diagnostics", []) or [])
        try:
            result = executor.execute(persona_ir, arguments, persona_context)
        except (PersonaProviderError, PersonaSafetyError, PersonaExecutionError) as exc:
            admission_code = self._ws5a_persona_admission_refusal_code(
                executor, diagnostics_before
            )
            provenance["status"] = "refused" if admission_code else "failed"
            state.stage_locals[WS5A_PERSONA_PROVENANCE_KEY] = provenance
            metadata: dict[str, Any] = {
                "stage_id": stage.stage_id,
                "persona": f"{name}@{version}",
                "provider": provider_name,
                "model": model_name or None,
                "error_type": exc.__class__.__name__,
                "reason": str(exc),
            }
            if admission_code:
                metadata["admission_code"] = admission_code
                metadata["refused_before_provider_execution"] = True
            error = canonical_error(
                code="runtime.stage.persona_execution_failed",
                message=str(exc) or exc.__class__.__name__,
                origin="stage_executor",
                metadata=metadata,
            )
            return self._result_from_error(state, stage.stage_id, error)

        provenance["status"] = "executed"
        if io_schema_plan is None:
            # PM-18: no authored io_schema — the D2 opaque-text output shape is
            # byte-identical (no ``structured`` key).
            provenance["materialisation"] = "opaque_text"
            state.stage_locals[WS5A_PERSONA_PROVENANCE_KEY] = provenance
            outputs = {
                "output": result.output,
                "persona": {"name": name, "version": version},
                "provider_metadata": canonical_payload(dict(result.provider_metadata)),
            }
            return StageResult(status="success", outputs=outputs)

        materialised = self._ws5a_materialise_persona_result(
            context=context,
            plan=io_schema_plan,
            result=result,
            provenance=provenance,
            name=name,
            version=version,
            provider_name=provider_name,
            model_name=model_name,
            stage_id=stage.stage_id,
            governance_schema_version=(
                str(governance_envelope["governance_schema_version"])
                if governance_envelope is not None
                else str(getattr(context, "default_governance_schema_version", "") or "")
            ),
        )
        if isinstance(materialised, StageResult):
            state.stage_locals[WS5A_PERSONA_PROVENANCE_KEY] = provenance
            return self._result_from_error(state, stage.stage_id, materialised.errors[0])

        provenance["materialisation"] = "validated"
        state.stage_locals[WS5A_PERSONA_PROVENANCE_KEY] = provenance
        outputs = {
            "output": result.output,
            "persona": {"name": name, "version": version},
            "provider_metadata": canonical_payload(dict(result.provider_metadata)),
            "structured": materialised,
        }
        return StageResult(status="success", outputs=outputs)

    def _ws5a_persona_admission_refusal_code(self, executor: Any, before: int) -> str | None:
        """Return X9.E002 when the diagnostics delta records a persona-site
        admission refusal (PA-13); otherwise None."""
        diagnostics = list(getattr(executor, "compatibility_diagnostics", []) or [])
        for diagnostic in diagnostics[before:]:
            if not isinstance(diagnostic, Mapping):
                continue
            if str(diagnostic.get("code") or "") == "X9.E002" and str(
                diagnostic.get("call_site") or ""
            ) == "persona":
                return "X9.E002"
        return None

    def _ws5a_persona_governance_metadata(self, context: Any) -> dict[str, Any] | None:
        """Compose the X.9 provider-admission envelope for authored persona
        dispatch from existing canonical governance surfaces.

        Schema-version sources, in precedence order: the authored scena
        governance map (``initial_payload['metadata']['governance']``,
        bootstrap-canonical) then the runtime default governance posture
        (``default_governance_schema_version``, G3-H2) carried on the context.
        The provider allowlist is the canonical derived allowlist of declared
        providers (``governanceMetadata['provider_allowlist']``); provider
        allowlists are not authored Chord governance vocabulary and are never
        synthesised here.

        Returns None when no schema version is available: the dispatch stays
        ungoverned (the admission gate's default-allow posture for ungoverned
        metadata, preserved canonical behaviour) rather than attaching a
        governed marker the gate would refuse wholesale for a missing schema
        version (X9.E001 refuse-all).
        """
        governance_map: Mapping[str, Any] = {}
        initial_payload = getattr(context, "initial_payload", None)
        if isinstance(initial_payload, Mapping):
            payload_metadata = initial_payload.get("metadata")
            if isinstance(payload_metadata, Mapping):
                raw_governance = payload_metadata.get("governance")
                if isinstance(raw_governance, Mapping):
                    governance_map = raw_governance

        schema_version = (
            str(governance_map.get("governance_schema_version") or "").strip() or None
        )
        if not schema_version:
            schema_version = (
                str(getattr(context, "default_governance_schema_version", None) or "").strip()
                or None
            )
        if not schema_version:
            return None

        governance_id = str(governance_map.get("governanceId") or "").strip() or str(
            getattr(context, "governance_profile_id", "") or ""
        ).strip()

        envelope: dict[str, Any] = {
            "governance_schema_version": schema_version,
            "governanceId": governance_id,
            "governance_profile_id": governance_id,
        }
        governance_metadata = getattr(context, "governanceMetadata", None)
        if isinstance(governance_metadata, Mapping):
            raw_allowlist = governance_metadata.get("provider_allowlist")
            if isinstance(raw_allowlist, (list, tuple)):
                allowlist = sorted(
                    {str(item).strip() for item in raw_allowlist if str(item).strip()}
                )
                if allowlist:
                    envelope["provider_allowlist"] = allowlist
        return envelope

    def _ws5a_declared_schema_error(self, stage_id: str, reason: str) -> StageResult:
        """Loud refusal for a malformed declared authored IO schema.

        Distinct from ``persona_output_schema_failed`` (which classifies a
        provider response failing a well-formed declared schema): this code
        fires before any execution — the authored declaration itself is not a
        well-formed IO schema.
        """
        return StageResult(
            status="error",
            errors=[
                canonical_error(
                    code="runtime.stage.authored_io_schema_invalid",
                    message=(
                        f"Persona stage {stage_id!r} declares a malformed "
                        f"authored IO schema: {reason}"
                    ),
                    origin="stage_executor",
                    metadata={"stage_id": stage_id, "reason": reason},
                )
            ],
        )

    def _ws5a_prepare_io_schema(
        self,
        authored_config: Mapping[str, Any],
        stage_id: str,
    ) -> StageResult | dict[str, Any] | None:
        """Normalise the authored ``config.io_schema`` into IOValidator rules.

        Returns None when no ``io_schema`` is declared (opaque-text persona,
        PM-18), a normalisation plan dict when a (possibly vacuous) schema is
        declared, or a loud ``StageResult`` when the declared shape is
        malformed (fail-closed before any execution side effect).

        Required-ness contract (recorded for Authority adjudication in the
        P-D7 materialisation contract): a string-token field declaration
        (``field: "string"``) implies ``required: true`` — the declared
        expectation is part of the authored output contract; a map-rule field
        declaration carries its authored ``required`` flag, defaulting to
        true when absent. Authored ``io_multiplicity`` is NOT mapped here: it
        is CIET IO-contract vocabulary about persona invocation cardinality,
        not payload multiplicity enforcement, and stays inventory-only.
        """
        io_schema = authored_config.get("io_schema")
        if io_schema is None:
            return None
        if not isinstance(io_schema, Mapping):
            return self._ws5a_declared_schema_error(stage_id, "io_schema must be a mapping")
        outputs = io_schema.get("outputs")
        if outputs is None:
            outputs = {}
        if not isinstance(outputs, Mapping):
            return self._ws5a_declared_schema_error(
                stage_id, "io_schema.outputs must be a mapping"
            )
        fields = outputs.get("fields")
        if fields is None:
            fields = {}
        if not isinstance(fields, Mapping):
            return self._ws5a_declared_schema_error(
                stage_id, "io_schema.outputs.fields must be a mapping"
            )

        rules: dict[str, Any] = {}
        type_tokens: dict[str, str] = {}
        notes: list[str] = []
        for field_name in fields:
            declaration = fields[field_name]
            required = True
            preserved: dict[str, Any] = {}
            if isinstance(declaration, str):
                token = declaration
            elif isinstance(declaration, Mapping):
                raw_type = declaration.get("type")
                if raw_type is not None and not isinstance(raw_type, str):
                    return self._ws5a_declared_schema_error(
                        stage_id,
                        f"io_schema.outputs.fields.{field_name}.type must be a string",
                    )
                token = str(raw_type) if raw_type is not None else ""
                raw_required = declaration.get("required")
                if raw_required is not None:
                    if not isinstance(raw_required, bool):
                        return self._ws5a_declared_schema_error(
                            stage_id,
                            f"io_schema.outputs.fields.{field_name}.required must be a boolean",
                        )
                    required = raw_required
                # Authored rule keys beyond type/required are preserved
                # verbatim (never silently dropped).
                preserved = {
                    key: value
                    for key, value in declaration.items()
                    if key not in ("type", "required")
                }
            else:
                return self._ws5a_declared_schema_error(
                    stage_id,
                    (
                        f"io_schema.outputs.fields.{field_name} must be a string "
                        "type token or a mapping rule"
                    ),
                )
            type_tokens[str(field_name)] = token
            if token.startswith("list<") and token.endswith(">"):
                mapped_type = "array"
                notes.append(
                    f"field '{field_name}': element constraint '{token}' is "
                    "declarative-only and is not enforced at the materialisation boundary"
                )
            else:
                mapped_type = WS5A_IO_SCHEMA_TYPE_TOKENS.get(token, token)
            rule: dict[str, Any] = {
                "type": mapped_type,
                "required": required,
            }
            rule.update(preserved)
            rules[str(field_name)] = rule

        return {
            "rules": rules,
            "type_tokens": type_tokens,
            "payload_kind": outputs.get("type"),
            "outputs_metadata": outputs.get("metadata"),
            "notes": notes,
        }

    def _ws5a_materialise_persona_result(
        self,
        context: PersonaRuntimeContext,
        plan: Mapping[str, Any],
        result: Any,
        provenance: dict[str, Any],
        name: str,
        version: str,
        provider_name: str,
        model_name: str,
        stage_id: str,
        governance_schema_version: str,
    ) -> StageResult | dict[str, Any]:
        """WS5-A Phase P2: materialise a persona result against the declared
        authored IO schema.

        Stages of interpretation (addendum WS5-A2-P §6): raw provider response
        (``result.output``), parsed response (``parse_leading_json``),
        validated response (the existing CIET ``IOValidator`` — reused, never
        reimplemented; no second validator is introduced, supplementary
        commission §8), and the persona-specific ``structured`` output
        envelope. A refused or failed execution never reaches this boundary.

        The bridge constructs minimal frozen-contract attribution objects
        (``PersonaModel`` / ``PersonaExecutionResult`` / ``ExecutionContext``):
        the IOValidator reads only persona identity and the output payload, so
        the context values are attribution-only. ``PersonaRuntimeContext``
        carries no ``execution_id``; the execution identity is derived from
        ``trace_id`` (recorded P-D7 decision). Failures classify by exception
        type only (never message parsing): ``MultiplicityViolation`` →
        ``multiplicity_violation``, other ``IOConstraintViolation`` →
        ``constraint_violation`` (e.g. missing required field),
        ``SchemaViolation`` → ``schema_violation`` (e.g. wrong type).
        """
        from cognition.engine.contracts import (
            ExecutionContext,
            GovernanceContext,
            PersonaExecutionResult,
            PersonaModel,
        )
        from cognition.engine.exceptions import (
            IOConstraintViolation,
            MultiplicityViolation,
            SchemaViolation,
        )
        from cognition.io.validator import IOValidator

        ok, doc, trailing = parse_leading_json(result.output)
        if not ok:
            provenance["status"] = "materialisation_failed"
            provenance["materialisation"] = "parse_failed"
            return StageResult(
                status="error",
                errors=[
                    canonical_error(
                        code="runtime.stage.persona_output_parse_failed",
                        message=(
                            f"Persona stage {stage_id!r} produced output that "
                            "does not begin with parseable JSON; no structured "
                            "persona result is materialised and no successful "
                            "output is published"
                        ),
                        origin="stage_executor",
                        metadata={
                            "stage_id": stage_id,
                            "persona": f"{name}@{version}",
                            "provider": provider_name,
                            "model": model_name or None,
                            "reason": "invalid_json",
                            "output_length": len(result.output),
                        },
                    )
                ],
            )

        persona_model = PersonaModel(
            persona_id=name,
            version=version,
            cognition={},
            config={"io_schema": dict(plan["rules"])},
        )
        execution_result = PersonaExecutionResult(
            persona_id=name,
            output_payload=doc,
            metadata={},
            confidence=None,
            dissent=None,
            trace_event_ids=[],
        )
        execution_context = ExecutionContext(
            execution_id=str(getattr(context, "trace_id", "") or ""),
            request_id=str(getattr(context, "correlation_id", "") or ""),
            input_payload={},
            user_intent="",
            risk_level="",
            cluster_type=None,
            governance=GovernanceContext(
                profile_id=str(getattr(context, "governance_profile_id", "") or ""),
                policy_version=governance_schema_version,
                rights={},
            ),
            determinism_seed=str(getattr(context, "randomness_seed", "") or ""),
            routing_metadata={},
        )

        try:
            IOValidator().validate_persona_output(
                persona_model, execution_result, execution_context
            )
        except (SchemaViolation, IOConstraintViolation) as exc:
            if isinstance(exc, MultiplicityViolation):
                classification = "multiplicity_violation"
            elif isinstance(exc, IOConstraintViolation):
                classification = "constraint_violation"
            else:
                classification = "schema_violation"
            provenance["status"] = "materialisation_failed"
            provenance["materialisation"] = classification
            return StageResult(
                status="error",
                errors=[
                    canonical_error(
                        code="runtime.stage.persona_output_schema_failed",
                        message=str(exc),
                        origin="stage_executor",
                        metadata={
                            "stage_id": stage_id,
                            "persona": f"{name}@{version}",
                            "provider": provider_name,
                            "model": model_name or None,
                            "reason": classification,
                            "detail": str(exc),
                            "output_length": len(result.output),
                        },
                    )
                ],
            )

        schema_section: dict[str, Any] = {
            "source": "authored_persona_config_io_schema",
            "declared_fields": sorted(plan["rules"].keys()),
            "type_tokens": dict(plan["type_tokens"]),
            "payload_kind": plan.get("payload_kind"),
            "metadata": plan.get("outputs_metadata"),
        }
        notes = plan.get("notes") or []
        if notes:
            schema_section["notes"] = list(notes)
        return {
            "persona": {"name": name, "version": version},
            "status": "success",
            "content": doc,
            "schema": schema_section,
            "trailing_prose": bool(trailing),
        }

    def _execute_prompt_stage(
        self,
        context: PersonaRuntimeContext,
        plan: ExecutablePlan,
        state: RuntimeState,
        stage: ExecutableStage,
    ) -> StageResult:
        config = dict(stage.config)
        provider_id = str(config.get("model_provider_id") or config.get("provider_id") or "")
        model_id = str(config.get("model_id") or "")
        if not provider_id:
            return self._policy_error_result(
                state,
                stage.stage_id,
                origin="provider_adapter",
                code="runtime.policy.provider_missing",
                message="PromptStage requires model_provider_id",
            )

        binding_events: list[RuntimeTraceEvent] = []
        bindings = self._resolve_bindings(
            bindings=config.get("input_bindings", {}),
            context=context,
            state=state,
            stage_id=stage.stage_id,
            events=binding_events,
        )
        binding_error = self._extract_binding_error(bindings)
        if binding_error is not None:
            return StageResult(status="error", errors=[binding_error], events=binding_events)
        state.stage_locals["inputs"] = bindings
        template = str(config.get("prompt_template") or "")
        # WS3-A (C-8a): the model invocation is the dependent operation, so the
        # tool counter is allocated before marker resolution and any binding
        # refusal is attributed to the invocation index that would have run.
        self._increment_stage_tool_counter(state)
        invocation_index = int(state.stage_locals.get("__tool_call_count__", 1)) - 1
        if WS3A_MARKER_RE.search(template) is not None:
            resolved_prompt, prompt_error = self._ws3a_resolve_authored_value(
                template,
                context=context,
                state=state,
                stage_id=stage.stage_id,
                invocation_index=invocation_index,
                events=binding_events,
            )
            if prompt_error is not None:
                # Loud refusal: the provider is never invoked on an unresolved
                # reference (AD-2 — no silent literal serialisation).
                return StageResult(status="error", errors=[prompt_error], events=binding_events)
            if isinstance(resolved_prompt, str):
                rendered_prompt = self._render_prompt(resolved_prompt, bindings)
            else:
                # Whole-template marker resolving to a non-string value: typed
                # carriage — the value is used directly (AD-1 R7).
                rendered_prompt = resolved_prompt
        else:
            rendered_prompt = self._render_prompt(template, bindings)
        state.stage_locals["rendered_prompt"] = rendered_prompt

        request = ToolInvocationRequest(
            tool_id=model_id or provider_id,
            provider_id=provider_id,
            arguments={
                "prompt": rendered_prompt,
                "structured_output_schema": dict(config.get("structured_output_schema", {})),
            },
            stage_id=stage.stage_id,
            invocation_index=invocation_index,
            call_kind="model",
            persona_id=context.persona_id,
            policies=self._request_policies(plan, stage.stage_id, model_id or provider_id),
            redaction_metadata=self._redaction_metadata(config),
        )
        tool_result, events, error = self._invoke_tool(request, context, state, stage.stage_id)
        events = [*binding_events, *events]
        if error is not None:
            return StageResult(status="error", tool_results=[tool_result] if tool_result else [], errors=[error], events=events)

        outputs = dict(tool_result.payload) if tool_result is not None else {}
        if not outputs:
            outputs = {"rendered_prompt": rendered_prompt}
        else:
            outputs.setdefault("rendered_prompt", rendered_prompt)
        return StageResult(status="success", outputs=outputs, tool_results=[tool_result], events=events)

    def _execute_tool_stage(
        self,
        context: PersonaRuntimeContext,
        plan: ExecutablePlan,
        state: RuntimeState,
        stage: ExecutableStage,
    ) -> StageResult:
        config = dict(stage.config)
        # EBC-1A (WS-1): non-tool invocation rows inside a tool-anchored stage
        # declare executable behaviour the tool executor does not run.  Silent
        # skip would discard authored execution semantics (non-tool rows are
        # skipped by the row filter below), so the stage fails loudly before
        # any execution, preserving refusal-before-execution semantics.  The
        # check precedes the ``tool_ids`` gate so a stage holding only persona/
        # cluster/memory/custom rows is diagnosed for its unexecuted invocations
        # rather than mislabelled as missing a tool_id.
        unexecuted_kinds: list[str] = []
        for invocation in config.get("invocations") or []:
            if not isinstance(invocation, Mapping):
                unexecuted_kinds.append("unstructured")
                continue
            kind = str(invocation.get("kind") or "")
            if kind != "tool":
                unexecuted_kinds.append(kind or "untyped")
                continue
        if unexecuted_kinds:
            return StageResult(
                status="error",
                errors=[
                    canonical_error(
                        code="runtime.stage.invocations_unexecuted",
                        message=(
                            f"Tool stage {stage.stage_id!r} declares "
                            f"{len(unexecuted_kinds)} non-tool invocation(s) "
                            f"of kind(s) {sorted(set(unexecuted_kinds))} that "
                            "the runtime does not execute; authored execution "
                            "semantics are not silently discarded"
                        ),
                        origin="stage_executor",
                        metadata={
                            "stage_id": stage.stage_id,
                            "invocation_count": len(unexecuted_kinds),
                            "invocation_kinds": sorted(set(unexecuted_kinds)),
                        },
                    )
                ],
            )
        tool_ids = tuple(str(tool_id) for tool_id in config.get("tool_ids", ()))
        if not tool_ids:
            return self._result_from_error(
                state,
                stage.stage_id,
                canonical_error(
                    code="runtime.stage.tool_ids_missing",
                    message="ToolStage requires at least one tool_id",
                    origin="stage_executor",
                    metadata={"stage_id": stage.stage_id},
                ),
            )

        sequential_only = bool(config.get("sequential_only", True))
        if not sequential_only:
            return self._result_from_error(
                state,
                stage.stage_id,
                canonical_error(
                    code="runtime.stage.parallel_tools_unsupported",
                    message="ToolStage only supports sequential execution",
                    origin="stage_executor",
                    metadata={"stage_id": stage.stage_id},
                ),
            )

        outputs: dict[str, Any] = {}
        tool_results: list[ToolInvocationResult] = []
        errors: list[CanonicalError] = []
        events: list[RuntimeTraceEvent] = []
        handling = config.get("error_handling", {}) if isinstance(config.get("error_handling"), Mapping) else {}
        on_error = str(handling.get("on_error") or "fail")

        # EBC-1B (WS-1): authored invocation arguments are the primary argument
        # source.  Each kind-"tool" invocation contributes its target, typed
        # arguments and (when authored) its provider selection.  When the config
        # carries only synthetic ``tool_ids`` (no invocation payloads), the row
        # arguments are empty and behaviour matches the pre-carriage contract.
        execution_rows: list[tuple[str, dict[str, Any], Any]] = []
        for invocation in config.get("invocations") or []:
            if not isinstance(invocation, Mapping) or str(invocation.get("kind") or "") != "tool":
                continue
            authored = invocation.get("arguments")
            execution_rows.append(
                (
                    str(invocation.get("target") or ""),
                    dict(authored) if isinstance(authored, Mapping) else {},
                    invocation.get("provider_id"),
                )
            )
        if not execution_rows:
            execution_rows = [(tool_id, {}, None) for tool_id in tool_ids]

        for tool_id, authored_arguments, authored_provider in execution_rows:
            if not tool_id:
                continue
            self._increment_stage_tool_counter(state)
            invocation_index = int(state.stage_locals.get("__tool_call_count__", 1)) - 1

            provider_id = str(
                authored_provider
                or config.get("provider_id")
                or context.provider_bindings.get(tool_id)
                or context.provider_bindings.get("default")
                or "tool-provider"
            )
            raw_bindings = config.get("input_bindings", {})
            tool_bindings = raw_bindings.get(tool_id, raw_bindings) if isinstance(raw_bindings, Mapping) else {}
            # WS3-A (C-8a): authored invocation arguments resolve through the
            # canonical marker contract before the binding merge; a refusal
            # fails the row before the dependent tool executes.
            authored_resolved, marker_error = self._ws3a_resolve_authored_container(
                authored_arguments,
                context=context,
                state=state,
                stage_id=stage.stage_id,
                invocation_index=invocation_index,
                events=events,
            )
            if marker_error is None:
                arguments = self._resolve_bindings(
                    bindings=tool_bindings if isinstance(tool_bindings, Mapping) else {},
                    context=context,
                    state=state,
                    stage_id=stage.stage_id,
                    events=events,
                )
                # Precedence (recorded): the binding layer is the interpolation/
                # override vehicle, so resolved bindings override authored arguments.
                arguments = {**authored_resolved, **arguments}
                binding_error = self._extract_binding_error(arguments)
            else:
                binding_error = marker_error
            if binding_error is not None:
                errors.append(binding_error)
                return self._finish_tool_stage_error(stage.stage_id, errors, tool_results, outputs, events, on_error, handling)
            state.stage_locals[f"tool:{tool_id}"] = arguments
            request = ToolInvocationRequest(
                tool_id=tool_id,
                provider_id=provider_id,
                arguments=arguments,
                stage_id=stage.stage_id,
                invocation_index=invocation_index,
                call_kind="tool",
                persona_id=context.persona_id,
                policies=self._request_policies(plan, stage.stage_id, tool_id),
                redaction_metadata=self._redaction_metadata(config),
            )
            tool_result, invoke_events, error = self._invoke_tool(request, context, state, stage.stage_id)
            events.extend(invoke_events)
            if tool_result is not None:
                tool_results.append(tool_result)
                outputs[tool_id] = dict(tool_result.payload)
            if error is not None:
                errors.append(error)
                return self._finish_tool_stage_error(stage.stage_id, errors, tool_results, outputs, events, on_error, handling)

        return StageResult(status="success", outputs=outputs, tool_results=tool_results, events=events)

    def _finish_tool_stage_error(
        self,
        stage_id: str,
        errors: list[CanonicalError],
        tool_results: list[ToolInvocationResult],
        outputs: dict[str, Any],
        events: list[RuntimeTraceEvent],
        on_error: str,
        handling: Mapping[str, Any],
    ) -> StageResult:
        if on_error == "continue":
            return StageResult(
                status="handled_error",
                outputs=outputs,
                tool_results=tool_results,
                errors=errors,
                events=events,
            )
        if on_error == "route_to_error_stage":
            next_stage_id = str(handling.get("error_stage_id") or "")
            if next_stage_id:
                outputs["error_stage_id"] = next_stage_id
            return StageResult(
                status="handled_error",
                outputs=outputs,
                tool_results=tool_results,
                errors=errors,
                events=events,
            )
        return StageResult(status="error", outputs=outputs, tool_results=tool_results, errors=errors, events=events)

    def _execute_parallel_block_stage(
        self,
        context: PersonaRuntimeContext,
        plan: ExecutablePlan,
        state: RuntimeState,
        stage: ExecutableStage,
    ) -> StageResult:
        """WS-4 L-FANOUT-I: execute a materialised parallel block stage.

        The stage's block invocations (Level-I participants, D3 §2) are
        dispatched concurrently through :class:`ParallelCoordinator`; the
        stage's own strategy governs the join. Existing per-participant
        machinery — binding resolution, governance preflight, provenance — is
        reused unchanged: the runtime adds coordination, not a second
        execution pathway (D2 §2).
        """
        config = dict(stage.config)
        rows = list(config.get("parallel_invocations") or [])

        # EBC-1A posture: rows whose kind the coordinator does not execute
        # declare behaviour that would be silently discarded; fail loudly
        # before any dispatch. WS5-B (certified-surface disposition §3.2,
        # surface 2): persona-kind rows are additionally dispatched through
        # the accepted WS5-A persona pathway; every other non-tool kind
        # retains its loud failure unchanged.
        unexecuted_kinds: list[str] = []
        tool_rows: list[Mapping[str, Any]] = []
        persona_rows: list[Mapping[str, Any]] = []
        for row in rows:
            if not isinstance(row, Mapping):
                unexecuted_kinds.append("unstructured")
                continue
            kind = str(row.get("kind") or "")
            if kind == "tool":
                tool_rows.append(row)
            elif kind == "persona":
                persona_rows.append(row)
            else:
                unexecuted_kinds.append(kind or "untyped")
                continue
        if unexecuted_kinds:
            return StageResult(
                status="error",
                errors=[
                    canonical_error(
                        code="runtime.stage.invocations_unexecuted",
                        message=(
                            f"Parallel stage {stage.stage_id!r} declares "
                            f"{len(unexecuted_kinds)} non-tool participant(s) "
                            f"of kind(s) {sorted(set(unexecuted_kinds))} that "
                            "the parallel coordinator does not execute; "
                            "authored execution semantics are not silently "
                            "discarded"
                        ),
                        origin="stage_executor",
                        metadata={
                            "stage_id": stage.stage_id,
                            "invocation_count": len(unexecuted_kinds),
                            "invocation_kinds": sorted(set(unexecuted_kinds)),
                        },
                    )
                ],
            )
        if not tool_rows and not persona_rows:
            return self._result_from_error(
                state,
                stage.stage_id,
                canonical_error(
                    code="runtime.stage.parallel_block_empty",
                    message=(
                        f"Parallel stage {stage.stage_id!r} carries no "
                        "executable tool participants"
                    ),
                    origin="stage_executor",
                    metadata={"stage_id": stage.stage_id},
                ),
            )

        # Strategy (D3 §3): an absent strategy means the derived default ``all``.
        strategy_raw = config.get("parallel_strategy")
        if strategy_raw is None:
            strategy, quorum_n = "all", None
        else:
            try:
                strategy, quorum_n = parse_strategy(strategy_raw)
            except StrategyError as exc:
                return StageResult(
                    status="error",
                    errors=[
                        canonical_error(
                            code=exc.code,
                            message=str(exc),
                            origin="stage_executor",
                            metadata={"stage_id": stage.stage_id, **dict(exc.metadata)},
                        )
                    ],
                )
        if strategy == "named":
            # D3 §6: Level-I NAMED is DEFERRED-EXPLICIT — wait_for resolves
            # against stages, so a named join over block invocations has no
            # resolvable required set. L-ADMIT refuses this composition; this
            # is the defensive runtime mirror (never silently complete-empty).
            return StageResult(
                status="error",
                errors=[
                    canonical_error(
                        code="runtime.join.named_required_set_unresolvable",
                        message=(
                            f"Parallel stage {stage.stage_id!r} declares "
                            "strategy 'named', but invocation participants "
                            "cannot be named (wait_for resolves against "
                            "stages; D3 §6 Level-I NAMED is deferred-explicit)"
                        ),
                        origin="stage_executor",
                        metadata={"stage_id": stage.stage_id, "strategy": strategy},
                    )
                ],
            )
        if quorum_n is not None:
            try:
                assert_quorum_attainable(
                    quorum_n, len(tool_rows) + len(persona_rows), stage_id=stage.stage_id
                )
            except StrategyError as exc:
                return StageResult(
                    status="error",
                    errors=[
                        canonical_error(
                            code=exc.code,
                            message=str(exc),
                            origin="stage_executor",
                            metadata={"stage_id": stage.stage_id, **dict(exc.metadata)},
                        )
                    ],
                )

        # Timeout mapping (D2 §7): ``continue`` bounds participants
        # individually; ``partial``/``freeze`` bound the join scope. An
        # authored timeout without a mode defaults to ``continue``. The host
        # stage policy cannot be loosened by an authored timeout (D2 §7
        # reconciliation): a tighter host limit clamps the authored deadline.
        stage_policy = plan.stage_policies.get(stage.stage_id)
        host_ms = (
            int(stage_policy.timeout_ms)
            if isinstance(stage_policy, StagePolicy) and stage_policy.timeout_ms is not None
            else None
        )
        try:
            timeout_mode, participant_deadline_s, scope_deadline_s = resolve_join_deadlines(
                config,
                stage_id=stage.stage_id,
                host_timeout_ms=host_ms,
            )
        except StrategyError as exc:
            return StageResult(
                status="error",
                errors=[
                    canonical_error(
                        code=exc.code,
                        message=str(exc),
                        origin="stage_executor",
                        metadata={"stage_id": stage.stage_id, **dict(exc.metadata)},
                    )
                ],
            )

        # Participant identity keys follow D3 §2: ``tool:<target>#<index>``
        # with the index pre-assigned in authored source order. WS5-B adds
        # the parallel ``persona:<target>#<index>`` convention for persona
        # rows; both use a single block-wide index in authored source order,
        # which is identical to the prior within-tool indexing for
        # pure-tool blocks. Output keys collapse to the bare target when it
        # is unique across the whole block (tool and persona rows together,
        # so mixed blocks cannot collide in the join ``selected`` map).
        targets = [str(row.get("target") or "") for row in rows]
        target_counts: dict[str, int] = {}
        for target in targets:
            target_counts[target] = target_counts.get(target, 0) + 1
        base_counter = int(state.tool_invocation_counter)
        redaction = self._redaction_metadata(config)
        raw_bindings = config.get("input_bindings", {})
        deterministic = bool(config.get("deterministic"))

        participants: list[Participant] = []
        # WS3-B: author-facing participant identity = the block's output key
        # (bare target when unique, ``<target>#<index>`` otherwise) mapped
        # from the internal coordinator participant key. Internal keys such
        # as ``tool:<target>#<index>`` remain implementation details (B-3).
        # WS5-B: persona rows join the same block-wide source-order indexing
        # with the internal ``persona:<target>#<index>`` key convention.
        pid_by_participant_key: dict[str, str] = {}
        for index, row in enumerate(rows):
            kind = str(row.get("kind") or "")
            target = str(row.get("target") or "")
            output_key = target if target_counts[target] == 1 else f"{target}#{index}"
            # Per-participant state isolation (D2 §6): each participant works
            # on a forked RuntimeState. All counter allocation happens here on
            # the dispatching thread; pool threads only mutate their own fork.
            fork = RuntimeState(
                current_stage_id=stage.stage_id,
                logical_time=state.logical_time,
                stage_counter=state.stage_counter,
                tool_invocation_counter=base_counter + index,
                recursion_depth=state.recursion_depth,
                accumulated_outputs=dict(state.accumulated_outputs),
                memory_deltas={key: list(value) for key, value in state.memory_deltas.items()},
                stage_locals={"__tool_call_count__": index + 1},
            )
            if kind == "tool":
                authored_arguments = (
                    dict(row.get("arguments"))
                    if isinstance(row.get("arguments"), Mapping)
                    else {}
                )
                tool_bindings = (
                    raw_bindings.get(target, raw_bindings)
                    if isinstance(raw_bindings, Mapping)
                    else {}
                )
                provider_id = str(
                    row.get("provider_id")
                    or config.get("provider_id")
                    or context.provider_bindings.get(target)
                    or context.provider_bindings.get("default")
                    or "tool-provider"
                )
                work = self._parallel_tool_work(
                    context=context,
                    stage=stage,
                    fork=fork,
                    target=target,
                    output_key=output_key,
                    authored_arguments=authored_arguments,
                    tool_bindings=tool_bindings if isinstance(tool_bindings, Mapping) else {},
                    provider_id=provider_id,
                    invocation_index=index,
                    policies=self._request_policies(plan, stage.stage_id, target),
                    redaction=redaction,
                )
                participant_key = f"tool:{target}#{index}"
            else:
                # WS5-B (certified-surface disposition §3.2, surface 2): the
                # persona participant reuses the accepted WS5-A dispatch
                # boundary unchanged (admission, provider resolution,
                # provenance, materialisation). No persona-specific
                # execution mechanism, resolver or result store is
                # introduced.
                work = self._parallel_persona_work(
                    context=context,
                    plan=plan,
                    stage=stage,
                    fork=fork,
                    row=row,
                    output_key=output_key,
                    invocation_index=index,
                )
                participant_key = f"persona:{target}#{index}"
            participants.append(
                Participant(
                    key=participant_key,
                    authored_order=index,
                    work=work,
                )
            )
            pid_by_participant_key[participant_key] = output_key

        # Participants fork at the parent's logical time, so their locally
        # numbered events begin one slot after the stage_start event; the
        # merged stream continues the global sequence from that same slot.
        base_logical_time = int(state.logical_time)
        try:
            result = ParallelCoordinator().join(
                participants,
                strategy=strategy,
                quorum_n=quorum_n,
                required_set=frozenset(),
                timeout_mode=timeout_mode,
                scope_deadline_s=scope_deadline_s,
                participant_deadline_s=participant_deadline_s,
                deterministic=deterministic,
            )
        except StrategyError as exc:
            # e.g. the deterministic merge-order assertion; loud, in-stage.
            return StageResult(
                status="error",
                errors=[
                    canonical_error(
                        code=exc.code,
                        message=str(exc),
                        origin="parallel_coordinator",
                        metadata={"stage_id": stage.stage_id, **dict(exc.metadata)},
                    )
                ],
            )
        state.tool_invocation_counter = base_counter + len(tool_rows)

        # Evidence completeness (recorded in the D11 addendum): participant
        # trace events are merged for every participant that produced an
        # outcome — including refused/failed participants and post-join
        # drained stragglers — so governance refusals (P4-11) remain
        # attributable in the stage's event stream. Output aggregation still
        # follows join semantics exclusively (result.merged_outputs); this
        # widens only evidence, never results.
        evidence_keys = [record.key for record in result.records if record.outcome is not None]
        merged_events, next_logical_time = merge_participant_events(
            result.records,
            base_logical_time=base_logical_time + 1,
            aggregated_keys=evidence_keys,
        )
        state.logical_time = next_logical_time - 1

        outputs: dict[str, Any] = dict(result.merged_outputs)
        tool_results: list[ToolInvocationResult] = []
        for record in result.records:  # authored source order
            outcome = record.outcome
            if outcome is None or record.post_join or record.status != "succeeded":
                continue
            if outcome.native_result is not None:
                tool_results.append(outcome.native_result)
            for output_key in outcome.outputs:
                if output_key in result.merged_outputs:
                    arguments = outcome.metadata.get("arguments")
                    if isinstance(arguments, Mapping):
                        state.stage_locals[f"tool:{output_key}"] = dict(arguments)
        errors = [dict(error) for error in result.errors]

        state.stage_locals[WS4_JOIN_EVIDENCE_KEY] = dict(result.join_evidence)

        # WS3-B (C-8b / B-2): record the eligible join-result population for
        # the ``joins.`` root. Eligibility derives exclusively from the
        # coordinator's join evidence — ``merge_order`` (participants whose
        # outputs merged under the completed decision) and
        # ``decision.winner`` — never from scanning accumulated outputs.
        # Failed, refused, abandoned and post-join drained participants stay
        # in evidence only and never become successful result values.
        self._ws3b_record_join_results(
            context,
            state,
            stage=stage,
            result=result,
            pid_by_participant_key=pid_by_participant_key,
        )
        return StageResult(
            status="success" if result.status == "success" else "error",
            outputs=outputs,
            tool_results=tool_results,
            errors=errors,
            events=merged_events,
        )

    def _ws3b_record_join_results(
        self,
        context: PersonaRuntimeContext,
        state: RuntimeState,
        *,
        stage: ExecutableStage,
        result: JoinResult,
        pid_by_participant_key: Mapping[str, str],
    ) -> None:
        """WS3-B (C-8b): record the eligible join-result population.

        The record is keyed by the parallel stage's authored join identity
        (plan prefix stripped per RC-WS3A-1) and stored under the reserved
        key ``__ws3b_join_results__`` — author-facing bindings can only
        reach it through the ``joins.`` root (B-G-1). Eligibility derives
        exclusively from ``result.join_evidence``: ``merge_order`` lists the
        participants whose outputs merged under the completed decision and
        ``decision.winner`` names the winning participant where the strategy
        defines one. Failed, refused, abandoned and post-join drained
        participants remain evidence-only and never enter ``selected``.
        """
        join_id = stage.stage_id
        if join_id.startswith(WS3B_PLAN_STAGE_PREFIX):
            join_id = join_id[len(WS3B_PLAN_STAGE_PREFIX):]
        evidence = result.join_evidence
        merge_order = [
            str(key) for key in (evidence.get("merge_order") or []) if isinstance(key, str)
        ]
        selected: dict[str, Any] = {}
        eligible: list[str] = []
        for record in result.records:
            if record.key not in merge_order:
                continue
            pid = pid_by_participant_key.get(record.key)
            if pid is None:
                continue
            eligible.append(pid)
            outcome = record.outcome
            outputs = (
                dict(outcome.outputs)
                if outcome is not None and isinstance(outcome.outputs, Mapping)
                else {}
            )
            selected[pid] = canonical_payload(outputs)
        winner_pid = (
            pid_by_participant_key.get(result.winner) if result.winner is not None else None
        )
        join_record: dict[str, Any] = {
            "join_id": join_id,
            "plan_stage_id": stage.stage_id,
            "strategy": result.strategy,
            "decision_kind": result.decision_kind,
            "stage_status": result.status,
            "winner_pid": winner_pid,
            "eligible_participants": eligible,
            "selected": selected,
            "evidence": canonical_payload(dict(evidence)),
        }
        existing = state.accumulated_outputs.get(WS3B_JOIN_RESULTS_KEY)
        records: dict[str, Any] = dict(existing) if isinstance(existing, Mapping) else {}
        records[join_id] = join_record
        state.accumulated_outputs[WS3B_JOIN_RESULTS_KEY] = records

    def _parallel_tool_work(
        self,
        *,
        context: PersonaRuntimeContext,
        stage: ExecutableStage,
        fork: RuntimeState,
        target: str,
        output_key: str,
        authored_arguments: dict[str, Any],
        tool_bindings: Mapping[str, Any],
        provider_id: str,
        invocation_index: int,
        policies: Mapping[str, Any],
        redaction: Mapping[str, str] | None,
    ) -> Callable[[], ParticipantOutcome]:
        """Build one Level-I participant work callable.

        Setup happens on the dispatching thread; the returned callable runs on
        the coordinator's pool thread and touches only its own ``fork``.
        """
        stage_id = stage.stage_id

        def work() -> ParticipantOutcome:
            participant_events: list[RuntimeTraceEvent] = []
            # WS3-A (C-8a): authored participant arguments resolve against the
            # participant's forked state; a refusal prevents dispatch of the
            # dependent tool invocation entirely.
            authored_resolved, marker_error = self._ws3a_resolve_authored_container(
                authored_arguments,
                context=context,
                state=fork,
                stage_id=stage_id,
                invocation_index=invocation_index,
                events=participant_events,
            )
            if marker_error is not None:
                binding_error: CanonicalError | None = marker_error
                arguments: dict[str, Any] = {}
            else:
                resolved = self._resolve_bindings(
                    bindings=tool_bindings,
                    context=context,
                    state=fork,
                    stage_id=stage_id,
                    events=participant_events,
                )
                # Binding precedence matches the sequential tool path (EBC-1B):
                # resolved bindings override authored arguments.
                arguments = {**authored_resolved, **resolved}
                binding_error = self._extract_binding_error(arguments)
            if binding_error is not None:
                # Governance-class marker refusals (runtime.policy.*) are
                # classified as refused, mirroring the _invoke_tool error
                # branch below; loudness failures remain ordinary failures.
                status = (
                    "refused"
                    if marker_error is not None
                    and str(binding_error.get("code") or "").startswith("runtime.policy.")
                    else "failed"
                )
                return ParticipantOutcome(
                    status=status,
                    errors=(dict(binding_error),),
                    events=tuple(dict(event) for event in participant_events),
                    metadata={"tool_id": target, "output_key": output_key},
                )
            fork.stage_locals[f"tool:{output_key}"] = arguments
            request = ToolInvocationRequest(
                tool_id=target,
                provider_id=provider_id,
                arguments=arguments,
                stage_id=stage_id,
                invocation_index=invocation_index,
                call_kind="tool",
                persona_id=context.persona_id,
                policies=dict(policies),
                redaction_metadata=redaction,
            )
            tool_result, invoke_events, error = self._invoke_tool(request, context, fork, stage_id)
            all_events = tuple(dict(event) for event in [*participant_events, *invoke_events])
            metadata = {
                "tool_id": target,
                "arguments": dict(arguments),
                "output_key": output_key,
            }
            if error is not None:
                # Governance refusals (``runtime.policy.*``) are classified
                # separately from execution failures (D3 §5): the refused
                # participant never aggregates and its attribution events are
                # preserved for P4-11 evidence.
                status = (
                    "refused"
                    if str(error.get("code") or "").startswith("runtime.policy.")
                    else "failed"
                )
                return ParticipantOutcome(
                    status=status,
                    errors=(dict(error),),
                    events=all_events,
                    native_result=tool_result,
                    metadata=metadata,
                )
            payload = dict(tool_result.payload) if tool_result is not None else {}
            return ParticipantOutcome(
                status="succeeded",
                outputs={output_key: payload},
                events=all_events,
                native_result=tool_result,
                metadata=metadata,
            )

        return work

    def _parallel_persona_work(
        self,
        *,
        context: PersonaRuntimeContext,
        plan: ExecutablePlan,
        stage: ExecutableStage,
        fork: RuntimeState,
        row: Mapping[str, Any],
        output_key: str,
        invocation_index: int,
    ) -> Callable[[], ParticipantOutcome]:
        """Build one Level-I persona participant work callable (WS5-B).

        Certified-surface provision (WS5-B disposition §3.2, surface 2): the
        persona row dispatches through the SAME accepted WS5-A persona
        pathway used by sequential persona stages
        (``_execute_persona_stage``) — admission, governed provider
        resolution, authored identity carriage, provenance and response
        materialisation are reused unchanged. No second persona executor,
        resolver or result store is introduced.

        The row must carry its authored persona carriage
        (``__ws5a_authored_persona__``); rows without it fail loudly through
        the shared dispatch (``runtime.stage.authored_persona_missing``) —
        authored identity is never synthetically replaced.

        Participant status follows the accepted Level-S flush mapping
        precedent: success → succeeded; ``runtime.policy.*`` errors and
        persona-site admission refusals (``runtime.stage.persona_execution_failed``
        carrying ``refused_before_provider_execution``) → refused; every
        other failure → failed. A refused or failed participant never enters
        the join's eligible population (WS3-B eligibility is evidence-
        derived and unchanged).
        """
        stage_id = stage.stage_id

        def work() -> ParticipantOutcome:
            # The WS5-A dispatch reads exactly one persona invocation from
            # the stage config; the participant's row is presented through a
            # single-persona view of the SAME authored stage identity so
            # attribution and error metadata remain stage-attributable.
            persona_stage = ExecutableStage(
                stage_id=stage_id,
                stage_kind="persona",
                payload={"invocations": [dict(row)]},
            )
            result = self._execute_persona_stage(
                context=context,
                plan=plan,
                state=fork,
                stage=persona_stage,
            )
            if result.status == "success":
                participant_status = "succeeded"
            else:
                refused = False
                for error in result.errors:
                    code = str(error.get("code") or "")
                    if code.startswith("runtime.policy."):
                        refused = True
                        break
                    if code == "runtime.stage.persona_execution_failed":
                        metadata = error.get("metadata") or {}
                        if metadata.get("refused_before_provider_execution"):
                            refused = True
                            break
                participant_status = "refused" if refused else "failed"
            return ParticipantOutcome(
                status=participant_status,
                outputs={output_key: canonical_payload(dict(result.outputs))},
                errors=tuple(dict(error) for error in result.errors),
                events=tuple(dict(event) for event in result.events),
                native_result=result,
                metadata={
                    "stage_id": stage_id,
                    "output_key": output_key,
                    "stage_status": result.status,
                },
            )

        return work

    def _execute_decision_stage(
        self,
        context: PersonaRuntimeContext,
        plan: ExecutablePlan,
        state: RuntimeState,
        stage: ExecutableStage,
    ) -> StageResult:
        config = dict(stage.config)
        predicate_ref = str(config.get("predicate_ref") or "")
        output_key = str(config.get("output_key") or "decision")
        predicate_ir = self._resolve_predicate_ir(plan, stage.stage_id, predicate_ref)
        if predicate_ir is None:
            return self._result_from_error(
                state,
                stage.stage_id,
                canonical_error(
                    code="runtime.stage.predicate_missing",
                    message=f"Predicate ref {predicate_ref!r} could not be resolved",
                    origin="stage_executor",
                    metadata={"stage_id": stage.stage_id, "predicate_ref": predicate_ref},
                ),
            )

        result = self.predicate_evaluator.evaluate(
            predicate_ir,
            context=context,
            state=state,
            stage_id=stage.stage_id,
        )
        state.stage_locals["decision"] = result
        events: list[RuntimeTraceEvent] = []
        self._emit_event(
            state,
            events,
            event_kind="transition_decision",
            source="stage_executor",
            stage_id=stage.stage_id,
            metadata={"predicate_ref": predicate_ref, "output_key": output_key},
        )
        return StageResult(status="success", outputs={output_key: canonical_payload(result)}, events=events)

    def _execute_composite_stage(
        self,
        context: PersonaRuntimeContext,
        plan: ExecutablePlan,
        state: RuntimeState,
        stage: ExecutableStage,
    ) -> StageResult:
        config = dict(stage.config)
        governance_metadata = self._effective_governance_metadata(context)
        max_depth = int(governance_metadata.get("max_composite_recursion_depth", 32))
        state.recursion_depth += 1
        if state.recursion_depth > max_depth:
            state.recursion_depth -= 1
            return self._result_from_error(
                state,
                stage.stage_id,
                canonical_error(
                    code="runtime.stage.recursion_limit_exceeded",
                    message="CompositeStage recursion depth exceeded governance limit",
                    origin="stage_executor",
                    severity="critical",
                    metadata={"limit": max_depth, "stage_id": stage.stage_id},
                ),
            )

        sub_stage_ids = tuple(str(item) for item in config.get("sub_stage_ids", ()))
        propagate_errors = bool(config.get("propagate_errors", True))
        outputs: dict[str, Any] = {}
        tool_results: list[ToolInvocationResult] = []
        errors: list[CanonicalError] = []
        events: list[RuntimeTraceEvent] = []
        try:
            for sub_stage_id in sub_stage_ids:
                sub_result = self.execute(context, plan, state, sub_stage_id)
                outputs[sub_stage_id] = canonical_payload(sub_result.outputs)
                tool_results.extend(sub_result.tool_results)
                errors.extend(sub_result.errors)
                events.extend(sub_result.events)
                if sub_result.status == "error":
                    if propagate_errors:
                        return StageResult(
                            status="error",
                            outputs=outputs,
                            tool_results=tool_results,
                            errors=errors,
                            events=events,
                        )
                    handled_events: list[RuntimeTraceEvent] = []
                    self._emit_event(
                        state,
                        handled_events,
                        event_kind="error_handled",
                        source="stage_executor",
                        stage_id=stage.stage_id,
                        metadata={"sub_stage_id": sub_stage_id},
                    )
                    return StageResult(
                        status="handled_error",
                        outputs=outputs,
                        tool_results=tool_results,
                        errors=errors,
                        events=[*events, *handled_events],
                    )
            return StageResult(status="success", outputs=outputs, tool_results=tool_results, errors=errors, events=events)
        finally:
            state.recursion_depth -= 1

    def _execute_terminal_stage(
        self,
        context: PersonaRuntimeContext,
        plan: ExecutablePlan,
        state: RuntimeState,
        stage: ExecutableStage,
    ) -> StageResult:
        config = dict(stage.config)
        binding_events: list[RuntimeTraceEvent] = []
        outputs = self._resolve_bindings(
            bindings=config.get("output_bindings", {}),
            context=context,
            state=state,
            stage_id=stage.stage_id,
            events=binding_events,
        )
        binding_error = self._extract_binding_error(outputs)
        if binding_error is not None:
            return StageResult(status="error", errors=[binding_error], events=binding_events)
        state.terminated = True
        return StageResult(status="success", outputs=outputs, events=binding_events)

    def _execute_error_stage(
        self,
        context: PersonaRuntimeContext,
        plan: ExecutablePlan,
        state: RuntimeState,
        stage: ExecutableStage,
    ) -> StageResult:
        config = dict(stage.config)
        input_error_key = str(config.get("input_error_key") or "__last_error__")
        incoming = state.accumulated_outputs.get(input_error_key) or state.accumulated_outputs.get("__last_error__")
        if not isinstance(incoming, Mapping):
            incoming = canonical_error(
                code="runtime.stage.missing_error_context",
                message="ErrorStage requires an incoming canonical error",
                origin="stage_executor",
                metadata={"stage_id": stage.stage_id, "input_error_key": input_error_key},
            )
        incoming_error = dict(incoming)
        state.stage_locals["incoming_error"] = incoming_error
        strategy = str(config.get("recovery_strategy") or "terminate")
        outputs: dict[str, Any] = {"error": incoming_error, "recovery_strategy": strategy}
        binding_events: list[RuntimeTraceEvent] = []
        if strategy == "fallback":
            fallback = self._resolve_bindings(
                bindings=config.get("fallback_output_bindings", {}),
                context=context,
                state=state,
                stage_id=stage.stage_id,
                events=binding_events,
            )
            binding_error = self._extract_binding_error(fallback)
            if binding_error is not None:
                return StageResult(status="error", outputs=outputs, errors=[binding_error], events=binding_events)
            outputs["fallback"] = fallback
        elif strategy == "terminate":
            state.terminated = True

        governance_error = bool(str(incoming_error.get("code", "")).startswith("runtime.policy.")) or incoming_error.get("severity") == "critical"
        events: list[RuntimeTraceEvent] = []
        if not governance_error:
            self._emit_event(
                state,
                events,
                event_kind="error_handled",
                source="stage_executor",
                stage_id=stage.stage_id,
                metadata={"input_error_key": input_error_key, "strategy": strategy},
            )
            return StageResult(status="handled_error", outputs=outputs, errors=[incoming_error], events=[*binding_events, *events])
        return StageResult(status="error", outputs=outputs, errors=[incoming_error], events=[*binding_events, *events])

    def _resolve_bindings(
        self,
        *,
        bindings: Any,
        context: PersonaRuntimeContext,
        state: RuntimeState,
        stage_id: str,
        events: list[RuntimeTraceEvent],
    ) -> dict[str, Any]:
        if not isinstance(bindings, Mapping):
            return {}
        resolved: dict[str, Any] = {}
        for key in sorted(str(item) for item in bindings.keys()):
            resolved[key] = self._resolve_binding(
                bindings[key],
                context=context,
                state=state,
                stage_id=stage_id,
                events=events,
            )
        return resolved

    def _resolve_binding(
        self,
        binding: Any,
        *,
        context: PersonaRuntimeContext,
        state: RuntimeState,
        stage_id: str,
        events: list[RuntimeTraceEvent],
    ) -> Any:
        if not isinstance(binding, Mapping) or "source" not in binding:
            return binding

        source = str(binding.get("source") or "literal")
        if source == "literal":
            return binding.get("value")
        if source == "initial_payload":
            return self._lookup_path(context.initial_payload, str(binding.get("path") or ""))
        if source == "accumulated_outputs":
            return self._lookup_path(state.accumulated_outputs, str(binding.get("path") or ""))
        if source == "stage_locals":
            return self._lookup_path(state.stage_locals, str(binding.get("path") or ""))
        if source == "context":
            return self._lookup_path(context.to_canonical_dict(), str(binding.get("path") or ""))
        if source == "current_error":
            return state.accumulated_outputs.get("__last_error__")
        if source == "memory_read":
            return self._memory_read(binding, context=context, state=state, stage_id=stage_id, events=events)
        if source == "memory_search":
            return self._memory_search(binding, context=context, state=state, stage_id=stage_id, events=events)
        if source == "memory_write":
            return self._memory_write(binding, context=context, state=state, stage_id=stage_id, events=events)
        if source == "memory_delete":
            return self._memory_delete(binding, context=context, state=state, stage_id=stage_id, events=events)
        if source == "authored_value":
            # WS3-D D5 (Option B): scena-declared composition outputs carry
            # authored marker text (`${...}` / `{{...}}`, optionally with WS3-C
            # filter chains). Resolution flows through the unchanged WS3-A
            # marker contract; governance refusals and absence surface as
            # binding errors — never as successful default values.
            resolved, error = self._ws3a_resolve_authored_value(
                binding.get("marker"),
                context=context,
                state=state,
                stage_id=stage_id,
                invocation_index=0,
                events=events,
            )
            if error is not None:
                return {"__binding_error__": error}
            return resolved
        # WS3-A loudness (C-8a / AD-2): an authored binding declaring an
        # unknown source is a resolution failure, never silent verbatim
        # carriage of the binding spec into tool arguments.
        return {
            "__binding_error__": canonical_error(
                code="binding.source.unknown",
                message=(
                    f"Binding declares unknown source {source!r}; authored "
                    "bindings must declare a documented binding source"
                ),
                origin="stage_executor",
                metadata={"stage_id": stage_id, "source": source},
            )
        }

    def _memory_read(
        self,
        binding: Mapping[str, Any],
        *,
        context: PersonaRuntimeContext,
        state: RuntimeState,
        stage_id: str,
        events: list[RuntimeTraceEvent],
    ) -> dict[str, Any]:
        scope = str(binding.get("scope") or "")
        query = dict(binding.get("query", {})) if isinstance(binding.get("query"), Mapping) else {}
        return self._memory_operation(
            operation="read",
            scope=scope,
            payload=query,
            binding=binding,
            context=context,
            state=state,
            stage_id=stage_id,
            events=events,
        )

    def _memory_search(
        self,
        binding: Mapping[str, Any],
        *,
        context: PersonaRuntimeContext,
        state: RuntimeState,
        stage_id: str,
        events: list[RuntimeTraceEvent],
    ) -> dict[str, Any]:
        scope = str(binding.get("scope") or "")
        query = dict(binding.get("query", {})) if isinstance(binding.get("query"), Mapping) else {}
        return self._memory_operation(
            operation="search",
            scope=scope,
            payload=query,
            binding=binding,
            context=context,
            state=state,
            stage_id=stage_id,
            events=events,
        )

    def _memory_write(
        self,
        binding: Mapping[str, Any],
        *,
        context: PersonaRuntimeContext,
        state: RuntimeState,
        stage_id: str,
        events: list[RuntimeTraceEvent],
    ) -> dict[str, Any]:
        scope = str(binding.get("scope") or "")
        key = str(binding.get("key") or "")
        raw_value = binding.get("value")
        # ALPHA-DEMO:4 WP3: a value that is itself a binding spec (e.g. an
        # accumulated-outputs reference from lowered assembly output contracts)
        # is resolved before the write so memory receives the referenced value,
        # not the literal spec.
        if isinstance(raw_value, Mapping) and "source" in raw_value:
            resolved = self._resolve_binding(
                raw_value,
                context=context,
                state=state,
                stage_id=stage_id,
                events=events,
            )
            if isinstance(resolved, Mapping) and "__binding_error__" in resolved:
                return resolved
            value = dict(resolved) if isinstance(resolved, Mapping) else {"value": resolved}
        else:
            value = dict(raw_value) if isinstance(raw_value, Mapping) else {"value": raw_value}
        payload = {"key": key, "value": value}
        return self._memory_operation(
            operation="write",
            scope=scope,
            payload=payload,
            binding=binding,
            context=context,
            state=state,
            stage_id=stage_id,
            events=events,
        )

    def _memory_delete(
        self,
        binding: Mapping[str, Any],
        *,
        context: PersonaRuntimeContext,
        state: RuntimeState,
        stage_id: str,
        events: list[RuntimeTraceEvent],
    ) -> dict[str, Any]:
        scope = str(binding.get("scope") or "")
        key = str(binding.get("key") or "")
        return self._memory_operation(
            operation="delete",
            scope=scope,
            payload={"key": key},
            binding=binding,
            context=context,
            state=state,
            stage_id=stage_id,
            events=events,
        )

    def _memory_operation(
        self,
        *,
        operation: str,
        scope: str,
        payload: dict[str, Any],
        binding: Mapping[str, Any],
        context: PersonaRuntimeContext,
        state: RuntimeState,
        stage_id: str,
        events: list[RuntimeTraceEvent],
        return_value: bool = False,
    ) -> Any:
        """Execute one governed memory operation (existing admission pathway).

        Returns the binding payload (``{"scope": ..., "records"/...}``) or,
        in value mode (``return_value=True``), the resolved value itself.
        Value mode is the WS3-D consumer contract for the ``memory.``
        reference root: it yields the true stored value for value-capable
        adapters (result objects exposing ``success``/``value``); a
        records-shaped legacy adapter yields its records envelope instead —
        values are never reconstructed from records.
        """
        self._emit_event(
            state,
            events,
            "memory_operation_start",
            "stage_executor",
            stage_id,
            {"operation": operation, "scope": scope},
        )

        decision = self._governance_preflight(
            operation=operation,
            scope=scope,
            payload=payload,
            context=context,
            state=state,
            stage_id=stage_id,
            events=events,
        )
        if not bool(getattr(decision, "allowed", False)):
            canonical_errors = tuple(getattr(decision, "canonical_errors", ()) or ())
            error = dict(canonical_errors[0]) if canonical_errors else canonical_error(
                code="runtime.policy.memory_operation_disallowed",
                message="Memory operation blocked by governance",
                origin="memory_governance",
                metadata={"operation": operation, "scope": scope, "stage_id": stage_id},
            )
            self._emit_error(events, state, stage_id, error)
            self._emit_event(
                state,
                events,
                "memory_operation_end",
                "stage_executor",
                stage_id,
                {"operation": operation, "scope": scope, "status": "error", "phase": "preflight"},
            )
            return {"__binding_error__": error}

        normalized_payload = getattr(decision, "normalized_payload", None)
        request_payload = dict(normalized_payload) if isinstance(normalized_payload, Mapping) else dict(payload)

        self._emit_event(
            state,
            events,
            "memory_adapter_call",
            "stage_executor",
            stage_id,
            {"operation": operation, "scope": scope},
        )
        adapter_result, error = self._invoke_memory_adapter(
            operation=operation,
            scope=scope,
            payload=request_payload,
            context=context,
            state=state,
            stage_id=stage_id,
        )
        if error is not None:
            self._emit_error(events, state, stage_id, error)
            self._emit_event(
                state,
                events,
                "memory_operation_end",
                "stage_executor",
                stage_id,
                {"operation": operation, "scope": scope, "status": "error", "phase": "adapter"},
            )
            return {"__binding_error__": error}

        postflight_payload = self._memory_postflight_payload(operation, scope, request_payload, adapter_result)
        # WS3-D (g): a value-capable adapter wraps a non-mapping backend
        # value as ``{"value": value}`` before admission; mirror that here
        # so the postflight redaction stage — which operates on mapping
        # payloads — never receives a raw scalar (an unhandled diagnostic
        # would otherwise surface from the redaction path). ``_wrapped``
        # tracks the synthetic envelope so the unwrap below is exact: a
        # stored mapping that itself carries a single ``value`` key is NOT
        # unwrapped twice. Redaction note: a ``memory_redaction_fields``
        # rule naming ``"value"`` masks the wrapped scalar, so the unwrapped
        # value is the mask — consistent with dict-field masking semantics.
        _wrapped = False
        if (
            operation == "read"
            and not isinstance(postflight_payload, (Mapping, list))
            and postflight_payload is not None
        ):
            postflight_payload = {"value": postflight_payload}
            _wrapped = True
        sanitized = self._governance_postflight(
            operation=operation,
            scope=scope,
            payload=postflight_payload,
            context=context,
            stage_id=stage_id,
            state=state,
            events=events,
        )
        postflight_errors = tuple(getattr(sanitized, "canonical_errors", ()) or ())
        if postflight_errors:
            postflight_error = dict(postflight_errors[0])
            self._emit_error(events, state, stage_id, postflight_error)
            self._emit_event(
                state,
                events,
                "memory_operation_end",
                "stage_executor",
                stage_id,
                {"operation": operation, "scope": scope, "status": "error", "phase": "postflight"},
            )
            return {"__binding_error__": postflight_error}

        sanitized_output = getattr(sanitized, "output", None)
        output_value = sanitized_output if sanitized_output is not None else postflight_payload
        # WS3-D (g): remove the synthetic envelope added above. Unwrapping is
        # gated on ``_wrapped`` so a stored ``{"value": x}`` mapping (which
        # the adapter unwraps by the same single-key rule) is returned as-is
        # and never unwrapped twice.
        if _wrapped and isinstance(output_value, Mapping) and set(output_value.keys()) == {"value"}:
            output_value = output_value["value"]
        binding_payload = self._memory_binding_payload(
            operation=operation,
            scope=scope,
            request_payload=request_payload,
            output=output_value,
        )
        self._increment_memory_counter(state, scope)
        self._append_memory_delta(
            state,
            stage_id,
            operation=operation,
            payload={"scope": scope, "request": request_payload, "result": binding_payload},
        )
        self._emit_event(
            state,
            events,
            "memory_operation_end",
            "stage_executor",
            stage_id,
            {"operation": operation, "scope": scope, "status": "success"},
        )
        return output_value if return_value else binding_payload

    def _governance_preflight(
        self,
        *,
        operation: str,
        scope: str,
        payload: dict[str, Any],
        context: PersonaRuntimeContext,
        state: RuntimeState,
        stage_id: str,
        events: list[RuntimeTraceEvent],
    ) -> Any:
        try:
            decision = self.memory_governance.validate_request(
                operation,  # type: ignore[arg-type]
                scope,
                payload,
                context=context,
                state=state,
                stage_id=stage_id,
            )
        except TypeError:
            decision = self.memory_governance.validate_request(  # type: ignore[misc]
                operation,
                scope,
                payload,
                context=context,
                stage_id=stage_id,
            )
        self._emit_event(
            state,
            events,
            "memory_governance_preflight",
            "stage_executor",
            stage_id,
            {
                "operation": operation,
                "scope": scope,
                "allowed": bool(getattr(decision, "allowed", False)),
            },
        )
        return decision

    def _invoke_memory_adapter(
        self,
        *,
        operation: str,
        scope: str,
        payload: dict[str, Any],
        context: PersonaRuntimeContext,
        state: RuntimeState,
        stage_id: str,
    ) -> tuple[Any | None, CanonicalError | None]:
        try:
            if operation == "read":
                try:
                    result = self.memory_adapter.read(scope, payload, context=context, state=state, stage_id=stage_id)
                except TypeError:
                    try:
                        result = self.memory_adapter.read(scope, payload, context=context)
                    except TypeError:
                        result = self.memory_adapter.read(scope, payload, context)
            elif operation == "search":
                try:
                    result = self.memory_adapter.search(scope, payload, context=context, state=state, stage_id=stage_id)
                except TypeError:
                    try:
                        result = self.memory_adapter.search(scope, payload, context=context)
                    except TypeError:
                        result = self.memory_adapter.search(scope, payload, context)
            elif operation == "write":
                key = str(payload.get("key") or "")
                value = dict(payload.get("value", {})) if isinstance(payload.get("value"), Mapping) else {"value": payload.get("value")}
                try:
                    result = self.memory_adapter.write(scope, payload, context=context, state=state, stage_id=stage_id)
                except TypeError:
                    try:
                        result = self.memory_adapter.write(scope, payload, context=context)
                    except TypeError:
                        result = self.memory_adapter.write(scope, key, value, context)
            elif operation == "delete":
                key = str(payload.get("key") or "")
                if not hasattr(self.memory_adapter, "delete"):
                    return None, canonical_error(
                        code="runtime.memory.delete_failed",
                        message="Memory adapter does not support delete",
                        origin="memory_adapter",
                        metadata={"scope": scope, "operation": operation, "stage_id": stage_id},
                    )
                delete_method = getattr(self.memory_adapter, "delete")
                try:
                    result = delete_method(scope, key, context=context, state=state, stage_id=stage_id)
                except TypeError:
                    try:
                        result = delete_method(scope, key, context=context)
                    except TypeError:
                        result = delete_method(scope, key, context)
            else:
                return None, canonical_error(
                    code="runtime.memory.invalid_operation",
                    message=f"Unsupported memory operation {operation!r}",
                    origin="stage_executor",
                    metadata={"scope": scope, "operation": operation, "stage_id": stage_id},
                )
        except Exception as exc:
            return None, canonical_error(
                code=f"runtime.memory.{operation}_failed",
                message=str(exc) or exc.__class__.__name__,
                origin="memory_adapter",
                metadata={"scope": scope, "operation": operation, "stage_id": stage_id},
            )

        if hasattr(result, "success") and hasattr(result, "canonical_errors"):
            if not bool(getattr(result, "success", False)):
                canonical_errors = tuple(getattr(result, "canonical_errors", ()) or ())
                error = dict(canonical_errors[0]) if canonical_errors else canonical_error(
                    code=f"runtime.memory.{operation}_failed",
                    message=f"Memory {operation} failed",
                    origin="memory_adapter",
                    metadata={"scope": scope, "operation": operation, "stage_id": stage_id},
                )
                return None, error
        return result, None

    def _memory_postflight_payload(self, operation: str, scope: str, payload: dict[str, Any], adapter_result: Any) -> Any:
        if not hasattr(adapter_result, "success"):
            if operation == "read":
                return {"scope": adapter_result.scope, "records": [dict(record) for record in adapter_result.records]}
            if operation == "search":
                return {"scope": adapter_result.scope, "matches": [dict(match) for match in adapter_result.matches]}
            if operation == "write":
                return {
                    "scope": adapter_result.scope,
                    "key": adapter_result.key,
                    "acknowledged": adapter_result.acknowledged,
                    "metadata": dict(adapter_result.metadata),
                }
            if operation == "delete":
                return {"scope": scope, "key": str(payload.get("key") or ""), "acknowledged": True, "metadata": {}}
            return {}

        if operation == "read":
            return getattr(adapter_result, "value", None)
        if operation == "search":
            return list(getattr(adapter_result, "results", ()) or ())
        if operation == "write":
            return {
                "scope": scope,
                "key": str(payload.get("key") or ""),
                "acknowledged": True,
                "metadata": {},
            }
        if operation == "delete":
            return {
                "scope": scope,
                "key": str(payload.get("key") or ""),
                "acknowledged": True,
                "metadata": {},
            }
        return None

    def _governance_postflight(
        self,
        *,
        operation: str,
        scope: str,
        payload: Any,
        context: PersonaRuntimeContext,
        stage_id: str,
        state: RuntimeState,
        events: list[RuntimeTraceEvent],
    ) -> Any:
        try:
            sanitized = self.memory_governance.sanitize_response(
                operation,
                scope,
                payload,
                context=context,
                stage_id=stage_id,
            )
        except TypeError:
            sanitized = self.memory_governance.sanitize_response(  # type: ignore[misc]
                operation,
                scope,
                payload,
                context=context,
            )
        self._emit_event(
            state,
            events,
            "memory_governance_postflight",
            "stage_executor",
            stage_id,
            {"operation": operation, "scope": scope},
        )
        return sanitized

    def _memory_binding_payload(
        self,
        *,
        operation: str,
        scope: str,
        request_payload: dict[str, Any],
        output: Any,
    ) -> dict[str, Any]:
        if operation == "read":
            if isinstance(output, Mapping) and "scope" in output and "records" in output:
                return {"scope": str(output.get("scope") or scope), "records": [dict(item) for item in output.get("records", ())]}
            if isinstance(output, list):
                return {"scope": scope, "records": [dict(item) if isinstance(item, Mapping) else {"value": item} for item in output]}
            if isinstance(output, Mapping):
                return {"scope": scope, "records": [dict(output)]}
            return {"scope": scope, "records": [{"value": output}]}

        if operation == "search":
            if isinstance(output, Mapping) and "scope" in output and "matches" in output:
                return {"scope": str(output.get("scope") or scope), "matches": [dict(item) for item in output.get("matches", ())]}
            if isinstance(output, list):
                return {"scope": scope, "matches": [dict(item) if isinstance(item, Mapping) else {"value": item} for item in output]}
            return {"scope": scope, "matches": []}

        if operation in {"write", "delete"}:
            key = str(request_payload.get("key") or "")
            if isinstance(output, Mapping):
                return {
                    "scope": str(output.get("scope") or scope),
                    "key": str(output.get("key") or key),
                    "acknowledged": bool(output.get("acknowledged", True)),
                    "metadata": dict(output.get("metadata", {})) if isinstance(output.get("metadata"), Mapping) else {},
                }
            return {"scope": scope, "key": key, "acknowledged": True, "metadata": {}}

        return {"scope": scope, "value": output}

    def _increment_memory_counter(self, state: RuntimeState, scope: str) -> None:
        counters = state.stage_locals.get("__memory_ops__")
        if not isinstance(counters, dict):
            counters = {}
            state.stage_locals["__memory_ops__"] = counters
        counters[scope] = int(counters.get(scope, 0)) + 1


    def _invoke_tool(
        self,
        request: ToolInvocationRequest,
        context: PersonaRuntimeContext,
        state: RuntimeState,
        stage_id: str,
    ) -> tuple[ToolInvocationResult | None, list[RuntimeTraceEvent], CanonicalError | None]:
        events: list[RuntimeTraceEvent] = []
        state.tool_invocation_counter += 1
        self._emit_event(
            state,
            events,
            event_kind="tool_invocation",
            source="tool_invoker",
            stage_id=stage_id,
            metadata={"tool_id": request.tool_id, "provider_id": request.provider_id},
        )
        try:
            result = self.tool_invoker.invoke(request, context=context, state=state)
        except TypeError:
            # Backward compatibility for tests and legacy invokers that still accept only request.
            result = self.tool_invoker.invoke(request)
        self._emit_event(
            state,
            events,
            event_kind="tool_result",
            source="tool_invoker",
            stage_id=stage_id,
            metadata={"tool_id": request.tool_id, "status": result.status},
        )
        if result.status == "error":
            raw_error = dict(result.error or {})
            raw_origin = str(raw_error.get("origin") or "tool_invoker")
            raw_severity = str(raw_error.get("severity") or "error")
            raw_code = str(raw_error.get("code") or "runtime.tool.error")
            raw_message = str(raw_error.get("message") or "Tool invocation failed")
            raw_metadata = raw_error.get("metadata") if isinstance(raw_error.get("metadata"), Mapping) else {}
            error = canonical_error(
                code=raw_code,
                message=raw_message,
                origin=raw_origin,
                severity=raw_severity,
                metadata={
                    "tool_id": request.tool_id,
                    "provider_id": request.provider_id,
                    "error": raw_error,
                    "upstream_metadata": dict(raw_metadata) if isinstance(raw_metadata, Mapping) else {},
                    # T2 (WU-7): additive recoverability classification of the projected
                    # canonical error code — evidence only, no recovery enforcement (SC2).
                    "recoverability_class": classify_recoverability(raw_code),
                },
            )
            self._emit_error(events, state, stage_id, error)
            return result, events, error
        return result, events, None

    def _increment_stage_tool_counter(self, state: RuntimeState) -> None:
        stage_calls = int(state.stage_locals.get("__tool_call_count__", 0))
        state.stage_locals["__tool_call_count__"] = stage_calls + 1

    def _resolve_predicate_ir(
        self,
        plan: ExecutablePlan,
        stage_id: str,
        predicate_ref: str,
    ) -> PredicateIR | None:
        if predicate_ref:
            for transitions in plan.transition_graph.values():
                for transition in transitions:
                    transition_id = getattr(transition, "transition_id", "")
                    if transition_id == predicate_ref and hasattr(transition, "predicate_ir"):
                        return getattr(transition, "predicate_ir")
            return None

        for transition in plan.transition_graph.get(stage_id, ()):  # pragma: no branch
            if hasattr(transition, "predicate_ir"):
                return getattr(transition, "predicate_ir")
        return None

    # ── WS3-A: canonical authored-marker reference resolution ────────────

    def _ws3a_resolve_authored_container(
        self,
        value: Any,
        *,
        context: PersonaRuntimeContext,
        state: RuntimeState,
        stage_id: str,
        invocation_index: int,
        events: list[RuntimeTraceEvent],
    ) -> tuple[Any, CanonicalError | None]:
        """Resolve authored markers inside a nested invocation-argument container.

        Strings resolve through :meth:`_ws3a_resolve_authored_value`;
        mappings, lists and tuples are walked recursively. Non-string leaves
        pass through unchanged (typed carriage). Returns the resolved value
        and the first refusal, if any.
        """
        if isinstance(value, str):
            return self._ws3a_resolve_authored_value(
                value,
                context=context,
                state=state,
                stage_id=stage_id,
                invocation_index=invocation_index,
                events=events,
            )
        if isinstance(value, Mapping):
            resolved_items: dict[str, Any] = {}
            for key, item in value.items():
                resolved_item, error = self._ws3a_resolve_authored_container(
                    item,
                    context=context,
                    state=state,
                    stage_id=stage_id,
                    invocation_index=invocation_index,
                    events=events,
                )
                if error is not None:
                    return None, error
                resolved_items[str(key)] = resolved_item
            return resolved_items, None
        if isinstance(value, list):
            resolved_list: list[Any] = []
            for item in value:
                resolved_item, error = self._ws3a_resolve_authored_container(
                    item,
                    context=context,
                    state=state,
                    stage_id=stage_id,
                    invocation_index=invocation_index,
                    events=events,
                )
                if error is not None:
                    return None, error
                resolved_list.append(resolved_item)
            return resolved_list, None
        if isinstance(value, tuple):
            resolved_tuple: list[Any] = []
            for item in value:
                resolved_item, error = self._ws3a_resolve_authored_container(
                    item,
                    context=context,
                    state=state,
                    stage_id=stage_id,
                    invocation_index=invocation_index,
                    events=events,
                )
                if error is not None:
                    return None, error
                resolved_tuple.append(resolved_item)
            return tuple(resolved_tuple), None
        return value, None

    def _ws3a_resolve_authored_value(
        self,
        value: Any,
        *,
        context: PersonaRuntimeContext,
        state: RuntimeState,
        stage_id: str,
        invocation_index: int,
        events: list[RuntimeTraceEvent],
    ) -> tuple[Any, CanonicalError | None]:
        """Resolve authored reference markers within a single string value.

        A string consisting of exactly one marker resolves to the referenced
        value's own type (typed carriage, AD-1 R7). Embedded markers resolve
        in authoring order and substitute as strings. Any refusal aborts the
        whole value loudly — a partial resolution is never returned.

        WS3-C: marker content is parsed into (reference path, ordered filter
        chain) before resolution; the path resolves through the unchanged
        WS3-A contract and the chain applies afterwards via FilterRegistry
        builtins. An embedded marker that transforms to ``None`` fails
        loudly (``binding.interpolation.absent_value``) rather than
        substituting the text ``"None"``; a whole-marker ``None`` is typed
        absence carriage (opening record §3.5).
        """
        if not isinstance(value, str) or not value:
            return value, None
        whole = WS3A_MARKER_RE.fullmatch(value)
        if whole is not None:
            resolved, error, reference = self._ws3c_resolve_marker(
                self._ws3a_marker_reference(whole),
                whole.group(0),
                context=context,
                state=state,
                stage_id=stage_id,
                invocation_index=invocation_index,
                events=events,
            )
            return resolved, error
        matches = list(WS3A_MARKER_RE.finditer(value))
        if not matches:
            return value, None
        substitutions: list[tuple[str, str]] = []
        for match in matches:
            resolved, error, reference = self._ws3c_resolve_marker(
                self._ws3a_marker_reference(match),
                match.group(0),
                context=context,
                state=state,
                stage_id=stage_id,
                invocation_index=invocation_index,
                events=events,
            )
            if error is not None:
                return None, error
            if resolved is None:
                # §3.5: an absent value is never substituted into a larger
                # string — that would leak the literal text "None".
                absent_error = self._ws3c_interpolation_error(
                    "binding.interpolation.absent_value",
                    (
                        f"Marker {match.group(0)!r} resolved to an absent value; "
                        "an absent value is never substituted into a larger string"
                    ),
                    marker=match.group(0),
                    reference=reference,
                    stage_id=stage_id,
                    invocation_index=invocation_index,
                )
                self._ws3a_emit_refusal(
                    events, state, stage_id, absent_error,
                    reference=reference, invocation_index=invocation_index,
                )
                return None, absent_error
            substitutions.append((match.group(0), str(resolved)))
        rendered = value
        for token, replacement in substitutions:
            rendered = rendered.replace(token, replacement, 1)
        return rendered, None

    def _ws3c_resolve_marker(
        self,
        content: str,
        marker_text: str,
        *,
        context: PersonaRuntimeContext,
        state: RuntimeState,
        stage_id: str,
        invocation_index: int,
        events: list[RuntimeTraceEvent],
    ) -> tuple[Any, CanonicalError | None, str]:
        """Resolve one marker: parse, resolve, transform (WS3-C).

        Returns ``(value, error, reference)``. Parse-before-resolve: the
        authored filter chain is parsed first (a malformed segment fails
        with ``binding.interpolation.invalid_filter_expression`` before any
        resolution or governance), the path resolves through the unchanged
        WS3-A contract (governance and reserved-key ordering intact), and
        only then does the chain apply. Evidence events match the WS3-A
        pathway; the resolved event gains the additive ``authored_marker``
        and ``transformation`` provenance block only when a chain is
        present — no-filter events remain byte-identical.
        """
        try:
            reference, chain = _ws3c_parse_marker_content(content)
        except _WS3CInvalidFilterExpression as exc:
            error = self._ws3c_interpolation_error(
                "binding.interpolation.invalid_filter_expression",
                (
                    f"Marker {marker_text!r} carries an invalid filter expression "
                    f"{exc.segment!r}; accepted form is 'name' or 'name(args)'"
                ),
                marker=marker_text,
                reference="",
                stage_id=stage_id,
                invocation_index=invocation_index,
                extra={"invalid_segment": exc.segment},
            )
            self._ws3a_emit_refusal(
                events, state, stage_id, error,
                reference="", invocation_index=invocation_index,
            )
            return None, error, ""
        resolved, error, provenance = self._ws3a_resolve_reference(
            reference,
            context=context,
            state=state,
            stage_id=stage_id,
            invocation_index=invocation_index,
            # WS3-D: the memory root resolves through the governed
            # memory-operation pathway, which emits its own trace events;
            # they join the binding evidence stream rather than being
            # dropped.
            events=events,
        )
        if error is not None:
            self._ws3a_emit_refusal(
                events, state, stage_id, error,
                reference=reference, invocation_index=invocation_index,
            )
            return None, error, reference
        original = resolved
        if chain:
            filtered, filter_error = self._ws3c_apply_chain(
                resolved,
                chain,
                marker=marker_text,
                reference=reference,
                stage_id=stage_id,
                invocation_index=invocation_index,
            )
            if filter_error is not None:
                self._ws3a_emit_refusal(
                    events, state, stage_id, filter_error,
                    reference=reference, invocation_index=invocation_index,
                )
                return None, filter_error, reference
            resolved = filtered
        # WS3-D: an absence sentinel that survived resolution (no chain, or a
        # chain already consumed by the interception above) carriages as a
        # typed ``None``: an embedded marker then fails through the existing
        # ``binding.interpolation.absent_value`` refusal in
        # ``_ws3a_resolve_authored_value`` (never substituted as literal
        # text), and a whole marker becomes typed absence carriage (AD-1
        # R7). The sentinel never escapes into tool arguments, provenance or
        # rendered text.
        if resolved is _WS3D_MISSING:
            resolved = None
        extra = dict(provenance)
        if chain:
            extra.update(
                {
                    "authored_marker": marker_text,
                    "transformation": {
                        "filters": [
                            {"name": name, "args": list(args)}
                            for name, args in chain
                        ],
                        # WS3-D: the absence sentinel carriages as "absent"
                        # rather than leaking an internal class name.
                        "input_type": (
                            "absent"
                            if original is _WS3D_MISSING
                            else type(original).__name__
                        ),
                        "output_type": (
                            "absent"
                            if resolved is _WS3D_MISSING
                            else type(resolved).__name__
                        ),
                    },
                }
            )
        self._ws3a_emit_resolved(
            state, events, stage_id,
            reference=reference, resolved=resolved,
            invocation_index=invocation_index,
            extra=extra,
        )
        return resolved, None, reference

    @staticmethod
    def _ws3c_filter_registry() -> FilterRegistry:
        """The deterministic runtime FilterRegistry (builtins only)."""
        return _WS3C_FILTER_REGISTRY

    def _ws3c_interpolation_error(
        self,
        code: str,
        message: str,
        *,
        marker: str,
        reference: str,
        stage_id: str,
        invocation_index: int,
        filter_name: str | None = None,
        extra: Mapping[str, Any] | None = None,
    ) -> CanonicalError:
        """Build a canonical ``binding.interpolation.*" error.

        Failures are attributable: marker, reference path, filter name,
        stage and invocation index all appear in metadata.
        ``governance_outcome`` records that root governance allowed the
        binding — the failure is transformational, post-resolution.
        """
        metadata: dict[str, Any] = {
            "reference": reference,
            "authored_marker": marker,
            "stage_id": stage_id,
            "invocation_index": invocation_index,
            "governance_outcome": "allowed",
        }
        if filter_name is not None:
            metadata["filter"] = filter_name
        if extra:
            metadata.update(dict(extra))
        return canonical_error(
            code=code,
            message=message,
            origin="stage_executor",
            metadata=metadata,
        )

    def _ws3c_apply_chain(
        self,
        value: Any,
        chain: list[tuple[str, tuple[object, ...]]],
        *,
        marker: str,
        reference: str,
        stage_id: str,
        invocation_index: int,
    ) -> tuple[Any, CanonicalError | None]:
        """Apply an authored filter chain in order via FilterRegistry.

        Resolution has already succeeded; governance preceded
        transformation (§3.2). Registry failures map to the canonical
        ``binding.interpolation.*" vocabulary (§3.6) and never silently
        fall back to the input value (§5.4).
        """
        current = value
        for filter_name, filter_args in chain:
            # WS3-D (RC-WS3C-1): absence interception precedes the registry.
            # The sentinel can never pass through ``registry.execute`` (its
            # primitive-value gate refuses it), so a missing memory value is
            # consumed here. ``default`` consumes absence with its fallback;
            # ``exists`` reports False; any other filter fails loudly with
            # ``binding.interpolation.absent_value`` — absence is never
            # coerced into an empty string, null, or literal text (§5.4),
            # and refusal/failure errors never arrive here at all (§8.4).
            if current is _WS3D_MISSING:
                if filter_name == "default":
                    if len(filter_args) != 1:
                        return None, self._ws3c_interpolation_error(
                            "binding.interpolation.invalid_arguments",
                            (
                                f"Filter 'default' in marker {marker!r} requires "
                                "exactly one fallback argument; received "
                                f"{len(filter_args)}"
                            ),
                            marker=marker,
                            reference=reference,
                            stage_id=stage_id,
                            invocation_index=invocation_index,
                            filter_name=filter_name,
                        )
                    current = filter_args[0]
                    continue
                if filter_name == "exists":
                    current = False
                    continue
                return None, self._ws3c_interpolation_error(
                    "binding.interpolation.absent_value",
                    (
                        f"Marker {marker!r} resolved to an absent value that "
                        f"cannot be consumed by filter {filter_name!r}; an "
                        "absent value is never coerced"
                    ),
                    marker=marker,
                    reference=reference,
                    stage_id=stage_id,
                    invocation_index=invocation_index,
                    filter_name=filter_name,
                )
            try:
                current = self._ws3c_filter_registry().execute(
                    filter_name, current, *filter_args
                )
            except FilterRegexGroupError as exc:
                return None, self._ws3c_interpolation_error(
                    "binding.interpolation.invalid_regex_group",
                    (
                        f"Filter {filter_name!r} in marker {marker!r} addresses "
                        f"an invalid regular-expression capture group: {exc}"
                    ),
                    marker=marker,
                    reference=reference,
                    stage_id=stage_id,
                    invocation_index=invocation_index,
                    filter_name=filter_name,
                )
            except FilterRegexError as exc:
                return None, self._ws3c_interpolation_error(
                    "binding.interpolation.invalid_regex",
                    (
                        f"Filter {filter_name!r} in marker {marker!r} carries an "
                        f"invalid regular expression: {exc}"
                    ),
                    marker=marker,
                    reference=reference,
                    stage_id=stage_id,
                    invocation_index=invocation_index,
                    filter_name=filter_name,
                )
            except FilterTypeError as exc:
                return None, self._ws3c_interpolation_error(
                    "binding.interpolation.invalid_input_type",
                    (
                        f"Filter {filter_name!r} in marker {marker!r} received an "
                        f"invalid input or argument type: {exc}"
                    ),
                    marker=marker,
                    reference=reference,
                    stage_id=stage_id,
                    invocation_index=invocation_index,
                    filter_name=filter_name,
                    extra={
                        "input_type": type(current).__name__,
                        "registry_stage": str(getattr(exc, "stage", "")),
                    },
                )
            except FilterNotFoundError as exc:
                return None, self._ws3c_interpolation_error(
                    "binding.interpolation.filter_not_found",
                    (
                        f"Marker {marker!r} names unknown filter {filter_name!r}; "
                        "supported filters: "
                        + ", ".join(sorted(getattr(exc, "available_pipes", ()) or ()))
                    ),
                    marker=marker,
                    reference=reference,
                    stage_id=stage_id,
                    invocation_index=invocation_index,
                    filter_name=filter_name,
                )
            except (TypeError, ValueError) as exc:
                return None, self._ws3c_interpolation_error(
                    "binding.interpolation.failed",
                    (
                        f"Filter {filter_name!r} in marker {marker!r} failed on "
                        f"the resolved value: {exc}"
                    ),
                    marker=marker,
                    reference=reference,
                    stage_id=stage_id,
                    invocation_index=invocation_index,
                    filter_name=filter_name,
                )
        return current, None

    @staticmethod
    def _ws3a_marker_reference(match: re.Match[str]) -> str:
        first = match.group(1)
        if first is not None:
            return first.strip()
        return (match.group(2) or "").strip()

    def _ws3a_resolve_reference(
        self,
        reference: str,
        *,
        context: PersonaRuntimeContext,
        state: RuntimeState,
        stage_id: str,
        invocation_index: int,
        events: list[RuntimeTraceEvent],
    ) -> tuple[Any, CanonicalError | None, dict[str, Any]]:
        """Resolve one qualified reference through the AD-1 root vocabulary.

        Returns ``(value, error, provenance)``. ``provenance`` carries
        additive binding-provenance metadata (WS3-B condition C-3): identity
        mappings, join identity/strategy/participant selection status. It is
        empty for references with no additional attribution beyond the
        reference itself.
        """
        base_metadata: dict[str, Any] = {
            "reference": reference,
            "stage_id": stage_id,
            "invocation_index": invocation_index,
        }
        if not reference:
            return None, canonical_error(
                code="binding.reference.unresolved_path",
                message="Authored reference marker carries an empty reference path",
                origin="stage_executor",
                metadata={**base_metadata, "root": "", "governance_outcome": "not_applicable"},
            ), {}
        segments = reference.split(".")
        root = segments[0]
        base_metadata["root"] = root
        if root not in WS3A_BINDING_ROOTS:
            return None, canonical_error(
                code="binding.reference.unknown_root",
                message=(
                    f"Unknown binding root {root!r} in reference {reference!r}; "
                    "supported roots: " + ", ".join(sorted(WS3A_BINDING_ROOTS))
                ),
                origin="stage_executor",
                metadata={**base_metadata, "governance_outcome": "not_applicable"},
            ), {}
        # MVP-GOV1-01 / B-G-1: reserved runtime keys are never author-accessible
        # through author-facing bindings, before any governance or lookup.
        for segment in segments:
            if segment in WS3A_RESERVED_KEYS:
                return None, canonical_error(
                    code="runtime.policy.binding_reserved_key",
                    message=(
                        f"Reference {reference!r} addresses reserved runtime key "
                        f"{segment!r}; reserved runtime state is not author-accessible"
                    ),
                    origin="stage_executor",
                    metadata={
                        **base_metadata,
                        "reserved_key": segment,
                        "governance_outcome": "reserved_key_refused",
                    },
                ), {}
        governance_error = self._ws3a_check_root_governance(root, context)
        if governance_error is not None:
            return None, canonical_error(
                code=str(governance_error["code"]),
                message=str(governance_error["message"]),
                origin=str(governance_error["origin"]),
                metadata={**base_metadata, **dict(governance_error.get("metadata", {}))},
            ), {}
        governance_outcome = "allowed"

        # WS3-C: the colon-format suffix is consumed upstream by
        # ``_ws3c_parse_marker_content`` as an ordered filter chain; this
        # method receives only the bare reference path. The former
        # ``binding.reference.filter_deferred`` guard is deliberately
        # superseded (opening record §3.3; supersession recorded in D3).

        def unresolved(reason: str) -> CanonicalError:
            return canonical_error(
                code="binding.reference.unresolved_path",
                message=f"Reference {reference!r} could not be resolved: {reason}",
                origin="stage_executor",
                metadata={**base_metadata, "governance_outcome": governance_outcome},
            )

        if root == "inputs":
            value = self._lookup_path(context.initial_payload, ".".join(segments[1:]))
            if value is None:
                return None, unresolved("no such input value is available"), {}
            return value, None, {}
        if root == "stages":
            if len(segments) < 2:
                return None, unresolved("the stages root requires a stage identifier"), {}
            stage_ref = segments[1]
            outputs, identity_provenance = self._ws3b_resolve_stage_outputs(state, stage_ref)
            if outputs is None:
                return None, unresolved(
                    f"stage {stage_ref!r} has no recorded output; authored stage "
                    f"identities map to plan identifiers of the form "
                    f"'{WS3B_PLAN_STAGE_PREFIX}<authored_id>'"
                ), {}
            value = self._lookup_path(outputs, ".".join(segments[2:]))
            if value is None:
                return None, unresolved(f"stage {stage_ref!r} output has no such field"), {}
            return value, None, identity_provenance
        if root == "error":
            last_error = state.accumulated_outputs.get("__last_error__")
            if last_error is None:
                return None, unresolved("no attributable error is available in this execution"), {}
            value = self._lookup_path(last_error, ".".join(segments[1:]))
            if value is None:
                return None, unresolved("the attributable error has no such field"), {}
            return value, None, {}
        if root == "joins":
            return self._ws3b_resolve_join_reference(
                reference,
                segments=segments,
                state=state,
                base_metadata=base_metadata,
            )
        # WS3-D (D2): the ``memory`` root resolves through the existing
        # governed memory-operation pathway — the same governance preflight,
        # adapter invocation and postflight sanitisation as ``memory_read``
        # bindings. No second resolver and no new admission mechanism.
        if root == "memory":
            return self._ws3d_resolve_memory_reference(
                reference,
                segments=segments,
                unresolved=unresolved,
                context=context,
                state=state,
                stage_id=stage_id,
                invocation_index=invocation_index,
                events=events,
            )
        if root in WS3A_VOCABULARY_ONLY_ROOTS:
            return None, unresolved(
                f"the {root!r} root is reserved in the AD-1 vocabulary and "
                "becomes operational under a separately commissioned workstream"
            ), {}
        return None, unresolved("unsupported binding root"), {}

    def _ws3d_resolve_memory_reference(
        self,
        reference: str,
        *,
        segments: list[str],
        unresolved: Callable[[str], CanonicalError],
        context: PersonaRuntimeContext,
        state: RuntimeState,
        stage_id: str,
        invocation_index: int,
        events: list[RuntimeTraceEvent],
    ) -> tuple[Any, CanonicalError | None, dict[str, Any]]:
        """Resolve ``memory.<scope>.<key>[.<field>...]`` (WS3-D2).

        The accepted reference form is explicit — scope and key are authored;
        there is no default-scope sugar and a reference with fewer than three
        segments fails with ``binding.reference.unresolved_path`` naming the
        required form (via the caller's ``unresolved`` closure so error
        metadata stays byte-consistent with the other roots).

        The read executes through :meth:`_memory_operation` in value mode:
        governance preflight, adapter invocation and postflight sanitisation
        are the same pathway ``memory_read`` bindings use, and the trace
        events join the caller's binding evidence stream.

        Absence classification (commission §8.1):
        ``runtime.memory.not_found`` is the WS3-D *missing* sentinel — never
        a synthetic value; ``runtime.policy.*`` refusals and every other
        memory error propagate as canonical errors (a refusal can never
        become a successful default value — §8.4). A successful read that
        returns ``None`` is an explicit null value; empty strings and
        collections are present, non-absent values.
        """
        if len(segments) < 3:
            return None, unresolved(
                "the memory root requires an explicit "
                "'memory.<scope>.<key>[.<field>...]' reference"
            ), {}
        scope = segments[1]
        key = segments[2]
        result = self._memory_operation(
            operation="read",
            scope=scope,
            payload={"key": key},
            binding={"source": "memory_read", "scope": scope, "query": {"key": key}},
            context=context,
            state=state,
            stage_id=stage_id,
            events=events,
            return_value=True,
        )
        if isinstance(result, Mapping) and set(result.keys()) == {"__binding_error__"}:
            error = dict(result["__binding_error__"])
            code = str(error.get("code") or "")
            if code == "runtime.memory.not_found":
                provenance: dict[str, Any] = {
                    "absence": "missing",
                    "root": "memory",
                    "reference": reference,
                    "memory_scope": scope,
                    "memory_key": key,
                    "stage_id": stage_id,
                    "invocation_index": invocation_index,
                    "governance_outcome": "allowed",
                }
                return _WS3D_MISSING, None, provenance
            # runtime.policy.* refusals and every other operational failure
            # propagate unchanged — never converted into absence or a value.
            return None, error, {}
        value = result
        field_path = ".".join(segments[3:])
        if field_path:
            value = self._lookup_path(value, field_path)
            if value is None:
                return None, unresolved(
                    f"memory value at {scope}.{key} has no such field"
                ), {}
        return value, None, {}

    def _ws3b_resolve_stage_outputs(
        self,
        state: RuntimeState,
        stage_ref: str,
    ) -> tuple[Any, dict[str, Any]]:
        """RC-WS3A-1 / condition C-1: authored stage identity mapping.

        An exact accumulated-outputs key match is authoritative (no
        substitution — the author addressed the runtime result identity
        directly). Otherwise an authored node identity ``X`` maps to the
        plan identifier ``stage_X`` produced by Chord lowering. The mapping
        is recorded in binding provenance; an unmappable identity fails
        loudly upstream (no silent fallback to arbitrary plan ids).
        """
        outputs = state.accumulated_outputs.get(stage_ref)
        if outputs is not None:
            return outputs, {}
        if stage_ref.startswith(WS3B_PLAN_STAGE_PREFIX):
            return None, {}
        plan_stage_id = f"{WS3B_PLAN_STAGE_PREFIX}{stage_ref}"
        mapped = state.accumulated_outputs.get(plan_stage_id)
        if mapped is None:
            return None, {}
        return mapped, {
            "identity_source": "authored_stage_mapping",
            "authored_stage_ref": stage_ref,
            "plan_stage_id": plan_stage_id,
        }

    def _ws3b_resolve_join_reference(
        self,
        reference: str,
        *,
        segments: list[str],
        state: RuntimeState,
        base_metadata: dict[str, Any],
    ) -> tuple[Any, CanonicalError | None, dict[str, Any]]:
        """WS3-B / C-8b: the ``joins.`` root over evidence-derived records.

        Supported paths (commission §3):

        - ``joins.<join_id>.winner`` — winning eligible participant's
          author-facing identity (where the join decision defines one).
        - ``joins.<join_id>.selected`` — mapping of eligible participant
          identity to that participant's result outputs.
        - ``joins.<join_id>.participants[.<pid>[.<field>]]`` — eligible
          participant-qualified results.
        - ``joins.<join_id>.evidence[.<field>...]`` — attributable join
          decision metadata, subject to root governance.

        Eligibility comes exclusively from the recorded join evidence; the
        raw record is never exposed as a category value.
        """
        if len(segments) < 2:
            return None, canonical_error(
                code="binding.reference.unresolved_path",
                message=(
                    f"Reference {reference!r} requires a join identifier; the "
                    "joins root addresses completed parallel joins by their "
                    "authored stage identity"
                ),
                origin="stage_executor",
                metadata={**base_metadata, "governance_outcome": "allowed"},
            ), {}
        join_ref = segments[1]
        record, join_provenance = self._ws3b_join_record(state, join_ref)
        if record is not None:
            join_provenance = {
                **join_provenance,
                "producing_stage": record["plan_stage_id"],
                "join_id": record["join_id"],
            }
        if record is None:
            return None, canonical_error(
                code="binding.reference.unknown_join",
                message=(
                    f"Reference {reference!r} addresses no completed join "
                    f"{join_ref!r}; a joins reference is available only after "
                    "its parallel stage completes, and is addressed by the "
                    "parallel stage's authored identity"
                ),
                origin="stage_executor",
                metadata={
                    **base_metadata,
                    "join_ref": join_ref,
                    "governance_outcome": "allowed",
                },
            ), {}
        if len(segments) < 3:
            return None, canonical_error(
                code="binding.reference.unresolved_path",
                message=(
                    f"Reference {reference!r} requires a result category; "
                    "supported categories: " + ", ".join(sorted(WS3B_JOIN_CATEGORIES))
                ),
                origin="stage_executor",
                metadata={
                    **base_metadata,
                    "join_id": record["join_id"],
                    "governance_outcome": "allowed",
                },
            ), {**join_provenance, "join_id": record["join_id"]}
        category = segments[2]
        category_provenance: dict[str, Any] = {
            **join_provenance,
            "join_id": record["join_id"],
            "join_strategy": record["strategy"],
            "category": category,
        }
        if category == "winner":
            winner_pid = record.get("winner_pid")
            if winner_pid is None:
                return None, canonical_error(
                    code="binding.reference.unresolved_path",
                    message=(
                        f"Reference {reference!r} could not be resolved: the "
                        f"{record['strategy']!r} join recorded no winning "
                        "participant"
                    ),
                    origin="stage_executor",
                    metadata={
                        **base_metadata,
                        **category_provenance,
                        "governance_outcome": "allowed",
                    },
                ), category_provenance
            category_provenance["participant"] = winner_pid
            category_provenance["selection_status"] = "winner"
            return winner_pid, None, category_provenance
        if category in ("selected", "participants"):
            participants = record["selected"]
            remaining = ".".join(segments[3:])
            if remaining:
                pid = segments[3]
                if pid not in participants:
                    eligible = ", ".join(sorted(participants)) or "none"
                    return None, canonical_error(
                        code="binding.reference.unknown_participant",
                        message=(
                            f"Reference {reference!r} addresses participant "
                            f"{pid!r} which is not eligible under the completed "
                            f"{record['strategy']!r} join; eligible participants: "
                            f"{eligible}"
                        ),
                        origin="stage_executor",
                        metadata={
                            **base_metadata,
                            **category_provenance,
                            "participant": pid,
                            "eligible_participants": sorted(participants),
                            "governance_outcome": "allowed",
                        },
                    ), category_provenance
                category_provenance["participant"] = pid
                category_provenance["selection_status"] = "eligible"
                value = self._lookup_path(participants[pid], ".".join(segments[4:]))
                if value is None:
                    return None, canonical_error(
                        code="binding.reference.unresolved_path",
                        message=(
                            f"Reference {reference!r} could not be resolved: "
                            f"participant {pid!r} result has no such field"
                        ),
                        origin="stage_executor",
                        metadata={
                            **base_metadata,
                            **category_provenance,
                            "governance_outcome": "allowed",
                        },
                    ), category_provenance
                return value, None, category_provenance
            return participants, None, category_provenance
        if category == "evidence":
            value = self._lookup_path(record["evidence"], ".".join(segments[3:]))
            if value is None:
                return None, canonical_error(
                    code="binding.reference.unresolved_path",
                    message=(
                        f"Reference {reference!r} could not be resolved: the "
                        "join evidence has no such field"
                    ),
                    origin="stage_executor",
                    metadata={
                        **base_metadata,
                        **category_provenance,
                        "governance_outcome": "allowed",
                    },
                ), category_provenance
            category_provenance["selection_status"] = "evidence"
            return value, None, category_provenance
        return None, canonical_error(
            code="binding.reference.unresolved_path",
            message=(
                f"Reference {reference!r} names unsupported joins category "
                f"{category!r}; supported categories: "
                + ", ".join(sorted(WS3B_JOIN_CATEGORIES))
            ),
            origin="stage_executor",
            metadata={
                **base_metadata,
                "join_id": record["join_id"],
                "governance_outcome": "allowed",
            },
        ), {**join_provenance, "join_id": record["join_id"]}

    def _ws3b_join_record(
        self,
        state: RuntimeState,
        join_ref: str,
    ) -> tuple[Mapping[str, Any] | None, dict[str, Any]]:
        """Locate a completed join record by authored or plan identity.

        Mirrors the ``stages.`` identity posture (RC-WS3A-1): exact record
        key is authoritative; otherwise an authored identity ``X`` maps to
        the parallel stage's plan identifier ``stage_X`` whose recorded join
        id is ``X``. No silent fallback to arbitrary plan ids.
        """
        records = state.accumulated_outputs.get(WS3B_JOIN_RESULTS_KEY)
        if not isinstance(records, Mapping):
            return None, {}
        record = records.get(join_ref)
        if isinstance(record, Mapping):
            return record, {}
        if join_ref.startswith(WS3B_PLAN_STAGE_PREFIX):
            authored = join_ref[len(WS3B_PLAN_STAGE_PREFIX):]
            mapped = records.get(authored)
            if isinstance(mapped, Mapping):
                return mapped, {
                    "identity_source": "authored_join_mapping",
                    "authored_join_ref": join_ref,
                    "join_id": authored,
                }
        return None, {}

    def _ws3a_check_root_governance(
        self,
        root: str,
        context: PersonaRuntimeContext,
    ) -> CanonicalError | None:
        """MVP-GOV1-01: binding-source eligibility via the existing governance locus.

        Consumes ``binding_root_permissions`` from the effective governance
        metadata (GOV-1 determination): absent entry → allowed (explicit
        prohibition only); explicit ``False`` → prohibited; malformed shape →
        fail closed. No new governance authority is introduced here.
        """
        governance = self._effective_governance_metadata(context)
        if "binding_root_permissions" not in governance:
            return None
        permissions = governance.get("binding_root_permissions")
        if not isinstance(permissions, Mapping):
            return canonical_error(
                code="runtime.policy.binding_reference_prohibited",
                message=(
                    "binding_root_permissions governance value is malformed; "
                    "binding resolution fails closed"
                ),
                origin="stage_executor",
                metadata={"root": root, "governance_outcome": "malformed_fail_closed"},
            )
        entry = permissions.get(root)
        if entry is None:
            return None
        if not isinstance(entry, bool):
            return canonical_error(
                code="runtime.policy.binding_reference_prohibited",
                message=(
                    f"binding_root_permissions entry for root {root!r} is "
                    "malformed; binding resolution fails closed"
                ),
                origin="stage_executor",
                metadata={"root": root, "governance_outcome": "malformed_fail_closed"},
            )
        if entry is False:
            return canonical_error(
                code="runtime.policy.binding_reference_prohibited",
                message=(
                    f"Binding root {root!r} is prohibited by governance; the "
                    "dependent operation is not executed"
                ),
                origin="stage_executor",
                metadata={"root": root, "governance_outcome": "prohibited"},
            )
        return None

    def _ws3a_emit_resolved(
        self,
        state: RuntimeState,
        events: list[RuntimeTraceEvent],
        stage_id: str,
        *,
        reference: str,
        resolved: Any,
        invocation_index: int,
        extra: Mapping[str, Any] | None = None,
    ) -> None:
        root = reference.split(".", 1)[0]
        metadata: dict[str, Any] = {
            "reference": reference,
            "root": root,
            "resolved_type": type(resolved).__name__,
            "invocation_index": invocation_index,
            "origin": "authored_marker",
            "governance_outcome": "allowed",
        }
        # WS3-B condition C-3: additive provenance (identity mappings, join
        # identity/strategy/participant selection status) merges into the
        # existing binding_resolved event — no trace-vocabulary change.
        if extra:
            metadata.update(dict(extra))
        self._emit_event(
            state,
            events,
            event_kind="binding_resolved",
            source="stage_executor",
            stage_id=stage_id,
            metadata=metadata,
        )

    def _ws3a_emit_refusal(
        self,
        events: list[RuntimeTraceEvent],
        state: RuntimeState,
        stage_id: str,
        error: CanonicalError,
        *,
        reference: str,
        invocation_index: int,
    ) -> None:
        root = reference.split(".", 1)[0] if reference else ""
        self._emit_event(
            state,
            events,
            event_kind="binding_refused",
            source="stage_executor",
            stage_id=stage_id,
            metadata={
                "reference": reference,
                "root": root,
                "code": error["code"],
                "invocation_index": invocation_index,
                "governance_outcome": dict(error.get("metadata", {})).get(
                    "governance_outcome", "refused"
                ),
            },
        )
        # GOV1-07: the refusal is attributable — policy-coded refusals also
        # emit the existing policy_violation evidence event.
        self._emit_error(events, state, stage_id, error)

    def _render_prompt(self, template: str, bindings: Mapping[str, Any]) -> str:
        field_names = [field_name for _, field_name, _, _ in Formatter().parse(template) if field_name]
        values = {name: bindings.get(name, "") for name in field_names}
        return template.format_map(values)

    def _request_policies(
        self,
        plan: ExecutablePlan,
        stage_id: str,
        tool_id: str,
    ) -> dict[str, Any]:
        policies: dict[str, Any] = {}
        stage_policy = plan.stage_policies.get(stage_id)
        if isinstance(stage_policy, StagePolicy):
            policies["stage"] = to_canonical_dict({"value": stage_policy})["value"]
        elif isinstance(stage_policy, Mapping):
            policies["stage"] = dict(stage_policy)
        tool_policy = plan.tool_policies.get(tool_id)
        if isinstance(tool_policy, ToolPolicy):
            policies["tool"] = to_canonical_dict({"value": tool_policy})["value"]
        elif isinstance(tool_policy, Mapping):
            policies["tool"] = dict(tool_policy)
        return policies

    def _redaction_metadata(self, config: Mapping[str, Any]) -> Mapping[str, str] | None:
        raw = config.get("redaction_metadata")
        if not isinstance(raw, Mapping):
            return None
        return {str(key): str(value) for key, value in raw.items()}

    def _validate_max_stage_count(
        self,
        context: PersonaRuntimeContext,
        state: RuntimeState,
        stage_id: str,
    ) -> CanonicalError | None:
        governance_metadata = self._effective_governance_metadata(context)
        max_stages = int(governance_metadata.get("max_stages_executed", 100))
        if state.stage_counter <= max_stages:
            return None
        return canonical_error(
            code="runtime.policy.max_stage_limit_exceeded",
            message=f"Stage {stage_id!r} exceeded max_stages_executed={max_stages}",
            origin="stage_executor",
            metadata={"stage_id": stage_id, "max_stages_executed": max_stages},
        )

    def _effective_governance_metadata(self, context: PersonaRuntimeContext) -> Mapping[str, Any]:
        # G3-R1 runtime context compatibility: stage execution accepts
        # ungoverned contexts and consults default posture only when explicit
        # governance metadata is absent.
        explicit = dict(context.governanceMetadata)
        if explicit:
            return explicit
        defaults = dict(context.default_governanceMetadata)
        return defaults

    def _validate_circuit_breaker(
        self,
        plan: ExecutablePlan,
        state: RuntimeState,
        stage_id: str,
    ) -> CanonicalError | None:
        policy = plan.stage_policies.get(stage_id)
        enabled = False
        if isinstance(policy, StagePolicy):
            enabled = policy.circuit_breaker_enabled
        elif isinstance(policy, Mapping):
            enabled = bool(policy.get("circuit_breaker_enabled", False))
        if not enabled:
            return None

        policy_state = state.accumulated_outputs.get("_policy_state")
        if not isinstance(policy_state, dict):
            return None
        stage_state = policy_state.get(stage_id)
        if not isinstance(stage_state, dict) or not stage_state.get("circuit_open"):
            return None
        return canonical_error(
            code="runtime.policy.circuit_breaker_open",
            message=f"Stage {stage_id!r} is blocked by an open circuit breaker",
            origin="stage_executor",
            metadata={"stage_id": stage_id},
        )

    def _record_circuit_breaker_outcome(
        self,
        plan: ExecutablePlan,
        state: RuntimeState,
        stage_id: str,
        result: StageResult,
    ) -> None:
        policy = plan.stage_policies.get(stage_id)
        enabled = False
        if isinstance(policy, StagePolicy):
            enabled = policy.circuit_breaker_enabled
        elif isinstance(policy, Mapping):
            enabled = bool(policy.get("circuit_breaker_enabled", False))
        if not enabled or result.status != "error":
            return

        policy_state = state.accumulated_outputs.get("_policy_state")
        if not isinstance(policy_state, dict):
            policy_state = {}
            state.accumulated_outputs["_policy_state"] = policy_state
        stage_state = policy_state.get(stage_id)
        if not isinstance(stage_state, dict):
            stage_state = {}
            policy_state[stage_id] = stage_state
        stage_state["circuit_open"] = True

    def _max_retries_for_stage(
        self,
        plan: ExecutablePlan,
        stage_id: str,
    ) -> int:
        policy = plan.stage_policies.get(stage_id)
        if isinstance(policy, StagePolicy):
            return policy.max_retries
        if isinstance(policy, Mapping):
            return int(policy.get("max_retries", 0))
        return 0

    def _should_retry(
        self,
        result: StageResult,
        retry_attempt: int,
        max_retries: int,
    ) -> bool:
        if result.status != "error":
            return False
        if retry_attempt >= max_retries:
            return False
        return not self._contains_policy_error(result.errors)

    def _contains_policy_error(self, errors: list[CanonicalError]) -> bool:
        return any(str(error.get("code", "")).startswith("runtime.policy.") for error in errors)

    def _result_from_error(
        self,
        state: RuntimeState,
        stage_id: str,
        error: CanonicalError,
    ) -> StageResult:
        events: list[RuntimeTraceEvent] = []
        self._emit_error(events, state, stage_id, error)
        return StageResult(status="error", errors=[error], events=events)

    def _policy_error_result(
        self,
        state: RuntimeState,
        stage_id: str,
        *,
        origin: str,
        code: str,
        message: str,
    ) -> StageResult:
        error = canonical_error(
            code=code,
            message=message,
            origin=origin,
            metadata={"stage_id": stage_id},
        )
        return self._result_from_error(state, stage_id, error)

    def _emit_error(
        self,
        events: list[RuntimeTraceEvent],
        state: RuntimeState,
        stage_id: str,
        error: CanonicalError,
    ) -> None:
        source = self._source_for_origin(str(error["origin"]))
        # P0‑Prime ingress+gating remediation: ingress must not become terminal
        # due to early policy signals before governor/safety stages.
        is_ingress_stage = stage_id.strip().lower() == "ingress"
        if str(error["code"]).startswith("runtime.policy.") and not is_ingress_stage:
            self._emit_event(
                state,
                events,
                event_kind="policy_violation",
                source=source,
                stage_id=stage_id,
                metadata={"code": error["code"], "severity": error["severity"]},
            )
        self._emit_event(
            state,
            events,
            event_kind="error_raised",
            source=source,
            stage_id=stage_id,
            metadata={"code": error["code"], "origin": error["origin"]},
        )

    def _emit_event(
        self,
        state: RuntimeState,
        events: list[RuntimeTraceEvent],
        event_kind: str,
        source: RuntimeTraceEventSource,
        stage_id: str,
        metadata: Mapping[str, Any],
    ) -> None:
        state.logical_time += 1
        event: RuntimeTraceEvent = {
            "event_id": f"{stage_id}:{state.logical_time:08d}:{event_kind}",
            "event_kind": event_kind,
            "source": source,
            "logical_time": state.logical_time,
            "metadata": canonical_payload({"stage_id": stage_id, **dict(metadata)}),
        }
        events.append(event)

    def _append_memory_delta(
        self,
        state: RuntimeState,
        stage_id: str,
        *,
        operation: str,
        payload: Mapping[str, Any],
    ) -> None:
        state.memory_deltas.setdefault(stage_id, [])
        state.memory_deltas[stage_id].append(
            canonical_payload({"kind": operation, **dict(payload)})
        )

    def _lookup_path(self, value: Any, path: str) -> Any:
        if not path:
            return value
        current = value
        for segment in path.split("."):
            if isinstance(current, Mapping):
                current = current.get(segment)
            else:
                return None
        return current

    def _extract_binding_error(self, value: Any) -> CanonicalError | None:
        if isinstance(value, Mapping):
            marker = value.get("__binding_error__")
            if isinstance(marker, Mapping):
                return dict(marker)
            for nested_value in value.values():
                nested_error = self._extract_binding_error(nested_value)
                if nested_error is not None:
                    return nested_error
        if isinstance(value, list):
            for nested_value in value:
                nested_error = self._extract_binding_error(nested_value)
                if nested_error is not None:
                    return nested_error
        return None

    def _source_for_origin(self, origin: str) -> RuntimeTraceEventSource:
        mapping: dict[str, RuntimeTraceEventSource] = {
            "memory_adapter": "memory_adapter",
            "provider_adapter": "provider_adapter",
            "router": "router",
            "runtime": "runtime",
            "stage_executor": "stage_executor",
            "tool_invoker": "tool_invoker",
        }
        return mapping.get(origin, "stage_executor")


__all__ = [
    "DefaultStageExecutor",
    "PredicateEvaluatorProtocol",
    "StageExecutor",
    "ToolInvokerProtocol",
]
