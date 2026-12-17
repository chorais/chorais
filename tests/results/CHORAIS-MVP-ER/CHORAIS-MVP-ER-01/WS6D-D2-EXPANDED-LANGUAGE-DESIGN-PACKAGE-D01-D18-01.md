# WS6D-D2-EXPANDED-LANGUAGE-DESIGN-PACKAGE-D01-D18-01 (extended by ORDINAL-INDEX-ADDENDUM-01 → D18/AP25..32 and NUMERIC-LITERALS-AND-TYPED-COMPARISON-ADDENDUM-02 → D19/AP33..44)

**Programme:** Chorais MVP Execution Realisation
**Tranche:** CHORAIS-MVP-ER-01
**Workstream:** WS-6, Cluster and Collective Cognition
**Phase:** WS6-D — Advanced Collective and Institutional Intelligence
**Milestone:** D2, Expanded Language Design (evidence-only)
**Executor:** Zed
**Authority:** figurativelycthulhu
**Execution model:** FM-M7 Fugue-Fast
**Classification:** Design-assessment evidence package. No behavioural implementation, no grammar/parser/runtime/EMR/XM8 modification.

**Controlling instruments**

- AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D2-EXPANDED-LANGUAGE-SCOPE-AND-ARCHITECTURAL-DESIGN-COMMISSION-01 (recorded verbatim this cycle)
- AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D2-ORDINAL-INDEX-PARSING-AND-EVALUATION-ADDENDUM-01 (recorded verbatim this cycle)
- AUTHORITY-CHORAIS-MVP-ER-01-WS6D-CERTIFIED-IMPLEMENTATION-AND-MILESTONE-EXECUTION-COMMISSION-01 (§12 parser-regeneration policy remains binding)

**Starting preservation baseline — independently verified this cycle**

| Anchor | Value | Verified |
|---|---|---|
| Repository HEAD | `6217047b1753cb224bf1e887cace9e41903f4dbe` | ✅ exact match |
| XM8 manifest | `tests/fixtures/mvp/lockdown_manifest.json` | ✅ |
| XM8 SHA-256 | `88747390c108686517767b9acb4dd7ebb275208d5199b2fd05ed7e522e83d922` | ✅ exact match |
| Membership | 399 file entries | ✅ recomputed |
| Status | `X.M.8`, `locked` | ✅ |
| Protected-surface digests vs WS6D interim drift ledger | 14/14 exact match, zero unexplained drift | ✅ |
| D1 state preserved | `stage_executor.py` `7567ff5b…` (post-D1) | ✅ |

No stop condition was encountered. A design finding requiring later Authority approval (define, for each, on error, computed indexing) is not a stop condition (controlling commission §22).

---

## LANG-D01 — Existing Language Capability Inventory

Grounded in the two read-only inventories completed this cycle. All `file:line` references are verified against HEAD `6217047b`.

### Grammar layer

- `spec/chord.ebnf` (digest `233d4220…`) is the authoritative language specification. `chord/grammar/Chord.g4` (digest `8d3d3ea3…`) is **generated** from the inline `grammar_text` in `scripts/generate_chord_g4_from_spec.py`; the generator embeds a spec SHA pin. Any grammar change must change the inline `grammar_text` and `spec/chord.ebnf` **in lockstep**.
- Regeneration pipeline: `scripts/rebuild_chord_parser.sh` → `reconcile_grammar.py --check` (hard gate) → G4 regeneration → `ast_model_v2.py` regeneration → ANTLR4 → chord-sanity. Reconciliation guards **G1** (keyword-surface equality G4↔EBNF), **G3** (reserved-words pin), **G4** (mapkey/reference keyword parity), **G6** (orphan rules) never auto-fix.
- Lexer (verified `Chord.g4`): `STRATEGY : 'strategy'` at :1158, consumed by the parallel strategy clause at :489 (`STRATEGY IDENTIFIER`). `ON_ERROR : 'on_error'` exists (:1126) as a transition kind. `GT '>'`, `LBRACKET`, `RBRACKET`, `NUMBER_LITERAL` (version-shaped unsigned `INT ('.' INT)?`), `WIDE_NUMBER` (signed/exponent value literal set) exist. **No comparison or boolean operator tokens exist** (`==`, `!=`, `<`, `<=`, `>=`, `and`, `or`, `not` are absent from the lexer); `==` appears nowhere as a token.
- `mapKey` alternatives (:958–1052) list ~80 keyword tokens but **not** `STRATEGY`. `reference : mapKey (DOT mapKey)*` (:1078–1080) is dotted-only; `LBRACKET` is consumed only by `valueList` (:950–952). No `expression`, `if`, `for`, `let`, `define`, or predicate-`uses` productions exist anywhere in the grammar.

### AST layer

- The live AST is the dict-based `ASTBuilder` visitor in `chord/parser/ast.py` (digest `408d6a90…`); `parse_chord_text` at :2086. References materialise as `{'type':'reference','path':[parts]}` (:256, :1999) — dotted strings only, no bracket support.
- `ast_model_v2.py` in `chord/parser/generated/` is a separate generated model that is **not** on the live path; AST design changes target the visitor, not the v2 model.

### IR layer

- `ValueIR` hierarchy (`chord/ir/types.py` :74–122): `ScalarIR / ListIR / MapIR / ReferenceIR(path: list[str])`. `InterpolationIR` / `FilterCallIR` (:156–208) are the only expression-like constructs. `_parse_reference` (:3380) dot-splits only.
- `consensus_behaviour` rides as a generic key in `ClusterIR` `config`/`cognition` dict (builder :2087–2112) — no dedicated IR field; the accepted WS6-D D1 institutional carriage follows the same additive pattern.
- Validator: `IRValidationIssue(code, …)`; codes are dotted `<entity>.<area>` (e.g. `value.invalid_type`, `scena.uses.duplicate_name`). `binding.reference.unresolved_path` and `authored_agreement_invalid` are **runtime** codes (stage_executor), not validator codes.

### Effective IR / PPRST

- `_resolve_reference` (effective_builder :1683–1729) roots `inputs`/node-ids/uses aliases; integer dotted segments already resolve into `ListIR` via `_try_resolve_static_reference_value` (:2017–2051).
- PPRST schema `ws6c-member-registry:1.0`; reserved predicates carried as `{expression: None, status: "reserved"}`; additive carriage keys outside the hashed payload are a **sanctioned precedent** (PPRST comments :198–208). `member_resolution_logical_id` hash (:3366–3391) excludes ordering/selection/version; anything entering `canonical_entry_identity` payload changes registry-object hashes.

### Lowering

- Pipeline Chord→AST→FileIR→EffectiveIR→ScenaAST→validate→expand→canonicalise→lower (`chord_to_scena.py` :294–369). Stage invocations lower to a **row list** `stage_config["invocations"]` = `{kind, target, arguments, source_order}` (`chorais/scena/ast.py` :557–563) — the natural carriage for sequential statement kinds. With-blocks fail loudly (`scena.materialisation.unsupported_with_blocks`); as-blocks flatten.

### Runtime / WS-3 / replay

- `DefaultStageExecutor._execute_stage` dispatches by `stage_type` (:644–690); tool stages loop invocation rows **sequentially** (:2298–2462) — the only per-stage statement-stream precedent.
- WS-3 binding: `_lookup_path` (:7260–7280) dot-split walk; `WS6C_SEQUENCE_INDEX_RE = r"^(0|[1-9][0-9]*)$"` (:98) applies numeric dotted segments against lists/tuples only; `WS3A_MARKER_RE` (:253) recognises `${…}` markers; roots pinned `WS3A_BINDING_ROOTS` (:254); explicit null and missing are **indistinguishable** at lookup — both → `binding.reference.unresolved_path` (:6524) (frozen WS-3 semantics; AD-10 chose omission + presence indicators, not null-sentinel changes). `_resolve_binding` sources (:5328–5391) already include a `stage_locals` channel plus `authored_value` — an existing additive extension point.
- Parallel/WS-4: `_execute_parallel_block_stage` (:2495–2843) with forked RuntimeState and `ParallelCoordinator.join`; governance admission sits downstream of X.9 envelope composition (:1432–1489, :221–235).
- Transition router already supports **predicate routes** (`transition_router.py` :109–170 with `predicate_evaluator.py`) — stage-granularity conditionals have an existing home; statement-level conditionals do not.
- Journal/replay: `AcceptedOutputRecord` (schema `accepted-output-journal:2`; identity `(execution_id, stage_id, invocation_index, persona_name, persona_version, input_hash, schema_identity)`), `CollectiveResultRecord`; `_emr_journal_collective_result` :1290–1417 (call site :5078–5096). Replay runs provider-simulation (default) or journal-backed (`_run_journal_backed_replay` :535+; governance revalidated; zero provider calls; deterministic `AcceptedOutputSelection` reuse identity). **Gap: stage-result reconstruction is per-accepted-output reuse, not a full binding re-walk** — lexical bindings and selected branches need explicit reconstruction carriage (see LANG-D12).
- Error taxonomy: `error_registry.py` is frozen for `E-…` families/prefix classification only; `runtime.*`/`binding.*` codes are scattered string literals without a central registry. **No `runtime.stage.provider_timeout` code exists**; the provider-layer taxonomy lives in `chorais/providers/models.py:39` (timeout is a provider-layer concept) and the termination catalog in `orchestration_surface.py:11936`.

---

## LANG-D02 — `strategy` and Keyword-Surface Reconciliation

### Empirical confirmation (this cycle, read-only parse checks)

Using a document modelled on the accepted fixture `tests/fixtures/cluster/ws6c_cluster_live.chord`:

| Authored form | Result |
|---|---|
| `consensus_behaviour { agreement { procedure: "majority_agreement" … } }` (accepted WS6-C style) | **PARSE OK** |
| `consensus_behaviour { conflict_resolution { strategy: fail_explicit } }` (proposed WS6-D authoring) | **PARSE FAIL** — `mismatched input near 'strategy' expected '[', '}'` |
| `consensus_behaviour { conflict_resolution { max_rounds: 0 } }` (control) | **PARSE OK** |

The failure is specific to the `strategy` keyword. Root cause confirmed in `Chord.g4`: `STRATEGY : 'strategy'` exists (:1158) and is consumed by the parallel strategy clause (:489), but is absent from the `mapKey` alternatives (:958–1052). This matches the D1 report finding exactly.

### Smallest compatible correction

**Add a single alternative `| STRATEGY` to the `mapKey` production** in (a) the inline `grammar_text` of `scripts/generate_chord_g4_from_spec.py` and (b) `spec/chord.ebnf`, in lockstep. No lexer change, no new token, no production removal, no reserved-word relaxation beyond this one keyword.

- Reconcile-guard impact: **G1** keyword-surface equality (both surfaces change together — satisfied by lockstep edit); **G3** reserved-words pin (STRATEGY is already in the reserved set — its use *as a map key* does not add a reserved word); **G4** mapkey/reference keyword parity (adding STRATEGY to mapKey extends reference to accept `strategy` as a path segment — accepted consequence of parity, consistent with how `WITH`/`PARALLEL`/`GOTO` already behave).
- Fixture impact: none — no accepted fixture authors `strategy` as a map key today (the parallel strategy clause is a distinct production and is unaffected).

### Keyword-surface lesson applied to D2-wide tokens

The D1/D2 lesson generalises: **every new keyword token introduced by D2 must also be added to the `mapKey` alternatives** (or an explicit documented exclusion recorded), otherwise the same authoring failure recurs. This is codified in the consolidated plan (LANG-D14) as a mandatory step of the token-delta procedure.

### Token-delta table (all D2-proposed capabilities)

| Token | Already exists? | Required for | Guard impact |
|---|---|---|---|
| `STRATEGY` | Yes (:1158) | strategy map key (LANG-D02) | mapKey alternative only |
| `WHERE` | No | predicate-filtered uses (LANG-D03) | new token + mapKey alternative + EBNF + G3 pin update |
| `SELECT` | No | predicate-filtered uses (LANG-D03) | same |
| `POLICY` | No | selection-policy reference (LANG-D03) | same |
| `LET` | No | `let` (LANG-D04) | same |
| `DEFINE` | No | `define` (LANG-D05; conditional) | same |
| `IF` / `ELSE` | No | `if` / `else` (LANG-D07) | same |
| `FOR` / `EACH` / `IN` | No | `for each` (LANG-D08; conditional) | same; `IN` collides with no existing token |
| `ON` / `ERROR` | `ON_ERROR` exists as one token | `on error` (LANG-D09; design-only) | reuse `ON_ERROR` or add `ON`+`ERROR`; adjudicated at implementation gate |
| `EQ` (`==`) / `NEQ` (`!=`) / `LT` (`<`) / `LTE` (`<=`) / `GTE` (`>=`) / `AND` / `OR` / `NOT` | No | typed expressions (LANG-D06) | new operator tokens; LT collides with no existing use of `<` outside interpolation |

Notes: `>` already exists as `GT` (header/arrow usage) — expression usage of `>` reuses it. `<`, `<=`, `==`, `!=` do not exist today and are unambiguous additions. `WIDE_NUMBER` already carries the signed/exponent numeric literal set needed by expressions; `NUMBER_LITERAL` remains version-shaped.

---

## LANG-D03 — Predicate-Filtered `uses` and Selection-Policy Design

### Boundary preservation (mandatory)

- Registry implementations remain **unchanged** (stewardship + policy steward only).
- Candidate **discovery**, predicate **filtering**, and Candidate **Selection Process** (CSP) remain separate operations; the authorised consumer-side applies predicates and policies at resolution time.
- No inline arbitrary ranking, no silent random selection, no implicit first-match. Ambiguous selection fails explicitly.

### Proposed grammar (actual proposal, replacing the conceptual illustration)

```
uses {
    persona Reviewer@1.0.0
        where capability == "review"
        select policy "highest_compatible@1.0"
        as Rev
}
```

Productions (conceptual names, exact spellings at implementation):

```
usesEntry   : useKind nameWithVersion predicateClause? policyClause? aliasClause?
predicateClause : WHERE expression
policyClause    : SELECT POLICY STRING_LITERAL
aliasClause     : AS IDENTIFIER
```

- `predicateClause` reuses the LANG-D06 typed expression production — one expression grammar, no second evaluation dialect.
- `select policy` accepts **only a versioned string literal policy reference**. Inline ranking expressions in `select` are grammatically impossible (the production admits no expression body), which enforces the no-inline-ranking rule at the grammar level.
- New tokens: `WHERE`, `SELECT`, `POLICY` (token-delta table above).

### Carriage and identity

- Authored predicates ride in EffectiveIR on the uses entry (additive field), then into the resolution contract; the PPRST reserved-predicate slot `{expression: null, status: "reserved"}` is the designated downstream carriage target for schemas that expose it.
- Predicate carriage and selection-policy reference must sit **outside** the `canonical_entry_identity` hashed payload (same rule as the sanctioned additive-carriage precedent, PPRST comments :198–208), so that authored predicates do not change registry-object identity hashes; they do participate in resolution-event provenance.
- `member_resolution_logical_id` continues to exclude ordering/selection/version (:3366–3391) — predicate filtering and policy selection are **resolution events**, not identity inputs.
- PPRST stable logical member identities are preserved; filtering narrows the candidate set, it never rewrites identity.

### Selection semantics

- Candidate discovery returns an attributable **Candidate Set** (source registry objects, filter predicate identity, evaluation results).
- Selection policies are versioned string references resolved by the consumer's authorised policy registry; unknown policy identity fails explicitly before dispatch (`INVALID_CONFIGURATION` posture — pre-dispatch failure, consistent with the WS6-D outcome taxonomy).
- Ordering is deterministic: candidate ordering is fixed by (registry order, then logical identity); policy evaluation is a pure function of the candidate set.
- Ambiguity (policy returns multiple equally-ranked candidates without a deterministic discriminator) fails explicitly at resolution.
- Historical replay performs **no rediscovery**: resolution events (candidate set, filter result, selection) are journalled at first resolution and replayed from the journal (zero-provider-call replay preserved).

---

## LANG-D04 — Immutable Lexical Binding Contract (`let`)

### Semantics

```
let decision = stages.Deliberate.collective_outcome.decision
```

- **Immutable**: bound once in its lexical scope; reassignment in the same scope is an authored-contract validation failure (no mutation exists anywhere in the model).
- **Lexically scoped**: visible in the containing scope and nested scopes; no forward references (binding must textually precede use; forward reference is a validation failure).
- **No implicit publication**: `let` never escapes its scope chain; cross-scope value movement is `define`'s concern (LANG-D05).
- **Deterministic evaluation**: the initialiser is a typed expression (LANG-D06) or a WS-3 reference path; evaluation has no side effects.
- **Missing-reference failure**: unresolved paths fail explicitly (existing `binding.reference.unresolved_path` semantics; no null sentinel — AD-10 boundary respected).

### Scope model (shared with LANG-D11)

| Scope kind | Established by | Lifetime |
|---|---|---|
| Programme scope | programme envelope | whole execution |
| Scena scope | scena declaration | scena execution |
| Stage scope | stage declaration | stage execution |
| Branch scope | each `if`/`else` arm | the arm's execution |
| Iteration scope | each `for each` iteration | one iteration |
| Handler scope | each `on error` handler | handler execution |

Nested scopes may **shadow** outer bindings (read-only shadowing — the outer binding is unmodified). Shadowing of a binding by an identical name in a nested scope is permitted; shadowing of a WS-3 root name is **prohibited**.

### PPRST separation (controlling commission §14)

- Lexical variables resolve in a **strictly disjoint namespace** from PPRST Registry symbols and from the pinned WS-3 roots (`WS3A_BINDING_ROOTS` :254). Authored `let`/`define` names must not collide with `stages`, `inputs`, `joins`, `cluster`, or any root/pinned symbol; collision is a validation failure.
- PPRST resolves authored member and Registry-object identities; lexical scope resolves local values. One may **reference** the other (a lexical binding's initialiser may read a WS-3 path; an expression may mix both), but resolution flows through the **single** WS-3 binding resolver.
- **No second binding resolver is introduced.** The lexical binding table is added as an additional source consulted by the existing `_resolve_binding` source chain (the `stage_locals` channel at :5328–5391 is the existing extension point). Lookup precedence is deterministic: WS-3 roots first (unshadowable), then lexical chain innermost-outward, then the existing source order.

### Runtime carriage

- Stage-scope bindings materialise in the existing `stage_locals` channel as immutable entries; branch/iteration/handler scopes extend the table with scope identity (LANG-D11), never mutating parent entries.
- Binding publications are journalled in the accepted-output journal as versioned lexical-scope records (LANG-D12) so replay can reconstruct bindings without re-walking providers.

---

## LANG-D05 — Published Binding and Scope-Elevation Contract (`define`) — DESIGN ONLY

```
define decision = stages.Deliberate.collective_outcome.decision
```

`define` publishes an immutable binding to subsequent eligible scopes. It is **not** mutable global assignment and must never be implemented as one.

### Design determinations (advisory, for Authority adjudication)

| Question | Proposed determination |
|---|---|
| What scope receives the publication? | The **enclosing authored scope** of the `define` (stage scope if inside a stage; scena scope if at scena level). Publication to programme scope is not proposed for MVP. |
| When does it become visible? | At the completion of the enclosing construct's evaluation point — `define` inside a branch/iteration/handler publishes **at construct completion**, not during. This prevents mid-construction partial publication and keeps parallel execution deterministic. |
| Can a nested branch publish? | Yes, at construct completion, subject to the duplicate rule. |
| Can a loop publish? | **Not silently.** A `define` inside an iteration SHALL NOT overwrite a wider-scope binding (controlling commission §8 preferred restriction). Loop publication requires an explicit aggregation/collection contract — separately defined, separately authorised. |
| Duplicate definitions | Explicit authored-contract validation failure (duplicate name in the same publication scope). No last-write-wins. |
| Parallel execution | Publication inside a parallel block is **prohibited** in the proposed contract — parallel forks copy state and would make publication order non-deterministic; deterministic alternative is post-join aggregation via the existing WS3-B join-result machinery. |
| Journalling | Publications are journalled as versioned lexical-publication records (LANG-D12); replay reconstructs publications from the journal. |
| Shared mutable state | None — the publication table is immutable-once-written; writes are construct-completion events, never concurrent. |
| New frozen public contract? | **Yes** — publication across scena boundaries would touch the declared-composition/WS3-B surface. This is precisely why `define` is recommended for a separate Authority decision rather than the MVP subset. |

### Recommendation

`define` is **design-complete but implementation-gated**: recommend *separate language-evolution sub-workstream* (LANG-D16). The MVP subset does not require it; its hazard surface (loop overwrite, parallel publication, frozen-contract touch) is disproportionate to WS6-D acceptance value.

---

## LANG-D06 — Typed Expression Grammar and Evaluator Design

### Grammar (proposed)

```
expression     : orExpr
orExpr         : andExpr (OR andExpr)*
andExpr        : notExpr (AND notExpr)*
notExpr        : NOT notExpr | comparison
comparison     : additive ((EQ | NEQ | LT | LTE | GT | GTE) additive)?
additive       : primary
primary        : BOOLEAN_LITERAL | NUMBER_LITERAL | WIDE_NUMBER | STRING_LITERAL
               | NULL_LITERAL | reference | LPAREN expression RPAREN
```

- Precedence: `or` → `and` → `not` → comparison → primary. Parentheses group. No arithmetic operators in the MVP subset (the commission's operator schedule lists equality/ordering/boolean/grouping only — arithmetic is not authorised scope; `additive` is a structural level reserved for later extension).
- New tokens per the LANG-D02 table: `EQ`, `NEQ`, `LT`, `LTE`, `GTE`, `AND`, `OR`, `NOT` (`GT` exists).
- **Reuse-not-replace**: the existing grammar has no expression production to extend, so this is an additive production set; the existing `value` production and all existing parse behaviour are untouched (no fixture regression surface).

### Semantics (mandatory)

- **No implicit coercion**: operands of `==`/`!=`/ordering operators must be type-compatible; mismatched types are explicit evaluation errors, never silently false.
- **No implicit truthiness**: `if` conditions must be Boolean-typed (LANG-D07); a non-Boolean condition is an evaluation error.
- **No side effects, no function calls, no assignment inside expressions.**
- **Deterministic evaluation**: left-to-right operand evaluation; short-circuit `and`/`or` is specified (deterministic and avoids evaluating the right operand when the left decides) — evaluation order is journalled for attributable negative paths.
- **Bounded complexity**: validator enforces maximum expression depth and maximum operand count (proposed constants recorded at implementation); exceeding them is `expression.complexity_exceeded` (proposed validator code, dotted convention).

### AST/IR representation

- AST node: `{'type': 'expression', 'op': …, 'operands': […]}` (dict-visitor convention).
- IR: `ExpressionIR(op, operands)` joining the `ValueIR` family additively; evaluation in the stage executor's condition/binding path, reusing `ReferenceIR` resolution through the single WS-3 resolver.
- Numeric comparison uses `WIDE_NUMBER`'s signed/exponent literal set; `NUMBER_LITERAL` remains version-shaped (unchanged).

---

## LANG-D07 — Conditional Execution Design (`if` / `else`)

```
let decision = stages.Deliberate.collective_outcome.decision

if ${decision.reached} {
    tool greet(value: "Decision reached", provider_id: "probe@0.1.0")
} else {
    tool greet(value: "No consensus", provider_id: "probe@0.1.0")
}
```

### Two lowering options assessed

**Option (a) — statement-level row kind (recommended for intra-stage conditionals).**
Stage invocation rows (`{kind, target, arguments, source_order}`, `chorais/scena/ast.py` :557–563) gain a conditional statement kind carrying the condition expression and the two branch row-groups. The tool stage's sequential row loop (:2298–2462) is the existing statement-stream precedent and executes the selected branch's rows in `source_order`. Properties achieved:

- Condition evaluated once, typed Boolean (LANG-D06); non-Boolean → explicit evaluation failure.
- **Exactly one branch executes; the unselected branch makes zero provider/tool calls** — guaranteed structurally because unselected rows are never dispatched (no scheduler speculation, no cleanup calls).
- Governance applies to the selected branch's executable rows through the existing admission path.
- Branch-local `let` bindings live in a branch scope (LANG-D04) and do not leak.
- Branch selection is attributable: the evaluated condition value, the branch identity, and branch provenance are journalled (LANG-D12).
- Replay preserves the selected branch: the journalled condition value selects the same branch deterministically on replay; no re-evaluation against provider state.

**Option (b) — stage-level predicate transitions (already exists).**
The transition router already supports predicate routes (`transition_router.py` :109–170, `predicate_evaluator.py`); `when`-style stage-to-stage conditionals for stage-granularity branching need **no grammar change** and are outside D2 scope except as a documented existing capability.

### Architectural determination (controlling commission §10 question)

Conditional execution **can** be lowered into the accepted Scena execution model **without introducing a second scheduler**: Option (a) reuses the sequential invocation-row stream inside the existing stage executor; no parallel scheduling construct is created. WS-4 parallel semantics are untouched — `if` inside a parallel block is prohibited in the proposed contract for the same determinism reason as `define` (LANG-D05).

### Mandatory requirements checklist

| Requirement | Disposition |
|---|---|
| Conditions evaluate to Boolean | enforced by typed expression evaluation |
| Exactly one branch executes | structural (row dispatch) |
| Unselected branch zero provider/tool calls | structural |
| Governance on selected branch | existing admission path |
| Branch-local bindings don't leak | branch scope |
| Branch decisions attributable | journalled condition value + branch identity |
| Replay preserves selected branch | journalled value selects branch deterministically |
| Missing/invalid conditions fail explicitly | binding/evaluation error path |
| No implicit truthiness | LANG-D06 |
| WS-4 coordination preserved | parallel-block `if` prohibited; existing parallel machinery untouched |

New tokens: `IF`, `ELSE` (token-delta table).

---

## LANG-D08 — Bounded Iteration Design (`for each`) — DESIGN AND SCOPE ADJUDICATION

```
for item in ${stages.Deliberate.members.Rev.outputs} {
    let score = ${item.confidence}
    if ${score} >= 0.75 {
        tool greet(value: "Accepted", provider_id: "probe@0.1.0")
    }
}
```

### Design determinations

- **Finite input collection**: the iteration source must resolve to a sequence (`ListIR` / list-valued binding); non-sequence sources fail explicitly.
- **Explicit iteration ceiling**: authored `max_iterations` bound (validator-enforced; proposed default recorded at implementation); exceeding it is an explicit iteration failure — no silent truncation.
- **Deterministic ordering**: sequence order; no implicit sorting.
- **Fresh lexical scope per iteration**; iteration variable immutable within the iteration; iteration index exposed only via an explicitly authored binding (no hidden loop counter symbol — avoids PPRST namespace collision).
- **No shared mutable state**: bindings created in an iteration do not escape (LANG-D04); publication out of a loop requires the LANG-D05 aggregation contract.
- **Governance per executable action**: each iteration's dispatched rows pass the existing governance admission path; per-iteration provenance (iteration index, source element identity) is journalled.
- **Replay**: per-iteration outcomes replay from the journal; iteration count is reconstructible from the journalled source length.
- **Unbounded `while` excluded** (mandatory).

### Scope recommendation

`for each` is **design-complete but not in the preferred minimum subset** (controlling commission §20 lists it as a conditional candidate). Recommendation: *separate language-evolution sub-workstream*, immediately after the MVP subset. Rationale: its statement-stream lowering is a straightforward generalisation of LANG-D07 Option (a), but it multiplies the governance/journal/replay evidence surface (per-iteration records) and its absence does not block WS6-D acceptance.

---

## LANG-D09 — Error-Handling Design (`on error`) — DESIGN ONLY, SEPARATE IMPLEMENTATION GATE

```
on error runtime.stage.provider_timeout {
    tool greet(value: "Provider unavailable", provider_id: "probe@0.1.0")
}
```

### Grounded findings (important corrections to the commission's illustration)

- **`ON_ERROR` already exists** as a lexer token (:1126) and as a `TransitionAST` kind (`on_error`, ast :1636–1660) — a goto-style transition form already in the grammar. The proposed statement-level handler must be designed **alongside** this existing transition kind, not conflate with it. The existing transition form and its runtime semantics must be verified against the transition router at the implementation gate before any grammar proposal is frozen.
- **No `runtime.stage.provider_timeout` code exists.** The commission's example code is hypothetical. The real taxonomy: provider-layer failure modes live in `chorais/providers/models.py:39` (timeout is a provider-layer concept); the termination catalog lives in `orchestration_surface.py:11936`; `error_registry.py` is frozen for `E-…` families/prefix classification; `runtime.*`/`binding.*` codes are scattered literals with no central registry. **Canonical error-code matching therefore requires a code-taxonomy consolidation step** (a canonical catalogue of matchable `runtime.stage.*` codes derived from the real provider/termination taxonomy) as a precondition of implementation — a design precondition, not a D0/D2 deliverable.
- **Overlaps**: Runtime Resilience (recovery/rebinding is outside WS6-D per the implementation commission §6) and standing pause #12 (unrelated to this design-only assessment; no pause is touched). The handler design must not become a recovery/rebinding route — handlers react, they do not recover.

### Mandatory semantic commitments

- Canonical error-code matching against the consolidated taxonomy; non-canonical codes fail explicitly (no catch-all).
- Explicit handler scope (handler scope kind, LANG-D04/LANG-D11).
- Deterministic handler selection: most-specific matching code wins; ties are impossible by construction (codes are unique).
- No automatic retry, no governance bypass, no silent swallowing, **no conversion of refusal into success** — the handler executes its rows and the failure record remains attributable.
- Handler selection journalled; replay preserves handler evidence.

### Critical distinction (restated from the commission)

Valid collective **non-convergence is not an exception**. `DEADLOCK`, `NO_AGREEMENT`, `MODEL_CONFLICT` are handled through ordinary conditional logic over `collective_outcome` (LANG-D07) or authorised collective-resolution procedures — never through `on error`. `on error` addresses actual execution failures only.

### Recommendation

*Design only; no implementation.* Separate implementation gate with (i) the code-taxonomy consolidation precondition, (ii) verification of the existing `on_error` transition semantics, (iii) an overlap adjudication with Runtime Resilience boundaries.

---

## LANG-D10 — Multiline Invocation Verification (EMPIRICAL, THIS CYCLE)

Verified with `parse_chord_text` against documents modelled on accepted fixtures (`tests/fixtures/runtime/ws3d/fd04_scena_output_join_selected.chord`; probe invocation syntax `tool greet(...)` — the commission's `system_probe.greet(...)` illustration is conceptual; actual accepted tool-stage invocation syntax was used).

| Authored form | Result |
|---|---|
| `tool greet(value: "Bob", provider_id: "probe@0.1.0")` (single line) | **PARSE OK** |
| `tool greet(\n value: "Bob",\n provider_id: "probe@0.1.0"\n)` (multiline, comma-separated) | **PARSE OK** |
| `tool greet(\n value: "Bob"\n)` (multiline, one arg) | **PARSE OK** |
| `tool greet(\n value: "Bob"\n provider_id: "probe@0.1.0"\n)` (two args, **no comma**) | **PARSE FAIL** — `missing token near 'provider_id' expected ')', STRING_LITERAL` |
| multiline with reversed argument order | **PARSE OK** — authored order preserved |

**Determinations:**

1. **Multiline invocation syntax is already supported.** Single-line and multiline (comma-separated) argument lists parse to **identical ASTs** — `kind`, `target`, and `arguments` are equal.
2. **Argument separator rules:** the comma is **mandatory** between arguments regardless of newlines; a newline is not an implicit separator. Malformed multiline invocations (missing comma) fail explicitly at parse time — the required fail-closed behaviour already holds.
3. **No newline sensitivity:** whitespace (including newlines) is skipped by the lexer (`WS : [ \t\r\n]+ -> skip`); argument values and ordering are unaffected. Authored argument order is preserved (no reordering; reversed-order documents round-trip as authored).
4. **Existing single-line syntax unchanged** — verified by the accepted-fixture control parse.
5. **No grammar change is proposed.** Per controlling commission §13: if already supported, no grammar change SHALL be proposed. LANG-AP10 = PASS with zero-change disposition.

---

## LANG-D11 — Unified AST/IR/Lowering Scope Model

### Lexical scope identity (one bounded representation)

Proposed additive IR structure `LexicalScopeIR`:

- `scope_id` (deterministic, derived from position — scena/stage/construct path),
- `parent_scope_id`,
- `binding_table`: ordered immutable entries `{name, initialiser (ExpressionIR/ReferenceIR), scope_id, source_order}`,
- `kind`: `programme | scena | stage | branch | iteration | handler | publication`,
- `construct_identity`: branch/iteration/handler identity for provenance,
- visibility = self + ancestors (innermost-outward resolution); shadowing permitted for lexical names only.

Carried on the ScenaAST stage/construct structures and lowered alongside invocation rows.

### Statement-stream lowering (unified model)

All four statement constructs (`let`, `if/else`, `for each`, `on error`) lower into the stage invocation-row stream as sequential row kinds (extending `{kind, target, arguments, source_order}`):

| Construct | Row kind | Execution |
|---|---|---|
| `let` | `binding` row | evaluates initialiser once, appends immutable scope entry |
| `if/else` | `conditional` row (LANG-D07) | dispatches exactly one branch row-group |
| `for each` | `iteration` row (LANG-D08) | iterates row-group with fresh scopes |
| `on error` | `handler` row (LANG-D09; design-only) | attaches handler to subsequent rows |

The sequential tool-stage row loop (:2298–2462) is the single execution precedent this model extends. `define` publication rows (LANG-D05) are design-reserved.

### PPRST / lexical separation (preserved)

- Lexical binding names and PPRST Registry symbols are **disjoint namespaces**; collision is a validation failure (proposed codes `lexical.root_collision`, `lexical.duplicate_binding`, `lexical.forward_reference`, `expression.complexity_exceeded`, `iteration.source_not_sequence`, `iteration.ceiling_exceeded` — dotted validator convention).
- One WS-3 binding resolver (LANG-D04). No second resolver. No PPRST symbol mutation.

### AST summary (dict-visitor convention, additive)

`binding_decl` (`let`/`define`), `if_statement`, `for_statement`, `on_error_statement`, `expression` — all additive node types; existing node types untouched.

---

## LANG-D12 — Runtime, Governance and Replay Impact

### Governance

- All executable rows (branch-selected, per-iteration, handler) pass the **existing governance admission path** — no new admission route, no bypass.
- `let`/`define` evaluation is non-executable (no provider/tool calls) and requires no admission; expression evaluation is pure.
- Predicate evaluation at resolution time (LANG-D03) is consumer-side and outside provider paths.

### EMR / journal

- New versioned journal records (additive, `accepted-output-journal` schema discipline):
  - `lexical-scope record`: scope identity, binding publications with evaluated values (typed), source references — enables replay reconstruction of the binding table.
  - `decision-branch record`: condition value, selected branch identity — enables deterministic branch replay.
  - `iteration record` (if LANG-D08 adopted): per-iteration index, source element identity, per-iteration outcomes.
  - `resolution-event record` (LANG-D03): candidate set, predicate result, policy selection — enables replay without rediscovery.
- These records are additive; `AcceptedOutputRecord` identity and `CollectiveResultRecord` are unchanged; tamper/missing-record rejection semantics extend to the new record classes.

### Replay — the identified gap and its closure

- **Gap (verified):** journal-backed replay reconstructs stage results by per-accepted-output reuse (`AcceptedOutputSelection` identity), **not** by re-walking the binding path. Lexical bindings and branch selections would therefore not reconstruct from the existing record classes alone.
- **Closure:** the new record classes above give replay everything needed to reconstruct the binding table and branch decisions deterministically, with **zero provider calls** and no rediscovery (LANG-D03 resolution events are journalled, not recomputed). This satisfies the controlling commission's stop-condition (replay must not rediscover).
- Recorded replay of a non-converged WS6-D outcome remains as designed in D0 (AD-10 omission + presence indicators; `decision.value` omitted; access fails explicitly).

### PPRST identity impact

- Predicate/policy carriage **outside** `canonical_entry_identity` payload → registry-object hashes unchanged.
- Resolution-event provenance is additive; `member_resolution_logical_id` semantics unchanged.
- Lexical bindings never enter PPRST identity.

### Frozen-contract boundaries respected

- WS-3 resolver: unchanged (lexical lookup rides the existing source chain).
- Explicit-null semantics: unchanged (AD-10; omission + presence indicators).
- `error_registry.py` frozen families: unchanged (LANG-D09 proposes a consolidation *design*, touching nothing).
- XM7 golden fingerprints: additive record classes are new evidence; existing record identity unchanged — fingerprint impact assessed at the implementation commission.

---

## LANG-D13 — Certified-Surface and Preservation Schedule

All digests verified against the WS6D interim drift ledger this cycle (14/14 exact match).

### Tier B — language surfaces (all required by the consolidated regeneration)

| File | Current digest | XM8 member | Required change |
|---|---|---|---|
| `spec/chord.ebnf` | `233d4220…` | No (spec pin in generator header) | predicate uses, expressions, if/else, (let/define/for/on per adjudication), bracket index, strategy mapKey — lockstep with generator |
| `scripts/generate_chord_g4_from_spec.py` | (not XM8 member) | No | inline `grammar_text` lockstep edits; spec SHA pin update |
| `chord/grammar/Chord.g4` | `8d3d3ea3…` | No (generated) | regenerated output |
| `chord/parser/generated/ChordLexer.py` | member | **Yes** | regenerated |
| `chord/parser/generated/ChordParser.py` | member | **Yes** | regenerated |
| `chord/parser/ast.py` | `408d6a90…` | verify at implementation | visitor: new node types, bracket segments, expression |
| `chord/ir/types.py` | `435d1825…` | member | `ExpressionIR`, `LexicalScopeIR`, `ReferenceIR` integer segments (if adopted) |
| `chord/ir/builder.py` | `d24664f5…` | member | new productions → IR |
| `chord/ir/validator.py` | `d5e53888…` | member | new validation codes, ceiling checks |
| `chord/ir/effective_builder.py` | `65b7096e…` | member | predicate/policy carriage, lexical scope carriage |

### Tier A — runtime surfaces (only if the MVP executable subset is authorised)

| File | Current digest | Required change |
|---|---|---|
| `chorais/runtime/stage_executor.py` | `7567ff5b…` (post-D1) | statement-row kinds, expression evaluation, branch/iteration dispatch, lexical source in `_resolve_binding` chain |
| `chorais/runtime/accepted_output_journal.py` | member | new record classes (additive) |
| `chorais/runtime/replay_contract.py` | member | serialisation of new record classes |
| `chorais/runtime/replay_harness.py` | member | reconstruction of bindings/branches from records |

### Excluded surfaces (no change proposed)

Registry implementations, `cognition/consensus/engine.py`, `persona_executor.py`, `chorus_executor.py`, provider transports, distributed runtime, `error_registry.py` (frozen), WS-3 resolver (`_lookup_path` untouched), WS-4 coordination.

### Standing-pause reconciliation

- Pause #1 (WS6-D exception, ACTIVE): covers authored institutional-role carriage; the language MVP subset operates inside the accepted canonical pathway — no new activation route is proposed (Pause #2 continuing-use confirmed).
- Pause #5 (CCE exception, ACTIVE): unaffected by language design.
- All other standing pauses: **binding; none lifted by this design**. `define`/`on error` designs flag future boundary questions but lift nothing.
- O-R10: unaffected (activation act already granted within the CCE adapter boundary; language work does not widen it).

---

## LANG-D14 — Parser-Regeneration Consolidation Plan

### Objective

**Exactly one** parser-regeneration cycle for the entire D2 implementation, eliminating the repeat-regeneration hazard the Authority identified ("avoid another parser re-freeze that solves only `strategy`").

### Consolidated cycle contents (all-or-nothing gate)

One regeneration cycle carries **every grammatical change authorised by the second D2 implementation commission**:

1. `STRATEGY` map-key alternative (LANG-D02).
2. New tokens: `WHERE`, `SELECT`, `POLICY`, `LET`, `IF`, `ELSE` (+ `EQ`, `NEQ`, `LT`, `LTE`, `GTE`, `AND`, `OR`, `NOT`) — plus, per adjudication: `DEFINE`, `FOR`, `EACH`, `IN`, `ON`/`ERROR`.
3. Productions: `predicateClause`, `policyClause`, `expression` family, `bindingDecl`, `ifStatement`, (+ `forStatement`, `onErrorStatement` per adjudication), bracket-index reference extension (LANG-D18).
4. **mapKey parity step (mandatory, codified from the D1 lesson): every new keyword token is added to `mapKey` alternatives** (or a documented exclusion), satisfying guard G4 by construction.
5. `spec/chord.ebnf` and inline `grammar_text` edited **in lockstep**; generator spec-SHA pin updated.

### Cycle procedure (per implementation commission §12.2, mandatory)

`rebuild_chord_parser.sh` → reconcile guards G1–G7 (hard gate; never auto-fix) → G4 regeneration → ast_model_v2 regeneration → ANTLR4 → chord-sanity → targeted grammar/parser/AST/IR/validator tests → **complete unit suite** → XM8 drift attribution (generated lexer/parser are XM8 members; interim ledger entries) → remediate and rerun on failure → record the final green baseline.

### Structural safeguards

- **All-or-nothing**: the regeneration gate accepts only a complete change-set; partial grammar states are rejected by construction (single commit boundary at the implementation milestone).
- **No silent executable syntax**: grammar accepted at cycle N must have its runtime contract implemented in the same authorised milestone set (Approach C posture, controlling commission §15). Any construct whose runtime lags is fail-closed by validator until its milestone (Approach B fallback posture, explicitly recorded if adjudicated).
- Design-only constructs (`define`, `for each`, `on error`, computed indexing) are **grammar-reserved only if** the Authority opts for reservation; default proposal is exclusion from the cycle to keep the regeneration minimal (no unimplemented syntax enters the lexer).

---

## LANG-D15 — Proposed Implementation Milestones and Acceptance Tests

Contingent on the second D2 implementation commission. Proposed sequencing (each milestone = tight blast-radius regression per §12.1; the single regeneration milestone triggers §12.2 full suite):

| # | Milestone | Content | Mandatory acceptance |
|---|---|---|---|
| L1 | Consolidated grammar + regeneration | LANG-D02 + LANG-D14 cycle; validator fail-closed for not-yet-executing constructs (if any reserved) | full suite; guards G1–G7; chord-sanity; XM8 ledger |
| L2 | Predicate-filtered uses + selection carriage | LANG-D03 carriage through IR/effective_builder; consumer-side filter/policy execution | candidate-set evidence; ambiguity fail-closed; replay-no-rediscovery tests |
| L3 | Typed expressions + `let` | LANG-D04/D06 evaluation; lexical scope table; `_resolve_binding` source extension | typed-error negative paths; immutability; no-coercion tests |
| L4 | `if` / `else` | LANG-D07 row-kind lowering + execution + journalling | exactly-one-branch; zero-call-unselected; branch replay determinism |
| L5 | Bracket indexing | LANG-D18 normalisation + negative paths | out-of-range/missing fail; WS-3 dotted-index equivalence tests |
| L6 | (adjudicated) `define` / `for each` / `on error` | per LANG-D05/D08/D09 determinations | per-construct acceptance designed at the gate |

### Proposed acceptance fixtures (deterministic + negative)

- F-L1: strategy-as-map-key cluster config parses and carries (control: D2 probe above now green).
- F-L2a: predicate uses filters candidates; candidate set journalled; selection deterministic.
- F-L2b: ambiguous selection fails explicitly; unknown policy fails pre-dispatch.
- F-L3a: `let` immutable; shadowing permitted; WS-3-root shadowing rejected.
- F-L3b: type-mismatch `==` fails explicitly; forward reference fails.
- F-L4a: if/else executes exactly one branch; unselected branch zero provider calls (asserted via provider-call count).
- F-L4b: non-Boolean condition fails explicitly; journalled branch replays identically.
- F-L5a: `${a.b[0].result}` ≡ `${a.b.0.result}` typed value equality.
- F-L5b: out-of-range index, malformed index (`[01]`, `[-1]` — the latter grammatically impossible), numeric-mapping-key ambiguity each fail explicitly.
- F-L6x: per adjudicated constructs.

---

## LANG-D16 — Scope Allocation and Authority Decision Register

| Capability | Recommendation | WS6-D-acceptance necessity | Register note |
|---|---|---|---|
| LANG-01 `strategy` map key | **IMPLEMENT IN WS6-D D2** | Yes — WS6-D conflict-resolution authoring requires it (D1 finding) | smallest correction; part of consolidated cycle |
| LANG-02 predicate-filtered uses | **IMPLEMENT IN WS6-D D2** | Yes — mandatory WS6-D capability (implementation commission §6) | one expression grammar shared with LANG-06 |
| LANG-03 selection-policy reference | **IMPLEMENT IN WS6-D D2** | Yes — CSP mandatory | versioned string reference only |
| LANG-04 `let` | **IMPLEMENT IN WS6-D D2** | Strong value — calling-Scena decision inspection (D0 outcome contract) is materially better authored with it | MVP subset |
| LANG-06 typed expressions | **IMPLEMENT IN WS6-D D2** | Yes — `where` predicates and `if` conditions require them | bounded operator subset; no arithmetic |
| LANG-07 `if`/`else` | **IMPLEMENT IN WS6-D D2** | Strong value — downstream non-convergence consumption (D0 §6.2) is the motivating consumer | row-kind lowering |
| LANG-18 literal bracket indexing | **IMPLEMENT IN WS6-D D2** | Strong value — addendum-preferred MVP; normalisation-only change | addendum D-2 |
| LANG-29 computed indexing | **DESIGN ONLY, NO IMPLEMENTATION** | No | assessed feasible via expression reuse; creates in-path evaluation coupling — separate Authority decision |
| LANG-05 `define` | **SEPARATE LANGUAGE-EVOLUTION SUB-WORKSTREAM** | No | design-complete; frozen-contract touch + loop/parallel hazards |
| LANG-08 `for each` | **SEPARATE LANGUAGE-EVOLUTION SUB-WORKSTREAM** | No | design-complete; per-iteration evidence surface |
| LANG-09 `on error` | **DESIGN ONLY, NO IMPLEMENTATION** (separate gate) | No | code-taxonomy precondition; Runtime-Resilience overlap; existing `on_error` transition semantics to verify |
| LANG-10 multiline invocation | **NO CHANGE NEEDED** | n/a | verified supported (LANG-D10) |
| LANG-30 numeric literals (integer/number) | **VERIFY-AND-PRESERVE — NO CHANGE NEEDED** | No — numeric configuration is implemented behaviour (LANG-AP43) | addendum-02: typed comparison rides LANG-06/07 evaluator with three design additions (Chord-type dispatch, finite check, numeric-equivalence contract) — no separate milestone, tokens, or regeneration content (LANG-D19) |

**Minimum executable subset (recommended, matching Authority preference):** `strategy` + predicate-filtered uses + selection-policy carriage + `let` + typed expressions + `if`/`else` + literal bracket indexing.

**Features requiring separate Authority:** `define`, `for each`, `on error` implementation; computed indexing; any arithmetic-operator extension; scena-scope `define` publication (frozen-contract touch).

---

## LANG-D17 — Final Readiness Recommendation

**READY FOR A CONSOLIDATED WS6-D D2 IMPLEMENTATION COMMISSION**, subject to the Authority decisions in the register above.

Basis:

1. All 44 design gates evidenced (LANG-AP01..AP44, including the addendum-01 ordinal-index gates and the addendum-02 numeric gates); no stop condition encountered.
2. The D1 `strategy` finding is confirmed empirically **and** its correction is minimal (one mapKey alternative) — bundled into one consolidated regeneration with the MVP subset, eliminating repeat re-freeze risk.
3. Multiline invocations are verified supported — zero grammar change needed there.
4. The unified scope/lowering model rides the existing sequential invocation-row precedent and the existing `stage_locals` resolver channel — no second scheduler, no second WS-3 resolver, no frozen-contract change in the MVP subset.
5. The one replay gap (binding-table reconstruction) has a designed closure via additive journal record classes.
6. `define`/`for each`/`on error` are design-complete with hazards explicitly bounded and routed to separate gates.

Residual risks (see LANG-D16 register + LANG-D13 surface schedule): generated lexer/parser are XM8 members — the regeneration cycle necessarily produces ledger entries (expected, attributable drift); validator-code proliferation must stay within the dotted convention; `on error` cannot proceed without the code-taxonomy consolidation.

---

## LANG-D18 — Ordinal Index Parsing, Evaluation and WS-3 Compatibility (Addendum)

### Proposed grammar

Extend the reference production additively (bracket segments interleaved with dotted segments):

```
reference     : mapKey pathSuffix*
pathSuffix    : DOT mapKey | LBRACKET NUMBER_LITERAL RBRACKET
```

- Only `NUMBER_LITERAL` (unsigned, version-shaped `INT ('.' INT)?`) is admitted inside brackets; a fractional literal (`[1.0]`) fails at parse time; negative and computed indices are **grammatically impossible** in the MVP form (no `-` or expression production inside brackets).
- Leading-zero forms (`[01]`): `NUMBER_LITERAL`'s `INT` fragment admits `01`; normalisation therefore applies the existing runtime rule `WS6C_SEQUENCE_INDEX_RE = r"^(0|[1-9][0-9]*)$"` at AST validation — `[01]` fails explicitly (consistent with the dotted form, which already rejects `a.b.01` at runtime).

### Normalisation strategy (smallest change — recommended)

`a.b[0].result` **normalises to the reference path `["a","b","0","result"]`** — bracket segments become integer-valued string segments in `ReferenceIR.path`. Consequences:

- **Zero WS-3 resolver changes**: `_lookup_path` dot-split semantics, `WS6C_SEQUENCE_INDEX_RE` numeric-on-list behaviour, and root pinning are reused exactly as-is. The bracket form is authoring surface sugar with identical runtime semantics.
- `${a.b[0].result}` and `${a.b.0.result}` resolve to the same typed value — the addendum's compatibility requirement is satisfied **by construction** (F-L5a).
- AST: `path` parts carry a `kind` discriminator (`field`/`index`) for validator diagnostics; IR normalises to flat segments (integer segments in `path`), keeping `ReferenceIR(path: list[str])` shape unchanged (types.py :74–122 untouched shape; only construction sites change).

### Typed field/index path semantics (addendum §2 determinations)

| Requirement | Determination |
|---|---|
| Zero-based indexing | yes — inherited from the existing dotted-index runtime rule |
| Non-negative integer indices | enforced by grammar (unsigned literal) + normalisation rule |
| Deterministic sequence access | sequence order; no implicit sorting |
| Typed field/index segments | AST `kind` discriminator; validator checks index segments land on sequences |
| Nested field/index traversal | supported by construction (`a.b[0].items[2].value` → `a.b.0.items.2.value`) |
| Explicit out-of-range failure | existing `binding.reference.unresolved_path` runtime path (no new error class) |
| Explicit missing-field failure | same |
| Negative/malformed rejection | grammar (negative impossible) + `01`-style normalisation failure |
| No implicit string/byte indexing | index segments resolve **only** against sequences; strings are never indexable |
| Numeric mapping-key ambiguity (LANG-AP30) | **an integer segment resolves ONLY against a sequence; a mapping bearing a numeric string key is explicitly rejected** (explicit failure, never reinterpreted). The existing runtime already treats literal-digit dotted segments as sequence indices — this rule is preserved and now documented as the ambiguity contract; the dotted form's behaviour is unchanged |
| Existing WS-3 references preserved | `${stages.Deliberate.members.Rev.outputs.0.statement}` remains valid and byte-identical in behaviour |
| No second binding resolver | normalisation reuses the single resolver |

### Computed indexing (LANG-AP29 — assessment only)

Feasible by admitting an `expression` inside brackets (reusing LANG-D06), **but** it couples path evaluation to expression evaluation inside the reference grammar, creates a second evaluation context within WS-3 path resolution, and weakens the "references are statically normalisable" replay property. **Recommendation: exclude from MVP; separate Authority decision** (registered in LANG-D16). If later authorised, it must journall evaluated index values for replay.

### Validator additions (proposed codes)

`reference.index_not_sequence`, `reference.index_leading_zero`, `reference.index_fractional`, `reference.numeric_mapping_key` — dotted convention, additive.

### Parser-regeneration implication

Bracket indexing joins the single consolidated cycle (LANG-D14 item 3). No separate regeneration is required or permitted for it.

---

## Gate Matrix — LANG-AP01..AP44 (all design gates; a PASS is a completed design assessment, not an implemented capability)

| Gate | Requirement | Evidence | Result |
|---|---|---|---|
| LANG-AP01 | strategy authoring limitation reconciled | LANG-D02: empirical failure reproduced (mismatched input near 'strategy'); root cause `mapKey` :958–1052 vs token :1158; minimal correction specified | **PASS** |
| LANG-AP02 | predicate-filtered uses grammar proposed | LANG-D03 productions + token table | **PASS** |
| LANG-AP03 | selection-policy reference contract proposed | LANG-D03 (versioned string literal; no inline ranking by grammar construction) | **PASS** |
| LANG-AP04 | `let` lexical binding specified | LANG-D04 | **PASS** |
| LANG-AP05 | `define` publication contract specified | LANG-D05 (design-only; hazards bounded) | **PASS** |
| LANG-AP06 | typed expression operators specified | LANG-D06 (grammar, precedence, semantics) | **PASS** |
| LANG-AP07 | `if`/`else` execution semantics specified | LANG-D07 (two lowering options; recommendation) | **PASS** |
| LANG-AP08 | bounded `for each` semantics specified | LANG-D08 (design; ceiling, fresh scope, no shared state) | **PASS** |
| LANG-AP09 | `on error` handling semantics specified | LANG-D09 (design-only; taxonomy correction; overlaps identified) | **PASS** |
| LANG-AP10 | multiline invocation behaviour verified | LANG-D10 — **empirical** parse matrix (equivalent ASTs; comma mandatory; order preserved) | **PASS** |
| LANG-AP11 | unified lexical scope model proposed | LANG-D11 (`LexicalScopeIR`; six scope kinds) | **PASS** |
| LANG-AP12 | shadowing and name resolution specified | LANG-D04/D11 (innermost-outward; root shadowing prohibited) | **PASS** |
| LANG-AP13 | PPRST/lexical-symbol separation preserved | LANG-D04/D11/D12 (disjoint namespaces; single resolver) | **PASS** |
| LANG-AP14 | AST representation proposed | LANG-D11 (additive dict-visitor node types) | **PASS** |
| LANG-AP15 | IR representation proposed | LANG-D11/D06 (`LexicalScopeIR`, `ExpressionIR`) | **PASS** |
| LANG-AP16 | validation contract proposed | LANG-D06/D11/D18 (proposed dotted codes; ceilings) | **PASS** |
| LANG-AP17 | lowering contract proposed | LANG-D11 (statement-row stream; sequential precedent) | **PASS** |
| LANG-AP18 | runtime feasibility assessed | LANG-D07/D11/D12 (row-kind execution on existing loop; `stage_locals` channel) | **PASS** |
| LANG-AP19 | governance and replay implications assessed | LANG-D12 (additive record classes; gap closure; zero-provider replay) | **PASS** |
| LANG-AP20 | certified-surface schedule prepared | LANG-D13 (Tier A/B tables with digests and XM8 membership) | **PASS** |
| LANG-AP21 | parser-regeneration consolidation assessed | LANG-D14 (one cycle; all-or-nothing; token parity step) | **PASS** |
| LANG-AP22 | milestone implementation plan prepared | LANG-D15 (L1–L6 + fixtures) | **PASS** |
| LANG-AP23 | no behavioural implementation undertaken | all checks read-only parse probes; zero file modifications outside this evidence package and governance records | **PASS** |
| LANG-AP24 | final implementation-readiness recommendation returned | LANG-D17 (READY subject to register decisions) | **PASS** |
| LANG-AP25 | bracket-index grammar specified | LANG-D18 (`pathSuffix` production) | **PASS** |
| LANG-AP26 | typed field/index AST and IR representation specified | LANG-D18 (`kind` discriminator; flat-segment IR) | **PASS** |
| LANG-AP27 | zero-based literal indexing defined | LANG-D18 (inherited runtime rule) | **PASS** |
| LANG-AP28 | nested indexing defined | LANG-D18 (normalisation by construction) | **PASS** |
| LANG-AP29 | computed indexing feasibility assessed | LANG-D18 (feasible; excluded from MVP; separate Authority decision) | **PASS** |
| LANG-AP30 | numeric mapping-key ambiguity reconciled | LANG-D18 (integer segment ⇔ sequence only; numeric mapping keys rejected explicitly) | **PASS** |
| LANG-AP31 | existing WS-3 references preserved | LANG-D18 (dotted form unchanged; bracket ≡ dotted by construction) | **PASS** |
| LANG-AP32 | invalid indices fail explicitly | LANG-D18 (out-of-range → existing unresolved path; `[01]` normalisation failure; negative/fractional grammatically impossible) | **PASS** |
| LANG-AP33 | integer literal support verified | LANG-D19: `NUMBER_LITERAL : INT ('.' INT)?` (:1090/:1217) admitted via `primitiveValue` (:935); `1`/`3` → `int` end-to-end (empirical matrix) | **PASS** |
| LANG-AP34 | floating-point literal support verified | LANG-D19: `0.75`/`0.8` → `NUMBER_LITERAL` → native `float`; exponent forms (`5e3` → `5000.0`) via `WIDE_NUMBER` | **PASS** |
| LANG-AP35 | negative numeric literal support assessed | LANG-D19: signed forms arrive as `WIDE_NUMBER` tokens (no `MINUS` token); `-0.5`/`-2` typed `float`/`int`; no unary-minus production proposed (binary arithmetic excluded) | **PASS** |
| LANG-AP36 | numeric AST/IR type preservation specified | LANG-D19: `_parse_number` (ast.py :247) `'.' or 'e'`→`float` else `int`; `NumberIR(value: float \| int)` (types.py :94); empirical matrix shows **no stringification** at any pipeline stage | **PASS** |
| LANG-AP37 | typed numeric comparison contract specified | LANG-D19: `== != < <= > >=` (EQ/NEQ/LT/LTE/GTE new, GT reused); IEEE exact comparison, no epsilon; deterministic and journalled | **PASS** |
| LANG-AP38 | mixed integer/number semantics specified | LANG-D19 numeric-equivalence contract (D2 determination, per addendum §3): `integer` ↔ `number` compare numerically — `3 == 3.0` → `true`, `0.8 < 1` → `true` | **PASS** |
| LANG-AP39 | no implicit string/Boolean coercion | LANG-D19: evaluator MUST dispatch on the Chord type model, never Python `isinstance` (`True == 1` is `True` in Python); `"0.8" == 0.8`, `true == 1`, `0.8 > "0.7"` → explicit type errors (F-N2/F-N3) | **PASS** |
| LANG-AP40 | NaN/infinity and overflow handling specified | LANG-D19: NaN/inf not authorable as literals (token level) — **but `_parse_number("1e400")` returns `inf` silently (critical finding)**; closed by `math.isfinite` finite check → `expression.literal_not_finite` (validation change, not grammar) | **PASS** |
| LANG-AP41 | numeric WS-3 binding compatibility assessed | LANG-D19: `_lookup_path` returns stored objects typed; numeric dotted segments already index lists (`WS6C_SEQUENCE_INDEX_RE`); interpolation stringifies (existing), direct binding preserves type; **no resolver change** | **PASS** |
| LANG-AP42 | numeric EMR/replay preservation assessed | LANG-D19: JSON round-trip preserves `int`/`float` distinction; only hazard is non-finite values (`Infinity`/`NaN` non-standard JSON) — closed by the finite check, making numeric journal round-trip bit-faithful | **PASS** |
| LANG-AP43 | existing numeric configuration compatibility verified | LANG-D19: `temperature: 0.8` class literals valid today; precedents `weights { base { logical_structure: 1.0 … } }` (`cluster_materialisation_consensus.chord:71`), `delay: 0.6` (fd04); typed consumers verified (`providers/models.py:155`, `orchestration_surface.py:10764–10766`, `delegated_provider.py:148`, `ollama_workspace_bridge.py:114`) | **PASS** |
| LANG-AP44 | parser-regeneration and certified-surface impact assessed | LANG-D19: **no new tokens**; expression `primary` must admit `NUMBER_LITERAL` + `WIDE_NUMBER`; comparison tokens join the single consolidated LANG-D14 cycle; certified-surface list identical to LANG-D13 (finite check lives in already-listed surfaces) | **PASS** |

**LANG-AP01..AP32: 32/32 PASS.** **LANG-AP33..AP44: 12/12 PASS** (NUMERIC-LITERALS-AND-TYPED-COMPARISON-ADDENDUM-02). **LANG-AP01..AP44: 44/44 PASS.**

---

## LANG-D19 — Numeric Literals, Floating-Point Evaluation and Typed Comparison Assessment (NUMERIC-LITERALS-AND-TYPED-COMPARISON-ADDENDUM-02)

### Existing grammar and lexer findings (implemented behaviour, verified)

- **Integer literals: SUPPORTED.** `NUMBER_LITERAL : INT ('.' INT)?` (`INT = [0-9]+`, :1090/:1217) is admitted by `primitiveValue` (:935), hence valid wherever `value` is valid — config map entries, list elements, invocation arguments.
- **Decimal floating-point literals: SUPPORTED.** `0.75`, `0.8` lex as `NUMBER_LITERAL` and parse to native `float`.
- **Negative numeric literals: SUPPORTED via `WIDE_NUMBER`** (:1219, `('+','-')? INT ('.' INT)? ([eE][+-]? INT)`) — signed and exponent forms (`-0.5`, `5e3`, `1.25e-2`) parse to native `float`. **No standalone `MINUS` token exists**; negatives arrive as `WIDE_NUMBER` tokens (relevant to expression design below).
- **Lexer precedence (verified behaviour):** for equal-length matches ANTLR prefers the earlier rule, so `0.8` → `NUMBER_LITERAL`; longest-match gives `5e3`/`-0.5` → `WIDE_NUMBER`; `version : NUMBER_LITERAL (DOT NUMBER_LITERAL)*` (:1083) keeps versions unsigned and version-shaped — untouched.
- **AST type conversion (implemented):** `visitPrimitiveValue` → `_parse_number` (ast.py :247, :2023–2026) — `'.' or 'e'` → `float`, else `int`; **`0.8` is preserved as a number, never a string.** Fallback returns raw text on exception, but the fallback is unreachable from the lexer (grammar-constrained input).
- **IR typing (implemented):** `convert_value` dispatches `int/float → NumberIR` (builder :~3105); `NumberIR(value: float | int)` (types.py :94); `convert_number` (:3184) re-coerces defensively. `"0.8"` (quoted) stays `StringIR` — the type boundary is the quote, not the content.
- **Comparison operators: DO NOT EXIST.** No `==`, `!=`, `<`, `<=`, `>=` tokens or productions anywhere (confirmed LANG-D02); `GT '>'` exists for header/arrow syntax only. Typed comparison is **proposed design**, not implemented behaviour.
- **Integer-to-float comparison: N/A today** (no operators); proposed contract below.

### Empirical type-preservation matrix (this cycle, read-only probes)

Parsed a fixture-shaped document (cluster config block + tool invocation) through `parse_chord_text` and the full `chord_to_scena` pipeline:

| Authored literal | AST type | CanonicalScena `to_dict()` type |
|---|---|---|
| `0.75` / `0.8` | `float` | `float` |
| `1` / `3` | `int` | `int` |
| `-0.5` / `-2` | `float` / `int` | `float` / `int` |
| `5e3` | `5000.0` `float` | `5000.0` `float` |
| `true` / `null` | `bool` / `None` | `bool` / `None` |

**No stringification at any pipeline stage.** Numeric values survive parse → AST → FileIR/EffectiveIR → ScenaAST → expand → canonicalise → canonical dict with `int`/`float` distinction intact.

### Critical overflow finding (must be closed at implementation)

`_parse_number("1e400")` returns **`inf` silently** (Python `float()` overflow semantics). NaN and textual `inf`/`nan` are **not authorable** (no such token exists — bare words in value position fall back to `StringIR`), matching the Authority's preferred policy at the token level — **but exponent overflow leaks non-finite values past the parser today**. Consequences if unaddressed: `json.dumps` emits non-standard `Infinity`/`NaN`, and journal round-trip would carry `inf`. **Design requirement:** literal parsing/validation MUST apply an explicit finite check (`math.isfinite`) — non-finite literal results fail explicitly (`expression.literal_not_finite`, proposed validator code). This is a validation change, not a grammar change.

### Critical evaluator hazard (Python `bool`/`int` conflation)

In Python, `bool` subclasses `int`: `True == 1` is **`True`**. A naive evaluator would violate the Authority's requirement that `true == 1` be `false` or an explicit type error. **Design requirement:** the expression evaluator MUST dispatch on the **Chord type model** (integer / number / boolean / string), never on bare Python `isinstance` — Chord `boolean` is never numeric.

### Numeric comparison contract (proposed design)

- Chord numeric types: `integer` (whole numbers) and `number` (finite values incl. decimals) — carried as Python `int`/`float` respectively; `NumberIR` already carries the distinction.
- Operators: `== != < <= > >=` (token table LANG-D02; `GT` reused, `EQ/NEQ/LT/LTE/GTE` new).
- **Numeric-equivalence contract (D2 determination, per addendum §3 delegation):** `integer` and `number` compare **numerically** — `3 == 3.0` → `true`, `0.8 < 1` → `true`. Rationale: deterministic (IEEE semantics on the numeric tower), matches the single `NumberIR` carriage, and keeps threshold authoring (`count > 2.5`) natural. Distinct **Chord types** (`boolean`, `string`) never participate in numeric comparison.
- **No implicit coercion:** `"0.8" == 0.8` → explicit type error; `"0.8" > "0.7"` → explicit type error (string ordering is not numeric ordering and is not authorised); `true == 1` → explicit type error (Chord boolean ∉ numeric).
- **Floating-point equality:** comparisons evaluate on stored IEEE-754 doubles, exactly — no epsilon tolerance in MVP (deterministic and replayable; `0.8 >= 0.8` → `true` because identical literals produce identical doubles). Cross-representation drift (e.g. `0.1+0.2 == 0.3`) cannot arise — **no arithmetic operators are authorised**, so compared values are always stored/transported doubles, never computed aggregates. If arithmetic is ever authorised, an exact-decimal (`Decimal`) carriage decision becomes a separate Authority question.
- **Negative zero:** `-0.0` parses (`WIDE_NUMBER`), compares equal to `0.0` (IEEE) — documented behaviour; sign is preserved in carriage; no special-case handling in MVP.
- **NaN/infinity:** not authorable as literals (token-level) **and** overflow-to-inf fails explicitly at the finite check (LANG-AP40). Non-finite values arriving from provider/journal data into a comparison fail explicitly (never silently order).
- **Determinism/replay:** comparisons are pure functions of typed stored doubles; evaluation order and operand values journalled (LANG-D12 record classes); no environmental dependence.

### Configuration compatibility (implemented behaviour, verified)

| Item | Finding |
|---|---|
| `temperature: 0.8` class values | Numeric literals are valid today wherever `value` is valid (config maps, invocation args) — accepted-fixture precedents: `weights { base { logical_structure: 1.0 … } }` (`cluster_materialisation_consensus.chord:71`), `delay: 0.6` (fd04), `temperature` runtime consumers (`providers/models.py:155` coerces `float`; `orchestration_surface.py:10764–10766` validates `isinstance(temperature, (int, float))`) |
| Reach consumers without stringification | Verified end-to-end for invocation arguments (empirical matrix above); provider bridges pass typed values (`delegated_provider.py:148`, `ollama_workspace_bridge.py:114`) |
| Carriage | Cluster/persona config numeric values ride `ClusterIR`/`PersonaIR` as `NumberIR` (the `consensus_behaviour` carriage per IMP-D05 — it does not appear in the canonical scena dict; it rides the cluster-carriage path) |
| Separation requirement (addendum §5/D-3) | Valid numeric **configuration** literals ≠ numeric **expression** support: config literals are implemented behaviour; typed comparisons/expressions remain proposed design (LANG-D06/D07 + this deliverable) — separate acceptance fixtures (F-L3b family extended with numeric negative paths) |

### WS-3 and EMR implications

- **WS-3 binding (verified by design inspection):** `_lookup_path` walks runtime state and returns stored objects **typed**; numeric dotted segments already index lists (`WS6C_SEQUENCE_INDEX_RE`). Interpolation into string context stringifies (existing, expected); direct reference binding preserves numeric type. No resolver change required by numeric support.
- **EMR/journal (verified):** JSON round-trip preserves `int`/`float` distinction (`3`→int, `3.0`→float, `0.8`→float). The **only** round-trip hazard is non-finite values (`1e400` → `Infinity`, `NaN` → `NaN` non-standard JSON) — **closed by the finite-check design requirement above**, which guarantees only finite doubles ever enter the journal, making journal round-trip bit-faithful for numeric payloads.
- **Frozen contracts:** none touched. `NumberIR` shape unchanged; WS-3 resolver unchanged; `error_registry.py` untouched; provider taxonomy untouched.

### Consolidated-grammar reconciliation (addendum §8)

- **No new tokens required** for numeric literals (NUMBER_LITERAL/WIDE_NUMBER exist). The expression `primary` production (LANG-D06) MUST admit both `NUMBER_LITERAL` and `WIDE_NUMBER` — negative literals in expression position arrive as `WIDE_NUMBER` tokens (no unary-minus production is introduced; binary arithmetic remains excluded, so no `a - b` ambiguity can arise).
- Comparison tokens (`EQ/NEQ/LT/LTE/GTE`; `GT` reused) join the single consolidated regeneration cycle (LANG-D14) exactly as already scheduled — **no additional regeneration content** beyond the existing expression-operator plan; `spec/chord.ebnf` lockstep update covers the numeric semantics documentation.
- Certified-surface impact: identical to the LANG-D13 schedule (no additional files; the finite-check is validator + AST-parse-level logic in already-listed surfaces).

### Negative-path fixtures (proposed, extending LANG-D15)

- F-N1: `1e400` (overflow) fails explicitly at validation — `expression.literal_not_finite`.
- F-N2: `"0.8" == 0.8` → explicit type error; `true == 1` → explicit type error (Chord-type dispatch, not Python `isinstance`).
- F-N3: `0.8 > "0.7"` → explicit type error; `"0.8" > "0.7"` → explicit type error.
- F-N4: `3 == 3.0` → `true`; `0.8 < 1` → `true`; `-0.5 <= 0` → `true`; `5e3 == 5000` → `true` (mixed integer/number numeric equality).
- F-N5: `-0.0 == 0.0` → `true` (documented IEEE behaviour).
- F-N6: numeric config literal (`temperature: 0.8`) reaches its runtime consumer typed (no stringification) — extends the existing empirical matrix into an acceptance fixture.
- F-N7: non-finite value from provider data in a comparison fails explicitly (never silently ordered).

### Recommended implementation scope

Numeric literals: **verify-and-preserve only** (implemented; no change). Typed numeric comparison: rides the already-planned LANG-D06 expression evaluator + LANG-D07 conditional execution with the three additions specified here — (i) Chord-type dispatch (bool ∉ numeric), (ii) finite literal check, (iii) numeric-equivalence contract for integer/number. No additional milestone, tokens, or regeneration content beyond the consolidated plan.

---

## Authority Decisions Requested

1. **Scope allocation ratification** — LANG-D16 register, in particular the minimum executable subset (`strategy`, predicate uses, selection-policy carriage, `let`, typed expressions, `if`/`else`, literal bracket indexing) and routing `define`/`for each` to a sub-workstream and `on error` to a design-gated future commission.
2. **Grammar-reservation posture** — whether design-only constructs are grammar-reserved in the consolidated cycle (default recommendation: excluded; no unimplemented syntax enters the lexer).
3. **Computed indexing** — exclude from MVP (recommended); future decision if wanted.
4. **Second implementation commission issue** — the consolidated cycle (LANG-D14) and milestone schedule (LANG-D15) are ready to be commissioned.

## Recording Statement

- Both controlling instruments were recorded verbatim in programme history this cycle.
- All baseline anchors verified (table above); XM8 untouched; no standing pause lifted; no FCQR concern reassigned; no `.fugue/work/` population created; no remote push.
- Working State and session log updated additively; WS6-D implementation remains paused at the D2 design gate (D1 checkpoint GREEN, preserved).
- WS6-D and WS-6 formal closure remain Authority-reserved.

*End of WS6D-D2-EXPANDED-LANGUAGE-DESIGN-PACKAGE-D01-D18-01.*
