# M.5.4.D-2 Implementation Report — Dynamic Rules Ownership Resolution

| Field | Value |
| --- | --- |
| Authority | fig (figurativelycthulhu, tech lead) |
| Executor | Zed (GC) |
| Date | 2026-10-02 |
| Tranche | HITL-3 / Batch M — M.5.4.D-2 (DP-C5-P1) |
| Status | COMPLETE — ACCEPTED — CLOSED (tech-lead review ratified 2026-10-02) |
| Mode | Implementation and Infrastructure |

Authoritative inputs: D-2 directive; M.5.4.C DP-C5-P1; G-1 ruling (Option A,
Engine-Composed); G-2 alignment (fail-closed semantics); D-1 accepted baseline.
Companion design document: `docs/design/cognition/m5s4d2-rule-evaluation-design.md`
(Rule Evaluation Design §1, Weight Composition Design §2, Updated Ownership
Report §3).

---

## Tech-Lead Acceptance (2026-10-02)

| Field | Value |
| --- | --- |
| M.5.4.D-2 | **ACCEPTED — COMPLETE — CLOSED** |

**Review note (verbatim):**

> D-2 proves rule execution.
>
> D-2 does not prove operational behavioural impact.
>
> Operational impact remains blocked behind context derivation and future
> validation corpus work.

Recording: this note ratifies the report's §5 architectural finding as the
authoritative interpretation of the D-2 evidence — the engine-level firing
matrix proves rules execute and compose correctly; the delegated corpus path
demonstrates no behavioural change because the delegated context carries no
categorical intent/risk values. Operational impact therefore remains blocked
behind (a) **context derivation** — the trigger-evaluation activation review
(priority P2 / D-3), not commenced and not authorised by D-2's acceptance —
and (b) **future validation corpus work** (D-5, not authorised). Nothing in
this acceptance authorises either gate.

---

## 1. Scope Executed

Implemented engine-side consumption of `cognition.weights.dynamic_rules` such
that declared rules contribute to effective-weight composition:

- **Evaluation point** — `WeightCompositionEngine.compose_persona_weights`
  extracts the declared rules from `model.cognition["weights"]["dynamic_rules"]`
  (the authoritative declared carrier; `model.weights` remains the flat base
  map) and evaluates them inside the weight-composition pipeline, after base
  composition and the existing deterministic context biases (which are
  unchanged).
- **Rule semantics** — exact string equality between the engine-known context
  keys (`user_intent`, `cluster_type`, `risk_level`) and declared branch keys;
  additive deltas; keys absent from base are created at their delta; no
  clamping, no interpretation (G-2 fail-closed alignment; trigger activation
  remains D-3/P2 and was NOT performed).
- **Determinism** — fixed engine evaluation order (`user_intent →
  cluster_type → risk_level`, then unknown declared keys sorted), sorted
  in-branch application, order-independent accumulation. Declaration order in
  the Chord source has no influence on results (unit-pinned).
- **Fail-closed posture** — malformed rules / groups / branches / deltas do
  not execute and are recorded with machine-readable reasons; unexpected
  application failure preserves the pre-rule composed weights; rule
  evaluation never raises into composition (base-weight failure semantics
  unchanged and still loud).
- **Explainability (RG-4)** — `evaluate_dynamic_rules` returns a JSON-able
  trace: `executed` (which rule, which context value matched, what
  modification) and `skipped` (why each non-execution occurred).
- **Materialisation** — the orchestrator prompt path
  (`prepare_persona_prompt`, the single production prompt path shared by
  delegated execution and Mode B) threads the trace into the builder **only
  when at least one rule executed**; the builder carries it (optional kwarg,
  default `None`) and the renderer surfaces it in REALISED EXECUTION STATE.
  Gating consequence: prompts change only where realised cognition changed.
- **New engine API** — `compose_persona_weights_with_trace(model, context)`
  (one evaluation → weights + trace). `compose_persona_weights` signature and
  return type unchanged; all existing callers (CLI, persona viewer, debug
  tools, persona scoring) transparently receive rule-aware weights.
- **Clusters unchanged** — `compose_cluster_weights` never consumes dynamic
  rules (cluster surfaces out of D-2 scope; pinned by test).

Not performed (per directive): trigger activation, tier implementation,
provider execution, behaviour corpus generation, authority-model /
aggregation-mode / consensus / runtime-inheritance activation, grammar
changes, adapter retirement, registry redesign.

## 2. Rulings Honoured

| Ruling | Honouring |
| --- | --- |
| G-1 Option A (Engine-Composed) | Rules evaluated inside the composition engine; the engine is the authority; the LLM consumes only the realised effective weights and (when fired) the evaluation trace. |
| Directive: allowed inputs | Only `user_intent` / `cluster_type` / `risk_level`; rules referencing anything else do not execute (`context-key-not-engine-known`). |
| Directive: fail-closed | Per-unit strict validation; no best-effort interpretation; execution failure preserves composed weights. |
| G-2 alignment | Fail-closed semantics throughout; trigger evaluation timing untouched (P2 not started). |
| RG-6 / AC-D2-7 | Evaluation is pure engine computation pre-provider; no provider call is involved or possible. |
| RG-7 / AC-D2-8 | No tier code exists or is consulted; composition proven independent of routing/tier metadata (unit-pinned). |
| RG-5 / AC-D2-6 | No grammar, schema, or persona migration changes; rules parse through the existing `weightsField : WEIGHTS mapValue` production (grammar carries no dynamic-rule production — verified). |

## 3. Mutation Inventory

Production (6 files):

1. `cognition/weights/dynamic_rules.py` — **NEW**. Pure evaluation module:
   `evaluate_dynamic_rules`, `apply_rule_modifications`, `KNOWN_CONTEXT_KEYS`.
2. `cognition/weights/engine.py` — rule extraction (`_extract_dynamic_rules`),
   rule-aware `_compose_weights` (returns weights + trace),
   `compose_persona_weights` rule-aware (signature unchanged),
   `compose_persona_weights_with_trace` (new), `compose_cluster_weights`
   unchanged behaviour (rules=None path).
3. `cognition/engine/orchestrator.py` — `prepare_persona_prompt` uses the
   trace-aware composition and passes the trace to the builder, gated on
   `executed` non-empty.
4. `cognition/prompt_builder/persona.py` — `build(..., dynamic_rule_trace=None)`
   optional kwarg; carries the canonicalised trace top-level when provided.
5. `cognition/provider/render.py` — `_realisation_json` includes
   `dynamic_rule_trace` when present; docstring updated.
6. `cognition/registry/chord_adapter.py` — docstring only (retires the
   "no engine surface evaluates" claim; semantics of `_derive_weights`
   unchanged).

Tests (2 files):

7. `tests/test_hitl_3_batch_m_m5s4d2_dynamic_rules.py` — **NEW**, 55 tests
   covering AC-D2-1/2 and RG-1…RG-7 plus materialisation gating at builder /
   renderer / orchestrator layers and corpus materialisation guards.
8. `tests/test_hitl_3_batch_m_m5s1_materialisation.py` — **one test
   re-baselined** (see Evidence Re-Baselining Appendix).

Evidence and documentation (new artefacts only; nothing accepted overwritten):

9. `tests/results/HITL-3/Batch-M/m5s4d2-dynamic-rules-evidence.py` (+ `.txt`
   transcript; verdict **PASS**, exit 0).
10. `tests/results/HITL-3/Batch-M/materialisations-d2/` — 160/160 corpus.
11. `tests/results/HITL-3/Batch-M/matrix-d2.json`,
    `determinism-evidence-d2.json`, `comparison-d2-vs-d1.json`/`.md`,
    `dynamic-rule-firing-matrix-d2.json`, `fail-closed-evidence-d2.json`.
12. `docs/design/cognition/m5s4d2-rule-evaluation-design.md` (this tranche's
    design + ownership update).
13. `docs/design/cognition/m5s4d2-implementation-report.md` (this document).
14. `conversation_history/HITL-3/Batch-M/session-log.md` — §30 appended.

## 4. Evidence vs Success Criteria

| Criterion | Evidence |
| --- | --- |
| AC-D2-1 rules evaluated by the engine | Firing matrix: 12/12 non-empty-rule personas fire under categorical contexts (`dynamic-rule-firing-matrix-d2.json`); engine trace records every firing. |
| AC-D2-2 effective weights reflect valid rule results | Firing-matrix arithmetic cross-check: effective == pre-rule baseline + trace deltas (0 inconsistencies / 80 entries); unit-pinned exact values (e.g. analyst `logical_structure` 1.0 + 0.2 + 0.3 = 1.5). |
| AC-D2-3 all rollback gates pass | RG-1…RG-7 evidence below. |
| AC-D2-4 determinism demonstrated | Same-context double capture 160/160 byte-identical; cross-context 160/160 byte-identical (identity-independent); repeated-composition equality unit-pinned for all 16 personas; declaration-order independence unit-pinned. |
| AC-D2-5 regression suite passes | 616/616 (23-file accepted suite incl. the new D-2 module), run inside the evidence transcript. |
| AC-D2-6 no grammar changes | `Chord.g4` carries no `dynamic_rules` production; digest recorded in transcript; no grammar file mutated. |
| AC-D2-7 no provider execution required | Guards enforced in script and tests; OLLAMA env never read; corpus backend in-process only. |
| AC-D2-8 no tier implementation performed | No tier code introduced; composition independent of routing/tier metadata (unit-pinned). |
| AC-D2-9 documentation updated | Design doc (§1/§2/§3), adapter docstring retired-claim update, renderer/builder/orchestrator docstrings, this report, session log §30. |
| AC-D2-10 suitable for future validation corpus | All D-2 behaviour is engine-deterministic and trace-explainable; the firing matrix supplies per-persona per-context expected deltas for D-5 corpus design (D-5 remains NOT authorised). |

### Rollback gates

| Gate | Result |
| --- | --- |
| RG-1 determinism | 160/160 same-context + 160/160 cross-context byte-identical; engine composition repeat/order-independent (unit-pinned). 0 failures. |
| RG-2 regression | 616/616 passed (accepted 23-file suite + 55 new D-2 tests). All 16 personas materialise; corpus 160/160 review-ready. |
| RG-3 rule isolation | Corpus: 160/160 prompts byte-identical to accepted D-1 with effective weights identical (no rule fires under the delegated context). Engine: S1 delegated-style 16/16 isolated; 4 empty-group adversarial personas never fire in any scenario; synthetic no-rules personas compose to the exact pre-D-2 baseline. |
| RG-4 explainability | Trace identifies rule (context key + branch), matched context value, and exact modifications; skips carry machine-readable reasons; firing matrix + fail-closed artefacts are the auditable records. |
| RG-5 lossless migration | No grammar/schema change; all real personas still resolve with rules carried verbatim in cognition and base weights flat (`analyst` pinned); corpus materialises 160/160. |
| RG-6 no provider dependency | Evaluation is pre-provider, in-process, pure; guards in script/tests; no OLLAMA/env/network access. |
| RG-7 no tier coupling | No tier surface exists or is consulted; composition identical under differing routing/tier metadata (unit-pinned). |

## 5. Architectural Finding (recorded, not actioned)

Under the delegated execution context translation
(`cognition/engine/runtime.py::_delegation_execution_context`), `user_intent`
carries the **verbatim query text**, `risk_level` defaults to `"low"` absent
governance risk carriage, and `cluster_type` is `None`. Declared rule branches
are categorical (`strict`/`creative`/`exploratory`/`strategic`/`high`/cluster
names) — therefore **no declared rule can fire under the delegated corpus
context**, and the D-2 corpus is byte-identical to D-1 (160/160, recorded in
`comparison-d2-vs-d1.*`). Rule execution is demonstrated engine-side over
categorical contexts (firing matrix).

Whether the delegated context should derive categorical intent/risk values —
and how declared branches map onto the engine's context model — is precisely
the **trigger-evaluation activation review (priority P2)** and is explicitly
out of D-2 scope. No trigger work was performed. The firing matrix provides
the per-persona expected-delta baseline for that future review.

## 6. Evidence Re-Baselining Appendix

Per the standing evidence re-baselining requirement, one accepted test
expectation encoded the retired pre-D-2 semantics and was amended:

- `tests/test_hitl_3_batch_m_m5s1_materialisation.py::
  TestDerivedSurfacesEngineCompatibility::test_weights_engine_consumes_derived_weights`
  — previously asserted composed weights == declared base verbatim (the
  "never-executed" assumption). Re-baselined to the ratified G-1 semantics:
  the test context (`risk_level="high"`) fires analyst's declared
  `risk_level.high → consistency_checking: +0.3`, so the expected composed
  `consistency_checking` is 1.2, with `intent_bias`/`risk_bias` present and
  no `cluster_bias` (`cluster_type=None`). Retired architectural assumption:
  *dynamic rules never modify effective weights*. The amendment is commented
  in place and reflected in the D-2 mutation inventory.

No other accepted evidence required amendment: the A/B/D-1 corpora,
matrices and determinism artefacts are immutable (digest-verified unchanged
before/after the evidence run) and remain valid historical baselines — D-2
corpus byte-parity against D-1 is itself the RG-3 record.

## 7. Mandatory EBA-P Review

- **Host owns authority** — untouched. The delegation seam, provider
  transport, routing, retry, fallback, and governance enforcement are
  unmodified; corpus carriage verified 160/160 (governance schema version,
  delegation counter 1, actor echo, no safety violations).
- **Boundary owns translation** — untouched. The delegated-context
  translation is read as-is by rule evaluation; no new translation surface
  was introduced.
- **Engine owns capability** — strengthened: dynamic rules are now
  engine-composed inside the weight pipeline (G-1). No responsibility moved
  across boundaries in either direction: the engine does not touch provider
  execution or transport, and the host does not evaluate rules.

**No ownership drift, no authority duplication, no shadow execution path, no
EBA-P violation detected.**

## 8. Mandatory Registry Review

No implementation introduced changes to Registry Ownership, Capability
Registry, Discovery, Admission, Precedence, or Reference Ownership
(ADR-0093). The registry adapter's behavioural semantics are unchanged
(docstring only). The corpus exercises the same resolver path
(`resolve_reference`) as accepted D-1.

## 9. Rollback Assessment

Rollback is surgical by file, with no accepted artefact requiring
restoration:

1. Revert the six production edits (delete `cognition/weights/dynamic_rules.py`;
   restore `cognition/weights/engine.py`, `cognition/engine/orchestrator.py`,
   `cognition/prompt_builder/persona.py`, `cognition/provider/render.py` to
   their D-1 state; restore the `chord_adapter.py` docstring).
2. Revert the single M.5.1 test re-baselining (restore the verbatim-base
   expectation).
3. Delete `tests/test_hitl_3_batch_m_m5s4d2_dynamic_rules.py`.
4. Delete the D-2 evidence script, transcript, and the six D-2 artefact files
   plus `materialisations-d2/`.
5. Delete the two D-2 design/report documents and session log §30.

Accepted corpora/matrices (`materialisations/`, `materialisations-a2/`,
`materialisations-M-5-4-B/`, `materialisations-d1/`, all accepted `matrix*` /
`comparison*` / `determinism*` artefacts) are untouched and need no
restoration. Working-tree-reverting commands (`git checkout HEAD --`) remain
prohibited — the tree carries the authorised tranche mutations.

Determinism/evidence quality note: acceptance of D-2 changes cognition
execution semantics; the evidence above (determinism, isolation,
explainability, fail-closed posture, regression) is submitted as the
acceptance basis per the directive's review note.

## 10. Deliverables

| Deliverable | Location |
| --- | --- |
| Implementation Report | `docs/design/cognition/m5s4d2-implementation-report.md` (this document) |
| Rule Evaluation Design | `docs/design/cognition/m5s4d2-rule-evaluation-design.md` §1 |
| Weight Composition Design | `docs/design/cognition/m5s4d2-rule-evaluation-design.md` §2 |
| Determinism Evidence | `tests/results/HITL-3/Batch-M/determinism-evidence-d2.json` |
| Regression Evidence | Evidence transcript §RG-2 (616 passed) + D-2 test module |
| Rollback Assessment | This report §9 |
| Updated Ownership Report | `docs/design/cognition/m5s4d2-rule-evaluation-design.md` §3 |
| Session Log Update | `conversation_history/HITL-3/Batch-M/session-log.md` §30 |

Supporting: `matrix-d2.json`, `comparison-d2-vs-d1.{json,md}`,
`dynamic-rule-firing-matrix-d2.json`, `fail-closed-evidence-d2.json`,
`materialisations-d2/` (160/160), `m5s4d2-dynamic-rules-evidence.txt`
(verdict PASS).

---

## MANDATORY PAUSE

D-2 is **ACCEPTED, COMPLETE and CLOSED** (tech-lead review ratified
2026-10-02, review note recorded above). The acceptance does not authorise
context-derivation work or validation-corpus work: D-3 (trigger evaluation
activation review) remains uncommenced and requires its own authorisation;
D-5 remains NOT authorised; P4 tier work remains uncommenced. No behavioural
optimisation claim is carried forward from this tranche.

**Prepared By:** Zed (GC)
**For:** fig (figurativelycthulhu, tech lead)
**Scope:** HITL-3 Batch M — Grammar Unification & Cognition Engine Integration