# ECOS-B:6 — H.3.4 Invariant Coverage Validation

**Canonical ID:** ECOS-B:6
**Tranche:** ECOS-B — Lowering Pipeline Unification (ACTIVE)
**Programme:** ECOS-ecosystem-expansion
**Date:** 2026-10-19 · **Session:** ECOS-B-OPEN-01
**Mode:** ECOS Evidence-First Governance, Authority Classification, and Lowering Assessment
**Executor:** Current Fugue Executor
**Status:** COMPLETE — READ-ONLY VALIDATION

---

## 0. Commissioning and Constraints

Commissioned by Authority ruling on ECOS-B:5 (decision 11, 2026-10-19):

> "Perform one final validation of H.3.4 invariant coverage before any retirement decision is considered."

Constraints in force for this work unit:

- **Read-only, classification-first:** no code changes, no suite execution, no work-unit creation beyond this record, no ADR amendment.
- **Decision 9:** `chord/lowering/inheritance_sanity.py` remains **RETIRE CANDIDATE only**.
- **Decision 10:** **no retirement authority granted at this time** — this validation informs a future retirement decision; it grants none.
- **Decision 12:** **no archive action authorised.**
- **Decision 13:** no implementation stream authorised beyond the C-2 provenance remainder.
- **Fugue retirement doctrine** (RET-1 precedent, reconfirmed by Authority 2026-10-19): *retire by preservation, not deletion* — Copy → Verify → Archive → Retire, with full directory structure preserved under `archive/retired/` (e.g. `chord/lowering/inheritance_sanity.py` → `archive/retired/chord/lowering/inheritance_sanity.py`). Restated here as a standing reminder, not a recommendation.

## 1. Purpose

ECOS-B:5 classified `chord/lowering/inheritance_sanity.py` RETIRE CANDIDATE and recorded residual risk **U1**: whether any H.3.4 invariant would lose enforcement if the surface were eventually retired. ECOS-B:6 resolves U1 by enumerating the checker's invariant families and determining, per family, whether live enforcement exists elsewhere in the estate.

**Question answered:** *Does any H.3.4 invariant currently depend on `inheritance_sanity.py` for enforcement?*

## 2. Method

Read-only evidence gathering, this session:

- Full re-read of the subject module (397 lines).
- Targeted reads of IR type definitions (`chord/ir/types.py`), the merger (`chord/lowering/scena_merge.py`), builder (`chord/ir/builder.py`), validator taxonomy (`chord/ir/validator.py`), X.5.1 validation passes (`chorais/scena/validation/passes/`), and runtime validation/hydration (`chorais/runtime/validation.py`, `chorais/runtime/hydration.py`).
- Content greps across `**/*.py` for the checker's issue codes, cycle/self-extends terms, and module references.
- Corpus and governance-record greps (`tests/`, `.fugue/history/HITL-3/batch-H/`).

**Nothing was executed.** The test suite was not run; no file outside `.fugue/history/ECOS-ecosystem-expansion/` was created or modified.

## 3. Subject Under Assessment

`chord/lowering/inheritance_sanity.py` self-describes as "Inheritance Sanity Checks and Validators (H.3.4)" (L1-12) and exposes `InheritanceSanityChecker` with three public checks, emitting 19 issue codes:

| Group | Method | Codes (lines) |
|---|---|---|
| ScenaIR chain validity | `check_scena_ir` → `_check_inheritance_chain` | `INHERITANCE_SELF_EXTENDS` (L222-230), `INHERITANCE_UNKNOWN_PARENT` (L233-243), `INHERITANCE_CYCLE_DETECTED` (L245-257), `INHERITANCE_CHAIN_BROKEN` (L261-269) |
| ScenaIR merge completeness | `_check_merge_completeness` | `MERGE_MISSING_REPORT` (L284-293, warning) |
| ScenaIR stage consistency | `_check_stage_consistency` | `STAGE_DUPLICATE_NAME` (L301-313) |
| ScenaIR transition consistency | `_check_transition_consistency` | `TRANSITION_INVALID_SOURCE` / `TRANSITION_INVALID_TARGET` (L333-349) |
| ScenaIR persona binding | `_check_persona_binding` | `PERSONA_INVALID_TYPE` (L351-367; docstring L359: "actual persona validation happens elsewhere") |
| EffectiveIR evidence | `check_effective_ir` | `EFFECTIVE_IR_INVALID_EXTENDS_TYPE` (L86-93), `EFFECTIVE_IR_MISSING_ORIGINS` (L96-106), `EFFECTIVE_IR_MISSING_MERGE_REPORT` (L109-116), `EFFECTIVE_IR_MISSING_INHERITANCE_TRACES` (L119-126), `EFFECTIVE_IR_MISSING_CONFLICTS` (L129-136) |
| Round-trip determinism | `check_roundtrip_determinism` | `ROUNDTRIP_NAME_MISMATCH` (L159-166), `ROUNDTRIP_VERSION_MISMATCH` (L168-176), `ROUNDTRIP_EXTENDS_MISMATCH` (L179-188), `ROUNDTRIP_STAGE_COUNT_MISMATCH` (L191-200), `ROUNDTRIP_TRANSITION_COUNT_MISMATCH` (L203-212) |

**Dormancy facts** (verified ECOS-B:5, re-verified this session):

- **Zero references:** a content grep for `inheritance_sanity` across `**/*.py` returns no matches (V-1). The module's only chord import is `chord.ir.types` (L18) — nothing imports the module.
- **False docstring claim:** L11 asserts "Runs automatically after ScenaMerger and before EffectiveIRBuilder" — no invocation site exists anywhere in the tree.
- **Distinct from the live H.3.4 surface:** batch-H's H.3.4 phase delivered *CLI inspect integration* (`HITL-3-BATCH-H.3.4-IMPLEMENTATION-COMPLETE.md` L432-433: "H.3.4: CLI Integration (inspect commands, output formats, user docs)"), realised by `chord/lowering/inheritance_inspector.py`, reachable via `chord/cli_helpers/inspector.py` (L1-11) and `chord/cli_helpers/inheritance_formatter.py` (L15-19). The checker and the inspector are unrelated modules that share the H.3.4 label; only the inspector is live.

## 4. Coverage Determination

Verdict vocabulary: **ENFORCED** (live raising/diagnostic enforcement), **ENFORCED-BY-CONSTRUCTION** (invariant cannot be violated through typed surfaces/producer discipline), **ENFORDED-BY-CORPUS** (pinned by test suites). "Checker status" records what would happen if the dormant checker were invoked against the current IR shape.

### COV-1 — Inheritance chain validity (`INHERITANCE_SELF_EXTENDS`, `INHERITANCE_UNKNOWN_PARENT`, `INHERITANCE_CYCLE_DETECTED`, `INHERITANCE_CHAIN_BROKEN`)

**Verdict: ENFORCED** (raising, on the production merge path). **Checker status: dormant (never invoked); semantics superseded.**

- `ScenaMerger._detect_cycles` (`chord/lowering/scena_merge.py` L37-58) walks every scena's parent chain and **raises**:
  - `SCENA_INHERITANCE_CYCLE` (L46) — cycles; a self-extending scena revisits itself in the walk and is caught here (self-extends collapses into the cycle check),
  - `SCENA_INHERITANCE_SCENA_UNKNOWN` (L57) — any missing parent at **any depth** of the chain (covers unknown-parent and chain-broken semantics),
  - conflicting `extends` across fragments (L52).
- Invoked unconditionally at the head of `merge_scenas` (L29), which runs inside `IRBuilder.build_file_ir` (`chord/ir/builder.py` L472-478) — i.e. on the production parse/build path, exactly the position the checker's docstring falsely claims.
- Corpus-pinned: `tests/test_scena_h3_merge.py` `test_circular_inheritance` (L57-64, asserts `SCENA_INHERITANCE_CYCLE`) and `test_missing_parent` (L67-73, asserts `SCENA_INHERITANCE_SCENA_UNKNOWN`).

### COV-2 — Merge-evidence presence (`MERGE_MISSING_REPORT`; `EFFECTIVE_IR_MISSING_ORIGINS/MERGE_REPORT/INHERITANCE_TRACES/CONFLICTS`)

**Verdict: ENFORDED-BY-CONSTRUCTION.** **Checker status: vacuous-if-revived (defaults guarantee presence).**

- `ScenaMerger` attaches `origins` (L219) and `merge_report`/`conflicts`/`inheritance_traces` (L226-232) **unconditionally** on every merged scena.
- Typed defaults on both IR surfaces: `ScenaIR` (`chord/ir/types.py` L974-977) and `ScenaEffectiveIR` (L933-936) carry H.3.3 default factories; `origins` default L953/L916.
- `EffectiveIRBuilder` copies merge evidence with getattr-with-defaults (`chord/ir/effective_builder.py` L2444-2448, L3241-3245 — verified earlier this session); `CanonicalProvenance` preserves the H.3.3 evidence at the L1→L2 bridge (`chorais/scena/canonical.py` L410-426); `chorais/runtime/hydration.py` L678-682 preserves it into runtime hydration (verified earlier this session).
- The CLI inspector re-verifies evidence presence on demand (`chord/lowering/inheritance_inspector.py` L73-88), reachable via `chord/cli_helpers/inspector.py` L1-11.

### COV-3 — Duplicate stage names (`STAGE_DUPLICATE_NAME`)

**Verdict: ENFORCED** (raising at build) + by-construction at merge. **Checker status: dormant (never invoked).**

- `IRBuilder._build_scena_stages` **raises** `ValueError("Duplicate scena stage id")` / `ValueError("Duplicate scena stage name")` (`chord/ir/builder.py` L1059-1062) — authored duplicates cannot reach ScenaIR.
- `ScenaMerger` keys merged stages by stage name and resolves fragment duplicates last-wins with traced overrides (`scena_merge.py` L193-210) — merged output cannot contain duplicate names by construction.
- Validator taxonomy: `DuplicateIdentifierError` (`chord/ir/validator.py` L75-76) with duplicate-code routing (L262-265).

### COV-4 — Transition reference validity (`TRANSITION_INVALID_SOURCE`, `TRANSITION_INVALID_TARGET`)

**Verdict: ENFORCED** (compile-pipeline pass + runtime layer + hydration hook). **Checker status: DRIFTED-DEAD — inapplicable to the current IR shape (see D-1).**

- X.5.1 transition pass (`chorais/scena/validation/passes/transition_validation.py`): `SCENA_TRANSITION_UNKNOWN_FROM_STAGE` (L97-101) and `SCENA_TRANSITION_UNKNOWN_TO_STAGE` (L105-109) raise validation errors for unknown source/target stages; condition references are checked against known stages (L171-179). These are the direct live analogues of the checker's two codes.
- Runtime layer (`chorais/runtime/validation.py` `_validate_transitions` L692-751): `TRANSITION_ENTRY_UNREACHABLE` (L702-711), `TRANSITION_UNREACHABLE` (L716-725), invalid transition kind `TRANSITION_INVALID` (L727-736).
- Hydration hook `transition_reachability` (`chorais/runtime/hydration.py` L1173-1178 — verified earlier this session).
- Structural note: in the current IR, transitions are **children of stages** (`StageIR.transitions`), so a transition's source is inherently its containing stage — source-dangling is not representable at the IR level; the checker's model (a top-level `scena.transitions` dict) does not exist.

### COV-5 — Persona binding consistency (`PERSONA_INVALID_TYPE`)

**Verdict: ENFORDED-ELSEWHERE** (family-level). **Checker status: DRIFTED-DEAD — its specific target does not exist in the IR (see D-2).**

- `ScenaIR` has **no `persona` field** (`chord/ir/types.py` L946-985, read in full) — the checker's `getattr(scena, 'persona', None)` always returns `None` and the check no-ops. Persona binding at scena level is carried via stage config references and the artifact graph, not a scena attribute.
- Live enforcement of persona validity: the runtime persona validation step (`chorais/runtime/validation.py` L600-608 — `validation_step="persona"`, pass/error on persona payload, verified earlier this session) and registry reference resolution in the X.5.1 stage pass (`SCENA_STAGE_REFERENCE_UNKNOWN`, `chorais/scena/validation/passes/stage_validation.py` L260-265).

### COV-6 — Effective extends type (`EFFECTIVE_IR_INVALID_EXTENDS_TYPE`)

**Verdict: ENFORDED-BY-CONSTRUCTION.** **Checker status: dormant (never invoked).**

- `extends` is a typed surface on both effective and authored IR: `ScenaEffectiveIR.extends: str | None` (`types.py` L915), `ScenaIR.extends: str | None` (L952). The sole producer (`EffectiveIRBuilder`) copies it from the authored surface; a non-string value would require bypassing the typed dataclass surface.
- Caveat recorded as U-1: dataclass annotations are not runtime assertions; no live `isinstance` gate exists. This is consistent with the repo-wide typing posture and the single-producer discipline.

### COV-7 — Round-trip determinism (`ROUNDTRIP_NAME/VERSION/EXTENDS/STAGE_COUNT/TRANSITION_COUNT_MISMATCH`)

**Verdict: ENFORDED-BY-CORPUS.** **Checker status: partially drifted (D-3) and never invoked.**

- `tests/unit/test_scena_emitter.py` `TestScenaRoundTrip.test_round_trip_ir_equality` (L370-380): re-parses raised Chord text and compares **every** `ScenaIR` dataclass field for equality, excluding the pipeline-derived provenance set `{origins, merge_report, block_presence}` (pinned separately) — strictly stronger than the checker's five count/identity comparisons.
- `tests/test_h3_inheritance.py` L58-105: full parse → `build_file_ir` (includes `ScenaMerger`) → `EffectiveIRBuilder` → asserts extends, origins propagation, stage/transition origins, `merge_report` (parent chain, fragment order, override map) and inheritance traces.
- Raising determinism: `chord/ir/raising.py` `raise_scena_to_chord` L275-279 (G.2.6 round-trip, Batch L ruling L-Q1 — inherited stages re-derived by the merger on re-parse, never re-declared); batch-H record: "H.3.3: Raising Determinism ✅ — Chord reconstruction from EffectiveIR (scena/assembly extends syntax)" (`HITL-3-BATCH-H.3.4-IMPLEMENTATION-COMPLETE.md` L52-53); batch-H session log records 61/61 + 3 new H.3.3 native tests passing (`HITL-3-BATCH-H.3.3-SESSION-LOG.md` L7-8).
- Posture note (U-2): round-trip determinism is **corpus-validated, not runtime-enforced** — there is no production comparator. This matches H.3.3's design as determinism *reporting*; it is not an enforcement gap created by retirement.

## 5. Drift Findings

The checker is not merely dormant — it has drifted away from the current IR shape and could not be revived as-is:

- **D-1 — Transition checks inapplicable.** `_check_transition_consistency` iterates `getattr(scena, 'transitions', {})` — `ScenaIR` has no top-level `transitions` field (transitions live on `StageIR`) — and reads `transition.from_stage` / `transition.to_stage`, whereas `TransitionIR` (`chord/ir/types.py` L712-717) defines only `kind`, `target_stage`, `predicate`, `source_order`, `origin`. Both getattr reads return `None`; both checks no-op.
- **D-2 — Persona check inapplicable.** `_check_persona_binding` reads a `persona` attribute that `ScenaIR` does not define (L946-985); the check no-ops.
- **D-3 — Round-trip comparator partially vacuous.** `check_roundtrip_determinism` counts `getattr(ir, 'transitions', {})` — neither `ScenaIR` nor `ScenaEffectiveIR` defines top-level `transitions` — so `ROUNDTRIP_TRANSITION_COUNT_MISMATCH` compares 0 to 0. `ROUNDTRIP_STAGE_COUNT_MISMATCH` reads a real field (`stages`, L926/L963) and would function.
- **D-4 — EffectiveIR checks structurally vacuous.** `check_effective_ir` uses `hasattr`/`getattr` probes against a slots dataclass whose H.3.3 fields all have defaults (`types.py` L933-936) — attributes always exist, so the MISSING_* checks can never fire against current construction.

**Consequence:** retirement removes dead code; revival would require remediation first. This strengthens — not weakens — the retirement case, but the retirement decision itself remains with Authority (decisions 9/10).

## 6. U1 Resolution

**U1 (ECOS-B:5 residual risk) — RESOLVED.** No H.3.4 invariant family depends on `inheritance_sanity.py` for enforcement:

| Family | Live verdict | Checker dependency |
|---|---|---|
| COV-1 Chain validity | ENFORCED (merge-layer raising, production path; corpus-pinned) | None |
| COV-2 Merge-evidence presence | ENFORDED-BY-CONSTRUCTION | None |
| COV-3 Duplicate stage names | ENFORCED (build-time raising; merge by-construction; validator taxonomy) | None |
| COV-4 Transition references | ENFORCED (X.5.1 pass; runtime layer; hydration hook) | None |
| COV-5 Persona binding | ENFORDED-ELSEWHERE (runtime persona step; registry passes) | None |
| COV-6 Effective extends type | ENFORDED-BY-CONSTRUCTION (typed surface, sole producer) | None |
| COV-7 Round-trip determinism | ENFORDED-BY-CORPUS (emitter field-equality; H.3.3 corpus; batch-H determinism) | None |

**Retirement of the surface would remove no live enforcement.** No enforcement gap was found.

## 7. Verification and Uncertainty Register

**Verification checks (all performed this session, read-only):**

| ID | Check | Result |
|---|---|---|
| V-1 | Grep `inheritance_sanity` across `**/*.py` | Zero references — module never imported |
| V-2 | Read `TransitionIR` definition (`types.py` L712-717) | No `from_stage`/`to_stage` fields — D-1 confirmed |
| V-3 | Read `ScenaIR` definition (`types.py` L946-985) | No top-level `transitions`/`persona` fields — D-1/D-2 confirmed; H.3.3 defaults L974-977 |
| V-4 | Read `ScenaEffectiveIR` definition (`types.py` L911-941) | `extends: str \| None` L915; `origins` L916; H.3.3 defaults L933-936 |
| V-5 | Read merger invocation site (`builder.py` L472-478) | `merge_scenas` runs inside `build_file_ir` — raising enforcement is on the production path |
| V-6 | Read `ScenaMerger._detect_cycles` (`scena_merge.py` L37-58) | Raising codes confirmed at L46/L57; called at L29 |
| V-7 | Read X.5.1 transition/stage passes | `SCENA_TRANSITION_UNKNOWN_FROM/TO_STAGE` (L97-109); `SCENA_STAGE_REFERENCE_UNKNOWN` (L260-265, L305-309) |
| V-8 | Read runtime `_validate_transitions` (`chorais/runtime/validation.py` L692-751) | `TRANSITION_ENTRY_UNREACHABLE` / `TRANSITION_UNREACHABLE` / `TRANSITION_INVALID` confirmed |
| V-9 | Read corpus tests (`test_scena_h3_merge.py` L57-73; `test_h3_inheritance.py` L58-105; `test_scena_emitter.py` L370-380) | Raising assertions and round-trip field-equality confirmed |
| V-10 | Read builder duplicate raises (`builder.py` L1059-1062) | Duplicate stage id/name raise confirmed |
| V-11 | Grep batch-H records | H.3.3 raising determinism (L52-53) and H.3.4 = CLI integration (L432-433) confirmed; checker is not the batch-H H.3.4 deliverable |

Items marked "verified earlier this session" (hydration L678-682/L1173-1178; effective_builder L2444-2448/L3241-3245; canonical.py L410-426; runtime persona step L600-608) were read and verified in the pre-compaction portion of this same session and are cited from that verified evidence.

**Uncertainty checks:**

| ID | Uncertainty | Disposition |
|---|---|---|
| U-1 | Dataclass annotations are not runtime assertions; `COV-6` by-construction verdict rests on single-producer discipline | Accepted posture; residual risk negligible (no second producer found); recorded, not actionable in ECOS-B |
| U-2 | Round-trip determinism is corpus-validated, not runtime-enforced | Design-consistent (H.3.3 is determinism *reporting*); not a retirement-created gap; recorded for Authority awareness |
| U-3 | `ScenaMerger` cycle detection keys on `name@version` strings; the checker's self-extends probe used the same form | No divergence issue; merger superset (catches self-extends via cycle walk) |
| U-4 | Runtime persona/transition enforcement operates on RuntimeScena (post-hydration), not ScenaIR | Layer-appropriate: compile-pipeline passes (X.5.1) cover the IR level; runtime layer covers execution level; both live |

## 8. Verdict

H.3.4 invariant coverage is **complete under the live estate without `inheritance_sanity.py`**. Every invariant family the checker names is enforced elsewhere — by merge-layer raising on the production path (chain validity), by typed construction and unconditional producer attachment (merge evidence, extends type), by build-time raising (duplicate stage names), by the X.5.1 compile-pipeline passes and runtime layers (transitions, persona), and by corpus suites (round-trip determinism).

Additionally, the checker is semantically drifted (D-1…D-4): its transition, persona, and round-trip-transition checks reference IR surfaces that no longer exist and would no-op even if invoked.

**Standing of the surface is unchanged:** RETIRE CANDIDATE only (decision 9); no retirement authority granted (decision 10); no archive action authorised (decision 12). If Authority later grants retirement, the RET-1 preservation doctrine applies verbatim: retire by preservation, not deletion — Copy → Verify → Archive → Retire, full directory structure preserved under `archive/retired/` (`chord/lowering/inheritance_sanity.py` → `archive/retired/chord/lowering/inheritance_sanity.py`).

## 9. Records

- This record: `ECOS-B/ECOS-B-6-H34-INVARIANT-COVERAGE-VALIDATION.md`
- Session log: `ECOS-B/session-log.md` §6 (entry ECOS-B:6)
- Commissioning ruling: `ECOS-B/ECOS-B-5-O2-INTERPRETATION-ASSESSMENT.md` §Authority Disposition (2026-10-19), decision 11
- DECOR: `ECOS-B/DECOR.md` (ECOS-B:6 added to commissioned work units)