# M.5.4.A-2 — Runtime Metadata Classification (AC-A2-6)

Generated: 2026-10-02T11:17:18+00:00

Classification of every runtime metadata surface observed in the
delegated path, with corpus evidence. Context-section counts cover
all 160 pairs — baseline counts read the projected
context section of the accepted M.5.4.A prompts; A-2 counts read the
restricted TASK CONTEXT / realised / io runtime sections. Carriage
evidence is captured at the provider-request boundary (capture
backend).

| Surface | Classification | A-2 disposition | Evidence |
|---|---|---|---|
| execution_id | infrastructure | excluded from runtime projection | baseline context: 160/160; A-2 runtime sections: 0/160 |
| request_id | infrastructure | excluded from runtime projection | baseline context: 160/160; A-2 runtime sections: 0/160 |
| trace_id | infrastructure | never projected | ExecutionContext only |
| routing_metadata (provider/model) | infrastructure (host routing, DP-7) | excluded from runtime projection | baseline context: 160/160; carried as request provider_name/model_name |
| user_intent | infrastructure (lineage hop, DP-4) | excluded from runtime projection | baseline context: 160/160; remains a builder-stage lineage surface, query carries the content. NOTE: declared persona specifications legitimately reference ``user_intent`` as a weighting-rule trigger — that is grammar declaration inside PERSONA SPECIFICATION, not runtime metadata projection. |
| query (canonical) | cognition-relevant | USER section, verbatim, nothing else | user_section == question for 160/160 pairs |
| input_payload | cognition-relevant | TASK CONTEXT | present in 160/160 captures |
| risk_level | cognition-relevant | TASK CONTEXT | present in 160/160 captures |
| cluster_type | cognition-relevant | TASK CONTEXT (null for non-cluster runs) | present in 0/160 captures |
| timestamp | infrastructure | never projected | ExecutionContext only |
| governance contract | boundary carriage | delegation metadata only (CR-08) | governance_schema_version chorais-governance:1.0.0 on 160/160 captures |
| delegation carriage (actor_reference, actor_type, delegation_counter, delegation_identity, delegation_execution_id, delegation_stage_id) | boundary carriage (D-8) | request metadata only | carriage metadata keys observed: actor_reference, actor_type, delegation_counter, delegation_execution_id, delegation_identity, delegation_stage_id, governance_contract, provider, query, stream |

## Classification rules applied

1. **Cognition-relevant** — state a reasoning engine needs to shape
   its response for THIS execution (task payload, risk posture,
   cluster context, canonical query). Projected into the prompt body.
2. **Infrastructure** — execution bookkeeping (ids, routing,
   timestamps). Excluded from the prompt body; carried in request
   artefact metadata / delegation carriage where the boundary
   requires it.
3. **Boundary carriage** — identity, governance, and lineage
   metadata that MUST cross the EBA-P boundary but never belong in
   model-facing prose (D-7/D-8, CR-08).

## Cross-context determinism consequence

Because infrastructure surfaces no longer enter the prompt body,
prompt generation is byte-identical across materially different
execution contexts (alternate execution/request/trace ids) — see
determinism-evidence-a2.json. The accepted M.5.4.A baseline could
only guarantee determinism under a fixed canonical context because
execution_id/request_id were projected.

**Prepared By:** Zed (GC)
