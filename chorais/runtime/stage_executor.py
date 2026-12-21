from __future__ import annotations

import ast as _python_ast
import math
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

# EMR-I (AUTHORITY-CHORAIS-MVP-ER-01-EMR-I-CERTIFIED-SURFACE-AND-STORAGE-
# DETERMINATION-01 §5.2): the execution-scoped accepted-output journal is a
# permitted EMR-I implementation surface. It imports stdlib plus the existing
# chorais.natos.execution_identity identity machinery only — no initialisation
# cycle. Read-side replay consumption (EMR-II) is deliberately NOT wired
# anywhere here; replay surfaces remain unchanged.
from .canonical import canonical_digest
from .accepted_output_journal import (
    build_accepted_output_record,
    error_termination_record,
    iteration_record,
    journal_for_execution,
    publication_record,
    CollectiveOutcomeRecord,
    CollectiveResultRecord,
    ErrorTerminationRecord as JournalledErrorTermination,
    GovernanceEvidenceRecord as JournalledGovernanceEvidence,
    output_digest,
    IterationRecord,
    PublicationRecord,
)
# WS6-D D4b (commission AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D4B-CCE-
# INTEGRATION-AND-THREE-MODE-ACCEPTANCE-COMMISSION-01): bounded consumer-side
# CCE adapter. Module-level import is cycle-safe: ``cce_adapter`` imports only
# ``.accepted_output_journal`` (plus stdlib) and never this module; the CCE
# engine itself is imported lazily inside the adapter and remains
# byte-identical (D4B-AC01). No second consensus engine is introduced.
from .cce_adapter import (
    AdapterContractError,
    build_cce_candidates,
    detect_top_group,
    invoke_cce,
    project_decision,
    typed_compare,
)
# WS6-D D2-L3 (COMMISSION-02 §8, IMP-04/IMP-05): typed scalar expression
# evaluation and immutable lexical binding scopes. Module-level import is
# cycle-safe: expression_evaluator imports only .uses_resolution (which
# imports stdlib plus .errors).
from .expression_evaluator import (
    ExpressionEvaluationError,
    LexicalScope,
    _gate_computed_index_value,
    evaluate_binding_declaration,
    evaluate_expression_operand,
)
# D2-L3 binding evidence carries the accepted L2 typed-value categories.
from .uses_resolution import _type_category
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
    governance_evidence_record,
    governance_policy_attribution,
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

# WS6-A: a cluster stage stashes its authored-cluster execution provenance
# under this stage_locals key; ``execute`` pops it into the ``stage_end``
# event metadata. Same precedent as the WS-4/WS5-A keys above — the frozen
# trace-event vocabulary is unchanged (no new event kind).
WS6A_CLUSTER_PROVENANCE_KEY = "__ws6a_cluster_provenance__"

# WS6-C M3 (D-8): strict zero-based sequence-index segment for alias-indexed
# member-output references (``…outputs.0.statement``). Only canonical decimal
# forms index — leading zeros, signs and decimal points never do; strings,
# bytes and bytearrays are never indexable. Out-of-range indexes resolve to
# None and fail loudly at the existing WS-3 unresolved-path boundary.
WS6C_SEQUENCE_INDEX_RE = re.compile(r"^(0|[1-9][0-9]*)$")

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


# WS6-C M6 governed collective agreement (commission §3.3; M5 disposition
# §5): runtime-local deterministic agreement over validated structured
# member contributions. The procedure vocabulary is CLOSED; unsupported
# procedures fail explicitly. No consensus-engine wiring, weighted voting,
# blocking veto or privileged Arbiter/Chairman authority is authorised
# (O-R10; pause #5 remains binding).
WS6C_AGREEMENT_PROCEDURES: frozenset[str] = frozenset(
    {"first_non_empty", "unanimous_agreement", "majority_agreement"}
)
WS6C_AGREEMENT_KEYS: frozenset[str] = frozenset(
    {"procedure", "decision_field", "abstain_value", "dissent_field"}
)

# WS6-D D1 (commission AUTHORITY-CHORAIS-MVP-ER-01-WS6D-CERTIFIED-
# IMPLEMENTATION-AND-MILESTONE-EXECUTION-COMMISSION-01 §5; D0 design package
# D02/D03): authored institutional-identity configuration vocabularies. The
# mode, strategy and projection vocabularies are CLOSED; unsupported values
# fail closed before any member dispatch. D1 validates and records the
# authored contract only — three-mode behavioural execution, CCE wiring,
# conflict-resolution adjudication and multi-round deliberation remain
# unauthorised until their milestones (D4b/D5); a validated contract fails
# the stage closed at the interim gate (``collective_decision_not_active``).
WS6D_DECISION_MODES: frozenset[str] = frozenset(
    {"cce_only", "equal_voice", "both"}
)
WS6D_COLLECTIVE_DECISION_KEYS: frozenset[str] = frozenset(
    {
        "mode",
        "chairman",
        "equal_voice",
        "cce",
        "decision_projection",
        "conflict_resolution",
    }
)
WS6D_CONFLICT_RESOLUTION_KEYS: frozenset[str] = frozenset(
    {"strategy", "arbiter", "max_rounds"}
)
WS6D_CONFLICT_STRATEGIES: frozenset[str] = frozenset(
    {"fail_explicit", "bounded_deliberation", "appointed_arbiter", "escalation"}
)
WS6D_CCE_KEYS: frozenset[str] = frozenset({"ranking_policy"})
WS6D_DECISION_PROJECTION_KEYS: frozenset[str] = frozenset({"field", "comparison"})
WS6D_DECISION_PROJECTION_COMPARISONS: frozenset[str] = frozenset({"typed_exact"})
# D0 D04 (Equal-Voice compatibility contract): the WS6-D Equal-Voice
# procedure vocabulary is closed to the two agreement procedures; the M6
# ``first_non_empty`` default is NOT accepted inside a WS6-D
# equal_voice sub-block (it would silently preserve non-deliberative
# semantics under an authored deliberative mode).
WS6D_EQUAL_VOICE_PROCEDURES: frozenset[str] = frozenset(
    {"unanimous_agreement", "majority_agreement"}
)

# WS6-D D4a (commission AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D4A-WEIGHTED-
# AGREEMENT-AND-GOVERNED-VETO-IMPLEMENTATION-COMMISSION-01): bounded weighted
# agreement and governed veto vocabularies. Weighted agreement is a SEPARATE
# Equal-Voice procedure authored inside the ``equal_voice`` sub-block; the
# WS6-C M6 agreement vocabulary, the ``first_non_empty`` default pathway and
# the CCE consensus engine remain untouched (AC03/AC19). Weights are always
# explicit (``explicit_member_weights``); veto requires an explicitly authored
# policy; silent first-match, implicit weighting and implicit veto are all
# prohibited (D-4/D-6 of the D4a commission).
WS6D_WEIGHTED_PROCEDURES: frozenset[str] = frozenset({"weighted_majority"})
WS6D_WEIGHTED_AGREEMENT_KEYS: frozenset[str] = frozenset(
    WS6C_AGREEMENT_KEYS | {"weighting", "veto"}
)
WS6D_WEIGHTING_KEYS: frozenset[str] = frozenset({"policy", "members"})
WS6D_WEIGHTING_POLICIES: frozenset[str] = frozenset({"explicit_member_weights"})
WS6D_VETO_KEYS: frozenset[str] = frozenset({"enabled", "policy", "threshold"})
WS6D_VETO_POLICIES: frozenset[str] = frozenset({"member_dissent_threshold"})
# WS6-D D4b: closed ranking-to-decision policy vocabulary. A referenced
# ranking policy must be authorised BEFORE any CCE ranking can be translated
# into a collective decision; an unrecognised policy is an explicit
# ``NO_AGREEMENT`` / ``cce_ranking_policy_unavailable`` outcome — never an
# invented policy, never an implicit first-match and never random selection
# (commission §5.2; D4b binding decision 12). D1 validation still accepts any
# non-empty string policy identity; authorisation is enforced here at
# dispatch, before engine invocation.
WS6D_CCE_RANKING_POLICIES: frozenset[str] = frozenset(
    {"highest_rank_to_typed_decision"}
)
# WS6-D D5 (commission AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D5-MULTIROUND-
# DELIBERATION-IMPLEMENTATION-PLAN-AND-ACCEPTANCE-01 §3/§6/§7): closed
# institutional permission vocabularies and appointment keys. Chairman
# authority is procedural only (``manage_rounds``); Arbiter authority is
# bounded to the explicitly authorised conflict classes. No privilege is
# ever inferred from a persona name, an unknown permission fails validation
# BEFORE any member dispatch, and a duplicate permission entry fails rather
# than silently collapsing (R-D5-04; Q-D4A-1 lesson applied to authority).
WS6D_CHAIRMAN_PERMISSIONS: frozenset[str] = frozenset({"manage_rounds"})
WS6D_ARBITER_PERMISSIONS: frozenset[str] = frozenset(
    {"resolve_model_conflict", "resolve_deadlock", "resolve_no_agreement"}
)
WS6D_INSTITUTIONAL_APPOINTMENT_KEYS: frozenset[str] = frozenset(
    {"member_alias", "authority"}
)
# D5 round-identity convention (plan §5): zero-based round indices; the
# initial evaluation is round 0, so a three-round ceiling permits rounds
# 0, 1 and 2 — never four evaluations.
WS6D_DELIBERATION_CONFLICT_CLASSES: frozenset[str] = frozenset(
    {"NO_AGREEMENT", "DEADLOCK", "MODEL_CONFLICT"}
)
WS6D_DELIBERATION_ARBITER_PERMISSION_BY_CLASS: dict[str, str] = {
    "MODEL_CONFLICT": "resolve_model_conflict",
    "DEADLOCK": "resolve_deadlock",
    "NO_AGREEMENT": "resolve_no_agreement",
}
# D0 decision-outcome vocabulary (D0 design package; Addendum §3): the closed
# eight-status decision vocabulary. D4a exercises the equal_voice subset
# (DECIDED/NO_AGREEMENT/DEADLOCK/VETOED); the remaining statuses are
# reserved to their authorised milestones (MODEL_CONFLICT/ESCALATED etc.) and
# INVALID_CONFIGURATION remains a pre-dispatch failure, never an outcome.
WS6D_DECISION_STATUSES: frozenset[str] = frozenset(
    {
        "DECIDED",
        "NO_AGREEMENT",
        "DEADLOCK",
        "MODEL_CONFLICT",
        "VETOED",
        "ESCALATED",
        "AUTHORITY_UNAVAILABLE",
        "CEILING_EXCEEDED",
    }
)
WS6D_COLLECTIVE_OUTCOME_SCHEMA_VERSION = "ws6d-collective-outcome:1.0"


def _ws6c_decision_value_type(value: Any) -> str:
    """Classify an authored decision value's type.

    Mirrors the WS6-B selected-value classification (boolean is classified
    before integer because ``bool`` is an ``int`` subclass); the two paths
    stay textually independent so the accepted default path is never
    refactored under this milestone.
    """
    if value is None:
        return "null"
    if isinstance(value, bool):
        return "boolean"
    if isinstance(value, int):
        return "integer"
    if isinstance(value, float):
        return "number"
    if isinstance(value, str):
        return "string"
    if isinstance(value, Mapping):
        return "object"
    if isinstance(value, list):
        return "array"
    return type(value).__name__


def _ws6c_truthy(value: Any) -> bool:
    """Deterministic dissent truthiness.

    Only ``None``, ``False``, the empty string and empty containers are
    falsy. ``0`` and ``0.0`` are authored non-null values, not absences, and
    are therefore truthy; a non-empty string such as ``"false"`` is likewise
    truthy (no string-coercion semantic is authorised).
    """
    if value is None:
        return False
    if value is False:
        return False
    if isinstance(value, str) and value == "":
        return False
    if isinstance(value, list) and not value:
        return False
    if isinstance(value, Mapping) and not value:
        return False
    return True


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
# WS-LE LE-M1 (GOLD08): innermost balanced bracket groups inside marker base
# paths. The group excludes brackets, so the FIRST round matches only
# bracket groups with no nested brackets; deeper nesting resolves over
# successive rounds (inner ordinals are spliced before outer groups match).
WSLE_INNERMOST_BRACKET_RE = re.compile(r"\[((?:\[\]|[^\]\[])*)\]")
# Bound on successive innermost-first rewrite rounds (defensive; authored
# computed indices are expected at depth 1, recursion through dotted
# WS-3-rooted operands is bounded by the same expression machinery).
WSLE_COMPUTED_INDEX_MAX_REWRITE_ROUNDS = 8
# Canonical non-negative integer literal (no leading zero, no sign).
WSLE_CANONICAL_INDEX_RE = re.compile(r"0|[1-9][0-9]*")
# Bare lexical binding name (same identifier shape as authored lets).
WSLE_LEXICAL_NAME_RE = re.compile(r"[A-Za-z_][A-Za-z0-9_]*")
# WS-LE LE-M2: ``definitions`` joins the operational AD-1 root vocabulary as
# the read-only consumption root for the execution-scoped immutable define
# publication namespace; resolution flows through the unchanged single WS-3
# resolver (``_ws3a_resolve_reference``), subject to the same governance
# preflight as every other root.
WS3A_BINDING_ROOTS = frozenset({"inputs", "stages", "joins", "memory", "error", "definitions"})


def _is_reserved_publication_name(name: str) -> bool:
    """True when a define publication name is reserved (WS-LE LE-M2).

    Reserved shapes: the reserved runtime-key prefix (``__``) and the WS-3
    binding-root vocabulary itself (``inputs``/``stages``/``joins``/
    ``memory``/``error``/``definitions``). Publications cannot shadow the
    reserved namespaces they are consumed through.
    """

    return name.startswith("__") or name in WS3A_BINDING_ROOTS
# Vocabulary-only roots (historical). ``joins`` became operational under
# WS3-B and ``memory`` became operational under WS3-D, so the set is now
# empty. The constant is retained as an accepted WS3-A surface; the memory
# routing lives in ``_ws3a_resolve_reference`` (WS3-D2).
WS3A_VOCABULARY_ONLY_ROOTS = frozenset()
# B-G-1: reserved runtime keys are never author-accessible through
# author-facing bindings, regardless of governance posture.
# WS6-D D2-L3 (COMMISSION-02 §8.4): per-stage immutable lexical binding
# channel, stored in ``stage_locals`` under this reserved key. Values are
# typed, source-ordered and provenance-bearing; the key never escapes the
# stage (``stage_locals`` is cleared at stage end).
LEXICAL_BINDINGS_KEY = "__lexical_bindings__"
# WS6-D D2-L4 (COMMISSION-02 §§9–11, IMP-07): invocation rows staged by the
# conditional pre-pass under this reserved stage-locals key and consumed by
# the sequential tool-stage executor in the SAME execution attempt. Only the
# SELECTED branch contributes rows (unselected branches are never walked —
# zero provider calls, zero side effects, no bindings published); the key
# never escapes the stage (``stage_locals`` is cleared at stage end).
CONDITIONAL_ROWS_KEY = "__conditional_rows__"
# WS-LE LE-M2 (commission AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M2-IMMUTABLE-
# DEFINE-PUBLICATION-IMPLEMENTATION-AND-ACCEPTANCE-COMMISSION-01): the
# execution-scoped immutable publication namespace, stored in accumulated
# outputs under this reserved key as ``{name: {value, type, stage_id,
# source_order, execution_id, provenance, digest}}``. Values are published
# exactly once by authored ``define`` statements (single assignment;
# duplicate publication fails closed; no last-write-wins) and are consumed
# downstream through the ``definitions`` WS-3 root. The namespace is
# execution-scoped: it never escapes the originating execution and never
# persists across executions (no hidden memory write, no mutable globals).
DEFINITIONS_PUBLICATIONS_KEY = "__definitions__"
# WS-LE LE-M3 (commission AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M3-BOUNDED-
# ITERATION-AND-WITH-REALISATION-IMPLEMENTATION-COMMISSION-01): invocation
# rows staged by the for-each pre-pass under this reserved stage-locals key,
# consumed by the sequential tool-stage executor in the SAME execution
# attempt. The key never escapes the stage (``stage_locals`` is cleared at
# stage end).
FOREACH_ROWS_KEY = "__foreach_rows__"
# WS-LE LE-M3: persona-scoped with fan-out rows staged under this reserved
# stage-locals key, consumed identically. The key never escapes the stage.
WITH_ROWS_KEY = "__with_rows__"
# WS-LE LE-M3 (BOUND06/DARK05): bounded-iteration ceiling. A for-each input
# collection with more elements than this ceiling fails closed BEFORE any
# iteration executes; no unbounded iteration is authorised.
WSLE_FOREACH_MAX_ITERATIONS = 1000

WS3A_RESERVED_KEYS = frozenset(
    {
        "_policy_state",
        "__last_error__",
        "__memory_ops__",
        "__binding_error__",
        "__tool_call_count__",
        "__ws4_join_evidence__",
        "__ws3b_join_results__",
        # WS6-D D2-L3: the lexical binding channel is reserved author-facing
        # carriage (B-G-1); authors address bound values by name through the
        # expression evaluator, never through stage_locals paths.
        LEXICAL_BINDINGS_KEY,
        # WS6-D D2-L4: the selected-branch conditional-row channel is equally
        # reserved author-facing carriage (B-G-1); branch rows reach the tool
        # executor only through this key, never through author-facing paths.
        CONDITIONAL_ROWS_KEY,
        # WS-LE LE-M2: the execution-scoped define publication namespace is
        # reserved author-facing carriage (B-G-1); published values are
        # addressed by name through the ``definitions`` WS-3 root only.
        DEFINITIONS_PUBLICATIONS_KEY,
        # WS-LE LE-M3: the for-each row and with fan-out row channels are
        # equally reserved author-facing carriage (B-G-1); iteration and
        # fan-out rows reach the tool executor only through these keys, never
        # through author-facing paths.
        FOREACH_ROWS_KEY,
        WITH_ROWS_KEY,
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
    # WS6-A: optional RuntimeGovernanceEnvelope injection for cluster-stage
    # ceiling evaluation (test seam for tighter ceilings, e.g. CLU-A05).
    # When unset, a defaults-based envelope (RUNTIME_GOVERNANCE_SCHEMA_VERSION
    # runtime_version, RuntimeCeilings defaults) is constructed lazily at the
    # cluster dispatch boundary — the canonical run_chord construction site
    # takes this lazy-defaults path. No new governance engine is introduced;
    # the accepted CeilingEvaluationEngine is reused unchanged.
    runtime_governance_envelope: Any | None = None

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
            # D2-L3 (COMMISSION-02 §8.4): authored ``let`` bindings evaluate
            # before the guarded stage body and OUTSIDE the generic exception
            # guard, so a typed binding failure keeps its machine-readable
            # classification instead of collapsing into
            # ``runtime.stage.unexpected_exception``. Bindings re-evaluate on
            # every retry attempt because ``stage_locals`` resets above.
            binding_events: list[RuntimeTraceEvent] = []
            # D2-L4 (COMMISSION-02 §9): binding evaluation now returns the
            # stage lexical scope even when the stage authors no ``let``
            # declarations, because conditional conditions evaluate against
            # that scope.
            binding_error, stage_scope = self._evaluate_stage_bindings(
                context=context, state=state, stage=stage, events=binding_events
            )
            if binding_error is not None:
                result = StageResult(status="error", errors=[binding_error], events=binding_events)
            else:
                # D2-L4 (COMMISSION-02 §§9–11): the conditional pre-pass
                # evaluates conditions and selected-branch bindings OUTSIDE
                # the generic exception guard (same rationale as bindings: a
                # typed conditional failure keeps its machine-readable
                # classification) and stages the selected branch's invocation
                # rows BEFORE any row executes. An invalid condition fails
                # the stage before either branch body runs (F-C27);
                # unselected branches are never walked. Re-evaluated per
                # retry attempt because ``stage_locals`` resets above.
                conditional_error = self._evaluate_stage_conditionals(
                    context=context,
                    state=state,
                    stage=stage,
                    stage_scope=stage_scope,
                    events=binding_events,
                )
                if conditional_error is not None:
                    result = StageResult(
                        status="error", errors=[conditional_error], events=binding_events
                    )
                else:
                    # WS-LE LE-M3 (commission §14/§17): the for-each and
                    # with pre-passes evaluate their collections/persona
                    # rosters, bind immutable per-iteration lexical scopes
                    # and stage ALL governed invocation rows OUTSIDE the
                    # generic exception guard (same rationale as bindings
                    # and conditionals: a typed iteration failure keeps its
                    # machine-readable classification) and BEFORE any row
                    # executes. Re-evaluated per retry attempt because
                    # ``stage_locals`` resets above.
                    foreach_error = self._evaluate_stage_foreach(
                        context=context,
                        state=state,
                        stage=stage,
                        stage_scope=stage_scope,
                        events=binding_events,
                    )
                    if foreach_error is not None:
                        result = StageResult(
                            status="error", errors=[foreach_error], events=binding_events
                        )
                    else:
                        with_error = self._evaluate_stage_with_blocks(
                            context=context,
                            state=state,
                            stage=stage,
                            events=binding_events,
                        )
                        if with_error is not None:
                            result = StageResult(
                                status="error",
                                errors=[with_error],
                                events=binding_events,
                            )
                        else:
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
                                result = StageResult(
                                    status="error", errors=[error], events=retry_events
                                )
                                # WS-7 W7-M3 evidence-only: the raised error is
                                # attributed at its origin boundary. The exception
                                # CLASS NAME is the deterministic original diagnostic
                                # identity (no fabricated code); each retry attempt
                                # raises a distinct event (event_sequence). No
                                # retry/recovery behaviour changes.
                                self._ws7_record_error_termination(
                                    context,
                                    stage_id=stage_id,
                                    invocation_index=0,
                                    event_kind="error_raised",
                                    canonical_error_code="runtime.stage.unexpected_exception",
                                    severity="error",
                                    origin_subsystem="stage",
                                    origin_execution_scope="stage",
                                    causal_chain_reference=(
                                        "error-origin:stage:runtime.stage.unexpected_exception:"
                                        f"{exc.__class__.__name__}"
                                    ),
                                    original_error_code=exc.__class__.__name__,
                                    governance_disposition="admitted",
                                )
                            # D2-L3 (L3-AC11): successful binding evaluation carries
                            # its ``binding_resolved`` evidence ahead of the body
                            # events so post-stage replay evidence is complete; the
                            # retry loop re-emits per attempt because
                            # ``binding_events`` is local.
                            # D2-L4: conditional-condition and branch-binding
                            # evidence ride the same prepended event list.
                            # WS-LE LE-M3: for-each collection/item and with roster
                            # evidence rides the same prepended event list.
                            result.events = [*binding_events, *result.events]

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
        cluster_provenance = state.stage_locals.pop(WS6A_CLUSTER_PROVENANCE_KEY, None)
        if cluster_provenance is not None:
            stage_end_metadata["cluster_provenance"] = cluster_provenance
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
        # D2-L4 (COMMISSION-02 §9.3): staged conditional rows execute ONLY on
        # the sequential tool-stage path. A non-tool stage (or a parallel-
        # block stage, which dispatches through the existing parallel
        # coordinator, not the sequential row loop) would silently drop the
        # staged rows — a silent executable-construct disappearance (EBC-1)
        # — so conditional carriage fails the stage closed here, before any
        # dispatch. Sequential conditional execution is the accepted D2-L4
        # contract; conditional parallel lowering is not authorised.
        if CONDITIONAL_ROWS_KEY in state.stage_locals and (
            stage.stage_type != "tool"
            or (isinstance(parallel_invocations, (list, tuple)) and parallel_invocations)
        ):
            return StageResult(
                status="error",
                errors=[
                    canonical_error(
                        code="runtime.stage.conditional_rows_unsupported_stage_type",
                        message=(
                            f"Stage {stage.stage_id!r} carries conditional "
                            "execution rows but its stage type "
                            f"{stage.stage_type!r} does not execute them "
                            "sequentially; authored branch rows are not "
                            "silently discarded"
                        ),
                        origin="stage_executor",
                        metadata={
                            "stage_id": stage.stage_id,
                            "stage_type": stage.stage_type,
                        },
                    )
                ],
            )
        # WS-LE LE-M3 (commission §14): staged for-each and with fan-out rows
        # execute ONLY on the sequential tool-stage path, exactly mirroring
        # the D2-L4 conditional-row guard above. A non-tool stage (or a
        # parallel-block stage) would silently drop the staged rows — a
        # silent executable-construct disappearance (EBC-1) — so the
        # carriage fails the stage closed here, before any dispatch. No
        # implicit parallel fan-out is authorised.
        if FOREACH_ROWS_KEY in state.stage_locals and (
            stage.stage_type != "tool"
            or (isinstance(parallel_invocations, (list, tuple)) and parallel_invocations)
        ):
            return StageResult(
                status="error",
                errors=[
                    canonical_error(
                        code="runtime.stage.foreach_rows_unsupported_stage_type",
                        message=(
                            f"Stage {stage.stage_id!r} carries for-each "
                            "iteration rows but its stage type "
                            f"{stage.stage_type!r} does not execute them "
                            "sequentially; authored iteration rows are not "
                            "silently discarded"
                        ),
                        origin="stage_executor",
                        metadata={
                            "stage_id": stage.stage_id,
                            "stage_type": stage.stage_type,
                        },
                    )
                ],
            )
        if WITH_ROWS_KEY in state.stage_locals and (
            stage.stage_type != "tool"
            or (isinstance(parallel_invocations, (list, tuple)) and parallel_invocations)
        ):
            return StageResult(
                status="error",
                errors=[
                    canonical_error(
                        code="runtime.stage.with_rows_unsupported_stage_type",
                        message=(
                            f"Stage {stage.stage_id!r} carries with fan-out "
                            "rows but its stage type "
                            f"{stage.stage_type!r} does not execute them "
                            "sequentially; authored fan-out rows are not "
                            "silently discarded"
                        ),
                        origin="stage_executor",
                        metadata={
                            "stage_id": stage.stage_id,
                            "stage_type": stage.stage_type,
                        },
                    )
                ],
            )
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
        if stage_type == "cluster":
            return self._execute_cluster_stage(context, plan, state, stage)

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
        reserved ``__authored_persona__`` carriage argument — to the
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
        # WS6-C M3 (D-3/D-4): the alias and logical member-ID carriage keys
        # join the same lazy-import boundary.
        from chord.ir.effective_builder import (
            AUTHORED_PERSONA_ALIAS_CARRIAGE_KEY,
            AUTHORED_PERSONA_ARGUMENT_KEY,
            AUTHORED_PERSONA_MEMBER_ID_CARRIAGE_KEY,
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
        carriage = arguments.pop(AUTHORED_PERSONA_ARGUMENT_KEY, None)
        if carriage is None:
            return StageResult(
                status="error",
                errors=[
                    canonical_error(
                        code="runtime.stage.authored_persona_missing",
                        message=(
                            f"Persona stage {stage.stage_id!r} carries no "
                            f"authored persona carriage argument "
                            f"({AUTHORED_PERSONA_ARGUMENT_KEY!r}); "
                            "authored identity is not silently replaced by a "
                            "synthetic default persona"
                        ),
                        origin="stage_executor",
                        metadata={
                            "stage_id": stage.stage_id,
                            "carriage_key": AUTHORED_PERSONA_ARGUMENT_KEY,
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
                            "carriage_key": AUTHORED_PERSONA_ARGUMENT_KEY,
                            "carriage_type": carriage_type,
                        },
                    )
                ],
            )

        # WS6-C M3 (D-3/D-4): authored member aliases and their stable
        # logical member IDs ride the SAME carriage contract. Absent keys
        # preserve byte-identical unaliased behaviour; present-but-non-string
        # values are an internal carriage inconsistency and fail loudly
        # rather than being silently reclassified as unaliased. The aliased
        # identity never replaces the canonical persona identity (P5).
        authored_alias = carriage.get(AUTHORED_PERSONA_ALIAS_CARRIAGE_KEY)
        member_id = carriage.get(AUTHORED_PERSONA_MEMBER_ID_CARRIAGE_KEY)
        for _carriage_field, _carriage_value in (
            ("authored_alias", authored_alias),
            ("logical_member_id", member_id),
        ):
            if _carriage_value is not None and (
                not isinstance(_carriage_value, str) or not _carriage_value
            ):
                return StageResult(
                    status="error",
                    errors=[
                        canonical_error(
                            code="runtime.stage.authored_member_alias_invalid",
                            message=(
                                f"Persona stage {stage.stage_id!r} carries an "
                                "authored member carriage field "
                                f"{_carriage_field!r} that is not a non-empty "
                                "string"
                            ),
                            origin="stage_executor",
                            metadata={
                                "stage_id": stage.stage_id,
                                "carriage_key": AUTHORED_PERSONA_ARGUMENT_KEY,
                                "field": _carriage_field,
                                "value_type": type(_carriage_value).__name__,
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
                            "carriage_key": AUTHORED_PERSONA_ARGUMENT_KEY,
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
        # WS6-C M3 (D-3/D-4): authored alias and logical member ID ride the
        # persona provenance additively — refused and failed dispatches keep
        # their authored identity attributable (the provenance dict is
        # attached on every exit path). The journal contract is unchanged;
        # extra provenance keys are inert for it (M5 extends identity).
        if authored_alias is not None:
            provenance["authored_alias"] = authored_alias
        if member_id is not None:
            provenance["member_id"] = member_id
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
                # WS-7 M1 (DP-5): X.9 provider-admission refusal is the final
                # governed validation before invocation; evidence-only.
                self._ws7_record_governance_evidence(
                    context,
                    decision="refused",
                    enforcement_point="dispatch_validation",
                    subject_id=str(getattr(context, "persona_id", "") or "") or None,
                    resource_id=(
                        f"{provider_name}:{model_name}" if model_name else provider_name
                    ),
                    stage_id=stage.stage_id,
                    invocation_id=str(invocation_index),
                    execution_disposition="not_dispatched",
                )
            error = canonical_error(
                code="runtime.stage.persona_execution_failed",
                message=str(exc) or exc.__class__.__name__,
                origin="stage_executor",
                metadata=metadata,
            )
            return self._result_from_error(state, stage.stage_id, error)

        provenance["status"] = "executed"
        # WS-7 M5 (R29-AC02/AC03/AC05): request-resolved and provider-reported
        # model attribution ride the persona provenance additively — the
        # stage-declared "model" key above remains the AUTHORED declaration
        # and is never reinterpreted as the executed identity. Absent on
        # refused/failed dispatches (no provider execution occurred); the
        # authored provider/model keys above keep those paths attributable.
        result_attribution = result.provider_metadata.get("model_attribution")
        if isinstance(result_attribution, dict):
            provenance["model_attribution"] = dict(result_attribution)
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
            # WS6-C M3 (D-3/D-4/D-8): aliased opaque outputs expose their
            # authored identity additively; unaliased shapes stay
            # byte-identical. Single-output members carry output index 0.
            if authored_alias is not None:
                outputs["authored_alias"] = authored_alias
                outputs["identity_origin"] = "authored_alias"
                if member_id is not None:
                    outputs["member_id"] = member_id
                    outputs["output_identity"] = {
                        "member_id": member_id,
                        "output_index": 0,
                    }
            # EMR-I write point 1 (determination §8.1): the accepted
            # opaque-text output is journalled AFTER the successful
            # materialisation classification is established. Failed, refused,
            # parse-failed and schema-invalid executions exit above this line
            # and structurally never reach it (EMJ-W10/W11). The cited WS5-A
            # materialisation locators (:1112/:1260–1266) converge here: this
            # is the single point where a non-error materialisation result is
            # in scope together with every required identity field, so one
            # additive write site covers the instrument's acceptance regions
            # without a second helper.
            self._emr_journal_accepted_output(
                context=context,
                stage=stage,
                invocation_index=invocation_index,
                name=name,
                version=version,
                arguments=arguments,
                io_schema_plan=None,
                value=result.output,
                materialisation="opaque_text",
                provenance=provenance,
            )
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
        # WS6-C M3 (D-3/D-4/D-8): same additive aliased-identity exposure as
        # the opaque branch above — unaliased shapes stay byte-identical.
        if authored_alias is not None:
            outputs["authored_alias"] = authored_alias
            outputs["identity_origin"] = "authored_alias"
            if member_id is not None:
                outputs["member_id"] = member_id
                outputs["output_identity"] = {
                    "member_id": member_id,
                    "output_index": 0,
                }
        # EMR-I write point 2 (determination §8.1): the accepted structured
        # output is journalled downstream of the WS5-A materialisation
        # envelope (validated at :1260–1266 of _ws5a_materialise_persona_result)
        # with its parsed typed document (``materialised["content"]``)
        # preserved value-for-value. No replay behaviour is introduced.
        self._emr_journal_accepted_output(
            context=context,
            stage=stage,
            invocation_index=invocation_index,
            name=name,
            version=version,
            arguments=arguments,
            io_schema_plan=io_schema_plan,
            value=materialised["content"],
            materialisation="structured",
            provenance=provenance,
            # WS6-C M5: single-mode materialisation envelopes carry NO
            # "multiplicity" key; multiple-mode envelopes declare
            # multiplicity {mode: "multiple", ...}. Per-document records
            # are established at the journal boundary (M4 determination G).
            multiplicity_mode=(materialised.get("multiplicity") or {}).get(
                "mode"
            ),
        )
        return StageResult(status="success", outputs=outputs)

    def _emr_journal_accepted_output(
        self,
        context: PersonaRuntimeContext,
        stage: ExecutableStage,
        invocation_index: int,
        name: str,
        version: str,
        arguments: Mapping[str, Any],
        io_schema_plan: dict[str, Any] | None,
        value: Any,
        materialisation: str,
        provenance: Mapping[str, Any],
        multiplicity_mode: str | None = None,
    ) -> None:
        """EMR-I: record an accepted persona output in the S-1 journal.

        Called only from the two accepted-result write points in
        ``_execute_persona_stage`` — governance refusals, provider failures,
        parse failures and schema-validation failures return earlier and
        never reach this boundary (EMJ-W10/W11). Identity consumes existing
        machinery: the canonical execution identity is ``trace_id`` (the
        accepted P-D7 derivation used by the WS5-A materialisation context)
        and ``compute_input_hash`` digests the RESOLVED invocation arguments.

        A conflicting journal record raises ``JournalConflictError``, which
        propagates to ``execute``'s existing ``except Exception`` boundary
        and fails the stage loudly as ``runtime.stage.unexpected_exception``
        — the mandated fail-explicit contract (determination §3.2). On the
        canonical path this is unreachable: retries never reach the write
        points, parallel participants carry distinct invocation indices, and
        identical re-recording is an idempotent no-op.

        Scope anchor (determination §3.1/§9, recorded deviation for the
        EMR-I return): the journal scope is ``(execution_id, self)`` — the
        executing stage executor disambiguates execution instances because
        the canonical ``trace_id`` is deterministically derived from the
        scena identity and legitimately repeats across executions of the
        same authored scena within one process. See the journal module
        docstring for the full anchor rationale.

        WS6-C M5 (M4 determination G): the interim one-record-per-invocation
        list representation is superseded at the journal boundary. In
        ``"multiple"`` mode the accepted output set is materialised as ONE
        record PER DOCUMENT with ``output_index=i`` and the member identity
        carried from provenance (``record_version`` 2). In single mode an
        aliased member records ``output_index=0`` (matching the runtime
        ``output_identity {member_id, output_index: 0}`` contract, version
        2); an unaliased member records the legacy shape (all identity
        dimensions ``None``, version 1 — byte-identical to the entire
        pre-M5 population). Alias-only carriage (parallel actions):
        ``authored_alias`` provenance with ``None`` identity dimensions and
        version 1 — provenance never becomes identity.
        """
        execution_id = str(getattr(context, "trace_id", "") or "")
        model = provenance.get("model")
        governance_schema_version = provenance.get("governance_schema_version")
        authored_alias = provenance.get("authored_alias")
        member_id = provenance.get("member_id")
        # WS-7 M5 (R29-AC10): effective model attribution rides the accepted-
        # output record as an additive defaulted field (CollectiveOutcomeRecord
        # provenance precedent) — legacy record shapes stay byte-identical.
        provenance_attribution = provenance.get("model_attribution")
        model_attribution = (
            dict(provenance_attribution)
            if isinstance(provenance_attribution, dict)
            else None
        )
        journal = journal_for_execution(execution_id, self)
        if multiplicity_mode == "multiple":
            if not isinstance(value, list):
                # Defensive: the R-28 materialisation envelope guarantees a
                # list of documents at this boundary; a violation means the
                # upstream contract changed and must fail loudly.
                raise ValueError(
                    "multiple-mode accepted output must be a list of "
                    f"documents; got {type(value).__name__}"
                )
            for output_index, document in enumerate(value):
                record = build_accepted_output_record(
                    execution_id=execution_id,
                    stage_id=stage.stage_id,
                    invocation_index=invocation_index,
                    persona_name=name,
                    persona_version=version,
                    arguments=arguments,
                    schema_plan=io_schema_plan,
                    value=document,
                    materialisation=materialisation,
                    provider=str(provenance.get("provider") or ""),
                    model=str(model) if model else None,
                    governance=str(provenance.get("governance") or ""),
                    governance_schema_version=(
                        str(governance_schema_version)
                        if governance_schema_version is not None
                        else None
                    ),
                    member_id=str(member_id) if member_id is not None else None,
                    output_index=output_index,
                    authored_alias=(
                        str(authored_alias) if authored_alias is not None else None
                    ),
                    model_attribution=model_attribution,
                )
                journal.record(record)
            return
        record = build_accepted_output_record(
            execution_id=execution_id,
            stage_id=stage.stage_id,
            invocation_index=invocation_index,
            persona_name=name,
            persona_version=version,
            arguments=arguments,
            schema_plan=io_schema_plan,
            value=value,
            materialisation=materialisation,
            provider=str(provenance.get("provider") or ""),
            model=str(model) if model else None,
            governance=str(provenance.get("governance") or ""),
            governance_schema_version=(
                str(governance_schema_version)
                if governance_schema_version is not None
                else None
            ),
            member_id=str(member_id) if member_id is not None else None,
            output_index=0 if member_id is not None else None,
            authored_alias=(
                str(authored_alias) if authored_alias is not None else None
            ),
            model_attribution=model_attribution,
        )
        journal.record(record)

    def _emr_journal_collective_result(
        self,
        context: PersonaRuntimeContext,
        stage: ExecutableStage,
        *,
        arbitration: Mapping[str, Any],
        selected_participant: str,
        selected_output_key: str,
        selected_persona: Mapping[str, Any],
        selected_value: Any,
        selected_value_type: str,
        selected_typed: bool,
        succeeded: list[tuple[str, str, Mapping[str, Any]]],
        member_statuses: Mapping[str, str],
        alias_info: Mapping[str, Any],
        dissent_evidence: Mapping[str, Any],
        non_selected_keys: list[str],
        multiplicity_evidence: Mapping[str, Any],
        cluster_name: str,
        cluster_version: str,
    ) -> None:
        """WS6-C M5: journal one accepted collective decision.

        Called only from the accepted cluster pathway AFTER arbitration has
        selected a non-empty outcome (the arbitration-empty path returns
        earlier and never reaches this boundary — no collective result is
        journalled for a failed collective decision).

        Identity: ``(execution_id, stage_id, decision_procedure)`` — one
        journalled collective result per authored decision procedure per
        stage per execution. Integrity and duplicate/conflict contract
        mirror the accepted-output journal exactly (write-time digest
        verification, idempotent duplicates, loud ``JournalConflictError``
        on conflict — propagating to ``execute``'s except boundary).

        Per-member accepted-output references carry per-document digests
        computed with the journal's own digest convention over the SAME
        accepted values the persona write points journalled during member
        dispatch, so collective references match member journal records for
        the same execution.
        """
        execution_id = str(getattr(context, "trace_id", "") or "")
        decision_procedure = str(arbitration.get("strategy") or "")
        member_references: list[dict[str, Any]] = []
        for participant_key, output_key, payload in sorted(
            succeeded, key=lambda item: item[0]
        ):
            structured = payload.get("structured")
            structured = structured if isinstance(structured, Mapping) else None
            mode: str | None = None
            if structured is not None and "content" in structured:
                content = structured.get("content")
                multiplicity = structured.get("multiplicity")
                if isinstance(multiplicity, Mapping):
                    mode = multiplicity.get("mode")
            else:
                content = payload.get("output")
            if mode == "multiple":
                # Defensive: the R-28 materialisation envelope guarantees a
                # list of documents in multiple mode; a violation means the
                # upstream contract changed and must fail loudly.
                if not isinstance(content, list):
                    raise ValueError(
                        "multiple-mode collective member reference requires a "
                        f"list of documents; got {type(content).__name__} "
                        f"for output key {output_key!r}"
                    )
                digests = [output_digest(document) for document in content]
                output_count = len(content)
                materialisation = "structured"
            else:
                digests = [output_digest(content)]
                output_count = 1
                materialisation = (
                    "structured" if structured is not None else "opaque_text"
                )
            info = alias_info.get(output_key) or {}
            reference: dict[str, Any] = {
                "output_key": output_key,
                "participant_key": participant_key,
                "materialisation": materialisation,
                "multiplicity_mode": mode,
                "output_count": output_count,
                "output_digests": digests,
            }
            if info.get("member_id"):
                reference["member_id"] = str(info["member_id"])
            if info.get("authored_alias"):
                reference["authored_alias"] = str(info["authored_alias"])
            if info.get("canonical_persona"):
                reference["canonical_persona"] = dict(info["canonical_persona"])
            member_references.append(reference)
        result: dict[str, Any] = {
            "cluster": {"name": cluster_name, "version": cluster_version},
            "decision_procedure": decision_procedure,
            "selected": {
                "participant_key": selected_participant,
                "output_key": selected_output_key,
                "persona": dict(selected_persona),
                "value": selected_value,
                "value_type": selected_value_type,
                "typed": selected_typed,
            },
            "member_references": member_references,
            "governance_eligibility": {
                "members_considered": list(
                    arbitration.get("members_considered") or []
                ),
                "failed_members": list(arbitration.get("failed_members") or []),
                "refused_members": list(arbitration.get("refused_members") or []),
                "non_selected_members": list(non_selected_keys),
            },
            "collective_provenance": {
                "arbitration": dict(arbitration),
                "member_statuses": dict(member_statuses),
                "multiplicity": dict(multiplicity_evidence),
                "dissent": dict(dissent_evidence),
            },
        }
        record = CollectiveResultRecord(
            execution_id=execution_id,
            stage_id=stage.stage_id,
            decision_procedure=decision_procedure,
            result_digest=output_digest(result),
            result=result,
        )
        journal = journal_for_execution(execution_id, self)
        journal.record_collective_result(record)

    @staticmethod
    def _ws6d_collective_round_provenance(
        cce_result: Mapping[str, Any],
    ) -> dict[str, Any]:
        """WS6-D D4b: round provenance for a collective-outcome journal
        record written on a ``cce_only``/``both`` decision path.

        ``cce_only`` records the CCE evaluation only; ``both`` records both
        evaluations. The ``equal_voice`` callers pass their own literal
        provenance (CCE never evaluated there).
        """
        mode = str(cce_result["mode"])
        cce_evaluated = bool(
            (cce_result.get("cce_evidence") or {}).get("evaluated", False)
        )
        return {
            "decision_mode": mode,
            "evaluations": {
                "cce": {"evaluated": cce_evaluated},
                "equal_voice": {"evaluated": mode == "both"},
            },
        }

    def _ws6d_deliberation_contract(
        self,
        contract: Mapping[str, Any] | None,
    ) -> dict[str, Any] | None:
        """WS6-D D5 (plan §4): resolve the deliberation contract for a
        validated collective decision.

        ``fail_explicit`` — and every non-WS6-D pathway — deliberates NOT:
        the accepted single-evaluation behaviour is preserved byte-identically
        (the returned ``None`` routes those stages through exactly one loop
        pass). ``bounded_deliberation`` carries its authored TOTAL round
        ceiling (ceiling 3 → rounds 0, 1 and 2; zero-based, plan §5).
        ``appointed_arbiter`` and ``escalation`` are single-evaluation
        strategies: exactly one evaluation, then the institutional act; an
        authored ``max_rounds`` is inert under them (recorded in the D5
        report as a reconciliation qualification).
        """
        if contract is None:
            return None
        resolution = contract.get("conflict_resolution") or {}
        strategy = str(resolution.get("strategy") or "fail_explicit")
        if strategy == "fail_explicit":
            return None
        round_ceiling = resolution.get("max_rounds")
        if strategy != "bounded_deliberation" or round_ceiling is None:
            round_ceiling = None
        return {
            "strategy": strategy,
            "round_ceiling": round_ceiling,
            "rounds": [],
        }

    def _ws6d_deliberation_evidence(
        self,
        deliberation: Mapping[str, Any],
    ) -> dict[str, Any]:
        """WS6-D D5: snapshot the deliberation evidence for outcome,
        provenance and journal carriage (immutable copies — R-D5-09 no
        shared mutable state across rounds or publication boundaries)."""
        evidence: dict[str, Any] = {
            "strategy": deliberation["strategy"],
            "rounds_executed": int(deliberation["rounds_executed"]),
            "final_round_index": int(deliberation["final_round_index"]),
            "termination": str(deliberation["termination"]),
            "rounds": [dict(round) for round in deliberation["rounds"]],
        }
        if deliberation.get("round_ceiling") is not None:
            evidence["round_ceiling"] = int(deliberation["round_ceiling"])
        return evidence

    def _ws6d_deliberation_round_provenance(
        self,
        base: Mapping[str, Any],
        deliberation: Mapping[str, Any] | None,
    ) -> dict[str, Any]:
        """WS6-D D5: journal round provenance for a collective-outcome
        record. Byte-identical to the accepted provenance when no
        deliberation is configured; the ``deliberation`` entry (strategy,
        ceiling, rounds executed, final round index) is additive only on
        the deliberating paths, keeping round attribution distinct inside
        one journal identity (R-D5-10: no silent record collision)."""
        provenance = dict(base)
        if deliberation is None:
            return provenance
        entry: dict[str, Any] = {
            "strategy": deliberation["strategy"],
            "rounds_executed": int(deliberation["rounds_executed"]),
            "final_round_index": int(deliberation["final_round_index"]),
        }
        if deliberation.get("round_ceiling") is not None:
            entry["round_ceiling"] = int(deliberation["round_ceiling"])
        provenance["deliberation"] = entry
        return provenance

    def _ws6d_arbiter_adjudicated_value(
        self,
        payload: Mapping[str, Any],
        decision_field: str,
    ) -> tuple[Any, str, int | None, str | None, str | None]:
        """WS6-D D5 (plan §7): extract the appointed arbiter's single typed
        adjudication value.

        The arbiter MUST produce a structured document carrying the authored
        decision field. Multiple arbiter output documents must reconcile to
        exactly ONE distinct typed value (the INV-M3 reconciliation applied
        at the institutional boundary — a member with conflicting outputs
        cannot adjudicate); zero values or conflicting values return the
        ``arbiter_adjudication_invalid`` error reason. Typed equality is the
        accepted deterministic ``typed_compare`` — no coercion, no
        natural-language similarity.

        Returns ``(value, value_type, document_index, rationale, error)``;
        ``error`` is ``None`` on success.
        """
        structured = payload.get("structured")
        if not isinstance(structured, Mapping) or "content" not in structured:
            return None, "null", None, None, "arbiter_adjudication_invalid"
        content = structured.get("content")
        if isinstance(content, Mapping):
            documents: list[Any] = [content]
        elif isinstance(content, list):
            documents = list(content)
        else:
            return None, "null", None, None, "arbiter_adjudication_invalid"
        found: list[tuple[Any, int]] = []
        rationale: str | None = None
        for document_index, document in enumerate(documents):
            if not isinstance(document, Mapping) or decision_field not in document:
                continue
            found.append((document[decision_field], document_index))
            if rationale is None:
                raw_rationale = document.get("rationale")
                if isinstance(raw_rationale, str) and raw_rationale:
                    rationale = raw_rationale
        if not found:
            return None, "null", None, None, "arbiter_adjudication_invalid"
        distinct: list[tuple[str, Any, int]] = []
        for value, document_index in found:
            label = self._ws6d_typed_value_label(value)
            duplicate = False
            for seen_label, seen_value, _seen_index in distinct:
                compare_status, _left, _right = typed_compare(value, seen_value)
                if compare_status == "equal" and label == seen_label:
                    duplicate = True
                    break
            if not duplicate:
                distinct.append((label, value, document_index))
        if len(distinct) != 1:
            return None, "null", None, None, "arbiter_adjudication_invalid"
        label, value, document_index = distinct[0]
        return value, label, document_index, rationale, None

    def _ws6d_deliberation_step(
        self,
        *,
        contract: Mapping[str, Any] | None,
        deliberation: dict[str, Any] | None,
        round_index: int,
        decision_mode: str,
        decision_status: str,
        reason_code: str | None,
        member_statuses: Mapping[str, str],
        succeeded: list[tuple[str, str, Mapping[str, Any]]],
        alias_info: Mapping[str, Mapping[str, Any]],
        member_id_by_output_key: Mapping[str, str],
    ) -> dict[str, Any]:
        """WS6-D D5 (plan §4/§8): evaluate the deliberation step for a
        non-DECIDED collective outcome and decide continuation, terminal
        publication or arbiter adjudication.

        Strategy semantics (reconciled with the accepted D1 strategy
        vocabulary — the authored key ``escalation`` realises the plan's
        conceptual ``escalate``):

        * ``fail_explicit`` (deliberation contract ``None``): the legacy
          unresolved publication, byte-identical.
        * ``bounded_deliberation``: continue while the outcome is a
          continuable conflict class (NO_AGREEMENT / DEADLOCK /
          MODEL_CONFLICT) and rounds remain under the authored TOTAL
          ceiling; ceiling exhaustion reclassifies the terminal outcome as
          ``CEILING_EXCEEDED`` / ``deliberation_ceiling_exhausted``.
        * ``appointed_arbiter``: exactly ONE evaluation, then the appointed
          arbiter resolves the authorised conflict class; an unavailable /
          refused / invalid arbiter produces ``AUTHORITY_UNAVAILABLE``; a
          class outside the declared authority keeps the unresolved outcome
          with explicit not-authorised evidence (never
          ``authority_unavailable`` — the authority exists, it is bounded).
        * ``escalation``: a continuable unresolved conflict produces the
          attributable ``ESCALATED`` outcome.

        ``VETOED`` is terminal under every strategy (plan §8 precedence:
        governance refusal and binding veto outrank continuation,
        adjudication and escalation). A DECIDED outcome never reaches this
        helper. Every invocation appends the round's attributable record to
        the round trace (plan §5 round identity) — no risk in the register
        may be silently omitted.
        """
        if deliberation is None:
            return {
                "action": "publish",
                "status": decision_status,
                "reason": reason_code,
                "deliberation": None,
                "arbiter_adjudication": None,
            }
        strategy = str(deliberation["strategy"])
        continuable = decision_status in WS6D_DELIBERATION_CONFLICT_CLASSES
        contract = contract or {}
        chairman_alias = contract.get("chairman")
        chairman_authority = set(contract.get("chairman_authority") or ())
        # Procedural convening evidence only (plan §6): the chairman with an
        # explicitly declared ``manage_rounds`` authority is recorded as the
        # convener of every round after the initial one. A chairman without
        # that permission — including the legacy alias-only form — convenes
        # nothing, casts nothing and vetoes nothing.
        convened_by = (
            chairman_alias
            if round_index > 0
            and isinstance(chairman_alias, str)
            and chairman_alias
            and "manage_rounds" in chairman_authority
            else None
        )

        def _round_record(termination: str) -> dict[str, Any]:
            return {
                "round_index": round_index,
                "decision_mode": decision_mode,
                "decision_status": decision_status,
                "reason_code": reason_code,
                "member_statuses": dict(member_statuses),
                "eligible_member_count": len(
                    {str(item[0]) for item in succeeded}
                ),
                "convened_by": convened_by,
                "termination": termination,
            }

        def _finish(termination: str) -> None:
            deliberation["rounds"].append(_round_record(termination))
            deliberation["rounds_executed"] = round_index + 1
            deliberation["final_round_index"] = round_index
            deliberation["termination"] = termination

        def _publish(
            status: str,
            reason: str | None,
            termination: str,
            arbiter_adjudication: dict[str, Any] | None = None,
        ) -> dict[str, Any]:
            _finish(termination)
            return {
                "action": "publish",
                "status": status,
                "reason": reason,
                "deliberation": self._ws6d_deliberation_evidence(deliberation),
                "arbiter_adjudication": arbiter_adjudication,
            }

        if decision_status == "VETOED":
            return _publish(decision_status, reason_code, "vetoed")
        if not continuable:
            # Defensive: the step helper is invoked only on non-DECIDED
            # outcomes; any other non-continuable classification publishes
            # verbatim rather than being silently reclassified.
            return _publish(decision_status, reason_code, "unresolved")
        if strategy == "bounded_deliberation":
            round_ceiling = int(deliberation.get("round_ceiling") or 0)
            if round_index + 1 < round_ceiling:
                deliberation["rounds"].append(_round_record("continued"))
                return {
                    "action": "continue",
                    "status": decision_status,
                    "reason": reason_code,
                    "deliberation": None,
                    "arbiter_adjudication": None,
                }
            return _publish(
                "CEILING_EXCEEDED",
                "deliberation_ceiling_exhausted",
                "ceiling_exhausted",
            )
        if strategy == "appointed_arbiter":
            arbiter_alias = str(
                (contract.get("conflict_resolution") or {}).get("arbiter") or ""
            )
            arbiter_authority = set(contract.get("arbiter_authority") or ())
            permission = WS6D_DELIBERATION_ARBITER_PERMISSION_BY_CLASS[
                decision_status
            ]
            if (
                not arbiter_alias
                or not arbiter_authority
                or permission not in arbiter_authority
            ):
                # The appointment exists (validation guarantees a non-null
                # arbiter alias under appointed_arbiter) but its declared
                # authority does not extend to this conflict class: the
                # unresolved outcome stands with explicit not-authorised
                # evidence. This is NOT ``authority_unavailable`` — the
                # authority exists; it is bounded (D5-08).
                return _publish(
                    decision_status,
                    reason_code,
                    "unresolved",
                    {
                        "attempted": True,
                        "authorised": False,
                        "arbiter_alias": arbiter_alias or None,
                        "conflict_class": decision_status,
                        "permission_required": permission,
                        "authority": sorted(arbiter_authority),
                        "reason_code": "arbiter_class_not_authorised",
                    },
                )
            # Arbiter resolution through the authored alias carriage: the
            # appointed alias must resolve to exactly one succeeded member
            # row. A refused, failed or absent arbiter member never reaches
            # the succeeded population — no substitute is appointed, no
            # implicit fallback runs (plan §7; DS-09).
            arbiter_hits = [
                (participant_key, output_key, payload)
                for participant_key, output_key, payload in succeeded
                if str(
                    (alias_info.get(str(output_key)) or {}).get(
                        "authored_alias"
                    )
                    or ""
                )
                == arbiter_alias
            ]
            if not arbiter_hits:
                return _publish(
                    "AUTHORITY_UNAVAILABLE",
                    "arbiter_unavailable",
                    "authority_unavailable",
                    {
                        "attempted": True,
                        "authorised": True,
                        "arbiter_alias": arbiter_alias,
                        "conflict_class": decision_status,
                        "permission": permission,
                        "authority": sorted(arbiter_authority),
                        "reason_code": "arbiter_unavailable",
                    },
                )
            arbiter_participant, arbiter_output_key, arbiter_payload = (
                arbiter_hits[0]
            )
            arbiter_field = (
                str((contract.get("decision_projection") or {}).get("field") or "")
                if contract.get("decision_projection") is not None
                else str(
                    (contract.get("equal_voice") or {}).get("decision_field")
                    or ""
                )
            )
            (
                adjudicated_value,
                adjudicated_type,
                document_index,
                adjudication_rationale,
                adjudication_error,
            ) = self._ws6d_arbiter_adjudicated_value(
                arbiter_payload, arbiter_field
            )
            arbiter_member_id = (
                (alias_info.get(str(arbiter_output_key)) or {}).get("member_id")
                or member_id_by_output_key.get(str(arbiter_output_key))
            )
            if adjudication_error is not None:
                return _publish(
                    "AUTHORITY_UNAVAILABLE",
                    adjudication_error,
                    "authority_unavailable",
                    {
                        "attempted": True,
                        "authorised": True,
                        "arbiter_alias": arbiter_alias,
                        "member_id": arbiter_member_id,
                        "participant_key": str(arbiter_participant),
                        "output_key": str(arbiter_output_key),
                        "conflict_class": decision_status,
                        "permission": permission,
                        "authority": sorted(arbiter_authority),
                        "reason_code": adjudication_error,
                    },
                )
            adjudication_evidence: dict[str, Any] = {
                "attempted": True,
                "authorised": True,
                "arbiter_alias": arbiter_alias,
                "member_id": arbiter_member_id,
                "participant_key": str(arbiter_participant),
                "output_key": str(arbiter_output_key),
                "conflict_class": decision_status,
                "permission": permission,
                "authority": sorted(arbiter_authority),
                "adjudicated_value": adjudicated_value,
                "value_type": adjudicated_type,
                "governance_admitted": True,
            }
            if adjudication_rationale is not None:
                adjudication_evidence["rationale"] = adjudication_rationale
            _finish("arbiter_adjudication")
            return {
                "action": "decided",
                "status": "DECIDED",
                "reason": None,
                "deliberation": self._ws6d_deliberation_evidence(deliberation),
                "arbiter_adjudication": adjudication_evidence,
                "selected": (
                    arbiter_participant,
                    arbiter_output_key,
                    arbiter_payload,
                ),
                "selected_value": adjudicated_value,
                "selected_value_type": adjudicated_type,
                "selected_output_index": (
                    document_index if document_index is not None else 0
                ),
                "selected_member_id": arbiter_member_id,
            }
        if strategy == "escalation":
            # Authorised escalation (plan §8): the continuable unresolved
            # conflict produces the attributable ESCALATED outcome — a valid
            # non-convergence, never a runtime failure and never an implicit
            # adjudication.
            return _publish(
                "ESCALATED",
                "unresolved_conflict_escalated",
                "escalated",
            )
        # Unreachable behind the closed strategy vocabulary; fail-safe
        # publication rather than a silent reclassification.
        return _publish(decision_status, reason_code, "unresolved")

    def _emr_journal_collective_outcome(
        self,
        context: PersonaRuntimeContext,
        stage: ExecutableStage,
        *,
        decision_mode: str,
        outcome: Mapping[str, Any],
        round_provenance: Mapping[str, Any],
        provenance: Mapping[str, Any] | None = None,
        stage_events: Any = None,
    ) -> None:
        """WS6-D D4b: journal one typed collective OUTCOME.

        Identity ``(execution_id, stage_id, decision_mode)`` — one journalled
        collective outcome per authored decision mode per stage per
        execution. The record carries the complete
        ``ws6d-collective-outcome`` payload INCLUDING valid non-convergence
        (NO_AGREEMENT, DEADLOCK, VETOED, MODEL_CONFLICT), so recorded replay
        reconstructs the outcome with zero provider calls (commission §9).

        Integrity mirrors the collective-result contract exactly: write-time
        digest verification over the journal's canonical-JSON convention,
        idempotent identical duplicates and loud ``JournalConflictError`` on
        conflict — propagating to ``execute``'s except boundary (the
        mandated fail-explicit contract).

        WS6-D D6: when the stage cluster provenance is carried, an
        institutional source-of-origin provenance chain is built from the
        evidenced surfaces at this boundary (cluster provenance, the
        execution journal's accepted-output records for this stage, the
        outcome/round evidence and the stage trace events) and journalled
        additively on the record with its canonical-JSON integrity digest.
        The chain lives ONLY in the journalled record: the published
        ``ws6d-collective-outcome`` payload is unchanged (byte-identical
        compatibility), and absent provenance is classified explicitly at
        replay — never fabricated.
        """
        execution_id = str(context.trace_id)
        journal = journal_for_execution(execution_id, self)
        provenance_chain: dict[str, Any] | None = None
        provenance_digest_value: str | None = None
        if provenance is not None:
            from chorais.runtime.institutional_provenance import (
                build_institutional_provenance_chain,
                chain_digest,
            )

            provenance_chain = build_institutional_provenance_chain(
                execution_id=execution_id,
                stage_id=stage.stage_id,
                decision_mode=decision_mode,
                outcome=dict(outcome),
                round_provenance=dict(round_provenance),
                cluster_provenance=dict(provenance),
                member_records=[
                    record
                    for record in journal.records()
                    if record.stage_id == stage.stage_id
                ],
                stage_events=list(stage_events or ()),
            )
            provenance_digest_value = chain_digest(provenance_chain)
        record = CollectiveOutcomeRecord(
            execution_id=execution_id,
            stage_id=stage.stage_id,
            decision_mode=decision_mode,
            outcome_digest=output_digest(dict(outcome)),
            outcome=dict(outcome),
            round_provenance=dict(round_provenance),
            provenance=provenance_chain,
            provenance_digest=provenance_digest_value,
        )
        journal.record_collective_outcome(record)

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
        true when absent.

        WS6-C M4 (R-28 Option R): the materialisation mode is authored by
        ``io_schema.outputs.multiplicity`` (absent → ``"single"``). When the
        CIET vocabulary ``io_multiplicity`` ALSO declares an outputs mode it
        must agree with the schema-level declaration (disagreement fails
        loud, pre-dispatch); when it is the sole declaration it remains
        inventory-only (existing authoring keeps its accepted single-output
        behaviour). In ``"multiple"`` mode the ``io_multiplicity.constraints``
        bounds are consumed: ``min_outputs``/``max_outputs`` must be positive
        integers with ``min <= max``; absent constraints default to
        ``min_outputs = 1`` with no maximum. The mode and bounds are returned
        additively as ``cardinality`` (single-mode plans carry only the mode,
        and the journal ``schema_identity`` digest still covers only
        ``rules`` + ``type_tokens``, so existing record identity is
        unchanged).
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

        # WS6-C M4 (R-28 Option R): map authored output cardinality into the
        # plan (see docstring). Mode is declared by io_schema.outputs.
        # multiplicity; io_multiplicity must agree when it also declares one;
        # its constraints bound multiple mode only. Single-mode plans are
        # unchanged apart from the additive mode key.
        mode = outputs.get("multiplicity")
        if mode is None:
            mode = "single"
        if not isinstance(mode, str) or mode not in ("single", "multiple"):
            return self._ws5a_declared_schema_error(
                stage_id,
                (
                    "io_schema.outputs.multiplicity must be 'single' or "
                    f"'multiple', got {mode!r}"
                ),
            )
        io_multiplicity = authored_config.get("io_multiplicity")
        declared_outputs_mode: str | None = None
        if io_multiplicity is not None:
            if not isinstance(io_multiplicity, Mapping):
                return self._ws5a_declared_schema_error(
                    stage_id, "io_multiplicity must be a mapping"
                )
            raw_declared = io_multiplicity.get("outputs")
            if raw_declared is not None:
                if (
                    not isinstance(raw_declared, str)
                    or raw_declared not in ("single", "multiple")
                ):
                    return self._ws5a_declared_schema_error(
                        stage_id,
                        (
                            "io_multiplicity.outputs must be 'single' or "
                            f"'multiple', got {raw_declared!r}"
                        ),
                    )
                declared_outputs_mode = raw_declared
        if (
            declared_outputs_mode is not None
            and declared_outputs_mode != mode
        ):
            return self._ws5a_declared_schema_error(
                stage_id,
                (
                    "authored output multiplicity disagreement: "
                    f"io_schema.outputs.multiplicity declares {mode!r} but "
                    f"io_multiplicity.outputs declares "
                    f"{declared_outputs_mode!r}"
                ),
            )
        cardinality: dict[str, Any] = {"mode": mode}
        if mode == "multiple":
            min_outputs = 1
            max_outputs: int | None = None
            constraints = (
                io_multiplicity.get("constraints")
                if io_multiplicity is not None
                else None
            )
            if constraints is not None:
                if not isinstance(constraints, Mapping):
                    return self._ws5a_declared_schema_error(
                        stage_id, "io_multiplicity.constraints must be a mapping"
                    )
                raw_min = constraints.get("min_outputs")
                if raw_min is not None:
                    if (
                        isinstance(raw_min, bool)
                        or not isinstance(raw_min, int)
                        or raw_min < 1
                    ):
                        return self._ws5a_declared_schema_error(
                            stage_id,
                            (
                                "io_multiplicity.constraints.min_outputs must "
                                f"be a positive integer, got {raw_min!r}"
                            ),
                        )
                    min_outputs = raw_min
                raw_max = constraints.get("max_outputs")
                if raw_max is not None:
                    if (
                        isinstance(raw_max, bool)
                        or not isinstance(raw_max, int)
                        or raw_max < 1
                    ):
                        return self._ws5a_declared_schema_error(
                            stage_id,
                            (
                                "io_multiplicity.constraints.max_outputs must "
                                f"be a positive integer, got {raw_max!r}"
                            ),
                        )
                    max_outputs = raw_max
                if max_outputs is not None and min_outputs > max_outputs:
                    return self._ws5a_declared_schema_error(
                        stage_id,
                        (
                            "io_multiplicity.constraints.min_outputs "
                            f"({min_outputs}) exceeds max_outputs "
                            f"({max_outputs})"
                        ),
                    )
            cardinality["min_outputs"] = min_outputs
            cardinality["max_outputs"] = max_outputs

        return {
            "rules": rules,
            "type_tokens": type_tokens,
            "payload_kind": outputs.get("type"),
            "outputs_metadata": outputs.get("metadata"),
            "notes": notes,
            "cardinality": cardinality,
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

        # WS6-C M4 (R-28 Option R): authored multiple-output mode routes to
        # the runtime-local document-set materialisation; the single-output
        # path below remains byte-identical to the accepted WS5-A/WS6-B
        # behaviour.
        _plan_cardinality = (
            plan.get("cardinality") if isinstance(plan, Mapping) else None
        )
        _mode = (
            str(_plan_cardinality.get("mode") or "single")
            if isinstance(_plan_cardinality, Mapping)
            else "single"
        )
        if _mode == "multiple":
            return self._ws5a_materialise_multiple_documents(
                context=context,
                plan=plan,
                result=result,
                provenance=provenance,
                name=name,
                version=version,
                provider_name=provider_name,
                model_name=model_name,
                stage_id=stage_id,
                governance_schema_version=governance_schema_version,
            )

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

    def _ws5a_materialise_multiple_documents(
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
        """WS6-C M4 (R-28 Option R): runtime-local multiple-output
        materialisation for members whose authored
        ``io_schema.outputs.multiplicity`` is ``"multiple"``.

        Document-set parse contract (deterministic; parse order defines
        document order; documents are never re-ordered, repaired,
        deduplicated or fabricated):

        * the provider output must begin with parseable JSON (the same
          first-parse gate as the single path);
        * if the first document is a JSON array, its elements ARE the
          document set and any trailing content after the array fails
          closed;
        * if the first document is a JSON object, the remainder must parse
          as zero or more further concatenated JSON objects; any non-JSON
          trailing content fails closed (strictly stronger than the single
          path, which tolerates trailing prose);
        * a first document that is neither an array nor an object fails
          closed, as does any non-object element.

        Authored cardinality (``io_multiplicity.constraints``, mapped in
        ``_ws5a_prepare_io_schema``) is enforced over the materialised
        document count. Every document is strictly CIET-validated through
        the existing ``IOValidator`` (never a second validator); a failure
        on ANY document fails the whole materialisation — no partial silent
        acceptance. The single-output pathway is never reached for multiple
        mode and vice versa.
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

        def _parse_failure(
            reason: str, message: str, extra_metadata: dict[str, Any]
        ) -> StageResult:
            provenance["status"] = "materialisation_failed"
            provenance["materialisation"] = "parse_failed"
            metadata: dict[str, Any] = {
                "stage_id": stage_id,
                "persona": f"{name}@{version}",
                "provider": provider_name,
                "model": model_name or None,
                "reason": reason,
                "output_length": len(result.output),
            }
            metadata.update(extra_metadata)
            return StageResult(
                status="error",
                errors=[
                    canonical_error(
                        code="runtime.stage.persona_output_parse_failed",
                        message=message,
                        origin="stage_executor",
                        metadata=metadata,
                    )
                ],
            )

        ok, first_doc, trailing = parse_leading_json(result.output)
        if not ok:
            return _parse_failure(
                "invalid_json",
                (
                    f"Persona stage {stage_id!r} produced output that does "
                    "not begin with parseable JSON; no structured persona "
                    "result is materialised and no successful output is "
                    "published"
                ),
                {},
            )

        docs: list[Any]
        if isinstance(first_doc, list):
            # Array form: the elements ARE the document set.
            if trailing:
                return _parse_failure(
                    "trailing_content_after_document_array",
                    (
                        f"Persona stage {stage_id!r} produced an output "
                        "document array followed by non-whitespace content; "
                        "multiple-output materialisation accepts no trailing "
                        "content after the document array"
                    ),
                    {},
                )
            docs = list(first_doc)
            for index, element in enumerate(docs):
                if not isinstance(element, Mapping):
                    return _parse_failure(
                        "document_not_object",
                        (
                            f"Persona stage {stage_id!r} produced an output "
                            f"document array whose element at index {index} "
                            "is not a JSON object; every output document must "
                            "be an object"
                        ),
                        {"output_index": index},
                    )
        elif isinstance(first_doc, Mapping):
            # Concatenated form: zero or more further JSON objects follow.
            docs = [first_doc]
            body = trailing or ""
            while body:
                next_ok, next_doc, next_trailing = parse_leading_json(body)
                if not next_ok:
                    return _parse_failure(
                        "invalid_document_json",
                        (
                            f"Persona stage {stage_id!r} produced multiple "
                            "output documents but the content following "
                            f"document index {len(docs) - 1} is not parseable "
                            "JSON; concatenated multiple-output documents "
                            "accept no trailing prose"
                        ),
                        {"output_index": len(docs)},
                    )
                if not isinstance(next_doc, Mapping):
                    return _parse_failure(
                        "document_not_object",
                        (
                            f"Persona stage {stage_id!r} produced an output "
                            f"document at index {len(docs)} that is not a "
                            "JSON object; every output document must be an "
                            "object"
                        ),
                        {"output_index": len(docs)},
                    )
                docs.append(next_doc)
                body = next_trailing or ""
        else:
            return _parse_failure(
                "document_not_object",
                (
                    f"Persona stage {stage_id!r} produced an output document "
                    "that is not a JSON object or object array; multiple-"
                    "output materialisation requires an ordered object "
                    "document set"
                ),
                {"output_index": 0},
            )

        cardinality = plan.get("cardinality") or {}
        min_outputs = cardinality.get("min_outputs")
        max_outputs = cardinality.get("max_outputs")
        count = len(docs)
        if (min_outputs is not None and count < min_outputs) or (
            max_outputs is not None and count > max_outputs
        ):
            provenance["status"] = "materialisation_failed"
            provenance["materialisation"] = "cardinality_violation"
            return StageResult(
                status="error",
                errors=[
                    canonical_error(
                        code="runtime.stage.persona_output_cardinality_failed",
                        message=(
                            f"Persona stage {stage_id!r} materialised "
                            f"{count} output document(s) outside the authored "
                            f"cardinality window [min_outputs={min_outputs}, "
                            f"max_outputs={max_outputs}]; the document set is "
                            "rejected and no successful output is published"
                        ),
                        origin="stage_executor",
                        metadata={
                            "stage_id": stage_id,
                            "persona": f"{name}@{version}",
                            "provider": provider_name,
                            "model": model_name or None,
                            "reason": "cardinality_violation",
                            "min_outputs": min_outputs,
                            "max_outputs": max_outputs,
                            "actual_count": count,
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
        validator = IOValidator()
        for index, doc in enumerate(docs):
            execution_result = PersonaExecutionResult(
                persona_id=name,
                output_payload=doc,
                metadata={},
                confidence=None,
                dissent=None,
                trace_event_ids=[],
            )
            try:
                validator.validate_persona_output(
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
                provenance["materialisation_output_index"] = index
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
                                "output_index": index,
                                "output_count": count,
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
            "content": docs,
            "schema": schema_section,
            "trailing_prose": False,
            "output_count": count,
            "multiplicity": {
                "mode": "multiple",
                "min_outputs": min_outputs,
                "max_outputs": max_outputs,
                "materialised": count,
            },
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
        # WS-7 W7-M5 (additive M5-D02 amendment): prompt-path model
        # attribution. The assembly-lowered prompt stage executes through the
        # ToolInvoker/adapter seam, where the effective wire-model binding is
        # resolved inside the provider layer and is NOT observable at this
        # stage seam (provider-transport surfaces sit outside the W7-M5
        # certified-surface grant). Attribution therefore records only what
        # this seam honestly observes; nothing is fabricated:
        #   * authored provider/model — the stage-config declarations that
        #     constructed the request (model_id may be absent);
        #   * request_resolved_provider — the provider identity carried by
        #     the request (fail-closed non-empty above);
        #   * provider-reported — the model the provider itself echoed in
        #     the raw response, when present;
        #   * request-resolved model / effective wire model — explicitly
        #     classified unavailable, with reasons (both are resolved inside
        #     the provider adapter downstream of this seam).
        _raw_response = tool_result.raw_response if tool_result is not None else None
        # _normalize_raw returns the canonicalised raw mapping itself for a
        # Mapping input; a non-Mapping raw is wrapped under "value".
        if isinstance(_raw_response, Mapping):
            _raw_value: Mapping[str, Any] = _raw_response
        elif isinstance(_raw_response, dict):
            _raw_candidate = _raw_response.get("value")
            _raw_value = _raw_candidate if isinstance(_raw_candidate, Mapping) else {}
        else:
            _raw_value = {}
        # Provider-reported model echo: the workspace adapter reports the
        # model inside output_payload (e.g. Ollama), while persona-adapter
        # style responses echo it at the top level. Both are provider
        # self-reports of the model it actually used; neither is fabricated.
        _raw_model = _raw_value.get("model")
        if not (isinstance(_raw_model, str) and _raw_model.strip()):
            _raw_payload = _raw_value.get("output_payload")
            _raw_model = _raw_payload.get("model") if isinstance(_raw_payload, Mapping) else None
        _provider_reported = _raw_model if isinstance(_raw_model, str) and _raw_model.strip() else None
        _model_attribution: dict[str, Any] = {
            "authored_provider": provider_id,
            "request_resolved_provider": provider_id,
            "evidence": {
                "authored_provider": "observed",
                "authored_model": "observed" if model_id else "unavailable",
                "request_resolved_provider": "observed",
                "request_resolved_model": "unavailable",
                "effective_wire_model": "unavailable",
                "provider_reported_model": "observed" if _provider_reported else "unavailable",
            },
            "unavailable_reasons": {
                "request_resolved_model": (
                    "prompt-stage model binding is resolved inside the provider "
                    "adapter downstream of this stage seam"
                ),
                "effective_wire_model": (
                    "effective wire-model binding occurs inside the provider "
                    "transport layer, which is outside the W7-M5 certified-surface "
                    "grant and not observable here"
                ),
            },
        }
        if model_id:
            _model_attribution["authored_model"] = model_id
        if _provider_reported:
            _model_attribution["provider_reported_model"] = _provider_reported
        _existing_metadata = outputs.get("provider_metadata")
        _provider_metadata = dict(_existing_metadata) if isinstance(_existing_metadata, Mapping) else {}
        # Executor-assigned identity wins on collision (N6 attachment
        # convention, matching the persona path); other keys are additive.
        _provider_metadata["model_attribution"] = _model_attribution
        outputs["provider_metadata"] = _provider_metadata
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
        # D2-L4 (COMMISSION-02 §9.3): the same EBC-1A refusal covers non-tool
        # invocation rows authored INSIDE conditional branches. The scan is
        # strict over ALL branches (selected and unselected): an unselected
        # branch's rows are never executed, so a selection-dependent scan
        # would let a non-tool row vanish silently whenever its branch loses
        # — refusing on carriage, not on selection. Nested conditionals are
        # recursed; binding declarations are inert carriage.
        stage_conditionals = config.get("if_statements")
        if isinstance(stage_conditionals, (list, tuple)):
            self._scan_conditional_branch_invocation_kinds(
                stage_conditionals, stage.stage_id, unexecuted_kinds
            )
        # WS-LE LE-M3 (COMMISSION §13): the same EBC-1A refusal covers non-tool
        # invocation rows authored INSIDE for-each loop bodies and with-block
        # invocations. Both constructs carry executable behaviour the tool
        # executor must not silently drop, so the scans fail the stage loudly
        # before any row executes (fail-closed, EBC-1A discipline).
        stage_foreach_blocks = config.get("foreach_blocks")
        if isinstance(stage_foreach_blocks, (list, tuple)):
            self._scan_foreach_invocation_kinds(
                stage_foreach_blocks, stage.stage_id, unexecuted_kinds
            )
        stage_with_blocks = config.get("with_blocks")
        if isinstance(stage_with_blocks, (list, tuple)):
            self._scan_with_invocation_kinds(
                stage_with_blocks, stage.stage_id, unexecuted_kinds
            )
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
        execution_rows: list[tuple[str, dict[str, Any], Any, dict[str, Any] | None]] = []
        for invocation in config.get("invocations") or []:
            if not isinstance(invocation, Mapping) or str(invocation.get("kind") or "") != "tool":
                continue
            authored = invocation.get("arguments")
            execution_rows.append(
                (
                    str(invocation.get("target") or ""),
                    dict(authored) if isinstance(authored, Mapping) else {},
                    invocation.get("provider_id"),
                    None,
                )
            )
        # D2-L4 (COMMISSION-02 §9.3): selected-branch invocation rows staged
        # by the conditional pre-pass are appended AFTER the direct rows, so
        # the existing sequential invocation ordering is preserved (F-C32).
        # The pop-with-marker contract distinguishes "stage carried
        # conditionals" from "stage carried none": when the stage carries
        # conditionals, the synthetic tool_ids fallback must NOT fire even
        # when no branch was selected (conditional_rows empty) — synthesised
        # unconditional rows would execute unselected-branch tools (F-C02/
        # F-C23/F-C24 violation).
        # WS-LE LE-M3 (COMMISSION §13): the pop-with-marker contract extends to
        # the bounded-iteration and persona-fan-out row carriages. The marker
        # distinguishes "stage carried foreach/with blocks" from "stage carried
        # none": when the stage carries such blocks the synthetic tool_ids
        # fallback must NOT fire even when the blocks staged zero rows (an
        # empty collection is a deterministic zero-iteration outcome, BOUND02,
        # not a missing-carriage condition).
        rows_carried = any(
            key in state.stage_locals
            for key in (CONDITIONAL_ROWS_KEY, FOREACH_ROWS_KEY, WITH_ROWS_KEY)
        )
        conditional_rows = state.stage_locals.pop(CONDITIONAL_ROWS_KEY, [])
        foreach_rows = state.stage_locals.pop(FOREACH_ROWS_KEY, [])
        with_rows = state.stage_locals.pop(WITH_ROWS_KEY, [])
        if not execution_rows and not rows_carried:
            execution_rows = [(tool_id, {}, None, None) for tool_id in tool_ids]
        execution_rows.extend(conditional_rows)
        execution_rows.extend(foreach_rows)
        execution_rows.extend(with_rows)

        for tool_id, authored_arguments, authored_provider, iteration_context in execution_rows:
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
                return self._finish_tool_stage_error(
                    stage.stage_id,
                    errors,
                    tool_results,
                    outputs,
                    events,
                    on_error,
                    handling,
                    context=context,
                    invocation_index=invocation_index,
                )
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
            # WS-LE LE-M3 (COMMISSION §17): per-iteration / per-target evidence
            # rides the additive wsle-iteration record contract for BOTH the
            # success and the failure path. Refused marker/binding rows never
            # reach this hook (they return before _invoke_tool), matching the
            # commission's binding_error pre-invoke exclusion.
            self._wsle_journal_iteration_record(
                context=context,
                state=state,
                stage=stage,
                invocation_index=invocation_index,
                tool_id=tool_id,
                iteration_context=iteration_context,
                tool_result=tool_result,
                error=error,
            )
            if tool_result is not None:
                tool_results.append(tool_result)
                outputs[tool_id] = dict(tool_result.payload)
            if error is not None:
                errors.append(error)
                return self._finish_tool_stage_error(
                    stage.stage_id,
                    errors,
                    tool_results,
                    outputs,
                    events,
                    on_error,
                    handling,
                    context=context,
                    invocation_index=invocation_index,
                )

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
        context: PersonaRuntimeContext | None = None,
        invocation_index: int | None = None,
    ) -> StageResult:
        # WS-7 W7-M3 evidence-only: handled classifications (on_error
        # "continue" and "route_to_error_stage") are attributed as
        # ``error_classified`` records. The classification mirrors the
        # error-stage governance gate: a policy-coded or critical error is
        # recorded as ``refused`` (it can never be handler-eligible through
        # evidence conversion, commission §4), any other error as ``handled``.
        # No behaviour change — the returned StageResult is byte-identical.
        # The unhandled ``fail`` path records nothing here: its termination
        # attribution belongs to the transition router's ``termination``
        # evidence (unhandled_error), never to a handled classification.
        if context is not None and errors and on_error in ("continue", "route_to_error_stage"):
            classified_error = dict(errors[-1])
            classified_code = str(classified_error.get("code") or "").strip()
            classified_severity = str(classified_error.get("severity") or "error").strip()
            classified_metadata = (
                dict(classified_error.get("metadata"))
                if isinstance(classified_error.get("metadata"), Mapping)
                else {}
            )
            carried_subsystem = str(classified_metadata.get("ws7_origin_subsystem") or "").strip()
            origin_subsystem = carried_subsystem or "tool"
            carried_original = str(classified_metadata.get("ws7_original_code") or "").strip()
            carried_causal = str(classified_metadata.get("ws7_causal_reference") or "").strip()
            if not carried_causal:
                carried_causal = (
                    f"error-origin:{origin_subsystem}:{classified_code or 'unknown'}:"
                    f"{classified_metadata.get('tool_id') or stage_id}"
                )
            governance_refused = classified_code.startswith("runtime.policy.") or (
                classified_severity == "critical"
            )
            self._ws7_record_error_termination(
                context,
                stage_id=stage_id,
                invocation_index=int(invocation_index if invocation_index is not None else 0),
                event_kind="error_classified",
                canonical_error_code=classified_code or "runtime.tool.error",
                severity=classified_severity,
                origin_subsystem=origin_subsystem,
                origin_execution_scope="stage",
                causal_chain_reference=carried_causal,
                original_error_code=carried_original or None,
                original_code_absent_reason=(
                    None if carried_original else "no_original_code_available"
                ),
                handling_disposition="refused" if governance_refused else "handled",
                governance_disposition="refused" if governance_refused else "admitted",
            )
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
        (``__authored_persona__``); rows without it fail loudly through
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

    def _ws6a_evaluate_cluster_ceilings(
        self,
        member_count: int,
        stage_id: str,
    ) -> list[CanonicalError] | None:
        """WS6-A: evaluate cluster ceilings BEFORE member fan-out (A-G08).

        Reuses the accepted ``CeilingEvaluationEngine`` unchanged — no new
        governance engine is introduced. The cluster is evaluated as one
        spawned cluster spawning ``member_count`` personas against the
        injected or lazy-defaults RuntimeGovernanceEnvelope; any diagnostic
        (all ``runtime_ceilings.*`` codes are governance-fatal) fails the
        stage closed before any member dispatch occurs.
        """
        from chord.ir.types import GovernanceEnvelopeIR
        from chorais.runtime.admissibility import (
            CeilingEvaluationEngine,
            OperatorRuntimeOverrides,
            ProviderCapabilityEnvelope,
            RuntimeAuditMetadata,
            RuntimeCeilings,
            RuntimeContext,
            RuntimeGovernanceEnvelope,
            ScenaRuntimeOverrides,
            WorkspaceRuntimeDefaults,
        )
        from chorais.runtime.governance_provider_pipe_contract import (
            RUNTIME_GOVERNANCE_SCHEMA_VERSION,
        )

        rge = self.runtime_governance_envelope
        if rge is None:
            rge = RuntimeGovernanceEnvelope(
                runtime_version=RUNTIME_GOVERNANCE_SCHEMA_VERSION,
                ceilings=RuntimeCeilings(),
                provider_capabilities=ProviderCapabilityEnvelope(),
                workspace_defaults=WorkspaceRuntimeDefaults(),
                scena_overrides=ScenaRuntimeOverrides(),
                operator_overrides=OperatorRuntimeOverrides(),
                audit=RuntimeAuditMetadata(),
            )
        runtime_context = RuntimeContext(
            cluster_fanout=member_count,
            spawned_cluster_count=1,
            spawned_persona_count=member_count,
            active_task_count=member_count,
        )
        diagnostics = CeilingEvaluationEngine().evaluate_ceilings(
            GovernanceEnvelopeIR(), rge, runtime_context
        )
        if not diagnostics:
            return None
        return [
            canonical_error(
                code=str(diagnostic.code),
                message=str(diagnostic.message),
                origin="stage_executor",
                metadata={
                    "stage_id": stage_id,
                    "cluster_member_count": member_count,
                    **dict(diagnostic.details),
                },
            )
            for diagnostic in diagnostics
        ]

    def _ws6c_authored_agreement_error(
        self,
        stage_id: str,
        reason: str,
        **metadata: Any,
    ) -> StageResult:
        """Build the fail-closed authored-agreement validation error."""
        return StageResult(
            status="error",
            errors=[
                canonical_error(
                    code="runtime.stage.authored_agreement_invalid",
                    message=(
                        f"Cluster stage {stage_id!r} carries an invalid "
                        f"authored agreement configuration: {reason}"
                    ),
                    origin="stage_executor",
                    metadata={"stage_id": stage_id, **metadata},
                )
            ],
        )

    def _ws6c_authored_agreement_source(
        self,
        carriage_config: Mapping[str, Any] | None,
        stage_id: str,
    ) -> None | Mapping[str, Any] | StageResult:
        """Locate the authored agreement configuration (WS6-C M6).

        Authored Chord reaches this boundary through the CLOSED cluster
        config vocabulary: ``consensus_behaviour { agreement { ... } }`` —
        the pre-existing ``consensus_behaviour`` mapValue field carries the
        authored agreement entry verbatim into the cluster carriage config
        (the grammar's ``clusterField`` list is closed; no dedicated
        ``agreement`` field exists or is authorised under this commission).
        The direct ``config['agreement']`` carriage key remains accepted
        with precedence for programmatic/reserved carriage plans.
        """
        if not isinstance(carriage_config, Mapping):
            return None
        if "agreement" in carriage_config:
            return carriage_config.get("agreement")
        consensus = carriage_config.get("consensus_behaviour")
        if consensus is None:
            return None
        if not isinstance(consensus, Mapping):
            return StageResult(
                status="error",
                errors=[
                    canonical_error(
                        code="runtime.stage.authored_cluster_carriage_invalid",
                        message=(
                            f"Cluster stage {stage_id!r} carries a "
                            "'consensus_behaviour' carriage entry that is "
                            "not a mapping"
                        ),
                        origin="stage_executor",
                        metadata={
                            "stage_id": stage_id,
                            "consensus_behaviour_type": type(consensus).__name__,
                        },
                    )
                ],
            )
        return consensus.get("agreement")

    def _ws6c_validate_authored_agreement(
        self,
        authored_agreement: Mapping[str, Any] | None,
        stage_id: str,
    ) -> None | dict[str, Any] | StageResult:
        """Validate the authored agreement configuration (WS6-C M6).

        Returns ``None`` when no authored agreement is present (the WS6-A/B
        ``first_non_empty`` default remains byte-identical), a validated
        agreement contract dict on success, or a fail-closed ``StageResult``
        on any invalid authored configuration. Validation runs BEFORE any
        member dispatch.

        Accepted keys: ``procedure``, ``decision_field``, ``abstain_value``
        and ``dissent_field``. An empty mapping is treated as absent.
        ``abstain_value`` accepts scalar str/int/float/bool only; an explicit
        null is invalid (absence is distinguished by key presence, never by
        value). Agreement auxiliaries with ``first_non_empty`` (explicit or
        defaulted) are rejected; ``decision_field`` is required for the
        agreement procedures.
        """
        if authored_agreement is None:
            return None
        if not isinstance(authored_agreement, Mapping):
            return self._ws6c_authored_agreement_error(
                stage_id,
                "the authored agreement entry is not a mapping",
                agreement_type=type(authored_agreement).__name__,
            )
        if not authored_agreement:
            return None
        unknown_keys = sorted(
            str(key)
            for key in authored_agreement
            if key not in WS6C_AGREEMENT_KEYS
        )
        if unknown_keys:
            return self._ws6c_authored_agreement_error(
                stage_id,
                "unknown agreement keys",
                unknown_keys=unknown_keys,
                accepted_keys=sorted(WS6C_AGREEMENT_KEYS),
            )
        procedure = authored_agreement.get("procedure")
        if procedure is None:
            procedure = "first_non_empty"
        if not isinstance(procedure, str) or procedure not in WS6C_AGREEMENT_PROCEDURES:
            return StageResult(
                status="error",
                errors=[
                    canonical_error(
                        code="runtime.stage.agreement_procedure_unsupported",
                        message=(
                            f"Cluster stage {stage_id!r} authors an "
                            "unsupported agreement procedure"
                        ),
                        origin="stage_executor",
                        metadata={
                            "stage_id": stage_id,
                            "procedure": (
                                procedure
                                if isinstance(procedure, str)
                                else type(procedure).__name__
                            ),
                            "accepted_procedures": sorted(WS6C_AGREEMENT_PROCEDURES),
                        },
                    )
                ],
            )
        decision_field = authored_agreement.get("decision_field")
        if decision_field is not None and (
            not isinstance(decision_field, str) or not decision_field
        ):
            return self._ws6c_authored_agreement_error(
                stage_id,
                "decision_field must be a non-empty string when present",
                decision_field_type=type(decision_field).__name__,
            )
        dissent_field = authored_agreement.get("dissent_field")
        if dissent_field is not None and (
            not isinstance(dissent_field, str) or not dissent_field
        ):
            return self._ws6c_authored_agreement_error(
                stage_id,
                "dissent_field must be a non-empty string when present",
                dissent_field_type=type(dissent_field).__name__,
            )
        if "abstain_value" in authored_agreement:
            abstain_value = authored_agreement["abstain_value"]
            if abstain_value is None:
                return self._ws6c_authored_agreement_error(
                    stage_id,
                    "abstain_value must be a scalar when present; an "
                    "explicit null is not an abstention value",
                    abstain_value_type="null",
                )
            if not isinstance(abstain_value, (str, int, float, bool)):
                return self._ws6c_authored_agreement_error(
                    stage_id,
                    "abstain_value must be a scalar (str/int/float/bool) "
                    "when present",
                    abstain_value_type=type(abstain_value).__name__,
                )
        else:
            abstain_value = None
        auxiliaries_present = any(
            key in authored_agreement
            for key in ("decision_field", "abstain_value", "dissent_field")
        )
        if procedure == "first_non_empty" and auxiliaries_present:
            return self._ws6c_authored_agreement_error(
                stage_id,
                "agreement auxiliaries (decision_field, abstain_value, "
                "dissent_field) are not accepted with the "
                "first_non_empty procedure",
                procedure="first_non_empty",
                auxiliary_keys=sorted(
                    key
                    for key in ("decision_field", "abstain_value", "dissent_field")
                    if key in authored_agreement
                ),
            )
        if procedure != "first_non_empty" and (
            decision_field is None or not str(decision_field)
        ):
            return self._ws6c_authored_agreement_error(
                stage_id,
                "decision_field is required for agreement procedures",
                procedure=procedure,
            )
        return {
            "procedure": procedure,
            "decision_field": decision_field,
            "abstain_value": abstain_value,
            "dissent_field": dissent_field,
        }

    # ------------------------------------------------------------------
    # WS6-D D1 (commission §5.1): authored institutional identity. The
    # four helpers below mirror the WS6-C M6 source/validator contract:
    # fail-closed validation BEFORE any member dispatch, closed
    # vocabularies, and no implicit authority. Alias resolution is
    # fail-closed: an appointed Arbiter or Chairman is identified by an
    # authored member alias that must resolve to exactly one declared
    # cluster member alias — never by persona name (D-7).
    # ------------------------------------------------------------------

    def _ws6d_collective_decision_error(
        self,
        stage_id: str,
        code: str,
        reason: str,
        **metadata: Any,
    ) -> StageResult:
        """Build a fail-closed WS6-D collective-decision validation error."""
        return StageResult(
            status="error",
            errors=[
                canonical_error(
                    code=code,
                    message=(
                        f"Cluster stage {stage_id!r} carries an invalid "
                        f"authored collective-decision configuration: {reason}"
                    ),
                    origin="stage_executor",
                    metadata={"stage_id": stage_id, **metadata},
                )
            ],
        )

    def _ws6d_collective_decision_source(
        self,
        carriage_config: Mapping[str, Any] | None,
        stage_id: str,
    ) -> None | Mapping[str, Any] | StageResult:
        """Locate the authored WS6-D collective-decision configuration (D1).

        Mirrors the WS6-C M6 authored-agreement source contract: the direct
        ``config['collective_decision']`` carriage key wins for
        programmatic/reserved carriage plans; otherwise the pre-existing
        generic ``consensus_behaviour`` mapValue field carries
        ``collective_decision { ... }`` verbatim into the cluster carriage
        config. The two routes are never merged. No source at all returns
        ``None`` — the accepted WS6-C pathway remains byte-identical for
        legacy clusters (commission §2.1 compatibility).
        """
        if not isinstance(carriage_config, Mapping):
            return None
        if "collective_decision" in carriage_config:
            return carriage_config.get("collective_decision")
        consensus = carriage_config.get("consensus_behaviour")
        if consensus is None:
            return None
        if not isinstance(consensus, Mapping):
            return StageResult(
                status="error",
                errors=[
                    canonical_error(
                        code="runtime.stage.authored_cluster_carriage_invalid",
                        message=(
                            f"Cluster stage {stage_id!r} carries a "
                            "'consensus_behaviour' carriage entry that is "
                            "not a mapping"
                        ),
                        origin="stage_executor",
                        metadata={
                            "stage_id": stage_id,
                            "consensus_behaviour_type": type(consensus).__name__,
                        },
                    )
                ],
            )
        return consensus.get("collective_decision")

    def _ws6d_validate_collective_decision(
        self,
        authored: Mapping[str, Any] | None,
        stage_id: str,
        alias_counts: Mapping[str, int],
        member_reference_counts: Mapping[str, int] | None = None,
    ) -> None | dict[str, Any] | StageResult:
        """Validate the authored WS6-D collective-decision contract (D1).

        Returns ``None`` when no collective decision is authored (legacy
        WS6-C behaviour byte-identical), a validated contract dict on
        success, or a fail-closed ``StageResult`` on any invalid authored
        configuration or unresolvable authority alias. Validation runs
        BEFORE any member dispatch (fail-closed, mirroring the ceiling and
        agreement gates).

        Accepted top-level keys (closed): ``mode`` (mandatory, closed
        three-mode vocabulary), ``chairman`` (optional authored member
        alias; explicit null records no appointment), ``equal_voice``
        (required for equal_voice/both, forbidden as inert under cce_only;
        validated through the REUSED WS6-C M6 agreement validator with the
        ``first_non_empty`` procedure then rejected — D0 D04 closes the
        Equal-Voice procedure vocabulary to unanimity/majority), ``cce``
        (required for cce_only/both, forbidden under equal_voice;
        ``ranking_policy`` is a non-empty string policy identity),
        ``decision_projection`` (required for cce_only/both, forbidden
        under equal_voice; ``comparison`` must be explicitly
        ``typed_exact``), and ``conflict_resolution`` (optional; absent,
        empty or explicit-null falls back to the ``fail_explicit``
        default). An ``appointed_arbiter`` strategy requires a non-null
        arbiter alias and vice versa; ``bounded_deliberation`` requires
        ``max_rounds >= 1``.
        """
        if authored is None:
            return None
        if not isinstance(authored, Mapping):
            return self._ws6d_collective_decision_error(
                stage_id,
                "runtime.stage.collective_decision_invalid",
                "the authored collective_decision entry is not a mapping",
                collective_decision_type=type(authored).__name__,
            )
        if not authored:
            # Empty mapping is treated as absent (M6 precedent): legacy
            # behaviour is preserved, never a silent WS6-D activation.
            return None
        unknown_keys = sorted(
            str(key)
            for key in authored
            if key not in WS6D_COLLECTIVE_DECISION_KEYS
        )
        if unknown_keys:
            return self._ws6d_collective_decision_error(
                stage_id,
                "runtime.stage.collective_decision_invalid",
                "unknown collective_decision keys",
                unknown_keys=unknown_keys,
                accepted_keys=sorted(WS6D_COLLECTIVE_DECISION_KEYS),
            )
        mode = authored.get("mode")
        if mode is None:
            return self._ws6d_collective_decision_error(
                stage_id,
                "runtime.stage.collective_decision_invalid",
                "decision mode is required when collective_decision is authored",
            )
        if not isinstance(mode, str) or mode not in WS6D_DECISION_MODES:
            return self._ws6d_collective_decision_error(
                stage_id,
                "runtime.stage.collective_decision_mode_unsupported",
                (
                    "decision mode must be one of the closed WS6-D "
                    "three-mode vocabulary"
                ),
                mode=mode if isinstance(mode, str) else type(mode).__name__,
                accepted_modes=sorted(WS6D_DECISION_MODES),
            )

        # Chairman: optional procedural role. Accepted forms (WS6-D D5):
        # an explicit null records no appointment; a legacy non-empty string
        # alias names the appointment with NO declared authority (procedural
        # evidence only — no convening authority; recorded qualification);
        # the D5 mapping form {member_alias, authority} declares a
        # closed-vocabulary permission set (plan §3 mandatory validation:
        # authority explicitly declared, unknown permissions fail, duplicate
        # entries fail). Authority is never inferred from a persona name
        # (D-7). The contract carries the resolved alias string uniformly;
        # the declared permission set travels additively as
        # ``chairman_authority`` (the frozen D1 conflict_resolution/chairman
        # shapes are never extended).
        chairman = authored.get("chairman")
        chairman_authority: tuple[str, ...] = ()
        if chairman is not None:
            if isinstance(chairman, Mapping):
                chairman_unknown = sorted(
                    str(key)
                    for key in chairman
                    if key not in WS6D_INSTITUTIONAL_APPOINTMENT_KEYS
                )
                if chairman_unknown:
                    return self._ws6d_collective_decision_error(
                        stage_id,
                        "runtime.stage.collective_decision_invalid",
                        "unknown chairman appointment keys",
                        unknown_keys=chairman_unknown,
                        accepted_keys=sorted(WS6D_INSTITUTIONAL_APPOINTMENT_KEYS),
                    )
                chairman_alias = chairman.get("member_alias")
                if not isinstance(chairman_alias, str) or not chairman_alias:
                    return self._ws6d_collective_decision_error(
                        stage_id,
                        "runtime.stage.collective_decision_invalid",
                        "chairman.member_alias must be a non-empty member "
                        "alias when the mapping appointment form is authored",
                        member_alias_type=type(chairman_alias).__name__,
                    )
                validated_chairman_authority = (
                    self._ws6d_validate_authority_permissions(
                        chairman.get("authority"),
                        WS6D_CHAIRMAN_PERMISSIONS,
                        "chairman",
                        stage_id,
                    )
                )
                if isinstance(validated_chairman_authority, StageResult):
                    return validated_chairman_authority
                chairman_authority = validated_chairman_authority
                chairman = chairman_alias
            elif isinstance(chairman, str) and chairman:
                # Legacy D1 string form: an appointment without declared
                # authority (procedural evidence only).
                pass
            else:
                return self._ws6d_collective_decision_error(
                    stage_id,
                    "runtime.stage.collective_decision_invalid",
                    "chairman must be a non-empty member alias or an "
                    "appointment mapping when present (an explicit null "
                    "records no appointment)",
                    chairman_type=type(chairman).__name__,
                )

        equal_voice: dict[str, Any] | None = None
        cce: dict[str, Any] | None = None
        decision_projection: dict[str, Any] | None = None

        if "equal_voice" in authored and mode == "cce_only":
            return self._ws6d_collective_decision_error(
                stage_id,
                "runtime.stage.collective_decision_invalid",
                "equal_voice is not accepted under the cce_only mode "
                "(the sub-block would be inert)",
                mode=mode,
            )
        if mode in ("equal_voice", "both"):
            equal_voice_source = authored.get("equal_voice")
            if equal_voice_source is None or (
                isinstance(equal_voice_source, Mapping) and not equal_voice_source
            ):
                return self._ws6d_collective_decision_error(
                    stage_id,
                    "runtime.stage.collective_decision_invalid",
                    f"equal_voice sub-block is required for the {mode!r} mode",
                    mode=mode,
                )
            if not isinstance(equal_voice_source, Mapping):
                return self._ws6d_collective_decision_error(
                    stage_id,
                    "runtime.stage.collective_decision_invalid",
                    "equal_voice sub-block must be a mapping",
                    equal_voice_type=type(equal_voice_source).__name__,
                )
            # WS6-D D4a (commission §5/§7): the weighted_majority procedure
            # validates through the dedicated weighted-agreement validator
            # (mandatory explicit weighting, member-reference coverage,
            # governed veto) instead of the WS6-C M6 agreement validator,
            # whose closed vocabulary would reject it. Non-weighted
            # procedures keep the accepted D1 validation unchanged.
            if equal_voice_source.get("procedure") == "weighted_majority":
                validated_equal_voice = self._ws6d_validate_weighted_agreement(
                    equal_voice_source, stage_id, member_reference_counts
                )
                if isinstance(validated_equal_voice, StageResult):
                    return validated_equal_voice
                equal_voice = validated_equal_voice
            else:
                validated_equal_voice = self._ws6c_validate_authored_agreement(
                    equal_voice_source, stage_id
                )
            if isinstance(validated_equal_voice, StageResult):
                return validated_equal_voice
            if validated_equal_voice is None:
                # Unreachable behind the required/empty gate above; kept
                # fail-closed rather than assumed.
                return self._ws6d_collective_decision_error(
                    stage_id,
                    "runtime.stage.collective_decision_invalid",
                    "equal_voice sub-block validated to no agreement contract",
                )
            if validated_equal_voice["procedure"] == "first_non_empty":
                # Includes the M6 default: an equal_voice sub-block without
                # an explicit procedure would silently default to
                # first_non_empty, which D0 D04 excludes from the WS6-D
                # Equal-Voice vocabulary.
                return self._ws6d_collective_decision_error(
                    stage_id,
                    "runtime.stage.collective_decision_invalid",
                    "first_non_empty is not an accepted Equal-Voice "
                    "procedure under WS6-D; author unanimous_agreement or "
                    "majority_agreement explicitly",
                    procedure="first_non_empty",
                    accepted_procedures=sorted(WS6D_EQUAL_VOICE_PROCEDURES),
                )
            equal_voice = validated_equal_voice

        if mode in ("cce_only", "both"):
            cce_source = authored.get("cce")
            if cce_source is None or (
                isinstance(cce_source, Mapping) and not cce_source
            ):
                return self._ws6d_collective_decision_error(
                    stage_id,
                    "runtime.stage.collective_decision_invalid",
                    f"cce sub-block is required for the {mode!r} mode",
                    mode=mode,
                )
            if not isinstance(cce_source, Mapping):
                return self._ws6d_collective_decision_error(
                    stage_id,
                    "runtime.stage.collective_decision_invalid",
                    "cce sub-block must be a mapping",
                    cce_type=type(cce_source).__name__,
                )
            cce_unknown = sorted(
                str(key) for key in cce_source if key not in WS6D_CCE_KEYS
            )
            if cce_unknown:
                return self._ws6d_collective_decision_error(
                    stage_id,
                    "runtime.stage.collective_decision_invalid",
                    "unknown cce keys",
                    unknown_keys=cce_unknown,
                    accepted_keys=sorted(WS6D_CCE_KEYS),
                )
            ranking_policy = cce_source.get("ranking_policy")
            if not isinstance(ranking_policy, str) or not ranking_policy:
                return self._ws6d_collective_decision_error(
                    stage_id,
                    "runtime.stage.collective_decision_invalid",
                    "cce.ranking_policy must be a non-empty string "
                    "referencing an authorised ranking policy identity",
                    ranking_policy_type=type(ranking_policy).__name__,
                )
            cce = {"ranking_policy": ranking_policy}

            projection_source = authored.get("decision_projection")
            if projection_source is None or (
                isinstance(projection_source, Mapping) and not projection_source
            ):
                return self._ws6d_collective_decision_error(
                    stage_id,
                    "runtime.stage.collective_decision_invalid",
                    "decision_projection sub-block is required for the "
                    f"{mode!r} mode",
                    mode=mode,
                )
            if not isinstance(projection_source, Mapping):
                return self._ws6d_collective_decision_error(
                    stage_id,
                    "runtime.stage.collective_decision_invalid",
                    "decision_projection sub-block must be a mapping",
                    decision_projection_type=type(projection_source).__name__,
                )
            projection_unknown = sorted(
                str(key)
                for key in projection_source
                if key not in WS6D_DECISION_PROJECTION_KEYS
            )
            if projection_unknown:
                return self._ws6d_collective_decision_error(
                    stage_id,
                    "runtime.stage.collective_decision_invalid",
                    "unknown decision_projection keys",
                    unknown_keys=projection_unknown,
                    accepted_keys=sorted(WS6D_DECISION_PROJECTION_KEYS),
                )
            projection_field = projection_source.get("field")
            if not isinstance(projection_field, str) or not projection_field:
                return self._ws6d_collective_decision_error(
                    stage_id,
                    "runtime.stage.collective_decision_invalid",
                    "decision_projection.field must be a non-empty string",
                    field_type=type(projection_field).__name__,
                )
            projection_comparison = projection_source.get("comparison")
            if (
                not isinstance(projection_comparison, str)
                or projection_comparison not in WS6D_DECISION_PROJECTION_COMPARISONS
            ):
                return self._ws6d_collective_decision_error(
                    stage_id,
                    "runtime.stage.collective_decision_invalid",
                    "decision_projection.comparison must be explicitly "
                    "'typed_exact'",
                    comparison=(
                        projection_comparison
                        if isinstance(projection_comparison, str)
                        else type(projection_comparison).__name__
                    ),
                    accepted_comparisons=sorted(WS6D_DECISION_PROJECTION_COMPARISONS),
                )
            decision_projection = {
                "field": projection_field,
                "comparison": projection_comparison,
            }
        elif "cce" in authored or "decision_projection" in authored:
            forbidden = sorted(
                key
                for key in ("cce", "decision_projection")
                if key in authored
            )
            return self._ws6d_collective_decision_error(
                stage_id,
                "runtime.stage.collective_decision_invalid",
                "cce and decision_projection are not accepted under the "
                "equal_voice mode (the sub-blocks would be inert)",
                forbidden_keys=forbidden,
                mode=mode,
            )

        # Conflict resolution: optional. Absent, empty and explicit-null
        # entries fall back to the fail_explicit default (D0 D07
        # recommended default; no implicit Arbiter is ever introduced).
        strategy = "fail_explicit"
        arbiter: str | None = None
        arbiter_authority: tuple[str, ...] = ()
        max_rounds: int | None = None
        resolution_source = authored.get("conflict_resolution")
        if resolution_source is None:
            pass
        elif isinstance(resolution_source, Mapping):
            if resolution_source:
                resolution_unknown = sorted(
                    str(key)
                    for key in resolution_source
                    if key not in WS6D_CONFLICT_RESOLUTION_KEYS
                )
                if resolution_unknown:
                    return self._ws6d_collective_decision_error(
                        stage_id,
                        "runtime.stage.collective_decision_invalid",
                        "unknown conflict_resolution keys",
                        unknown_keys=resolution_unknown,
                        accepted_keys=sorted(WS6D_CONFLICT_RESOLUTION_KEYS),
                    )
                raw_strategy = resolution_source.get("strategy")
                if raw_strategy is not None:
                    strategy = raw_strategy
                if (
                    not isinstance(strategy, str)
                    or strategy not in WS6D_CONFLICT_STRATEGIES
                ):
                    return self._ws6d_collective_decision_error(
                        stage_id,
                        "runtime.stage.collective_decision_strategy_unsupported",
                        "conflict_resolution.strategy must be one of the "
                        "closed WS6-D strategy vocabulary",
                        strategy=(
                            strategy
                            if isinstance(strategy, str)
                            else type(strategy).__name__
                        ),
                        accepted_strategies=sorted(WS6D_CONFLICT_STRATEGIES),
                    )
                # Arbiter: dual accepted form (WS6-D D5). A legacy non-empty
                # string alias names the appointment with NO declared
                # authority — the arbiter exercises NO adjudication (recorded
                # qualification); the D5 mapping form
                # {member_alias, authority} declares the bounded conflict
                # classes the arbiter may resolve. Unknown permissions and
                # duplicate entries fail before dispatch. The contract
                # carries the resolved alias uniformly under the frozen
                # ``conflict_resolution`` shape; the permission set travels
                # additively as ``arbiter_authority``.
                raw_arbiter = resolution_source.get("arbiter")
                if raw_arbiter is not None:
                    if isinstance(raw_arbiter, Mapping):
                        arbiter_unknown = sorted(
                            str(key)
                            for key in raw_arbiter
                            if key not in WS6D_INSTITUTIONAL_APPOINTMENT_KEYS
                        )
                        if arbiter_unknown:
                            return self._ws6d_collective_decision_error(
                                stage_id,
                                "runtime.stage.collective_decision_invalid",
                                "unknown arbiter appointment keys",
                                unknown_keys=arbiter_unknown,
                                accepted_keys=sorted(
                                    WS6D_INSTITUTIONAL_APPOINTMENT_KEYS
                                ),
                            )
                        arbiter_alias = raw_arbiter.get("member_alias")
                        if not isinstance(arbiter_alias, str) or not arbiter_alias:
                            return self._ws6d_collective_decision_error(
                                stage_id,
                                "runtime.stage.collective_decision_invalid",
                                "arbiter.member_alias must be a non-empty "
                                "member alias when the mapping appointment "
                                "form is authored",
                                member_alias_type=type(arbiter_alias).__name__,
                            )
                        validated_arbiter_authority = (
                            self._ws6d_validate_authority_permissions(
                                raw_arbiter.get("authority"),
                                WS6D_ARBITER_PERMISSIONS,
                                "arbiter",
                                stage_id,
                            )
                        )
                        if isinstance(validated_arbiter_authority, StageResult):
                            return validated_arbiter_authority
                        arbiter_authority = validated_arbiter_authority
                        arbiter = arbiter_alias
                    elif isinstance(raw_arbiter, str) and raw_arbiter:
                        arbiter = raw_arbiter
                    else:
                        return self._ws6d_collective_decision_error(
                            stage_id,
                            "runtime.stage.collective_decision_invalid",
                            "conflict_resolution.arbiter must be a non-empty "
                            "member alias or an appointment mapping when "
                            "present (an explicit null records no "
                            "appointment)",
                            arbiter_type=type(raw_arbiter).__name__,
                        )
                raw_max_rounds = resolution_source.get("max_rounds")
                if raw_max_rounds is not None:
                    if (
                        isinstance(raw_max_rounds, bool)
                        or not isinstance(raw_max_rounds, int)
                        or raw_max_rounds < 0
                    ):
                        return self._ws6d_collective_decision_error(
                            stage_id,
                            "runtime.stage.collective_decision_invalid",
                            "conflict_resolution.max_rounds must be a "
                            "non-negative integer when present",
                            max_rounds_type=type(raw_max_rounds).__name__,
                        )
                    max_rounds = raw_max_rounds
                if strategy == "appointed_arbiter" and arbiter is None:
                    return self._ws6d_collective_decision_error(
                        stage_id,
                        "runtime.stage.collective_decision_invalid",
                        "the appointed_arbiter strategy requires an authored "
                        "arbiter member alias",
                        strategy=strategy,
                    )
                if arbiter is not None and strategy != "appointed_arbiter":
                    return self._ws6d_collective_decision_error(
                        stage_id,
                        "runtime.stage.collective_decision_invalid",
                        "an authored arbiter is accepted only with the "
                        "appointed_arbiter strategy",
                        strategy=strategy,
                    )
                if strategy == "bounded_deliberation" and (
                    max_rounds is None or max_rounds < 1
                ):
                    return self._ws6d_collective_decision_error(
                        stage_id,
                        "runtime.stage.collective_decision_invalid",
                        "the bounded_deliberation strategy requires an "
                        "authored max_rounds of at least 1",
                        strategy=strategy,
                        max_rounds=max_rounds,
                    )
        else:
            return self._ws6d_collective_decision_error(
                stage_id,
                "runtime.stage.collective_decision_invalid",
                "conflict_resolution must be a mapping when present "
                "(an explicit null records no override)",
                conflict_resolution_type=type(resolution_source).__name__,
            )

        # Authority-alias resolution (fail-closed): an appointed Arbiter or
        # Chairman is identified by an authored member alias that must
        # resolve to exactly one declared cluster member alias. Zero
        # resolutions fail as unresolvable; more than one fails as
        # ambiguous. No persona name, member count or implicit default is
        # ever substituted (D-7).
        for role, alias in (("chairman", chairman), ("arbiter", arbiter)):
            if alias is None:
                continue
            count = alias_counts.get(alias, 0)
            if count == 0:
                return self._ws6d_collective_decision_error(
                    stage_id,
                    "runtime.stage.collective_decision_authority_unresolvable",
                    (
                        f"the appointed {role} alias does not resolve to any "
                        "declared cluster member alias"
                    ),
                    role=role,
                    alias=alias,
                    declared_aliases=sorted(alias_counts),
                )
            if count > 1:
                return self._ws6d_collective_decision_error(
                    stage_id,
                    "runtime.stage.collective_decision_authority_ambiguous",
                    (
                        f"the appointed {role} alias resolves to more than "
                        "one declared cluster member alias"
                    ),
                    role=role,
                    alias=alias,
                    alias_count=count,
                )

        return {
            "mode": mode,
            "chairman": chairman,
            "chairman_authority": chairman_authority,
            "equal_voice": equal_voice,
            "cce": cce,
            "decision_projection": decision_projection,
            "conflict_resolution": {
                "strategy": strategy,
                "arbiter": arbiter,
                "max_rounds": max_rounds,
            },
            "arbiter_authority": arbiter_authority,
        }

    def _ws6d_validate_authority_permissions(
        self,
        raw: Any,
        vocabulary: frozenset[str],
        role: str,
        stage_id: str,
    ) -> StageResult | tuple[str, ...]:
        """WS6-D D5 (plan §3 mandatory validation): validate an authored
        institutional authority declaration against its closed permission
        vocabulary.

        Accepted forms: a single string naming one permission (the authored
        Chord mapValue carriage — the grammar carries no list literals, so
        the authored form is one permission per appointment), or a list/
        tuple of permissions (the programmatic route). Authority must be
        explicitly declared (never inferred, never defaulted); unknown
        permissions, duplicates and empty declarations fail closed BEFORE
        any member dispatch (zero provider calls on invalid configuration).
        """
        if raw is None:
            return self._ws6d_collective_decision_error(
                stage_id,
                "runtime.stage.collective_decision_invalid",
                f"{role}.authority must be explicitly declared; authority is "
                "never inferred and never defaulted",
                role=role,
            )
        if isinstance(raw, str):
            if not raw or raw not in vocabulary:
                return self._ws6d_collective_decision_error(
                    stage_id,
                    "runtime.stage.collective_decision_invalid",
                    f"{role}.authority names an unknown permission; the "
                    f"{role} permission vocabulary is closed",
                    role=role,
                    authority=raw,
                    accepted_permissions=sorted(vocabulary),
                )
            return (raw,)
        if isinstance(raw, (list, tuple)):
            if not raw:
                return self._ws6d_collective_decision_error(
                    stage_id,
                    "runtime.stage.collective_decision_invalid",
                    f"{role}.authority must declare at least one permission",
                    role=role,
                )
            seen: set[str] = set()
            for entry in raw:
                if not isinstance(entry, str) or entry not in vocabulary:
                    return self._ws6d_collective_decision_error(
                        stage_id,
                        "runtime.stage.collective_decision_invalid",
                        f"{role}.authority names an unknown permission; the "
                        f"{role} permission vocabulary is closed",
                        role=role,
                        authority=(
                            entry if isinstance(entry, str) else type(entry).__name__
                        ),
                        accepted_permissions=sorted(vocabulary),
                    )
                if entry in seen:
                    return self._ws6d_collective_decision_error(
                        stage_id,
                        "runtime.stage.collective_decision_invalid",
                        f"{role}.authority declares a duplicate permission; "
                        "duplicate authority entries are never collapsed",
                        role=role,
                        authority=entry,
                    )
                seen.add(entry)
            return tuple(raw)
        return self._ws6d_collective_decision_error(
            stage_id,
            "runtime.stage.collective_decision_invalid",
            f"{role}.authority must be a permission string or a list of "
            "permission strings",
            role=role,
            authority_type=type(raw).__name__,
        )

    def _ws6d_validate_weighted_agreement(
        self,
        authored: Mapping[str, Any],
        stage_id: str,
        member_reference_counts: Mapping[str, int] | None,
    ) -> dict[str, Any] | StageResult:
        """Validate the authored WS6-D weighted-agreement contract (D4a).

        Mirrors the WS6-C M6 agreement validator's scalar rules
        (``decision_field`` required, scalar ``abstain_value``, non-empty
        string fields) with the CLOSED D4a weighted vocabulary: the
        procedure must be exactly ``weighted_majority``; ``weighting`` is
        mandatory and must carry ``policy: "explicit_member_weights"`` with
        an explicit weight for EVERY declared cluster member reference
        (authored alias or unaliased persona reference); ``veto`` is
        optional and only accepted as a complete authored
        ``member_dissent_threshold`` policy (an ``enabled: false``
        declaration is inert and therefore rejected, mirroring the D1
        inert-key philosophy — author no veto block instead).

        ``member_reference_counts`` maps every declared member reference
        (authored alias, else canonical persona reference) to the number of
        declared members carrying it; it is built by the pre-dispatch gate
        and is mandatory for weighted validation (weights are resolved
        against the declared member population, never invented).

        Validation runs BEFORE any member dispatch (fail-closed). Weight
        values must be finite non-negative numbers (bool excluded); a zero
        weight is a valid explicit declaration (the member participates with
        no voting weight). Duplicate mapping keys collapse deterministically
        at AST/IR construction (last-wins) before this boundary and are
        therefore NOT detectable here — recorded as a D4a diagnostic
        qualification, never fabricated as detection.
        """
        if member_reference_counts is None:
            return self._ws6d_collective_decision_error(
                stage_id,
                "runtime.stage.collective_decision_invalid",
                "weighted agreement validation requires the declared member "
                "reference population (pre-dispatch gate builds it)",
            )
        unknown_keys = sorted(
            str(key) for key in authored if key not in WS6D_WEIGHTED_AGREEMENT_KEYS
        )
        if unknown_keys:
            return self._ws6d_collective_decision_error(
                stage_id,
                "runtime.stage.collective_decision_invalid",
                "unknown weighted-agreement keys",
                unknown_keys=unknown_keys,
                accepted_keys=sorted(WS6D_WEIGHTED_AGREEMENT_KEYS),
            )
        procedure = authored.get("procedure")
        if procedure != "weighted_majority":
            return self._ws6d_collective_decision_error(
                stage_id,
                "runtime.stage.collective_decision_invalid",
                "the weighted-agreement validator accepts only the "
                "weighted_majority procedure",
                procedure=(
                    procedure if isinstance(procedure, str) else type(procedure).__name__
                ),
                accepted_procedures=sorted(WS6D_WEIGHTED_PROCEDURES),
            )
        decision_field = authored.get("decision_field")
        if not isinstance(decision_field, str) or not decision_field:
            return self._ws6d_collective_decision_error(
                stage_id,
                "runtime.stage.collective_decision_invalid",
                "decision_field is required for the weighted_majority "
                "procedure",
                procedure=procedure,
            )
        dissent_field = authored.get("dissent_field")
        if dissent_field is not None and (
            not isinstance(dissent_field, str) or not dissent_field
        ):
            return self._ws6d_collective_decision_error(
                stage_id,
                "runtime.stage.collective_decision_invalid",
                "dissent_field must be a non-empty string when present",
                dissent_field_type=type(dissent_field).__name__,
            )
        if "abstain_value" in authored:
            abstain_value = authored["abstain_value"]
            if abstain_value is None:
                return self._ws6d_collective_decision_error(
                    stage_id,
                    "runtime.stage.collective_decision_invalid",
                    "abstain_value must be a scalar when present; an explicit "
                    "null is not an abstention value",
                    abstain_value_type="null",
                )
            if not isinstance(abstain_value, (str, int, float, bool)):
                return self._ws6d_collective_decision_error(
                    stage_id,
                    "runtime.stage.collective_decision_invalid",
                    "abstain_value must be a scalar (str/int/float/bool) "
                    "when present",
                    abstain_value_type=type(abstain_value).__name__,
                )
        else:
            abstain_value = None

        weighting_source = authored.get("weighting")
        if weighting_source is None or (
            isinstance(weighting_source, Mapping) and not weighting_source
        ):
            return self._ws6d_collective_decision_error(
                stage_id,
                "runtime.stage.collective_decision_weighting_invalid",
                "weighting is mandatory for the weighted_majority procedure "
                "(weights are always explicit; none are invented)",
            )
        if not isinstance(weighting_source, Mapping):
            return self._ws6d_collective_decision_error(
                stage_id,
                "runtime.stage.collective_decision_weighting_invalid",
                "weighting must be a mapping",
                weighting_type=type(weighting_source).__name__,
            )
        weighting_unknown = sorted(
            str(key) for key in weighting_source if key not in WS6D_WEIGHTING_KEYS
        )
        if weighting_unknown:
            return self._ws6d_collective_decision_error(
                stage_id,
                "runtime.stage.collective_decision_weighting_invalid",
                "unknown weighting keys",
                unknown_keys=weighting_unknown,
                accepted_keys=sorted(WS6D_WEIGHTING_KEYS),
            )
        weighting_policy = weighting_source.get("policy")
        if (
            not isinstance(weighting_policy, str)
            or weighting_policy not in WS6D_WEIGHTING_POLICIES
        ):
            return self._ws6d_collective_decision_error(
                stage_id,
                "runtime.stage.collective_decision_weighting_invalid",
                "weighting.policy must be one of the closed D4a weighting "
                "policy vocabulary",
                policy=(
                    weighting_policy
                    if isinstance(weighting_policy, str)
                    else type(weighting_policy).__name__
                ),
                accepted_policies=sorted(WS6D_WEIGHTING_POLICIES),
            )
        members_source = weighting_source.get("members")
        if members_source is None or (
            isinstance(members_source, Mapping) and not members_source
        ):
            return self._ws6d_collective_decision_error(
                stage_id,
                "runtime.stage.collective_decision_weighting_invalid",
                "weighting.members must be a non-empty mapping of explicit "
                "member weights",
            )
        if not isinstance(members_source, Mapping):
            return self._ws6d_collective_decision_error(
                stage_id,
                "runtime.stage.collective_decision_weighting_invalid",
                "weighting.members must be a mapping",
                members_type=type(members_source).__name__,
            )
        weights: dict[str, float | int] = {}
        for member_key, raw_weight in members_source.items():
            if not isinstance(member_key, str) or not member_key:
                return self._ws6d_collective_decision_error(
                    stage_id,
                    "runtime.stage.collective_decision_weighting_invalid",
                    "weighting.members keys must be non-empty member "
                    "references",
                    member_key_type=type(member_key).__name__,
                )
            if member_key not in member_reference_counts:
                return self._ws6d_collective_decision_error(
                    stage_id,
                    "runtime.stage.collective_decision_weighting_invalid",
                    "weighting.members keys must reference declared cluster "
                    "members (authored alias or canonical member reference)",
                    member_reference=member_key,
                    declared_references=sorted(member_reference_counts),
                )
            if member_reference_counts[member_key] > 1:
                return self._ws6d_collective_decision_error(
                    stage_id,
                    "runtime.stage.collective_decision_weighting_invalid",
                    "weighting.members keys must resolve to exactly one "
                    "declared cluster member",
                    member_reference=member_key,
                    member_count=member_reference_counts[member_key],
                )
            if (
                isinstance(raw_weight, bool)
                or not isinstance(raw_weight, (int, float))
                or not math.isfinite(raw_weight)
            ):
                return self._ws6d_collective_decision_error(
                    stage_id,
                    "runtime.stage.collective_decision_weighting_invalid",
                    "weight values must be finite numbers (bool excluded)",
                    member_reference=member_key,
                    weight_type=type(raw_weight).__name__,
                )
            if raw_weight < 0:
                return self._ws6d_collective_decision_error(
                    stage_id,
                    "runtime.stage.collective_decision_weighting_invalid",
                    "weight values must be non-negative",
                    member_reference=member_key,
                    weight=raw_weight,
                )
            weights[member_key] = raw_weight
        missing_weights = sorted(
            reference
            for reference in member_reference_counts
            if reference not in weights
        )
        if missing_weights:
            return self._ws6d_collective_decision_error(
                stage_id,
                "runtime.stage.collective_decision_weighting_invalid",
                "every declared cluster member requires an explicit weight "
                "under the explicit_member_weights policy",
                missing_member_references=missing_weights,
            )

        veto: dict[str, Any] | None = None
        veto_source = authored.get("veto")
        if veto_source is not None:
            if not isinstance(veto_source, Mapping) or not veto_source:
                return self._ws6d_collective_decision_error(
                    stage_id,
                    "runtime.stage.collective_decision_veto_invalid",
                    "veto must be a non-empty mapping when present",
                    veto_type=type(veto_source).__name__,
                )
            veto_unknown = sorted(
                str(key) for key in veto_source if key not in WS6D_VETO_KEYS
            )
            if veto_unknown:
                return self._ws6d_collective_decision_error(
                    stage_id,
                    "runtime.stage.collective_decision_veto_invalid",
                    "unknown veto keys",
                    unknown_keys=veto_unknown,
                    accepted_keys=sorted(WS6D_VETO_KEYS),
                )
            veto_enabled = veto_source.get("enabled")
            if veto_enabled is not True:
                return self._ws6d_collective_decision_error(
                    stage_id,
                    "runtime.stage.collective_decision_veto_invalid",
                    "a veto declaration must be a complete enabled policy; "
                    "an inert veto declaration is rejected (author no veto "
                    "block instead — no implicit veto exists)",
                    enabled_type=type(veto_enabled).__name__,
                )
            veto_policy = veto_source.get("policy")
            if (
                not isinstance(veto_policy, str)
                or veto_policy not in WS6D_VETO_POLICIES
            ):
                return self._ws6d_collective_decision_error(
                    stage_id,
                    "runtime.stage.collective_decision_veto_invalid",
                    "veto.policy must be one of the closed D4a veto policy "
                    "vocabulary",
                    policy=(
                        veto_policy
                        if isinstance(veto_policy, str)
                        else type(veto_policy).__name__
                    ),
                    accepted_policies=sorted(WS6D_VETO_POLICIES),
                )
            veto_threshold = veto_source.get("threshold")
            if (
                isinstance(veto_threshold, bool)
                or not isinstance(veto_threshold, (int, float))
                or not math.isfinite(veto_threshold)
                or veto_threshold <= 0
                or veto_threshold > 1
            ):
                return self._ws6d_collective_decision_error(
                    stage_id,
                    "runtime.stage.collective_decision_veto_invalid",
                    "veto.threshold must be a finite number in (0, 1]",
                    threshold_type=(
                        type(veto_threshold).__name__
                        if not isinstance(veto_threshold, (int, float))
                        or isinstance(veto_threshold, bool)
                        else str(veto_threshold)
                    ),
                )
            if dissent_field is None:
                return self._ws6d_collective_decision_error(
                    stage_id,
                    "runtime.stage.collective_decision_veto_invalid",
                    "the member_dissent_threshold veto policy requires an "
                    "authored dissent_field (member-level dissent must be "
                    "explicitly attributable, never inferred)",
                )
            veto = {
                "enabled": True,
                "policy": veto_policy,
                "threshold": veto_threshold,
            }

        return {
            "procedure": procedure,
            "decision_field": decision_field,
            "abstain_value": abstain_value,
            "dissent_field": dissent_field,
            "weighting": {"policy": weighting_policy, "members": dict(weights)},
            "veto": veto,
        }

    def _ws6c_evaluate_agreement(
        self,
        authored: Mapping[str, Any],
        succeeded: list[tuple[str, str, Mapping[str, Any]]],
    ) -> dict[str, Any]:
        """Evaluate a runtime-local deterministic agreement procedure.

        Consumes the succeeded participant population and produces the
        agreement evidence, the reached determination and the selected
        participant tuple. Evaluation is evidence-only: member
        ineligibility, abstention and dissent are recorded but never fail
        the stage and never alter the agreement grouping. Grouping is by
        canonical-JSON digest of the decision value; groups are ordered by
        digest and a group's value is the first appended (first sorted
        participant) value.
        """
        procedure = str(authored["procedure"])
        decision_field = str(authored["decision_field"])
        abstain_value = authored.get("abstain_value")
        dissent_field = authored.get("dissent_field")

        participant_decisions: dict[str, dict[str, Any]] = {}
        ineligible: dict[str, str] = {}
        abstained: list[str] = []
        eligible: list[str] = []
        dissent_entries: list[dict[str, Any]] = []
        groups: dict[str, dict[str, Any]] = {}

        for participant_key, output_key, payload in sorted(
            succeeded, key=lambda item: item[0]
        ):
            structured = payload.get("structured")
            if not isinstance(structured, Mapping) or "content" not in structured:
                ineligible[participant_key] = "no_structured_output"
                participant_decisions[participant_key] = {
                    "output_key": output_key,
                    "decision_field": decision_field,
                    "value": None,
                    "value_type": None,
                    "digest": None,
                    "eligibility": "ineligible",
                    "reason": "no_structured_output",
                }
                continue
            content = structured.get("content")
            if isinstance(content, Mapping):
                documents = [content]
            elif isinstance(content, list):
                documents = content
            else:
                ineligible[participant_key] = "content_not_object"
                participant_decisions[participant_key] = {
                    "output_key": output_key,
                    "decision_field": decision_field,
                    "value": None,
                    "value_type": None,
                    "digest": None,
                    "eligibility": "ineligible",
                    "reason": "content_not_object",
                }
                continue
            # R-28 interplay: the FIRST document (in document order) that is
            # a mapping containing the decision field supplies the value.
            decision_doc: Mapping[str, Any] | None = None
            decision_value: Any = None
            for document in documents:
                if isinstance(document, Mapping) and decision_field in document:
                    decision_doc = document
                    decision_value = document[decision_field]
                    break
            if decision_doc is None:
                ineligible[participant_key] = "decision_field_absent"
                participant_decisions[participant_key] = {
                    "output_key": output_key,
                    "decision_field": decision_field,
                    "value": None,
                    "value_type": None,
                    "digest": None,
                    "eligibility": "ineligible",
                    "reason": "decision_field_absent",
                }
                continue
            # Dissent is read from the SAME decision document, whether or not
            # the member abstains; dissent is evidence and never alters the
            # agreement grouping.
            if dissent_field is not None and dissent_field in decision_doc:
                dissent_value = decision_doc[dissent_field]
                if _ws6c_truthy(dissent_value):
                    dissent_entries.append(
                        {
                            "participant_key": participant_key,
                            "output_key": output_key,
                            "dissent_field": dissent_field,
                            "dissent_value": dissent_value,
                        }
                    )
            digest = output_digest(decision_value)
            entry: dict[str, Any] = {
                "output_key": output_key,
                "decision_field": decision_field,
                "value": decision_value,
                "value_type": _ws6c_decision_value_type(decision_value),
                "digest": digest,
            }
            if abstain_value is not None and digest == output_digest(abstain_value):
                abstained.append(participant_key)
                entry["eligibility"] = "abstained"
                entry["reason"] = "abstain_value_match"
            else:
                eligible.append(participant_key)
                entry["eligibility"] = "eligible"
                group = groups.get(digest)
                if group is None:
                    groups[digest] = {
                        "digest": digest,
                        "value": decision_value,
                        "value_type": _ws6c_decision_value_type(decision_value),
                        "participants": [participant_key],
                    }
                else:
                    group["participants"].append(participant_key)
            participant_decisions[participant_key] = entry

        ordered_groups = [groups[digest] for digest in sorted(groups)]
        participants = len(eligible)
        top_size = (
            max(len(group["participants"]) for group in ordered_groups)
            if ordered_groups
            else 0
        )
        if procedure == "unanimous_agreement":
            threshold: dict[str, Any] = {
                "kind": "unanimity",
                "participants": participants,
                "required": participants,
                "top_group_size": top_size,
            }
            reached = participants >= 1 and len(ordered_groups) == 1
            winning = ordered_groups[0] if reached else None
        else:
            required = participants // 2 + 1
            top_groups = (
                [
                    group
                    for group in ordered_groups
                    if len(group["participants"]) == top_size
                ]
                if ordered_groups
                else []
            )
            threshold = {
                "kind": "strict_majority",
                "participants": participants,
                "required": required,
                "top_group_size": top_size,
            }
            reached = (
                participants > 0
                and top_size >= required
                and len(top_groups) == 1
            )
            winning = top_groups[0] if reached else None

        evidence: dict[str, Any] = {
            "procedure": procedure,
            "result": "reached" if reached else "not_reached",
            "decision_field": decision_field,
            "abstain_value": abstain_value,
            "dissent_field": dissent_field,
            "eligible_participants": eligible,
            "abstained_participants": abstained,
            "ineligible_participants": ineligible,
            "dissenting_participants": sorted(
                entry["participant_key"] for entry in dissent_entries
            ),
            "participant_decisions": participant_decisions,
            "groups": ordered_groups,
            "threshold": threshold,
            "dissent_entries": dissent_entries,
        }
        selected: tuple[str, str, Mapping[str, Any]] | None = None
        if reached and winning is not None:
            selected_key = winning["participants"][0]
            evidence["agreed_value"] = winning["value"]
            evidence["agreed_value_type"] = winning["value_type"]
            evidence["agreed_value_digest"] = winning["digest"]
            for key, output_key, payload in sorted(
                succeeded, key=lambda item: item[0]
            ):
                if key == selected_key:
                    selected = (key, output_key, payload)
                    break
        return {"reached": reached, "selected": selected, "evidence": evidence}

    @staticmethod
    def _ws6b_build_dissent_evidence(
        agreement_evidence: dict[str, Any] | None,
        member_statuses: dict[str, str],
        non_selected_keys: list[str],
    ) -> dict[str, Any]:
        """WS6-B honest dissent record (commission §6.2).

        Shared by the canonical selected-member pathway and the WS6-D D4a
        non-convergence pathway (byte-identical extraction from the
        selected path). The canonical cluster pathway has NO wired
        dissent-generation mechanism; this is recorded explicitly. Dissent
        is never fabricated and never inferred: non-selection, provider
        failure and governance refusal are each classified as NOT dissent
        (B-CS04).
        """
        dissent_evidence: dict[str, Any] = {
            "available": False,
            "mechanism": None,
            "note": (
                "no wired dissent-generation mechanism on the canonical "
                "cluster pathway (O-R10); the absence of dissent evidence is "
                "not unanimous agreement"
            ),
            "evidence": [],
            "not_dissent": {
                "non_selected_members": non_selected_keys,
                "failed_members": sorted(
                    key
                    for key, status in member_statuses.items()
                    if status == "failed"
                ),
                "refused_members": sorted(
                    key
                    for key, status in member_statuses.items()
                    if status == "refused"
                ),
            },
        }
        if agreement_evidence is not None and agreement_evidence.get(
            "dissent_entries"
        ):
            # WS6-C M6: authored dissent-field evidence (commission §3.3;
            # M5 disposition §5). Genuine dissent is attributable from the
            # authored dissent field of each member's decision document.
            # Dissent never alters the agreement grouping, never infers
            # dissent from non-selection and never fabricates objections.
            dissent_evidence["available"] = True
            dissent_evidence["mechanism"] = "authored_dissent_field"
            dissent_evidence["evidence"] = list(
                agreement_evidence["dissent_entries"]
            )
        return dissent_evidence

    @staticmethod
    def _ws6b_multiplicity_evidence(
        members: dict[str, Any],
        alias_info: dict[str, dict[str, Any]],
    ) -> dict[str, Any]:
        """WS6-B R-28 classification (commission §7.2; WS6-C M4 Option R).

        Shared by the canonical selected-member pathway and the WS6-D D4a
        non-convergence pathway (byte-identical extraction from the
        selected path). A successful envelope classifies as
        ``single_output_materialisation`` when every succeeded member
        materialised exactly one document through the single pathway, and
        as ``cardinality_validated_materialisation`` when any member
        materialised an authored multiple-output document set.
        """
        multiple_output_members: list[dict[str, Any]] = []
        for _m_key, _m_entry in members.items():
            # Alias views carry ``outputs`` as a document list; base entries
            # carry it as the canonical outputs mapping. Only base entries
            # are enumerated here (alias views are derivable views).
            if not isinstance(_m_entry, Mapping):
                continue
            _m_outputs = _m_entry.get("outputs")
            if not isinstance(_m_outputs, Mapping):
                continue
            if _m_entry.get("status") != "succeeded":
                continue
            _m_structured = _m_outputs.get("structured")
            _m_content = (
                _m_structured.get("content")
                if isinstance(_m_structured, Mapping)
                else None
            )
            if isinstance(_m_content, list):
                _m_info = alias_info.get(_m_key) or {}
                _m_item: dict[str, Any] = {
                    "output_key": _m_key,
                    "output_count": len(_m_content),
                }
                if _m_info.get("authored_alias"):
                    _m_item["authored_alias"] = _m_info["authored_alias"]
                if _m_info.get("member_id"):
                    _m_item["member_id"] = _m_info["member_id"]
                multiple_output_members.append(_m_item)
        if multiple_output_members:
            _classification = "cardinality_validated_materialisation"
            _note = (
                "R-28 cardinality-validated materialisation: "
                f"{len(multiple_output_members)} member(s) materialised "
                "an authored multiple-output document set under authored "
                "cardinality bounds; every document was strictly parsed and "
                "CIET-validated"
            )
        else:
            _classification = "single_output_materialisation"
            _note = (
                "single-output materialisation: every succeeded member "
                "materialised exactly one validated JSON document under "
                "R-28 cardinality-validated admission"
            )
        return {
            "classification": _classification,
            "unsupported_member_declarations": [],
            "multiple_output_members": multiple_output_members,
            "note": _note,
        }

    def _ws6d_evaluate_weighted_agreement(
        self,
        authored_weighted: Mapping[str, Any],
        succeeded: list[tuple[str, str, Mapping[str, Any]]],
        member_reference_by_index: Mapping[int, str],
    ) -> dict[str, Any]:
        """WS6-D D4a: evaluate the authored ``weighted_majority`` procedure.

        Mirrors the accepted WS6-C agreement evidence shape with additive
        weighting, member-level dissent-ratio and veto blocks (Instrument 2
        §5/§6). Support weight is the sum of the explicitly authored member
        weights over eligible non-abstaining members supporting the value;
        a strict weighted majority requires ``top_support * 2 >
        total_participating_weight`` with a single top group. Candidate
        discovery order never determines the winner: grouping is by
        canonical-JSON digest and evaluation runs over the sorted
        participant population.

        INV-M3 (weighted path): a member contributes exactly ONE
        participation unit — the decision-field value is collected from
        EVERY document of the member's materialised set and the member
        participates only when all collected values agree by digest;
        otherwise the member is excluded with reason
        ``conflicting_member_outputs`` (the unweighted WS6-C evaluator
        keeps its accepted first-document rule).

        The governed veto is evaluated only over a REACHED agreement, only
        under the authored ``member_dissent_threshold`` policy, and only
        from the member-level dissent ratio (denominator: eligible
        non-abstaining members; failed/refused members never count as
        dissent and non-selection is never dissent). The CCE engine's
        document-level ``dissent_ratio`` remains separate evidence and is
        never promoted to the institutional veto.
        """
        procedure = str(authored_weighted["procedure"])
        decision_field = str(authored_weighted["decision_field"])
        abstain_value = authored_weighted.get("abstain_value")
        dissent_field = authored_weighted.get("dissent_field")
        weighting = authored_weighted["weighting"]
        weighting_policy = str(weighting["policy"])
        member_weights: dict[str, Any] = dict(weighting["members"])
        veto = authored_weighted.get("veto")

        participant_decisions: dict[str, dict[str, Any]] = {}
        ineligible: dict[str, str] = {}
        abstained: list[str] = []
        eligible: list[str] = []
        dissent_entries: list[dict[str, Any]] = []
        groups: dict[str, dict[str, Any]] = {}

        for participant_key, output_key, payload in sorted(
            succeeded, key=lambda item: item[0]
        ):
            row_index = int(participant_key.rsplit("#", 1)[1])
            if row_index not in member_reference_by_index:
                # Loud internal-consistency failure: the weighting validator
                # guarantees a declared reference for every member row.
                raise ValueError(
                    "weighted agreement member reference missing for "
                    f"participant {participant_key!r}"
                )
            member_reference = member_reference_by_index[row_index]
            try:
                weight = member_weights[member_reference]
            except KeyError as exc:
                raise ValueError(
                    "weighted agreement weight missing for member "
                    f"reference {member_reference!r}"
                ) from exc
            structured = payload.get("structured")
            if not isinstance(structured, Mapping) or "content" not in structured:
                ineligible[participant_key] = "no_structured_output"
                participant_decisions[participant_key] = {
                    "output_key": output_key,
                    "decision_field": decision_field,
                    "member_reference": member_reference,
                    "weight": weight,
                    "value": None,
                    "value_type": None,
                    "digest": None,
                    "eligibility": "ineligible",
                    "reason": "no_structured_output",
                }
                continue
            content = structured.get("content")
            if isinstance(content, Mapping):
                documents = [content]
            elif isinstance(content, list):
                documents = content
            else:
                ineligible[participant_key] = "content_not_object"
                participant_decisions[participant_key] = {
                    "output_key": output_key,
                    "decision_field": decision_field,
                    "member_reference": member_reference,
                    "weight": weight,
                    "value": None,
                    "value_type": None,
                    "digest": None,
                    "eligibility": "ineligible",
                    "reason": "content_not_object",
                }
                continue
            # INV-M3: collect the decision-field value from EVERY document;
            # participation requires digest agreement across the set. The
            # first containing document supplies the dissent document.
            decision_values: list[Any] = []
            decision_doc: Mapping[str, Any] | None = None
            decision_doc_index: int | None = None
            for document_index, document in enumerate(documents):
                if isinstance(document, Mapping) and decision_field in document:
                    decision_values.append(document[decision_field])
                    if decision_doc is None:
                        decision_doc = document
                        decision_doc_index = document_index
            if decision_doc is None:
                ineligible[participant_key] = "decision_field_absent"
                participant_decisions[participant_key] = {
                    "output_key": output_key,
                    "decision_field": decision_field,
                    "member_reference": member_reference,
                    "weight": weight,
                    "value": None,
                    "value_type": None,
                    "digest": None,
                    "eligibility": "ineligible",
                    "reason": "decision_field_absent",
                }
                continue
            digests = [output_digest(value) for value in decision_values]
            if len(set(digests)) > 1:
                ineligible[participant_key] = "conflicting_member_outputs"
                participant_decisions[participant_key] = {
                    "output_key": output_key,
                    "decision_field": decision_field,
                    "member_reference": member_reference,
                    "weight": weight,
                    "value": None,
                    "value_type": None,
                    "digest": None,
                    "eligibility": "ineligible",
                    "reason": "conflicting_member_outputs",
                }
                continue
            decision_value = decision_values[0]
            digest = digests[0]
            # Dissent is read from the SAME decision document, whether or
            # not the member abstains; dissent is evidence and never alters
            # the agreement grouping.
            if dissent_field is not None and dissent_field in decision_doc:
                dissent_value = decision_doc[dissent_field]
                if _ws6c_truthy(dissent_value):
                    dissent_entries.append(
                        {
                            "participant_key": participant_key,
                            "output_key": output_key,
                            "dissent_field": dissent_field,
                            "dissent_value": dissent_value,
                        }
                    )
            entry: dict[str, Any] = {
                "output_key": output_key,
                "decision_field": decision_field,
                "member_reference": member_reference,
                "weight": weight,
                "decision_document_index": decision_doc_index,
                "value": decision_value,
                "value_type": _ws6c_decision_value_type(decision_value),
                "digest": digest,
            }
            if abstain_value is not None and digest == output_digest(abstain_value):
                abstained.append(participant_key)
                entry["eligibility"] = "abstained"
                entry["reason"] = "abstain_value_match"
            else:
                eligible.append(participant_key)
                entry["eligibility"] = "eligible"
                group = groups.get(digest)
                if group is None:
                    groups[digest] = {
                        "digest": digest,
                        "value": decision_value,
                        "value_type": _ws6c_decision_value_type(decision_value),
                        "participants": [participant_key],
                        "participant_weights": {participant_key: weight},
                    }
                else:
                    group["participants"].append(participant_key)
                    group["participant_weights"][participant_key] = weight
            participant_decisions[participant_key] = entry

        ordered_groups = [groups[digest] for digest in sorted(groups)]
        for group in ordered_groups:
            group["support_weight"] = sum(group["participant_weights"].values())
        total_weight = sum(
            entry["weight"]
            for entry in participant_decisions.values()
            if entry.get("eligibility") == "eligible"
        )
        top_support = (
            max(group["support_weight"] for group in ordered_groups)
            if ordered_groups
            else 0
        )
        top_groups = (
            [
                group
                for group in ordered_groups
                if group["support_weight"] == top_support
            ]
            if ordered_groups
            else []
        )
        threshold: dict[str, Any] = {
            "kind": "strict_weighted_majority",
            "participants": len(eligible),
            "total_participating_weight": total_weight,
            "top_group_support_weight": top_support,
        }
        reached = (
            total_weight > 0
            and len(top_groups) == 1
            and top_support * 2 > total_weight
        )
        winning = top_groups[0] if reached else None

        dissenting_participants = sorted(
            entry["participant_key"] for entry in dissent_entries
        )
        # Member-level dissent ratio (IMP09): numerator counts dissenting
        # ELIGIBLE non-abstaining members; denominator is the eligible
        # non-abstaining population. Abstentions are excluded from both;
        # failed and refused members never count as dissent; non-selection
        # is never dissent.
        dissenting_eligible = sorted(
            key
            for key in dissenting_participants
            if participant_decisions.get(key, {}).get("eligibility") == "eligible"
        )
        denominator = len(eligible)
        numerator = len(dissenting_eligible)
        dissent_ratio_value = (numerator / denominator) if denominator else None
        dissent_ratio: dict[str, Any] = {
            "numerator": numerator,
            "denominator": denominator,
            "ratio": dissent_ratio_value,
            "eligible_non_abstaining_count": denominator,
            "dissenting_eligible_members": dissenting_eligible,
        }

        if veto is not None:
            veto_threshold = veto["threshold"]
            veto_evaluated = reached and denominator > 0
            veto_triggered = bool(
                veto_evaluated
                and dissent_ratio_value is not None
                and dissent_ratio_value >= veto_threshold
            )
            veto_block: dict[str, Any] = {
                "authored": True,
                "policy": veto["policy"],
                "threshold": veto_threshold,
                "evaluated": veto_evaluated,
                "dissent_ratio": dissent_ratio_value,
                "dissenting_eligible_members": dissenting_eligible,
                "eligible_non_abstaining_count": denominator,
                "triggered": veto_triggered,
                "status": "triggered" if veto_triggered else "not_triggered",
            }
        else:
            # F21: no veto policy authored — no implicit veto and no
            # automatic blocking authority from a dissenting member.
            veto_triggered = False
            veto_block = {
                "authored": False,
                "policy": None,
                "threshold": None,
                "evaluated": False,
                "dissent_ratio": dissent_ratio_value,
                "dissenting_eligible_members": dissenting_eligible,
                "eligible_non_abstaining_count": denominator,
                "triggered": False,
                "status": "no_authored_veto_policy",
            }

        evidence: dict[str, Any] = {
            "procedure": procedure,
            "result": "reached" if reached else "not_reached",
            "decision_field": decision_field,
            "abstain_value": abstain_value,
            "dissent_field": dissent_field,
            "eligible_participants": eligible,
            "abstained_participants": abstained,
            "ineligible_participants": ineligible,
            "dissenting_participants": dissenting_participants,
            "participant_decisions": participant_decisions,
            "groups": ordered_groups,
            "threshold": threshold,
            "dissent_entries": dissent_entries,
            "weighting": {
                "policy": weighting_policy,
                "member_weights": dict(member_weights),
                "total_participating_weight": total_weight,
                "support_weights": {
                    group["digest"]: group["support_weight"]
                    for group in ordered_groups
                },
                "agreement_threshold": "strict_weighted_majority",
            },
            "dissent_ratio": dissent_ratio,
            "veto": veto_block,
        }

        if veto_triggered:
            # VETOED is a valid non-converged outcome (Instrument 2 §7): the
            # agreement evidence keeps its reached result; no selection is
            # fabricated and the veto attribution is explicit.
            decision_status = "VETOED"
            reason_code = "member_dissent_threshold_met"
        elif reached:
            decision_status = "DECIDED"
            reason_code = None
        elif (
            total_weight > 0
            and len(top_groups) == 2
            and top_support * 2 == total_weight
        ):
            # Weighted 50/50 deadlock: exactly two top groups whose support
            # weights tie at exactly half the participating weight. No
            # implicit tie-break and no Arbiter appointment.
            decision_status = "DEADLOCK"
            reason_code = "equal_voice_tie"
        else:
            decision_status = "NO_AGREEMENT"
            reason_code = "weighted_majority_not_reached"

        selected: tuple[str, str, Mapping[str, Any]] | None = None
        if reached and winning is not None:
            selected_key = winning["participants"][0]
            evidence["agreed_value"] = winning["value"]
            evidence["agreed_value_type"] = winning["value_type"]
            evidence["agreed_value_digest"] = winning["digest"]
            for key, output_key, payload in sorted(
                succeeded, key=lambda item: item[0]
            ):
                if key == selected_key:
                    selected = (key, output_key, payload)
                    break
        return {
            "reached": reached,
            "selected": selected,
            "evidence": evidence,
            "decision_status": decision_status,
            "reason_code": reason_code,
        }

    @staticmethod
    def _ws6d_unweighted_decision_status(
        evidence: Mapping[str, Any],
    ) -> dict[str, Any]:
        """WS6-D D4a: project an unweighted Equal-Voice agreement evidence
        onto the D0 closed decision-status vocabulary.

        The WS6-C evaluation semantics are UNCHANGED (D-5): this projection
        only classifies the already-computed evidence. DEADLOCK is a
        strict-majority tie — exactly two top groups whose participant
        counts each cover exactly half the eligible population.
        """
        if evidence.get("result") == "reached":
            return {"decision_status": "DECIDED", "reason_code": None}
        threshold = evidence["threshold"]
        procedure = str(evidence["procedure"])
        if (
            threshold["kind"] == "strict_majority"
            and threshold["top_group_size"] * 2 == threshold["participants"]
        ):
            top_groups = [
                group
                for group in evidence["groups"]
                if len(group["participants"]) == threshold["top_group_size"]
            ]
            if len(top_groups) == 2:
                return {"decision_status": "DEADLOCK", "reason_code": "equal_voice_tie"}
        reason_code = {
            "unanimous_agreement": "unanimity_not_achieved",
            "majority_agreement": "agreement_threshold_not_met",
        }.get(procedure, "agreement_not_reached")
        return {"decision_status": "NO_AGREEMENT", "reason_code": reason_code}

    @staticmethod
    def _ws6d_selected_output_index(
        selected_payload: Mapping[str, Any],
        decision_field: str,
    ) -> int | None:
        """WS6-D D0: document index (in materialised document order) of the
        first document that is a mapping containing the decision field.
        Omitted (None) when no such document exists."""
        structured = selected_payload.get("structured")
        content = structured.get("content") if isinstance(structured, Mapping) else None
        if isinstance(content, Mapping):
            documents: list[Any] = [content]
        elif isinstance(content, list):
            documents = list(content)
        else:
            return None
        for document_index, document in enumerate(documents):
            if isinstance(document, Mapping) and decision_field in document:
                return document_index
        return None

    def _ws6d_collective_outcome(
        self,
        *,
        decision_status: str,
        reason_code: str | None,
        evidence: Mapping[str, Any],
        procedure: str,
        trace_id: str,
        stage_id: str,
        selected_output_key: str | None,
        selected_payload: Mapping[str, Any] | None,
        member_id_by_output_key: Mapping[str, str],
        deliberation: Mapping[str, Any] | None = None,
        arbiter_adjudication: Mapping[str, Any] | None = None,
    ) -> dict[str, Any]:
        """WS6-D D0: build the collective-outcome stage output.

        Schema ``ws6d-collective-outcome:1.0``. Optional-null fields are
        OMITTED rather than emitted as explicit nulls: the frozen WS-3
        walk treats an explicit null as
        ``binding.reference.unresolved_path``, so absent facts are absent
        keys. NO_AGREEMENT, DEADLOCK and VETOED are valid unresolved
        outcomes — never runtime failures and never fabricated decisions.
        WS6-D D5 extends the valid vocabulary with CEILING_EXCEEDED,
        ESCALATED and AUTHORITY_UNAVAILABLE (plan §9); their additive
        resolution classifications never alter the accepted D0/D4a
        outcomes (byte-identical compatibility when the kwargs are
        omitted).
        """
        decided = decision_status == "DECIDED"
        outcome: dict[str, Any] = {
            "schema_version": WS6D_COLLECTIVE_OUTCOME_SCHEMA_VERSION,
            "execution_status": "completed",
            "decision_status": decision_status,
            "decision": {"reached": decided, "value_present": decided},
            "resolution": {
                "strategy": procedure,
                "attempted": False,
                "result": (
                    "decided"
                    if decided
                    else "vetoed"
                    if decision_status == "VETOED"
                    else "ceiling_exceeded"
                    if decision_status == "CEILING_EXCEEDED"
                    else "escalated"
                    if decision_status == "ESCALATED"
                    else "authority_unavailable"
                    if decision_status == "AUTHORITY_UNAVAILABLE"
                    else "unresolved"
                ),
            },
            "eligible_member_count": len(evidence["eligible_participants"]),
            "candidate_count": len(evidence["groups"]),
            "evaluations": {"cce": {"evaluated": False}},
        }
        if decided and selected_payload is not None and selected_output_key is not None:
            outcome["decision"]["value"] = evidence.get("agreed_value")
            outcome["decision"]["value_type"] = evidence.get("agreed_value_type")
            selected_member_id = member_id_by_output_key.get(selected_output_key)
            if selected_member_id is not None:
                outcome["selected_member_id"] = selected_member_id
            selected_output_index = self._ws6d_selected_output_index(
                selected_payload, str(evidence["decision_field"])
            )
            if selected_output_index is not None:
                outcome["selected_output_index"] = selected_output_index
        if reason_code is not None:
            outcome["reason"] = {"code": reason_code}
        outcome["journal_reference"] = {
            "execution_id": trace_id,
            "stage_id": stage_id,
            "decision_procedure": procedure,
        }
        # Weighting/veto addressability (Instrument 2 §8): the applied
        # weighting policy, member weights, support weights, total
        # participating weight, agreement threshold, dissent ratio and
        # veto status are each addressable through the outcome's agreement
        # summary (full evidence remains addressable at ``agreement``).
        agreement_summary: dict[str, Any] = {
            "procedure": procedure,
            "agreement_threshold": evidence["threshold"]["kind"],
        }
        weighting_evidence = evidence.get("weighting")
        if weighting_evidence is not None:
            agreement_summary["weighting_policy"] = weighting_evidence["policy"]
            agreement_summary["member_weights"] = dict(
                weighting_evidence["member_weights"]
            )
            agreement_summary["support_weights"] = dict(
                weighting_evidence["support_weights"]
            )
            agreement_summary["total_participating_weight"] = weighting_evidence[
                "total_participating_weight"
            ]
        veto_evidence = evidence.get("veto")
        if veto_evidence is not None:
            agreement_summary["veto_policy"] = veto_evidence["policy"]
            agreement_summary["veto_threshold"] = veto_evidence["threshold"]
            agreement_summary["dissent_ratio"] = veto_evidence["dissent_ratio"]
            agreement_summary["veto_status"] = veto_evidence["status"]
        else:
            agreement_summary["veto_status"] = "no_authored_veto_policy"
        outcome["agreement"] = agreement_summary
        # WS6-D D5: additive deliberation/adjudication carriage on the
        # deliberating pathways only — never present on the accepted D4a
        # outcomes (byte-identical compatibility).
        if deliberation is not None:
            outcome["deliberation"] = dict(deliberation)
        if arbiter_adjudication is not None:
            outcome["arbiter_adjudication"] = dict(arbiter_adjudication)
        return outcome

    @staticmethod
    def _ws6d_typed_value_label(value: Any) -> str:
        """WS6-D D4b: deterministic Chord value-type label for a projected
        decision value (mirrors the accepted B-CS02 classification; boolean
        before integer, no cross-type coercion)."""
        if value is None:
            return "null"
        if isinstance(value, bool):
            return "boolean"
        if isinstance(value, int):
            return "integer"
        if isinstance(value, float):
            return "number"
        if isinstance(value, str):
            return "string"
        if isinstance(value, Mapping):
            return "object"
        if isinstance(value, list):
            return "array"
        return type(value).__name__

    @staticmethod
    def _ws6d_finalise_cce_dispatch(result: dict[str, Any]) -> dict[str, Any]:
        """Attach the compact arbitration-level CCE summary to a completed
        ``cce_only``/``both`` dispatch record (non-error exits only)."""
        cce_evidence = result.get("cce_evidence") or {}
        tie = cce_evidence.get("tie") or {}
        result["cce_summary"] = {
            "evaluated": bool(cce_evidence.get("evaluated", False)),
            "ranking_policy": str(result.get("ranking_policy") or ""),
            "policy_status": str(cce_evidence.get("policy_status", "unavailable")),
            "decision_status": str(result["decision_status"]),
            "candidate_count": int(cce_evidence.get("candidate_count", 0)),
            "eligible_member_count": int(
                cce_evidence.get("eligible_member_count", 0)
            ),
            "tie_detected": bool(tie.get("detected", False)),
            "engine_veto_triggered": bool(
                cce_evidence.get("engine_veto_triggered", False)
            ),
        }
        return result

    def _ws6d_evaluate_cce_mode(
        self,
        *,
        ws6d_contract: Mapping[str, Any],
        succeeded: list[tuple[str, str, Mapping[str, Any]]],
        alias_info: Mapping[str, Mapping[str, Any]],
        member_id_by_output_key: Mapping[str, str],
        member_reference_by_index: Mapping[int, str],
        context: PersonaRuntimeContext,
        stage_id: str,
    ) -> dict[str, Any]:
        """WS6-D D4b (commission §3.1/§3.3): evaluate a ``cce_only`` or
        ``both`` collective decision over the succeeded member population.

        Binding architecture: the UNCHANGED consensus engine is invoked
        through the bounded adapter purely as a RANKING operation. Ranking
        evidence never silently confers decision authority — a DECIDED
        outcome requires (1) an explicitly authorised ranking policy,
        (2) an unambiguous top group under the authorised ranking key and
        (3) a present typed decision projection. Equal-Voice is evaluated
        independently for both mode; compatible outcomes bind the
        Equal-Voice agreed value and incompatible outcomes produce
        MODEL_CONFLICT. Engine dissent and member-level dissent remain
        separate evidences; the engine veto is consequential at mode level
        only and never silently substitutes the member-level governed veto.

        ``stage_error`` is set ONLY for fail-explicit adapter/engine
        contract failures — never converted into a silent non-convergence.
        """
        mode = str(ws6d_contract["mode"])
        cce_cfg = ws6d_contract.get("cce") or {}
        projection_cfg = ws6d_contract.get("decision_projection") or {}
        ranking_policy = str(cce_cfg.get("ranking_policy") or "")
        projection_field = str(projection_cfg.get("field") or "")
        projection_comparison = str(projection_cfg.get("comparison") or "")
        result: dict[str, Any] = {
            "mode": mode,
            "strategy": ranking_policy,
            "classification": "cce_integration_ranking_to_typed_decision",
            "ranking_policy": ranking_policy,
            "projection_field": projection_field,
            "decision_status": None,
            "reason_code": None,
            "cce_evidence": None,
            "equal_voice_evidence": None,
            "equal_voice_procedure": None,
            "equal_voice_decision_status": None,
            "equal_voice_reason_code": None,
            "selected": None,
            "selected_value": None,
            "selected_value_type": None,
            "selected_output_index": None,
            "selected_member_id": None,
            "cce_summary": None,
            "model_conflict": None,
            "stage_error": None,
        }

        # (A) Both-mode: Equal-Voice is evaluated independently FIRST
        # through the SAME accepted D4a/WS6-C evaluators. No existing
        # Equal-Voice behaviour changes because the CCE adapter exists.
        ev_selected: tuple[str, str, Mapping[str, Any]] | None = None
        if mode == "both":
            ws6d_authored_decision = ws6d_contract["equal_voice"]
            ws6d_procedure = str(ws6d_authored_decision["procedure"])
            if ws6d_procedure == "weighted_majority":
                agreement_result = self._ws6d_evaluate_weighted_agreement(
                    ws6d_authored_decision,
                    succeeded,
                    member_reference_by_index,
                )
            else:
                agreement_result = self._ws6c_evaluate_agreement(
                    ws6d_authored_decision, succeeded
                )
                agreement_result.update(
                    self._ws6d_unweighted_decision_status(
                        agreement_result["evidence"]
                    )
                )
            result["equal_voice_procedure"] = ws6d_procedure
            result["equal_voice_evidence"] = dict(agreement_result["evidence"])
            result["equal_voice_decision_status"] = str(
                agreement_result["decision_status"]
            )
            result["equal_voice_reason_code"] = agreement_result.get("reason_code")
            ev_selected = agreement_result.get("selected")

        eligible_member_count = len({str(item[0]) for item in succeeded})
        eligible_member_output_keys = sorted({str(item[1]) for item in succeeded})

        # (B) Policy authorisation BEFORE any engine invocation (commission
        # §5.1: no request may embed an arbitrary executable ranking
        # algorithm; an unrecognised policy identity never reaches the
        # engine and never falls back to an implicit ordering).
        if ranking_policy not in WS6D_CCE_RANKING_POLICIES:
            result["decision_status"] = "NO_AGREEMENT"
            result["reason_code"] = "cce_ranking_policy_unavailable"
            result["cce_evidence"] = {
                "evaluated": False,
                "ranking_policy": ranking_policy,
                "policy_status": "unavailable",
                "eligible_member_count": eligible_member_count,
            }
            if mode == "both":
                # The unauthorised policy leaves the CCE side unresolved;
                # the same both-mode precedence as (F) applies — never a
                # silent override of an independently evaluated
                # Equal-Voice outcome.
                ev_status = result["equal_voice_decision_status"]
                ev_reason = result["equal_voice_reason_code"]
                if ev_status == "VETOED":
                    result["decision_status"], result["reason_code"] = (
                        "VETOED",
                        ev_reason,
                    )
                elif ev_status != "DECIDED":
                    result["decision_status"], result["reason_code"] = (
                        ev_status,
                        ev_reason,
                    )
                # EV DECIDED keeps NO_AGREEMENT with the CCE reason.
            return self._ws6d_finalise_cce_dispatch(result)

        # (C) Candidate construction: ONE ranking candidate per materialised
        # output document (R-28 multiplicity — INV-M4). Zero candidates is an
        # explicit insufficient-candidates non-convergence — never an engine
        # invocation and never a silent success. Members that succeeded but
        # produced no valid candidate document remain attributable.
        candidates = build_cce_candidates(
            succeeded, alias_info, member_id_by_output_key
        )
        excluded_members: dict[str, str] = {}
        candidate_participants = {
            str(item["participant_key"]) for item in candidates
        }
        for participant_key, _output_key, _payload in succeeded:
            if str(participant_key) not in candidate_participants:
                excluded_members[str(participant_key)] = (
                    "no_valid_candidate_document"
                )
        if not candidates:
            result["decision_status"] = "NO_AGREEMENT"
            result["reason_code"] = "cce_insufficient_candidates"
            result["cce_evidence"] = {
                "evaluated": False,
                "ranking_policy": ranking_policy,
                "policy_status": "valid",
                "candidate_count": 0,
                "eligible_member_count": eligible_member_count,
                "eligible_member_output_keys": eligible_member_output_keys,
                "excluded_members": excluded_members,
            }
            return self._ws6d_finalise_cce_dispatch(result)

        # (D) Engine invocation through the bounded adapter. Engine/adapter
        # contract failures are FAIL-EXPLICIT stage errors — never silently
        # converted into a non-converged outcome.
        from cognition.engine.exceptions import ConsensusComputationError

        try:
            invoke_result = invoke_cce(
                candidates,
                execution_id=str(context.trace_id),
                request_id=str(getattr(context, "correlation_id", "") or ""),
                risk_level="",
                governance_profile_id=str(
                    getattr(context, "governance_profile_id", "") or ""
                ),
                policy_version=str(
                    getattr(context, "default_governance_schema_version", "") or ""
                ),
                determinism_seed=str(getattr(context, "randomness_seed", "") or ""),
            )
        except (AdapterContractError, ConsensusComputationError) as exc:
            result["stage_error"] = canonical_error(
                code="runtime.stage.cce_integration_failed",
                message=(
                    f"Cluster stage {stage_id!r} CCE integration failed "
                    f"({type(exc).__name__}): {exc}"
                ),
                origin="stage_executor",
                metadata={
                    "stage_id": stage_id,
                    "phase": (
                        "adapter_contract"
                        if isinstance(exc, AdapterContractError)
                        else "consensus_computation"
                    ),
                    "ranking_policy": ranking_policy,
                    "candidate_count": len(candidates),
                },
            )
            return result

        engine_veto = bool(invoke_result["veto_triggered"])
        top_group = detect_top_group(invoke_result["ordered_candidates"])
        tie_detected = len(top_group) > 1

        # Ranking evidence: every candidate stays attributable in ranked
        # order with its score/dissent/digest evidence. Candidate discovery
        # order never determines the winner — the adapter's canonical order
        # plus the reproduced stable ranking key keep this evidence
        # reproducible under input-order permutation (F24).
        ranked_evidence: list[dict[str, Any]] = []
        for entry in invoke_result["ordered_candidates"]:
            ranked_entry: dict[str, Any] = {
                "participant_key": str(entry["participant_key"]),
                "output_key": str(entry["output_key"]),
                "output_index": int(entry["output_index"]),
                "persona_id": str(entry["persona_id"]),
                "member_id": entry["member_id"],
                "member_reference": str(entry["member_reference"]),
                "authored_alias": entry["authored_alias"],
                "score_source": str(entry["score_source"]),
                "dissent": bool(entry["dissent"]),
                "document_digest": str(entry["document_digest"]),
            }
            if entry["score"] is not None:
                ranked_entry["score"] = float(entry["score"])
            if entry["confidence"] is not None:
                ranked_entry["confidence"] = float(entry["confidence"])
            ranked_evidence.append(ranked_entry)

        cce_evidence: dict[str, Any] = {
            "evaluated": True,
            "ranking_policy": ranking_policy,
            "policy_status": "authorised",
            "aggregation_mode": str(invoke_result["aggregation_mode"]),
            "candidate_count": len(candidates),
            "eligible_member_count": eligible_member_count,
            "eligible_member_output_keys": eligible_member_output_keys,
            "excluded_members": excluded_members,
            "ranked_candidates": ranked_evidence,
            "tie": {
                "detected": tie_detected,
                "top_group_size": len(top_group),
                "top_group_participant_keys": sorted(
                    {str(item["participant_key"]) for item in top_group}
                ),
            },
            "engine_dissent_ratio": float(invoke_result["dissent_ratio"]),
            "engine_veto_triggered": engine_veto,
            "engine": {
                "aggregation_mode": str(invoke_result["aggregation_mode"]),
                "rationale": dict(invoke_result["rationale"]),
            },
        }
        if engine_veto:
            cce_evidence["veto_basis"] = "engine_dissent_ratio"
        result["cce_evidence"] = cce_evidence

        selected_candidate = invoke_result["selected_candidate"]

        # (E) Ranking-to-decision determination. Order: engine veto, ranking
        # tie, projection presence. The engine's incidental persona_id
        # string ordering is NEVER a tie-break (detect_top_group uses the
        # full authorised ranking key).
        cce_status: str
        cce_reason: str | None
        projected_value: Any = None
        projected_type_label = "null"
        if engine_veto:
            cce_status, cce_reason = "VETOED", "cce_dissent_veto"
        elif tie_detected:
            cce_status, cce_reason = "NO_AGREEMENT", "cce_ranking_tie"
        else:
            projected_value, projected_present = project_decision(
                selected_candidate["document"], projection_field
            )
            if not projected_present:
                cce_status, cce_reason = (
                    "NO_AGREEMENT",
                    "decision_projection_missing",
                )
            else:
                cce_status, cce_reason = "DECIDED", None
                projected_type_label = self._ws6d_typed_value_label(projected_value)
                cce_evidence["projection"] = {
                    "field": projection_field,
                    "comparison": projection_comparison,
                    "value_present": True,
                    "value_type": projected_type_label,
                    "value": projected_value,
                    "document_participant_key": str(
                        selected_candidate["participant_key"]
                    ),
                    "document_output_index": int(
                        selected_candidate["output_index"]
                    ),
                }

        cce_binding: dict[str, Any] | None = None
        if cce_status == "DECIDED":
            # The selected member identity is resolved by EXACT
            # (participant_key, output_key) match into the succeeded
            # population — the engine's persona_id string is ranking
            # evidence only, never the binding key.
            cce_selected: tuple[str, str, Mapping[str, Any]] | None = None
            for participant_key, output_key, payload in succeeded:
                if (str(participant_key), str(output_key)) == (
                    str(selected_candidate["participant_key"]),
                    str(selected_candidate["output_key"]),
                ):
                    cce_selected = (participant_key, output_key, payload)
                    break
            if cce_selected is None:
                result["stage_error"] = canonical_error(
                    code="runtime.stage.cce_integration_failed",
                    message=(
                        f"Cluster stage {stage_id!r} CCE adapter selected a "
                        "candidate that cannot be mapped onto the succeeded "
                        "member population (adapter contract violation)"
                    ),
                    origin="stage_executor",
                    metadata={
                        "stage_id": stage_id,
                        "phase": "adapter_contract",
                        "selected_participant_key": str(
                            selected_candidate["participant_key"]
                        ),
                        "selected_output_key": str(
                            selected_candidate["output_key"]
                        ),
                    },
                )
                return result
            cce_evidence["selected_candidate"] = {
                "participant_key": str(selected_candidate["participant_key"]),
                "output_key": str(selected_candidate["output_key"]),
                "output_index": int(selected_candidate["output_index"]),
                "persona_id": str(selected_candidate["persona_id"]),
                "document_digest": str(selected_candidate["document_digest"]),
            }
            cce_binding = {
                "selected": cce_selected,
                "selected_value": projected_value,
                "selected_value_type": projected_type_label,
                "selected_output_index": int(selected_candidate["output_index"]),
                "selected_member_id": (
                    selected_candidate["member_id"]
                    if selected_candidate["member_id"] is not None
                    else member_id_by_output_key.get(
                        str(selected_candidate["output_key"])
                    )
                ),
            }

        # (F) Both-mode precedence (binding decision 8): engine veto →
        # VETOED (engine dissent consequential at mode level); Equal-Voice
        # VETOED → VETOED (member-level governed veto, authoritative);
        # both DECIDED → typed comparison (equal → DECIDED binding the
        # Equal-Voice agreed value; mismatch → MODEL_CONFLICT); CCE decided
        # with Equal-Voice unresolved → the Equal-Voice outcome stands
        # verbatim; CCE unresolved with Equal-Voice decided → explicit
        # NO_AGREEMENT with the CCE reason; both unresolved → the
        # Equal-Voice outcome stands verbatim. No implicit arbitration and
        # no silent conflict resolution anywhere.
        final_status: str
        final_reason: str | None
        binding: dict[str, Any] | None = None
        ev_status = result["equal_voice_decision_status"]
        ev_reason = result["equal_voice_reason_code"]
        ev_binding: dict[str, Any] | None = None
        if mode == "both" and ev_status == "DECIDED":
            # Equal-Voice binding evidence is resolved even when it never
            # becomes the binding, so evaluation evidence stays complete.
            ev_agreed_value = result["equal_voice_evidence"].get("agreed_value")
            if ev_selected is None:
                result["stage_error"] = canonical_error(
                    code="runtime.stage.cce_integration_failed",
                    message=(
                        f"Cluster stage {stage_id!r} Equal-Voice evaluation "
                        "reached a decision without a selectable member "
                        "(agreement contract violation)"
                    ),
                    origin="stage_executor",
                    metadata={"stage_id": stage_id, "phase": "adapter_contract"},
                )
                return result
            ev_decision_field = str(
                ws6d_contract["equal_voice"].get("decision_field") or ""
            )
            ev_binding = {
                "selected": ev_selected,
                "selected_value": ev_agreed_value,
                "selected_value_type": str(
                    result["equal_voice_evidence"].get("agreed_value_type") or ""
                ),
                "selected_output_index": self._ws6d_selected_output_index(
                    ev_selected[2], ev_decision_field
                ),
                "selected_member_id": member_id_by_output_key.get(
                    str(ev_selected[1])
                ),
            }
        if mode == "both":
            if cce_status == "VETOED":
                final_status, final_reason = "VETOED", cce_reason
            elif ev_status == "VETOED":
                final_status, final_reason = "VETOED", ev_reason
            elif cce_status == "DECIDED" and ev_status == "DECIDED":
                compare_status, label_cce, label_ev = typed_compare(
                    projected_value, ev_binding["selected_value"]
                )
                if compare_status == "equal":
                    final_status, final_reason = "DECIDED", None
                    binding = ev_binding
                else:
                    final_status, final_reason = (
                        "MODEL_CONFLICT",
                        "model_conflict",
                    )
                    result["model_conflict"] = {
                        "outcome": compare_status,
                        "cce_value_type": label_cce,
                        "equal_voice_value_type": label_ev,
                    }
            elif cce_status == "DECIDED":
                # CCE ranked a winner but Equal-Voice did not converge: the
                # Equal-Voice outcome stands verbatim; ranking never
                # silently overrides it.
                final_status, final_reason = ev_status, ev_reason
            elif ev_status == "DECIDED":
                # Equal-Voice decided but CCE could not resolve an
                # unambiguous winner: explicit non-success with the CCE
                # reason; the decision is NOT taken from the ranking.
                final_status, final_reason = "NO_AGREEMENT", cce_reason
            else:
                final_status, final_reason = ev_status, ev_reason
        elif cce_status == "DECIDED":
            final_status, final_reason = "DECIDED", None
            binding = cce_binding
        else:
            final_status, final_reason = cce_status, cce_reason

        result["decision_status"] = final_status
        result["reason_code"] = final_reason
        if binding is not None:
            result["selected"] = binding["selected"]
            result["selected_value"] = binding["selected_value"]
            result["selected_value_type"] = binding["selected_value_type"]
            result["selected_output_index"] = binding["selected_output_index"]
            result["selected_member_id"] = binding["selected_member_id"]
        return self._ws6d_finalise_cce_dispatch(result)

    def _ws6d_collective_outcome_cce(
        self,
        *,
        decision_status: str,
        reason_code: str | None,
        cce_result: Mapping[str, Any],
        trace_id: str,
        stage_id: str,
        deliberation: Mapping[str, Any] | None = None,
        arbiter_adjudication: Mapping[str, Any] | None = None,
    ) -> dict[str, Any]:
        """WS6-D D0/D4b: build the collective-outcome stage output for a
        CCE-integrated (``cce_only``/``both``) decision.

        Schema ``ws6d-collective-outcome:1.0`` with the additive
        ``decision_mode`` carriage. Optional-null fields are OMITTED rather
        than emitted as explicit nulls (the frozen WS-3 walk treats an
        explicit null as ``binding.reference.unresolved_path``). Non-DECIDED
        outcomes omit ``decision.value`` entirely — never a fabricated
        decision value and never a fabricated selected member. The CCE and
        Equal-Voice evaluations remain independently addressable at
        ``evaluations.cce`` and ``evaluations.equal_voice``.
        """
        mode = str(cce_result["mode"])
        decided = decision_status == "DECIDED"
        cce_evidence = cce_result.get("cce_evidence") or {}
        outcome: dict[str, Any] = {
            "schema_version": WS6D_COLLECTIVE_OUTCOME_SCHEMA_VERSION,
            "execution_status": "completed",
            "decision_mode": mode,
            "decision_status": decision_status,
            "decision": {"reached": decided, "value_present": decided},
            "resolution": {
                "strategy": str(cce_result["ranking_policy"]),
                "attempted": bool(cce_evidence.get("evaluated", False)),
                "result": (
                    "decided"
                    if decided
                    else "vetoed"
                    if decision_status == "VETOED"
                    else "ceiling_exceeded"
                    if decision_status == "CEILING_EXCEEDED"
                    else "escalated"
                    if decision_status == "ESCALATED"
                    else "authority_unavailable"
                    if decision_status == "AUTHORITY_UNAVAILABLE"
                    else "unresolved"
                ),
            },
            "evaluations": {
                "cce": dict(cce_evidence) if cce_evidence else {"evaluated": False},
            },
        }
        if mode == "both":
            ev_status = str(cce_result.get("equal_voice_decision_status") or "")
            equal_voice_summary: dict[str, Any] = {
                "evaluated": True,
                "procedure": str(cce_result.get("equal_voice_procedure") or ""),
                "result": (
                    "decided"
                    if ev_status == "DECIDED"
                    else "vetoed"
                    if ev_status == "VETOED"
                    else "unresolved"
                ),
                "decision_status": ev_status,
            }
            if cce_result.get("equal_voice_reason_code") is not None:
                equal_voice_summary["reason_code"] = str(
                    cce_result["equal_voice_reason_code"]
                )
            outcome["evaluations"]["equal_voice"] = equal_voice_summary
        else:
            outcome["evaluations"]["equal_voice"] = {"evaluated": False}
        if "eligible_member_count" in cce_evidence:
            outcome["eligible_member_count"] = int(
                cce_evidence["eligible_member_count"]
            )
        if "candidate_count" in cce_evidence:
            outcome["candidate_count"] = int(cce_evidence["candidate_count"])
        if decided:
            outcome["decision"]["value"] = cce_result["selected_value"]
            outcome["decision"]["value_type"] = str(
                cce_result["selected_value_type"]
            )
            if cce_result.get("selected_member_id") is not None:
                outcome["selected_member_id"] = str(
                    cce_result["selected_member_id"]
                )
            if cce_result.get("selected_output_index") is not None:
                outcome["selected_output_index"] = int(
                    cce_result["selected_output_index"]
                )
        model_conflict = cce_result.get("model_conflict")
        if model_conflict is not None:
            outcome["model_conflict"] = dict(model_conflict)
        if reason_code is not None:
            outcome["reason"] = {"code": str(reason_code)}
        outcome["journal_reference"] = {
            "execution_id": trace_id,
            "stage_id": stage_id,
            "decision_mode": mode,
        }
        # WS6-D D5: additive deliberation/adjudication carriage on the
        # deliberating pathways only — never present on the accepted D4b
        # outcomes (byte-identical compatibility).
        if deliberation is not None:
            outcome["deliberation"] = dict(deliberation)
        if arbiter_adjudication is not None:
            outcome["arbiter_adjudication"] = dict(arbiter_adjudication)
        return outcome

    def _execute_cluster_stage(
        self,
        context: PersonaRuntimeContext,
        plan: ExecutablePlan,
        state: RuntimeState,
        stage: ExecutableStage,
    ) -> StageResult:
        """WS6-A: dispatch a Chord-authored cluster stage through the canonical
        runtime (Option B — composition over existing parallel-persona
        execution).

        The cluster row carries its authored identity via the reserved
        ``__authored_cluster__`` carriage argument (attached at lowering);
        member persona rows dispatch through the SAME accepted WS5-A persona
        pathway via ``_parallel_persona_work`` (admission, provider
        resolution, provenance, materialisation reused unchanged), joined by
        the existing WS-4 ``ParallelCoordinator`` under the ``all`` strategy
        so every member executes and evidence stays complete.

        Arbitration is the accepted deterministic minimal ``first_non_empty``
        procedure over succeeded members in sorted participant-key order
        (semantic anchor: ``cluster_executor._arbitrate``). It is recorded
        honestly as deterministic arbitration — NOT consensus, voting,
        evidence synthesis or blocking veto (O-R10; pause #5 remains
        binding; the consensus engine stays unwired).

        Cluster ceilings are evaluated BEFORE member fan-out (A-G08).

        WS6-B (collective-result enrichment, additive only): the accepted
        WS6-A result keys and their meanings are preserved verbatim; the
        envelope additionally carries the selected member's typed structured
        value, non-selected member attribution, honest dissent-absence
        evidence (never fabricated) and the R-28 fail-closed multiplicity
        classification. Arbitration remains ``first_non_empty`` over the
        raw member ``output`` truthiness — the enrichment never alters the
        selection input or semantics (B-CS02).
        """
        # First-use import: see the module-head note — same initialisation
        # cycle avoidance as the WS5-A carriage key. WS6-C M3 (D-3/D-4): the
        # alias and logical member-ID carriage keys join the same boundary.
        from chord.ir.effective_builder import (
            AUTHORED_CLUSTER_ARGUMENT_KEY,
            AUTHORED_PERSONA_ALIAS_CARRIAGE_KEY,
            AUTHORED_PERSONA_ARGUMENT_KEY,
            AUTHORED_PERSONA_MEMBER_ID_CARRIAGE_KEY,
        )

        config = stage.config if isinstance(stage.config, Mapping) else {}
        invocations = config.get("invocations") or []
        cluster_rows: list[Mapping[str, Any]] = []
        persona_rows: list[Mapping[str, Any]] = []
        unexecuted_kinds: list[str] = []
        for invocation in invocations:
            if not isinstance(invocation, Mapping):
                unexecuted_kinds.append("unstructured")
                continue
            kind = str(invocation.get("kind") or "")
            if kind == "cluster":
                cluster_rows.append(invocation)
            elif kind == "persona":
                persona_rows.append(invocation)
            else:
                # EBC-1A posture: rows whose kind the cluster dispatcher does
                # not execute declare behaviour that would be silently
                # discarded; loud refusal before any dispatch.
                unexecuted_kinds.append(kind or "untyped")
        if unexecuted_kinds:
            return StageResult(
                status="error",
                errors=[
                    canonical_error(
                        code="runtime.stage.invocations_unexecuted",
                        message=(
                            f"Cluster stage {stage.stage_id!r} declares "
                            f"{len(unexecuted_kinds)} non-cluster/persona "
                            f"invocation(s) of kind(s) "
                            f"{sorted(set(unexecuted_kinds))} that the runtime "
                            "does not execute; authored execution semantics "
                            "are not silently discarded"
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
        if len(cluster_rows) != 1:
            return StageResult(
                status="error",
                errors=[
                    canonical_error(
                        code="runtime.stage.authored_cluster_invocation_ambiguous",
                        message=(
                            f"Cluster stage {stage.stage_id!r} must declare "
                            f"exactly one cluster invocation; found "
                            f"{len(cluster_rows)}"
                        ),
                        origin="stage_executor",
                        metadata={
                            "stage_id": stage.stage_id,
                            "cluster_row_count": len(cluster_rows),
                        },
                    )
                ],
            )
        if not persona_rows:
            return StageResult(
                status="error",
                errors=[
                    canonical_error(
                        code="runtime.stage.authored_cluster_membership_missing",
                        message=(
                            f"Cluster stage {stage.stage_id!r} declares no "
                            "persona member invocations; an authored cluster "
                            "must execute at least one declared persona member"
                        ),
                        origin="stage_executor",
                        metadata={"stage_id": stage.stage_id},
                    )
                ],
            )

        cluster_row = cluster_rows[0]
        cluster_arguments = dict(cluster_row.get("arguments") or {})
        carriage = cluster_arguments.pop(AUTHORED_CLUSTER_ARGUMENT_KEY, None)
        if carriage is None:
            return StageResult(
                status="error",
                errors=[
                    canonical_error(
                        code="runtime.stage.authored_cluster_missing",
                        message=(
                            f"Cluster stage {stage.stage_id!r} carries no "
                            f"authored cluster carriage argument "
                            f"({AUTHORED_CLUSTER_ARGUMENT_KEY!r}); "
                            "authored identity is not silently replaced by a "
                            "synthetic default cluster"
                        ),
                        origin="stage_executor",
                        metadata={
                            "stage_id": stage.stage_id,
                            "carriage_key": AUTHORED_CLUSTER_ARGUMENT_KEY,
                        },
                    )
                ],
            )
        carriage_type = type(carriage).__name__ if carriage is not None else "None"
        if not isinstance(carriage, Mapping):
            carriage = None
        cluster_name = str(carriage.get("name") or "") if carriage else ""
        cluster_version = str(carriage.get("version") or "") if carriage else ""
        if not cluster_name or not cluster_version:
            return StageResult(
                status="error",
                errors=[
                    canonical_error(
                        code="runtime.stage.authored_cluster_invalid",
                        message=(
                            f"Cluster stage {stage.stage_id!r} carries an "
                            "authored cluster carriage argument without "
                            "non-empty string name and version"
                        ),
                        origin="stage_executor",
                        metadata={
                            "stage_id": stage.stage_id,
                            "carriage_key": AUTHORED_CLUSTER_ARGUMENT_KEY,
                            "carriage_type": carriage_type,
                        },
                    )
                ],
            )

        # WS6-A carriage fidelity: the lowering carriage carries the authored
        # cluster cognition/config maps. Present-but-non-mapping entries are
        # an internal carriage inconsistency and fail loudly (P2 analogue).
        carriage_cognition = carriage.get("cognition")
        carriage_config = carriage.get("config")
        if (carriage_cognition is not None and not isinstance(carriage_cognition, Mapping)) or (
            carriage_config is not None and not isinstance(carriage_config, Mapping)
        ):
            return StageResult(
                status="error",
                errors=[
                    canonical_error(
                        code="runtime.stage.authored_cluster_carriage_invalid",
                        message=(
                            f"Cluster stage {stage.stage_id!r} carries an "
                            "authored cluster carriage argument whose "
                            "cognition/config entries are not mappings"
                        ),
                        origin="stage_executor",
                        metadata={
                            "stage_id": stage.stage_id,
                            "carriage_key": AUTHORED_CLUSTER_ARGUMENT_KEY,
                            "cognition_type": type(carriage_cognition).__name__,
                            "config_type": type(carriage_config).__name__,
                        },
                    )
                ],
            )

        # WS6-A ceiling gate: cluster fan-out, spawned-cluster and
        # spawned-persona ceilings are enforced BEFORE any member dispatch
        # (A-G08 / commission §8). Any diagnostic fails the stage closed.
        ceiling_errors = self._ws6a_evaluate_cluster_ceilings(
            len(persona_rows), stage.stage_id
        )
        if ceiling_errors is not None:
            return StageResult(status="error", errors=ceiling_errors)

        # WS6-C M6 governed collective agreement (commission §3.3; M5
        # disposition §5): the authored agreement configuration is validated
        # BEFORE any member dispatch (fail-closed, mirroring the ceiling-gate
        # posture). Absent or empty authored agreement leaves the WS6-A/B
        # ``first_non_empty`` default byte-identical; an explicit
        # ``first_non_empty`` with auxiliaries, an unsupported procedure or an
        # invalid auxiliary shape fails the stage closed here.
        agreement_source = self._ws6c_authored_agreement_source(
            carriage_config, stage.stage_id
        )
        if isinstance(agreement_source, StageResult):
            return agreement_source
        authored_agreement = self._ws6c_validate_authored_agreement(
            agreement_source,
            stage.stage_id,
        )
        if isinstance(authored_agreement, StageResult):
            return authored_agreement

        # WS6-D D1 (commission §5.1; D0 D14 approval record Determination
        # #1): authored institutional-identity validation. The
        # collective-decision source is located and validated BEFORE any
        # member dispatch (fail-closed, mirroring the ceiling and agreement
        # gates). Alias-count computation is performed only when a
        # collective-decision source exists — the legacy WS6-C pathway
        # computes nothing and remains byte-identical.
        # WS6-D D4a (Instrument 1 §7; Instrument 2 §2): the ``equal_voice``
        # mode is ACTIVATED — the validated contract falls through to the
        # collective-decision dispatch AFTER member execution
        # (``ws6d_active_decision``); ``cce_only``/``both`` remain gated by
        # the interim ``collective_decision_not_active`` fail-closed gate
        # (zero dispatches); D4b replaces that gate with three-mode dispatch.
        # Authoring BOTH the WS6-C agreement and the WS6-D
        # collective_decision is decision-authority ambiguity and fails
        # closed (no double evaluation, no journal identity conflict).
        ws6d_source = self._ws6d_collective_decision_source(
            carriage_config, stage.stage_id
        )
        if isinstance(ws6d_source, StageResult):
            return ws6d_source
        ws6d_active_decision: dict[str, Any] | None = None
        # D4a: row-index → declared member reference (authored alias else
        # persona reference) for the weighted-agreement evaluator's weight
        # resolution; declared-reference coverage is validator-guaranteed.
        ws6d_member_reference_by_index: dict[int, str] = {}
        if ws6d_source is not None:
            ws6d_alias_counts: dict[str, int] = {}
            # D4a: the weighted-agreement validator resolves weights against
            # the DECLARED member-reference population — authored alias when
            # the row carries one, else the persona reference. Counts cover
            # every row; alias_counts semantics above are unchanged.
            ws6d_member_reference_counts: dict[str, int] = {}
            for row_index, row in enumerate(persona_rows):
                row_target = str(row.get("target") or "")
                row_arguments = row.get("arguments")
                row_carriage = (
                    row_arguments.get(AUTHORED_PERSONA_ARGUMENT_KEY)
                    if isinstance(row_arguments, Mapping)
                    else None
                )
                row_alias = (
                    row_carriage.get(AUTHORED_PERSONA_ALIAS_CARRIAGE_KEY)
                    if isinstance(row_carriage, Mapping)
                    else None
                )
                if isinstance(row_alias, str) and row_alias:
                    ws6d_alias_counts[row_alias] = (
                        ws6d_alias_counts.get(row_alias, 0) + 1
                    )
                member_reference = (
                    row_alias
                    if isinstance(row_alias, str) and row_alias
                    else row_target
                )
                ws6d_member_reference_counts[member_reference] = (
                    ws6d_member_reference_counts.get(member_reference, 0) + 1
                )
                ws6d_member_reference_by_index[row_index] = member_reference
            ws6d_contract = self._ws6d_validate_collective_decision(
                ws6d_source,
                stage.stage_id,
                ws6d_alias_counts,
                member_reference_counts=ws6d_member_reference_counts,
            )
            if isinstance(ws6d_contract, StageResult):
                return ws6d_contract
            if ws6d_contract is not None:
                # WS6-D D4b: the D1-era interim activation gate is RETIRED
                # (D4b disposition §5D) — equal_voice activated at D4a,
                # cce_only and both at D4b. A validated contract activates
                # unconditionally; mode-specific behavioural conformance is
                # enforced at dispatch below.
                ws6d_active_decision = ws6d_contract
        if authored_agreement is not None and ws6d_active_decision is not None:
            return self._ws6d_collective_decision_error(
                stage.stage_id,
                "runtime.stage.collective_decision_invalid",
                "decision authority is ambiguous: both the WS6-C agreement "
                "and the WS6-D collective_decision are authored; author "
                "exactly one decision authority",
            )

        # WS6-B R-28 fail-closed multiplicity gate (commission §7.2): the
        # accepted materialisation pathway produces ONE JSON document per
        # member invocation, so an authored persona declaring an unsupported
        # output multiplicity would otherwise be silently treated as a
        # successful single-output materialisation. Members whose authored
        # carriage declares ``io_schema.outputs.multiplicity`` other than
        # absent or "single" fail the stage loudly BEFORE any member dispatch
        # (no synthetic output population). Rows without an authored carriage
        # are not classified here — they fail loudly at member dispatch
        # (``runtime.stage.authored_persona_missing``). Authored
        # WS6-C M4 (R-28 Option R, M3 disposition §5): the former pre-dispatch
        # rejection of authored multiple-output declarations is replaced by
        # cardinality-validated admission. Multiple-output members are now
        # materialised through the runtime-local document-set contract in
        # ``_ws5a_materialise_multiple_documents``; malformed multiplicity
        # declarations fail loud at per-member plan preparation
        # (``_ws5a_prepare_io_schema``) before any execution side effect.
        # Single-output members retain the accepted byte-identical pathway.

        # Member fan-out reuses the accepted WS5-B parallel-persona machinery
        # unchanged: deadline resolution, forked per-participant state, the
        # ``persona:<target>#<index>`` participant-key convention and the
        # WS-4 coordinator join. Rows arrive in the canonical
        # (source_order, kind, target) sort, preserving authored member
        # order; the cluster row sorts first by kind and is excluded from
        # member indexing. Output keys collapse to the bare target when it
        # is unique across the member population.
        member_targets = [str(row.get("target") or "") for row in persona_rows]
        target_counts: dict[str, int] = {}
        for target in member_targets:
            target_counts[target] = target_counts.get(target, 0) + 1
        base_counter = int(state.tool_invocation_counter)
        deterministic = bool(config.get("deterministic"))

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

        # WS6-C M3 (D-3/D-4): aliased member rows are identified from their
        # authored carriage BEFORE fan-out, in authored member order. Alias
        # information never alters dispatch, arbitration input or the
        # accepted unaliased key rule; it only seeds the additive
        # alias-keyed view built below. Malformed alias carriage fails
        # loudly at member dispatch (``runtime.stage.authored_member_alias_invalid``)
        # — the row is never silently reclassified as unaliased here.
        alias_info: dict[str, dict[str, Any]] = {}
        # WS6-D D4a: authored logical-member-id attribution for every member
        # row that carries member-ID carriage — captured BEFORE the
        # alias-validity filter so selected-identity attribution does not
        # depend on aliasing. Evidence attribution only: no second resolver,
        # no re-keying of the accepted logical member identity and no
        # canonical-name fallback.
        member_id_by_output_key: dict[str, str] = {}
        for index, row in enumerate(persona_rows):
            target = str(row.get("target") or "")
            output_key = target if target_counts[target] == 1 else f"{target}#{index}"
            row_arguments = row.get("arguments")
            row_carriage = (
                row_arguments.get(AUTHORED_PERSONA_ARGUMENT_KEY)
                if isinstance(row_arguments, Mapping)
                else None
            )
            if not isinstance(row_carriage, Mapping):
                continue
            row_alias = row_carriage.get(AUTHORED_PERSONA_ALIAS_CARRIAGE_KEY)
            row_member_id = row_carriage.get(AUTHORED_PERSONA_MEMBER_ID_CARRIAGE_KEY)
            if isinstance(row_member_id, str) and row_member_id:
                member_id_by_output_key[output_key] = row_member_id
            if not isinstance(row_alias, str) or not row_alias:
                continue
            alias_info[output_key] = {
                "authored_alias": row_alias,
                "member_id": (
                    row_member_id
                    if isinstance(row_member_id, str) and row_member_id
                    else None
                ),
                "participant_key": f"persona:{target}#{index}",
                "canonical_persona": {
                    "name": str(row_carriage.get("name") or ""),
                    "version": str(row_carriage.get("version") or ""),
                },
            }

        # WS6-D D5 (plan §4/§5): bounded multi-round deliberation wrap.
        # The deliberation contract is None for ``fail_explicit`` and
        # every non-WS6-D pathway, so those stages route through exactly
        # one loop pass and their accepted behaviour is preserved
        # byte-identically (round 0: round_base_counter == base_counter).
        ws6d_deliberation = self._ws6d_deliberation_contract(
            ws6d_active_decision
        )
        ws6d_deliberation_evidence: dict[str, Any] | None = None
        ws6d_arbiter_adjudication_evidence: dict[str, Any] | None = None
        ws6d_round_decision_mode: str | None = None
        ws6d_round_index = 0
        while True:
            round_base_counter = (
                base_counter + ws6d_round_index * len(persona_rows)
            )
            participants: list[Participant] = []
            pid_by_participant_key: dict[str, str] = {}
            for index, row in enumerate(persona_rows):
                target = str(row.get("target") or "")
                output_key = target if target_counts[target] == 1 else f"{target}#{index}"
                # Per-participant state isolation (D2 §6 precedent): each member
                # works on a forked RuntimeState; counter allocation happens on
                # the dispatching thread; pool threads mutate only their fork.
                fork = RuntimeState(
                    current_stage_id=stage.stage_id,
                    logical_time=state.logical_time,
                    stage_counter=state.stage_counter,
                    tool_invocation_counter=round_base_counter + index,
                    recursion_depth=state.recursion_depth,
                    accumulated_outputs=dict(state.accumulated_outputs),
                    memory_deltas={key: list(value) for key, value in state.memory_deltas.items()},
                    # WS6-D D5 (R-D5-10): the journal invocation seed is
                    # round-shifted so every round's accepted-output record
                    # carries a distinct invocation_index. Round 0 keeps the
                    # accepted legacy seed (index + 1) byte-identically; a
                    # round-1 re-dispatch writes a new record instead of
                    # colliding with (or silently collapsing onto) the
                    # round-0 identity tuple.
                    stage_locals={
                        "__tool_call_count__": index
                        + 1
                        + ws6d_round_index * len(persona_rows),
                    },
                )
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

            # Members fork at the parent's logical time (block-stage precedent).
            base_logical_time = int(state.logical_time)
            try:
                result = ParallelCoordinator().join(
                    participants,
                    strategy="all",
                    quorum_n=None,
                    required_set=frozenset(),
                    timeout_mode=timeout_mode,
                    scope_deadline_s=scope_deadline_s,
                    participant_deadline_s=participant_deadline_s,
                    deterministic=deterministic,
                )
            except StrategyError as exc:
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
            # Counter analogue of the block stage (which adds its tool-row
            # count): the cluster's executable population is its persona member
            # rows, so the stage counter advances by the member count.
            state.tool_invocation_counter = round_base_counter + len(persona_rows)

            # Evidence completeness (block-stage precedent): member trace events
            # are merged for every member that produced an outcome — including
            # refused/failed members and post-join drained stragglers — so
            # governance refusals remain attributable in the stage event stream.
            evidence_keys = [record.key for record in result.records if record.outcome is not None]
            merged_events, next_logical_time = merge_participant_events(
                result.records,
                base_logical_time=base_logical_time + 1,
                aggregated_keys=evidence_keys,
            )
            state.logical_time = next_logical_time - 1

            # WS-3-B precedent: record the member population for the ``joins.``
            # root through the existing recording boundary, so downstream stages
            # can consume member results through the accepted generic binding
            # contract without a new cluster-specific namespace.
            self._ws3b_record_join_results(
                context,
                state,
                stage=stage,
                result=result,
                pid_by_participant_key=pid_by_participant_key,
            )
            state.stage_locals[WS4_JOIN_EVIDENCE_KEY] = dict(result.join_evidence)

            # Member evidence: every member stays attributable (A-G10/A-G14).
            # Succeeded members carry their canonical outputs payload; failed and
            # refused members carry status and error evidence and can never enter
            # the arbitration population.
            members: dict[str, Any] = {}
            member_statuses: dict[str, str] = {}
            succeeded: list[tuple[str, str, Mapping[str, Any]]] = []
            for record in result.records:
                output_key = pid_by_participant_key.get(record.key)
                if output_key is None:
                    continue
                member_statuses[output_key] = str(record.status)
                entry: dict[str, Any] = {"participant_key": record.key, "status": str(record.status)}
                outcome = record.outcome
                if outcome is not None:
                    payload = outcome.outputs.get(output_key)
                    if isinstance(payload, Mapping):
                        entry["outputs"] = canonical_payload(dict(payload))
                    if outcome.errors:
                        entry["errors"] = [dict(error) for error in outcome.errors]
                    if record.status == "succeeded" and isinstance(payload, Mapping):
                        succeeded.append((record.key, output_key, payload))
                members[output_key] = entry

            # WS6-C M3 alias-keyed view (D-3/D-4/D-7): aliased members publish an
            # additive alias-keyed entry over the SAME accepted members mapping.
            # Unaliased member keys and entry shapes stay byte-identical; no
            # canonical-name fallback occurs; collisions fail closed (D-N-A4).
            members_identity: list[dict[str, Any]] = []
            if alias_info:
                # Phase 1 — fail closed BEFORE any insertion: an alias colliding
                # with a canonical member reference key (or another alias) would
                # create an ambiguous WS-3 member reference.
                claimed_aliases: set[str] = set()
                for _output_key, _info in alias_info.items():
                    _alias = str(_info["authored_alias"])
                    if _alias in members or _alias in claimed_aliases:
                        return StageResult(
                            status="error",
                            errors=[
                                canonical_error(
                                    code="runtime.stage.member_alias_key_collision",
                                    message=(
                                        f"Cluster stage {stage.stage_id!r} member "
                                        f"alias {_alias!r} collides with an "
                                        "existing member reference key; ambiguous "
                                        "member references are never silently "
                                        "shadowed"
                                    ),
                                    origin="stage_executor",
                                    metadata={
                                        "stage_id": stage.stage_id,
                                        "alias": _alias,
                                        "output_key": _output_key,
                                    },
                                )
                            ],
                            events=merged_events,
                        )
                    claimed_aliases.add(_alias)
                # Phase 2 — annotate base entries and insert alias-keyed views.
                # Alias-view docs are materialised output documents carrying
                # ``output_identity`` (M2 disposition §2 mandatory demo:
                # ``…members.<alias>.outputs.<index>.<field>``); failed and
                # refused aliased members publish an empty output sequence and
                # never fabricate documents.
                for _output_key, _info in alias_info.items():
                    _alias = str(_info["authored_alias"])
                    _member_id = _info["member_id"]
                    members_identity.append(
                        {
                            "output_key": _output_key,
                            "authored_alias": _alias,
                            "member_id": _member_id,
                            "canonical_persona": dict(_info["canonical_persona"]),
                        }
                    )
                    _base_entry = members.get(_output_key)
                    _payload = (
                        _base_entry.get("outputs")
                        if isinstance(_base_entry, Mapping)
                        else None
                    )
                    _structured = (
                        _payload.get("structured")
                        if isinstance(_payload, Mapping)
                        else None
                    )
                    _structured = _structured if isinstance(_structured, Mapping) else None
                    if _structured is not None and "content" in _structured:
                        _content = _structured.get("content")
                    else:
                        _content = _payload.get("output") if isinstance(_payload, Mapping) else None
                    if (
                        member_statuses.get(_output_key) == "succeeded"
                        and isinstance(_payload, Mapping)
                    ):
                        if isinstance(_base_entry, dict):
                            _base_entry["authored_alias"] = _alias
                            _base_entry["identity_origin"] = "authored_alias"
                            if _member_id is not None:
                                _base_entry["member_id"] = _member_id
                                _base_entry["output_identity"] = {
                                    "member_id": _member_id,
                                    "output_index": 0,
                                }
                                # WS6-C M4 (R-28): multiple-output members expose
                                # their materialised document count additively on
                                # the base entry; the primary document remains
                                # output index 0.
                                if isinstance(_content, list):
                                    _base_entry["output_count"] = len(_content)
                    _docs: list[dict[str, Any]] = []
                    if (
                        member_statuses.get(_output_key) == "succeeded"
                        and isinstance(_payload, Mapping)
                    ):
                        if isinstance(_content, list):
                            # WS6-C M4 (R-28): one alias-view document per
                            # materialised output, preserving the deterministic
                            # zero-based document order established at
                            # materialisation; each document carries its own
                            # ``output_identity``.
                            for _index, _element in enumerate(_content):
                                if isinstance(_element, Mapping):
                                    if "output_identity" in _element:
                                        return StageResult(
                                            status="error",
                                            errors=[
                                                canonical_error(
                                                    code="runtime.stage.member_alias_output_identity_collision",
                                                    message=(
                                                        f"Cluster stage {stage.stage_id!r} "
                                                        f"member {_alias!r} produced a "
                                                        "structured document whose own "
                                                        "content declares 'output_identity'; "
                                                        "the reserved output-identity key is "
                                                        "never overwritten"
                                                    ),
                                                    origin="stage_executor",
                                                    metadata={
                                                        "stage_id": stage.stage_id,
                                                        "alias": _alias,
                                                        "output_key": _output_key,
                                                        "output_index": _index,
                                                    },
                                                )
                                            ],
                                            events=merged_events,
                                        )
                                    _doc: dict[str, Any] = dict(_element)
                                else:
                                    _doc = {"output": _element}
                                if _member_id is not None:
                                    _doc["output_identity"] = {
                                        "member_id": _member_id,
                                        "output_index": _index,
                                    }
                                _docs.append(_doc)
                        elif isinstance(_content, Mapping):
                            if "output_identity" in _content:
                                return StageResult(
                                    status="error",
                                    errors=[
                                        canonical_error(
                                            code="runtime.stage.member_alias_output_identity_collision",
                                            message=(
                                                f"Cluster stage {stage.stage_id!r} "
                                                f"member {_alias!r} produced a "
                                                "structured document whose own "
                                                "content declares 'output_identity'; "
                                                "the reserved output-identity key is "
                                                "never overwritten"
                                            ),
                                            origin="stage_executor",
                                            metadata={
                                                "stage_id": stage.stage_id,
                                                "alias": _alias,
                                                "output_key": _output_key,
                                            },
                                        )
                                    ],
                                    events=merged_events,
                                )
                            _doc: dict[str, Any] = dict(_content)
                            if _member_id is not None:
                                _doc["output_identity"] = {
                                    "member_id": _member_id,
                                    "output_index": 0,
                                }
                            _docs.append(_doc)
                        else:
                            _doc = {"output": _content}
                            if _member_id is not None:
                                _doc["output_identity"] = {
                                    "member_id": _member_id,
                                    "output_index": 0,
                                }
                            _docs.append(_doc)
                    _view_entry: dict[str, Any] = {
                        "participant_key": _info["participant_key"],
                        "status": str(member_statuses.get(_output_key, "")),
                        "authored_alias": _alias,
                        "identity_origin": "authored_alias",
                        "canonical_persona": dict(_info["canonical_persona"]),
                        "outputs": _docs,
                    }
                    if _member_id is not None:
                        _view_entry["member_id"] = _member_id
                    members[_alias] = _view_entry

            # Accepted deterministic minimal arbitration: first_non_empty over
            # succeeded members in sorted participant-key order (semantic anchor
            # cluster_executor._arbitrate). Never consensus/voting/synthesis/veto.
            arbitration: dict[str, Any] = {
                "strategy": "first_non_empty",
                "classification": "deterministic_minimal_arbitration",
                "members_considered": sorted(key for key, _, _ in succeeded),
                "failed_members": sorted(
                    key for key, status in member_statuses.items() if status == "failed"
                ),
                "refused_members": sorted(
                    key for key, status in member_statuses.items() if status == "refused"
                ),
                "selected_participant": None,
                "selected_output_key": None,
            }
            provenance: dict[str, Any] = {
                "cluster": {"name": cluster_name, "version": cluster_version},
                "source": "authored_chord_cluster",
                "arbitration": dict(arbitration),
                "member_statuses": dict(member_statuses),
            }
            # WS6-C M3 (D-3/D-4): ordered aliased-member identity attribution in
            # authored member order — present on the arbitration-empty path too,
            # so refused/failed aliased members stay attributable in provenance.
            if members_identity:
                provenance["members_identity"] = members_identity
            # WS6-D D4a: institutional-identity carriage on the activated
            # collective-decision path — additive provenance so the validated
            # appointment metadata remains attributable on the activation path
            # (the D1 interim-gate error metadata was the D1-era carrier). No
            # second resolver; the legacy WS6-C pathway never gains the key.
            if ws6d_active_decision is not None:
                provenance["collective_decision"] = {
                    "mode": ws6d_active_decision["mode"],
                    "chairman": ws6d_active_decision["chairman"],
                    "conflict_resolution": dict(
                        ws6d_active_decision["conflict_resolution"]
                    ),
                }

            # WS6-C M6: provenance is constructed BEFORE selection so the
            # agreement-not-reached fail-closed path can attach the agreement
            # evidence before its early return.
            agreement_evidence: dict[str, Any] | None = None
            selected: tuple[str, str, Mapping[str, Any]] | None = None
            # WS6-D D4b: CCE-integrated decision carriage. Populated only on the
            # cce_only/both dispatch path below; the legacy WS6-C pathway and the
            # D4a equal_voice pathway never touch these bindings (byte-identical
            # compatibility).
            ws6d_cce_result: dict[str, Any] | None = None
            ws6d_cce_binding_active: bool = False
            ws6d_cce_selected_value: Any = None
            ws6d_cce_selected_value_type: str = "null"
            if (
                ws6d_active_decision is not None
                and str(ws6d_active_decision["mode"]) in ("cce_only", "both")
            ):
                # WS6-D D4b dispatch (commission §3.1/§3.3): CCE ranking is
                # delegated to the UNCHANGED consensus engine through the bounded
                # adapter. Ranking evidence never silently confers decision
                # authority — the DECIDED outcome requires an authorised ranking
                # policy, an unambiguous top group and a present typed decision
                # projection. Both-mode evaluates Equal-Voice independently inside
                # the evaluator and never lets one evaluation silently override
                # the other (MODEL_CONFLICT on disagreement). A non-DECIDED
                # outcome is a VALID non-converged result, never a stage failure.
                cce_dispatch = self._ws6d_evaluate_cce_mode(
                    ws6d_contract=ws6d_active_decision,
                    succeeded=succeeded,
                    alias_info=alias_info,
                    member_id_by_output_key=member_id_by_output_key,
                    member_reference_by_index=ws6d_member_reference_by_index,
                    context=context,
                    stage_id=stage.stage_id,
                )
                if cce_dispatch.get("stage_error") is not None:
                    return StageResult(
                        status="error",
                        errors=[cce_dispatch["stage_error"]],
                        events=merged_events,
                    )
                ws6d_cce_result = cce_dispatch
                arbitration["strategy"] = str(cce_dispatch["strategy"])
                arbitration["classification"] = (
                    "cce_integration_ranking_to_typed_decision"
                )
                arbitration["cce"] = dict(cce_dispatch["cce_summary"])
                if cce_dispatch["mode"] == "both":
                    agreement_evidence = cce_dispatch.get("equal_voice_evidence")
                    arbitration["agreement"] = agreement_evidence
                ws6d_round_decision_mode = str(cce_dispatch["mode"])
                ws6d_decision_status = str(cce_dispatch["decision_status"])
                if ws6d_decision_status != "DECIDED":
                    # Valid non-convergence (D0; commission §9): NO_AGREEMENT,
                    # DEADLOCK, VETOED and MODEL_CONFLICT are recorded collective
                    # outcomes, not runtime failures. No selection is fabricated
                    # and no output/selected keys are published. WS6-D D5 (plan
                    # §4): the deliberation step determines continuation,
                    # terminal publication or appointed-arbiter adjudication.
                    ws6d_deliberation_step = self._ws6d_deliberation_step(
                        contract=ws6d_active_decision,
                        deliberation=ws6d_deliberation,
                        round_index=ws6d_round_index,
                        decision_mode=str(cce_dispatch["mode"]),
                        decision_status=ws6d_decision_status,
                        reason_code=cce_dispatch["reason_code"],
                        member_statuses=member_statuses,
                        succeeded=succeeded,
                        alias_info=alias_info,
                        member_id_by_output_key=member_id_by_output_key,
                    )
                    if ws6d_deliberation_step["action"] == "continue":
                        ws6d_round_index += 1
                        continue
                    ws6d_deliberation_evidence = ws6d_deliberation_step[
                        "deliberation"
                    ]
                    ws6d_arbiter_adjudication_evidence = ws6d_deliberation_step.get(
                        "arbiter_adjudication"
                    )
                    if ws6d_deliberation_step["action"] == "decided":
                        # WS6-D D5 (plan §7): the appointed arbiter resolved an
                        # authorised conflict class into a typed decision. The
                        # dispatch record is completed with the adjudicated
                        # value so the accepted bottom publication path builds
                        # the DECIDED outcome unchanged — ranking evidence never
                        # silently conferred the decision; the recorded
                        # adjudication did.
                        cce_dispatch.update(
                            {
                                "decision_status": "DECIDED",
                                "reason_code": None,
                                "selected": ws6d_deliberation_step["selected"],
                                "selected_value": ws6d_deliberation_step[
                                    "selected_value"
                                ],
                                "selected_value_type": ws6d_deliberation_step[
                                    "selected_value_type"
                                ],
                                "selected_output_index": ws6d_deliberation_step[
                                    "selected_output_index"
                                ],
                                "selected_member_id": ws6d_deliberation_step[
                                    "selected_member_id"
                                ],
                            }
                        )
                        ws6d_decision_status = "DECIDED"
                    else:
                        # Terminal publication (ceiling exhaustion, escalation,
                        # unavailable/invalid arbiter, bounded-not-authorised
                        # class, or the legacy fail_explicit path): the
                        # unresolved outcome stands with its deliberation
                        # evidence attached.
                        ws6d_decision_status = str(ws6d_deliberation_step["status"])
                        cce_dispatch["reason_code"] = ws6d_deliberation_step["reason"]
                        if ws6d_arbiter_adjudication_evidence is not None:
                            cce_dispatch["arbiter_adjudication"] = (
                                ws6d_arbiter_adjudication_evidence
                            )
                    if ws6d_decision_status != "DECIDED":
                        # Valid non-convergence publication: the recorded
                        # outcome is a completed collective execution result,
                        # never a runtime failure and never a fabricated
                        # decision.
                        collective_outcome = self._ws6d_collective_outcome_cce(
                            decision_status=ws6d_decision_status,
                            reason_code=cce_dispatch["reason_code"],
                            cce_result=cce_dispatch,
                            trace_id=context.trace_id,
                            stage_id=stage.stage_id,
                            deliberation=ws6d_deliberation_evidence,
                            arbiter_adjudication=ws6d_arbiter_adjudication_evidence,
                        )
                        dissent_evidence = self._ws6b_build_dissent_evidence(
                            agreement_evidence, member_statuses, []
                        )
                        multiplicity_evidence = self._ws6b_multiplicity_evidence(
                            members, alias_info
                        )
                        provenance["status"] = "collective_decision_not_converged"
                        provenance["collective_outcome"] = collective_outcome
                        if agreement_evidence is not None:
                            provenance["agreement"] = agreement_evidence
                        provenance["arbitration"] = dict(arbitration)
                        provenance["multiplicity"] = multiplicity_evidence[
                            "classification"
                        ]
                        if ws6d_deliberation_evidence is not None:
                            provenance["deliberation"] = ws6d_deliberation_evidence
                        state.stage_locals[WS6A_CLUSTER_PROVENANCE_KEY] = provenance
                        self._emr_journal_collective_outcome(
                            context=context,
                            stage=stage,
                            decision_mode=str(cce_dispatch["mode"]),
                            outcome=collective_outcome,
                            round_provenance=self._ws6d_deliberation_round_provenance(
                                self._ws6d_collective_round_provenance(cce_dispatch),
                                ws6d_deliberation,
                            ),
                            provenance=provenance,
                            stage_events=merged_events,
                        )
                        ws6d_nonconverged_outputs: dict[str, Any] = {
                            "cluster": {
                                "name": cluster_name,
                                "version": cluster_version,
                            },
                            "members": members,
                            "arbitration": dict(arbitration),
                            "dissent": dissent_evidence,
                            "multiplicity": multiplicity_evidence,
                            "collective_outcome": collective_outcome,
                        }
                        if agreement_evidence is not None:
                            ws6d_nonconverged_outputs["agreement"] = agreement_evidence
                        return StageResult(
                            status="success",
                            outputs=ws6d_nonconverged_outputs,
                            events=merged_events,
                        )
                    # Arbiter-adjudicated DECIDED falls through to the accepted
                    # selected-binding path below.
                selected = cce_dispatch["selected"]
                ws6d_cce_binding_active = True
                ws6d_cce_selected_value = cce_dispatch["selected_value"]
                ws6d_cce_selected_value_type = str(cce_dispatch["selected_value_type"])
            elif ws6d_active_decision is not None:
                # WS6-D D4a dispatch (Instrument 2 §5/§7): the activated
                # equal_voice collective decision evaluates AFTER member
                # execution through the SAME runtime-local deterministic
                # agreement machinery — weighted_majority through the dedicated
                # D4a evaluator, unweighted Equal-Voice procedures through the
                # UNCHANGED WS6-C evaluator with a D0 decision-status
                # projection. A non-DECIDED outcome is a VALID non-converged
                # result (success + collective_outcome), never a stage failure
                # and never a fabricated selection.
                ws6d_authored_decision = ws6d_active_decision["equal_voice"]
                ws6d_round_decision_mode = "equal_voice"
                ws6d_procedure = str(ws6d_authored_decision["procedure"])
                if ws6d_procedure == "weighted_majority":
                    agreement_result = self._ws6d_evaluate_weighted_agreement(
                        ws6d_authored_decision,
                        succeeded,
                        ws6d_member_reference_by_index,
                    )
                else:
                    agreement_result = self._ws6c_evaluate_agreement(
                        ws6d_authored_decision, succeeded
                    )
                    agreement_result.update(
                        self._ws6d_unweighted_decision_status(
                            agreement_result["evidence"]
                        )
                    )
                ws6d_agreement_evidence: Mapping[str, Any] = agreement_result["evidence"]
                agreement_evidence = agreement_result["evidence"]
                arbitration["strategy"] = ws6d_procedure
                arbitration["classification"] = "runtime_local_deterministic_agreement"
                arbitration["agreement"] = agreement_evidence
                ws6d_decision_status = str(agreement_result["decision_status"])
                if ws6d_decision_status != "DECIDED":
                    # Valid non-convergence (Instrument 2 §7): NO_AGREEMENT,
                    # DEADLOCK and VETOED are recorded outcomes, not runtime
                    # failures. No selection is fabricated, no output/selected
                    # keys are published, the resolution stays unattempted and
                    # no collective-result journal record is written (M6
                    # precedent for non-convergence). WS6-D D5 (plan §4): the
                    # deliberation step determines continuation, terminal
                    # publication or appointed-arbiter adjudication.
                    ws6d_deliberation_step = self._ws6d_deliberation_step(
                        contract=ws6d_active_decision,
                        deliberation=ws6d_deliberation,
                        round_index=ws6d_round_index,
                        decision_mode="equal_voice",
                        decision_status=ws6d_decision_status,
                        reason_code=agreement_result["reason_code"],
                        member_statuses=member_statuses,
                        succeeded=succeeded,
                        alias_info=alias_info,
                        member_id_by_output_key=member_id_by_output_key,
                    )
                    if ws6d_deliberation_step["action"] == "continue":
                        ws6d_round_index += 1
                        continue
                    ws6d_deliberation_evidence = ws6d_deliberation_step[
                        "deliberation"
                    ]
                    ws6d_arbiter_adjudication_evidence = ws6d_deliberation_step.get(
                        "arbiter_adjudication"
                    )
                    if ws6d_deliberation_step["action"] == "decided":
                        # WS6-D D5 (plan §7): the appointed arbiter resolved an
                        # authorised conflict class into a typed decision. The
                        # agreement result is completed with the adjudicated
                        # value IN PLACE — the evidence dict is mutated (never
                        # rebound) so the accepted bottom publication path, the
                        # WS-3 agreement carriage and the collective-outcome
                        # builder all carry the adjudicated value.
                        agreement_result["decision_status"] = "DECIDED"
                        agreement_result["reason_code"] = None
                        agreement_result["selected"] = ws6d_deliberation_step[
                            "selected"
                        ]
                        ws6d_agreement_evidence["agreed_value"] = (
                            ws6d_deliberation_step["selected_value"]
                        )
                        ws6d_agreement_evidence["agreed_value_type"] = (
                            ws6d_deliberation_step["selected_value_type"]
                        )
                        ws6d_decision_status = "DECIDED"
                    else:
                        # Terminal publication (ceiling exhaustion, escalation,
                        # unavailable/invalid arbiter, bounded-not-authorised
                        # class, or the legacy fail_explicit path): the
                        # unresolved outcome stands with its deliberation
                        # evidence attached.
                        ws6d_decision_status = str(ws6d_deliberation_step["status"])
                        agreement_result["reason_code"] = ws6d_deliberation_step[
                            "reason"
                        ]
                    if ws6d_decision_status != "DECIDED":
                        collective_outcome = self._ws6d_collective_outcome(
                            decision_status=ws6d_decision_status,
                            reason_code=agreement_result["reason_code"],
                            evidence=ws6d_agreement_evidence,
                            procedure=ws6d_procedure,
                            trace_id=context.trace_id,
                            stage_id=stage.stage_id,
                            selected_output_key=None,
                            selected_payload=None,
                            member_id_by_output_key=member_id_by_output_key,
                            deliberation=ws6d_deliberation_evidence,
                            arbiter_adjudication=ws6d_arbiter_adjudication_evidence,
                        )
                        dissent_evidence = self._ws6b_build_dissent_evidence(
                            agreement_evidence, member_statuses, []
                        )
                        multiplicity_evidence = self._ws6b_multiplicity_evidence(
                            members, alias_info
                        )
                        provenance["status"] = "collective_decision_not_converged"
                        provenance["collective_outcome"] = collective_outcome
                        provenance["agreement"] = agreement_evidence
                        provenance["arbitration"] = dict(arbitration)
                        provenance["multiplicity"] = multiplicity_evidence[
                            "classification"
                        ]
                        if ws6d_deliberation_evidence is not None:
                            provenance["deliberation"] = ws6d_deliberation_evidence
                        state.stage_locals[WS6A_CLUSTER_PROVENANCE_KEY] = provenance
                        # WS6-D D4b: valid non-convergence is now journalled as a
                        # typed collective-outcome record (additive identity
                        # ``(execution_id, stage_id, decision_mode)``; commission §9
                        # journalled-evidence requirement supersedes the D4a
                        # no-record precedent for non-convergence).
                        self._emr_journal_collective_outcome(
                            context=context,
                            stage=stage,
                            decision_mode="equal_voice",
                            outcome=collective_outcome,
                            round_provenance=self._ws6d_deliberation_round_provenance(
                                {
                                    "decision_mode": "equal_voice",
                                    "evaluations": {
                                        "cce": {"evaluated": False},
                                        "equal_voice": {"evaluated": True},
                                    },
                                },
                                ws6d_deliberation,
                            ),
                            provenance=provenance,
                            stage_events=merged_events,
                        )
                        return StageResult(
                            status="success",
                            outputs={
                                "cluster": {
                                    "name": cluster_name,
                                    "version": cluster_version,
                                },
                                "members": members,
                                "arbitration": dict(arbitration),
                                "dissent": dissent_evidence,
                                "multiplicity": multiplicity_evidence,
                                "agreement": agreement_evidence,
                                "collective_outcome": collective_outcome,
                            },
                            events=merged_events,
                        )
                    # Arbiter-adjudicated DECIDED falls through to the accepted
                    # selected-binding path below.
                selected = agreement_result["selected"]
            elif (
                authored_agreement is not None
                and authored_agreement["procedure"] != "first_non_empty"
            ):
                # Runtime-local deterministic agreement (O-R10 activation act,
                # commission §3.3): the authored procedure is resolved explicitly
                # and evaluated over validated structured member contributions.
                # The journal (called later with this arbitration dict) records
                # the ACTUAL procedure — a reached agreement is never journalled
                # as a first_non_empty decision (M5 disposition §6).
                agreement_result = self._ws6c_evaluate_agreement(
                    authored_agreement, succeeded
                )
                agreement_evidence = agreement_result["evidence"]
                arbitration["strategy"] = authored_agreement["procedure"]
                arbitration["classification"] = "runtime_local_deterministic_agreement"
                arbitration["agreement"] = agreement_evidence
                if not agreement_result["reached"]:
                    provenance["arbitration"] = dict(arbitration)
                    provenance["status"] = "agreement_not_reached"
                    provenance["agreement"] = agreement_evidence
                    state.stage_locals[WS6A_CLUSTER_PROVENANCE_KEY] = provenance
                    error = canonical_error(
                        code="runtime.stage.agreement_not_reached",
                        message=(
                            f"Cluster stage {stage.stage_id!r} did not reach "
                            f"{authored_agreement['procedure']} agreement over "
                            f"decision field {authored_agreement['decision_field']!r}"
                        ),
                        origin="stage_executor",
                        metadata={
                            "stage_id": stage.stage_id,
                            "procedure": authored_agreement["procedure"],
                            "decision_field": authored_agreement["decision_field"],
                            "agreement": agreement_evidence,
                            "member_statuses": dict(member_statuses),
                        },
                    )
                    return StageResult(
                        status="error", errors=[error], events=merged_events
                    )
                selected = agreement_result["selected"]
            else:
                # Accepted deterministic minimal arbitration: first_non_empty over
                # succeeded members in sorted participant-key order (semantic
                # anchor cluster_executor._arbitrate). Never
                # consensus/voting/synthesis/veto.
                for participant_key, output_key, payload in sorted(
                    succeeded, key=lambda item: item[0]
                ):
                    output_value = payload.get("output")
                    if output_value:
                        selected = (participant_key, output_key, payload)
                        break
            if ws6d_deliberation is not None:
                # WS6-D D5 (plan §5, DS-11/DS-15): the deciding round of a
                # plain (non-arbiter) decision is attributable too — its
                # round record is appended here, mirroring the step helper's
                # record shape (chairman convening evidence included; round 0
                # and authority-less chairmen convene nothing). The
                # arbiter-adjudicated path already carries its own round
                # record and evidence snapshot and is never rebuilt.
                if (
                    ws6d_deliberation_evidence is None
                    and ws6d_round_decision_mode is not None
                ):
                    ws6d_chairman_alias = ws6d_active_decision.get("chairman")
                    ws6d_chairman_authority = set(
                        ws6d_active_decision.get("chairman_authority") or ()
                    )
                    ws6d_deliberation["rounds"].append(
                        {
                            "round_index": ws6d_round_index,
                            "decision_mode": ws6d_round_decision_mode,
                            "decision_status": "DECIDED",
                            "reason_code": None,
                            "member_statuses": dict(member_statuses),
                            "eligible_member_count": len(
                                {str(item[0]) for item in succeeded}
                            ),
                            "convened_by": (
                                ws6d_chairman_alias
                                if ws6d_round_index > 0
                                and isinstance(ws6d_chairman_alias, str)
                                and ws6d_chairman_alias
                                and "manage_rounds" in ws6d_chairman_authority
                                else None
                            ),
                            "termination": "decided",
                        }
                    )
                ws6d_deliberation["rounds_executed"] = ws6d_round_index + 1
                ws6d_deliberation["final_round_index"] = ws6d_round_index
                # An arbiter-adjudicated decision keeps its recorded
                # termination; the plain decided path finalises here.
                if "termination" not in ws6d_deliberation:
                    ws6d_deliberation["termination"] = "decided"
            break
        # WS6-D D5: the plain-decided path finalised the carrier in the
        # loop finale; snapshot its evidence for the bottom publication.
        # An arbiter-adjudicated decision already carries the step's
        # evidence and is never rebuilt (immutable round records).
        if ws6d_deliberation is not None and ws6d_deliberation_evidence is None:
            ws6d_deliberation_evidence = self._ws6d_deliberation_evidence(
                ws6d_deliberation
            )
        if selected is None:
            # No succeeded member produced a non-empty output: arbitration is
            # empty and the stage fails loudly (never silently succeeds with
            # an empty selected value). Member failure/refusal evidence
            # remains attributable in provenance and stage outputs.
            provenance["status"] = "arbitration_empty"
            state.stage_locals[WS6A_CLUSTER_PROVENANCE_KEY] = provenance
            error = canonical_error(
                code="runtime.stage.cluster_arbitration_empty",
                message=(
                    f"Cluster stage {stage.stage_id!r} produced no non-empty "
                    "member output for first_non_empty arbitration; "
                    f"{len(succeeded)} member(s) succeeded, "
                    f"{len(arbitration['failed_members'])} failed, "
                    f"{len(arbitration['refused_members'])} refused"
                ),
                origin="stage_executor",
                metadata={
                    "stage_id": stage.stage_id,
                    "cluster": f"{cluster_name}@{cluster_version}",
                    "member_statuses": dict(member_statuses),
                },
            )
            return StageResult(status="error", errors=[error], events=merged_events)

        selected_participant, selected_output_key, selected_payload = selected
        selected_identity_payload = selected_payload.get("persona")
        if isinstance(selected_identity_payload, Mapping):
            selected_persona = {
                "name": str(selected_identity_payload.get("name") or ""),
                "version": str(selected_identity_payload.get("version") or ""),
            }
        else:
            # The member's own outputs carry its authored persona identity
            # (from the WS5-A carriage); absence is an internal inconsistency
            # and fails loudly rather than substituting the output key.
            provenance["status"] = "selected_member_identity_missing"
            state.stage_locals[WS6A_CLUSTER_PROVENANCE_KEY] = provenance
            error = canonical_error(
                code="runtime.stage.cluster_selected_member_identity_missing",
                message=(
                    f"Cluster stage {stage.stage_id!r} selected member "
                    f"{selected_participant!r} whose outputs carry no "
                    "authored persona identity"
                ),
                origin="stage_executor",
                metadata={
                    "stage_id": stage.stage_id,
                    "selected_participant": selected_participant,
                },
            )
            return StageResult(status="error", errors=[error], events=merged_events)

        arbitration["selected_participant"] = selected_participant
        arbitration["selected_output_key"] = selected_output_key

        # WS6-B typed selected-value preservation (commission §5.2): the
        # selected member's CIET-validated structured value is preserved with
        # its authored type when structured materialisation produced one; the
        # raw provider string remains the stage ``output`` presentation AND
        # the arbitration selection input (B-CS02 — first_non_empty semantics
        # unchanged). Typed null is a valid value, so presence is tested by
        # key, not truthiness. Boolean is classified before integer (bool is
        # an int subclass).
        selected_structured = selected_payload.get("structured")
        selected_structured = (
            selected_structured if isinstance(selected_structured, Mapping) else None
        )
        if ws6d_cce_binding_active:
            # WS6-D D4b: CCE-integrated binding — the typed projected decision
            # value is authoritative (commission §8); the selected document is
            # never re-extracted into the binding value. Both-mode compatible
            # agreements bind the EV agreed value through the same carriage.
            selected_value = ws6d_cce_selected_value
            selected_value_type = ws6d_cce_selected_value_type
            selected_typed = True
        elif selected_structured is not None and "content" in selected_structured:
            selected_value = selected_structured.get("content")
            selected_typed = True
        else:
            selected_value = selected_payload.get("output")
            selected_typed = False
        if selected_value is None:
            selected_value_type = "null"
        elif isinstance(selected_value, bool):
            selected_value_type = "boolean"
        elif isinstance(selected_value, int):
            selected_value_type = "integer"
        elif isinstance(selected_value, float):
            selected_value_type = "number"
        elif isinstance(selected_value, str):
            selected_value_type = "string"
        elif isinstance(selected_value, Mapping):
            selected_value_type = "object"
        elif isinstance(selected_value, list):
            selected_value_type = "array"
        else:
            selected_value_type = type(selected_value).__name__
        non_selected_keys = sorted(
            output_key
            for participant_key, output_key, _ in succeeded
            if (participant_key, output_key) != (selected_participant, selected_output_key)
        )

        # WS6-B honest dissent record (commission §6.2): extracted to the
        # shared helper (``_ws6b_build_dissent_evidence``) byte-identically
        # so the WS6-D D4a non-convergence path publishes the same evidence
        # shape. Dissent is never fabricated and never inferred (B-CS04).
        dissent_evidence = self._ws6b_build_dissent_evidence(
            agreement_evidence, member_statuses, non_selected_keys
        )

        # WS6-B R-28 classification (commission §7.2; WS6-C M4 Option R):
        # extracted to the shared helper (``_ws6b_multiplicity_evidence``)
        # byte-identically so the WS6-D D4a non-convergence path publishes
        # the same evidence shape.
        multiplicity_evidence = self._ws6b_multiplicity_evidence(members, alias_info)

        provenance["status"] = "executed"
        provenance["arbitration"] = dict(arbitration)
        provenance["selected_persona"] = dict(selected_persona)
        # WS6-D D5: additive deliberation carriage on the decided path
        # (the final round's recorded deliberation evidence). Never
        # present on the accepted legacy pathways (byte-identical).
        if ws6d_deliberation_evidence is not None:
            provenance["deliberation"] = ws6d_deliberation_evidence
        provenance["multiplicity"] = multiplicity_evidence["classification"]
        state.stage_locals[WS6A_CLUSTER_PROVENANCE_KEY] = provenance

        # WS6-C M5 collective-result journalling (M4 disposition §5.C): the
        # accepted collective decision is journalled with member identities,
        # per-document accepted-output references (digests match the
        # per-member records written at the persona write points during
        # member dispatch), governance eligibility evidence and collective
        # provenance. Journal conflicts propagate to ``execute``'s except
        # boundary — the mandated fail-explicit contract.
        self._emr_journal_collective_result(
            context=context,
            stage=stage,
            arbitration=dict(arbitration),
            selected_participant=selected_participant,
            selected_output_key=selected_output_key,
            selected_persona=dict(selected_persona),
            selected_value=selected_value,
            selected_value_type=selected_value_type,
            selected_typed=selected_typed,
            succeeded=succeeded,
            member_statuses=dict(member_statuses),
            alias_info=alias_info,
            dissent_evidence=dissent_evidence,
            non_selected_keys=non_selected_keys,
            multiplicity_evidence=dict(multiplicity_evidence),
            cluster_name=cluster_name,
            cluster_version=cluster_version,
        )

        outputs = {
            "output": selected_payload.get("output"),
            "selected_persona": dict(selected_persona),
            "cluster": {"name": cluster_name, "version": cluster_version},
            "members": members,
            "arbitration": dict(arbitration),
            "selected": {
                "participant_key": selected_participant,
                "output_key": selected_output_key,
                "persona": dict(selected_persona),
                "value": selected_value,
                "value_type": selected_value_type,
                "typed": selected_typed,
                "non_selected": non_selected_keys,
            },
            "dissent": dissent_evidence,
            "multiplicity": multiplicity_evidence,
        }
        # WS6-C M6: additive agreement evidence — only present on the
        # authored-agreement path; the first_non_empty default never gains
        # the key (byte-identical compatibility). The agreed value remains
        # addressable through the existing WS-3 walk, e.g.
        # ``${stages.<stage>.agreement.agreed_value}``.
        if agreement_evidence is not None:
            outputs["agreement"] = agreement_evidence
        # WS6-D D0: on the activated WS6-D decision path the reached
        # collective outcome is published additively as a stage output (the
        # legacy WS6-C pathway never gains the key — byte-identical
        # compatibility). The collective-result journal record above
        # already carries the correct decision-procedure identity.
        if (
            ws6d_active_decision is not None
            and agreement_evidence is not None
            and not ws6d_cce_binding_active
        ):
            # D4a equal_voice pathway: byte-identical outcome publication and
            # collective-result journalling.
            outputs["collective_outcome"] = self._ws6d_collective_outcome(
                decision_status="DECIDED",
                reason_code=None,
                evidence=agreement_evidence,
                procedure=str(ws6d_active_decision["equal_voice"]["procedure"]),
                trace_id=context.trace_id,
                stage_id=stage.stage_id,
                selected_output_key=selected_output_key,
                selected_payload=selected_payload,
                member_id_by_output_key=member_id_by_output_key,
                deliberation=ws6d_deliberation_evidence,
                arbiter_adjudication=ws6d_arbiter_adjudication_evidence,
            )
            # WS6-D D4b: the reached equal_voice outcome is ALSO journalled as
            # a typed collective-outcome record (additive identity
            # ``(execution_id, stage_id, decision_mode)``). The accepted
            # collective-result record above is preserved unchanged.
            self._emr_journal_collective_outcome(
                context=context,
                stage=stage,
                decision_mode="equal_voice",
                outcome=outputs["collective_outcome"],
                round_provenance=self._ws6d_deliberation_round_provenance(
                    {
                        "decision_mode": "equal_voice",
                        "evaluations": {
                            "cce": {"evaluated": False},
                            "equal_voice": {"evaluated": True},
                        },
                    },
                    ws6d_deliberation,
                ),
                provenance=provenance,
                stage_events=merged_events,
            )
        elif ws6d_active_decision is not None:
            # WS6-D D4b: cce_only/both DECIDED publication — the outcome is
            # built once from the recorded CCE/Equal-Voice evaluation
            # evidence and journalled under the actual authored decision mode.
            outputs["collective_outcome"] = self._ws6d_collective_outcome_cce(
                decision_status="DECIDED",
                reason_code=None,
                cce_result=ws6d_cce_result,
                trace_id=context.trace_id,
                stage_id=stage.stage_id,
                deliberation=ws6d_deliberation_evidence,
                arbiter_adjudication=ws6d_arbiter_adjudication_evidence,
            )
            self._emr_journal_collective_outcome(
                context=context,
                stage=stage,
                decision_mode=str(ws6d_cce_result["mode"]),
                outcome=outputs["collective_outcome"],
                round_provenance=self._ws6d_deliberation_round_provenance(
                    self._ws6d_collective_round_provenance(ws6d_cce_result),
                    ws6d_deliberation,
                ),
                provenance=provenance,
                stage_events=merged_events,
            )
        return StageResult(status="success", outputs=outputs, events=merged_events)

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
                    # WS-7 W7-M3 evidence-only: a composite stage with
                    # propagate_errors=False classifies the propagated sub-stage
                    # error as handled; the same policy/critical refusal rule
                    # as the tool-stage and error-stage gates applies. No
                    # behaviour change.
                    if errors:
                        composite_error = dict(errors[-1])
                        composite_code = str(composite_error.get("code") or "").strip()
                        composite_severity = str(
                            composite_error.get("severity") or "error"
                        ).strip()
                        composite_metadata = (
                            dict(composite_error.get("metadata"))
                            if isinstance(composite_error.get("metadata"), Mapping)
                            else {}
                        )
                        composite_subsystem = (
                            str(composite_metadata.get("ws7_origin_subsystem") or "").strip()
                            or "stage"
                        )
                        composite_causal = str(
                            composite_metadata.get("ws7_causal_reference") or ""
                        ).strip() or (
                            f"error-origin:{composite_subsystem}:"
                            f"{composite_code or 'unknown'}:{sub_stage_id}"
                        )
                        composite_refused = composite_code.startswith("runtime.policy.") or (
                            composite_severity == "critical"
                        )
                        self._ws7_record_error_termination(
                            context,
                            stage_id=stage.stage_id,
                            invocation_index=0,
                            event_kind="error_classified",
                            canonical_error_code=composite_code or "runtime.stage.unexpected_exception",
                            severity=composite_severity,
                            origin_subsystem=composite_subsystem,
                            origin_execution_scope="stage",
                            causal_chain_reference=composite_causal,
                            original_error_code=(
                                str(composite_metadata.get("ws7_original_code") or "").strip()
                                or None
                            ),
                            original_code_absent_reason=(
                                None
                                if str(composite_metadata.get("ws7_original_code") or "").strip()
                                else "no_original_code_available"
                            ),
                            handling_disposition="refused" if composite_refused else "handled",
                            governance_disposition=(
                                "refused" if composite_refused else "admitted"
                            ),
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
        if strategy not in ("terminate", "fallback"):
            # WS-LE LE-M4 (commission DARK10/EH11, addendum §4/§12): the
            # runtime recovery_strategy vocabulary is closed — "terminate"
            # and "fallback" only. Any other value fails closed here rather
            # than silently behaving as a handled error: no implicit
            # restart, recovery or snapshot machinery exists (Pause #12),
            # and an unknown strategy must never become handler-eligible.
            # No error_classified record is written — this is a stage
            # configuration failure, not a disposition of the incoming
            # error, so fabricating an error-termination classification
            # would fabricate evidence.
            unsupported_strategy = canonical_error(
                code="runtime.stage.recovery_strategy_unsupported",
                message=(
                    f"ErrorStage recovery_strategy '{strategy}' is not "
                    "supported; the accepted vocabulary is terminate/fallback"
                ),
                origin="stage_executor",
                metadata={"stage_id": stage.stage_id, "recovery_strategy": strategy},
            )
            return StageResult(
                status="error",
                outputs=outputs,
                errors=[unsupported_strategy],
                events=[*binding_events],
            )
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
        elif (
            strategy == "terminate"
            and "recovery_strategy" not in config
            and isinstance(state.stage_locals.get(LEXICAL_BINDINGS_KEY), dict)
            and state.stage_locals.get(LEXICAL_BINDINGS_KEY)
        ):
            # WS-LE LE-M4 (Model A', commission §14/§16, addendum §4): authored
            # error-stage fallback-from-bindings. A Chord-authored error stage
            # carries no recovery_strategy/fallback_output_bindings vocabulary
            # (no authored syntax exists); the pre-dispatch binding evaluator
            # has already resolved the stage's authored ``let`` declarations
            # into the immutable lexical channel. When such bindings are
            # present and no explicit strategy was authored, the resolved
            # channel becomes the fallback outputs so the handler can either
            # continue through its authored transitions (handled-and-continued)
            # or terminate gracefully (handled-and-terminated). With no authored
            # bindings the existing default terminate strategy applies unchanged
            # (graceful failed-but-complete). No second error executor, no
            # recovery machinery, no evidence fabrication: the returned
            # StageResult status stays "handled_error" either way.
            authored_channel = state.stage_locals[LEXICAL_BINDINGS_KEY]
            outputs["fallback"] = {
                str(name): entry.get("value") if isinstance(entry, Mapping) else entry
                for name, entry in sorted(authored_channel.items(), key=lambda item: str(item[0]))
            }
        elif strategy == "terminate":
            state.terminated = True

        governance_error = bool(str(incoming_error.get("code", "")).startswith("runtime.policy.")) or incoming_error.get("severity") == "critical"
        events: list[RuntimeTraceEvent] = []
        # WS-7 W7-M3 evidence-only: both the handled and the governance-refused
        # classification outcomes are attributed as ``error_classified``
        # records. A refused classification records handling_disposition
        # ``refused`` (a governance refusal can never become handler-eligible
        # through evidence conversion, commission §4/§11); the handled outcome
        # records ``handled``. No behaviour change — the returned StageResult
        # values and the gate condition are byte-identical.
        classified_code = str(incoming_error.get("code") or "").strip()
        classified_severity = str(incoming_error.get("severity") or "error").strip()
        classified_metadata = (
            dict(incoming_error.get("metadata"))
            if isinstance(incoming_error.get("metadata"), Mapping)
            else {}
        )
        classified_subsystem = (
            str(classified_metadata.get("ws7_origin_subsystem") or "").strip() or "stage"
        )
        classified_causal = str(classified_metadata.get("ws7_causal_reference") or "").strip() or (
            f"error-origin:{classified_subsystem}:"
            f"{classified_code or 'unknown'}:{stage.stage_id}"
        )
        classified_original = str(classified_metadata.get("ws7_original_code") or "").strip()
        self._ws7_record_error_termination(
            context,
            stage_id=stage.stage_id,
            invocation_index=0,
            event_kind="error_classified",
            canonical_error_code=classified_code or "runtime.stage.missing_error_context",
            severity=classified_severity,
            origin_subsystem=classified_subsystem,
            origin_execution_scope="stage",
            causal_chain_reference=classified_causal,
            original_error_code=classified_original or None,
            original_code_absent_reason=(
                None if classified_original else "no_original_code_available"
            ),
            handling_disposition="refused" if governance_error else "handled",
            governance_disposition="refused" if governance_error else "admitted",
        )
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

    def _evaluate_stage_bindings(
        self,
        *,
        context: PersonaRuntimeContext,
        state: RuntimeState,
        stage: ExecutableStage,
        events: list[RuntimeTraceEvent],
    ) -> tuple[CanonicalError | None, LexicalScope]:
        """Evaluate authored ``let`` binding declarations (D2-L3, IMP-04).

        Runs before the guarded stage body on every execution attempt so a
        typed binding failure returns its own machine-readable canonical
        error rather than collapsing into
        ``runtime.stage.unexpected_exception``. Declarations evaluate in
        source order into a fresh immutable :class:`LexicalScope`; the
        accepted channel is stored under the reserved
        ``__lexical_bindings__`` stage-locals key for same-stage reference
        operands and the D2-L4 conditional contract.

        D2-L4 (COMMISSION-02 §9): the stage scope is returned even when the
        stage declares no bindings, because conditional conditions and
        branch bodies evaluate against that scope (F-C03..F-C06 resolve
        ``${decision.reached}`` in stages that author no ``let``).

        WS-LE LE-M2: ``define`` declarations (``kind == "define"``) evaluate
        through the SAME accepted typed evaluator (single evaluator, no
        second evaluator) but publish into the execution-scoped immutable
        namespace under :data:`DEFINITIONS_PUBLICATIONS_KEY` instead of the
        stage lexical scope. Publication ordering per commission §5:
        evaluate → validate → publish → journal → expose. ``let`` carriage
        is byte-identical to the D2-L3 contract.
        """
        config = stage.config if isinstance(stage.config, Mapping) else {}
        stage_id = stage.stage_id
        scope = LexicalScope(scope_id=f"{stage_id}:stage", scope_kind="stage")
        declarations = config.get("binding_decls")
        if not declarations:
            return None, scope
        lexical_channel: dict[str, Any] = {}
        resolve_reference = self._resolve_binding_reference_operand(
            context=context, state=state, stage_id=stage_id, events=events
        )
        for source_order, declaration in enumerate(declarations):
            name = ""
            kind = "let"
            if isinstance(declaration, Mapping):
                name = str(declaration.get("name") or "")
                raw_kind = declaration.get("kind")
                if raw_kind is not None:
                    kind = str(raw_kind)
            try:
                if kind == "define":
                    # WS-LE LE-M2: define evaluates its value operand through
                    # the accepted evaluator directly (no lexical bind — the
                    # publication namespace, not the stage scope, is the
                    # consumption surface). Unknown kinds are rejected at IR
                    # construction (chord/ir/builder.py); a stray unknown kind
                    # reaching here fails closed as a let-shape violation.
                    if not isinstance(declaration, Mapping):
                        raise ExpressionEvaluationError(
                            code="binding.decl_shape",
                            message=(
                                f"binding declaration must be a dict, got "
                                f"{type(declaration).__name__}"
                            ),
                        )
                    value = evaluate_expression_operand(
                        declaration.get("value"),
                        scope=scope,
                        resolve_reference=resolve_reference,
                    )
                    self._validate_definition_publication(
                        context=context,
                        state=state,
                        stage=stage,
                        name=name,
                        source_order=source_order,
                    )
                else:
                    bound_name, value = evaluate_binding_declaration(
                        declaration, scope=scope, resolve_reference=resolve_reference
                    )
            except ExpressionEvaluationError as exc:
                error = canonical_error(
                    code=exc.code,
                    message=exc.message,
                    origin="stage_executor",
                    metadata={
                        "stage_id": stage_id,
                        "binding": name,
                        "source_order": source_order,
                        **exc.details,
                    },
                )
                self._emit_event(
                    state,
                    events,
                    event_kind="binding_refused",
                    source="stage_executor",
                    stage_id=stage_id,
                    metadata={
                        "binding": name,
                        "source_order": source_order,
                        "code": error["code"],
                    },
                )
                return error, scope
            typed_category = _type_category(value)
            if kind == "define":
                publication_error = self._commit_definition_publication(
                    context=context,
                    state=state,
                    stage=stage,
                    name=name,
                    source_order=source_order,
                    value=value,
                    typed_category=typed_category,
                    events=events,
                )
                if publication_error is not None:
                    return publication_error, scope
                continue
            lexical_channel[bound_name] = {
                "value": value,
                "type": typed_category,
                "source_order": source_order,
            }
            # Journalled binding evidence (L3-AC11): typed value, declared
            # order and provenance, replayable without provider rediscovery.
            self._emit_event(
                state,
                events,
                event_kind="binding_resolved",
                source="stage_executor",
                stage_id=stage_id,
                metadata={
                    "binding": bound_name,
                    "type": typed_category,
                    "source_order": source_order,
                    "value": value,
                    "provenance": "lexical_binding",
                },
            )
        state.stage_locals[LEXICAL_BINDINGS_KEY] = lexical_channel
        return None, scope

    def _validate_definition_publication(
        self,
        *,
        context: PersonaRuntimeContext,
        state: RuntimeState,
        stage: ExecutableStage,
        name: str,
        source_order: int,
    ) -> None:
        """Validate one ``define`` publication before commit (WS-LE LE-M2).

        Commission §5 ordering: evaluate → validate → publish. Raises
        :class:`ExpressionEvaluationError` with the commissioned canonical
        codes so every refusal rides the shared ``binding_refused`` evidence
        path; nothing is published when validation fails.

        Checks, fail closed, in order:

        * non-empty publication name (``binding.name_empty``);
        * no publication inside a parallel-block stage — the parallel
          coordinator executes block invocations under real concurrency, so
          publication ordering would be nondeterministic; parallel
          conflicts fail closed with no last-write-wins winner selection
          (``definition.parallel_publication_rejected``, no locks, no
          implicit parallel publication);
        * reserved publication names — reserved runtime-key shape or the
          WS-3 binding-root vocabulary, including the ``definitions`` root
          itself (``definition.reserved_name_rejected``);
        * duplicate publication of an already-published execution-scoped
          name — single assignment, no overwrite, no last-write-wins
          (``definition.duplicate_publication``).
        """
        stage_id = stage.stage_id
        if not name:
            raise ExpressionEvaluationError(
                code="binding.name_empty",
                message="a define publication requires a non-empty name",
                details={"stage_id": stage_id, "source_order": source_order},
            )
        config = stage.config if isinstance(stage.config, Mapping) else {}
        parallel_invocations = config.get("parallel_invocations")
        if isinstance(parallel_invocations, (list, tuple)) and parallel_invocations:
            raise ExpressionEvaluationError(
                code="definition.parallel_publication_rejected",
                message=(
                    f"Stage {stage_id!r} is a parallel block stage; define "
                    f"publication {name!r} is rejected because parallel "
                    "publication ordering would be nondeterministic; parallel "
                    "publication conflicts fail closed (no last-write-wins)"
                ),
                details={
                    "stage_id": stage_id,
                    "publication": name,
                    "source_order": source_order,
                },
            )
        if _is_reserved_publication_name(name):
            raise ExpressionEvaluationError(
                code="definition.reserved_name_rejected",
                message=(
                    f"Publication name {name!r} is reserved (reserved runtime "
                    "key shape or WS-3 binding-root vocabulary); define "
                    "publications cannot shadow reserved namespaces"
                ),
                details={
                    "stage_id": stage_id,
                    "publication": name,
                    "source_order": source_order,
                },
            )
        publications = state.accumulated_outputs.get(DEFINITIONS_PUBLICATIONS_KEY)
        if isinstance(publications, Mapping) and name in publications:
            raise ExpressionEvaluationError(
                code="definition.duplicate_publication",
                message=(
                    f"Publication {name!r} already exists in this execution "
                    "(single assignment); duplicate publication fails closed "
                    "and never overwrites an accepted published value"
                ),
                details={
                    "stage_id": stage_id,
                    "publication": name,
                    "source_order": source_order,
                    "origin_stage_id": publications[name].get("stage_id"),
                },
            )

    def _commit_definition_publication(
        self,
        *,
        context: PersonaRuntimeContext,
        state: RuntimeState,
        stage: ExecutableStage,
        name: str,
        source_order: int,
        value: Any,
        typed_category: str,
        events: list[RuntimeTraceEvent],
    ) -> CanonicalError | None:
        """Commit one immutable execution-scoped publication (WS-LE LE-M2).

        Atomic at this boundary: the namespace entry is fully assembled
        before the single dict assignment, so a failed evaluation or
        validation never leaves a partially published value (commission §5).
        Evidence rides the existing accepted-output journal through the
        publication record contract (identity tuple
        ``(execution_id, stage_id, name, source_order)``, write-time digest
        verification) and the single additive ``definition_published`` trace
        event kind (documented additive schema change, commission §6). The
        published VALUE itself lives in the namespace; the journalled record
        carries digest + type only.
        """
        stage_id = stage.stage_id
        execution_id = str(getattr(context, "trace_id", "") or "")
        value_digest = canonical_digest(value)
        provenance_reference = f"stage:{stage_id}:define:{name}:{source_order}"
        publications = state.accumulated_outputs.get(DEFINITIONS_PUBLICATIONS_KEY)
        if publications is not None and not isinstance(publications, Mapping):
            return canonical_error(
                code="runtime.stage.unexpected_exception",
                message=(
                    "execution-scoped publication namespace state is invalid; "
                    "publication fails closed"
                ),
                origin="stage_executor",
                metadata={
                    "stage_id": stage_id,
                    "publication": name,
                    "source_order": source_order,
                },
            )
        if publications is None:
            publications = {}
            state.accumulated_outputs[DEFINITIONS_PUBLICATIONS_KEY] = publications
        publications[name] = {
            "value": value,
            "type": typed_category,
            "stage_id": stage_id,
            "source_order": source_order,
            "execution_id": execution_id,
            "provenance": provenance_reference,
            "digest": value_digest,
        }
        payload = publication_record(
            execution_id=execution_id,
            stage_id=stage_id,
            name=name,
            source_order=source_order,
            value_type=typed_category,
            value_digest=value_digest,
            provenance_reference=provenance_reference,
        )
        journal = journal_for_execution(execution_id, self)
        journal.record_publication(
            PublicationRecord(
                execution_id=execution_id,
                stage_id=stage_id,
                name=name,
                source_order=source_order,
                record_digest=output_digest(dict(payload)),
                payload=payload,
            )
        )
        self._emit_event(
            state,
            events,
            event_kind="definition_published",
            source="stage_executor",
            stage_id=stage_id,
            metadata={
                "publication": name,
                "type": typed_category,
                "source_order": source_order,
                "value_digest": value_digest,
                "provenance": provenance_reference,
            },
        )
        return None

    def _wsle_journal_iteration_record(
        self,
        *,
        context: PersonaRuntimeContext,
        state: RuntimeState,
        stage: ExecutableStage,
        invocation_index: int,
        tool_id: str,
        iteration_context: Mapping[str, Any] | None,
        tool_result: ToolInvocationResult | None,
        error: CanonicalError | None,
    ) -> None:
        """Journal one bounded-iteration invocation record (WS-LE LE-M3 §17).

        Rides the additive ``wsle-iteration:1.0`` record contract: identity
        tuple ``(execution_id, stage_id, construct, path, ordinal,
        invocation_index)``, write-time digest verification, loud conflict
        on divergence. Executes for BOTH the success path (disposition
        ``executed`` with result type + digest) and the failure path
        (``refused`` for policy-coded errors, ``failed`` otherwise, carrying
        the canonical error code). Direct rows and conditional-branch rows
        carry ``iteration_context = None`` and are skipped here — those
        invocations keep their existing accepted evidence carriage, so no
        historical record population changes.
        """
        if iteration_context is None:
            return
        execution_id = str(getattr(context, "trace_id", "") or "")
        stage_id = stage.stage_id
        construct = str(iteration_context.get("construct") or "")
        path = str(iteration_context.get("path") or "")
        ordinal = int(iteration_context.get("ordinal", 0))
        target_identity = str(iteration_context.get("target_identity") or "")
        if error is not None:
            error_code = str(error.get("code") or "")
            disposition = (
                "refused" if error_code.startswith("runtime.policy.") else "failed"
            )
            payload = iteration_record(
                execution_id=execution_id,
                stage_id=stage_id,
                construct=construct,
                path=path,
                ordinal=ordinal,
                invocation_index=invocation_index,
                tool_id=tool_id,
                target_identity=target_identity,
                disposition=disposition,
                error_code=error_code,
            )
        else:
            tool_payload = dict(tool_result.payload) if tool_result is not None else {}
            # Typed-result digest convention mirrors the sibling wsle
            # publication record (value_digest = canonical_digest): the
            # canonicaliser deep-converts frozen mappings, so frozen tool
            # payloads (payload-carriage MappingProxyType) digest safely.
            payload = iteration_record(
                execution_id=execution_id,
                stage_id=stage_id,
                construct=construct,
                path=path,
                ordinal=ordinal,
                invocation_index=invocation_index,
                tool_id=tool_id,
                target_identity=target_identity,
                disposition="executed",
                result_type=_type_category(tool_payload),
                result_digest=canonical_digest(tool_payload),
            )
        record = IterationRecord(
            execution_id=execution_id,
            stage_id=stage_id,
            construct=construct,
            path=path,
            ordinal=ordinal,
            invocation_index=invocation_index,
            record_digest=output_digest(dict(payload)),
            payload=payload,
        )
        journal = journal_for_execution(execution_id, self)
        journal.record_iteration(record)

    def _evaluate_stage_conditionals(
        self,
        *,
        context: PersonaRuntimeContext,
        state: RuntimeState,
        stage: ExecutableStage,
        stage_scope: LexicalScope,
        events: list[RuntimeTraceEvent],
    ) -> CanonicalError | None:
        """Evaluate stage conditionals and stage selected branch rows (D2-L4).

        Runs after :meth:`_evaluate_stage_bindings` and before any
        invocation row executes so that a typed condition failure stops the
        stage before either branch body runs (F-C27) and unselected
        branches are never walked (F-C23/F-C24). Selected branch
        invocations are carried as ``(target, arguments, provider_id)``
        tuples under the reserved ``__conditional_rows__`` stage-locals
        key, which :meth:`_execute_tool_stage` appends after the stage's
        direct rows (F-C32 sequential ordering).

        The staged rows list is ALWAYS written when ``if_statements``
        exists — including the empty-list case — so the carriage marker in
        :meth:`_execute_tool_stage` can distinguish "stage carries
        conditionals" from "stage has no conditional carriage" when
        deciding whether to synthesise fallback rows from ``tool_ids``.
        """
        config = stage.config if isinstance(stage.config, Mapping) else {}
        raw = config.get("if_statements")
        if raw is None:
            return None
        stage_id = stage.stage_id
        if not isinstance(raw, (list, tuple)):
            return canonical_error(
                code="runtime.stage.conditional_malformed",
                message="Stage conditionals must be a list of if statements",
                origin="stage_executor",
                metadata={"stage_id": stage_id},
            )
        resolve_reference = self._resolve_binding_reference_operand(
            context=context, state=state, stage_id=stage_id, events=events
        )
        rows: list[tuple[str, dict[str, Any], Any, dict[str, Any] | None]] = []
        for index, payload in enumerate(raw):
            error = self._walk_conditional_statement(
                payload,
                conditional_index=index,
                conditional_path=f"if[{index}]",
                scope=stage_scope,
                rows=rows,
                context=context,
                state=state,
                stage_id=stage_id,
                resolve_reference=resolve_reference,
                events=events,
            )
            if error is not None:
                return error
        state.stage_locals[CONDITIONAL_ROWS_KEY] = rows
        return None

    def _walk_conditional_statement(
        self,
        payload: Any,
        *,
        conditional_index: int,
        conditional_path: str,
        scope: LexicalScope,
        rows: list[tuple[str, dict[str, Any], Any, dict[str, Any] | None]],
        context: PersonaRuntimeContext,
        state: RuntimeState,
        stage_id: str,
        resolve_reference: Any,
        events: list[RuntimeTraceEvent],
    ) -> CanonicalError | None:
        """Walk one conditional statement, staging selected-branch rows.

        Evaluates the condition against ``scope`` through the frozen L3
        expression evaluator, enforces the Boolean-only admissibility rule
        (L4-AC06/L4-AC07: no implicit truthiness — integer, number, string
        and null conditions are typed errors, F-C11..F-C18), and walks ONLY
        the selected branch's statements in source order. ``binding_decl``
        statements bind into a fresh branch-local scope (L4-AC11);
        ``invocation`` statements with ``kind == "tool"`` append execution
        rows; non-tool invocation kinds are silently skipped here because
        the strict all-branch EBC-1A scan in
        :meth:`_scan_conditional_branch_invocation_kinds` fails loudly for
        every branch (selected or not) before any row executes — a single
        diagnostic vocabulary rather than a partial pre-pass.
        """
        if not isinstance(payload, Mapping) or payload.get("type") != "if_statement":
            return canonical_error(
                code="runtime.stage.conditional_malformed",
                message="Conditional payload must be an if statement",
                origin="stage_executor",
                metadata={
                    "stage_id": stage_id,
                    "conditional": conditional_index,
                    "conditional_path": conditional_path,
                    "payload_type": type(payload).__name__ if not isinstance(payload, Mapping) else str(payload.get("type") or "untyped"),
                },
            )
        condition = payload.get("condition")
        if condition is None:
            return canonical_error(
                code="runtime.stage.conditional_malformed",
                message="Conditional statement is missing a condition",
                origin="stage_executor",
                metadata={
                    "stage_id": stage_id,
                    "conditional": conditional_index,
                    "conditional_path": conditional_path,
                },
            )
        try:
            value = evaluate_expression_operand(
                condition, scope=scope, resolve_reference=resolve_reference
            )
        except ExpressionEvaluationError as exc:
            error = canonical_error(
                code=exc.code,
                message=exc.message,
                origin="stage_executor",
                metadata={
                    "stage_id": stage_id,
                    "conditional": conditional_index,
                    "conditional_path": conditional_path,
                    **exc.details,
                },
            )
            self._emit_event(
                state,
                events,
                event_kind="binding_refused",
                source="stage_executor",
                stage_id=stage_id,
                metadata={
                    "conditional": conditional_index,
                    "conditional_path": conditional_path,
                    "provenance": "conditional_condition",
                    "code": error["code"],
                },
            )
            return error
        if not isinstance(value, bool):
            error = canonical_error(
                code="expression.condition_not_boolean",
                message="Conditional condition must evaluate to a Boolean",
                origin="stage_executor",
                metadata={
                    "stage_id": stage_id,
                    "conditional": conditional_index,
                    "conditional_path": conditional_path,
                    "condition_type": _type_category(value),
                },
            )
            self._emit_event(
                state,
                events,
                event_kind="binding_refused",
                source="stage_executor",
                stage_id=stage_id,
                metadata={
                    "conditional": conditional_index,
                    "conditional_path": conditional_path,
                    "provenance": "conditional_condition",
                    "code": error["code"],
                    "condition_type": _type_category(value),
                },
            )
            return error
        self._emit_event(
            state,
            events,
            event_kind="binding_resolved",
            source="stage_executor",
            stage_id=stage_id,
            metadata={
                "conditional": conditional_index,
                "conditional_path": conditional_path,
                "type": "boolean",
                "value": value,
                "provenance": "conditional_condition",
            },
        )
        branch_path = f"{conditional_path}.then" if value else f"{conditional_path}.else"
        branch_statements = payload.get("then_branch") if value else payload.get("else_branch")
        if branch_statements is None:
            branch_statements = ()
        if not isinstance(branch_statements, (list, tuple)):
            return canonical_error(
                code="runtime.stage.conditional_malformed",
                message="Conditional branch must be a list of statements",
                origin="stage_executor",
                metadata={
                    "stage_id": stage_id,
                    "conditional": conditional_index,
                    "conditional_path": branch_path,
                },
            )
        branch_scope = scope.child(
            scope_id=f"{stage_id}:cond:{branch_path}", scope_kind="branch"
        )
        for branch_index, statement in enumerate(branch_statements):
            if not isinstance(statement, Mapping):
                return canonical_error(
                    code="runtime.stage.conditional_malformed",
                    message="Conditional branch statement must be structured",
                    origin="stage_executor",
                    metadata={
                        "stage_id": stage_id,
                        "conditional": conditional_index,
                        "conditional_path": branch_path,
                        "statement_type": type(statement).__name__,
                    },
                )
            stype = str(statement.get("type") or "")
            if stype == "binding_decl":
                name = str(statement.get("name") or "")
                try:
                    bound_name, value = evaluate_binding_declaration(
                        statement, scope=branch_scope, resolve_reference=resolve_reference
                    )
                except ExpressionEvaluationError as exc:
                    error = canonical_error(
                        code=exc.code,
                        message=exc.message,
                        origin="stage_executor",
                        metadata={
                            "stage_id": stage_id,
                            "binding": name,
                            "source_order": branch_index,
                            "conditional_path": branch_path,
                            **exc.details,
                        },
                    )
                    self._emit_event(
                        state,
                        events,
                        event_kind="binding_refused",
                        source="stage_executor",
                        stage_id=stage_id,
                        metadata={
                            "binding": name,
                            "source_order": branch_index,
                            "conditional_path": branch_path,
                            "provenance": "lexical_binding",
                            "code": error["code"],
                        },
                    )
                    return error
                typed_category = _type_category(value)
                self._emit_event(
                    state,
                    events,
                    event_kind="binding_resolved",
                    source="stage_executor",
                    stage_id=stage_id,
                    metadata={
                        "binding": bound_name,
                        "type": typed_category,
                        "source_order": branch_index,
                        "value": value,
                        "provenance": "lexical_binding",
                        "scope": "branch",
                    },
                )
            elif stype == "if_statement":
                error = self._walk_conditional_statement(
                    statement,
                    conditional_index=branch_index,
                    conditional_path=f"{branch_path}.if[{branch_index}]",
                    scope=branch_scope,
                    rows=rows,
                    context=context,
                    state=state,
                    stage_id=stage_id,
                    resolve_reference=resolve_reference,
                    events=events,
                )
                if error is not None:
                    return error
            elif stype == "invocation":
                kind = str(statement.get("kind") or "")
                if kind != "tool":
                    continue
                target = str(statement.get("target") or "")
                arguments = statement.get("arguments")
                arguments = dict(arguments) if isinstance(arguments, Mapping) else {}
                rows.append((target, arguments, statement.get("provider_id"), None))
            else:
                return canonical_error(
                    code="runtime.stage.conditional_malformed",
                    message="Unsupported statement type in conditional branch",
                    origin="stage_executor",
                    metadata={
                        "stage_id": stage_id,
                        "conditional": conditional_index,
                        "conditional_path": branch_path,
                        "statement_type": stype or "untyped",
                    },
                )
        return None

    def _scan_conditional_branch_invocation_kinds(
        self,
        statements: Any,
        stage_id: str,
        unexecuted_kinds: list[str],
    ) -> None:
        """Strict all-branch scan of conditional invocation kinds (EBC-1A).

        The stage-conditionals pre-pass intentionally skips non-tool
        invocation kinds in the selected branch; this scan guarantees such
        constructs still fail the stage loudly BEFORE any row executes by
        rejecting every invocation kind across BOTH branches — selected or
        not. Unknown statement types are also rejected so an unimplemented
        executable construct cannot vanish inside a conditional branch
        (fail-closed, L1-AC10 discipline).
        """
        if not isinstance(statements, (list, tuple)):
            return
        for statement in statements:
            if not isinstance(statement, Mapping):
                unexecuted_kinds.append("unstructured")
                continue
            stype = str(statement.get("type") or "")
            if stype == "if_statement":
                self._scan_conditional_branch_invocation_kinds(
                    statement.get("then_branch") or (), stage_id, unexecuted_kinds
                )
                self._scan_conditional_branch_invocation_kinds(
                    statement.get("else_branch") or (), stage_id, unexecuted_kinds
                )
            elif stype == "invocation":
                kind = str(statement.get("kind") or "")
                if kind != "tool":
                    unexecuted_kinds.append(kind or "untyped")
            elif stype == "binding_decl":
                continue
            else:
                unexecuted_kinds.append(stype or "untyped")

    def _evaluate_stage_foreach(
        self,
        *,
        context: PersonaRuntimeContext,
        state: RuntimeState,
        stage: ExecutableStage,
        stage_scope: LexicalScope,
        events: list[RuntimeTraceEvent],
    ) -> CanonicalError | None:
        """Evaluate stage for-each blocks and stage bounded-iteration rows.

        WS-LE LE-M3 (COMMISSION §11): runs after the conditional pre-pass and
        before any invocation row executes so a typed collection failure
        stops the stage before any loop-body invocation runs. The block
        collections are evaluated against the stage lexical scope through
        the frozen typed evaluator; per-iteration rows are carried as
        ``(target, arguments, provider_id, iteration_context)`` tuples under
        the reserved ``__foreach_rows__`` stage-locals key, consumed by
        :meth:`_execute_tool_stage` after the direct and conditional rows.

        The staged rows list is ALWAYS written when ``foreach_blocks``
        exists — including the empty-list case — so the carriage marker in
        :meth:`_execute_tool_stage` can distinguish "stage carries for-each
        blocks" (an empty collection is a deterministic zero-iteration
        outcome, BOUND02) from "stage has no for-each carriage".
        """
        config = stage.config if isinstance(stage.config, Mapping) else {}
        raw = config.get("foreach_blocks")
        if raw is None:
            return None
        stage_id = stage.stage_id
        if not isinstance(raw, (list, tuple)):
            return canonical_error(
                code="runtime.stage.foreach_malformed",
                message="Stage for-each blocks must be a list of foreach blocks",
                origin="stage_executor",
                metadata={"stage_id": stage_id},
            )
        resolve_reference = self._resolve_binding_reference_operand(
            context=context, state=state, stage_id=stage_id, events=events
        )
        rows: list[tuple[str, dict[str, Any], Any, dict[str, Any] | None]] = []
        for index, payload in enumerate(raw):
            error = self._walk_foreach_block(
                payload,
                foreach_index=index,
                foreach_path=f"foreach[{index}]",
                scope=stage_scope,
                rows=rows,
                context=context,
                state=state,
                stage_id=stage_id,
                resolve_reference=resolve_reference,
                events=events,
            )
            if error is not None:
                return error
        state.stage_locals[FOREACH_ROWS_KEY] = rows
        return None

    def _walk_foreach_block(
        self,
        payload: Any,
        *,
        foreach_index: int,
        foreach_path: str,
        scope: LexicalScope,
        rows: list[tuple[str, dict[str, Any], Any, dict[str, Any] | None]],
        context: PersonaRuntimeContext,
        state: RuntimeState,
        stage_id: str,
        resolve_reference: Any,
        events: list[RuntimeTraceEvent],
    ) -> CanonicalError | None:
        """Walk one for-each block, staging per-iteration invocation rows.

        Evaluates the collection operand against ``scope`` through the frozen
        typed evaluator (deterministic, single evaluation per stage — INT06),
        enforces finite-iterable admissibility (sequence or mapping only;
        mapping values iterate in sorted-key order so ordering is
        deterministic — BOUND07), enforces the iteration ceiling (BOUND06),
        and walks the body once per item in collection order. Each iteration
        binds the current item (and the authored ordinal when present) into a
        fresh immutable child scope; no mutable loop-carried state exists
        (BOUND08/BOUND09). ``define`` is rejected inside loop bodies
        (``foreach.publication_rejected`` — LE-M2 branch-publication
        restriction is NOT silently relaxed, COMMISSION §15). Loop-body
        invocations append execution rows carrying the iteration context
        (construct, path, ordinal, item identity, source order) as the row's
        fourth element so per-iteration evidence can be journalled (§17).
        """
        if not isinstance(payload, Mapping) or payload.get("type") != "foreach_block":
            return canonical_error(
                code="runtime.stage.foreach_malformed",
                message="For-each payload must be a foreach block",
                origin="stage_executor",
                metadata={
                    "stage_id": stage_id,
                    "foreach": foreach_index,
                    "foreach_path": foreach_path,
                    "payload_type": type(payload).__name__ if not isinstance(payload, Mapping) else str(payload.get("type") or "untyped"),
                },
            )
        item_name = str(payload.get("item_name") or "")
        ordinal_name = payload.get("ordinal_name")
        ordinal_name = str(ordinal_name) if ordinal_name is not None else None
        if not item_name:
            return canonical_error(
                code="foreach.binding_invalid",
                message="For-each block is missing a current-item binding name",
                origin="stage_executor",
                metadata={
                    "stage_id": stage_id,
                    "foreach": foreach_index,
                    "foreach_path": foreach_path,
                },
            )
        if ordinal_name is not None and not ordinal_name:
            return canonical_error(
                code="foreach.binding_invalid",
                message="For-each ordinal binding name must be a non-empty string when authored",
                origin="stage_executor",
                metadata={
                    "stage_id": stage_id,
                    "foreach": foreach_index,
                    "foreach_path": foreach_path,
                },
            )
        if ordinal_name == item_name:
            return canonical_error(
                code="foreach.binding_invalid",
                message="For-each current-item and ordinal binding names must differ",
                origin="stage_executor",
                metadata={
                    "stage_id": stage_id,
                    "foreach": foreach_index,
                    "foreach_path": foreach_path,
                    "item_name": item_name,
                },
            )
        collection = payload.get("collection")
        if collection is None:
            return canonical_error(
                code="runtime.stage.foreach_malformed",
                message="For-each block is missing a collection operand",
                origin="stage_executor",
                metadata={
                    "stage_id": stage_id,
                    "foreach": foreach_index,
                    "foreach_path": foreach_path,
                },
            )
        try:
            value = evaluate_expression_operand(
                collection, scope=scope, resolve_reference=resolve_reference
            )
        except ExpressionEvaluationError as exc:
            error = canonical_error(
                code=exc.code,
                message=exc.message,
                origin="stage_executor",
                metadata={
                    "stage_id": stage_id,
                    "foreach": foreach_index,
                    "foreach_path": foreach_path,
                    **exc.details,
                },
            )
            self._emit_event(
                state,
                events,
                event_kind="binding_refused",
                source="stage_executor",
                stage_id=stage_id,
                metadata={
                    "foreach": foreach_index,
                    "foreach_path": foreach_path,
                    "provenance": "foreach_collection",
                    "code": error["code"],
                },
            )
            return error
        # Accepted sequence types are (list, tuple): the immutable payload
        # carriage deep-freezes list-shaped values into tuples
        # (PersonaRuntimeContext.__post_init__/_freeze_mapping), so a
        # caller-supplied inputs list (e.g. hosted query carriage) arrives as
        # a tuple. Mapping values iterate in sorted-key order; sequences
        # iterate in natural order — both deterministic (BOUND07).
        if isinstance(value, (list, tuple)):
            items = list(value)
            identities = [str(index_) for index_ in range(len(items))]
        elif isinstance(value, Mapping):
            keys = sorted(str(key) for key in value.keys())
            items = [value[key] for key in keys]
            identities = keys
        else:
            error = canonical_error(
                code="foreach.collection_not_iterable",
                message="For-each collection must be a finite list or mapping",
                origin="stage_executor",
                metadata={
                    "stage_id": stage_id,
                    "foreach": foreach_index,
                    "foreach_path": foreach_path,
                    "collection_type": _type_category(value),
                },
            )
            self._emit_event(
                state,
                events,
                event_kind="binding_refused",
                source="stage_executor",
                stage_id=stage_id,
                metadata={
                    "foreach": foreach_index,
                    "foreach_path": foreach_path,
                    "provenance": "foreach_collection",
                    "code": error["code"],
                    "collection_type": _type_category(value),
                },
            )
            return error
        if len(items) > WSLE_FOREACH_MAX_ITERATIONS:
            return canonical_error(
                code="foreach.ceiling_exceeded",
                message=(
                    f"For-each iteration ceiling exceeded: {len(items)} items "
                    f"> {WSLE_FOREACH_MAX_ITERATIONS}"
                ),
                origin="stage_executor",
                metadata={
                    "stage_id": stage_id,
                    "foreach": foreach_index,
                    "foreach_path": foreach_path,
                    "item_count": len(items),
                    "ceiling": WSLE_FOREACH_MAX_ITERATIONS,
                },
            )
        body = payload.get("body")
        if body is None:
            body = ()
        if not isinstance(body, (list, tuple)):
            return canonical_error(
                code="runtime.stage.foreach_malformed",
                message="For-each body must be a list of statements",
                origin="stage_executor",
                metadata={
                    "stage_id": stage_id,
                    "foreach": foreach_index,
                    "foreach_path": foreach_path,
                },
            )
        for ordinal, (item, item_identity) in enumerate(zip(items, identities)):
            child = scope.child(
                scope_id=f"{stage_id}:{foreach_path}:{ordinal}",
                scope_kind="foreach_loop",
            )
            try:
                child.bind(item_name, item)
                if ordinal_name is not None:
                    child.bind(ordinal_name, ordinal)
            except ExpressionEvaluationError as exc:
                return canonical_error(
                    code=exc.code,
                    message=exc.message,
                    origin="stage_executor",
                    metadata={
                        "stage_id": stage_id,
                        "foreach": foreach_index,
                        "foreach_path": foreach_path,
                        "iteration_ordinal": ordinal,
                        **exc.details,
                    },
                )
            self._emit_event(
                state,
                events,
                event_kind="binding_resolved",
                source="stage_executor",
                stage_id=stage_id,
                metadata={
                    "foreach": foreach_index,
                    "foreach_path": foreach_path,
                    "iteration_ordinal": ordinal,
                    "item_name": item_name,
                    "item_identity": item_identity,
                    "type": _type_category(item),
                    "value": item,
                    "provenance": "foreach_item",
                },
            )
            for statement_index, statement in enumerate(body):
                if not isinstance(statement, Mapping):
                    return canonical_error(
                        code="runtime.stage.foreach_malformed",
                        message="For-each body statement must be structured",
                        origin="stage_executor",
                        metadata={
                            "stage_id": stage_id,
                            "foreach": foreach_index,
                            "foreach_path": foreach_path,
                            "iteration_ordinal": ordinal,
                            "statement_type": type(statement).__name__,
                        },
                    )
                stype = str(statement.get("type") or "")
                if stype == "binding_decl":
                    kind = str(statement.get("kind") or "let")
                    if kind == "define":
                        return canonical_error(
                            code="foreach.publication_rejected",
                            message="define publication is rejected inside for-each loop bodies",
                            origin="stage_executor",
                            metadata={
                                "stage_id": stage_id,
                                "foreach": foreach_index,
                                "foreach_path": foreach_path,
                                "iteration_ordinal": ordinal,
                                "publication": str(statement.get("name") or ""),
                                "source_order": statement_index,
                            },
                        )
                    name = str(statement.get("name") or "")
                    try:
                        bound_name, bound_value = evaluate_binding_declaration(
                            statement, scope=child, resolve_reference=resolve_reference
                        )
                    except ExpressionEvaluationError as exc:
                        error = canonical_error(
                            code=exc.code,
                            message=exc.message,
                            origin="stage_executor",
                            metadata={
                                "stage_id": stage_id,
                                "binding": name,
                                "source_order": statement_index,
                                "foreach_path": foreach_path,
                                "iteration_ordinal": ordinal,
                                **exc.details,
                            },
                        )
                        self._emit_event(
                            state,
                            events,
                            event_kind="binding_refused",
                            source="stage_executor",
                            stage_id=stage_id,
                            metadata={
                                "binding": name,
                                "source_order": statement_index,
                                "foreach_path": foreach_path,
                                "iteration_ordinal": ordinal,
                                "provenance": "foreach_binding",
                                "code": error["code"],
                            },
                        )
                        return error
                    typed_category = _type_category(bound_value)
                    self._emit_event(
                        state,
                        events,
                        event_kind="binding_resolved",
                        source="stage_executor",
                        stage_id=stage_id,
                        metadata={
                            "binding": bound_name,
                            "type": typed_category,
                            "source_order": statement_index,
                            "value": bound_value,
                            "provenance": "foreach_binding",
                            "scope": "foreach_loop",
                            "iteration_ordinal": ordinal,
                        },
                    )
                elif stype == "foreach_block":
                    error = self._walk_foreach_block(
                        statement,
                        foreach_index=statement_index,
                        foreach_path=f"{foreach_path}.foreach[{statement_index}]",
                        scope=child,
                        rows=rows,
                        context=context,
                        state=state,
                        stage_id=stage_id,
                        resolve_reference=resolve_reference,
                        events=events,
                    )
                    if error is not None:
                        return error
                elif stype == "invocation":
                    kind = str(statement.get("kind") or "")
                    if kind != "tool":
                        continue
                    target = str(statement.get("target") or "")
                    arguments = statement.get("arguments")
                    arguments = dict(arguments) if isinstance(arguments, Mapping) else {}
                    rows.append(
                        (
                            target,
                            arguments,
                            statement.get("provider_id"),
                            {
                                "construct": "foreach",
                                "path": foreach_path,
                                "ordinal": ordinal,
                                "target_identity": item_identity,
                                "item_name": item_name,
                                "item_value": item,
                                "source_order": statement_index,
                            },
                        )
                    )
                else:
                    return canonical_error(
                        code="runtime.stage.foreach_malformed",
                        message="Unsupported statement type in for-each loop body",
                        origin="stage_executor",
                        metadata={
                            "stage_id": stage_id,
                            "foreach": foreach_index,
                            "foreach_path": foreach_path,
                            "statement_type": stype or "untyped",
                        },
                    )
        return None

    def _evaluate_stage_with_blocks(
        self,
        *,
        context: PersonaRuntimeContext,
        state: RuntimeState,
        stage: ExecutableStage,
        events: list[RuntimeTraceEvent],
    ) -> CanonicalError | None:
        """Evaluate stage with-blocks and stage persona fan-out rows.

        WS-LE LE-M3 (COMMISSION §12): runs after the conditional and for-each
        pre-passes and before any invocation row executes. The persona roster
        was resolved at LOWERING time (explicit target → singleton roster,
        ``all``/``_all`` → full authorised roster in deterministic sorted
        order), so the runtime walker validates structure only — it must NOT
        re-resolve personas from the runtime context or envelope (personas
        ride the iteration context as identity, never as lexical scope). Fan-out
        rows are carried under the reserved ``__with_rows__`` stage-locals key
        with the same ``(target, arguments, provider_id, iteration_context)``
        tuple shape, consumed by :meth:`_execute_tool_stage` after the direct,
        conditional and for-each rows.

        The staged rows list is ALWAYS written when ``with_blocks`` exists —
        including the empty-list case — so the carriage marker in
        :meth:`_execute_tool_stage` can distinguish "stage carries with
        blocks" from "stage has no with carriage".
        """
        config = stage.config if isinstance(stage.config, Mapping) else {}
        raw = config.get("with_blocks")
        if raw is None:
            return None
        stage_id = stage.stage_id
        if not isinstance(raw, (list, tuple)):
            return canonical_error(
                code="runtime.stage.with_malformed",
                message="Stage with-blocks must be a list of with blocks",
                origin="stage_executor",
                metadata={"stage_id": stage_id},
            )
        rows: list[tuple[str, dict[str, Any], Any, dict[str, Any] | None]] = []
        for index, payload in enumerate(raw):
            error = self._walk_with_block(
                payload,
                with_index=index,
                with_path=f"with[{index}]",
                rows=rows,
                state=state,
                stage_id=stage_id,
                events=events,
            )
            if error is not None:
                return error
        state.stage_locals[WITH_ROWS_KEY] = rows
        return None

    def _walk_with_block(
        self,
        payload: Any,
        *,
        with_index: int,
        with_path: str,
        rows: list[tuple[str, dict[str, Any], Any, dict[str, Any] | None]],
        state: RuntimeState,
        stage_id: str,
        events: list[RuntimeTraceEvent],
    ) -> CanonicalError | None:
        """Walk one with-block, staging per-target fan-out rows.

        Validates the lowering-resolved persona roster structurally
        (non-empty, each entry a named+versioned persona) and walks the
        invocation body once per roster target in deterministic roster order
        (BOUND07-equivalent for persona fan-out). Authored invocation
        ordering is preserved within each target. Invocation rows carry the
        persona iteration context (construct, path, target ordinal, persona
        identity ``name@version``, roster size, source order) as the row's
        fourth element so per-target evidence can be journalled (§17).
        """
        if not isinstance(payload, Mapping) or payload.get("type") != "with_block":
            return canonical_error(
                code="runtime.stage.with_malformed",
                message="With payload must be a with block",
                origin="stage_executor",
                metadata={
                    "stage_id": stage_id,
                    "with": with_index,
                    "with_path": with_path,
                    "payload_type": type(payload).__name__ if not isinstance(payload, Mapping) else str(payload.get("type") or "untyped"),
                },
            )
        roster = payload.get("persona_roster")
        if not isinstance(roster, (list, tuple)) or not roster:
            return canonical_error(
                code="with.target.empty",
                message="With block carries no lowering-resolved persona roster",
                origin="stage_executor",
                metadata={
                    "stage_id": stage_id,
                    "with": with_index,
                    "with_path": with_path,
                    "target": str(payload.get("target") or ""),
                },
            )
        normalised_roster: list[tuple[str, str]] = []
        for entry in roster:
            if (
                not isinstance(entry, Mapping)
                or not str(entry.get("name") or "")
                or not str(entry.get("version") or "")
            ):
                return canonical_error(
                    code="runtime.stage.with_malformed",
                    message="With-block persona roster entries must carry name and version",
                    origin="stage_executor",
                    metadata={
                        "stage_id": stage_id,
                        "with": with_index,
                        "with_path": with_path,
                        "target": str(payload.get("target") or ""),
                    },
                )
            normalised_roster.append(
                (str(entry.get("name") or ""), str(entry.get("version") or ""))
            )
        invocations = payload.get("invocations")
        if invocations is None:
            invocations = ()
        if not isinstance(invocations, (list, tuple)):
            return canonical_error(
                code="runtime.stage.with_malformed",
                message="With-block invocations must be a list of invocations",
                origin="stage_executor",
                metadata={
                    "stage_id": stage_id,
                    "with": with_index,
                    "with_path": with_path,
                    "target": str(payload.get("target") or ""),
                },
            )
        block_target = str(payload.get("target") or "")
        roster_size = len(normalised_roster)
        for target_ordinal, (name, version) in enumerate(normalised_roster):
            target_identity = f"{name}@{version}"
            for statement_index, statement in enumerate(invocations):
                if not isinstance(statement, Mapping):
                    return canonical_error(
                        code="runtime.stage.with_malformed",
                        message="With-block invocation statement must be structured",
                        origin="stage_executor",
                        metadata={
                            "stage_id": stage_id,
                            "with": with_index,
                            "with_path": with_path,
                            "target_ordinal": target_ordinal,
                            "statement_type": type(statement).__name__,
                        },
                    )
                stype = str(statement.get("type") or "")
                if stype != "invocation":
                    return canonical_error(
                        code="runtime.stage.with_malformed",
                        message="Unsupported statement type in with-block body",
                        origin="stage_executor",
                        metadata={
                            "stage_id": stage_id,
                            "with": with_index,
                            "with_path": with_path,
                            "statement_type": stype or "untyped",
                        },
                    )
                kind = str(statement.get("kind") or "")
                if kind != "tool":
                    continue
                target = str(statement.get("target") or "")
                arguments = statement.get("arguments")
                arguments = dict(arguments) if isinstance(arguments, Mapping) else {}
                rows.append(
                    (
                        target,
                        arguments,
                        statement.get("provider_id"),
                        {
                            "construct": "with",
                            "path": with_path,
                            "ordinal": target_ordinal,
                            "target_identity": target_identity,
                            "persona": {"name": name, "version": version},
                            "roster_size": roster_size,
                            "block_target": block_target,
                            "source_order": statement_index,
                        },
                    )
                )
        return None

    def _scan_foreach_invocation_kinds(
        self,
        entries: Any,
        stage_id: str,
        unexecuted_kinds: list[str],
    ) -> None:
        """Strict scan of for-each loop-body invocation kinds (EBC-1A).

        The for-each pre-pass intentionally skips non-tool invocation kinds
        inside loop bodies; this scan guarantees such constructs still fail
        the stage loudly BEFORE any row executes by rejecting every non-tool
        invocation kind across the WHOLE loop body — including nested
        for-each blocks (BOUND05 nested scope isolation preserves the same
        fail-closed discipline). Binding declarations are inert carriage;
        unknown statement types are rejected so an unimplemented executable
        construct cannot vanish inside a loop body.
        """
        if not isinstance(entries, (list, tuple)):
            return
        for entry in entries:
            if not isinstance(entry, Mapping):
                unexecuted_kinds.append("unstructured")
                continue
            etype = str(entry.get("type") or "")
            if etype == "foreach_block":
                self._scan_foreach_invocation_kinds(
                    entry.get("body") or (), stage_id, unexecuted_kinds
                )
            elif etype == "invocation":
                kind = str(entry.get("kind") or "")
                if kind != "tool":
                    unexecuted_kinds.append(kind or "untyped")
            elif etype == "binding_decl":
                continue
            else:
                unexecuted_kinds.append(etype or "untyped")

    def _scan_with_invocation_kinds(
        self,
        blocks: Any,
        stage_id: str,
        unexecuted_kinds: list[str],
    ) -> None:
        """Strict scan of with-block invocation kinds (EBC-1A).

        The with pre-pass intentionally skips non-tool invocation kinds in
        the fan-out body; this scan guarantees such constructs still fail
        the stage loudly BEFORE any row executes. Unknown statement types
        are rejected so an unimplemented executable construct cannot vanish
        inside a with-block body.
        """
        if not isinstance(blocks, (list, tuple)):
            return
        for block in blocks:
            if not isinstance(block, Mapping):
                unexecuted_kinds.append("unstructured")
                continue
            if str(block.get("type") or "") != "with_block":
                unexecuted_kinds.append(str(block.get("type") or "untyped"))
                continue
            invocations = block.get("invocations") or ()
            if not isinstance(invocations, (list, tuple)):
                unexecuted_kinds.append("unstructured")
                continue
            for statement in invocations:
                if not isinstance(statement, Mapping):
                    unexecuted_kinds.append("unstructured")
                    continue
                stype = str(statement.get("type") or "")
                if stype == "invocation":
                    kind = str(statement.get("kind") or "")
                    if kind != "tool":
                        unexecuted_kinds.append(kind or "untyped")
                else:
                    unexecuted_kinds.append(stype or "untyped")

    def _resolve_binding_reference_operand(
        self,
        *,
        context: PersonaRuntimeContext,
        state: RuntimeState,
        stage_id: str,
        events: list[RuntimeTraceEvent],
    ) -> Callable[[list[str], list[str]], Any]:
        """Build the WS-3 reference callback for binding value operands.

        D2-L3 single-resolver rule (COMMISSION-02 §5.1): WS-3 root references
        inside ``let`` values resolve through the existing WS3-A marker
        contract (``_ws3a_resolve_authored_value``) by reconstructing the
        canonical dotted marker text. No second reference resolver exists.
        """

        def resolve(segments: list[str], kinds: list[str]) -> Any:
            marker = "${" + ".".join(segments) + "}"
            resolved, error = self._ws3a_resolve_authored_value(
                marker,
                context=context,
                state=state,
                stage_id=stage_id,
                invocation_index=0,
                events=events,
            )
            if error is not None:
                raise ExpressionEvaluationError(
                    code=str(error.get("code") or "binding.reference_failed"),
                    message=str(error.get("message") or "reference resolution failed"),
                    details={"reference": marker, **(error.get("metadata") or {})},
                )
            # Whole-marker WS3-A absence resolves to None; inside a binding
            # VALUE that absence is fail-closed (``binding.reference.absent``)
            # — no silent nil carriage into an immutable lexical binding.
            if resolved is None:
                raise ExpressionEvaluationError(
                    code="binding.reference.absent",
                    message=(
                        f"reference '{marker}' resolved to an absent value; "
                        "lexical bindings carry typed values only and never "
                        "silently bind nil from an absent reference"
                    ),
                    details={"reference": marker},
                )
            return resolved

        return resolve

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
            # WS-7 M1 (DP-6): policy-coded tool-dispatch refusals are final
            # governed validation before invocation; evidence-only.
            if raw_code.startswith("runtime.policy."):
                self._ws7_record_governance_evidence(
                    context,
                    decision="refused",
                    enforcement_point="dispatch_validation",
                    subject_id=str(getattr(context, "persona_id", "") or "") or None,
                    resource_id=str(request.tool_id),
                    stage_id=str(request.stage_id),
                    invocation_id=(
                        str(request.invocation_index)
                        if request.invocation_index is not None
                        else None
                    ),
                    execution_disposition="not_dispatched",
                )
            # WS-7 W7-M3 evidence-only: the raised tool error is attributed
            # at its projection boundary. Originating identity comes from the
            # additive ws7 carriage metadata when present (provider/tool
            # adapter attribution), falling back to the raw upstream error's
            # own code; absence is explicit, never fabricated (commission
            # §2.1). Recording changes no dispatch, no admission and no
            # retry behaviour.
            upstream_metadata = (
                error["metadata"].get("upstream_metadata")
                if isinstance(error["metadata"].get("upstream_metadata"), Mapping)
                else {}
            )
            carried_subsystem = str(upstream_metadata.get("ws7_origin_subsystem") or "").strip()
            if carried_subsystem:
                origin_subsystem = carried_subsystem
            elif "provider" in raw_origin or raw_origin == "workspace_adapter":
                origin_subsystem = "provider"
            else:
                origin_subsystem = "tool"
            carried_original = str(upstream_metadata.get("ws7_original_code") or "").strip()
            carried_causal = str(upstream_metadata.get("ws7_causal_reference") or "").strip()
            if not carried_original:
                raw_error_payload = error["metadata"].get("error")
                if (
                    isinstance(raw_error_payload, Mapping)
                    and str(raw_error_payload.get("code") or "").strip()
                ):
                    carried_original = str(raw_error_payload["code"]).strip()
            original_code_absent_reason = (
                None if carried_original else "no_original_code_available"
            )
            if not carried_causal:
                carried_causal = (
                    f"error-origin:{origin_subsystem}:{raw_code}:"
                    f"{request.tool_id}"
                )
            self._ws7_record_error_termination(
                context,
                stage_id=str(request.stage_id),
                invocation_index=int(request.invocation_index or 0),
                event_kind="error_raised",
                canonical_error_code=raw_code,
                severity=raw_severity,
                origin_subsystem=origin_subsystem,
                origin_execution_scope=(
                    "provider" if origin_subsystem == "provider" else "tool"
                ),
                causal_chain_reference=carried_causal,
                original_error_code=carried_original or None,
                original_code_absent_reason=original_code_absent_reason,
                governance_disposition="admitted",
            )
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
            # WS-LE LE-M1 (GOLD08): additive computed-index pre-pass; markers
            # without bracketed operands pass through byte-identically.
            content = self._ws3a_marker_reference(whole)
            content, rewrite_error = self._ws3a_rewrite_computed_marker_indices(
                content,
                context=context,
                state=state,
                stage_id=stage_id,
                invocation_index=invocation_index,
                events=events,
            )
            if rewrite_error is not None:
                return None, rewrite_error
            resolved, error, reference = self._ws3c_resolve_marker(
                content,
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
            content = self._ws3a_marker_reference(match)
            content, rewrite_error = self._ws3a_rewrite_computed_marker_indices(
                content,
                context=context,
                state=state,
                stage_id=stage_id,
                invocation_index=invocation_index,
                events=events,
            )
            if rewrite_error is not None:
                return None, rewrite_error
            resolved, error, reference = self._ws3c_resolve_marker(
                content,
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
                    context=context,
                    reference=reference, invocation_index=invocation_index,
                )
                return None, absent_error
            substitutions.append((match.group(0), str(resolved)))
        rendered = value
        for token, replacement in substitutions:
            rendered = rendered.replace(token, replacement, 1)
        return rendered, None

    def _ws3a_rewrite_computed_marker_indices(
        self,
        content: str,
        *,
        context: PersonaRuntimeContext,
        state: RuntimeState,
        stage_id: str,
        invocation_index: int,
        events: list[RuntimeTraceEvent],
    ) -> tuple[str, CanonicalError | None]:
        """Rewrite computed-index brackets in a marker's base path (LE-M1).

        WS-LE LE-M1 (GOLD08): the runtime is text-based, so interpolated
        markers carry computed indices as authored bracket text
        (``${stages.Src.items[i].name}``). This additive pre-pass evaluates
        supported computed-index operands and rewrites them into the
        accepted dotted-numeric ordinal form BEFORE the unchanged WS3-C/WS3-A
        machinery resolves the marker — one resolver, no new resolution
        semantics; the spliced marker resolves exactly like accepted
        ``${stages.Src.items.2.name}`` authoring.

        Scanning is confined to the base path: the content is split on the
        top-level filter delimiter ``|`` first and only ``segments[0]`` is
        rewritten, so filter chains are never touched.

        Supported operand forms and their typed gates (same codes as the
        structured operand path, LE-M1 commission §3):
        - canonical non-negative integer literal (``[2]``) → spliced verbatim;
        - non-canonical integer literal (``[01]``) →
          ``binding.index.malformed_literal`` (parse-time contract mirror);
        - negative integer literal (``[-1]``) → ``binding.index.negative_rejected``
          (no Python-style wraparound);
        - bare lexical binding name (``[i]``) → typed value looked up in the
          reserved ``__lexical_bindings__`` channel (always populated when
          markers resolve, because bindings evaluate first), gated through
          the same bool-first typed gate as the structured path; an
          undeclared name fails ``binding.index.missing_binding``;
        - dotted operand (``[stages.O.idx]``) → resolved through the SAME
          existing marker machinery by recursive whole-marker resolution,
          then gated identically — no second resolver;
        - anything else (arithmetic, calls, empty brackets, non-finite
          literals) → ``binding.index.unsupported_expression``; unsupported
          constructs never execute (LE-LANG05).

        Returns ``(rewritten_content, error)``; ``error`` is non-None only on
        a typed gate violation (refusal evidence already emitted).
        """
        segments = _ws3c_split_top_level(content, "|")
        base_path = segments[0] if segments else content
        if "[" not in base_path:
            return content, None
        for _round in range(WSLE_COMPUTED_INDEX_MAX_REWRITE_ROUNDS):
            matches = list(WSLE_INNERMOST_BRACKET_RE.finditer(base_path))
            if not matches:
                break
            rebuilt = base_path
            for match in reversed(matches):
                ordinal, error = self._ws3a_computed_marker_ordinal(
                    match.group(1).strip(),
                    reference=base_path,
                    context=context,
                    state=state,
                    stage_id=stage_id,
                    invocation_index=invocation_index,
                    events=events,
                )
                if error is not None:
                    return "", error
                rebuilt = (
                    rebuilt[: match.start()] + "." + str(ordinal) + rebuilt[match.end() :]
                )
            base_path = rebuilt
        if "[" in base_path:
            # Depth bound exceeded: nested computed indices deeper than the
            # rewrite rounds fail closed rather than pass through unresolved.
            error = canonical_error(
                code="binding.index.unsupported_expression",
                message=(
                    f"Marker reference {base_path!r} carries computed-index "
                    "nesting deeper than the supported bound; only bounded "
                    "computed-index operands are authorised"
                ),
                origin="stage_executor",
                metadata={"stage_id": stage_id, "operand": base_path},
            )
            self._ws3a_emit_refusal(
                events, state, stage_id, error,
                context=context, reference=base_path,
                invocation_index=invocation_index,
            )
            return "", error
        if not segments:
            return base_path, None
        # Reattach the untouched filter chain after the rewritten base path.
        return base_path + content[len(segments[0]) :], None

    def _ws3a_computed_marker_ordinal(
        self,
        operand_text: str,
        *,
        reference: str,
        context: PersonaRuntimeContext,
        state: RuntimeState,
        stage_id: str,
        invocation_index: int,
        events: list[RuntimeTraceEvent],
    ) -> tuple[int, CanonicalError | None]:
        """Evaluate one innermost computed-index operand to its ordinal.

        Returns ``(ordinal, None)`` on success or ``(-1, error)`` on a typed
        gate violation; refusal evidence is emitted before returning.
        """

        def _reject(code: str, message: str) -> tuple[int, CanonicalError]:
            error = canonical_error(
                code=code,
                message=message,
                origin="stage_executor",
                metadata={"stage_id": stage_id, "reference": reference, "operand": operand_text},
            )
            self._ws3a_emit_refusal(
                events, state, stage_id, error,
                context=context, reference=reference,
                invocation_index=invocation_index,
            )
            return -1, error

        if WSLE_CANONICAL_INDEX_RE.fullmatch(operand_text):
            return int(operand_text), None
        if re.fullmatch(r"[0-9]+", operand_text):
            return _reject(
                "binding.index.malformed_literal",
                (
                    f"Computed index operand '{operand_text}' is a "
                    "non-canonical integer literal (leading zero); literal "
                    "indices are canonical non-negative integers"
                ),
            )
        if re.fullmatch(r"-(?:0|[1-9][0-9]*)", operand_text):
            return _reject(
                "binding.index.negative_rejected",
                (
                    f"Computed index operand '{operand_text}' is negative; "
                    "negative indices are not authorised (no Python-style "
                    "wraparound)"
                ),
            )
        if WSLE_LEXICAL_NAME_RE.fullmatch(operand_text):
            lexical = state.stage_locals.get(LEXICAL_BINDINGS_KEY)
            entry = lexical.get(operand_text) if isinstance(lexical, dict) else None
            if entry is None:
                return _reject(
                    "binding.index.missing_binding",
                    (
                        f"Computed index operand '{operand_text}' is neither a "
                        "declared lexical binding in this stage nor a supported "
                        "literal; computed indices resolve against the stage's "
                        "immutable lexical scope"
                    ),
                )
            try:
                ordinal = _gate_computed_index_value(
                    entry.get("value"), operand_text=operand_text
                )
            except ExpressionEvaluationError as exc:
                error = canonical_error(
                    code=exc.code,
                    message=exc.message,
                    origin="stage_executor",
                    metadata={
                        "stage_id": stage_id,
                        "reference": reference,
                        "operand": operand_text,
                        **exc.details,
                    },
                )
                self._ws3a_emit_refusal(
                    events, state, stage_id, error,
                    context=context, reference=reference,
                    invocation_index=invocation_index,
                )
                return -1, error
            return ordinal, None
        if "." in operand_text:
            # WS-3-rooted (or otherwise resolvable) dotted operand: resolve
            # through the SAME existing marker machinery, then apply the
            # identical typed gate. No second resolver is created.
            resolved, resolve_error = self._ws3a_resolve_authored_value(
                "${" + operand_text + "}",
                context=context,
                state=state,
                stage_id=stage_id,
                invocation_index=invocation_index,
                events=events,
            )
            if resolve_error is not None:
                return -1, resolve_error
            try:
                ordinal = _gate_computed_index_value(
                    resolved, operand_text=operand_text
                )
            except ExpressionEvaluationError as exc:
                error = canonical_error(
                    code=exc.code,
                    message=exc.message,
                    origin="stage_executor",
                    metadata={
                        "stage_id": stage_id,
                        "reference": reference,
                        "operand": operand_text,
                        **exc.details,
                    },
                )
                self._ws3a_emit_refusal(
                    events, state, stage_id, error,
                    context=context, reference=reference,
                    invocation_index=invocation_index,
                )
                return -1, error
            return ordinal, None
        return _reject(
            "binding.index.unsupported_expression",
            (
                f"Computed index operand '{operand_text}' is not a supported "
                "form (canonical non-negative integer literal, declared "
                "lexical binding name, or resolved dotted reference); the "
                "bounded D2 expression language admits no other index "
                "operands"
            ),
        )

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
                context=context,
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
                context=context,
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
                    context=context,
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
        # WS-7 M1 (DP-2): every admitted marker resolution is one runtime-
        # admission enforcement act; evidence-only, ordering unchanged.
        self._ws7_record_governance_evidence(
            context,
            decision="admitted",
            enforcement_point="runtime_admission",
            subject_id=str(getattr(context, "persona_id", "") or "") or None,
            resource_id=reference or None,
            stage_id=stage_id,
            invocation_id=str(invocation_index),
            execution_disposition="reference_resolved",
        )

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
        # WS-LE LE-M2: the ``definitions`` root resolves the execution-scoped
        # immutable publication namespace populated by authored ``define``
        # statements. Same WS3-A contract as every other root: governance
        # preflight above, single resolver, deterministic lookup; missing
        # publications fail through the shared ``unresolved`` boundary.
        # Publications are consumed read-only — no write path exists through
        # references.
        if root == "definitions":
            if len(segments) < 2:
                return None, unresolved("the definitions root requires a publication name"), {}
            publication_name = segments[1]
            publications = state.accumulated_outputs.get(DEFINITIONS_PUBLICATIONS_KEY)
            if not isinstance(publications, Mapping):
                publications = {}
            entry = publications.get(publication_name)
            if not isinstance(entry, Mapping):
                return None, unresolved(
                    f"no publication named {publication_name!r} exists in this execution"
                ), {}
            if len(segments) == 2:
                # Whole-reference consumption. A published null is typed
                # absence carriage here (same as a whole-marker stages
                # reference resolving to None); inside binding VALUE operands
                # that absence fails closed at the existing
                # ``binding.reference.absent`` boundary.
                return entry.get("value"), None, {}
            value = self._lookup_path(entry.get("value"), ".".join(segments[2:]))
            if value is None:
                return None, unresolved(f"publication {publication_name!r} has no such field"), {}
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
                participant_value = participants[pid]
                participant_path = ".".join(segments[4:])
                value = self._lookup_path(participant_value, participant_path)
                if (
                    value is None
                    and participant_path
                    and isinstance(participant_value, Mapping)
                    and len(participant_value) == 1
                ):
                    # WS5-B P3 (disposition §7 Outcome B): a participant's
                    # recorded result is carried verbatim under its internal
                    # stage key (e.g. ``stage:<sid>``) at the flush locus, so
                    # a direct dotted lookup against the wrapper misses.
                    # Project through a single-entry wrapper's sole payload —
                    # the SAME existing WS3-B resolver, no second namespace;
                    # multi-entry wrappers and empty paths stay loud.
                    sole_value = next(iter(participant_value.values()))
                    if isinstance(sole_value, Mapping):
                        value = self._lookup_path(sole_value, participant_path)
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

    def _ws7_record_governance_evidence(
        self,
        context: PersonaRuntimeContext,
        *,
        decision: str,
        enforcement_point: str,
        subject_id: str | None,
        resource_id: str | None,
        stage_id: str | None,
        invocation_id: str | None = None,
        execution_disposition: str,
    ) -> None:
        """Record one governance-decision evidence record (WS-7 M1).

        Commission AUTHORITY-CHORAIS-MVP-ER-01-WS7-M1-...-01 §3/§5: each
        call is one enforcement act, attributed with a deterministic
        decision identity, policy identity/version attribution and a
        canonical-JSON SHA-256 evidence digest, journalled through the
        accepted-output-journal governance-evidence namespace.

        Evidence-only: this method never changes which actions governance
        admits or refuses (commission §2.2). Failures (scope guard,
        digest-verify conflict) propagate fail-explicit, matching the
        existing accepted-output journal-write precedent.

        Policy attribution mirrors the X.9 envelope precedence in
        ``_ws5a_persona_governance_metadata`` (authored governance map,
        then runtime-context defaults) but keeps explicit absence
        classification instead of collapsing to ``None``: missing policy
        identity/version is recorded as a presence indicator plus absence
        reason, never fabricated (commission §6).
        """
        execution_id = str(getattr(context, "trace_id", "") or "")
        journal = journal_for_execution(execution_id, self)
        decision_sequence = len(journal.governance_evidence_records())

        governance_map: Mapping[str, Any] = {}
        initial_payload = getattr(context, "initial_payload", None)
        if isinstance(initial_payload, Mapping):
            payload_metadata = initial_payload.get("metadata")
            if isinstance(payload_metadata, Mapping):
                raw_governance = payload_metadata.get("governance")
                if isinstance(raw_governance, Mapping):
                    governance_map = raw_governance

        identity: str | None = str(governance_map.get("governanceId") or "").strip() or None
        version: str | None = (
            str(governance_map.get("governance_schema_version") or "").strip() or None
        )
        from_authored_map = identity is not None or version is not None
        if identity is None:
            identity = str(getattr(context, "governance_profile_id", "") or "").strip() or None
        if version is None:
            version = (
                str(getattr(context, "default_governance_schema_version", "") or "").strip()
                or None
            )
        evidence_source = (
            "authored_governance_map" if from_authored_map else "runtime_context_default"
        )
        if identity is None and version is None:
            absence_reason = "no_governance_metadata_available"
        elif identity is None:
            absence_reason = "no_policy_identity_available"
        elif version is None:
            absence_reason = "no_policy_version_available"
        else:
            absence_reason = None
        policy = governance_policy_attribution(
            identity=identity,
            version=version,
            absence_reason=absence_reason,
            evidence_source=evidence_source,
        )

        # Decision identity (commission §5.1): deterministic within the
        # execution, distinct across independent decisions, stable across
        # recorded replay. The per-execution decision sequence is part of
        # the accepted identity tuple, so two independent decisions under
        # one policy carry distinct identities while a replay re-derives
        # the same sequence from its own journal.
        decision_id = (
            f"governance:{execution_id}:"
            f"{stage_id or ''}:{invocation_id or ''}:{enforcement_point}:"
            f"{decision_sequence}"
        )
        payload = governance_evidence_record(
            decision_id=decision_id,
            execution_id=execution_id,
            enforcement_point=enforcement_point,
            decision=decision,
            execution_disposition=execution_disposition,
            policy=policy,
            stage_id=stage_id or None,
            invocation_id=invocation_id or None,
            subject_id=subject_id or None,
            resource_id=resource_id or None,
        )
        digest = output_digest(dict(payload))
        record = JournalledGovernanceEvidence(
            execution_id=execution_id,
            stage_id=stage_id or "",
            invocation_id=invocation_id or "",
            subject_id=subject_id or "",
            enforcement_point=enforcement_point,
            decision_sequence=decision_sequence,
            evidence_digest=digest,
            evidence=payload,
        )
        journal.record_governance_evidence(record)

    def _ws7_record_error_termination(
        self,
        context: PersonaRuntimeContext,
        *,
        stage_id: str,
        invocation_index: int,
        event_kind: str,
        canonical_error_code: str,
        severity: str,
        origin_subsystem: str,
        origin_execution_scope: str,
        causal_chain_reference: str,
        handling_disposition: str = "unavailable",
        governance_disposition: str = "unavailable",
        original_error_code: str | None = None,
        original_code_absent_reason: str | None = None,
        termination_kind: str | None = None,
        termination_reason: str | None = None,
        transition_reference: str | None = None,
    ) -> None:
        """Record one error/termination evidence record (WS-7 M3).

        Commission AUTHORITY-CHORAIS-MVP-ER-01-WS7-M3-...-01 §§2–7: each call
        attributes one error event (raised, classified, transition-selected or
        terminating) with its originating identity, causal-chain reference,
        handled/unhandled/refused classification, governance disposition and
        canonical-JSON SHA-256 evidence digest, journalled through the
        accepted-output-journal error-termination namespace.

        Evidence-only: this method never retries a failed operation, invokes
        no handler, changes no transition selection, no governance admission,
        no termination classification and no execution ceiling (commission
        §2.2). The event sequence is derived deterministically from the
        journal's own population (no process-global counter, no randomness).
        Failures (scope guard, schema validation, digest-verify conflict)
        propagate fail-explicit, matching the W7-M1 governance-evidence and
        accepted-output journal-write precedents.
        """

        # Evidence must never alter execution outcomes (commission §2.2).
        # Stage errors may carry legacy diagnostic vocabularies (e.g.
        # binding.*) with no runtime.* canonical classification; recording is
        # skipped as explicit evidence absence — no canonical code is
        # invented and no execution behaviour changes. Unmapped-identity
        # remediation is Authority-reserved.
        if not canonical_error_code.startswith("runtime."):
            return
        execution_id = str(getattr(context, "trace_id", "") or "")
        journal = journal_for_execution(execution_id, self)
        event_sequence = journal.error_termination_sequence(
            stage_id, invocation_index, event_kind
        )
        # Causal-chain derivation (commission §3.1): a downstream event
        # (classified / transition-selected / terminating) references the
        # identity of the originating "error_raised" record for this stage
        # when one exists, so the causal chain is reconstructable from the
        # journal alone. Caller-provided carriage remains the fallback.
        if event_kind != "error_raised":
            prior = [
                record
                for record in journal.error_termination_records()
                if record.stage_id == stage_id and record.event_kind == "error_raised"
            ]
            if prior:
                raised = max(prior, key=lambda r: (r.invocation_index, r.event_sequence))
                derived = str(raised.payload.get("event_reference") or "").strip()
                if derived:
                    causal_chain_reference = derived
        payload = error_termination_record(
            execution_id=execution_id,
            stage_id=stage_id,
            invocation_index=invocation_index,
            event_kind=event_kind,
            event_sequence=event_sequence,
            canonical_error_code=canonical_error_code,
            severity=severity,
            origin_subsystem=origin_subsystem,
            origin_execution_scope=origin_execution_scope,
            causal_chain_reference=causal_chain_reference,
            handling_disposition=handling_disposition,
            governance_disposition=governance_disposition,
            original_error_code=original_error_code,
            original_code_absent_reason=original_code_absent_reason,
            termination_kind=termination_kind,
            termination_reason=termination_reason,
            transition_reference=transition_reference,
        )
        digest = output_digest(dict(payload))
        record = JournalledErrorTermination(
            execution_id=execution_id,
            stage_id=stage_id,
            invocation_index=invocation_index,
            event_kind=event_kind,
            event_sequence=event_sequence,
            record_digest=digest,
            payload=payload,
        )
        journal.record_error_termination(record)

    def _ws3a_emit_refusal(
        self,
        events: list[RuntimeTraceEvent],
        state: RuntimeState,
        stage_id: str,
        error: CanonicalError,
        *,
        context: PersonaRuntimeContext,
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
        # WS-7 M1 (DP-3): policy-coded refusals additionally carry a
        # governance-evidence refusal record. Non-policy refusals (binding
        # shape errors etc.) are not governance decisions and stay
        # evidence-unchanged. Enforcement semantics are unchanged.
        if str(error.get("code")).startswith("runtime.policy."):
            self._ws7_record_governance_evidence(
                context,
                decision="refused",
                enforcement_point="runtime_admission",
                subject_id=str(getattr(context, "persona_id", "") or "") or None,
                resource_id=reference or None,
                stage_id=stage_id,
                invocation_id=str(invocation_index),
                execution_disposition="not_dispatched",
            )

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
            elif isinstance(current, (list, tuple)) and WS6C_SEQUENCE_INDEX_RE.fullmatch(
                segment
            ):
                # WS6-C M3 (D-8): zero-based sequence indexing for
                # alias-indexed member-output references. Out-of-range
                # indexes resolve to None and fail loudly at the existing
                # WS-3 unresolved-path boundary; strings, bytes and
                # bytearrays are never indexable; non-numeric segments
                # against a sequence resolve to None (no silent fallback).
                _index = int(segment)
                current = current[_index] if 0 <= _index < len(current) else None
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
