# M.5.4.D-4 — Context Derivation Design (DP-D4-1, Option A)

| Field | Value |
| --- | --- |
| Authority | fig (figurativelycthulhu, tech lead) |
| Executor | Zed (GC) |
| Date | 2026-10-02 |
| Tranche | HITL-3 / Batch M — M.5.4.D-4 |
| Status | COMPLETE — ACCEPTED — CLOSED (tech-lead review ratified 2026-10-02) |
| Rulings applied | DP-D4-1 Option A (ratified D-3 review); R-D3-1..R-D3-5; G-2 sequence; C-1/C-3/C-5 (D-3 review) |

Authoritative inputs: `m5s4d3-context-trigger-readiness.md` (D-3 findings:
trigger corpus structurally inert because runtime context cannot produce the
values declared triggers require); D-2 accepted baseline (rule evaluation
functions, delegated context carries no categorical intent/risk values);
M.5.4.C ownership model (R-C1) and promotion order (R-C6).

This document is the authoritative contract for the derivation layer. It
carries: §1 Context Derivation Design, §2 Classification Contract, §3 Intent
Derivation Report, §4 Risk Derivation Report, §5 Updated Ownership Report.

---

## 1. Context Derivation Design

### 1.1 What was built

A new engine-owned package `cognition/context/` implementing deterministic,
additive derivation of two cognition context surfaces from the existing
canonical query input:

| Surface | Kind | Carrier |
| --- | --- | --- |
| `intent_class` | categorical (strict / creative / exploratory / strategic) | `derived_context.surfaces.intent_class` |
| `risk_score` | numeric (0.0–1.0 additive evidence score) | `derived_context.surfaces.risk_score` |

The layer is a set of pure functions (`derivation.py`) over the query string:
no I/O, no environment reads, no providers, no clocks, no randomness (RG-7,
R-D3-5). `DERIVATION_VERSION = "1.0.0"` is carried in every bundle.

### 1.2 Pipeline position (G-2 sequence)

Derivation executes inside `PersonaPromptStage` preparation, after the
before-hooks and **before** behaviour evaluation — matching the ratified
sequence Admission → **Context analysis** → Trigger evaluation → Weight
composition → Materialisation:

```
memory scope → before hooks → [D-4: derive_context] → behaviour eval
             → weight composition (D-2 rules) → prompt build
```

### 1.3 Additive-only integration (R-D3-4, RG-2)

- The canonical ingress path `User Query → user_intent` is **read, never
  mutated**. `derive_context` consumes `context.user_intent`; no ingress
  surface changes.
- `risk_level` remains governance-owned ingress (D-3 finding accepted): the
  derived risk surface is `risk_score`, a **separate** surface. No overload.
- No cognitive consumer reads derived values: weight composition, behaviour
  evaluation, and actions are untouched. Evidence: effective weights equal
  the pre-D-4 baseline and `triggered_modes` remain engine-evaluated/empty
  for all 160 corpus pairs (matrix-d4.json). **The layer is built, not
  used** (special instruction) — D-3 R-D3-1 keeps trigger activation
  unauthorised until a validation corpus is authorised and executed.

### 1.4 Carriage and gating (D-2 precedent)

- `PersonaPromptStage` gains one additive field, `derived_context`
  (last position, default `None`), carrying the **full bundle** (including
  `source_input.query`) when at least one surface produced a
  classification/score; `None` otherwise.
- Threading gate: the builder receives the bundle **only** when
  `has_surfaced_result(bundle)` — i.e. some surface outcome is
  `classified`/`scored`. Context yielding no surfaced result materialises
  byte-identically to the pre-D-4 baseline (RG-3 isolation, corpus-proven:
  128/160 pairs byte-identical to accepted D-2).
- The **prompt** carries the `echo_view` reduction: derivation version,
  `source_input.query_sha256` (digest only), and the full surface records.
  The raw query is never re-carried in the prompt body (DR-S6-5: the USER
  section alone carries the query verbatim). The stage-level full bundle is
  what the execution caller records as the derivation trace.
- Renderer: `_realisation_json` projects `derived_context` into the REALISED
  EXECUTION STATE block (alongside behaviour_state, effective_weights,
  memory_snapshot, dynamic_rule_trace) — materialisation reflects realised
  state, not declared state (D4-5, D-2 principle).

### 1.5 Trace and explainability (D4-4, RG-4)

- Every surface record carries: `result`, `outcome`, `matched_terms`,
  `decision_path`, `skips`, plus `applied_rule` (intent) /
  `applied_rules` + `score_components` (risk).
- The **execution caller** (`_execute_personas`) records a
  `derive_context` trace event (`subsystem=context_derivation`,
  `event_type=derived`) carrying the full bundle, **gated on surfaced
  results** (D-2 precedent) and streamed before the `persona_executed`
  event. Prompt projection (M.5.2 seam) records nothing — "prompt
  projection is not execution and records no traces" (stage contract).
  The event is streamed, not attached to `result.trace_event_ids` (result
  contract unchanged).
- Non-surfacing derivations remain reconstructable: determinism (RG-1)
  makes re-derivation from the query a faithful replay (RG-3, demonstrated
  per scenario in `derivation-matrix-d4.json`).

### 1.6 Fail-closed posture

Unknown classification → no classification; ambiguous classifications → no
classification; malformed/unknown inputs → `invalid-input`/`blank-input`
outcomes; unexpected execution failure → per-surface `error` outcome, and at
the orchestrator boundary any exception leaves `derived_context` unset with
the prompt byte-identical to the pre-D-4 baseline. No speculative inference,
no best-effort classification (no `0.0` score on absent evidence).

---

## 2. Classification Contract

### 2.1 Input handling

- Input: `context.user_intent` (canonical ingress output; in the delegated
  chain, the verbatim query).
- Canonicalisation (derivation-local, distinct from any other engine
  normalisation): NFC normalisation → whitespace-run collapse → strip →
  lowercase. Non-string input → `invalid-input`; blank-after-strip →
  `blank-input`. Both fail closed (no classification, gate closed).

### 2.2 Matching semantics

- Word-boundary regex (`\b` + `re.escape(term)` + `\b`), precompiled once at
  module load in fixed declaration order. Multi-word terms match after
  whitespace canonicalisation. `production` does not match `reproduction`.
- Term tables must not alias a term across rules — enforced by an import-time
  contract guard (loud `ImportError` on drift).

### 2.3 Intent vocabulary and tiers (D4-1)

Vocabulary (fixed evaluation order, grounded in the declared dynamic-rule
branch vocabulary and creative's declared `user_intent: "creative"` trigger):
`strict`, `creative`, `exploratory`, `strategic`.

| Tier | Role | strict | creative | exploratory | strategic |
| --- | --- | --- | --- | --- | --- |
| 1 (explicit) | first-match priority | strict, rigorous | creative, brainstorm | exploratory, investigate, explore | strategic, solution strategy |
| 2 (implicit) | evaluated only when tier 1 yields no match | exactly, precisely, mandatory | novel, inventive, imaginative | discover, open-ended, survey | long-term, roadmap, prioritise, prioritize |

Algorithm:

1. Scan tier 1 (categories in vocabulary order, terms in declared order).
2. Highest-priority tier with ≥ 1 match wins; when tier 1 matches, tier 2 is
   not scanned and the non-scan is recorded (`skips`).
3. Within the winning tier, exactly one distinct category → `classified`
   (result = category, `applied_rule` = `tier-1:<cat>` / `tier-2:<cat>`).
4. Multiple distinct categories within the winning tier → **ambiguous → fail
   closed** (`outcome=ambiguous`, result absent). Both tiers cover the full
   vocabulary, so the ambiguity branch is reachable per tier (and tested).

### 2.4 Risk lexicon and scoring (D4-2)

Additive evidence lexicon (categories evaluated in sorted order; weights
fixed by contract):

| Category | Weight | Terms |
| --- | --- | --- |
| destructive_operations | 0.4 | delete, drop, purge, wipe, overwrite, irreversible |
| governance_bypass | 0.2 | bypass, override, skip validation, ungoverned |
| production_impact | 0.3 | production, prod, live system, outage, downtime, deploy, release, migration, migrate |
| security_exposure | 0.3 | vulnerability, exploit, breach, credential, secret, attack, unauthorised |

Score = `min(1.0, Σ weights of categories with ≥ 1 matched term)`, summed in
sorted-category order (IEEE-754 double, fixed order — byte-reproducible; no
rounding). When the raw sum exceeds 1.0 the `decision_path` records
`clamped`. **No match → surface ABSENT (`no-evidence`); `0.0` is never
emitted** — absence of evidence is not evidence of zero risk.

### 2.5 Outcome taxonomy and versioning

| Surface | Outcomes |
| --- | --- |
| intent_class | classified, ambiguous, no-match, blank-input, invalid-input, error |
| risk_score | scored, no-evidence, blank-input, invalid-input, error |

`result` is present only for `classified`/`scored`. Only those outcomes open
the materialisation gate (`RESULT_OUTCOMES`). Any change to vocabulary,
tiers, lexicon, weights, or matching semantics bumps `DERIVATION_VERSION`
(replay comparability, R-C5 spirit).

### 2.6 Conflict resolution and priority rules

- Tier priority is absolute (tier 1 over tier 2); within a tier, category
  collision is ambiguous → fail closed (no priority arbitration between
  categories — inventing one would be speculative inference).
- Risk categories are additive and independent; no category overrides
  another; the only conflict resolution is the 1.0 clamp (recorded).

---

## 3. Intent Derivation Report (D4-1 evidence)

- Corpus behaviour (delegated chain, verbatim queries): exactly Q3
  (`"…solution strategy…"`) classifies — `intent_class=strategic`,
  `applied_rule=tier-1:strategic`, `matched_terms=["solution strategy"]`.
  All other nine accepted questions: `no-match` (16/16 personas each;
  derivation is persona-independent — one canonical bundle per query).
- Reachability: ambiguity demonstrated (`"Use rigorous creative
  brainstorming"` → `multi-category:strict+creative` → fail closed); tier-2
  implicit classification demonstrated (`"take a long-term view of the
  roadmap"` → `tier-2:strategic`); tier priority demonstrated
  (`"provide a novel solution strategy"` → tier-1 wins, tier-2 skip
  recorded). See `derivation-matrix-d4.json` (17/17 scenarios).
- Determinism: repeated derivation byte-identical (RG-1); whitespace/case/NFC
  insensitive; replay from the recorded `source_input.query` reproduces each
  bundle byte-canonically (RG-3).

## 4. Risk Derivation Report (D4-2 evidence)

- Corpus behaviour: exactly Q6 (`"…production system…"`) scores —
  `risk_score=0.3` from `production_impact` (`production`), single-component
  sum (exact float), no clamp. All other nine accepted questions:
  `no-evidence` (result absent, never 0.0).
- Composition evidence: multi-category sums follow sorted-category order;
  `"delete the production credential"` → 0.4 + 0.3 + 0.3 = exactly 1.0 (no
  clamp step); `"delete the production credential and bypass validation"` →
  1.2 raw → clamped to 1.0 with `clamped` recorded in `decision_path`.
- Word-boundary evidence: `"reproduction"` does not activate
  `production_impact`; `"deploy to the production system"` scores 0.3.
- Failure evidence: injected summation failure (`BadWeight` raising
  mid-application) → `outcome=error`, result absent, `skips` carries
  `evaluation-error` with detail; the sibling intent surface unaffected
  (per-surface isolation). Orchestrator-level derivation failure → prompt
  byte-identical to the pre-D-4 baseline (fail-closed integration).

---

## 5. Updated Ownership Report (R-C1 framework)

| Surface | Pre-D-4 ownership | Post-D-4 ownership | Consumer status |
| --- | --- | --- | --- |
| `intent_class` (derived) | did not exist | **Engine-Owned** (derivation, carriage) | Declared-Only — no cognitive consumer; trigger activation remains unauthorised (R-D3-1) |
| `risk_score` (derived) | did not exist | **Engine-Owned** (derivation, carriage) | Declared-Only — no cognitive consumer; separate from governance-owned `risk_level` |
| `derived_context` (bundle/echo) | did not exist | **Engine-Owned** (orchestrator gate + carriage) | Materialisation carriage only (REALISED EXECUTION STATE) |
| `query → user_intent` ingress | Host-owned (unchanged) | Host-owned (**unchanged**) | Canonical task input; read-only to derivation (RG-2) |
| `risk_level` | Governance-owned ingress (unchanged) | Governance-owned (**unchanged**) | No overload (D-3 finding honoured) |
| `triggered_modes` | Engine-owned (behaviour engine) | Engine-owned (**unchanged**) | Always-empty under delegated context; triggers unactivated (R-D3-1/2) |
| dynamic_rules composition | Engine-owned (D-2) | Engine-owned (**unchanged**) | Derived values never consumed by composition |

Ownership statement: the derivation layer is entirely engine-side; the LLM is
not the authority for any derived value (R-D3-5); the host remains the
authority for ingress; no authority moved across the EBA-P boundary
(Host authority / Boundary translation / Engine capability all preserved).

Ratification (tech-lead acceptance, 2026-10-02): the §5 ownership reading is
ratified — `intent_class` and `risk_score` are authoritative engine-owned
derived surfaces; context echoing within REALISED EXECUTION STATE does not
constitute trigger activation or context consumption; `risk_score` and
`risk_level` remain separate ownership domains.