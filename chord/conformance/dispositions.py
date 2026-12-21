"""WS-1 semantic-disposition register (EBC-1, commission §7 B6).

Every executable construct reachable from a Chord composition is classified
against the WS-1 runtime with one of three fates:

- ``CONSUMED`` — the construct's authored semantics reach execution on the
  canonical bootstrap pathway (``chord_to_scena`` → materialisation →
  ``build_runtime_context`` → ``ExecutablePlanBuilder`` → ``DefaultRuntimeLoop``
  / ``DefaultStageExecutor``).
- ``DEFERRED-AUTHORISED`` — the construct is carried but not executed in WS-1
  under a recorded authority destination (a later workstream or a separately
  authorised mechanism); its carriage must not be silently lost.
- ``REJECTED-LOUD`` — executing the stage/construct would silently discard
  authored semantics, so the runtime fails loudly with a stable diagnostic
  token; the construct is never silently skipped.

An executable construct absent from this register is a conformance failure
(commission gate WS1-A: "no silent executable-semantic loss within WS-1 scope").

Provenance conventions:

- ``origin_fate`` — the construct's pre-WS-1 fate per the accepted semantic
  realisation audit
  (``AUTHORITY-CHORAIS-MVP-ER-WS1-SEMANTIC-REALISATION-AUDIT-01``,
  ``AUDIT-PACKAGE.md`` §2.2 D1 matrix, four-fate vocabulary CONSUMED /
  CARRIED-NOT-CONSUMED / SILENTLY-DISCARDED / LOUD, citations at HEAD
  ``5ddbb88c``).  Constructs the audit recorded as structural findings rather
  than fates carry ``NOT-CLASSIFIED (structural finding)``.
- ``evidence`` — audit section / authority instrument / readiness-package
  references backing the disposition.
- ``ws1_change`` — the authorised WS-1 change (readiness package D6 area or
  commission Class-B area) that produced the disposition, where applicable.
- ``diagnostic_token`` — for REJECTED-LOUD entries, the stable code or message
  fragment emitted by the runtime; verifiable in repository source.

Construct-id scheme:

- ``effective_ir.<field>`` — fields of ``chord.ir.effective_builder.ScenaEffectiveIR``
- ``stage_ir.<field>`` — fields of ``chord.ir.effective_builder.StageIR``
- ``stage_anchor.<kind>`` — ``scenaTypeAnchor`` alternatives in ``chord/grammar/Chord.g4``
  (``tool|persona|cluster|memory|custom``)
- ``stage_kind.<kind>`` — executor dispatch kinds (``stage_executor.py`` §_execute_stage)
- ``value_ir.<Type>`` — value-IR dataclasses in ``chord/ir/types.py``
- ``invocation.kind.<kind>`` — ``InvocationIR.kind`` vocabulary (``chord/ir/types.py``)
- ``invocation_arg.*`` / ``engine.*`` / ``validation.*`` / ``probe.*`` — argument,
  structural and acceptance-scope entries
"""

from __future__ import annotations

from dataclasses import dataclass

CONFORMANCE_FATES = ("CONSUMED", "DEFERRED-AUTHORISED", "REJECTED-LOUD")


@dataclass(frozen=True, slots=True)
class Disposition:
    """Recorded disposition of one executable construct for the WS-1 runtime."""

    construct_id: str
    summary: str
    fate: str
    origin_fate: str
    evidence: tuple[str, ...] = ()
    destination: str | None = None
    diagnostic_token: str | None = None
    ws1_change: str | None = None


# Diagnostic tokens used by REJECTED-LOUD entries.  Each must be findable in
# repository source (the conformance test walks chorais/ and chord/ for it).
_TOKEN_WITH_BLOCKS = "scena.materialisation.unsupported_with_blocks"
_TOKEN_BARRIER = "scena.materialisation.unsupported_barrier_qualifier"
_TOKEN_STAGE_TYPE = "runtime.stage.unsupported_stage_type"
_TOKEN_INVOCATIONS = "runtime.stage.invocations_unexecuted"
_TOKEN_HEREDOC = "Heredoc IR with unresolved interpolations"

_E_AUDIT = "AUDIT-PACKAGE.md §2.2 D1 matrix"
_E_AUDIT_L2 = "AUDIT-PACKAGE.md §2.2 (L2 intra-stage routing loss)"
_E_AUDIT_L344 = "AUDIT-PACKAGE.md line 344 (scheduling RETAIN WITH LIMITATION, REALISE WS-4)"
_E_RAT_D2 = "AUTHORITY-CHORAIS-MVP-ER-01-CONSOLIDATED-RATIFICATION-01 (G-14 Option A′ + D)"
_E_RAT_D4 = "AUTHORITY-CHORAIS-MVP-ER-01-CONSOLIDATED-RATIFICATION-01 (EBC-1)"
_E_READ_D6 = "READINESS-PACKAGE.md D6 semantic-fidelity schedule"
_E_WS4_DET = "AUTHORITY-CHORAIS-MVP-ER-01-WS4-STRATEGY-SEMANTICS-DETERMINATION-01 (closed-vocabulary admission; zero grammar/parser/AST/EffectiveIR changes)"
_E_WS4_COM = "AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01 addendum WS4-A (WS4-PC-3 EffectiveIR priority; WS4-H language fidelity)"
_E_WS4_LADMIT = "WS-4 L-ADMIT: closed-vocabulary scheduling carriage in chorais/scena/ast.py from_effective_ir; runtime is the single loud validator (parse_strategy / resolve_join_deadlines)"

DISPOSITIONS: dict[str, Disposition] = {}


def _add(
    construct_id: str,
    summary: str,
    fate: str,
    origin_fate: str,
    *,
    evidence: tuple[str, ...] = (),
    destination: str | None = None,
    diagnostic_token: str | None = None,
    ws1_change: str | None = None,
) -> None:
    if construct_id in DISPOSITIONS:
        raise ValueError(f"duplicate construct_id in disposition register: {construct_id}")
    DISPOSITIONS[construct_id] = Disposition(
        construct_id=construct_id,
        summary=summary,
        fate=fate,
        origin_fate=origin_fate,
        evidence=evidence,
        destination=destination,
        diagnostic_token=diagnostic_token,
        ws1_change=ws1_change,
    )


# ---------------------------------------------------------------------------
# effective_ir.* — chord.ir.effective_builder.ScenaEffectiveIR fields
# ---------------------------------------------------------------------------

_EF = "effective_ir."
_E_L1 = "AUDIT-PACKAGE.md §2.2 (L1 field discard at materialisation)"

_add(_EF + "name", "Scena name reaches materialisation and the runtime plan.", "CONSUMED", "CONSUMED", evidence=(_E_AUDIT, "ast.py:218–371"))
_add(_EF + "version", "Scena version reaches materialisation.", "CONSUMED", "CONSUMED", evidence=(_E_AUDIT, "ast.py:218–371"))
_add(_EF + "extends", "Scena inheritance root reaches materialisation.", "CONSUMED", "CONSUMED", evidence=(_E_AUDIT, "ast.py:218–371"))
_add(_EF + "origins", "Scena origin provenance reaches materialisation.", "CONSUMED", "CONSUMED", evidence=(_E_AUDIT, "ast.py:218–371"))
_add(
    _EF + "resources",
    "Scena resources block: carried to metadata; no WS-1 enforcement consumer.",
    "DEFERRED-AUTHORISED",
    "SILENTLY-DISCARDED",
    evidence=(_E_AUDIT, "A8 resources row"),
    destination="capability-governance workstream (post WS-1)",
)
_add(
    _EF + "providers",
    "Scena providers block: materialised into runtime metadata and validated "
    "against authored provider references (4b); runtime registries consume it.",
    "CONSUMED",
    "SILENTLY-DISCARDED",
    evidence=(_E_AUDIT, "A4 providers row", _E_READ_D6 + " areas 1b/4b"),
    ws1_change="1b (providers/memory metadata carriage) + 4b (provider-reference validation)",
)
_add(
    _EF + "memory",
    "Scena memory block: materialised into runtime metadata memory scopes.",
    "CONSUMED",
    "SILENTLY-DISCARDED",
    evidence=(_E_AUDIT, "A6 memory block row", _E_READ_D6 + " area 1b"),
    ws1_change="1b (providers/memory metadata carriage)",
)
_add(
    _EF + "safety",
    "Scena safety block: carried to metadata; no WS-1 enforcement consumer.",
    "DEFERRED-AUTHORISED",
    "SILENTLY-DISCARDED",
    evidence=(_E_AUDIT, "A8 safety row", _E_L1),
    destination="capability-governance workstream (post WS-1)",
)
_add(
    _EF + "ingress",
    "Scena ingress block: carried to metadata; no WS-1 enforcement consumer.",
    "DEFERRED-AUTHORISED",
    "SILENTLY-DISCARDED",
    evidence=(_E_AUDIT, "A8 ingress row", _E_L1),
    destination="capability-governance workstream (post WS-1)",
)
_add(
    _EF + "allow",
    "Scena allow block: carried to metadata; no WS-1 enforcement consumer.",
    "DEFERRED-AUTHORISED",
    "SILENTLY-DISCARDED",
    evidence=(_E_AUDIT, "A8 allow row", _E_L1),
    destination="capability-governance workstream (post WS-1)",
)
_add(
    _EF + "deny",
    "Scena deny block: carried to metadata; no WS-1 enforcement consumer.",
    "DEFERRED-AUTHORISED",
    "SILENTLY-DISCARDED",
    evidence=(_E_AUDIT, "A8 deny row", _E_L1),
    destination="capability-governance workstream (post WS-1)",
)
_add(
    _EF + "registry",
    "Registry overlays: overlay values carried to metadata; no enforcement "
    "consumer on the bootstrap path in WS-1.",
    "DEFERRED-AUTHORISED",
    "CARRIED-NOT-CONSUMED",
    evidence=(_E_AUDIT, "A7 profile/posture row", "ast.py:333–339"),
    destination="capability-governance workstream (post WS-1)",
)
_add(_EF + "run", "run{chorus} chain consumed as execution structure.", "CONSUMED", "CONSUMED", evidence=(_E_AUDIT, "A3 entry_stage/run row"))
_add(_EF + "stages", "Stage sequence reaches materialisation and the runtime plan.", "CONSUMED", "CONSUMED", evidence=(_E_AUDIT, "ast.py:218–371, 236–250"))
_add(
    _EF + "entry_stage",
    "Authored entry stage seeded into runtime metadata on non-default authored "
    "values (1d). Recorded limitation: an authored entry_stage naming the stage "
    "the builder would infer by default is indistinguishable from inference and "
    "is not seeded.",
    "CONSUMED",
    "SILENTLY-DISCARDED",
    evidence=(_E_AUDIT, "A3 entry_stage row", _E_READ_D6 + " area 1d"),
    ws1_change="1d (entry-stage metadata seeding; builder.py:874–875 inference unchanged)",
)
_add(
    _EF + "uses",
    "Expansion uses: empty ExpansionAST stubs; runtime reads expansions from "
    "metadata fields only. No WS-1 execution consumer.",
    "DEFERRED-AUTHORISED",
    "CARRIED-NOT-CONSUMED",
    evidence=(_E_AUDIT, "A8 expansion uses row", "ast.py:341–348"),
    destination="expansion workstream (post WS-1)",
)
_add(
    _EF + "artifact_graph",
    "Artifact graph: no WS-1 execution consumer on the bootstrap path.",
    "DEFERRED-AUTHORISED",
    "SILENTLY-DISCARDED",
    evidence=(_E_AUDIT, _E_L1),
    destination="artifact workstream (post WS-1)",
)
_add(_EF + "metadata", "Scena metadata map consumed (runtime registries source from metadata).", "CONSUMED", "CONSUMED", evidence=(_E_AUDIT, "context_builder.py:195–198"))
_add(
    _EF + "governance_envelope",
    "Scena governance envelope: carried to metadata; enforcement matrices are "
    "runtime-policy-fed, not Chord-fed, in WS-1.",
    "DEFERRED-AUTHORISED",
    "SILENTLY-DISCARDED",
    evidence=(_E_AUDIT, "A7 governance envelope row", _E_L1),
    destination="governance-envelope workstream (post WS-1)",
)
_add(_EF + "merge_report", "Inheritance merge report reaches materialisation (structure/provenance).", "CONSUMED", "CONSUMED", evidence=(_E_AUDIT, "ast.py:218–371"))
_add(_EF + "conflicts", "Inheritance conflict record reaches materialisation (structure/provenance).", "CONSUMED", "CONSUMED", evidence=(_E_AUDIT, "ast.py:218–371"))
_add(_EF + "inheritance_traces", "Inheritance traces reach materialisation (structure/provenance).", "CONSUMED", "CONSUMED", evidence=(_E_AUDIT, "ast.py:218–371"))
_add(
    _EF + "stage_order",
    "Explicit stage order: consumed where it agrees with the sequential plan; "
    "no separate WS-1 enforcement consumer.",
    "DEFERRED-AUTHORISED",
    "SILENTLY-DISCARDED",
    evidence=(_E_AUDIT, _E_L1),
    destination="scheduling workstream WS-4",
)
_add(
    _EF + "concurrency_determinism",
    "Concurrency determinism declaration: sole projection record only "
    "(scena_provenance.py:91–97); no WS-1 enforcement consumer.",
    "DEFERRED-AUTHORISED",
    "SILENTLY-DISCARDED",
    evidence=(_E_AUDIT, "A7 replay row", "chord/lowering/scena_provenance.py:79–98"),
    destination="scheduling workstream WS-4",
)
_add(
    _EF + "replay_metadata",
    "Scena replay metadata: sole projection record only "
    "(scena_provenance.py:91–97); no WS-1 enforcement consumer.",
    "DEFERRED-AUTHORISED",
    "SILENTLY-DISCARDED",
    evidence=(_E_AUDIT, "A7 replay row", "chord/lowering/scena_provenance.py:79–98"),
    destination="replay workstream (post WS-1)",
)

# ---------------------------------------------------------------------------
# stage_ir.* — chord.ir.effective_builder.StageIR fields
# ---------------------------------------------------------------------------

_ST = "stage_ir."
_ST_CONSUMED = (_E_AUDIT, "ast.py:236–250 (materialisation hop)")
_E_QUALIFIER = (
    _E_AUDIT,
    "A5 scheduling rows",
    _E_AUDIT_L2,
    _E_AUDIT_L344,
    _E_READ_D6 + " area 6b (Locus B)",
)
_ST_WS1 = "6b (Locus B scheduling-qualifier loud diagnostics; audit line 344 sanction)"
_ST_WS4_CONSUMED = (
    _E_AUDIT,
    "A5 scheduling rows",
    _E_AUDIT_L344,
    _E_WS4_DET,
    _E_WS4_COM,
    _E_WS4_LADMIT,
)

_add(_ST + "id", "Stage identifier consumed by materialisation and the plan builder.", "CONSUMED", "CONSUMED", evidence=_ST_CONSUMED)
_add(_ST + "name", "Stage name consumed by materialisation and the plan builder.", "CONSUMED", "CONSUMED", evidence=_ST_CONSUMED)
_add(
    _ST + "invocations",
    "Authored invocation rows (kind/target/typed arguments/provider_id) carried "
    "into stage config and consumed by the tool-stage executor (3a/5a).",
    "CONSUMED",
    "CARRIED-NOT-CONSUMED",
    evidence=(_E_AUDIT, "A4 invocation args row (zero consumers at HEAD 5ddbb88c)", _E_READ_D6 + " areas 3a/5a"),
    ws1_change="3a/5a (tool-stage consumes config['invocations']; binding precedence {**authored, **resolved})",
)
_add(_ST + "transitions", "Stage transitions consumed as the plan transition graph.", "CONSUMED", "CONSUMED", evidence=(_E_AUDIT, "A3 transitions row"))
_add(
    _ST + "governance",
    "Stage @ident governance: carried as stage metadata only; no enforcement "
    "consumer in WS-1.",
    "DEFERRED-AUTHORISED",
    "CARRIED-NOT-CONSUMED",
    evidence=(_E_AUDIT, "A3 stage governance row", "ast.py:298–302"),
    destination="governance-envelope workstream (post WS-1)",
)
_add(_ST + "source_order", "Stage source order consumed for plan ordering.", "CONSUMED", "CONSUMED", evidence=_ST_CONSUMED)
_add(_ST + "implicit_next", "Implicit next-stage linkage consumed by plan building.", "CONSUMED", "CONSUMED", evidence=_ST_CONSUMED)
_add(_ST + "original_transitions_count", "Authored transition count consumed as plan provenance.", "CONSUMED", "CONSUMED", evidence=_ST_CONSUMED)
_add(_ST + "implicit_when_true", "Implicit when-true linkage consumed by plan building.", "CONSUMED", "CONSUMED", evidence=_ST_CONSUMED)
_add(_ST + "implicit_error_fallback", "Implicit error fallback linkage consumed by plan building.", "CONSUMED", "CONSUMED", evidence=_ST_CONSUMED)
_add(_ST + "implicit_self_loop", "Implicit self-loop linkage consumed by plan building.", "CONSUMED", "CONSUMED", evidence=_ST_CONSUMED)
_add(
    _ST + "parallel_mode",
    ">parallel qualifier: carried as stage config execution_parallel (WS-4 "
    "L-ADMIT); the runtime consumes it as the Level-S parallel marker, with "
    "the Level-B parallel_invocations block taking precedence when parallel "
    "actions are also authored.",
    "CONSUMED",
    "SILENTLY-DISCARDED",
    evidence=_ST_WS4_CONSUMED,
    ws1_change=_ST_WS1 + " → WS-4 admission (loud refusal retired for the admitted set)",
)
_add(
    _ST + "parallel_actions",
    "Parallel action fan-out: carried as stage config parallel_invocations "
    "rows (WS-4 L-ADMIT); consumed by the runtime Level-B parallel block "
    "(concurrent execution, isolated contexts, attributable results).",
    "CONSUMED",
    "SILENTLY-DISCARDED",
    evidence=_ST_WS4_CONSUMED,
    ws1_change=_ST_WS1 + " → WS-4 admission",
)
_add(
    _ST + "wait_for",
    ">wait qualifier: carried as stage config wait_for (WS-4 L-ADMIT); the "
    "runtime consumes it for join-locus detection and named join semantics "
    "(ghost wait targets fail loudly: scena.materialisation.wait_target_not_parallel).",
    "CONSUMED",
    "SILENTLY-DISCARDED",
    evidence=_ST_WS4_CONSUMED,
    ws1_change=_ST_WS1 + " → WS-4 admission",
)
_add(
    _ST + "aggregate_mode",
    ">aggregate qualifier: carried as stage config aggregate_mode (WS-4 "
    "L-ADMIT); the runtime consumes it for aggregate join semantics with "
    "strategy-driven completion.",
    "CONSUMED",
    "SILENTLY-DISCARDED",
    evidence=_ST_WS4_CONSUMED,
    ws1_change=_ST_WS1 + " → WS-4 admission",
)
_add(
    _ST + "with_blocks",
    "Persona-scoped with-blocks are carried into stage config by the "
    "materialisation hop and consumed by the LE-M3 runtime: tool-kind stages "
    "with roster-bearing targets execute the invocation body per authorised "
    "persona. The loud gate is graduated per LE-M3 commission §16 but remains "
    "in force with the same code for unsupported forms: non-tool stage kinds "
    "and roster-less/unresolvable targets still fail loudly "
    "(scena.materialisation.unsupported_with_blocks).",
    "CONSUMED",
    "SILENTLY-DISCARDED",
    evidence=(
        _E_AUDIT,
        _E_AUDIT_L2,
        "G.4 aggregate with-blocks (builder.py:1627)",
        _E_READ_D6 + " area 6b companion (Locus B)",
        "AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M3-BOUNDED-ITERATION-AND-WITH-REALISATION-IMPLEMENTATION-COMMISSION-01 §16 (with-materialisation graduation)",
    ),
    diagnostic_token=_TOKEN_WITH_BLOCKS,
    ws1_change="6b companion at Locus B (with-block loudness; as-blocks need no check — flattened into invocations at builder.py:1085–1102); graduated to runtime consumption under WS-LE LE-M3, loud gate retained for unsupported forms",
)
_add(
    _ST + "foreach_blocks",
    "Bounded for-each iteration blocks are carried into stage config by the "
    "materialisation hop and consumed by the LE-M3 runtime pre-pass: the "
    "runtime resolves the finite input collection, binds the immutable "
    "current item per ordinal, executes the body per iteration with "
    "per-iteration governance admission and journaled evidence. Non-iterable "
    "collections, missing bindings, ceiling overflow and publication conflicts "
    "fail loudly with canonical foreach.* error codes.",
    "CONSUMED",
    "NOT-CLASSIFIED (structural finding)",
    evidence=(
        "AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M3-BOUNDED-ITERATION-AND-WITH-REALISATION-IMPLEMENTATION-COMMISSION-01 §11 (for each language contract), §13 (shared execution architecture)",
        _E_WS4_LADMIT,
    ),
    ws1_change="Post-WS-1 additive register entry (WS-LE LE-M3 bounded iteration carriage; no WS-1-era audit classification existed)",
)
_add(_ST + "origin", "Stage origin provenance consumed by materialisation.", "CONSUMED", "CONSUMED", evidence=_ST_CONSUMED)
_add(
    _ST + "timeout_ms",
    ">timeout qualifier: carried as stage config timeout_ms (WS-4 L-ADMIT); "
    "the runtime is the single loud validator (resolve_join_deadlines raises "
    "runtime.join.invalid_timeout_ms), so authored values pass through "
    "unvalidated at materialisation.",
    "CONSUMED",
    "SILENTLY-DISCARDED",
    evidence=_ST_WS4_CONSUMED,
    ws1_change=_ST_WS1 + " → WS-4 admission (pass-through validation posture)",
)
_add(
    _ST + "timeout_mode",
    ">timeout mode (continue/partial/freeze): carried as stage config "
    "timeout_mode (WS-4 L-ADMIT); the runtime is the single loud validator "
    "(resolve_join_deadlines raises runtime.join.invalid_timeout_mode).",
    "CONSUMED",
    "SILENTLY-DISCARDED",
    evidence=_ST_WS4_CONSUMED,
    ws1_change=_ST_WS1 + " → WS-4 admission (pass-through validation posture)",
)
_add(_ST + "seq", "Stage sequence number consumed for canonical plan ordering.", "CONSUMED", "CONSUMED", evidence=_ST_CONSUMED)
_add(_ST + "canonical_order", "Canonical order consumed for plan ordering.", "CONSUMED", "CONSUMED", evidence=_ST_CONSUMED)
_add(_ST + "logical_tick", "Logical tick consumed as plan provenance/determinism evidence.", "CONSUMED", "CONSUMED", evidence=_ST_CONSUMED)
_add(
    _ST + "parallel_strategy",
    ">parallel strategy qualifier: carried as stage config parallel_strategy "
    "(WS-4 L-ADMIT); the runtime is the single loud validator (parse_strategy "
    "raises scena.materialisation.unknown_parallel_strategy / "
    ".malformed_parallel_strategy over the admitted vocabulary {all, first, "
    "any, named} + quorum_<n>).",
    "CONSUMED",
    "SILENTLY-DISCARDED",
    evidence=_ST_WS4_CONSUMED,
    ws1_change=_ST_WS1 + " → WS-4 admission (pass-through validation posture)",
)
_add(
    _ST + "deterministic",
    ">deterministic qualifier: carried as stage config deterministic (WS-4 "
    "L-ADMIT); consumed by the runtime join evidence path "
    "(deterministic_asserted) and deterministic join selection.",
    "CONSUMED",
    "SILENTLY-DISCARDED",
    evidence=_ST_WS4_CONSUMED,
    ws1_change=_ST_WS1 + " → WS-4 admission",
)
_add(
    _ST + "barrier_stages",
    ">barrier qualifier: barrier synchronisation semantics have no runtime "
    "consumer in the admitted WS-4 realisation scope; barrier-bearing stages "
    "fail loudly at materialisation instead of executing without the "
    "barrier (WS-4 L-ADMIT closed-vocabulary admission: barrier excluded).",
    "REJECTED-LOUD",
    "SILENTLY-DISCARDED",
    evidence=(_E_AUDIT, _E_AUDIT_L344, _E_WS4_DET, _E_WS4_COM, _E_WS4_LADMIT),
    diagnostic_token=_TOKEN_BARRIER,
    ws1_change=_ST_WS1 + " → WS-4 admission (barrier remains REJECTED-LOUD)",
)
_add(
    _ST + "dependency_edges",
    "Dependency edges are derived exclusively from wait_for + barrier_stages "
    "(builder.py:1199–1213). With WS-4 admission, wait_for-derived edges are "
    "consumed through the wait_for join pathway; barrier-derived edges remain "
    "loud via the barrier_stages REJECTED-LOUD disposition (no silent drop).",
    "CONSUMED",
    "SILENTLY-DISCARDED",
    evidence=(_E_AUDIT, _E_AUDIT_L2, _E_READ_D6 + " area 6b (linkage note)", _E_WS4_DET, _E_WS4_LADMIT),
    ws1_change=_ST_WS1 + " → WS-4 admission (barrier-derived edges remain loud via barrier_stages)",
)
_add(
    _ST + "replay_metadata",
    "Stage replay metadata: sole projection record only "
    "(scena_provenance.py:91–97); no WS-1 enforcement consumer.",
    "DEFERRED-AUTHORISED",
    "SILENTLY-DISCARDED",
    evidence=(_E_AUDIT, "A7 replay row", "chord/lowering/scena_provenance.py:79–98"),
    destination="replay workstream (post WS-1)",
)
_add(_ST + "stage_type", "Explicit stage type (from the typed anchor) consumed by executor dispatch.", "CONSUMED", "CONSUMED", evidence=(_E_AUDIT, "ast.py J.3 stage-kind note"))
_add(
    _ST + "member_resolution_table",
    "WS6-C PPRST (persistent predicate-ready resolution symbol table): per-stage "
    "immutable resolution contract keyed by the authoritative WS-3 member "
    "reference (authored alias or legacy positional key); exactly one "
    "authored-exact-reference candidate per symbol (authored_exact_ref@1, "
    "dormant selection policy); no general CSP execution, no predicate "
    "evaluation, no Registry modification, no silent canonical fallback. The "
    "runtime consumes the derived per-row logical-member-ID carriage "
    "(AUTHORED_PERSONA_MEMBER_ID_CARRIAGE_KEY) for stable identity, alias "
    "binding, output attribution and EMR/replay identity.",
    "CONSUMED",
    "SILENTLY-DISCARDED (field introduced post WS-1 by WS6-C)",
    evidence=(
        _E_AUDIT,
        "chord/ir/effective_builder.py:3418–3440 (_build_member_resolution_table)",
        "chord/ir/effective_builder.py:3647–3662 (table build + symbol resolution)",
        "chord/ir/effective_builder.py:208 (AUTHORED_PERSONA_MEMBER_ID_CARRIAGE_KEY)",
        "chorais/runtime/stage_executor.py:832 (member-ID carriage consumption)",
    ),
    ws1_change=_ST_WS1 + " → WS6-C PPRST identity carriage (WS6C certified "
    "implementation commission §4.1/§9; M2 accepted design, ws6c-member-registry:1.0)",
)
_add(
    _ST + "binding_decls",
    "WS6-D D2-L3 immutable lexical ``let`` bindings declared in the stage "
    "body, in source order (stage-kind lexical scope). Lowered additively by "
    "the IR builder (fail-closed static contract: duplicate declarations, "
    "reserved-root collisions, invalid forward references and lexical index "
    "segments rejected with machine-readable codes), validated by the same "
    "semantics in the IR validator, deep-copied into the effective stage in "
    "(source_order, name) order, and evaluated by the typed scalar expression "
    "evaluator through the single WS-3 resolver chain BEFORE any invocation "
    "row; binding_resolved/binding_refused evidence events propagate on both "
    "the success and error stage paths. Bindings are immutable within their "
    "scope; no arithmetic, no mutation, no second resolver and no second "
    "scheduler are authorised (COMMISSION-02 §5/§8).",
    "CONSUMED",
    "SILENTLY-DISCARDED (field introduced post WS-1 by WS6-D D2-L3)",
    evidence=(
        _E_AUDIT,
        "chord/ir/builder.py:1075–1080, 1224 (_build_stage_bindings lowering)",
        "chord/ir/builder.py:3669+ (_build_stage_binding_decls fail-closed static contract)",
        "chord/ir/validator.py:2047+ (_validate_stage_binding_decls mirror semantics)",
        "chord/ir/effective_builder.py:3719–3726 (deep-copy carriage)",
        "chorais/runtime/expression_evaluator.py:390+ (evaluate_binding_declaration)",
        "chorais/runtime/stage_executor.py (binding_resolved/binding_refused evidence on success and error paths)",
    ),
    ws1_change=_ST_WS1 + " → WS6-D D2-L3 immutable lexical binding carriage "
    "(AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D2-CONSOLIDATED-LANGUAGE-IMPLEMENTATION-AND-PARSER-REGENERATION-COMMISSION-02 "
    "§5.3/§8; L3 acceptance matrix F-L3-01..F-L3-48)",
)
_add(
    _ST + "if_statements",
    "WS6-D D2-L4 deterministic conditional execution (``if`` / ``else``) "
    "declared in the stage body, in source order. Lowered additively by the "
    "IR builder (fail-closed static contract: condition operands must be "
    "typed scalar literals, resolved references or authorised comparison/" 
    "Boolean expressions with finite numeric values; branch statements are "
    "restricted to bindings, invocations and nested conditionals; invalid "
    "shapes rejected with machine-readable codes), validated by the same "
    "semantics in the IR validator, deep-copied into the effective stage, "
    "and evaluated by the typed scalar expression evaluator through the "
    "single WS-3 resolver chain in a conditional pre-pass immediately after "
    "stage bindings and BEFORE any invocation row. Only Boolean condition "
    "values are admissible (no implicit truthiness for 0, 0.0, \"\" or "
    "null); exactly one branch executes; unselected branches are never "
    "walked and make zero provider calls; branch-local bindings are "
    "evaluated in a child branch scope and never leak; branch rows execute "
    "after direct invocation rows preserving existing sequential ordering; "
    "non-tool stages fail closed on conditional rows. No arithmetic, no "
    "mutable assignment, no computed indexing, no second resolver and no "
    "second scheduler are authorised (COMMISSION-02 §5/§9–§11).",
    "CONSUMED",
    "SILENTLY-DISCARDED (field introduced post WS-1 by WS6-D D2-L4)",
    evidence=(
        _E_AUDIT,
        "chord/ir/builder.py (_build_stage_conditionals/_build_conditional lowering)",
        "chord/ir/builder.py (_validate_condition_operand_dict/_classify_conditional_references fail-closed static contract)",
        "chord/ir/validator.py (_validate_stage_if_statements mirror semantics)",
        "chord/ir/effective_builder.py (deep-copy carriage)",
        "chorais/runtime/expression_evaluator.py (evaluate_expression_operand typed scalar evaluation)",
        "chorais/runtime/stage_executor.py (conditional pre-pass, Boolean-only gate, branch-row carriage, binding_resolved/binding_refused evidence)",
    ),
    ws1_change=_ST_WS1 + " → WS6-D D2-L4 deterministic conditional execution "
    "carriage (AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D2-CONSOLIDATED-LANGUAGE-IMPLEMENTATION-AND-PARSER-REGENERATION-COMMISSION-02 "
    "§5/§9–§11; L4 acceptance fixtures F-C01..F-C32)",
)

# ---------------------------------------------------------------------------
# stage_anchor.* — chord/grammar/Chord.g4 scenaTypeAnchor alternatives
# ---------------------------------------------------------------------------

_AN = "stage_anchor."
_add(
    _AN + "tool",
    "Tool-anchored stage executes through the tool-stage executor with authored "
    "invocation rows (3a/5a).",
    "CONSUMED",
    "CONSUMED only when authored (no shipped example at HEAD 5ddbb88c)",
    evidence=(_E_AUDIT, "A4 tool-kind row", _E_READ_D6 + " areas 3a/5a"),
    ws1_change="3a/5a (invocation carriage) + 3b-companion (mixed-row loud gate)",
)
_add(
    _AN + "custom",
    "Custom-anchored (unanchored) stages are walked declaratively; invocation-"
    "bearing custom stages fail loudly (3b) instead of silently succeeding.",
    "CONSUMED",
    "SILENTLY-DISCARDED in effect (walk, not execute)",
    evidence=(_E_AUDIT, "A4 unanchored row", _E_READ_D6 + " area 3b"),
    ws1_change="3b (invocation-bearing custom-stage loud gate)",
)
_add(
    _AN + "persona",
    "Persona-anchored stage: dispatched through the WS5-A persona bridge to "
    "the existing PersonaExecutor with authored identity carriage "
    "(__ws5a_authored_persona__); unsupported persona situations fail loudly "
    "(parallel persona participation remains WS5-B and fails loudly, PA-21).",
    "CONSUMED",
    "LOUD",
    evidence=(
        _E_AUDIT,
        "L3 dispatch row",
        "stage_executor.py:159–181",
        "AUTHORITY-CHORAIS-MVP-ER-01-WS5A-PERSONA-EXECUTION-REALISATION-01 "
        "(Option A bounded delegation; certified-surface disposition "
        "AUTHORITY-CHORAIS-MVP-ER-01-WS5A-CERTIFIED-SURFACE-AND-DREQ1-DISPOSITION-01 §3.3)",
    ),
    ws1_change=_ST_WS1
    + " → WS-5 persona dispatch (WS5-A D2: single-persona dispatch via the "
    "existing PersonaExecutor; pre-WS5-A loud route "
    "runtime.stage.unsupported_stage_type retired for the persona kind only)",
)
_add(
    _AN + "cluster",
    "Cluster-anchored stage: no cluster stage-kind dispatch in WS-1 (cluster "
    "execution/activation remains ungranted); fails loudly at runtime dispatch.",
    "REJECTED-LOUD",
    "LOUD",
    evidence=(_E_AUDIT, "A2 cluster anchor row", "stage_executor.py:159–181"),
    diagnostic_token=_TOKEN_STAGE_TYPE,
)
_add(
    _AN + "memory",
    "Memory-anchored stage: no memory stage-kind dispatch in WS-1; fails loudly "
    "at runtime dispatch.",
    "REJECTED-LOUD",
    "LOUD",
    evidence=(_E_AUDIT, "A6 memory-operation row", "stage_executor.py:159–181"),
    diagnostic_token=_TOKEN_STAGE_TYPE,
)

# ---------------------------------------------------------------------------
# stage_kind.* — DefaultStageExecutor dispatch kinds (stage_executor.py)
# ---------------------------------------------------------------------------

_KD = "stage_kind."
_E_DISPATCH = ("AUDIT-PACKAGE.md §2.2 (L3 dispatch)", "stage_executor.py:159–181")
_add(_KD + "prompt", "Prompt stage dispatched to the model invocation pathway.", "CONSUMED", "CONSUMED", evidence=_E_DISPATCH)
_add(_KD + "tool", "Tool stage dispatched to the tool executor with authored invocation rows (3a/5a).", "CONSUMED", "CONSUMED", evidence=(_E_DISPATCH, _E_READ_D6 + " areas 3a/5a"), ws1_change="3a/5a")
_add(_KD + "decision", "Decision stage dispatched to predicate evaluation and routing.", "CONSUMED", "CONSUMED", evidence=_E_DISPATCH)
_add(_KD + "composite", "Composite stage dispatched to the composite executor.", "CONSUMED", "CONSUMED", evidence=_E_DISPATCH)
_add(_KD + "terminal", "Terminal stage dispatched to output binding resolution.", "CONSUMED", "CONSUMED", evidence=_E_DISPATCH)
_add(_KD + "error", "Error stage dispatched for error routing.", "CONSUMED", "CONSUMED", evidence=_E_DISPATCH)
_add(
    _KD + "custom",
    "Custom stage walked declaratively; invocation-bearing custom stages fail "
    "loudly (3b) rather than silently succeeding.",
    "CONSUMED",
    "SILENTLY-DISCARDED in effect (walk, not execute)",
    evidence=(_E_DISPATCH, _E_READ_D6 + " area 3b"),
    ws1_change="3b (invocation-bearing custom-stage loud gate)",
)

# ---------------------------------------------------------------------------
# value_ir.* — chord/ir/types.py value dataclasses
# ---------------------------------------------------------------------------

_VL = "value_ir."
_E_A6 = (_E_AUDIT, "A6 data & memory rows")
_add(_VL + "ScalarIR", "Scalar values materialise to runtime configuration values.", "CONSUMED", "CONSUMED", evidence=_E_A6)
_add(_VL + "StringIR", "String values materialise to runtime configuration values.", "CONSUMED", "CONSUMED", evidence=_E_A6)
_add(_VL + "NumberIR", "Number values materialise to runtime configuration values.", "CONSUMED", "CONSUMED", evidence=_E_A6)
_add(_VL + "BooleanIR", "Boolean values materialise to runtime configuration values.", "CONSUMED", "CONSUMED", evidence=_E_A6)
_add(_VL + "NullIR", "Null values materialise to runtime configuration values.", "CONSUMED", "CONSUMED", evidence=_E_A6)
_add(_VL + "ListIR", "List values materialise to runtime configuration values.", "CONSUMED", "CONSUMED", evidence=_E_A6)
_add(_VL + "MapIR", "Map values materialise to runtime configuration values.", "CONSUMED", "CONSUMED", evidence=_E_A6)
_add(
    _VL + "InterpolatedStringIR",
    "Interpolated strings: resolved values are consumed; unresolved references "
    "serialise to the authored ${dotted.path} form (2a) preserving the accepted "
    "X.10 query pathway. Raw-IR-object leak risk corrected at materialisation.",
    "CONSUMED",
    "CARRIED-NOT-CONSUMED with raw-IR leak risk",
    evidence=(_E_A6, "Unresolved InterpolatedStringIR/HeredocIR row", _E_READ_D6 + " area 2a"),
    ws1_change="2a (interpolation serialisation to authored ${path} form)",
)
_add(_VL + "InterpolationIR", "Resolved interpolations consumed; unknown references fail loudly.", "CONSUMED", "CONSUMED", evidence=(_E_A6, "${ref} interpolation resolved row", "effective_builder.py:1630–1667"))
_add(_VL + "ReferenceIR", "Resolved references consumed; unknown references fail loudly.", "CONSUMED", "CONSUMED", evidence=(_E_A6, "${ref} interpolation resolved row", "effective_builder.py:1630–1667"))
_add(
    _VL + "HeredocIR",
    "Raw heredocs (no interpolations) are faithful literals and materialise "
    "their content.",
    "CONSUMED",
    "CARRIED-NOT-CONSUMED with raw-IR leak risk",
    evidence=(_E_A6, _E_READ_D6 + " area 2a"),
    ws1_change="2a (raw heredoc materialisation)",
)
_add(
    _VL + "HeredocIR.interpolations",
    "Heredocs carrying unresolved interpolations cannot be faithfully "
    "materialised; the raise is a plain ValueError without a stable code "
    "(recorded limitation: token-verified, not code-verified).",
    "REJECTED-LOUD",
    "CARRIED-NOT-CONSUMED",
    evidence=(_E_A6, _E_READ_D6 + " area 2a", "chorais/scena/ast.py:74–77"),
    diagnostic_token=_TOKEN_HEREDOC,
    ws1_change="2a (heredoc-with-interpolations remains loud)",
)
_add(
    _VL + "ExpressionIR",
    "Typed expression carrier (WS6-D D2-L1 grammar): carried through AST/IR "
    "but never constructed on the executable path in D2-L1 — no builder "
    "construction site exists and executable validation fails closed before "
    "expression evaluation (D2-L3 delivers the evaluator).",
    "DEFERRED-AUTHORISED",
    "NOT-CLASSIFIED (structural finding; introduced post WS-1 by WS6-D D2-L1)",
    evidence=(
        "AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D2-CONSOLIDATED-LANGUAGE-IMPLEMENTATION-AND-PARSER-REGENERATION-COMMISSION-02 §6.3 (fail-closed staged implementation)",
        "chord/ir/types.py:137 (ExpressionIR definition; no chord/ir/builder.py construction site)",
    ),
    destination="WS6-D D2-L3 (typed expressions and immutable let)",
)

# ---------------------------------------------------------------------------
# invocation.kind.* — InvocationIR.kind vocabulary (chord/ir/types.py)
# ---------------------------------------------------------------------------

_IV = "invocation.kind."
_E_INV_TOKEN = (
    _E_AUDIT,
    "A4 unanchored row",
    _E_READ_D6 + " areas 3b/3b-companion",
    "stage_executor.py custom-stage and mixed-row loud routes",
)
_add(_IV + "tool", "Tool-kind invocation row consumed by the tool-stage executor (3a/5a).", "CONSUMED", "CARRIED-NOT-CONSUMED (zero consumers at HEAD 5ddbb88c)", evidence=(_E_AUDIT, "A4 invocation args row", _E_READ_D6 + " areas 3a/5a"), ws1_change="3a/5a")
_add(
    _IV + "persona",
    "Persona-kind invocation row: consumed by the WS5-A persona-stage dispatch "
    "(authored identity carriage via __ws5a_authored_persona__); rows inside "
    "tool-anchored stages still fail loudly (mixed-row route retained).",
    "CONSUMED",
    "SILENTLY-DISCARDED in effect",
    evidence=(
        _E_INV_TOKEN,
        "AUTHORITY-CHORAIS-MVP-ER-01-WS5A-PERSONA-EXECUTION-REALISATION-01 (WS5-A D2 dispatch)",
    ),
    diagnostic_token=_TOKEN_INVOCATIONS,
    ws1_change="3b + 3b-companion (mixed-row loud fix) → WS-5 persona dispatch (WS5-A D2)",
)
_add(
    _IV + "cluster",
    "Cluster-kind invocation row: cluster execution excluded from WS-1; rows "
    "inside tool-anchored stages fail loudly (mixed-row route), cluster-anchored "
    "stages fail at dispatch.",
    "REJECTED-LOUD",
    "SILENTLY-DISCARDED in effect",
    evidence=_E_INV_TOKEN,
    diagnostic_token=_TOKEN_INVOCATIONS,
    ws1_change="3b + 3b-companion (mixed-row loud fix)",
)
_add(
    _IV + "memory",
    "Memory-kind invocation row: memory stage-kind dispatch excluded from WS-1; "
    "rows inside tool-anchored stages fail loudly (mixed-row route), "
    "memory-anchored stages fail at dispatch.",
    "REJECTED-LOUD",
    "LOUD at anchor",
    evidence=_E_INV_TOKEN,
    diagnostic_token=_TOKEN_INVOCATIONS,
    ws1_change="3b + 3b-companion (mixed-row loud fix)",
)
_add(
    _IV + "custom",
    "Custom-kind invocation row: never live-executed in WS-1; invocation-bearing "
    "custom stages fail loudly (3b route), rows inside tool-anchored stages fail "
    "loudly (mixed-row route).",
    "REJECTED-LOUD",
    "SILENTLY-DISCARDED in effect",
    evidence=_E_INV_TOKEN,
    diagnostic_token=_TOKEN_INVOCATIONS,
    ws1_change="3b + 3b-companion (mixed-row loud fix)",
)

# ---------------------------------------------------------------------------
# Argument carriage
# ---------------------------------------------------------------------------

_add(
    "invocation_arg.provider_id",
    "Authored provider_id inside invocation arguments is extracted as provider "
    "selection (4a) and validated against the declared registry (4b); the "
    "extraction keys on the literal argument name and is not widened.",
    "CONSUMED",
    "CARRIED-NOT-CONSUMED (plain argument; never extracted)",
    evidence=(_E_AUDIT, "A4 authored provider_id row", _E_READ_D6 + " areas 4a/4b"),
    ws1_change="4a (extraction into invocation payloads) + 4b (provider-reference validation)",
)

# ---------------------------------------------------------------------------
# Structural findings (audit-discovered, off the bootstrap chain)
# ---------------------------------------------------------------------------

_add(
    "engine.expansion.dual",
    "Two expansion engines exist: the bootstrap chain uses "
    "chorais/scena/expansion/; chord/expansion/engine.py + chord/expander.py "
    "are a separate L1/CLI path not on the bootstrap chain (governance written "
    "against the L1 engine does not bind the bootstrap path).",
    "DEFERRED-AUTHORISED",
    "NOT-CLASSIFIED (structural finding)",
    evidence=(_E_AUDIT, "A8 discovered dual expansion engines row", "chord/expander.py", "chorais/scena/expansion/"),
    destination="runtime-consolidation review (G-14 selective consolidation requires separate authority)",
)
_add(
    "validation.validate_minor_offpath",
    "validate_minor (chord/validation/minor_validator.py:468) is not on the "
    "bootstrap path (only ir_validator + test adapter).",
    "DEFERRED-AUTHORISED",
    "NOT-CLASSIFIED (structural finding)",
    evidence=(_E_AUDIT, "A8 discovered validate_minor row", "chord/test_runner/ir_adapter.py:31"),
    destination="validation-consolidation review (post WS-1)",
)

# ---------------------------------------------------------------------------
# Acceptance-scope entries (System Probe matrix)
# ---------------------------------------------------------------------------

_add(
    "probe.sp07_output_propagation",
    "SP-07 output propagation: partially reserved for WS-3 successor; WS-1 "
    "obligation is specification only.",
    "DEFERRED-AUTHORISED",
    "NOT-CLASSIFIED (SP matrix)",
    evidence=("Commission §10 System Probe test matrix (SP-07 partial, WS-3)",),
    destination="WS-3",
)
_add(
    "probe.sp13_parallel_readiness",
    "SP-13 parallel readiness: specify-only in WS-1; realisation belongs to WS-4.",
    "DEFERRED-AUTHORISED",
    "NOT-CLASSIFIED (SP matrix)",
    evidence=("Commission §10 System Probe test matrix (SP-13 specify only)", _E_AUDIT_L344),
    destination="WS-4",
)
_add(
    "probe.sp14_join_semantics",
    "SP-14 join semantics (ALL/ANY/NAMED/QUORUM): specify-only in WS-1; "
    "realisation belongs to WS-4.",
    "DEFERRED-AUTHORISED",
    "NOT-CLASSIFIED (SP matrix)",
    evidence=("Commission §10 System Probe test matrix (SP-14 specify only)", _E_AUDIT_L344),
    destination="WS-4",
)


class ConformanceDispositionError(KeyError):
    """Raised when an executable construct has no recorded disposition.

    Per commission gate WS1-A, an unlisted executable construct is a
    conformance failure: it must be added to ``DISPOSITIONS`` with an
    evidence-backed fate or the construct must not reach the runtime.
    """


def disposition_for(construct_id: str) -> Disposition:
    """Return the disposition for ``construct_id`` or raise conformance failure."""

    try:
        return DISPOSITIONS[construct_id]
    except KeyError:
        raise ConformanceDispositionError(
            f"no recorded WS-1 disposition for executable construct {construct_id!r}; "
            "unlisted constructs are conformance failures (EBC-1: no silent "
            "executable-construct disappearance)"
        ) from None
