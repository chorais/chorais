# WS6C-SCOPED-DESIGN-EVIDENCE-01
## WS6-C Scoped Architectural Design and Effective IR Member-Identity Registry — Consolidated Executor Design Package

- **Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS6C-SCOPED-DESIGN-AND-MEMBER-IDENTITY-REGISTRY-COMMISSION-01 (recorded verbatim in programme history)
- **Addendum 01:** AUTHORITY-CHORAIS-MVP-ER-01-WS6C-PERSISTENT-PREDICATE-READY-SYMBOL-TABLE-AND-RESOLUTION-DESIGN-ADDENDUM-01 (recorded verbatim)
- **Addendum 02:** AUTHORITY-CHORAIS-MVP-ER-01-WS6C-REGISTRY-SELECTION-OWNERSHIP-AND-BOUNDARY-CONFIRMATION-ADDENDUM-02 (recorded verbatim)
- **Governing predecessors:** WS6CD-TWO-PHASE-SCOPE-RATIFICATION-01; WS6CD-SCOPE-ALIGNMENT-ALIAS-BINDING-AND-WS6C-DESIGN-READINESS-01; WS6B-FINAL-CLOSURE-AND-WS6C-PROGRESSION-01
- **Inherited evidence:** WS6C0-ARCHITECTURAL-ASSESSMENT-EVIDENCE-01.md (incl. Addendum 01); WS6C-DESIGN-READINESS-EVIDENCE-01.md
- **Execution model:** FM-M7 Fugue-Fast; one bounded read-only design cycle, 2026-12-17
- **Repository HEAD:** `6217047b1753cb224bf1e887cace9e41903f4dbe` (unchanged; no commits)
- **XM8 baseline (verified this cycle):** `tests/fixtures/mvp/lockdown_manifest.json` SHA-256 `7d4c409327b9f62510cc255f6521e4549ea442e0cfd6836d1489250c31791081`, membership **399**, locked, X.M.8 — exact match to the accepted preservation baseline
- **Classification:** design and assessment only. **Zero behavioural edits; zero grammar/parser edits; zero EMR schema edits; zero manifest edits; zero Registry edits; no remote push.**

## 0. Investigation basis

Three parallel read-only investigations (all no-modification attested) ground this design:

1. **Registry boundary inventory** — 16 registry-like interfaces inventoried; REG-C01..C08 answered (§ WS6C-DES-D25).
2. **Language/Effective-IR alias chain** — grammar, AST, IR, Effective IR, validator, lowering, contract-versioning precedents, chorus identity layers.
3. **WS-3 binding + EMR journal/replay identity** — `_lookup_path`, members map, envelope keys, journal identity tuple, replay resolution, provenance carriage, CIET validation, legacy compatibility.

No stop-condition was fired at any point in the cycle.

---

# PART A — DESIGN DELIVERABLES WS6C-DES-D01..D25

## WS6C-DES-D01: Authored Member Alias Grammar and AST/IR Contract

**Verified present state.** `scenaInvocationStmt` (chord/grammar/Chord.g4 L542–544): `(scenaTypeAnchor)? IDENTIFIER scenaInvocationArgs?` — no `AS` alternative. The `AS` lexer token **exists** (Chord.g4 L1128) and is already consumed by three productions: `usesEntry` (L831), `scenaAsBlock` (L527), and `expansionUseEntry` `expansionCategory nameWithVersion (AS IDENTIFIER)?` (L710) — an existing optional-alias-on-a-reference precedent. `InvocationAST` (chord/parser/ast.py L675–689: `target, kind, arguments, source_order`) and `InvocationIR` (chord/ir/types.py L696–708: `kind, target, arguments, source_order, dsl_name, seq, logical_tick`) carry no alias field. Alias-bearing node precedents: `DependencyAST` L389–400, `AssemblyRef` L336–345, `UseIR` types.py L264–269 (all serialize an `as` field).

**Designed smallest extension (implementation-pending; not exercised):**

- **Grammar production:** `scenaInvocationStmt : (scenaTypeAnchor)? IDENTIFIER scenaInvocationArgs? (AS IDENTIFIER)?` — alias as a **suffix after the invocation arguments**. Rationale: zero ambiguity — `scenaAsBlock` (L526–528) begins with `AS` at stage-item level, so an `AS` encountered mid-invocation can only be the alias suffix; the suffix position mirrors the existing `expansionUseEntry` precedent (name-then-alias). The commission's illustrative pre-argument form (`persona Reviewer@1.0.0 as Rev(...)`) is recorded as an alternative alias position; the suffix form is recommended as the smallest compatible production and the exact position is ratified at implementation commission.
- **Alias constraints:** `IDENTIFIER` rule (Chord.g4 L1197: `[a-zA-Z][a-zA-Z0-9_-]*`); alias is stage-scoped; alias values are case-sensitive; reserved WS-3 root names (`inputs, stages, joins, memory, error` — stage_executor.py L145) are rejected as aliases.
- **AST:** `InvocationAST.alias: str | None = None` (default preserves all existing constructors); `visitScenaInvocationStmt` (ast.py L1599–1618) extracts the alias; serialization precedent `DependencyAST`/`AssemblyRef` (`'as'` key).
- **IR:** `InvocationIR.alias: str | None = None` (types.py L696–708); `builder.py _build_stage_invocations` (L1353–1416) propagates it; row ordering remains `(source_order, kind, target)` (L1416) — **ordering is independent of alias**, preserving determinism.
- **Backward compatibility:** optional field with `None` default; every existing grammar file parses identically (P8 satisfied by construction).
- **Uses-block distinction preserved:** uses-block `as` remains lookup sugar resolved-and-discarded (`effective_builder.py` `_resolve_reference` L1632, alias map L1664–1676, canonical rewrite L1679); member alias is an execution-instance identity. The two are disjoint surfaces (DES-C01, ALIAS distinction carried forward).

## WS6C-DES-D02: Effective IR Member Registry Schema (PPRST, amended per Addendum 01)

**Answer to design question "registry inside Effective IR without a parallel identity subsystem": YES.** `ScenaEffectiveIR` (types.py L912–943) is a dataclass whose `StageIR` (L758–794) already accumulates metadata-like fields (`replay_metadata` L786, `dependency_edges` L784). The design attaches a per-stage member-identity table as a new `StageIR` field, populated by `effective_builder.build_scena_effective_ir` (L3214–3309) during `_copy_scena_stages` (L3311–3427) — one additional propagated field, no parallel subsystem.

**Per Addendum 01 the registry is generalised to a Persistent, Predicate-Ready Resolution Symbol Table (PPRST), split exactly as the addendum prefers:**

- **Immutable Effective IR resolution contract** (per stage; compact):
  - `schema_version: "ws6c-member-registry:1.0"` — versioned per the strongest codebase precedent (`governance_provider_pipe_contract.py` L34 `RUNTIME_GOVERNANCE_SCHEMA_VERSION` + parse/compatibility functions L171–224; lighter precedent: lowering schema stamps `ws6a-cluster-lowering/1`, assembly_lowering.py L56).
  - `symbols: dict[reference_key, symbol_entry]` keyed by the authoritative WS-3 member reference key (`Rev` for aliased; existing canonical/positional key for unaliased legacy members — M4).
  - Each `symbol_entry`:
    - `symbol: {name, scope: <stage>, kind: "member"}` — authored symbol identity (`Deliberate.Rev` semantics).
    - `resolution_contract: {resolver: {name: "persona_registry", version: 1}, target: {object_types: ["persona"]}, query: {canonical_ref: "<resolved Name@Version from the authored row>"}, predicates: {schema_version: 1, expression: null, status: "reserved"}, cardinality: {candidates: "one", selected: "exactly_one"}, selection: {policy: "authored_exact_ref", policy_version: 1}}` — resolver identity, query, and reserved predicate fields per Addendum 01 §4–6; **no generic discovery engine**.
    - `candidates: [{registry_object_id: "persona:<name.lower()>@<version>"}]` — WS6-C carries exactly one candidate (the authored exact ref); the multi-candidate representation is schema-ready but not exercised.
    - `binding: {logical_member_id: "member:<sha256-derived>", selected_registry_object_id, execution_binding_id: null}` — logical vs selected-object vs physical separation per Addendum 01 §7.
    - `identity_origin: "authored_alias" | "positional_legacy"`.
    - `source_order`, `canonical_persona: {name, version}`, `stage_identity`.
    - `recovery: {rediscovery_permitted: false, recovery_policy: null}` — reserved per Addendum 01 §4.
  - `evidence` (resolution_event_id, candidate_set_digest, selection_digest) is **NOT** stored in the immutable IR contract: it is append-only execution-specific resolution evidence recorded at runtime/EMR (D21) — the addendum's preferred split.
- **Invariants enforced at Effective-IR construction (fail-closed):** one member instance ↔ one logical member ID; one stage-scoped alias ↔ one entry; duplicate alias in stage → explicit validation failure; alias/canonical collision → explicit failure (D04); unknown alias → no entry and no resolution; **no silent canonical fallback**; immutable for the execution duration (constructed once in Effective IR, deep-copied thereafter).

## WS6C-DES-D03: Stable Member-ID Strategy Comparison and Selection

| | Strategy A: scope+stage+symbol hash | Strategy B: declaration+persona+discriminator | Strategy C: persisted identity |
|---|---|---|---|
| Determinism | Yes | Yes | Yes (once assigned) |
| Independent of member ordering | Yes | Partial (reorder risk) | Yes |
| Independent of selected registry object | **Yes** (required by Addendum 01 §7.2) | No (persona identity in derivation) | Yes |
| Registry reconstruction | Trivial (pure function) | Requires stable declaration discriminator | Requires lifecycle/migration |
| MVP fit | High | Medium | Low (persistence obligations exceed MVP) |
| Survives persona-version change | **Yes** (logical ID ≠ selected object) | No | Yes |
| Survives alias/stage rename | No (by design — new authored identity) | Partial | Yes |

**Selection: Strategy A**, per Authority provisional preference and Addendum 01 §7.2 (logical ID derived from stable authored programme scope + stage identity + symbol identity; SHALL NOT depend on candidate ordering, selected registry object, physical executor, network address, provider availability).

- Derivation: `logical_member_id = "member:" + sha256(canonical_json({programme_scope, stage_identity, authored_symbol}))` using the established canonical-JSON sorted-key SHA-256 convention (`accepted_output_journal.py _canonical_json/_digest` L95–109; `core_identity.py` L62–73).
- **Stability boundary (explicit):**
  - Within one execution: guaranteed.
  - Across repeated executions of identical authored input: guaranteed (pure function).
  - Across recompilation of unchanged authored input: guaranteed.
  - Across member reordering: **guaranteed** (derivation excludes `source_order`; ordering lives separately in the registry table).
  - Across persona-version changes: **guaranteed for the logical ID** — the selected registry object changes, the logical member identity does not (the addendum's core consequence).
  - Across alias renaming: **changes** — legitimately establishes a new authored reference identity (Authority: this is acceptable).
  - Across stage renaming: **changes** — legitimately.
- **Replay requirement satisfied:** replay uses the recorded logical member identity from journal evidence; it never recomputes-and-compares against a re-derived ID as a correctness gate (identity mismatch is an explicit failure path, D11).
- Unaliased legacy members: `identity_origin: "positional_legacy"`, `reference_key` = existing `target`/`target#index` key, logical ID derived from the same function over the legacy key — existing WS-3 behaviour untouched (M4; design question 5 answered YES).
- Collision: two members in one stage cannot derive the same logical ID because symbols are unique per stage (D04); cross-stage reuse is scoped by `stage_identity` in the derivation. A hash collision is treated fail-closed at registry construction (explicit failure) — no silent collapse.

## WS6C-DES-D04: Multi-Instance and Collision Policy

Adopted per commission §6, mapped to verified validator precedents:

- **M1 multiple instances permitted** — the IR already distinguishes same-persona rows only by positional `source_order` (no dedup or rejection exists: builder.py L1353–1416); explicit aliases give each instance a unique authoritative reference. **Implemented-compatible.**
- **M2 alias uniqueness per stage** — new validation in `validate_scena` (validator.py L1905+), using the `assembly.uses.duplicate_alias` seen-set template (L579); new code `scena.members.duplicate_alias`.
- **M3 alias/canonical collision — fail closed** (Authority preferred treatment). New two-axis check using the `chorus.assemblies.duplicate_name`/`duplicate_target` template (L2733/L2749): an alias SHALL NOT equal another member's canonical reference key in the same stage, and vice versa; new code `scena.members.alias_canonical_collision`. No shadowing.
- **M4 unaliased compatibility** — unaliased members keep their exact current reference keys and envelope shapes (additive design throughout; see D06).
- **M5 cross-stage reuse permitted** — stage-scoped keying (`Deliberate.Rev` symbol scope).
- **M6 chorus assemblies** — the duplicate-persona restriction is NOT relaxed. **Designed distinction:** stage member instances are invocation-row identities inside a `StageIR` (new alias surface); chorus assembly identities are `AssemblyIR.nodes` keyed by `node_id`, with uniqueness already enforced cross-assembly at lowering (assembly_lowering.py L129–154) and chorus-level alias validation existing (`duplicate_name` L2733). Uniformity is achieved by a **documented distinction**, not a cross-surface policy change — no extension of multi-instance support to chorus assemblies in WS6-C. This discharges N-A3 by determination.

## WS6C-DES-D05: Alias Propagation and Runtime Identity Contract

Propagation path (all additive; each hop verified):

1. Grammar `AS IDENTIFIER` → `InvocationAST.alias` (D01).
2. `InvocationIR.alias` via `builder.py` (D01).
3. Effective builder: constructs the PPRST table (D02) AND injects the alias into the existing persona carriage map: `__authored_persona__["authored_alias"]` (carriage map at `effective_builder.py` L3495–3508; key constant L149). **Zero new carriage structure** — the alias rides the existing reserved map.
4. Lowering/serialisation: `ScenaAST.from_effective_ir` (chorais/scena/ast.py L389–403) copies `arguments` verbatim → alias flows without serializer change; `assembly_lowering.py` reads raw invocation rows including arguments → **no change required by design** (confirmed pattern: carriage rides `config["invocations"]` rows, L563/L599–604).
5. Runtime (`stage_executor.py`): carriage consumed inline in `_execute_persona_stage` (popped at L704, name/version L729–730, dispatch by direct `PersonaIR` construction L810–815 — **no name-based registry matching at all**); the alias is read additively for attribution.
6. Runtime participants map: per-member entries (L2784–2802, keyed `target`/`target#index` at L2692) gain additive keys `authored_alias`, `member_id`, `identity_origin`, `output_identity`; **existing keys and shapes unchanged**; an additive alias-keyed view of members is published (D06).
7. Provenance: persona provenance dict (L859–867) and cluster provenance (L2829–2834) gain additive `authored_alias`/`member_id` fields; the WS6-A/B frozen key vocabulary untouched (stage_end metadata is free-form, L512–529).

**Resolution before dispatch without changing WS-3 interpolation: YES** — alias resolution happens in Effective IR (design time), WS-3 interpolation resolves through the alias-keyed result map at runtime (D06); the interpolator never sees internal IDs (P3).

## WS6C-DES-D06: WS-3 Alias-Indexed Binding Contract

- **Verified traversal:** `_lookup_path` (stage_executor.py L5135–5144) is exact string-segment Mapping traversal; a numeric segment currently arrives as the string `"0"` against a Mapping → `None` → loud `binding.reference.unresolved_path` via the resolver closures (L4397–4403). `${...}` content parsing (L361–388) splits paths on `.` — numeric segments already reach `_lookup_path` as strings **without parser change**.
- **Designed extension (smallest):** in `_lookup_path` only — when `current` is a `Sequence` (not a Mapping/str) and the segment is a canonical non-negative decimal integer, traverse by zero-based sequence index; out-of-range index → `None` (→ existing loud unresolved failure); non-numeric segment against a Sequence → `None`. **One resolver, no second resolver, no interpolation-language change** (P4; stop-condition "second binding resolver" not triggered).
- **Shape finding and design resolution:** today `members[<key>]["outputs"]` is the WS5-A canonical **payload map** (`{output, persona, provider_metadata[, structured]}`; stage_executor L2784–2802). Introducing an indexed list under the same key on existing entries would be a consumer-visible shape change. **Design:** alias-keyed member entries are entirely new surface, so their shape is free — for aliased members the entry publishes `outputs` as an **ordered list of materialised output documents** (zero-based), each document the canonical WS5-A payload shape plus `output_identity: {member_id, output_index}`; unaliased members keep the existing map shape unchanged. The public alias reference is therefore exactly:
  `${stages.<stage>.members.<alias>.outputs.<index>.<field>}` (zero-based, per Authority direction)
  and single-output aliased members carry a one-element list (`outputs.0` is the document) — single-output compatibility for **alias-keyed** references by construction, while **unaliased** references keep their accepted forms untouched (C-ALIAS12 analogue preserved; P8).
- **Invariants preserved:** exact alias-key lookup; no canonical-name fallback (structurally true today — recorded as invariant); explicit unknown-alias failure; explicit invalid-index failure; explicit missing-output failure; typed field access; one authoritative resolver; no second interpolation language; **a multi-candidate symbol is never exposed as a scalar member value until a valid selected binding exists** (Addendum 01 §12 — in WS6-C the single authored candidate is always bound at Effective-IR construction or the programme fails validation).

## WS6C-DES-D07: R-28 Multiple-Output Materialisation Contract (Option R)

- Authored `outputs.multiplicity: multiple` with authored `min_outputs`/`max_outputs` cardinality enforced pre-dispatch-replacement of the current fail-closed gate (gate locus L2567–2646 becomes cardinality-validated admission for multiple-output personas; single-output path byte-comparable).
- **Per-document strict parsing:** the materialisation ladder (`_ws5a_materialise_persona_result` L1244–1398) is extended to parse the ordered document set (no repair, no retry, no mock fallback — LIVE-G0 discipline); parse order defines document order (deterministic).
- **Per-document CIET validation:** loop reusing the existing `IOValidator().validate_persona_output` call shape (L1349–1352) with per-document `PersonaExecutionResult` construction — structurally supported today; `MultiplicityViolation` classification (L1354–1355) becomes reachable through the mapped `io_multiplicity` contract instead of remaining inventory-only (`_ws5a_prepare_io_schema` L1151–1158).
- Stable ordering: zero-based, parse/authored order; typed output preservation per document; alias + member_id + output_index attribution on every document.
- Invalid-output failures explicit: cardinality violation, per-document parse failure, per-document schema violation — all fail the stage fail-closed with distinct classifications; no partial silent acceptance.
- Single-output compatibility: existing single-output personas traverse the unchanged path (C-MUL09).
- Selection behaviour: member-level selection unchanged (`first_non_empty` over members); within a selected member, document `output_index 0` is the primary document; decision procedures address any document via the authored comparable decision field (D12).
- Journal/replay identity: per-document records keyed `(existing identity tuple + member_id + output_index)` (D10).

## WS6C-DES-D08: Output Identity, Ordering and Selection Semantics

- **Output identity: `(member_id, output_index)`** — adopted. An **additional output-schema identity is NOT required as a new dimension**: `schema_identity` already exists per journal record (journal L143) and continues to participate per document.
- Ordering: zero-based, stable across replay (parse order recorded in evidence); invalid index fail-closed; missing output fail-closed; ambiguous member reference fail-closed.
- Index origin: zero-based — verified unbiased by existing code (no numeric traversal exists today to bias it).

## WS6C-DES-D09: Collective Provenance and Decision Trace

Per-contribution trace (additive fields at verified loci): stage identity; `member_id`; `authored_alias`; canonical persona name/version; participant key; `output_index`; materialisation status (provenance `status` L877/L898, `materialisation` L902/L953); governance eligibility (member statuses + refusal classifications, WS6-B preserved); provider/model identity where evidenced (provider_metadata; the WS6-B Q1 "default" model qualification and R-29/R-30 posture carried unchanged — no fabricated identity, C-PROV06); contribution value or journal reference; decision participation; selection status (`selected`/`non_selected`, WS6-B preserved); explicit dissent/abstention where authored (WS6-B honest-absence semantics preserved; never inferred).

Collective decision trace (arbitration dict L2807–2819 is the verified attribution locus): decision procedure; eligible members; excluded members and reasons (`members_failed`/`members_refused` exist); comparable decision field; agreement threshold; agreement result; dissent/abstention evidence; selected result or explicit non-success; member/output identities used; provenance and integrity references. No fabricated agreement, no inferred dissent, no unsupported consensus classification (WS6-C remains non-privileged; consensus engine untouched).

## WS6C-DES-D10: EMR Identity, Integrity and Journal Schema

- **Verified baseline:** identity tuple `(execution_id, stage_id, invocation_index, persona_name, persona_version, input_hash, schema_identity)` (`accepted_output_journal.py _identity_tuple` L157–172); in-memory per-execution storage (L193, module registry L324); canonical-JSON SHA-256 digest (L95–109); idempotent same-identity/same-digest, explicit `JournalConflictError` on digest change (L199–248); deep-copy isolation (`_isolated` L295–314, field-by-field); **no persisted record layout and no record-version field exist today**.
- **Designed extension:** identity tuple gains `member_id: str | None` and `output_index: int` (default 0). `member_id=None` + `output_index=0` reproduces the exact legacy tuple semantics for unaliased single-output writes — **legacy identity compatibility by default values**. `authored_alias` is recorded on the journal record as **provenance metadata, not an identity key** (replay verifies recorded alias as a field match, D11) — the tuple must not become unnecessarily broad (Authority §10.1). Tuple participants: execution_id, stage_id, invocation_index, persona_name, persona_version, input_hash, schema_identity, **member_id, output_index**. Provenance-only: authored_alias, resolution-event reference, execution binding reference.
- Record gains additive fields `authored_alias`, `member_id`, `output_index`, and `record_version: int = 2` (legacy construction = 1); `_isolated` field list updated symmetrically (evidence: the explicit field list L295–314 would otherwise silently drop new fields — recorded as an implementation requirement); `build_accepted_output_record` (L377–437) extended; the two write sites (`stage_executor.py` L919–930, L966–977 via `_emr_journal_accepted_output` L980–1042) pass the new dimensions.
- Integrity guarantees preserved unchanged: canonical-JSON SHA-256; idempotency; conflict; deep-copy isolation; execution-scope isolation; existing member-level journal compatibility.

## WS6C-DES-D11: Replay and Historical Compatibility

- **Verified:** replay resolves records by exact identity match (`replay_harness.py` L593–600 via `AcceptedOutputSelection` replay_contract.py L207–223); governance revalidated BEFORE reuse (orchestrator L193–198, L340–345); explicit failure taxonomy via `_classify_journal_absence` (L883–957: conflicting_records / persona_version_mismatch / schema_mismatch / execution_plan_mismatch / missing_record) plus `execution_isolation_mismatch` (L641–671) and `integrity_mismatch` (L673–703); **no provider invocation and no registry/rediscovery dependency confirmed** (provider_simulation only; early return L346–354 in journal-backed mode; `provider_reinvocation: False` asserted L734).
- **Designed extension:** `AcceptedOutputSelection` gains `member_id: str | None = None`, `output_index: int = 0`; replay lookup, absence classifier (new codes `replay.journal.member_identity_mismatch`, `replay.journal.output_index_mismatch`), and reuse-evidence identity block (L709–717) extended symmetrically; recorded alias verified as a field match (mismatch → explicit failure).
- **Historical compatibility determination:** the journal is in-memory per-execution with **no persisted/serialized record reading path** — there is no historical corpus to migrate. The explicit legacy interpretation: records constructed without the new dimensions (defaults `member_id=None, output_index=0, record_version=1`) remain valid and resolve identically; selections without the new dimensions resolve against legacy-tuple records. **No silent reinterpretation:** a selection specifying `member_id`/`output_index` against a legacy record fails explicitly; versioning contract = `record_version` on the record, no schema migration surface created.

## WS6C-DES-D12: Non-Privileged Agreement Procedure Contract

- **first_non_empty:** unchanged; classification `deterministic_minimal_arbitration` (L2820–2827, L2807–2819) — C-DEC01 preserved.
- **unanimous_agreement / majority_agreement (designed; O-R10 activation authority reserved):** operate over an explicitly authored, typed, comparable decision field resolved per member document (D07/D08). Definitions: eligible population = governance-admitted members with a valid comparable decision field; equality = typed structural equality of the decision field (canonical-JSON comparison — the established convention); abstention = authored abstention declaration only — excluded from the denominator, never counted as dissent or as agreement; dissent = authored dissent evidence only, preserved verbatim, never inferred; threshold = explicit authored fraction (majority: strictly greater than 1/2 of eligible non-abstaining; unanimous: all eligible non-abstaining); ties (majority with exactly half) → **explicit non-success, fail-closed**; insufficient agreement → explicit non-success outcome (`agreement_result: "not_reached"` + explicit stage non-success) — **no synthetic success, no silent fallback to first_non_empty**; evidence attribution via the arbitration dict (D09).
- No Chairman, no special Arbiter, no weighted institutional vote, no blocking veto. Consensus engine untouched (`cognition/consensus/engine.py`). O-R10: runtime-local deterministic agreement only; the activation-authority act remains reserved for the implementation commission (D2 of the design-readiness instrument — NOT discharged here).

## WS6C-DES-D13: Certified-Surface and XM8 Preservation Schedule (revised S1–S14)

| Surface | XM8 pin | WS6-C necessity |
|---|---|---|
| `chord/grammar/Chord.g4` | NOT pinned | NECESSARY (alias alternative; N-A1 language-surface class) |
| Regenerated `ChordParser.py`/`ChordLexer.py` | `dbaaa60f…` / `cfc9c0c6…` | NECESSARY (regenerated from grammar) |
| `chord/parser/ast.py` | `33b2fe43…` | NECESSARY (alias field + visitor) |
| `chord/ir/types.py` | `1bf01268…` | NECESSARY (InvocationIR.alias; StageIR registry field) |
| `chord/ir/builder.py` | `ec025cb0…` | NECESSARY (alias propagation) |
| `chord/ir/validator.py` | `d892b2cc…` | NECESSARY (alias uniqueness + collision checks) |
| `chord/ir/effective_builder.py` | `30c55efe…` | NECESSARY (PPRST construction + alias carriage) |
| `chord/bootstrap/assembly_lowering.py` | `26187b5d…` | NO CHANGE BY DESIGN (arguments ride verbatim; confirm at implementation) |
| `chorais/scena/ast.py` (serializer) | not pinned | NO CHANGE BY DESIGN (arguments copied verbatim) |
| `chorais/runtime/stage_executor.py` | `905321e1…` | NECESSARY (alias-keyed member view, indexed `_lookup_path`, agreement procedures, R-28 cardinality, provenance/EMR dimensions) |
| `chorais/runtime/persona_executor.py` | `ad752a54…` | NO CHANGE (alias consumed in stage_executor carriage path) |
| `chorais/runtime/structured_consumption.py` | NOT pinned | ASSESS AT IMPLEMENTATION (key-opaque expectation; no change by design) |
| `chorais/runtime/accepted_output_journal.py` | NOT pinned | NECESSARY (identity tuple + record fields + `_isolated`) |
| `chorais/runtime/replay_contract.py` / `replay_harness.py` | `cf42c385…` / `21e5a3af…` | NECESSARY (selection fields, lookup, absence classifier) |
| `chorais/runtime/parallel_coordinator.py` | NOT pinned | NO CHANGE (key-opaque, re-confirmed) |
| `cognition/consensus/engine.py` | — | **PROHIBITED — MUST REMAIN UNTOUCHED** |
| Registry surfaces (`chorais/registry/*`, `chord/stdlib/loader.py`, `cognition/registry/resolve.py`) | not pinned (loader/base_registry statuses per manifest at implementation) | **NO CHANGE — Addendum 02 prohibition**; registry-owned selection is a separate Authority decision |

## WS6C-DES-D14: Deterministic, Negative-Path and Live Acceptance Plan

- **Deterministic battery (designed population):** alias grammar parse (positive/negative); PPRST construction (aliased, legacy, duplicate-persona instances); alias uniqueness failure; alias/canonical collision failure; unknown-alias reference failure; alias-indexed single/multiple-output binding; invalid-index/missing-output failure; no-fallback proof (canonical name ≠ alias key fails loudly); R-28 multi-document materialisation (min/max enforcement, per-document CIET, invalid-document failure); journal identity (idempotency, conflict, per-document records); replay with alias+member_id+output_index; legacy-record compatibility; agreement procedures (unanimous/majority pass, abstention exclusion, dissent preservation, tie fail-closed, not_reached non-success); first_non_empty compatibility; XM8 conformance.
- **Negative-path requirements (fail-closed each):** unknown alias; duplicate alias; alias/canonical collision; invalid output index; missing output; invalid typed field; ambiguous participant identity; replay identity mismatch; unsupported non-null predicate; multiple eligible candidates without selection rule (future-path guard).
- **Live conformance plan (LIVE-C, LIVE-G0 safeguards binding, no mock-only evidence for live gates):** multiple aliased authored members against the authorised live model; genuine disagreement evidence; a governed agreement procedure over live contributions; collective journalling; recorded-result replay without provider reinvocation; typed downstream consumption via `${stages.<stage>.members.<alias>.outputs.0.<field>}`; governance refusal path; strict parsing/CIET validation throughout.
- **Testing policy:** full-suite-once at implementation completion per the accepted policy; targeted batteries during implementation.

## WS6C-DES-D15: WS6-D Successor Interface Contract

- Symbol identity contract is WS6-D-stable: institutional roles, Arbiter/Chairman semantics, multi-round deliberation, and advanced consensus attach **without changing** the symbol → binding → logical-member-identity model (identity derivation excludes persona/role/institution data by design).
- Reserved extension points delivered by this design: `predicates` (versioned, reserved); `resolver` registry classes (persona/cluster/assembly/execution-resource/provider/future — D18); `recovery` fields (D22); execution-binding identity (D20); resolution-event evidence (D21).
- WS6-D adds institutional authority as new envelope/trace fields; it does not re-key member identity. Mesh infrastructure remains outside WS6-C/D commitment (CI-18 unchanged).

## WS6C-DES-D16: Outstanding Authority Decisions and Implementation-Readiness Recommendation

See PART D (decision register) and PART E (classification). **Recommendation: PASS WITH CONDITIONS.**

## WS6C-DES-D17: Persistent Resolution Symbol-Table Schema

Delivered in D02 (PPRST): immutable Effective IR resolution contract (symbols, resolution_contract, candidates, binding, recovery) + append-only execution-specific resolution evidence outside the IR (D21). **Answer to Addendum-01 question "directly in Effective IR vs referenced immutable object": directly in Effective IR as a per-stage table** — it rides the existing `StageIR` accumulation pattern, deep-copies with stages, and avoids a parallel subsystem; a referenced side-object would create the very identity infrastructure the Authority asked to avoid.

## WS6C-DES-D18: Multi-Object Resolver and Candidate-Set Contract

Designed as **contract-only extension points** (no implementation, no generic discovery engine): resolver contract = {name, version, supported object_types, query schema, predicate compatibility, candidate identity, deterministic ordering, selection-policy compatibility, error classification, provenance/integrity evidence}. WS6-C implements exactly one resolver instance: `persona_registry` v1, object_types `["persona"]`, exact-authored-ref query, one candidate. `ProviderRegistry.select_backend` (providers/registry.py L182–190) is the existing implemented precedent of registry-owned capability-filtered selection and informs the future contract; `PrecedenceArbitrationEngine` (precedence_engine.py L213+) is the existing deterministic candidate-arbitration engine (governor-overlay-wired only). Cardinality rule enforced: zero eligible candidates fail explicitly; multiple eligible without authorised selection rule fail explicitly; no arbitrary first-match.

## WS6C-DES-D19: Predicate-Ready Query and Compatibility Contract

Reserved field as specified: `{schema_version: 1, expression: null, status: "reserved"}`. Design determinations: predicates serialise as versioned typed expressions (future); resolver compatibility declared per resolver (`predicate_compatibility` in D18 contract); **a non-empty unsupported predicate fails explicitly** (fail-closed; never silently ignored); predicate evaluation evidence would append to the resolution-event record (D21); object-type-specific predicate constraints live in the resolver contract; future predicates extend without redefining symbol identity (symbol identity = authored reference, not query content). Predicate syntax and evaluation remain out of implementation scope.

## WS6C-DES-D20: Stable Logical Identity and Binding Model

Four separated identities (never interchangeable): authored symbol (`Deliberate.Rev`); logical member ID (`member:<sha256>` — Strategy A, D03); selected registry-object identity (`persona:<name.lower()>@<version>` — the existing `canonical_entry_identity` scheme, core_identity.py L141–146); physical execution identity (`executor:<binding-id>` — reserved, null in WS6-C). **Same logical member retains identity across replacement physical bindings: YES** (derivation excludes executor/provider/network). **What constitutes a new logical member rather than a replacement execution:** any change to the derivation inputs — programme scope, stage identity, or authored symbol (alias rename or stage rename) — is a NEW logical member; a change of selected registry object or physical binding under an unchanged symbol is a REPLACEMENT BINDING of the same logical member. Legacy unaliased members keep their accepted key behaviour (`identity_origin: "positional_legacy"`); **no new frozen public API obligation is created** — the registry is an internal Effective-IR structure and additive envelope fields.

## WS6C-DES-D21: Resolution Event, Selection and Provenance Evidence

Append-only execution-specific evidence (runtime/EMR, not the immutable IR): resolution event identity; resolver name+version; original query; predicate specification+version; registry consistency reference where available; candidate registry-object identities and ordering; eligibility/rejection reasons; selection policy+version; selected registry-object identity; logical member identity; physical binding identity if applicable; governance admission evidence; resolution integrity digest; execution epoch. **Determinism requirement met:** given the same recorded candidate set, predicates and selection policy, the selection result is reproducible (in WS6-C the selection is the authored exact ref — trivially reproducible); a fresh search against a changed registry is a NEW resolution event, never a replay of the old one. In WS6-C this evidence is recorded at the single persona_registry resolution performed during Effective-IR construction and carried in execution provenance; it is the anti-fabrication basis for replay.

## WS6C-DES-D22: Historical Replay and Future Recovery Separation

- **Historical replay: fully independent of live registry state — YES.** Verified: replay consumes recorded identity/evidence only (`replay_harness.py` L593–600; no persona-registry lookup, no discovery, `provider_reinvocation: False` L734). Designed rule preserved: replay SHALL NOT rerun discovery, reevaluate predicates, or substitute a different selected object; unavailable/invalid evidence → explicit failure (D11 taxonomy).
- **Future recovery: interface reserved, behaviour out of WS6-C scope.** `recovery: {rediscovery_permitted: false, recovery_policy: null}` on every symbol; re-discovery/rebinding MAY occur only under separately authorised governance producing a new resolution event (D21) while preserving the previous binding history. **Partial-failure and duplicate-execution risks identified (DES-C31):** rebinding ≠ re-execution authorisation; risks enumerated for the future contract — duplicate execution, idempotency, partial output acceptance, conflicting results, execution fencing, network partitions, resource ceilings, governance change, retry limits. None are implemented in WS6-C.

## WS6C-DES-D23: WS6-D and Mesh Recovery Interface Handover

Handed to WS6-D: governed rediscovery; dynamic candidate selection; execution rebinding; recovery provenance — all consuming the D18/D20/D21/D22 contracts without re-keying identity. General mesh/distributed execution remains outside WS6-C/D commitment (CI-18); a separate workstream/commission may be required and is flagged, not assigned.

## WS6C-DES-D24: Revised Certified-Surface and Implementation-Readiness Assessment

Covered by D13 (schedule) and PART E (classification). Necessary-change surfaces: the N-A1 language-surface class (grammar + regenerated parser/lexer + ast.py + types.py + builder.py + validator.py + effective_builder.py), stage_executor.py, accepted_output_journal.py, replay_contract.py, replay_harness.py — every one XM8-pinned except the journal (unpinned), and every change additive or extension-shaped with P8 compatibility designed in. No-change-by-design: assembly_lowering.py, persona_executor.py, parallel_coordinator.py, structured_consumption.py (assess-at-implementation), chorus serializer. Prohibited: consensus engine, all Registry surfaces.

## WS6C-DES-D25: Registry Selection Boundary Verification and Authority Gap Assessment

**Explicit YES/NO matrix** (each: current behaviour, evidence, missing capability, required future contract change; proposed designs and documentation claims NOT counted as implemented YES):

| ID | Answer | Evidence and determination |
|---|---|---|
| REG-C01 | **NO** | No lookup API returns a candidate set. `StdlibRegistry.get_persona` returns single `PersonaIR \| None` (chord/stdlib/loader.py L1165–1166); `BaseCategoryRegistry.get/get_entry` exact-key single or KeyError (chorais/registry/base_registry.py L234–271). Candidate key lists exist only as private resolver helpers (`cognition/registry/resolve.py _persona_key_candidates` L78–91, `_cluster_key_candidates` L94–104) consumed by first-hit loops (L119–122, L169–180), never returned. The only multi-candidate engine, `PrecedenceArbitrationEngine` (precedence_engine.py L213+, L96–97, L147–148), is wired solely to governor-overlay materialisation (loader L1480–1524). ADR-0153 (docs/adr/ADR-0153-registry-resolution-model.md L315–341, L480–481) documents the Discovery→Selection hand-off — **DOCUMENTED-ONLY** relative to the resolution API. Missing capability: public discovery operation returning an ordered candidate set. |
| REG-C02 | **NO** | Selection lives in callers: first-hit loops (resolve.py L119–122, L169–180; persona_resolver.py L77–81); sorted-scan fallback (resolve.py L130–134, persona_resolver.py L96–100); registries perform exact-key lookup only (base_registry.py L250–252 — "no normalisation, no alias resolution", ADR-0151). **Implemented exceptions:** governor-overlay arbitration is registry-owned (loader L1498–1518 via the precedence engine); `ProviderRegistry.select_backend` is registry-owned capability-filtered selection (providers/registry.py L182–190) — both narrow, neither covers persona/cluster reference resolution. Required change: move candidate-loop logic behind a registry-owned resolve/select operation per ADR-0153 Selection Surface vocabulary. |
| REG-C03 | **YES** | Stable identity implemented: `canonical_entry_identity` → `{category}:{name.lower()}@{version}` (chorais/core_identity.py L141–146); `build_identity_contract` schema `x13.core.identity.v2` with sha256 payload hash over canonical sorted-key JSON, ephemerals stripped (L186–212, L29–48, L62–69); attached at registration (base_registry.py L199–208 → `metadata_extensions["identity_contract"]`; stdlib entries loader L869–913, retrievable L1171–1172). **Caveat:** plain `get()` returns the artifact only; ad-hoc derived ids (`persona_id = name.lower().replace(" ","_")`, cognition/registry/chord_adapter.py L166, L246) are conventions, not the canonical contract — future change: resolution results carrying the canonical id. |
| REG-C04 | **NO** (for the resolution contract; discovery is a real separate stage for loading) | Loading-side discovery IS discrete and implemented: `discover_standard_library` (loader L146–279) → `resolve_standard_library_namespaces` (L296–353) → registration; `resolution_layers()` L1931–1970. But the reference-resolution API fuses parse→candidate-loop→first-hit→materialise into one call (`resolve_reference` resolve.py L290–318) — no candidate-set operation exists; ADR-0153's Discovery Layer / Selection Surface model (L315–341, validity rules L413–424) is DOCUMENTED-ONLY. |
| REG-C05 | **NO** | Resolution results carry no selection evidence: resolver returns the coerced artifact or bare key (`_coerce_runtime_model` resolve.py L278–287; persona_resolver.py L81); matched key, serving layer, ordering policy and registration provenance are not attached. Rich evidence exists but is disconnected from selection: provenance metadata per key (loader `_attach_provenance_metadata` L1743–1779), federation metadata (L1822+), precedence metadata (L854–867), identity contracts (core_identity L186–212). Pattern proof: pipe path attaches `replay_sealing_contract` with identity hash (hub L1883–1905) — no persona/cluster analogue. Required change: evidence sidecar on resolution results. |
| REG-C06 | **NO** | Effective IR cannot consume a registry-selected identity because the builder embeds selection-like precedence itself: `_resolve_from_registry` (effective_builder.py L399–451) applies file-IR-first-then-registry fallback (L426–449); `resolve_uses` (L1386–1412) validates against file IR only; `resolve_node_using` (L1414–1442) is builder-owned; profile default injection duplicated builder-side (`_explicit_profile_refs` L1251–1278) vs registry-side (`_apply_default_profile_injection` loader L987–1014) — two independent default-selection sites. Required change: resolver returning `{canonical_id, artifact, evidence}` and precedence moved into the registry. **WS6-C impact: none for the core alias path** — the authored exact-ref query has a single candidate, so consuming the existing exact-key resolution plus the canonical identity contract (REG-C03) involves NO competing selection logic; the boundary is preserved by construction. |
| REG-C07 | **YES** | `RegistryEntry.metadata_extensions` is an open dict (registry_entry_boundary_adapter.py L67), stored (base_registry.py L228) and preserved (L163–165, L458–469); category validation tolerates new metadata keys (cluster/registry.py L262–271); `_METADATA_KEY_ALIASES` (L130–140) proves metadata vocabulary evolution without behaviour change. Caveats: `RegistryEntry` is a frozen dataclass — new TOP-LEVEL fields need code change (L58–69); new metadata keys enter the identity snapshot (`_metadata_identity_snapshot` core_identity L268–277) and change identity hashes unless declared ephemeral — a decision, not a blocker. |
| REG-C08 | **YES** | Deterministic by construction: fixed-order deduped candidate lists (`dict.fromkeys` resolve.py L91); all fallback scans `sorted(...)` (resolve.py L130, L141; persona_resolver.py L96); sorted filesystem discovery (loader L175, L231, L226); fixed layer order `_REGISTRY_LAYER_ORDER` (L138–143); fail-closed duplicate registration (`DuplicateStdlibError` L1030–1031); canonical-JSON sort_keys hashing (core_identity L64–68); deterministic precedence sort (precedence_engine L276–277). Conformance: `test_resolver_deterministic_for_same_input` (tests/test_hitl_3_batch_a_persona_resolution.py:114), `test_deterministic_error_messages` (:33), deterministically-sorted loader diagnostics (tests/unit/test_registry_entry_boundary_integration_x71.py:17). Quarantined nondeterminism: wall-clock entry timestamps (excluded from identity hashing); `CHORAIS_STD_DIR` env dependence (per-environment, not per-query). |

**Gap implications and smallest separate Registry-authority decision (R-GAP):** the verified boundary supports the WS6-C core alias path with **zero Registry modification** (single authored candidate; canonical identity via REG-C03; metadata carriage via REG-C07; determinism via REG-C08). The multi-candidate/predicate/recovery pathways of Addendum 01 depend on a registry-owned discovery-and-selection contract that today does not exist (REG-C01/C02/C04/C05/C06 NO) — its realisation (per ADR-0153) is returned as a **separate Registry-authority decision** and is NOT required for WS6-C core implementation approval.

**No-Registry-modification attestation:** no Registry code, API, selection algorithm, identity semantics, persistence or recovery behaviour was modified, extended or designed-for-modification in this cycle. DES-C37 PASS.

---

# PART B — MANDATORY DESIGN QUESTIONS

## Commission §15 (15 questions)

1. **Can the registry be represented within existing Effective IR without a parallel identity subsystem?** YES — per-stage `StageIR` field following the `replay_metadata`/`dependency_edges` accumulation pattern (D02).
2. **Minimum stable member-ID contract?** Deterministic hash over {programme scope, stage identity, authored symbol}; recorded identity used by replay; no persistence layer (D03).
3. **Does stage-and-alias-derived ID satisfy replay?** YES — replay consumes recorded identity; derivation is pure so recomputation agrees for unchanged authoring, and mismatch is an explicit failure not a silent re-key (D03/D11).
4. **Which changes legitimately create a new member identity?** Alias rename, stage rename, programme-scope change. Persona-version change, member reorder, executor change, provider change: NO (same logical member) (D03/D20).
5. **Can legacy unaliased members retain accepted key behaviour?** YES — `identity_origin: "positional_legacy"`, reference keys and envelope shapes unchanged (D04/D06).
6. **Two aliased instances of the same canonical persona?** Two symbols, two distinct logical member IDs (alias in derivation), one shared canonical persona, independent output sets — no collapse (D02/D04).
7. **Collision policy?** Fail-closed: alias uniqueness per stage + alias↔canonical-key two-axis rejection, no shadowing (D04).
8. **Aliases resolved before runtime dispatch without changing WS-3 interpolation?** YES — Effective IR construction binds alias→member→canonical before execution; WS-3 resolves via the alias-keyed result map; interpolator unchanged (D05/D06).
9. **Indexed output binding via the existing resolver exclusively?** YES — numeric-segment handling inside `_lookup_path` only; no second resolver (D06).
10. **member-ID and output-index in EMR?** Identity tuple += {member_id, output_index}; alias/resolution evidence as provenance fields (D10).
11. **Historical journal records valid without migration?** YES — in-memory journal, no persisted corpus; defaults reproduce legacy tuple semantics; `record_version` provides the explicit interpretation boundary (D10/D11).
12. **New frozen public API obligation?** NO — internal Effective-IR structure; additive envelope/journal fields; public WS-3 alias-reference contract is the one new author-facing surface, delivered as designed (D20).
13. **Which certified surfaces genuinely require modification?** D13 table: N-A1 language class + stage_executor + journal + replay contract/harness. No change: lowering, persona_executor, parallel_coordinator, serializer; prohibited: consensus engine, Registry surfaces.
14. **Can WS6-D add institutional roles without changing member identity?** YES — identity derivation excludes roles/institutions/persona version; extension points reserved (D15/D20).
15. **Smallest implementation sequence preserving WS6-A/B baseline?** (1) grammar+AST+IR alias field (opt-in, default None); (2) validator alias checks; (3) Effective IR PPRST + carriage; (4) runtime alias-keyed member view + indexed `_lookup_path`; (5) R-28 materialisation + per-document CIET; (6) journal/replay identity extension; (7) agreement procedures (after O-R10 authority). Steps 1–4 leave zero-authored-alias behaviour byte-comparable.

## Addendum-01 §16 (18 questions)

1. **Multi-candidate symbol without breaking accepted IR contracts?** YES — schema-ready `candidates` list; WS6-C carries exactly one (D02).
2. **Symbol table directly in Effective IR vs referenced object?** Directly — per-stage table (D17).
3. **Uses-block extension without conflation?** YES — member alias is a separate grammar production on invocation rows; uses-block sugar untouched (D01).
4. **Candidate set representation and ordering?** Ordered list of `registry_object_id`s with recorded ordering policy in the resolution contract; deterministic ordering contract required of every resolver (D18).
5. **Resolver versions recorded?** `resolver: {name, version}` in the resolution contract (D02/D18).
6. **Predicate serialisation/versioning?** Versioned typed expression schema; `predicates.schema_version`; resolver-declared compatibility (D19).
7. **Unsupported predicate?** Explicit fail-closed validation failure; never silently ignored (D19).
8. **Ambiguous selection?** Explicit failure — multiple eligible candidates without an authorised selection rule fail closed; no arbitrary first-match (D18).
9. **Logical member across replacement physical bindings?** YES (D20).
10. **New logical member vs replacement execution?** Derivation-input change = new logical member; selected-object/executor change = replacement binding (D20).
11. **Replay independent of live registry?** YES — verified and preserved as a mandatory rule (D22/D11).
12. **Candidate-set/selection evidence journalled?** Append-only resolution-event evidence with integrity digest + execution epoch (D21).
13. **Identity dimensions in EMR keys?** member_id + output_index join the tuple; alias, resolution evidence, binding remain provenance (D10).
14. **Existing accepted-output records compatible?** YES — defaults reproduce legacy semantics; record_version boundary; no migration surface needed (D10/D11).
15. **New registry subsystem or Effective-IR extension?** Effective-IR extension; no new runtime subsystem (D02/D17).
16. **Minimum schema without premature mesh infrastructure?** Single-resolver, single-candidate, reserved predicates/recovery/binding fields — exactly the D02 schema (D17–D22).
17. **Future recovery operations requiring new governance/pause authority?** Re-discovery, rebinding-with-re-execution, partial-output acceptance, execution fencing, retry ceilings — all flagged for separate Authority commissions (D22).
18. **WS6-D institutional roles without changing symbol identity?** YES (D15/D20).

---

# PART C — GATE MATRIX DES-C01..DES-C37

| Gate | Result | Basis |
|---|---|---|
| DES-C01 alias grammar specified | PASS | D01 |
| DES-C02 registry schema specified | PASS | D02/D17 |
| DES-C03 member-ID strategy selected | PASS | D03 (Strategy A + stability boundary) |
| DES-C04 registry scope/uniqueness | PASS | D02 invariants, D04 |
| DES-C05 multi-instance policy | PASS | D04 (M1–M6; N-A3 discharged) |
| DES-C06 alias/canonical collision rules | PASS | D04 (fail-closed two-axis) |
| DES-C07 alias propagation through lowering/runtime | PASS | D05 |
| DES-C08 WS-3 alias-indexed binding | PASS | D06 (single resolver) |
| DES-C09 R-28 materialisation contract | PASS | D07 |
| DES-C10 output identity/ordering | PASS | D08 |
| DES-C11 provenance/trace | PASS | D09 |
| DES-C12 EMR identity/integrity | PASS | D10 |
| DES-C13 replay/historical compatibility | PASS | D11 |
| DES-C14 non-privileged procedures | PASS | D12 |
| DES-C15 O-R10/standing-pause boundaries | PASS | D12/D13; activation authority explicitly reserved |
| DES-C16 certified-surface schedule | PASS | D13/D24 |
| DES-C17 acceptance plan | PASS | D14 |
| DES-C18 WS6-D compatibility | PASS | D15/D23 |
| DES-C19 XM8 baseline unchanged | PASS | recomputed `7d4c4093…`/399/locked/X.M.8; zero manifest edits |
| DES-C20 no behavioural implementation | PASS | read-only cycle; zero source edits |
| DES-C21 persistent symbol-table schema | PASS | D02/D17 |
| DES-C22 multi-candidate representation | PASS | D02/D18 (schema-ready, one candidate exercised) |
| DES-C23 resolver identity/version | PASS | D02/D18 |
| DES-C24 predicate-ready contract | PASS | D19 |
| DES-C25 stable logical member-ID strategy | PASS | D03/D20 |
| DES-C26 candidate-set/selection evidence | PASS | D21 |
| DES-C27 replay independent of rediscovery | PASS | D22/D11 (verified no-rediscovery baseline) |
| DES-C28 resolution-event integrity/versioning | PASS | D21 (+ record_version D10) |
| DES-C29 logical vs physical binding | PASS | D20 |
| DES-C30 governed re-resolution interface | PASS | D22 (reserved, fail-closed defaults) |
| DES-C31 partial-failure/duplicate-execution risks | PASS | D22 (enumerated, out of scope) |
| DES-C32 WS6-D/mesh boundaries | PASS | D23 |
| DES-C33 REG-C01..C08 answered YES/NO with evidence | PASS | D25 matrix |
| DES-C34 registry singular-selection ownership preserved | PASS | D25; WS6-C performs no candidate selection |
| DES-C35 Effective IR does not duplicate Registry selection | PASS | D25 REG-C06 analysis; single-authored-candidate consumption is not selection |
| DES-C36 gaps + separate authority requirements recorded | PASS | D25 R-GAP decision |
| DES-C37 no Registry modification | PASS | attestation in D25 |

**DES-C01..DES-C37: 37/37 PASS.**

---

# PART D — DECISION REGISTER

**Resolved by this design (determinations):**
- **N-A1 grammar-extension authorisation** — REQUIRED; scoped to the D13 language-surface class; returns to the implementation commission for authorisation.
- **N-A2 members/participant key-space re-keying** — **DISCHARGED BY DESIGN**: no re-keying is needed; alias-keyed member entries are additive new surface; canonical/positional keys and shapes unchanged (M4/P8).
- **N-A3 uniform multi-instance policy** — DISCHARGED BY DETERMINATION: documented distinction between stage member instances and chorus assembly node identities; chorus restriction untouched.
- **N-A4 alias↔canonical collision rule** — RESOLVED: fail-closed two-axis rejection (D04).
- **N-A5 EMR identity-tuple extension** — DESIGNED (member_id + output_index; alias as provenance; record_version boundary); ratification requested at the implementation commission.

**New decision raised this cycle:**
- **N-A6 Registry singular-selection authority** — REG-C01/C02/C04/C05/C06 are NO; a registry-owned discovery-and-selection contract (ADR-0153 alignment) is required BEFORE any multi-candidate, predicate-evaluating or recovery/rebinding pathway may be implemented. Not required for WS6-C core alias implementation. No Registry modification performed or authorised by this cycle.

**Still reserved from the design-readiness instrument:** D2 (O-R10 activation-authority act for agreement procedures), D4 (tiered certified-surface approval incl. N-A1 class), D5 (narrow pause #1 WS6-C exception).

---

# PART E — IMPLEMENTATION-READINESS CLASSIFICATION

## **PASS WITH CONDITIONS**

The amended WS6-C scope (commission + Addendum 01 + Addendum 02) is **ready for a separately authorised WS6-C implementation commission**, subject to:

1. **N-A1 authorisation** — grammar-extension (language-surface class) approval with tiered certified-surface scheduling (D2/D4).
2. **O-R10 activation authority (D2)** — required before any agreement procedure beyond `first_non_empty` is wired.
3. **Narrow pause #1 WS6-C exception (D5)** — required for behavioural implementation.
4. **N-A5 ratification** — the designed EMR identity-tuple extension.
5. **N-A6 (future gate, not a WS6-C-core blocker)** — Registry-owned singular-selection contract decision before any multi-candidate/predicate/recovery pathway.
6. **Indexed alias reference shape confirmation** — aliased member `outputs` as an ordered document list (D06) versus the existing unaliased payload-map shape; designed for P8 compatibility but is the one new author-facing contract shape.

**Not authorised by this cycle and not recommended as authorised:** behavioural implementation; grammar/parser edits; Registry modification; consensus wiring; manifest re-freeze; WS6-D implementation; remote push.

## Stop-condition attestation

No §16 (commission) or §18 (Addendum 01) stop-condition fired: no unapproved architectural expansion was required — the multi-candidate gap is returned as a bounded separate decision (N-A6) exactly as Addendum 02 §3 prescribes, and WS6-C proceeds on a bounded existing capability.

## Concern and qualification preservation

R-17, R-27, R-28 (full closure contingent on WS6-C implementation acceptance), R-29, R-30: OPEN. WS6-B qualifications Q1–Q3 and the seven WS6-A qualifications preserved and attributable into WS6-C acceptance. §5 stale-prose deferral preserved. WS6-A/WS6-B CLOSED. WS6-C design phase only; WS6-D committed but UNOPENED; WS-7 unopened; consensus engine UNWIRED; all thirteen standing pauses IN FORCE.

---

*Prepared by the Executor (Zed) — read-only FM-M7 design cycle, 2026-12-17. HEAD `6217047b…` unchanged; no commits; no remote push; no `.fugue/work/` population; no historical record rewritten.*
