# ADR-0096: Deterministic Selection & Identity Freeze

**Status:** Ratified — AD-ECOS-C-R2, 2026-10-21
**Date:** 2026-10-20
**Anchor:** DECOR-ECOS.3 (ECOS-C Tranche Activation)
**Tranche:** ECOS-C — Registry Unification & Semantic Resolution (ECOS-ecosystem-expansion)
**Directive candidate:** ADR-ECOS-C-02 (ECOS-C:6 — Semantic Resolution Foundation Architecture & ADR Formation)
**Consumes:** ECOS-C:2–ECOS-C:5 work-unit records · AD-ECOS-C-5 (primary evidence: ECOS-C:3 TR-5 freeze chain; ECOS-C:4 RH-6 ownership map)
**Related:** [ADR-0095 Semantic Resolution Domains](./ADR-0095-semantic-resolution-domains.md) · [ADR-0098 Semantic Resolution Participation Model](./ADR-0098-semantic-resolution-participation-model.md) · [ADR-0099 Common Resolution Vocabulary](./ADR-0099-common-resolution-vocabulary.md) · [Identity Freeze Lifecycle](../design/resolution/identity-freeze-lifecycle.md)

---

## Context

ECOS-C:3 evidenced an end-to-end deterministic chain — **Selection → Freeze → Audit → Replay → Recovery** — by which semantic (capability/trait-based) selection is converted into canonical identity and replayable execution. ECOS-C:4 located the chain's ownership entirely outside the RegistryHub. AD-ECOS-C-5 ratified the O3-R2 posture as Satisfied (evidence-bounded), citing deterministic selection, deterministic replay equivalence, deterministic identity assignment, deterministic precedence resolution, and deterministic chord load behaviour. The ECOS-C:6 directive requires this evidenced pattern to be formalised as an architectural baseline so future tranches consume it directly.

## Evidence basis (VT-6)

- **Freeze chain end-to-end** (ECOS-C:3 §4.5 TR-5): a twelve-field frozen bundle including `tie_break: "lexicographic"` (`runtime/orchestration_surface.py` L8967–8982) inside an outer deterministic envelope `{deterministic: True, canonical_hash, trace_hash, replay_hash}` (L8984–8999); `ChorusProviderInvocationCanonical` (L2546–2588); a frozen `RuntimeAuditRecord` with `execution_id = uuid5(scena_id|effective_ir_hash)` (`runtime/admissibility.py` L224–234, L2304–2308); replay re-derivation with all `selected_*` fields UNSET and a `ReplayEquivalenceReport` threshold of 0.85 (`runtime/replay_harness.py` L518–562); persona `lineage_digest` (sha256) (`persona/capability_resolution.py` L15–16, L80–94).
- **Selection policies** (ECOS-C:2 §4.3, §4.4; ECOS-C:3 TR-4): persona `selection_profile: "deterministic.lexical"` with lexical tie-breaking (`persona/capability_resolution.py` L450–453, L157–266, L393–410); provider named-phase chain registry > annotation > scena > lexicographic (`runtime/orchestration_surface.py` L8817–8830); admissibility first-allowed fallback plus nine checks (`runtime/admissibility.py` L395–480, L224–234).
- **Ownership outside the hub** (ECOS-C:4 §4.6 RH-6): selection owned by domain engines; freeze owned by orchestration, persona, and admissibility surfaces; audit by the frozen `RuntimeAuditRecord`; replay by the replay harness; the hub's only participation is in-memory provenance/snapshot hosting within persistence (H8/H9); durable persistence is registry-level at a single site (`scena/registry.py` L376–380 — ECOS-E/P-6 boundary, U-C4-1).
- **Coexistence mechanism** (ECOS-C:3 §TR-10): the freeze chain is the existing mechanism by which trait-based semantic selection coexists with identity-keyed deterministic execution — multiple selection paths resolving into one deterministic, auditable outcome.
- **Authority posture** (AD-ECOS-C-5 row 1): O3-R2 Satisfied (evidence-bounded), with the executor's bounded caveats (U-C2-2 activation/eviction, U-C1B-1 recovery depth, U-C1-1 usage share) adopted without modification and explicitly not interpreted as a tranche-level completion claim.

## Interpretation (VT-6)

The estate already implements the five-stage pattern as one coherent mechanism; this ADR formalises observed behaviour as architecture rather than inventing new machinery. Read through the Single Resolution lens (C-R3, interpretive only), the pattern is precisely the property that makes multiple semantic selection paths compatible with one authoritative resolution model: many ways to select, one way to freeze, one auditable deterministic outcome.

## Decision (VT-6)

1. **The five-stage pattern — Selection → Freeze → Audit → Replay → Recovery — is adopted as the programme's deterministic-selection architecture baseline.** The baseline formalises evidenced behaviour; it creates no new mechanism and modifies no runtime path.
2. **Stage ownership is recorded as evidenced** (ECOS-C:4 RH-6), with owner/host/consumer held separately per C-R6:

   | Stage | Evidenced owner | Principal artefacts | Evidence |
   |---|---|---|---|
   | Selection | Domain selection engines — persona capability resolution, provider named-phase chain, admissibility engine | selection profiles, `ProviderSelectionRecord` | ECOS-C:2 §4.3–4.4; ECOS-C:3 TR-4 |
   | Freeze | Orchestration (`_freeze_mapping`), persona (`CapabilityLineage`), admissibility (frozen audit record) | twelve-field frozen bundle; lineage digest | ECOS-C:3 TR-5 |
   | Audit | Admissibility engine (frozen `RuntimeAuditRecord`; uuid5 `execution_id`) | audit records, execution identity | `runtime/admissibility.py` L224–234 |
   | Replay | Replay harness (re-derivation, equivalence evaluation) | `ReplayEquivalenceReport` | `runtime/replay_harness.py` L518–562 |
   | Recovery | Consumption of persisted frozen artefacts | restart-audit surfaces | ECOS-C:4 RH-6; depth bounded U-C1B-1 |

3. **Freeze requirements (binding as baseline):** a deterministic winner with a recorded tie-break; a canonical identity; re-derivable selection (replay re-derives with all `selected_*` fields UNSET); an auditable frozen record; a deterministic envelope `{deterministic: True, canonical_hash, trace_hash, replay_hash}`.
4. **RegistryHub owns no stage of the chain.** Its evidenced participation is carriage, enforcement hosting, and in-memory provenance/snapshot hosting within the persistence stage (ECOS-C:4 H8/H9, RH-6).
5. **Durable persistence remains at its single evidenced site** (`scena/registry.py` L376–380). Persistence extension belongs to ECOS-E (P-6 versioning stubs; provider expansion: cognition & memory) and is not authorised here (U-C4-1).
6. **Coexistence statement:** semantic selection followed by identity freeze is the evidenced mechanism reconciling trait-based resolution with identity-keyed execution (TR-10). This ADR records that mechanism as architecture; it changes nothing about how selection or freeze is performed today.

## Boundaries and non-goals

- No implementation work, runtime modification, refactoring, or behavioural change is authorised or proposed.
- No new freeze format, audit schema, or persistence mechanism is designed.
- The HITL3-M cognition estate is consumed as a Reference Implementation of this pattern (deterministic identity freeze, replay equivalence are its permitted evidence roles); no cognition redesign, relocation, or re-platforming is proposed (directive Cognition Protection Rule, VT-5).
- No RegistryHub change is proposed; its role baseline is [ADR-0097](./ADR-0097-registryhub-architectural-role.md).

## Consequences

- **Positive:** ECOS-E (persistence, recovery, version selection, long-lived identity) and ECOS-D (dependency semantics consuming identity forms) can align against a stable, owner-explicit baseline; the replay-equivalence threshold and frozen-envelope fields are documented as the regression bar for any future change to the chain.
- **Costs/risks:** none at runtime — documentation only. The baseline is descriptive of current behaviour; any future alteration of the chain is an authority act with its own ADR.
- **Open bounds carried, unchanged:** activation/eviction lifecycle depth (U-C2-2); recovery-lifecycle depth (U-C1B-1); durable audit/provenance persistence beyond the single site (U-C4-1); production usage share (U-C1-1).

## Alternatives considered

- **Hub-owned selection freeze:** rejected by evidence — the ECOS-C:4 ownership census located every stage outside the hub, and the hub's own contract holds no selection verb (F1–F9 non-responsibilities).
- **A newly designed canonical freeze format:** rejected — no design is commissioned by ECOS-C:6, and the evidenced bundle already satisfies the recorded freeze requirements; a redesign would be change, not formalisation.
- **Leaving the pattern undocumented:** rejected — it is the estate's central determinism mechanism and the ECOS-C:6 success condition requires it as a consumable baseline.

## Conformance

1. Every architectural claim traces to ECOS-C:1–5 evidence or AD-ECOS-C-5 (VT-1).
2. Replay equivalence (threshold 0.85, re-derivation with `selected_*` UNSET) remains the evidenced regression bar for the chain.
3. Owner/host/consumer classifications follow C-R6 separation; the four semantic domains follow ADR-0095 (VT-4).

---

**Filed:** ECOS-C:6 (ECOS-C — Registry Unification & Semantic Resolution), 2026-10-20; entered as Proposed. Status Ratified — AD-ECOS-C-R2, 2026-10-21. Ratified without amendments; added to the ECOS-C architectural baseline; ADR-0095–0100 now fully ratified.