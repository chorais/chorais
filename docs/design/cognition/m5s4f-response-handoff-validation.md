# M.5.4.F Response Handoff Validation (F-3)

| Field | Value |
| --- | --- |
| Authority | fig (figurativelycthulhu, tech lead) |
| Executor | Zed (GC) |
| Date | 2026-10-06 |
| Tranche | HITL-3 / Batch M — M.5.4.F (close-out), workstream F-3 |
| Status | COMPLETE — ACCEPTED — CLOSED (tech-lead close-out review 2026-10-06; Batch M closed; Single-Persona Cognition Runtime CERTIFIED — WITH DEFERRED ITEMS) |
| Scope | Validate the proposed response handoff contract (M.5.4.E): implementability, field sufficiency, additional-field requirements |
| Evidence | `handoff-contract-validation-m54f.json` / `.md` (672 rows); `m5s4f-natural-completion.py` (`analyse` PASS) |
| Contract document | `m5s4e-response-handoff-contract.md` — status updated PROPOSED → **VALIDATED** |

---

## 1. Objective (from the F directive)

M.5.4.E proposed the response handoff contract. F-3 validates:

- whether the proposed contract is implementable;
- whether the fields are sufficient;
- whether additional fields are required.

Constraint honoured: this work validated and refined the contract; no
unrelated runtime surfaces were redesigned and **no handoff implementation
was performed** (implementation remains explicitly unauthorised — session
log §37).

## 2. Validation method

For **every corpus row** (336 × 2 models = 672), each proposed field was
populated **purely from metadata the delegated crossing already returns** —
provider `raw_summary` (bridge-recorded), request execution parameters, and
observational container classification. No provider change, no bridge
change, no new execution was required.

## 3. Proposed fields — sources and coverage

| Field | Source (already returned today) | Coverage |
| --- | --- | --- |
| `completion_status` | derived: `'truncated'` iff `done_reason == 'length'` else `'complete'` | 672/672 |
| `done_reason` | provider `raw_summary.done_reason` (bridge metadata, recorded per row) | 672/672 |
| `truncated` | derived: `done_reason == 'length'` | 672/672 |
| `completion_tokens` | provider `raw_summary.eval_count` (recorded per row) | 672/672 |
| `completion_budget` | request execution parameters `max_tokens` (resolved budget) | 672/672 (== 1024 all rows) |
| `container_type` | observational classification of the output text | 672/672 |

**Coverage: 1.0 on both models (336/336 each).** The proposed contract is
**implementable as defined** — every field is obtainable from existing
delegated evidence with no provider or bridge modification.

## 4. Sufficiency assessment

The six proposed fields answer the contract's motivating question — *Chorais
must know when provider output is incomplete* — deterministically:
`truncated` / `completion_status` classify, `done_reason` explains,
`completion_tokens` + `completion_budget` quantify against the configured
budget, `container_type` informs downstream parsing posture.

Two observations from the F evidence:

1. **Completion budget must be understood as configuration.** With F-1, the
   budget is resolved (`provider_context_config` in the corpus; census
   proves the full ladder). `completion_budget` therefore carries the
   *resolved* value — which the corpus confirms was 1024 for all 672 rows.
2. **The residual absence class is not truncation-driven.** F-2 shows absent
   declared fields now sit almost entirely in complete outputs
   (container/format-driven). The contract's truncation fields are
   sufficient for their purpose; they cannot and should not carry
   format-quality semantics — that belongs to a future structured-consumption
   layer (F-2 verdict).

**Sufficient for the stated purpose. No additional truncation-class fields
required.**

## 5. Candidate additional fields

| Candidate | Source | Recommendation |
| --- | --- | --- |
| `prompt_eval_count` | provider `raw_summary.prompt_eval_count` — already recorded per row (672/672 obtainable) | **Adopt** — zero-cost, materially improves replay/audit differentiation of prompt vs completion accounting |
| `budget_source` | NOT carried per-row across the delegated boundary today; `max_tokens_source` lives in the executor-internal request payload only | **Defer** — the source is deterministically derivable from configuration (census: `budget-resolution-matrix-m54f.json`); per-row carriage would expand the delegated contract for explainability already available by construction |

## 6. Verdict (F-3)

**VALIDATED.** The proposed six-field handoff contract is implementable from
existing delegated metadata (coverage 1.0, no provider/bridge change), is
sufficient for its stated purpose, and is amended by one zero-cost addition
(`prompt_eval_count`) with one deferral (`budget_source`). The contract
document (`m5s4e-response-handoff-contract.md`) has been updated to
VALIDATED status with this amendment noted.

**Boundary reminder:** validation is not adoption. Assembling this contract
as a first-class Chorais-visible response surface remains unauthorised
future work (session log §37 standing pause), now with a validated design to
implement against.

---

**Prepared By:** Zed (GC)
**For:** fig (figurativelycthulhu, tech lead)
**Scope:** HITL-3 Batch M — Grammar Unification & Cognition Engine Integration