# M.5.4.D-5 Validation Report — Behavioural Validation Corpus

| Field | Value |
| --- | --- |
| Authority | fig (figurativelycthulhu, tech lead) |
| Executor | Zed (GC) |
| Date | 2026-10-05 |
| Tranche | HITL-3 / Batch M — M.5.4.D-5 |
| Status | COMPLETE — ACCEPTED — CLOSED (tech-lead review ratified 2026-10-05) |
| Mode | Analysis / shadow-only (D-5 measures impact; D-5 does not create impact) |
| Evidence script | `tests/results/HITL-3/Batch-M/m5s4d5-validation-corpus-analysis.py` (exit 0, VERDICT PASS) |
| Transcript | `tests/results/HITL-3/Batch-M/m5s4d5-validation-corpus-analysis.txt` (source appended) |

Authoritative inputs: D-5 directive (authorised 2026-10-02); D-4 accepted baseline
(`intent_class` / `risk_score` — produced, traced, materialised, **not consumed**);
D-3 ratified rulings (C-1 per-type operator contract, C-3 always-active modes /
additive triggers, C-5 record-only actions, R-D3-1 dual activation gate, G-2
sequence + fail-closed); R-D3-2..R-D3-5; M.5.4.B evidence corpus; M.5.4.C
decision package. Companion evidence: the eight D-5 JSON artefacts listed in
§12.

**Standing constraint honoured throughout:** trigger activation remains
prohibited. All analysis in this tranche was produced by a script-local shadow
evaluator (`_shadow_evaluate`) with zero mutations to `chorais/` production
code. No provider execution, no network, no OLLAMA reads.

---

## Tech-Lead Acceptance (2026-10-05)

| Field | Value |
| --- | --- |
| M.5.4.D-5 | **ACCEPTED — COMPLETE — CLOSED** |

**Review rulings (verbatim / near-verbatim):**

> Primary question accepted: trigger-capable context consumption can be
> analysed safely without activation. Mechanical trigger activation risk is
> low; the dominant limitation is derivation coverage. Accepted finding:
> **Coverage > Activation** as the current programme constraint.
>
> R-D5-1: absence semantics ratified. No evidence ≠ Zero. Absence shall
> remain a distinct semantic state; future derivation surfaces may not coerce
> absence into numerical zero without explicit authority. The D-5 evidence
> demonstrates that the absence distinction is load-bearing.
>
> R-D5-2: the trigger corpus is formally recognised as two families —
> **Family A** (context-derived: high_risk, low_risk, user_intent) and
> **Family B** (event-driven: contradiction_detected, argument_received,
> resource_constraint, ethical_violation_detected). Future work treats the
> families separately; the D-6 pathway applies only to Family A.
>
> R-D5-3: M.5.4.D-6 is limited to validation of Context-Derived Trigger
> Activation only. Event-driven activation, event substrate work, signal
> routing, dispatcher/EventBus/SignalBus and hook-architecture redesign are
> not authorised. The event architecture discussion is a separate stream.
>
> R-D5-4: the hooks/signals/events/triggers/actions discussion is broader
> than M.5.4 and shall be pursued through a separate ADR and architecture
> review stream. It shall not block D-6 execution.

**OPT selection:** **OPT-1 accepted** (authorise D-6: controlled validation
of the accepted context-derived trigger family). OPT-2 (coverage expansion)
and OPT-3 (event/quality surfaces) deferred.

**Accepted findings:** F-D5-1 (6 reachable instances / 3 trigger types);
F-D5-2 (reachability limited to context-derived classes); F-D5-3 (remainder
architecturally unreachable — missing event/signal producers, quality
surfaces and execution phases, not implementation defects); F-D5-4 (corpus
blast radius extremely small — mechanically safe for future validation);
F-D5-5 (fail-closed confirmed); F-D5-6 (no executable trigger actions;
deferred/unowned/arbiter-bound classes correctly classified).

Recording: acceptance recorded here, in session-log §33 and in the D-6
preparation package (`docs/design/cognition/m5s4d6-preparation-package.md`).
D-5 closure carries no further authorised activity; D-6 proceeds to
**preparation only** pending its execution directive.

---

## §0 Primary Question Answered

Directive primary question:

> Given the accepted D-4 derived context model: what behavioural effect would
> trigger-capable context consumption introduce? And can that effect be
> measured safely before trigger activation is authorised?

Answer: **Yes — the effect is measurable, small, and bounded, without
activating anything.** Under ratified C-1/C-3/C-5 semantics, the declared
trigger corpus would fire on exactly **1 of 160 corpus pairs**
(`creative × Q6`, `low_risk` boundary 0.3 ≤ 0.3), affecting at most
1 persona's realised-state echo with weights untouched. Worst-case declared-
lexicon probing (SC-E, risk=1.0) reaches 4 personas and produces only
record-only directive echoes. Fail-closed behaviour is demonstrated across
all ambiguous / no-evidence / malformed-context probes (12/12 no-fire).

The **binding constraint is not activation mechanics — it is derivation
coverage**: intent_class classifies 1/10 corpus questions, risk_score scores
1/10. 76% of shadow cells are `cannot_evaluate` because the derived context
surfaces have nothing to say, not because triggers are broken.

---

## §1 D5-1 — Trigger Reachability Analysis

Census cross-check: live re-census of all 16 personas resolved via the
registry resolver produced **25 declared trigger instances / 16 distinct
types**, with **0 mismatches** against the accepted D-3 census
(`m5s4d3-declared-trigger-census.json`, digest-verified unchanged).

Reachability matrix (`m5s4d5-trigger-reachability-matrix.json`):

| Class | Instances | Types | Detail |
| --- | --- | --- | --- |
| `reachable-context-derived` | 6 | 3 | `high_risk` ×4 (analyst ≥0.7, researcher ≥0.6, safety_officer ≥0.5, strategist ≥0.6); `low_risk` ×1 (creative ≤0.3); `user_intent` ×1 (creative == "creative") |
| `deferred-post-execution` | 1 | 1 | critic `low_confidence` (threshold 0.4) — confidence is a result-phase surface and no post-execution trigger-evaluation phase exists (consistent with D-3 §4.3) |
| `impossible-event` | 13 | 7 | `argument_received`, `contradiction_detected`, `ethical_violation_detected`, `unsafe_argument_detected`, `missing_constraints`, `missing_metadata`, `resource_constraint` — event/signal-coupled by design, not derivable from `intent_class`/`risk_score` |
| `impossible-quality` | 5 | 4 | `low_feasibility`, `low_context`, `low_structure`, `low_clarity`, `multi_option` — output-quality/interaction surfaces with no deterministic derivation source |

**Delta vs D-3:** D-3 classified 4 types / 7 instances as "satisfiable with
derivation" (`high_risk`, `low_risk`, `user_intent`, `low_confidence`). With
D-4 built, `low_confidence` is reclassified `deferred-post-execution` (D-4
derives intent/risk only). Reachable now: **3 types / 6 instances — 24% of
the declared corpus.** Reachability is mechanically complete for everything
D-4 can produce; the residual classes are unreachable for *architectural*
reasons (event coupling, missing derivation surfaces, missing execution
phase), not for want of a lexicon.

---

## §2 D5-2 — Classification Coverage

Coverage matrix (`m5s4d5-trigger-coverage-matrix.json`), over the accepted
Q1–Q10 corpus:

| Surface | Classified / Scored | No-match / No-evidence | Ambiguous | Notes |
| --- | --- | --- | --- | --- |
| `intent_class` | 1/10 (Q3 → `strategic`) | 9/10 | 0 | Vocabulary histogram: {strategic: 1} |
| `risk_score` | 1/10 (Q6 → 0.3) | 9/10 | — | Value histogram: {0.3: 1} |

Realised-state surfacing (D-4 echo): 2/10 questions carry a derived value
into REALISED EXECUTION STATE (Q3 intent, Q6 risk).

**Counterfactual (load-bearing finding):** under a hypothetical 0.0-coercion
design (treating no-evidence as zero), `creative/low_risk` (≤ 0.3) would fire
on **9/10** questions. The accepted D-4 design — `no-evidence ≠ 0.0`,
absence produces no classification — is therefore demonstrated to be
**load-bearing**: it alone prevents an order-of-magnitude activation inflation
from silent context.

Coverage gaps are lexicon-bound, not logic-bound: Q6 scores only because
"production"/"security" lexicon terms match; the remaining questions use
governance/ethical/adversarial language outside the current vocabulary.

---

## §3 D5-3 — Simulated Activation Analysis (shadow only)

Corpus shadow pass (`m5s4d5-shadow-activation.json`): 250 cells
(25 reachable-relevant instances × 10 questions) →

| Result | Cells | Share |
| --- | --- | --- |
| `would_fire` | 1 | 0.4% |
| `no_fire` | 59 | 23.6% |
| `cannot_evaluate` | 190 | 76.0% |

The single corpus firing pair:

- `creative × Q6` via `low_risk`: derived `risk_score` 0.3 ≤ threshold 0.3 —
  exact boundary equality (single lexicon weight, no summation; float-safe by
  construction).

Fail-closed demonstrations: 12/12 checks (reachable instances ×
ambiguous / no-evidence / blank-context probes) → **no-fire**. Malformed and
absent context never activates.

Probe matrix SC-A..SC-K (pinned contexts, 11/11 pins matched, all
deterministic on replay):

| Probe | Context | Firing |
| --- | --- | --- |
| SC-A | risk 0.2 | creative/low_risk (0.2 ≤ 0.3 — `low_*` fires on any risk at or below threshold) |
| SC-B | risk 0.3 | creative/low_risk (boundary-inclusive ≤) |
| SC-C | risk 0.5 | safety_officer/high_risk (boundary ≥) |
| SC-D | risk 0.6 | researcher + strategist + safety_officer |
| SC-E | risk 1.2 → clamp 1.0 | analyst + researcher + safety_officer + strategist |
| SC-F | intent creative | creative/user_intent |
| SC-G | intent "strict and rigorous" | none (classified strict — no strict-consuming trigger declared) |
| SC-H | intent ambiguous | none (fail-closed) |
| SC-I | no evidence | none (fail-closed) |
| SC-J | tier-2 strategic | none |
| SC-K | tier-1 priority ("solution strategy" beats "novel") | none (classified strategic, not creative) |

*Operator-contract note:* the executed probe matrix confirms C-1 semantics —
`low_*` → `<=` (SC-A 0.2 and SC-B 0.3 both fire creative/low_risk; boundary
inclusivity demonstrated at exactly 0.3, matching the corpus firing at Q6's
exact 0.3), `high_*` → `>=` (SC-C fires at exactly 0.5), `user_intent` →
`==` (SC-F), `any` → presence.

Probe firing cells total: **11**. All probe results replay deterministically
(21/21 CC-2 replay/pin checks passed).

---

## §4 D5-4 — Blast Radius Analysis

`m5s4d5-blast-radius.json`:

- **Corpus blast radius: 1/160 pairs = 0.625%** (creative × Q6, realised-state
  echo only — weights untouched per C-3/C-5).
- **Context-capable personas: 5/16** — analyst, creative, researcher,
  safety_officer, strategist. The remaining 11 personas produce an all-X
  heat map (no reachable triggers): chaos_monkey's `argument_received` etc.
  are event-class and unreachable.
- **Worst-case declared-lexicon probe (SC-E, risk=1.0):** 4 personas affected,
  producing **5 record-only directive echoes** — `escalate(actor=arbiter)` on
  safety_officer echoes as metadata only; veto/weight directives do not
  execute (C-5).
- **Mechanism note:** activation under C-3/C-5 would alter the realised-state
  echo (`active_directives`, directive listing) and nothing else — no weight
  mutation, no mode change, no action execution.

---

## §5 D5-5 — Action Dependency Analysis

`m5s4d5-action-dependency-matrix.json` — 17 mode-level action directives
classified:

| Class | Count | Detail |
| --- | --- | --- |
| Executable | 0 | none — no action in the corpus is runtime-executable today |
| Deferred | 12 | 11 × `increase_weight` (deferred by D-2-derived ownership: weight composition is engine-owned; trigger-sourced weight deltas would require a ratified composition hook) + `veto` (C-5 record-only) |
| Unowned | 4 | `attack_structure`, `perturb`, `invert`, `simulate_threat` — reasoning-operations vocabulary with no runtime owner (cf. M.5.4.C transformation_rules classification: Optional→Desirable) |
| Arbiter-dependent | 1 | `escalate(actor=arbiter)` (safety_officer) — requires the deferred §16.25.2 arbiter surface; echoes record-only today |

Special attention items per the directive: `escalate(actor=arbiter)` and
`veto` are both **record-only by ratified ruling (C-5)** and would remain
echo-only under any future activation. No action implementation was
performed.

---

## §6 D5-6 — Validation Corpus Design (design only; NOT authorised for execution)

`m5s4d5-validation-corpus-design.json` specifies the future activation
corpus:

- **Persona set:** all 16 approved personas (full coverage, including the
  11 non-context-capable personas as regression witnesses).
- **Scenario set:** the accepted Q1–Q10 corpus **plus** probes SC-A..SC-K
  (pinned deterministic contexts exercising boundary, clamp, intent, and
  fail-closed classes) → 176+ executions per materialisation tier.
- **Trigger coverage set:** all 6 reachable instances must be exercised ≥1
  firing and ≥1 non-firing; fail-closed classes (ambiguous, no-evidence,
  malformed) exercised per-instance.
- **Reachability set:** matrix §1 is the authoritative reachability source;
  `deferred-post-execution` and event/quality classes are out of scope for
  the corpus and flagged as non-activatable.
- **Baseline regression:** 160-pair comparison against the accepted
  `materialisations-d4/` artefacts — byte-equality required except the
  single expected delta (creative × Q6 realised echo).
- **Success metrics:** determinism (100% replay equality), differentiation
  preservation (M.5.4.B similarity thresholds hold), governance preservation
  (dark tests loud-fail), output-contract preservation (conformance deltas
  attributable only to realised-echo addition).
- **Execution preconditions:** explicit tech-lead authorisation of D-6;
  R-D3-1 gate-b satisfied by this corpus' authorised execution.

---

## §7 D5-7 — Activation Acceptance Criteria (definition only)

`m5s4d5-activation-acceptance-criteria.json` — **AC-VA-1..13**, binding on
any future activation tranche. Highlights:

- Determinism: identical inputs → identical activation decisions, 100%.
- Blast-radius bounds: corpus-wide behavioural drift ≤ the designed delta set
  (realised-echo additions only); zero weight mutation; zero action
  execution.
- Fail-closed preservation: ambiguous/no-evidence/malformed context never
  activates (must re-demonstrate post-implementation).
- Differentiation preservation: M.5.4.B persona-distinctiveness thresholds
  hold (no collisions, no collapse).
- Governance preservation: dark-test loud-failure behaviour unchanged;
  record-only status of veto/escalate unchanged.
- Lineage: D-2/D-4 regression suites (225 tests) pass; accepted artefact
  digests unchanged.
- Traceability: every activation decision emits a machine-readable trace
  (source input, matched rule, decision path) per D-4 explainability
  contract.

---

## §8 D-6 Recommendation Package (evidence-only; no implementation proposed)

`m5s4d5-d6-recommendation.json` presents three options for tech-lead
selection:

| Option | Statement | Evidence for | Evidence against |
| --- | --- | --- | --- |
| OPT-1 | Authorise D-6: execute the designed validation corpus against the accepted A-2 materialisation with the 6-instance pre-execution activation | activation semantics fully ratified (C-1/C-3/C-5); 1/160 corpus blast radius; fail-closed proven; D-4 absence design proven load-bearing; M.5.4.B precedent (A-2 corpus executes without mutation) | corpus derivation coverage 10% — most scenarios exercise fail-closed silence rather than firing; provider cost 176+ executions for 11 expected firing cells |
| OPT-2 | Remain disabled; enrich derivation coverage first (lexicon/vocabulary expansion) | would raise coverage so a future corpus measures firing behaviour rather than silence | lexicon/vocabulary expansion is itself behaviour-changing and would require its own validation cycle before activation could be evaluated |
| OPT-3 | Remain disabled pending event/quality surfaces (event-class + quality-class + post-execution phase) | addresses the 19/25 instances unreachable for architectural reasons | largest scope; depends on unresolved substrate disposition (ADR-M3 still open) and does not unblock the 6 reachable instances |

The recommendation is **evidence-only**. Selection belongs to tech-lead
review. No implementation path is proposed in this tranche.

---

## §9 Expected Outcome — Which Statement Is True

The directive offered two acceptable outcomes and asked the evidence to
decide. The evidence separates them:

1. **"Limited activation appears safe" — mechanically true for the 6
   reachable instances.** Deterministic evaluation under ratified semantics,
   1/160 corpus blast radius, fail-closed on every non-evidence path, and
   under C-3/C-5 the entire effect is a realised-state echo.
2. **"Trigger activation should remain disabled" — procedurally true
   today.** R-D3-1's second gate (validation corpus authorised **and
   executed**) is unmet by definition: D-5 designed the corpus; it did not
   execute it. Activation stays forbidden until D-6 (or equivalent) is
   authorised and passes the §7 criteria.

**The binding constraint is derivation coverage (10%), not activation
safety.** Even if activation were authorised immediately, 76% of shadow
cells are `cannot_evaluate`: the derived surfaces are silent for 9/10
questions. The strategic decision for review is therefore not "activate or
not" but **which investment order closes the coverage gap** (OPT-2/OPT-3)
versus validating the already-reachable 24% (OPT-1).

---

## §10 Mutation Inventory

**NONE.** This is an analysis-only tranche:

- Zero mutations to `chorais/` production code (derivation purity scan: True;
  the shadow evaluator is script-local to the evidence script).
- Zero mutations to accepted artefacts: 17 accepted files/directories
  digest-verified identical before/after (`materialisations/`, `-a2/`,
  `-M-5-4-B/`, `-d1/`, `-d2/`, `-d4/`, matrix.json ×5, derivation-matrix-d4,
  determinism-evidence ×2, comparison-d4-vs-d2, D-3 census + dependency
  matrix).
- Grammar pin: `chord/grammar/Chord.g4` digest
  `e61c737d7d55882744f7b1b2064dd75d5c6560c989527666a3b938be3d7cf260` —
  matches the accepted D-4 pin. No grammar changes.
- New artefacts: 8 JSON evidence files + 1 transcript + 1 evidence script +
  this report + session-log §33 (all under `tests/results/HITL-3/Batch-M/`,
  `docs/design/cognition/`, `conversation_history/HITL-3/Batch-M/`).

---

## §11 Validation & Evidence Quality

| Check | Result |
| --- | --- |
| Evidence script exit code | 0 |
| Script verdict | `M.5.4.D-5 VALIDATION CORPUS ANALYSIS VERDICT: PASS` |
| Check summary | `failures: 0` |
| CC-1 census cross-check vs accepted D-3 census | mismatches = 0 |
| CC-2 derivation replay (10 corpus + 11 probes) | 21/21 passed, deterministic |
| Pinned shadow counts | reachability {6,1,13,5}; cells {1,59,190}; probe firings 11; actions {0,12,4,1} — all matched |
| Regression (D-1 + D-2 + D-4 suites, subprocess pytest) | 225 passed, exit 0 (12.97s) |
| Accepted-artefact immutability | 17/17 digests unchanged |
| Grammar digest pin | matched |
| Derivation layer purity (no env/network/provider reads) | True |
| Provider execution / OLLAMA reads | none |

Evidence-quality note: all probe expectations were pinned before execution
and all matched; boundary semantics (`<=` for low_*, `>=` for high_*) are
demonstrated by SC-A/SC-B/SC-C/SC-D at and below exact thresholds, and the
1.2→1.0 clamp by SC-E.

---

## §12 Historical Record — Hooks, Signals and Events (design lineage)

Per directive instruction ("explore conversation_history and docs folders for
anything historical relating to the purposes and capabilities of hooks,
signals and events, and record this historical information in your
reports"), the following lineage was gathered and **line-verified against the
repository today**. It is recorded here because the event-class trigger
classification (§1) cannot be interpreted without it.

### 12.1 Design intent — `docs/design/chorais/persona-cognition-engine.md`

- **§9 Hook Orchestration Runtime** (`:254-272`): hooks execute around the
  persona/cluster reasoning lifecycle — declarations `before_reasoning`,
  `after_reasoning`, `before_cluster`, `after_cluster`; data structures
  `HookCall`/`HookResult`/`HookExecutionReport`; determinism rules "run hooks
  exactly in declaration order" and "hook side effects serialized and
  recorded with **monotonic event index**"; MVP in-process, future "isolated
  sandbox hooks with resource limits".
- **§4 Behaviour Mode Trigger Engine** (`:153-172`): "evaluate
  `behaviour_modes.*.triggers`, apply `actions.on_trigger`, enforce
  `output_requirements`"; deterministic idempotence token
  **`(mode, trigger_hash)`** to prevent re-entry loops (`:165`); MVP
  "synchronous trigger/action execution", future "conditional multi-pass
  trigger graphs" (`:171-172`).
- **Stage-2 execution ordering** (`:409-411`): run `before_reasoning` hooks
  (step 2) → compose effective weights (step 3) → **evaluate behaviour mode
  triggers and actions (step 4)**. Historically the design placed trigger
  evaluation *after* weight composition — consistent with the ratified G-2
  sequence and with D-3 C-2's evaluation-timing analysis.
- **§11 Signal Bus** (`:294+`): "route cognition lifecycle signals and
  publish to observability sinks"; inputs are declared `signals.emits` +
  *optional* listeners; outputs `SignalEvent[]` + sink dispatch. The design
  intent was observability-first: signals were **emit-only** with listeners
  optional — never a control-flow mechanism.

### 12.2 Requirements contract — `docs/personas/cognition-requirements-specification.md`

- **R10 Hook Lifecycle Contract** (`:71-74`): runtime must execute hooks in
  order — personas `before_reasoning` → `after_reasoning`; clusters
  `before_cluster` → `after_cluster`.
- **R11 Signal Contract** (`:76-79`): emit all declared signals; preserve
  deterministic payload ordering; **accept empty `listens_to` sets without
  failure**.

### 12.3 Missing runtime subsystems — `docs/personas/missing-runtime-subsystems.md`

- `:17` — "`weights.dynamic_rules` depends on `user_intent` and
  `risk_level`" (the dependency D-2 implemented).
- `:20` — "**Compute `risk_level` from inputs/signals**" — the historical
  signals-based risk derivation that was **never built**. D-4's deterministic
  lexicon-based derivation is its non-signal realisation; R-D3-5 (LLM
  classification prohibited) and engine determinism motivated the divergence.
- `:57` — "Signals are declared and emitted, but **`listens_to` is empty in
  all assets**" — the historical root of trigger-corpus inertness: nothing
  ever listened.
- `:84-85` — "Action executor **with idempotence guards**"; "**Prevention of
  trigger/action feedback loops**" — both remain binding constraints for any
  future activation (and both are honoured by C-5 record-only actions).

### 12.4 Field taxonomy — `docs/personas/persona-field-taxonomy.md`

- `:166-167` — `behaviour_modes` is a "Conditional runtime adaptation
  profile. **Triggered by risk, contradiction, low-feasibility, or
  argument-received events.**" Event-class triggers are therefore
  **signal/event-name-coupled by design**, not a materialisation accident.
  This is the documentation-level reason D-5 classifies 13 instances as
  `impossible-event` rather than treating them as context-derivation gaps.

### 12.5 M.2 audit — `docs/design/cognition/state-of-the-union.md`

- `:328` (§16, hooks) — "Real stage-hook runner (`before_reasoning`,
  `after`, `before_cluster`, `after`) (`cognition/hooks/runtime.py:30-161`)"
  — status **real**.
- `:346` (§34, signals) — "Real but minimal: `SignalDispatcher.dispatch`
  validates and stores last signal only (`cognition/signals/__init__.py:36-47`);
  `SignalBus` stub separate in `engine/__init__.py:407`" — status **real
  (minimal)**; note "**Two signal surfaces** (`SignalDispatcher` vs
  `SignalBus`)".
- `:396` — duplicated subsystem stubs in `engine/__init__.py` include
  `HookOrchestrationRuntime :364` and `SignalBus :407`, shadowing the real
  implementations.

### 12.6 M.3 substrate classification — `docs/design/cognition/m3-experimental-substrate-classification.md`

- `:54` — **Signals (cognition)**: `cognition/signals/__init__.py`
  (`Signal`, `SignalDispatcher`) = "**Validating-only**" (`_last_signal`, no
  fan-out) vs **runtime fully live** (`SignalManager`,
  `chorais/execution/signal_manager.py`) → **Parallel substrate**.
- `:55` — **Hooks (cognition)**: `cognition/hooks/runtime.py` = "**Name-
  collector only**" (records hook names; declared bodies not executed) vs
  **runtime executes HookIR bodies** (`HookManager`,
  `chorais/execution/hook_manager.py`) → **Parallel substrate** with
  **asymmetric capability**.
- `:119` — the disposition question ("unfinished cognition execution
  mechanics vs abandoned architecture") is **reserved for ADR-M3**, which
  remains open; `m3-materialisation-analysis.md:233-237` records the
  outstanding corollaries ("Ruling required") for arbitration lineage and
  engine Stage 2-6 disposition. `m3-lineage-resolution.md:107` documents the
  git twin pair: `execution/hook_manager.py` (git 2026-05-31) vs
  `cognition/hooks/runtime.py`.

### 12.7 Runtime precedent — BRANCH-0 Task 6.10 and execution substrate

- **Task 6.10 — Signal Semantics** (completed 2026-03-27;
  `conversation_history/BRANCH-0_core-runtime/X0-initial-tasks/X.1-x2-ebnf-ir/2026-03-27-task-6-execution-engine.md:802`):
  `SignalManager` emits declared node/assembly signals; treats
  `on_start`/`on_complete`/`on_error` as built-in lifecycle signals; **every
  emitted signal is recorded as an `Event` whose type is the signal name**
  (`chorais/execution/signal_manager.py:10, :21, :168`) so the `EventRouter`
  can react without a separate routing system; signal state persists in
  `ExecutionContext.signals` under qualified keys
  (`node:<node_id>:<signal>`); **undeclared custom signals are ignored with
  a warning rather than raising** — the runtime substrate's soft posture,
  contrasted with cognition's ratified fail-closed posture.
- `chorais/execution/hook_manager.py:12, :93` — runtime `HookManager`
  executes `HookIR` bodies (the capability the cognition-local hook runtime
  lacks).
- `chorais/execution/types.py:18-29` — `Event` type ("event type (e.g.
  'node_executed', 'route_selected', 'error_occurred')"). In the runtime
  substrate, **events are recorded signals** — the coupling the cognition
  field taxonomy assumed.
- `docs/design/chorais/cognition-engine-api.md:284-288` — `SignalBus`
  contract (`emit`, `emit_many`); `:404` "SignalBus emit-only path"; `:413`
  "signal subscription and filter APIs" explicitly **deferred** — the API
  layer never promised consumer-side reactivity.

### 12.8 Implications for D-5 (recorded, not proposed)

1. The 13 `impossible-event` triggers are **not activation gaps** — they are
   surface-coupled to the signal/event substrate by design (§12.4). Their
   reachability depends on the unresolved M.3 parallel-substrate disposition
   (ADR-M3, still open), not on context lexicons. Any future activation
   tranche must scope event-class triggers separately from
   context-derived triggers.
2. The historical signals-based `risk_level` derivation (§12.3 `:20`) was
   the conceptual ancestor of D-4; D-4's deterministic engine-side realisation
   diverged deliberately (no signals, no LLM) and is consistent with R-D3-5.
3. The runtime's signal→Event→EventRouter chain is the existing house
   pattern for event-driven reaction, but its **warn-and-continue** posture
   (§12.7) differs from cognition's fail-closed posture — any future
   event-trigger activation must explicitly choose which posture governs.
4. The idempotence token `(mode, trigger_hash)` and feedback-loop prevention
   (§12.1, §12.3) pre-date this tranche and remain binding design
   constraints; C-5 record-only actions already honour them.
5. The designed hook placement (`before_reasoning`/`after_reasoning`, §12.1)
   defines where a future post-execution trigger-evaluation phase could sit
   if one were ever authorised — which is why critic's `low_confidence` is
   `deferred-post-execution` rather than impossible: the surface exists, the
   phase does not.

---

## §13 Artefact Index

| Artefact | Path |
| --- | --- |
| Evidence script | `tests/results/HITL-3/Batch-M/m5s4d5-validation-corpus-analysis.py` |
| Transcript (source appended) | `tests/results/HITL-3/Batch-M/m5s4d5-validation-corpus-analysis.txt` |
| D5-1 Reachability matrix | `tests/results/HITL-3/Batch-M/m5s4d5-trigger-reachability-matrix.json` |
| D5-2 Coverage matrix | `tests/results/HITL-3/Batch-M/m5s4d5-trigger-coverage-matrix.json` |
| D5-3 Shadow activation | `tests/results/HITL-3/Batch-M/m5s4d5-shadow-activation.json` |
| D5-4 Blast radius | `tests/results/HITL-3/Batch-M/m5s4d5-blast-radius.json` |
| D5-5 Action dependency matrix | `tests/results/HITL-3/Batch-M/m5s4d5-action-dependency-matrix.json` |
| D5-6 Validation corpus design | `tests/results/HITL-3/Batch-M/m5s4d5-validation-corpus-design.json` |
| D5-7 Acceptance criteria | `tests/results/HITL-3/Batch-M/m5s4d5-activation-acceptance-criteria.json` |
| D-6 recommendation package | `tests/results/HITL-3/Batch-M/m5s4d5-d6-recommendation.json` |
| This report | `docs/design/cognition/m5s4d5-validation-report.md` |
| Session log §33 | `conversation_history/HITL-3/Batch-M/session-log.md` |

---

## §14 Mandatory Pause

Upon completion of this tranche, per directive:

- **PAUSED.** D-6 is not commenced (not authorised).
- Triggers are not activated (R-D3-1 gate-b unmet: validation corpus designed
  but not executed).
- Actions are not executed. Providers are not run. No behavioural scoring is
  performed.
- The tranche awaits tech-lead review; the D-6 recommendation package (§8) is
  the decision input.

**Prepared By:** Zed (GC)