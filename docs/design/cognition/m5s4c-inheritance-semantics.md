# M.5.4.C — Inheritance and Operational Semantics Assessment (Workstream C7)

| Field | Value |
| --- | --- |
| Authority | fig (figurativelycthulhu, tech lead) |
| Executor | Zed (GC) |
| Date | 2026-10-02 |
| Tranche | HITL-3 / Batch M — M.5.4.C (analysis only) |
| Evidence | Code inspection (2026-10-02, paths cited); `m5s4c-evidence.json` (c1/c4); accepted M.5.4.A-1 findings F-1..F-9 |

## 1. Directive Questions

For `inheritance_rules`, `authority_model`, `aggregation_modes`: what consumes
them, when do they execute, and are they engine-owned, LLM-owned, or
ambiguous? For `inheritance_rules`: inherited from what, inherited when,
inherited by whom? Evidence required; none inferred.

## 2. `inheritance_rules`

**Declared shape in the stdlib corpus.** All 16 personas declare four boolean
flags: `inherit_temperament`, `inherit_interpretive_style`,
`inherit_domain_arguments`, `inherit_weighting_tendencies` (values vary per
persona; surface cost ≈ 148.9 chars/prompt).

**Who consumes them.** Grep of production surfaces:

- `chord/grammar/Chord.g4:1162`, `chord/ir/validator.py:182,205`,
  `chord/parser/ast.py:1828` — grammar recognition and validation only
  (parsing surface).
- `chord/stdlib/import_graph.py:180` — **build-time only**: the import graph
  treats an `inheritance_rules` key (alongside `dependencies`) as a MapIR
  dependency specification when ordering/validating imports.
- `cognition/**`: **zero matches**. No runtime consumer exists. The four
  boolean flags are never read by any engine.

**Inherited from what.** At build time, the import graph consumes declared
dependency maps to order imports between chord documents. The *behavioural*
flags (temperament/style/arguments/weighting) are consumed by nobody, so what
they would inherit from is **not defined in executable terms anywhere in the
runtime**.

**Inherited when.** Import/build time only (graph construction). At execution
time inheritance does not occur: no engine copies temperament, weighting,
style or argument rights between personas.

**Inherited by whom.** Build-time: the import graph (edges). Execution-time:
nobody.

**Classification: engine-owned at build time (graph edges only); the declared
behavioural flags are declared-only/LLM-facing with zero consumers.**
Corpus behavioural evidence agrees: identifier lexicalisation 0.000, concept
0.306 (`m5s4c-behavioural-value.md`). Ambiguity verdict: **the surface is
semantically unowned at execution time** — it projects into every prompt as
though meaningful while nothing consumes it. This is consistent with accepted
F-1 (engine realises cognition internally while the renderer projects
declaration).

## 3. `authority_model`

**Declared shape.** `default` + `modes` (e.g. `pass_through`); ≈71.1
chars/prompt.

**Who consumes.** Grammar/parser/validator surfaces only (`Chord.g4`,
`ChordParser.py`, `ast.py`, `validator.py`). `cognition/**`: zero matches.
No engine evaluates authority modes; persona authority behaviour (override,
arbiter relations) is not executed anywhere.

**When.** Never executes. There is no authority-model runtime.

**Ownership verdict:** declared-only; §16.25.2-adjacent (authority flows to
arbiters/clusters belong to the deferred cluster semantics boundary).
Corpus evidence is the weakest of all surfaces (id 0.007 / concept 0.013):
the model does not meaningfully consume it either.

## 4. `aggregation_modes`

**Declared shape.** `allowed` + `default` (e.g. `weighted_majority`); ≈90.4
chars/prompt.

**Who consumes.** Grammar/parser/validator only. `cognition/**`: zero
matches. No aggregation engine exists; consensus/arbiter activation is
expressly deferred (DP-2, M.5; §16.25.2 boundary).

**When.** Never executes. Cluster aggregation is not part of the delegated
single-persona execution path exercised by this corpus.

**Ownership verdict:** declared-only, deferred. Corpus evidence: id 0.092
(eligible 120 pairs where markers exist), concept 0.167 — weak either way.

## 5. What Actually Executes Today (contrast, evidence for the allocation question)

The engine-owned operational set in the delegated path:

| Operation | Surface | Where |
|---|---|---|
| Behaviour-mode evaluation (active modes; triggered evaluation) | `behaviour_modes` | `BehaviourEngine`, wired in `cognition/engine/orchestrator.py` (executed pre/post reasoning) |
| Effective-weight composition | `weights.base` | `cognition/weights/engine.py` `_compose_weights` — base + deterministic generic biases; `dynamic_rules` **not** evaluated |
| Memory scope/state | `memory` | `MemoryManager.allocate_persona_scope` (`orchestrator.py` L158) |
| Hook execution | `hooks` | `HookRuntime` before/after reasoning |
| io shape validation | io schema/contract | `cognition/io/validator.py`; loud shape validation in `cognition/engine/runtime.py` |

Note the A-2-corpus fact that `prompt_triggered_modes_mean` = 0.0 for all 16
personas: the behaviour engine runs, but trigger evaluation produces no
triggered modes on this corpus — accepted F-2 stands, and trigger *promotion*
(declared triggers actually evaluating) is a DP-C5 candidate, not a current
capability.

## 6. Ambiguity Register (explicit)

| Surface | Verdict |
|---|---|
| `inheritance_rules` (behavioural flags) | **Ambiguous-by-absence**: projected to the LLM (declared-only), never consumed by engine; semantics undefined in executable terms |
| `authority_model` | Unowned today; semantics belong to deferred §16.25.2 boundary |
| `aggregation_modes` | Unowned today; semantics belong to deferred §16.25.2 boundary |
| `consensus_behaviour` | Unowned today (zero consumers); vote/veto/threshold semantics deferred (DP-2; §16.25.2) |

No activation, promotion or deferral action is taken in this tranche; the
ownership/deferral options are packaged in `m5s4c-decision-package.md`
(DP-C2/DP-C5).

---

**Prepared By:** Zed (GC)
**For:** fig (figurativelycthulhu, tech lead)
**Scope:** HITL-3 Batch M — Grammar Unification & Cognition Engine Integration