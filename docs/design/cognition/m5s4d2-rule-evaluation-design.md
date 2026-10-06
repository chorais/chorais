# M.5.4.D-2 — Rule Evaluation Design, Weight Composition Design, Ownership Update

| Field | Value |
| --- | --- |
| Authority | fig (figurativelycthulhu, tech lead) |
| Executor | Zed (GC) |
| Date | 2026-10-02 |
| Tranche | HITL-3 / Batch M — M.5.4.D-2 Dynamic Rules Ownership Resolution |
| Status | COMPLETE — ACCEPTED — CLOSED (tech-lead review ratified 2026-10-02) |
| Mode | Implementation and Infrastructure (no provider execution, no grammar changes, no tier work, no trigger activation) |

Authoritative inputs: M.5.4.C DP-C5-P1; G-1 ruling (Option A, Engine-Composed);
G-2 alignment (fail-closed semantics); D-2 directive (permitted scope, failure
posture, rollback gates RG-1…RG-7).

---

## 1. Rule Evaluation Design

### 1.1 Declared source (unchanged)

`dynamic_rules` remain declared in Chord `cognition.weights.dynamic_rules`
(parses through the existing `weightsField : WEIGHTS mapValue` production —
**no grammar change**, RG-5). The registry adapter continues to carry the
declared rules verbatim inside `PersonaModel.cognition["weights"]`
(`model.weights` remains the flat base-weight map). The adapter docstring
claim that dynamic_rules "remain cognition-carried [because] no engine surface
evaluates" is retired by this tranche and updated accordingly.

Verified declared corpus shape (16/16 in-scope personas):

```
dynamic_rules {
  <context_key> {          # user_intent | cluster_type | risk_level
    <match_value> {        # exact string branch key, e.g. strict / creative / high
      <weight_key>: <numeric-delta>   # positive or negative
    }
  }
}
```

- 12 personas declare executable branches over the three engine-known context keys.
- 4 adversarial personas (chaos_monkey, devils_advocate, red_team_operator,
  adversarial_critic) declare the three groups **empty** — no executable
  branches (used as RG-3 corpus evidence).

### 1.2 Evaluation point

`cognition/weights/engine.py` — `WeightCompositionEngine.compose_persona_weights`
extracts `model.cognition["weights"]["dynamic_rules"]` and evaluates them inside
the existing weight-composition pipeline, immediately after base-weight
composition and the existing deterministic context biases
(`intent_bias`/`cluster_bias`/`risk_bias`, whose behaviour is unchanged).
Evaluation lives in a new dedicated module `cognition/weights/dynamic_rules.py`
(pure functions; no I/O; no provider dependency — RG-6; no tier coupling — RG-7).

`compose_cluster_weights` is **unchanged**: cluster models are out of D-2 scope
(clusters/arbiter surfaces are deferred programme-wide). Cluster composition
never consumes dynamic_rules under this tranche.

### 1.3 Match semantics (fail-closed)

- Only engine-known context keys participate: `user_intent`, `cluster_type`,
  `risk_level` (exactly the D-2 directive's allowed deterministic inputs).
- Match = **exact string equality** between the context value and the declared
  branch key. No case folding, no substring/classification logic, no
  interpretation of any kind (G-2 fail-closed alignment; trigger-activation
  work remains D-3/P2 and is *not* authorised here).
- A declared context key outside the three known keys depends on information
  the engine does not possess → **the rule does not execute** (recorded).
- `cluster_type=None` (delegated path) or empty context value → the group
  cannot match → does not execute (recorded).
- At most one branch per context key can fire (branch keys are unique and the
  context carries a single value per key).

### 1.4 Application semantics

- Deltas apply **additively** to the composed effective weights:
  `effective[key] = effective.get(key, 0.0) + delta`.
- A rule referencing a weight key absent from `weights.base` **creates** the
  effective key at its delta value — dynamic rules conditionally extend the
  weight space; skipping non-base keys would re-introduce projection-style
  loss of declared cognition.
- No clamping, no rounding, no normalisation beyond what composition already
  performs — the engine applies exactly the declared arithmetic and nothing
  else. (Observation recorded for future validation: negative deltas can
  produce negative effective weights; `apply_effective_weights_to_results`
  consumes the mean, so sign flips are arithmetically possible when rules
  fire. Not exercised by any accepted corpus path; recorded, not "fixed".)

### 1.5 Canonical evaluation order (determinism, RG-1)

1. Context keys in the fixed engine order `user_intent → cluster_type →
   risk_level` (mirrors the pre-existing bias-ordering contract in
   `_compose_weights`), then unknown declared keys in sorted order (skip
   records only).
2. Within a fired branch, weight modifications are recorded and accumulated in
   sorted `weight_key` order.
3. Accumulation into the modification map happens in the fixed branch order
   above, so float summation order is input-order-independent.
4. Application to the composed map happens in sorted key order.
5. Declaration order inside `cognition.weights.dynamic_rules` therefore has
   **no** influence on results or traces (dict-insertion-order independence is
   unit-tested).

### 1.6 Failure posture (fail-closed, per directive)

| Condition | Behaviour |
| --- | --- |
| `dynamic_rules` present but not a mapping | Nothing executes; skip recorded (`dynamic-rules-not-mapping`). |
| Declared context key not engine-known | Group does not execute; skip recorded (`context-key-not-engine-known`). |
| Known key but context value absent/empty/None | Group does not execute; skip recorded (`context-value-absent`). |
| Context value present, no declared branch matches | Group does not execute; skip recorded (`no-matching-branch`). |
| Matched branch not a mapping | Branch does not execute; skip recorded (`malformed-rule-branch`). |
| Weight delta non-numeric (incl. `bool`) | That rule unit does not execute; skip recorded (`non-numeric-delta`); sibling valid units in the same branch still execute — per-unit strict validation, no best-effort interpretation. |
| Unexpected exception during application | The pre-rule composed weights are **preserved** (rules apply into a copy; the copy is discarded on failure); skip recorded (`rule-application-error`). |

Rule evaluation never raises into composition: base-weight composition
failure semantics (existing `WeightCompositionError` on invalid base weights)
are unchanged and still fail loudly.

### 1.7 Explainability (RG-4)

`evaluate_dynamic_rules(rules, context)` returns a JSON-able trace:

```json
{
  "declared": true,
  "executed": [
    {
      "context_key": "risk_level",
      "match_value": "high",
      "context_value": "high",
      "modifications": { "consistency_checking": 0.3 }
    }
  ],
  "skipped": [
    { "context_key": "personality", "reason": "context-key-not-engine-known" }
  ]
}
```

- `executed` identifies **which rule executed** (context key + branch),
  **which context value matched**, and **what weight modification occurred**
  (exact declared deltas, sorted keys).
- `skipped` records every non-execution with a machine-readable reason —
  declared-but-inert cognition is visible to forensics rather than silently
  dropped (directly answers the M.5.4.C "declared ≠ realised" finding for this
  surface).

---

## 2. Weight Composition Design

Composition order (one deterministic pass):

1. **Base weights** — `model.weights` (adapter-derived flat base map),
   float-coerced, sorted-key ordered (unchanged).
2. **Context biases** — existing `intent_bias`/`cluster_bias`/`risk_bias`
   adjustments (unchanged; RG-3 anchor for no-rule personas).
3. **Declared dynamic rules** — evaluated per §1; applied into a copy of the
   composed map (preservation semantics per §1.6).

Engine API:

- `compose_persona_weights(model, context)` — unchanged signature and return
  type; now rule-aware. Every existing caller (orchestrator prompt path, CLI,
  persona viewer, debug tools, persona scoring) transparently receives
  rule-aware effective weights.
- `compose_persona_weights_with_trace(model, context)` — **new**; returns
  `(effective_weights, dynamic_rule_trace)` from a single evaluation. The
  orchestrator prompt path uses this so the materialiser can surface the
  realised rule state without re-evaluating.

### 2.1 Materialisation of the realised rule state

- The orchestrator (`prepare_persona_prompt` — the single production prompt
  path shared by delegated execution and Mode B) passes the trace to
  `PersonaPromptBuilder.build(..., dynamic_rule_trace=...)` **only when at
  least one rule executed** (`trace["executed"]` non-empty).
- The builder (new optional kwarg, default `None` — every other call site is
  untouched) adds the top-level `dynamic_rule_trace` prompt key when provided.
- `render_text_prompt` includes `dynamic_rule_trace` in the
  REALISED EXECUTION STATE section when present (presence-based, consistent
  with the established realised-state surfaces).

**Gating consequence (RG-3 maximally honoured):** prompts change **only** for
personas whose rules actually fire under the runtime context. Personas without
declared rules, with empty rule groups, or whose declared branches do not
match the context remain **byte-identical** to the accepted D-1 baseline.

### 2.2 Corpus-context reality (recorded finding, not a defect)

Under the delegated execution context translation
(`_delegation_execution_context`): `user_intent` = the verbatim query text,
`risk_level` = governance-supplied or default `"low"`, `cluster_type` = `None`.
Declared branches are categorical (`strict`/`creative`/`exploratory`/
`strategic`/`high`/cluster names) — **no declared rule can fire under the
delegated corpus context**. Therefore the regenerated D-2 corpus is expected
to be byte-identical to D-1 (160/160), and rule execution is demonstrated by a
deterministic engine-level firing matrix over synthetic categorical contexts
(no provider, in-process). Whether the delegated context *should* carry
categorical intent/risk derivations is a trigger-activation (D-3/P2)
question — explicitly out of D-2 scope; recorded for the tech lead.

---

## 3. Updated Ownership Report (surface: `weights.dynamic_rules`)

| Aspect | Before D-2 (M.5.4.C baseline) | After D-2 |
| --- | --- | --- |
| Declared | Yes (16/16 in-scope personas) | Unchanged |
| Materialised / projected | Yes (≈3.3% prompt cost) | Unchanged (declaration remains in PERSONA SPECIFICATION) |
| Evaluated by engine | **No — zero consumers** | **Yes — engine-composed into effective weights (G-1 Option A)** |
| Ownership class | Projected / unowned | **Engine-Owned** (LLM consumes the realised echo; never the authority) |
| Consuming pipeline | None | `WeightCompositionEngine` composition; trace into REALISED EXECUTION STATE when rules fire |
| Validation status | n/a | Implementation + determinism/isolation evidence complete; **behavioural validation corpus remains D-5-gated (not authorised)** |

Per R-C6 sequencing this completes **P1** (DP-C5-P1) after D-1's P3. P2
(trigger evaluation activation) and P4 (tier-based projection) remain
unstarted and unauthorised. P5 remains deferred.

Cluster `dynamic_rules` declarations (5 cluster files) remain unowned by the
engine — clusters are out of scope; recorded so the ownership matrix stays
honest.

---

## 4. Tech-Lead Acceptance (2026-10-02)

M.5.4.D-2 is **ACCEPTED — COMPLETE — CLOSED**. The review note is recorded
verbatim:

> D-2 proves rule execution.
> D-2 does not prove operational behavioural impact.
> Operational impact remains blocked behind context derivation and
> future validation corpus work.

This note is consistent with the validation-status boundary recorded in §3:
rule execution is proven engine-side (firing matrix, determinism,
fail-closed evidence), but the delegated corpus context derives no
categorical intent/risk values, so no rule fires on the operational path.
Context derivation is the P2 trigger-activation review (D-3); the
behavioural proof phase is gated behind the future D-5 validation corpus.
Both remain unauthorised. This acceptance authorises no further work.

---

**Prepared By:** Zed (GC)
**For:** fig (figurativelycthulhu, tech lead)
**Scope:** HITL-3 Batch M — Grammar Unification & Cognition Engine Integration