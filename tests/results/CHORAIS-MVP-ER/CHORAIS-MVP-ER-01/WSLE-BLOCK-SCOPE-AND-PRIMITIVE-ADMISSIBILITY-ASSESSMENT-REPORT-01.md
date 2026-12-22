# WSLE-BLOCK-SCOPE-AND-PRIMITIVE-ADMISSIBILITY-ASSESSMENT-REPORT-01

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WSLE-BLOCK-SCOPE-AND-PRIMITIVE-ADMISSIBILITY-ASSESSMENT-COMMISSION-01 (recorded verbatim alongside this report)
**Authority:** figurativelycthulhu
**Executor:** Zed (FM-M7 Fugue-Fast)
**Programme:** Chorais MVP Execution Realisation — Tranche CHORAIS-MVP-ER-01
**Workstream:** WS-LE, Language Evolution
**Classification:** Evidence-only grammar and language-contract assessment (analysis only; no behavioural implementation)
**Baseline HEAD:** `15d0a2ce` (LE-M5 close-out commit); tracked source tree UNCHANGED through this assessment
**Status:** COMPLETE — GREEN / REQUEST: ACCEPT
**Date:** 2026-12-22

---

## 0. Executive summary

The assessment inventoried every Chord block construct and every executable/config primitive, constructed the complete block × primitive admissibility matrix (D04) distinguishing parse (P), lower (L), EffectiveIR (E), materialise (M), execute (X), REJECTED-LOUD (R), unsupported-by-grammar (U), deferred/reserved (D) and conditional (C) cells, and verified each contested cell by read-only inspection, existing test evidence and 19 deterministic analytical probes (BLOCK-FIXTURES/probe.py, output `BLOCK-FIXTURES/probe-out.txt` — scratch, never committed).

**Headline findings:**

1. **`goto` is load-bearing, not toil.** Chord has no sequential-by-default semantics: a two-stage scena whose first stage carries no transition executes ONLY stage 1 and terminates with a success-shaped result (P01). `goto` is the sole mechanism that connects stages; the `implicit_next` builder metadata (builder :1208-1224, comment "implicit goto to next stage") is never consumed by `chorais/runtime` (grep-verified zero hits). Keyword-toil analysis therefore concludes `goto` is NOT redundant — but the *success-shaped silent truncation* on omission is the assessment's most significant finding.
2. **`when` is dead vocabulary.** Across 196 tracked `.chord` files there are ZERO real `when`-transition uses (`when[[:space:]]+.*->` finds none; the 8 raw occurrences are all English prose). Additionally `when true -> Next` parses at grammar level and then fails canonicalisation with the confusing message "Conditional transition 'Run->Next' (authored kind 'when') requires a condition" (re-verified this session) while `when "ok" -> Next` executes.
3. **The `tool` prefix is DX-redundant inside a `: tool` stage** (P05: an unprefixed row executes identically); it remains load-bearing only for kind discrimination (the EBC-1A loudness contract, P04) and CapitalCase DSL→provider-ID conversion (builder :1952-1955, `kind == "tool"` guard).
4. **`stage X: memory` is a grammar/runtime divergence**: it parses, lowers, survives EffectiveIR and materialises (`_ALLOWED_STAGE_CATEGORIES` includes "memory", stage_validation.py:37) but fails loud at dispatch with `runtime.stage.unsupported_stage_type` (P18) — the runtime dispatch list (stage_executor.py:1055-1081) has no memory branch. Classified IMPLEMENTATION GAP.
5. **Branch/loop/parallel bodies are coherently fail-closed** (LANG-D04/LANG-D07): transitions (goto/when/on_error), `for each`, `with`, `as` and conditionals are uniformly grammar-inadmissible where determinism requires it (P08/P09/P14/P15/P16/P17) — these are INTENTIONAL RESTRICTIONS, with the branch-body transition exclusion already owned by R-31 (linked, not mutated).
6. **`define` publication is deliberately stage-level**: branch-scoped `define` fails typed with the actionable `definition.branch_publication_rejected` (P11); loop-scoped fails with `foreach.publication_rejected` (LE-M3). INTENTIONAL RESTRICTION.
7. **`terminal` and `never` are reserved-but-unreachable** (runtime-internal stage type; `AUTHORED_TRANSITION_KINDS` at scena/ast.py:441 including "never", comment :438-439 "legal but error-precedence unreachable and never scheduled"). Deferred/reserved (D) cells.

All four mandated honesty notes are recorded in §1.2. No grammar, parser, AST/IR, runtime, test-assertion, fixture, XM8 or M7 change was made. The future ECOS concern **RC-CHORD-BLOCK-PRIMITIVE-ADMISSIBILITY-AND-SCOPE-CONSISTENCY** is registered additively as **R-32** (pending Authority ratification), with R-31 linked as a related sub-concern and R-31's status UNCHANGED.

---

## 1. Opening baseline, method and honesty notes

### 1.1 Baseline verification (D01)

| Item | Result |
|---|---|
| Baseline HEAD | `15d0a2ce` — the LE-M5 final-integration close-out commit (governance appends only; tracked delta confined to `.fugue`) |
| Tracked working tree at assessment start | Clean (only untracked scratch directories + the recorded commission instrument) |
| Grammar baseline | `python scripts/reconcile_grammar.py --check` → **PASS, all guards green** (G4: 210 parser / 142 lexer rules; EBNF 237 productions; G6 orphan-rules PASS; G7 heredoc-parity PASS) |
| Parser pins (unchanged, verified in LE-M5) | ChordParser `8602cb31`, ChordLexer `ab94d675`, ChordVisitor `f1bf628f`; reserved-word pin `7b54775c` / 118 |
| XM8 | `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b` / 405 members / X.M.8 / LOCKED; drift ledger 32 attributed, zero unexplained (not recomputed — no source change occurred) |
| Method | Read-only source inspection (`spec/chord.ebnf`, `chord/ir/builder.py`, `chord/conformance/dispositions.py`, `chorais/runtime/{stage_executor,transition_router,executable_plan}.py`, `chorais/scena/{ast.py,validation/passes/stage_validation.py}`); existing test evidence (`tests/unit/test_wsle_m5_language_feature_corpus.py`, LE-M2/M3/M4 modules); 19 deterministic analytical probes executed through `chord_to_scena → ExecutablePlanBuilder → DefaultRuntimeLoop` |

### 1.2 Mandatory honesty notes (commission-reporting requirements)

1. **LE-M5 acceptance instrument absent.** The commission's governing-instruments list names "LE-M5 Final Integration Acceptance", but no LE-M5 acceptance instrument exists in the results directory — the LE-M5 record terminates at `WSLE-M5-FINAL-INTEGRATION-AND-CLOSURE-READINESS-REPORT-01.md` with a GREEN / REQUEST: CLOSE recommendation. Per commission §2 ("A missing acceptance instrument SHALL be reported, not inferred"), this is recorded as an observation; this assessment proceeded on the verified HEAD `15d0a2ce` and does not treat LE-M5 as Authority-accepted or unaccepted.
2. **P01 silent truncation is a semantics finding and is classified with care** (§14): the zero-outgoing → `terminate_success` behaviour is deterministic accepted runtime semantics, not a defect against any accepted contract; the hazard is that a declared-but-unreached stage is indistinguishable at the result surface from an author-intended single-stage run. Classified as an INTENTIONAL RESTRICTION (no implicit fall-through — determinism) combined with a DOCUMENTATION GAP (the truncation is not surfaced), and recorded as a successor DX question (implicit fall-through), NOT silently repaired.
3. **Probes used the test harness, not the SP-A production wheel.** All 19 probes executed through the harness imported from `tests/unit/test_wsle_m5_language_feature_corpus.py` (`RecordingToolInvoker`, `_tool_registry` = `{"greet","system_name"}` with `probe@0.1.0`, `RecordingMemoryAdapter`, `PassEvaluator`). Per commission §9 these are **analytical probes**, not FM-M9 production-conformance evidence; no production-conformance claim is made from them.
4. **Probe-label discrepancies (corrected on evidence, recorded honestly):**
   - The `probe-out.txt` entry labelled `P12 when true -> Next` actually contains the **corrected** `when "ok" -> Next` source (the probe source was updated mid-session after the original rejection); the label was not updated. The original form was **re-verified this session**: `when true -> Next` → `ChordCanonicalisationError: [chord.canonicalisation_error] Conditional transition 'Run->Next' (authored kind 'when') requires a condition`.
   - P03 (`stage Next: memory` anchor, no explicit entry) dispatched `stage_Next` — the lexicographic-minimum root candidate — via the undeclared-entry resolution path (`executable_plan.py:283-327`) and therefore never reached the memory stage; P18 (explicit `entry_stage_id`) is the **authoritative** memory-anchor evidence.

### 1.3 Baseline unchanged attestation (AC19)

At report time the tracked source tree is byte-identical to `15d0a2ce`; the only working-tree additions are untracked scratch (`BLOCK-FIXTURES/`, prior milestone scratch) and this report plus the recorded commission. No grammar, parser, AST/IR, runtime, test, fixture, XM8, M7 or FCQR-status change was made (AC19 evidence).

---

## 2. Block construct register (D02, F01)

Every block-bearing construct in the current grammar (`spec/chord.ebnf`; rule indices from `grep -n "=" spec/chord.ebnf`):

| # | Block | Grammar | Body grammar | Admissible body content | Execution semantics |
|---|---|---|---|---|---|
| B1 | `scena > Name@v {}` | ScenaDecl :498 | ScenaBody / ScenaSection :502-516 | config sections (resources, providers, memory, safety, ingress, allow, deny, registry, run, metadata, governance, compatibility) | configuration scope; `run { chorus: … }` required by bootstrap; no statements |
| B2 | `stage X: <anchor> {}` | stage declaration (anchor rule incl. LE-M4 `scenaStageTypeAnchor`) | ScenaStageItem :585-597 | Invocation, Transition (goto/when/on_error), WithBlock, AsBlock, Binding (let/define), Conditional, ForEach | execution scope; stage-kind-dependent (D04 rows 1-6) |
| B3 | `if <expr> {}` / `else {}` | ScenaConditionalStmt :627-630 | ScenaBranchBlock / ScenaBranchStmt :626-630 | Invocation, Binding, nested Conditional ONLY (LANG-D07 comment: transitions branch-inadmissible; conditionals "admitted only at stage level and inside branch bodies") | conditional execution scope; Boolean-only admissibility; immutable child lexical scope |
| B4 | `for each x [, i] in <expr> {}` | ScenaForEachStmt :601-606 | ScenaForEachBody / ScenaForEachItem :603-606 | Invocation, Binding, nested ForEach ONLY (LANG comment: "transitions, with, as and conditionals are not loop-admissible"; for-each "NOT admitted inside branch, with, or as bodies") | bounded deterministic iteration; finite/iterable collection verified pre-binding; ceiling enforced; immutable child scope per iteration |
| B5 | `with <P> {}` / `with all {}` | ScenaWithBlock :637-639 | ScenaWithBody :639 | Invocation ONLY | persona-scoped fan-out; explicit target validation; deterministic ordering |
| B6 | `as <anchor> {}` | ScenaAsBlock :633-635 | ScenaAsBody :635 | Invocation ONLY | invocation-scoped alias/parallel body |
| B7 | `on_error <Target>` | ScenaTransitionStmt :653 | — (NOT block-bearing) | target identifier only | stage-level routing declaration (WS-7/LE-M4); NOT a handler block |
| B8 | `persona > cognition … {}` / persona config | PersonaDecl :357ff | persona body fields | persona configuration | declaration/configuration scope; no execution statements |
| B9 | `chorus > … {}` | ChorusDecl :442 | ChorusSection :446-455 | assemblies/routing/providers/memory/safety/execution/uses/metadata/governance/compatibility blocks | collective configuration scope |
| B10 | `assembly … {}` | AssemblyDecl (TopLevelDecl :11) | assembly body | membership/node configuration | declaration/configuration scope |
| B11 | memory configuration blocks (ChorusMemoryBlock :473, ScenaMemoryBlock :504) | grammar | category/entry structure | memory declaration/configuration | configuration scope; memory WRITES are not authorised from these blocks |
| B12 | `profile` / `posture` / `expansion` / provider config | TopLevelDecl :3-11 | respective bodies | provider/posture/expansion configuration | declaration/configuration scope |
| B13 | `run {}` | ScenaRunBlock :510 | chorus binding | `chorus: …` | bootstrap-required configuration |

**No additional block constructs exist**: the full rule listing was enumerated (grammar rule listing method) and every `{ }`-bearing production is accounted for above. Constructs are NOT omitted for non-executability — B8-B12 are recorded with grammar-read evidence only, honestly classified as configuration scopes with no statement semantics.

**Discoveries against the commission's assumed inventory:** `on_error` is a transition directive, NOT block-bearing (B7). The "parallel qualifier" is an invocation-statement qualifier (`>`), not a block. `terminal` is NOT an authorable stage anchor (runtime-internal only — D-classified). `as` is both an invocation suffix (`as Id` alias, :641) and a block — both are inventoried.

---

## 3. Primitive register (D03, F02)

All Chord statements, directives and executable/config primitives inventoried from grammar + IR builder + runtime:

| # | Primitive | Grammar/IR home | Class |
|---|---|---|---|
| PR1 | Tool invocation (prefixed `tool`, CapitalCase DSL, or unanchored row) | ScenaInvocationStmt :641; builder J.3 :1926-1937 | executable |
| PR2 | Persona invocation (`persona X(...)`) | ScenaTypeAnchor; builder kind set | executable (C: requires matching authored persona decl — P06) |
| PR3 | Cluster invocation | builder kind set | executable (C) |
| PR4 | Custom invocation | builder kind set; runtime dispatch "custom" | executable (C) |
| PR5 | Memory invocation (dotted, e.g. `memory.read(key: …)`) | NO grammar production | **U — dotted invocation targets are ungrammatical** (P07) |
| PR6 | `let` | ScenaBindingStmt :614 | executable binding (immutable lexical) |
| PR7 | `define` | ScenaBindingStmt :614 | executable publication (single-assignment) |
| PR8 | `if` / `else` | ScenaConditionalStmt :627-630 | executable conditional (Boolean-only) |
| PR9 | `for each` | ScenaForEachStmt :601-606 | executable bounded iteration |
| PR10 | `with` | ScenaWithBlock :637-639 | executable persona fan-out |
| PR11 | `as <anchor> {}` (block) / `as Id` (alias) | :633-641 | executable scope / carried alias (WS6-C) |
| PR12 | `on_error` | ScenaTransitionStmt :653 | executable transition |
| PR13 | `goto` | ScenaTransitionStmt :651 | executable transition (load-bearing — §4) |
| PR14 | `when` | ScenaTransitionStmt :652 | executable transition (dead vocabulary — §4) |
| PR15 | `>` parallel invocation qualifier | invocation qualifier | qualifier (barrier forms REJECTED-LOUD at materialisation) |
| PR16 | Typed scalar expressions; WS-3 references; literal indexing; computed indexing (LE-M1) | Expression grammar :114-; ReferenceSuffix :102-106 | executable expressions (single evaluator) |
| PR17 | `error.*` diagnostic references | WS-7/LE-M4 binding | executable within authorised error-stage lets |
| PR18 | `${definitions.*}` publication references | LE-M2 | executable downstream consumption |
| PR19 | `uses` | ChorusUsesField :482; stage-level uses | configuration field |
| PR20 | `strategy` | config field; ERROR-stage recovery_strategy | configuration (LE-M4 closed vocabulary terminate/fallback; others → `runtime.stage.recovery_strategy_unsupported`) |
| PR21 | `timeout` | WS4 level-based timeouts | configuration qualifier |
| PR22 | `entry_stage` / `outputs` / metadata | ScenaMetadataBlock :513; metadata | configuration |
| PR23 | `memory.*` WS-3 read/bindings (non-invocation) | Reference grammar | executable reads/bindings |
| PR24 | `return`/`output` declarations | grammar tokens (`return`, `output` in expected-token sets) | D — reserved; no authored execution statement realised in the admitted body grammars |
| PR25 | transition kinds `default` / `never` | AUTHORED_TRANSITION_KINDS scena/ast.py:441 | **D — reserved-but-unreachable** (:438-439 "legal but error-precedence unreachable and never scheduled") |

### 3.1 Keyword-toil analysis: `tool`, `goto`, `stage` (the fourth Authority lens; D03/D13/F20 input)

Corpus statistics over all 196 tracked `.chord` files (regex-disciplined counts; scratch probe, never committed):

| Keyword | Files / occurrences | Real structural use | Reading |
|---|---|---|---|
| `stage` | 142 / 459 | ~446 declarations; **140 unanchored** | Structural and unavoidable; INTENTIONAL. DX note: 140 unanchored stages rely on the EBC-1A loudness contract (P04) rather than an anchor — a DX-default candidate (`: tool` inference), not toil |
| `goto` | 112 / 188 | 187 real transitions (`(^|[[:space:]{])goto[[:space:]]+[A-Za-z_]`); LE-M5 corpus 37/44 files; **docs `.chord`: 0 goto** | **NOT redundant — load-bearing.** Without it, declared stages silently never run (P01). The toil is *mandatory* because the language has no sequential-by-default semantics; `implicit_next` builder metadata is runtime-unconsumed (grep-verified). Docs corpora avoid goto by using single-stage examples |
| `when` | 5 / 8 | **ZERO** (all 8 occurrences are English prose; `when[[:space:]]+.*->` finds none) | **Dead vocabulary.** Documented-but-unused transition form; additionally the `when true` canonicalisation boundary is confusing (§1.2 note 4). DOCUMENTATION GAP |
| `on_error` | 8 / 14 | 14 real transitions | Alive and load-bearing (WS-7/LE-M4) |
| `tool` | 90 / 330 | 115 anchors, 151 prefixes | Anchor INTENTIONAL (J.3 kind resolution; EBC-1A loudness P04). **Prefix DX-redundant inside a `: tool` stage** (P05) but load-bearing for kind discrimination and DSL→provider-ID conversion (builder :1952-1955). DX-default candidate |
| `persona` | 106 / 388 | persona declarations + rows | Structural |
| `memory` | 25 / 48 | config blocks + WS-3 refs (no dotted invocations — impossible, P07) | Structural in config; unreachable as invocation |

**Authority-lens conclusion:** the language is NOT evolving past `stage` and `goto` — `stage` is the unit of execution and `goto` is the only sequencing operator (its removal would strand every multi-stage scena). `tool` carries avoidable prefix toil in anchored tool stages (DX successor candidate), and `when` is demonstrably dead vocabulary with a confusing admissibility boundary. These are recorded as D13 remediation candidates and folded into R-32; NO keyword removal, default change or grammar change is authorised by this assessment.

---

## 4. Block × primitive admissibility matrix (D04, AC04, AC05)

Classification codes (cumulative where applicable): **P** parses · **L** lowers to AST/FileIR · **E** survives EffectiveIR · **M** materialises canonical Scena · **X** executes through the accepted runtime · **R** REJECTED-LOUD · **U** unsupported by grammar · **D** deferred/reserved · **C** conditional on stage kind / scope / governance / authored declarations. Every non-trivial cell carries an evidence reference (probe ID, grammar line, builder/runtime line, or existing test population).

### 4.1 Stage bodies by kind

| Primitive | `stage X: tool {}` | `stage X: persona {}` | `stage X: cluster {}` | `stage X: memory {}` | `stage X: custom {}` | `stage X: error {}` |
|---|---|---|---|---|---|---|
| Tool invocation (PR1) | P·L·E·M·**X** (P05 prefixed+unprefixed; corpus G01) | C (row lower; non-tool row in tool stage loud — P04; persona-stage path `_execute_persona_stage` exists, not directly probed) | C (same pattern) | P·L·E·M·**R** at X (P18) | C (dispatch exists; not probed) | **R** `scena.stage.error_stage_body_disallowed` (LE-M4 gate) |
| Persona invocation (PR2) | C (P06: IR error without matching persona decl; executes with one) | C | C | P·L·E·M·**R** at X | C | **R** (LE-M4 gate) |
| Cluster invocation (PR3) | C | C | C | P·L·E·M·**R** at X | C | **R** |
| Custom invocation (PR4) | C | C | C | P·L·E·M·**R** at X | C | **R** |
| Memory dotted invocation (PR5) | **U** (P07 parse error) | U | U | U (body grammar identical) | U | U |
| `let` (PR6) | P·L·E·M·X (D2; corpus) | C | C | P·L·E·M·**R** at X | C | P·L·E·M·**X** (LE-M4 error.* lets; authored-channel fallback) |
| `define` (PR7) | P·L·E·M·X (LE-M2 corpus) | C | C | P·L·E·M·**R** at X | C | **R*** (accepted LE-M4 body contract authorises only immutable `let` forms; not individually probed) |
| `if`/`else` (PR8) | P·L·E·M·X (corpus G05) | C | C | P·L·E·M·**R** at X | C | **R** (LE-M4 gate) |
| `for each` (PR9) | P·L·E·M·X (corpus G12-G14) | C | C | P·L·E·M·**R** at X | C | **R** (LE-M4 gate) |
| `with` (PR10) | P·L·E·M·X (corpus G15/G16) | C | C | P·L·E·M·**R** at X | C | **R** (LE-M4 gate) |
| `as` block (PR11) | P·L·C (grammar :633; as-block rows are executable invocation rows; no dedicated probe) | C | C | P·L·E·M·**R** at X | C | **R** (as-block rows named in LE-M4 gate) |
| `on_error` (PR12) | P·L·E·M·X (WS-7 M4; P19 precedence) | C | C | P·L·E·M·**R** at X | C | P·L·E·M·**X** (P10 — transitions authorised in error bodies) |
| `goto` (PR13) | P·L·E·M·X (P02; load-bearing §3.1) | C | C | P·L·E·M·**R** at X | C | P·L·C (transitions parse; routing subject to error precedence) |
| `when` (PR14) | P·L·E·M·**C** (P12b `when "ok"` executes; **P12a `when true` → R at canonicalisation**) | C | C | P·L·E·M·**R** at X | C | P·L·C |
| `>` parallel (PR15) | C (barrier forms REJECTED-LOUD `scena.materialisation.unsupported_barrier_qualifier`) | C | C | P·L·E·M·**R** at X | C | **R** (`>` parallel rows named in LE-M4 gate) |
| WS-3 refs / expressions / indexing (PR16) | P·L·E·M·X (single evaluator; D2) | C | C | P·L·E·M·**R** at X | C | C (let-bound refs resolve) |
| `error.*` (PR17) | C (no error context in normal stage) | C | C | P·L·E·M·**R** at X | C | P·L·E·M·**X** (LE-M4 EH07 bounded visibility) |
| `${definitions.*}` (PR18) | P·L·E·M·X (LE-M2 corpus G11) | C | C | P·L·E·M·**R** at X | C | C |

**Row-level note (AC06):** the `stage X: memory {}` row is uniform R-at-X regardless of body content — the failure is at stage dispatch (stage_executor.py:1055-1081 has no memory branch), after materialisation succeeds (stage_validation.py:37 admits "memory"). Grammar and runtime disagree about the memory stage's existence: **IMPLEMENTATION GAP** (§14). The `error` row is the accepted LE-M4 Model A′ contract: invocation/conditional/foreach/with/as/parallel rows and `define` are gated loud BEFORE construction (`scena.stage.error_body_disallowed` family, builder + belt-and-braces validator); `let`, configuration and transitions are the authorised body content (P10 confirms transitions execute).

### 4.2 Branch, loop, fan-out and alias bodies

| Primitive | `if`/`else` branch body | `for each` body | `with` body | `as` body |
|---|---|---|---|---|
| Tool invocation (PR1) | P·L·E·M·X (corpus G05; EBC-1A scans branch rows) | P·L·E·M·X (corpus G12/G13) | P·L·E·M·X (corpus G15/G16) | P·L·C (grammar :635) |
| Persona/cluster/custom (PR2-4) | C (requires matching authored decl) | C | C | C |
| Memory dotted invocation (PR5) | U (P07) | U (P07) | U (P07) | U (P07) |
| `let` (PR6) | P·L·E·M·X (P11 message: "use 'let' for branch-local bindings") | P·L·E·M·X (LE-M3 immutable child scope) | **U** (ScenaWithBody :639 — Invocation only) | **U** (ScenaAsBody :635 — Invocation only) |
| `define` (PR7) | **R** `definition.branch_publication_rejected` (P11 — typed, actionable) | **R** `foreach.publication_rejected` (LE-M3) | **U** (grammar) | **U** (grammar) |
| `if`/`else` (PR8) | P·L·E·M·X (nested conditionals, grammar :629) | **U** (LANG: conditionals not loop-admissible; grammar :605-606) | **U** (P16) | **U** (grammar :635) |
| `for each` (PR9) | **U** (P14; LANG-D04) | P·L·E·M·X nested (corpus G14) | **U** (LANG: for-each NOT in with bodies) | **U** (LANG) |
| `with` (PR10) | **U** (grammar :628-630 — WithBlock absent) | **U** (P15) | — | **U** (grammar) |
| `as` block (PR11) | **U** (grammar) | **U** (P17) | **U** (grammar) | — |
| `on_error` (PR12) | **U** (P08 — R-31/LANG-D07) | **U** (grammar :605-606) | **U** (grammar :639) | **U** (grammar) |
| `goto` (PR13) | **U** (R-31; LE-M4 DARK04 observation) | **U** (P09) | **U** (grammar) | **U** (grammar) |
| `when` (PR14) | **U** (R-31) | **U** (grammar) | **U** (grammar) | **U** (grammar) |
| `>` parallel (PR15) | C (qualifier on invocation stmt) | C | C | C |
| WS-3 refs / expressions / indexing (PR16) | P·L·E·M·X | P·L·E·M·X (`${item.field}` lexical-first) | C | C |
| `error.*` (PR17) | C (no error context) | C | C | C |
| `${definitions.*}` (PR18) | C (consumable) | C | C | C |

### 4.3 Configuration scopes (grammar-read evidence, honestly classified)

| Primitive | Scena top-level sections (B1/B13) | Persona/Chorus/Assembly/Profile/Posture/Expansion/provider/memory-config (B8-B12) |
|---|---|---|
| Configuration directives (PR19-PR22 incl. `uses`, `strategy`, `timeout`, `entry_stage`, `outputs`) | P·L·E·M (grammar :502-516; materialisation) | P·L (grammar :357-495; config-scope only) |
| Executable statements (PR1-PR15) | U — config sections admit no statements | U — declaration/configuration scopes; no statement semantics |
| Bindings `let`/`define` | U | U |
| Transitions goto/when/on_error | U (stage-body-only constructs, :585-597) | U |
| `run { chorus: … }` | P·L·E·M·X (bootstrap-required; probe wrapper) | — |
| `strategy` in ERROR stage | C — closed vocabulary terminate/fallback accepted; others REJECTED-LOUD `runtime.stage.recovery_strategy_unsupported` (LE-M4 DARK10/11/12) | — |

**AC05:** every cell distinguishes the deepest verified stage (P/L/E/M/X) from rejection (R) and grammatical non-existence (U); D cells are reserved-but-unreachable vocabulary (PR24/PR25) — no cell assumes "parses ⇒ executes".

---

## 5. Stage-kind and nested-scope analysis (D05, F03, F16, AC06, AC13)

**Stage-kind restrictions** are concentrated in exactly three places (all verified):

1. **Dispatch** (stage_executor.py:1055-1081): prompt/tool/decision/composite/terminal/error/custom/persona/cluster branches exist; **memory has none** → `runtime.stage.unsupported_stage_type` (P18) despite grammar+validation admitting it. `terminal` is runtime-internal only (not authorable — D).
2. **Kind-anchored rows** (builder J.3 :1926-1937): row kind resolves via explicit prefix → block type → explicit stage anchor → **loud ValueError; no name inference**. Consequence (P04): an unanchored stage with an invocation row fails loud `runtime.stage.invocations_unexecuted` — the anchor is load-bearing, and unprefixed rows are only legal under an anchor (P05).
3. **Stage-category validation** (stage_validation.py:37 `_ALLOWED_STAGE_CATEGORIES` = provider/memory/persona/cluster/custom/tool/error): materialisation admits all seven authored anchors; the runtime then rejects memory. The single divergence point.

**Nested-block composition** (representative combinations; AC13):

| Composition | Result | Evidence |
|---|---|---|
| if inside stage | X | corpus G05 |
| else inside stage | X | corpus G05 |
| if inside for each | U | grammar :605-606 (LANG: loop bodies exclude conditionals) |
| for each inside if | U | P14 (LANG-D04) |
| nested for each | X | corpus G14 |
| with inside for each | U | P15 |
| for each inside with | U | LANG comment :583-584 |
| if inside with | U | P16 |
| as inside for each | U | P17 |
| define inside if branch | **R typed** | P11 `definition.branch_publication_rejected` |
| define inside for each | R typed | `foreach.publication_rejected` (LE-M3) |
| let inside if / foreach / error stage | X | D2; LE-M3; LE-M4 |
| on_error inside if/else branch | U | P08 (R-31) |
| goto inside for each | U | P09 (R-31) |
| on_error inside ERROR-stage body | X | P10 |
| two on_error on one stage | X, authored-order precedence | P19 + router (priority = authored index ascending, ties fail loud `ambiguous_error_transition_priority`) |
| ERROR-stage declarations/transitions | X | LE-M4 populations |

**Assessment:** nested syntax and nested execution agree everywhere a nested form is admitted — the grammar's fail-closed posture means there is NO case where nested syntax parses but nested execution silently misbehaves. The coherency finding is positive: the inadmissible set is uniform across branch/loop/with/as bodies (transitions, with, as, conditionals, and define outside stage scope), with two exactly-two exceptions that are typed, actionable, and intentional (define-in-branch R; memory-stage dispatch R).

---

## 6. Binding and publication semantics (D06, F11, F12, AC07, AC08)

| Property | Established result | Evidence |
|---|---|---|
| `let` immutability | Immutable lexical binding; stage scope, branch child scope, foreach child scope (per-iteration immutable), error-stage scope (LE-M4 lets) | D2; LE-M3; LE-M4; P11 message |
| `define` single assignment | Stage-level publication into `__definitions__`; duplicate publication, parallel conflicts, reserved names fail closed; atomic evaluate→validate→publish→journal→expose | LE-M2 |
| Branch/loop publication | REJECTED (typed, actionable): `definition.branch_publication_rejected` (P11), `foreach.publication_rejected` | LE-M2/M3 |
| Shadowing | Child lexical scopes bind current-item/ordinal; `let` redeclaration semantics unchanged from D2 (no mutable reassignment) | LE-M3 |
| Mutable global state | None — single evaluator, immutable bindings, publication journal-gated | LE-M2/M5 |
| Publication visibility | `${definitions.*}` via the single WS-3 read-only resolver; downstream consumption X (corpus G11) | LE-M2 |
| Error-context availability | `error.*` only within authorised error-stage lets; bounded visibility (no secrets/credentials/governance detail) | LE-M4 EH07 |
| Evaluation/execution order | Authored order; deterministic sorting of rows `(source_order, kind, target)` (builder :1982); foreach collection order; with deterministic target ordering | LE-M3; builder |
| Journal/replay per binding | `wsle-publication:1.0` additive journal (LE-M2); iteration_record (LE-M3); zero-reinvocation replay | LE-M2/M3/M4 |

**Mandatory preservation (§5 of commission):** let immutable ✓ · define single-assignment ✓ · no mutable global state ✓ · no implicit parallelism ✓ · no second resolver ✓ · no second evaluator ✓ · no second scheduler ✓ — all confirmed unchanged at baseline HEAD (AC07/AC08 evidence; LE-M5 sweep re-verified these contracts 2026-12-21).

---

## 7. Error-handling and transition placement (D07, F09, F10, AC10, AC11)

**`on_error` determination (commission §6):** `on_error` is a **stage-level routing declaration** — a transition directive (ScenaTransitionStmt :653), NOT block-bearing, NOT a handler block, with ONE uniform semantics across contexts. The WS-7/LE-M4 contract is preserved verbatim.

**Placement evidence:**

| Placement | Result | Evidence |
|---|---|---|
| Stage body | X | WS-7 M4; P19 |
| ERROR-stage body | **X** (transitions are authorised error-stage body content) | P10 |
| if/else branch | **U** (fail-closed grammar) | P08; LANG-D07; R-31 |
| for each body | U | grammar :605-606 |
| with/as body | U | grammar :639/:635 |
| Multiple on_error per stage | X — precedence = authored order (priority ascending); ties fail loud | P19; router `effective_priority` + `selection_reason="authored_order_precedence"` |
| Ordering vs goto/when | Router precedence: governance refusal → error transitions (authored order) → predicate (when) → decision → single unconditional → >1 unconditional loud `ambiguous_unconditional_transitions` → zero outgoing `terminate_success` | transition_router.py:157-593 |

**goto/when restrictions (F10, AC11):**

- `goto` normalises to `PredicateIR(kind="always")` → unconditional edge. **Load-bearing** (P01/P02): without it, later stages silently never run. The `implicit_next` builder metadata ("implicit goto to next stage", builder :1208-1224) is IR-metadata only — grep-verified ZERO runtime consumers; canonical Scena materialises EffectiveIR transitions verbatim (chorais/scena/ast.py:617-655). The G.2.4 comment is misleading at runtime (BINDING/EVIDENCE GAP candidate, §14).
- `when`: grammar admits `when <Value> -> <Target>`. `when "ok"` executes (P12b). **`when true` parses but fails canonicalisation** with "Conditional transition 'Run->Next' (authored kind 'when') requires a condition" (re-verified this session) — a confusing boundary between the grammar's Value-typed transition and the canonicalisation's condition requirement. Corpus use: zero. Classified DOCUMENTATION GAP + boundary-confusion note (§14).
- Reserved kinds `default`/`never`: legal per AUTHORED_TRANSITION_KINDS but unreachable ("error-precedence unreachable and never scheduled", scena/ast.py:438-441) — D.
- **R-31 reconciliation:** the branch-body goto/when/on_error exclusion is R-31's exact scope. R-31 is linked as a related sub-concern of R-32; **R-31's status is NOT changed** (remains OPEN/DEFERRED, recorded 2026-12-21, pending Authority ratification at the next acceptance instrument). No duplicate ownership: R-31 owns the branch-body exclusion question; R-32 owns whole-language block×primitive coherence of which the branch exclusion is one named input.

---

## 8. Memory and side-effect assessment (D08, F14, AC12)

| Aspect | Established result | Evidence |
|---|---|---|
| Memory declaration/configuration | Grammar-admitted config blocks (ChorusMemoryBlock :473, ScenaMemoryBlock :504); no execution semantics | grammar read |
| Memory invocation (`memory.read(...)` dotted) | **U — ungrammatical.** Dotted invocation targets do not parse (P07). Memory operations are reachable ONLY through WS-3 references/bindings (PR23) | P07 |
| `stage X: memory {}` anchor | P·L·E·M then **R at X** — `runtime.stage.unsupported_stage_type`; no runtime dispatch branch; the runtime's memory surface is the adapter (`RecordingMemoryAdapter` in the harness; production memory adapter unchanged), not a stage executor | P03 (misleading default-entry dispatch), P18 (authoritative) |
| Memory read via WS-3 | X (read-only resolver root) | LE-M2/M3 corpora |
| Memory write | **No new memory-write authority granted** (commission §7). No authored memory-write primitive exists in any admitted body grammar; writes are not reachable from any block | matrix §4; grammar |
| Tool-mediated memory access | Via ordinary tool invocations (provider-side); no Chord-level memory-write statement | grammar |
| Replay semantics of memory ops | Existing adapter contract; zero-reinvocation replay unaffected by this assessment (no change) | LE-M5 corpus I09 |
| Governance admission for memory surfaces | Existing governance unchanged; memory-stage dispatch failure occurs under normal governance flow | P18 |

**AC12 satisfied:** memory side-effect authority is unchanged — configuration declarations, WS-3 reads, and NO authored write path; the memory stage anchor is a loud fail-closed divergence recorded for ECOS remediation.

---

## 9. Governance and replay assessment (D09, F17, F18, AC14, AC15)

- **Governance-refusal precedence verified unchanged** in the routing order read this session (governance refusal precedes error transitions, predicates and unconditional edges — transition_router.py:157-593; WS-7 W7-M3). No block, primitive or stage kind offers any interception path; the assessment made no change (AC14).
- **Journal/replay implications (AC15):** the assessment performed no behavioural change, so journal and replay integrity stand as accepted at LE-M5 (journal record classes, zero-reinvocation/zero-rediscovery replay, tamper rejection). Matrix evidence: every X cell in §4 inherits the accepted journal/replay qualification of its underlying construct (LE-M2 publication journal, LE-M3 iteration_record, LE-M4 error journal `[error_raised, transition_selected, error_classified]`).
- **No fabricated provenance / silent result loss:** the ONE silent-result-loss hazard found is P01 (§14) — classified and recorded, not repaired.

---

## 10. Fixture evidence F01..F20 (D10, AC02-AC19)

| Fixture | Required evidence | Delivered evidence |
|---|---|---|
| F01 | Complete block inventory | §2 (B1-B13, no omissions) |
| F02 | Complete primitive inventory | §3 (PR1-PR25) |
| F03 | Stage-kind body matrix | §4.1 + P04/P05/P10/P18 |
| F04 | if body admissibility | §4.2 col 1 + P08/P11/P14 + corpus G05 |
| F05 | else body admissibility | grammar :628-630 (else = same branch-body block type) + corpus G05 |
| F06 | for-each body admissibility | §4.2 col 2 + P09/P15/P17 + grammar :603-606 + corpus G12-G14 |
| F07 | with body admissibility | §4.2 col 3 + P16 + grammar :639 + corpus G15/G16 |
| F08 | ERROR-stage body admissibility | §4.1 error column + LE-M4 DARK fixtures + P10 |
| F09 | on_error placement | §7 table + P08/P10/P19 |
| F10 | goto/when placement | §7 + P01/P02/P09/P12a/P12b + scena/ast.py:441 |
| F11 | let scope | §6 + P11 message + LE-M3 child scopes |
| F12 | define publication restrictions | §6 + P11 + LE-M2/M3 rejection codes |
| F13 | Tool invocation placement | §4.1-4.2 + P04/P05/P06 |
| F14 | Memory operation placement | §8 + P07/P18 |
| F15 | Persona/provider invocation placement | §4.1 C-cells + P06 + grammar anchors |
| F16 | Nested block composition | §5 table + P14-P17 + corpus G14/I05/I10 |
| F17 | Governance and refusal | §9 (router precedence verified; unchanged) |
| F18 | Journal and replay | §9 (unchanged; per-construct journal evidence inherited) |
| F19 | REJECTED-LOUD and unsupported syntax | P04/P07/P08/P09/P11/P14/P15/P16/P17/P18 + P12a + LE-M3/M4 typed rejections + dispositions barrier loudness |
| F20 | Future ECOS remediation classification | §12 (R-32 taxonomy table) |

**Probe provenance:** all 19 probes executed through the analytical harness (honesty note 3); probe source + output retained as scratch (`BLOCK-FIXTURES/`, never committed). The original `when true` rejection was re-verified this session (§1.2 note 4).

---

## 11. Acceptance gates AC01..AC20 (D11, AC20)

| Gate | Result | Evidence |
|---|---|---|
| AC01 | Grammar baseline verified | §1.1 — `reconcile_grammar.py --check` PASS all guards green at `15d0a2ce` |
| AC02 | All block constructs inventoried | §2 (B1-B13; rule listing enumerated; no omissions) |
| AC03 | All primitives inventoried | §3 (PR1-PR25) |
| AC04 | Complete block × primitive matrix | §4 (matrix, every cell classified) |
| AC05 | Parse/lower/materialise/execute distinguished | §4 codes + §1.2 note 3 (analytical-probe discipline) |
| AC06 | Stage-kind restrictions established | §5 (dispatch/anchor/validation; memory gap) |
| AC07 | Lexical scope rules established | §6 |
| AC08 | Publication restrictions established | §6 + P11 + LE-M2/M3 codes |
| AC09 | with/for-each compatibility assessed | §4.2 + P15/P16/P17 + grammar |
| AC10 | on_error placement established | §7 (transition-only; one uniform semantics) |
| AC11 | goto/when restrictions established | §7 + §3.1 (goto load-bearing; when dead) |
| AC12 | Memory/side-effect rules established | §8 |
| AC13 | Nested block semantics assessed | §5 (syntax↔execution agreement; no silent nested misbehaviour) |
| AC14 | Governance/refusal preserved | §9 (verified unchanged; no change made) |
| AC15 | Journal/replay implications established | §9 |
| AC16 | REJECTED-LOUD classifications verified | §4 + F19 (every R cell carries its typed code) |
| AC17 | Intentional vs incidental gaps separated | §12 taxonomy (INTENTIONAL vs IMPLEMENTATION GAP vs DOCUMENTATION GAP etc.) |
| AC18 | Future ECOS remediation candidates prioritised | §13 (D13) |
| AC19 | No behavioural implementation performed | §1.3 (tracked tree unchanged at `15d0a2ce`; additive records only) |
| AC20 | Final concern recommendation returned | §12-§14 (R-32 registered additively; GREEN / REQUEST: ACCEPT) |

**20/20 evidenced assessments.** Where a gate's finding is a demonstrated prohibition (e.g. AC09 branch-body forms U), the gate PASSES by evidence per commission §10 ("A gate may PASS by demonstrating that a construct is unsupported or intentionally prohibited").

---

## 12. Future ECOS concern and findings classification (D12)

Provisionally registered (additive, Executor-recording basis, pending Authority ratification at the next acceptance instrument) as **R-32 · RC-CHORD-BLOCK-PRIMITIVE-ADMISSIBILITY-AND-SCOPE-CONSISTENCY** — full registration in the MVP residual-concerns register addendum, `.fugue/future/fcqr/INDEX.md` (Stream G row 20) and `FCQR-CURRENT-STATE.md` dated addendum. Purpose: ensure Chord's block and primitive admissibility contracts become coherent, documented and deliberately governed **no later than ECOS programme completion**.

**Findings classified under the commission §11 taxonomy:**

| # | Finding | Classification | Disposition |
|---|---|---|---|
| 1 | Branch/loop/with/as body exclusions (transitions, foreach, with, as, conditionals per LANG-D04/LANG-D07) | **INTENTIONAL RESTRICTION** | Preserve unless separately overturned; determinism rationale documented in grammar comments |
| 2 | define publication restricted to stage level | **INTENTIONAL RESTRICTION** | Preserve; typed actionable rejections exist (P11, `foreach.publication_rejected`) |
| 3 | `when` dead vocabulary (0 real corpus uses) + `when true` canonicalisation boundary confusion | **DOCUMENTATION GAP** (+ boundary note) | Documentation successor; boundary message candidates for ECOS review |
| 4 | `tool` prefix DX-redundant inside `: tool` stages; 140 unanchored stages rely on loud fallback | **DOCUMENTATION GAP** (+ DX successor candidate for prefix/anchor defaults) | DX successor; EBC-1A loudness preserved |
| 5 | goto sequencing toil: mandatory goto, `implicit_next` metadata unconsumed, G.2.4 comment misleading | **BINDING/EVIDENCE GAP candidate** + INTENTIONAL core (no implicit fall-through) | Metadata carriage exists but is runtime-unconsumed; implicit-fall-through default is a DX successor language-design question; NOT repaired here |
| 6 | P01 success-shaped silent truncation (declared stage never runs, result success-shaped) | **INTENTIONAL RESTRICTION** (deterministic zero-outgoing semantics) + **DOCUMENTATION GAP** (truncation not surfaced) | Recorded; successor question: loud warning vs implicit fall-through vs documented guarantee |
| 7 | `stage X: memory` parses/materialises but runtime dispatch rejects | **IMPLEMENTATION GAP** | Grammar/runtime divergence; ECOS remediation candidate (dispatch branch or grammar withdrawal — Authority to decide) |
| 8 | `terminal` stage type and `default`/`never` transition kinds reserved-but-unreachable | **D (deferred/reserved)** + **DOCUMENTATION GAP** | Reserved vocabulary; document or withdraw by ECOS completion |
| 9 | Branch-body goto/when/on_error exclusion | Owned by **R-31** (linked sub-concern; status UNCHANGED) | R-31 successor |
| 10 | `stage X: persona/cluster/custom` body execution paths exist but were not directly probed | EVIDENCE note (C cells) | Recorded honestly; no gap asserted |

**Existing-concern reconciliation (commission §11):** R-31 (RC-WSLE-BRANCH-GOTO-01) is linked as a related sub-concern of R-32. R-31 keeps its exact originating restriction (LANG-D07 branch-body exclusion), its accepted fail-closed behaviour, its OPEN/DEFERRED status and its successor ownership. R-32 does not absorb, close, narrow or re-route R-31. FCQR statuses otherwise unchanged: R-17/R-27/R-29/R-30 OPEN, R-28 CLOSED.

---

## 13. Prioritised successor recommendation (D13)

For Authority adjudication; NO implementation authorised by this assessment:

1. **P1 — Decide the sequencing default** (findings 5+6): either ratify the mandatory-`goto` contract with documentation, or commission implicit fall-through as a DX successor language change. Highest-value single decision; resolves the only silent-result-loss hazard found.
2. **P1 — Resolve the memory-stage divergence** (finding 7): implement a memory dispatch branch or withdraw the anchor from the authorable grammar. One of the two MUST happen by ECOS completion.
3. **P2 — `when` vocabulary** (finding 3): document with corrected examples or withdraw; fix the `when true` canonicalisation message.
4. **P2 — `tool` prefix defaults** (finding 4): DX successor decision on prefix redundancy vs EBC-1A anchoring loudness.
5. **P3 — Reserved vocabulary** (finding 8): document or withdraw `terminal`/`default`/`never`.
6. **P3 — Complete the C-cell evidence** (finding 10): direct probes for persona/cluster/custom-stage bodies in the next ECOS language commission.

---

## 14. Scope and preservation attestation

- No grammar, parser, AST/IR, runtime, test-assertion, fixture, XM8, M7, FCQR-status or standing-pause change (tracked tree unchanged at `15d0a2ce`; AC19).
- Probes and counts retained as scratch only (`BLOCK-FIXTURES/`); never committed.
- R-32 registration is additive and catalogue-only: no implementation authority conferred; deadline recorded as ECOS programme completion (programme-level remediation target).
- XM8 `43060214…`/405/X.M.8/LOCKED; drift ledger 32 attributed, zero unexplained; M7 pins unchanged; thirteen standing pauses binding incl. Pause #12; no remote push.
- WS-LE closure remains RESERVED for Authority; the pre-closure preservation commission remains mandatory.

## 15. Disposition

**GREEN / REQUEST: ACCEPT** — 20/20 acceptance gates evidenced; D01-D13 delivered; R-32 registered additively with R-31 linked and unchanged. Zed requests ACCEPT / HOLD / RETURN / STOP and **STOPS before any behavioural remediation and before WS-LE closure**.

---

## 16. Full-corpus addendum — Authority-directed population extension (2026-12-22)

The Authority directed that ALL Chord files be examined — not only the MVP-era (WS-LE/WS) fixture populations. This addendum records the resulting population discovery, a read-only parse-conformance sweep of the entire tracked corpus, and what the extra corpus reveals. It is additive; nothing in §1-§15 is altered.

### 16.1 Population discovery

The keyword-toil population in §3 was 196 tracked `.chord` files (all under `tests/fixtures/`, manifest-covered). A repo-wide sweep found the tracked population is **416 files**: the 196 fixture files plus **220 elsewhere** (16 of which are `.fugue/` history copies, excluded as scratch — 400 files analysed):

| Family | Tracked | Last touch | Content |
|---|---|---|---|
| `ecosystem/scena-pattern-library/` | 30 | `178a1376` 2026-09-24 | 10 pattern categories × 3 templates (error-handling, tool-use, multi-agent, branching, planning, retrieval, replay-debug, conversational, multi-persona, provider-integrated) |
| `ecosystem/blueprints/` | 58 | `f73b519a` 2026-05-31 | capability/persona/provider/scena/project scaffolding templates |
| `tests/golden/` | 21 | — | parser golden inputs (13 in `errors/`, intentional negatives) |
| `standard_library/` | 21 | 2026-09-24 | versioned persona/cluster declarations (`@1.0.0`) |
| `ensemble/` | 11 | — | legacy examples + onboarding |
| `archive/` | 12 | — | archived ecosystem-legacy/examples-legacy |
| `examples/` | 8 | `fa03f547` 2026-11-24 | user-facing examples (basic, mcp, provider; inheritance; typo demo) |
| `tests/` other (testdata, tracked evidence) | 43 | — | incl. MVP-PROD-E2E probes |

The LE-M5 fixture manifest (`chord-fixtures-manifest.json`) is scoped to `tests/fixtures/` by its commission and its 196-entry one-to-one coverage was re-verified across **all 14 fixture families** (historical 106 / diagnostic 46 / golden 18 / dark 16 / integration 10) — the extra corpus is outside that manifest's commissioned scope and is NOT manifest-covered.

### 16.2 Parse-conformance sweep (read-only)

Every analysed file was parsed with the pinned parser (`parse_chord_text`, `chord/parser/ast.py:2644`; pins `8602cb31`/`ab94d675`/`f1bf628f` unchanged; no grammar or generated-artifact touch):

| Family | Pass | Fail |
|---|---|---|
| tests/fixtures | 192 | 4 |
| ecosystem — pattern library | 30 | 0 |
| ecosystem — blueprints | 0 | **58** |
| standard_library | 21 | 0 |
| ensemble / archive | 23 | 0 |
| examples | 7 | 1 |
| tests/golden | 11 | 10 |
| tests other | 42 | 1 |
| **Total (400)** | **326** | **74** |

All 74 failures decompose exactly:

1. **58 ecosystem blueprint files — genuine corpus drift (100% of blueprints).** Five distinct dialect forms the current grammar does not accept:
   - top-level `capability X@1.0.0 { lane/operation/policy }` declarations (no such keyword);
   - top-level `provider X@1.0.0 { ... }` bare declarations (the accepted form is the `provider >` prefixed declaration);
   - top-level `test X@1.0.0 { ... }` scenario declarations (no such keyword);
   - `capabilities: ["default_capability"]` list form inside persona blocks;
   - quoted identifiers (`entry_stage: "Start"`, quoted stage references) where bare identifiers are required.
   Additionally the blueprint scena templates use `invocation StepOne -> intrinsic.local` (arrow invocation form) and `transition goto Complete` (prefixed transition form) — the arrow form also appears in one tracked MVP-PROD-E2E evidence file (`e2e04/tool_probe.chord`, fails parse on `->`).
2. **15 intentional negatives** — 10 `tests/golden/errors/` files (invalid timeout modes, parenthesised quorum, strategy ordering, lowercase strategy, invalid durations, deliberate parse error), `expansions/invalid/invalid_category.chord`, and the three WS-LE dark fixtures whose commissioned typed rejection IS the parse failure (d05 non-integer index, d14 unsupported recovery strategy, d16 try/catch/finally).
3. **1 intentional typo demo** (`examples/demo/typo/typo_kw.chord`).

### 16.3 What the extra corpus reveals (findings E-1..E-9)

- **E-1 — Zero adoption of the evolved language outside the test corpora (CONFIRMED, as the Authority expected).** Across all 220 non-fixture tracked files there are **zero** uses of `let`, `define`, `for each`, `if`/`else`, `with` blocks, or authored `: error` stages. The LE-M1..M4 and D2 capabilities exist only where they were built: the WS-LE corpus (44 files) and the WS6-D fixtures (3 files). The shipped ecosystem corpus is entirely `stage`+`tool`+`goto` era.
- **E-2 — The project-scaffolding corpus is 7 months stale and fails parse-conformance en masse.** Every one of the 58 blueprint files — the templates that scaffold new projects — is unparseable under the current pinned grammar (last touched `f73b519a`, 2026-05-31; the pattern library and examples were refreshed 2026-09/2026-11). Scaffolding currently emits non-conforming Chord. Classified for R-32 as **GRAMMAR INCONSISTENCY + DOCUMENTATION GAP**; remediation candidate: regenerate the blueprint corpus under the current grammar (successor-owned; NOT implemented here).
- **E-3 — The curated pattern library is fully conformant (30/30).** The drift is specific to blueprints, not to the ecosystem corpus as a whole. The pattern library demonstrates the accepted goto/tool-era subset correctly.
- **E-4 — `goto` load-bearing confirmed at repo scale.** Files-with-`goto`: tests/golden 14/21, pattern library majority of 30, ensemble 10/11, archive 11/12, examples 6/8, plus the fixture families (runtime 28/36, persona 23/29, cluster 12/12). Every multi-stage flow in the entire shipped corpus is explicitly sequenced by `goto`. This strengthens findings 5+6 and keeps the P1 sequencing-default decision as the highest-value successor item.
- **E-5 — `on_error` real usage outside fixtures exists only in user-facing examples (5/8 `examples/` files, accepted WS-7 stage-transition form, e.g. `mcp.chord` dark-path) — and one parse-failing blueprint template. The accepted error-disposition boundary is represented in the shipped examples but nowhere else in the ecosystem corpus.
- **E-6 — `try-catch.scena.chord` contains no try/catch.** The pattern-library error-handling template is actually a two-stage `goto` scena — a template named for a pattern the language deliberately does not support (DARK08/DARK09 territory). Recorded as DX-successor evidence: the documentation corpus already gestures at block-scoped handling that is reserved.
- **E-7 — `when` dead-vocabulary holds at repo scale.** Every `when` match in the extra corpus is English prose inside `description:` strings (standard_library 12/21 files, hitl_3 4). Zero real transition uses in all 416 tracked files.
- **E-8 — Block-inventory addenda.** Two top-level constructs were not explicit rows in B1-B13 and are recorded additively as B14/B15 candidates: the **`profile` configuration block** (`profile chorais@1.0 { posture, compatibility }` — 280 files, the most common config block after `chorus`) and the **`expansion >` versioned declaration prefix** (`expansion > assembly X@1.0 {}` — 13 files, exercised by the `tests/fixtures/expansions/` family). Both are declaration/configuration scopes consistent with the inventory's intent; neither introduces a new executable body semantics.
- **E-9 — `standard_library` is declarative-only (21/21 pass).** The versioned persona/cluster library contains no invocations, transitions or executable bodies — declarations parse cleanly under the current grammar, so the drift in E-2 is confined to the blueprint executable forms.

### 16.4 Impact on the assessment and R-32

- The Authority's expectation is confirmed: the extra corpus contains **none** of the MVP-scoped (WS-LE/D2) language evolution — and in fact demonstrates that the evolved language has no ecosystem adoption at all yet.
- All §12/§13 findings are **strengthened, not weakened**: `goto` load-bearing (E-4), `when` dead (E-7), and one significant NEW datum: blueprint dialect drift (E-2).
- R-32 (OPEN/DEFERRED, deadline ECOS programme completion) absorbs E-2 and E-1 under its GRAMMAR INCONSISTENCY and DOCUMENTATION GAP classifications. A successor remediation candidate is added to the register: **blueprint corpus regeneration under the current grammar** (P2 priority candidate; separate Authority required).
- Population qualification for the §3 keyword-toil statistics: measured over 196 fixture files; repo-wide tracked population is 416 (400 analysed). All directions unchanged.
- The keyword-toil conclusion is unchanged and now repo-scale: the language is NOT evolving past `stage`/`goto`; the avoidable toil remains the `tool` prefix and the dead `when` vocabulary — plus a new externality: the scaffolding corpus, not the language keywords, is where the ecosystem friction concentrates.

### 16.5 Honesty notes (addendum)

- The parse sweep classifies PARSE only; no lowering, materialisation or execution was attempted on the extra corpus, and no production-conformance claim is made for any of its files.
- `tests/golden/errors/` contains 13 `.chord` files; 10 fail at parse, and the remaining 3 pass parse and fail at later phases — consistent with their intentional-negative role; no corpus-quality conclusion is drawn from them.
- The failing blueprint forms may reflect an intentional earlier dialect generation rather than a grammar regression; they are recorded as drift evidence with last-touch dates, and the classification (INTENTIONAL historical dialect vs GRAMMAR INCONSISTENCY to remediate) is left to Authority adjudication alongside R-32.
- Scratch: the sweep script and outputs are session-level; `BLOCK-FIXTURES/` remains uncommitted.

### 16.6 Addendum attestation

Read-only analysis; the tracked source tree, grammar, parser, fixtures, XM8 (`43060214…`/405/X.M.8/LOCKED), M7 pins, FCQR statuses and all thirteen standing pauses are unchanged. Records additive; no historical rewrite. LOCAL commit only, NO remote push. The §15 disposition (GREEN / REQUEST: ACCEPT) is unchanged and now carries the full-corpus evidence.
