# M.5.4.A-2 Runtime Metadata Classification

| Field | Value |
| --- | --- |
| Authority | fig (figurativelycthulhu, tech lead) |
| Executor | Zed (GC) |
| Date | 2026-10-02 |
| Tranche | HITL-3 / Batch M — M.5, stage M.5.4.A-2 (AC-A2-6 deliverable) |
| Status | COMPLETE — RECORD-ONLY CLASSIFICATION |
| Mode | Corpus-evidenced classification; no provider execution, no grammar changes |

> **Directive basis.** Area C: review all materialised prompt content; classify
> cognition-relevant vs infrastructure-relevant information; amend prompt construction
> accordingly, with evidence. Full evidence:
> `tests/results/HITL-3/Batch-M/runtime-metadata-classification-a2.md` and
> `determinism-evidence-a2.json`.

---

## 1. Classification Rules Applied

1. **Cognition-relevant** — state a reasoning engine needs to shape its response for THIS
   execution (task payload, risk posture, cluster context, canonical query). Projected
   into the prompt body.
2. **Infrastructure** — execution bookkeeping (ids, routing, timestamps). Excluded from
   runtime projection; carried in request artefact metadata / delegation carriage where
   the boundary requires it.
3. **Boundary carriage** — identity, governance, and lineage metadata that MUST cross the
   EBA-P boundary but never belong in model-facing prose (D-7 / D-8, CR-08).

---

## 2. Surface Classification (corpus evidence, 160 pairs)

| Surface | Classification | A-2 disposition | Evidence |
|---|---|---|---|
| `execution_id` | infrastructure | excluded from runtime projection | baseline context: 160/160; A-2 runtime sections: 0/160 |
| `request_id` | infrastructure | excluded from runtime projection | baseline context: 160/160; A-2: 0/160 |
| `trace_id` | infrastructure | never projected | ExecutionContext only |
| `routing_metadata` (provider/model) | infrastructure (host routing, DP-7) | excluded from runtime projection | baseline context: 160/160; carried as request `provider_name`/`model_name` |
| `user_intent` | infrastructure (lineage hop, DP-4) | excluded from runtime projection | baseline context: 160/160; remains a builder-stage lineage surface; query carries the content. NOTE: declared personas reference `user_intent` as a weighting-rule trigger inside PERSONA SPECIFICATION — grammar declaration, not runtime projection |
| `query` (canonical) | cognition-relevant | USER section, verbatim, nothing else | user_section == question, 160/160 |
| `input_payload` | cognition-relevant | TASK CONTEXT | present 160/160 captures |
| `risk_level` | cognition-relevant | TASK CONTEXT | present 160/160 captures |
| `cluster_type` | cognition-relevant | TASK CONTEXT (null for non-cluster runs) | present 160/160 captures |
| `timestamp` | infrastructure | never projected | ExecutionContext only |
| governance contract | boundary carriage (CR-08) | delegation metadata only | `governance_schema_version: chorais-governance:1.0.0` on 160/160 captures |
| delegation carriage (`actor_reference`, `actor_type`, `delegation_counter`, `delegation_identity`, `delegation_execution_id`, `delegation_stage_id`) | boundary carriage (D-8) | request metadata only | carriage metadata keys observed on every capture: `actor_reference, actor_type, delegation_counter, delegation_identity, delegation_execution_id, delegation_stage_id, governance_contract, query` |

---

## 3. Cross-Context Determinism Consequence

Because infrastructure surfaces no longer enter the prompt body, prompt generation is
**byte-identical across materially different execution contexts** (alternate
execution/request/trace ids): 160/160 (`determinism-evidence-a2.json`
`cross_context_pairs`). The accepted M.5.4.A baseline could only guarantee determinism
under a fixed canonical context because `execution_id` / `request_id` were projected into
the prompt body.

Delegation identity (D-8) remains context-derived: identity values differ from canonical
in 160/160 cross-context captures while prompts remain identical — the intended separation
between deterministic infrastructure (identity, carriage) and the projected cognition
surface (prompt body), consistent with the R-2 determinism reaffirmation.

---

## 4. Ownership Confirmation

- Host retains all infrastructure authority: ids, routing, timestamps, governance,
  registry, replay. None were moved, duplicated, or projected into the engine-facing
  prompt (AC-A2-4; EBA-P: Host owns authority).
- The boundary continues to own translation: carriage and governance metadata cross via
  the delegation envelope, never via model-facing prose.
- The engine receives exactly the cognition-relevant execution state it needs — nothing
  more (no infrastructure) and nothing less (realised state + io contract + task context).

---

**Prepared By:** Zed (GC)
**For:** fig (figurativelycthulhu, tech lead)
**Scope:** HITL-3 Batch M — Grammar Unification & Cognition Engine Integration