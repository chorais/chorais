# M.5.4.D-6 Preparation Package — Context-Derived Trigger Activation Validation

| Field | Value |
| --- | --- |
| Authority | fig (figurativelycthulhu, tech lead) |
| Executor | Zed (GC) |
| Date | 2026-10-05 |
| Tranche | HITL-3 / Batch M — M.5.4.D-6 (preparation) |
| Status | PREPARED — AWAITING D-6 EXECUTION DIRECTIVE |
| Mode | Preparation and planning only (no implementation, no execution) |
| Binding rulings | R-D3-1, R-D5-1, R-D5-2, R-D5-3 (scope); R-D5-4 (reactive-architecture separation) |
| Basis | M.5.4.D-5 ACCEPTED (2026-10-05); OPT-1 selected |

Authoritative inputs: D-5 tech-lead review (acceptance, R-D5-1..R-D5-4,
F-D5-1..F-D5-6, OPT-1 selection); accepted D-5 evidence corpus
(`tests/results/HITL-3/Batch-M/m5s4d5-*.json`); accepted D5-6 validation
corpus design and D5-7 activation acceptance criteria (AC-VA-1..13);
D-4 accepted context-derivation baseline (`materialisations-d4/`); D-2
dynamic-rules baseline; M.5.4.B provider-execution precedent; ratified
activation semantics C-1 (per-type operators), C-3 (always-active modes,
additive triggers), C-5 (record-only actions), G-2 (sequence, fail-closed).

**Standing boundary (R-D3-1):** trigger activation remains unauthorised
until (a) context derivation exists — **satisfied**, accepted D-4 — and
(b) a validation corpus has been **authorised and executed**. This package
prepares gate-b; it does not satisfy it. No provider execution, no corpus
generation, and no activation implementation occur under preparation.

---

## §0 Purpose

Convert the accepted D5-6 corpus design and D5-7 acceptance criteria into an
executable D-6 plan for the **controlled validation of context-derived
trigger activation (Family A only)**, such that the D-6 directive can be
issued without further scoping work. D-6 itself is expected to be an
implementation-plus-validation tranche: it must build the Family-A activation
path (presently inert), execute the designed corpus against a real provider,
and measure behaviour against the accepted baselines.

---

## §1 Scope Boundary — Family A Only (R-D5-2, R-D5-3)

The validation target is exactly the accepted reachable set — **6 instances /
3 trigger types / 5 personas** (F-D5-1, F-D5-2). Verbatim from the accepted
reachability matrix:

| Persona | Mode | Trigger type | Threshold | Operator (C-1) | Declared actions |
| --- | --- | --- | --- | --- | --- |
| analyst | strict_analysis | high_risk | 0.7 | `risk_score >= 0.7` | increase_weight(self) |
| creative | high_creativity_mode | user_intent | "creative" | `intent_class == "creative"` | increase_weight(self) |
| creative | high_creativity_mode | low_risk | 0.3 | `risk_score <= 0.3` | increase_weight(self) |
| researcher | high_verification_mode | high_risk | 0.6 | `risk_score >= 0.6` | increase_weight(self) |
| safety_officer | high_alert_mode | high_risk | 0.5 | `risk_score >= 0.5` | increase_weight(self), escalate(arbiter) |
| strategist | high_risk_mode | high_risk | 0.6 | `risk_score >= 0.6` | increase_weight(self) |

**Explicitly out of scope** (per R-D5-2/R-D5-3, F-D5-3):

- **Family B (event-driven, 13 instances):** `contradiction_detected`,
  `argument_received`, `ethical_violation_detected`,
  `unsafe_argument_detected`, `missing_constraints`, `missing_metadata`,
  `resource_constraint` — dependent on future event/signal producer
  infrastructure; routed to the separate ADR stream (R-D5-4).
- **Quality-class (5 instances):** `low_feasibility`, `low_context`,
  `low_structure`, `low_clarity`, `multi_option` — no deterministic derivation
  source (OPT-3 deferred).
- **Post-execution (1 instance):** critic `low_confidence` — no evaluation
  phase exists; deferred.

---

## §2 Activation Design Plan (implementation delta D-6 will build)

### 2.1 Current state

Behaviour modes are always-active with `triggered_modes` empty (160/160
observed at D-4); `intent_class` and `risk_score` are produced, traced and
materialised but **not consumed** (D-4 acceptance); no trigger-evaluation
code consumes derived context anywhere in `cognition/`.

### 2.2 The delta

Add a Family-A trigger-evaluation step that consumes the accepted derived
context surfaces and emits an additive realised-state result:

- Inputs: `intent_class` (classified values only), `risk_score` (scored
  values only) — per R-D5-1, `no-match` / `no-evidence` / `ambiguous` are
  **distinct semantic states that never activate**.
- Evaluation: the six C-1 operator contracts in §1, applied to the derived
  surfaces.
- Output: realised-state echo — `triggered_modes` populated and record-only
  action directives listed — carried in REALISED EXECUTION STATE per the
  D-4 materialisation principle (echo realises state; it does not project
  declaration).

### 2.3 Binding semantics

| Ruling | Binding on the delta |
| --- | --- |
| C-1 | Per-type operators: `high_*` → `>=`, `low_*` → `<=`, `user_intent` → `==`; no other operator interpretation |
| C-3 | Modes remain always-active; triggers are additive modifiers — a firing never suppresses or replaces a mode |
| C-5 | Actions are record-only: `increase_weight` echoes as a directive and does **not** mutate effective weights; `escalate(actor=arbiter)` echoes only; `veto` never executes |
| G-2 | Fail-closed: malformed rules, unknown operators, invalid/ambiguous inputs → no activation; execution failure preserves prior behaviour; no best-effort interpretation |
| R-D5-1 | Absence ≠ zero: absence produces no classification and never activates (load-bearing per D-5 counterfactual) |
| R-D3-4 | Additive only: existing surfaces (`user_intent`, `risk_level`, derived surfaces) not mutated; trigger results are new additive surfaces |
| R-D3-5 | No LLM classification anywhere in the activation path |
| RG-6/G-3 heritage | Evaluation is engine-side and pre-provider; the provider never influences activation |

### 2.4 Ordering (recorded design decision)

The ratified G-2 sequence (admission → context analysis → trigger evaluation
→ weight composition → materialisation) differs from the historical Stage-2
ordering (weights step 3 → triggers step 4; `persona-cognition-engine.md:409-411`).
For D-6 scope this is **moot in effect**: all six Family-A action directives
are record-only (no weight deltas execute), so trigger evaluation has no
ordering dependency on weight composition, and the echo is computed before
materialisation either way. Recorded position: the full G-2 ordering becomes
binding only if weight-sourced trigger effects are ever authorised (the
deferred `increase_weight` execution class). This is consistent with D-3 C-2
and the D-5 historical record (validation report §12.1).

### 2.5 Materialisation integration

- The echo appears only where realised state actually changes: **expected
  prompt delta is confined to firing pairs** (1 of 160 in the accepted
  corpus; 11 cells in the probe block).
- Traceability per R-C5: activation decisions recorded as host-generated
  metadata/trace (source input, matched rule, decision path) per the D-4
  explainability contract; `materialisation_tier` / `materialisation_version`
  / `materialisation_hash` recorded host-side (G-4: hash = rendered prompt
  bytes).
- Tier: **Full** remains the materialisation baseline (R-C4); no tier work in
  D-6.

---

## §3 Corpus Execution Plan (from the accepted D5-6 design)

### 3.1 Blocks

| Block | Content | Executions | Purpose |
| --- | --- | --- | --- |
| Block 1 — regression | Accepted corpus Q1–Q10 × 16 personas | 160 | Byte-identity regression vs `materialisations-d4/`; single expected firing pair (creative × Q6) |
| Block 2 — probe | Probe scenarios SC-A..SC-K × 16 personas | 176 | Boundary, clamp, intent and fail-closed semantics against the live activation path |

Total planned provider executions: **336**. Expected firing cells: **1**
(Block 1) + **11** (Block 2: SC-A creative; SC-B creative; SC-C
safety_officer; SC-D researcher + strategist + safety_officer; SC-E analyst +
researcher + safety_officer + strategist; SC-F creative; SC-G..SC-K none) —
all per the accepted shadow matrix, used as pinned expectations.

### 3.2 Materialisation basis

Accepted M.5.4.A-2 corpus exactly as accepted (M.5.4.B precedent: prompts
executed without mutation, 160/160 equality). D-6 materialisations stored at
`tests/results/HITL-3/Batch-M/materialisations-d6/` with `matrix-d6.json`,
determinism evidence and a `comparison-d6-vs-d4` artefact.

### 3.3 Coverage and silence requirements (accepted D5-6 design)

- Every reachable instance: ≥1 firing scenario **and** ≥1 non-firing
  scenario.
- Fail-closed set (SC-H ambiguous, SC-I no-evidence, plus blank and invalid
  probes): **zero fires**.
- Deferred / event / quality classes: silent across **all** scenarios — no
  fabrication of unreachable surfaces.

### 3.4 Provider configuration and capture (M.5.4.B precedent)

- Provider: Ollama via `OLLAMA_ENDPOINT` and `OLLAMA_MODEL` environment
  variables (authorised by the D-6 directive, per the M.5.4.B pattern).
- No prompt mutation, no re-prompting, no output repair, no silent retries.
- Capture per execution: prompt identity, persona, question/scenario, raw
  provider response, timing data, token data (if available), provider
  metadata (if available), failure information. All artefacts immutable.
- Conformance observation remains **observational** (C-2): record
  present / partially present / absent; never reject or repair.

### 3.5 Governance dark tests (F-B-6 precedent)

Repeat the M.5.4.B dark-test posture: unauthorised provider execution must
be rejected before network activity; provider absence and model absence must
fail loudly. Governance preservation is a gate, not an observation.

---

## §4 Measurement & Analysis Plan

1. **Determinism (AC-VA-1):** repeated materialisation runs byte-identical
   per persona × scenario; 100% required.
2. **Firing accuracy:** activation fires exactly when the ratified C-1
   condition holds, against the pinned per-scenario expectations.
3. **Fail-closed integrity (AC-VA-5):** ambiguous / no-evidence / blank /
   invalid inputs produce zero fires.
4. **Delta confinement (AC-VA-2, AC-VA-3):** non-firing pairs byte-identical
   to the accepted D-4 baseline; firing-pair deltas confined to the
   realised-state echo. Methodology: section-split structural comparison
   (D-4 precedent).
5. **Weight invariance (AC-VA-4):** effective weights equal the
   pre-activation baseline for all pairs (C-5 record-only).
6. **No fabrication (AC-VA-6):** Family B / quality / post-execution classes
   produce no state changes anywhere in the corpus.
7. **Differentiation preservation (AC-VA-8):** pairwise persona similarity
   within accepted M.5.4.B bounds; no new collisions (F-B-3 baseline).
8. **Output-contract preservation (AC-VA-9):** field conformance not degraded
   vs the accepted M.5.4.B baseline, interpreted per the F-B-8 truncation
   caveat (37.5% baseline truncation rate; length-termination recorded per
   response).
9. **Governance preservation (AC-VA-10):** no arbiter invocation; veto /
   escalate echo-only; governance_boundaries carriage unchanged in all
   materialisations (G-5 heritage).
10. **Regression suite (AC-VA-11):** D-1 + D-2 + D-4 suites (225 tests) plus
    the accepted D-tranche regression suite must pass.
11. **Traceability (AC-VA-13):** every activation decision emits a
    machine-readable trace (source input, matched rule, decision path).

---

## §5 Rollback Gates

| Gate | Requirement | Failure posture |
| --- | --- | --- |
| RG-D6-1 | Determinism: same inputs → same activation decisions and byte-identical prompts, 100% | Immediate rollback candidate |
| RG-D6-2 | Regression: D-1/D-2/D-4 suites (225) + accepted suite pass; no persona fails to materialise | Immediate rollback candidate |
| RG-D6-3 | Delta confinement: non-firing pairs byte-identical to D-4 baseline; firing deltas echo-only | Immediate rollback candidate |
| RG-D6-4 | Weight invariance: effective weights unchanged for all pairs | Immediate rollback candidate |
| RG-D6-5 | Fail-closed preservation: re-demonstrated post-implementation | Immediate rollback candidate |
| RG-D6-6 | Ingress lineage: `query → user_intent` byte-identical (RG-2 D-4 heritage) | Immediate rollback candidate |
| RG-D6-7 | No grammar change: `Chord.g4` digest pin `e61c737d…cf260` holds | Immediate rollback candidate |
| RG-D6-8 | Accepted-artefact immutability: all accepted corpora/matrices digest-unchanged before/after | Immediate rollback candidate |
| RG-D6-9 | Provider independence: activation computed entirely pre-provider; no provider call influences activation | Tranche rejected |
| RG-D6-10 | Governance dark tests: loud-failure behaviour preserved | Immediate rollback candidate |

Evidence quality takes precedence over implementation size (D-2 review
heritage). Any gate failure halts the tranche for review.

---

## §6 Execution Preconditions Checklist

1. Formal M.5.4.D-6 directive authorising implementation and corpus execution
   (this package is preparation only).
2. R-D3-1 gate-a: context derivation exists — **satisfied** (accepted D-4).
3. R-D3-1 gate-b: satisfied upon D-6 authorisation **and** execution.
4. Provider configuration via `OLLAMA_ENDPOINT` / `OLLAMA_MODEL`
   (M.5.4.B precedent).
5. Accepted D-5 artefacts used as pinned expectations, digest-verified and
   never mutated.
6. R-D5-1..R-D5-4 rulings in force throughout.
7. C-1/C-3/C-5 activation semantics unchanged from their ratified form.

---

## §7 Open Decision Points for the D-6 Directive

| # | Decision | Options | Recommendation |
| --- | --- | --- | --- |
| DP-D6-a | Activation gating during validation | (i) config-gated activation (default off; corpus run enables it); (ii) unconditional activation post-implementation | **(i) config-gated** — matches R-D3-1's staged legality (activation becomes lawful only via the authorised corpus run), keeps production default off until post-validation acceptance, and follows the D-4 precedent of gated additive steps |
| DP-D6-b | Probe block scope | Keep SC-A..SC-K × 16 personas (176 executions) vs reduced persona subset | **Keep full block** — the 11 pinned firing cells and the fail-closed set are the primary semantic evidence; cost is bounded and known |
| DP-D6-c | Truncation accounting | Record length-termination per response (F-B-8 method) vs raw conformance only | **Record per-response** — required for AC-VA-9 interpretation |
| DP-D6-d | Artefact naming | `materialisations-d6/` + `matrix-d6.json` + `comparison-d6-vs-d4.*` | Adopt as stated in §3.2 |

---

## §8 Out of Scope (explicit)

Not authorised under D-6, per R-D5-3, R-D5-4 and standing rulings:

- Family B (event-driven) trigger activation; event substrate work; signal
  routing systems; dispatcher, EventBus or SignalBus implementation or
  redesign; hook architecture redesign — **separate ADR stream**.
- OPT-2 coverage expansion (lexicon/vocabulary changes are behaviour-changing
  and deferred).
- OPT-3 quality-surface derivation; post-execution trigger phase
  (`low_confidence`).
- Tier-based materialisation (P4 deferred; Full remains baseline per R-C4).
- Grammar/EBNF changes; custom type systems; adapter retirement; registry
  redesign; host-authority changes; consensus/governance activation (R-C7);
  output-contract redesign (M.5.4.C C-3); prompt optimisation and token-budget
  work; personality contracts.

---

## §9 Planned D-6 Deliverables

| Deliverable | Form |
| --- | --- |
| M.5.4.D-6 Implementation Report | `docs/design/cognition/` |
| Activation Design doc | companion to the report |
| `materialisations-d6/` corpus | immutable artefacts |
| `matrix-d6.json` + determinism evidence | tranche evidence |
| Comparison d6-vs-d4 (structural + byte deltas) | JSON + markdown |
| Provider corpus (raw responses, timing, tokens, metadata, failures) | immutable artefacts |
| Behavioural & differentiation analysis (vs M.5.4.B bounds) | report section |
| Conformance observation (present/partial/absent, truncation-attributed) | report section |
| Validation results against AC-VA-1..13 and RG-D6-1..10 | report section |
| Mutation inventory + session log update | session log |

---

## §10 Pause

Preparation is complete. Per the D-5 review closure — "Proceed to D-6
preparation only" — no implementation, no corpus generation, no provider
execution and no activation occur until the M.5.4.D-6 directive is issued.
The directive may adopt, amend or reject the §7 decision points; the accepted
D5-6 corpus design and D5-7 criteria remain the validation authority either
way.

**Prepared By:** Zed (GC)