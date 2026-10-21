# Registry Design Note: Identity Freeze Lifecycle

Status: Mutable design baseline (ECOS-C:6 DESIGN-03) — evidence-derived; awaiting authority acceptance
Directive: ECOS-C:6 — Semantic Resolution Foundation Architecture & ADR Formation
Evidence base: ECOS-C:1–ECOS-C:5 records + AD-ECOS-C-5 (primary: ECOS-C:3 TR-5; ECOS-C:4 RH-6)
Vocabulary: ADR-0096 (proposed — pattern ratification) · ADR-0099 (proposed — freeze/replay terms)
Scope: Selection → Freeze → Persistence → Audit → Replay → Recovery — owners, artefacts, determinism requirements.

---

## 1) Purpose and mutability

This document is the mutable architectural baseline for the identity-freeze lifecycle formalised by ADR-0096 (proposed). It records evidenced owners and artefacts stage by stage. It creates no mechanism; future changes to the chain are authority acts with their own ADRs.

## 2) Lifecycle stages

```
Selection → Freeze → Persistence → Audit → Replay → Recovery
```

| Stage | Owner (evidenced) | Artefacts | Consumers | Key evidence |
|---|---|---|---|---|
| **Selection** | Domain selection engines — persona capability resolution; provider named-phase chain; admissibility engine | selection profiles; `ProviderSelectionRecord` | freeze domains | `persona/capability_resolution.py` L450–453, L157–266, L393–410; `orchestration_surface.py` L8817–8830; `admissibility.py` L395–480 |
| **Freeze** | Orchestration (`_freeze_mapping`); persona (`CapabilityLineage`); admissibility (frozen audit record) | twelve-field frozen bundle incl. `tie_break: "lexicographic"` (L8967–8982) inside `{deterministic: True, canonical_hash, trace_hash, replay_hash}` (L8984–8999); `ChorusProviderInvocationCanonical` (L2546–2588); lineage digest (sha256) | audit, persistence, replay | `orchestration_surface.py` L8967–8999; `persona/capability_resolution.py` L15–16, L80–94 |
| **Persistence** | Registry-level single durable site | persisted frozen artefacts | recovery, restart | `scena/registry.py` L376–380 (sole `persist_to_store` site); U-C4-1 |
| **Audit** | Admissibility engine (frozen `RuntimeAuditRecord`; uuid5 `execution_id`) | audit records; execution identity | governance, replay, recovery | `admissibility.py` L224–234, L2304–2308 |
| **Replay** | Replay harness | `ReplayEquivalenceReport` (threshold 0.85) | CI/validation, governance | `runtime/replay_harness.py` L518–562 |
| **Recovery** | Consumption of persisted frozen artefacts | restart-audit surfaces | operators, runtime | ECOS-C:4 RH-6; depth bounded U-C1B-1 |

## 3) Determinism requirements (binding as baseline, per ADR-0096 §Decision 3)

1. Deterministic winner with a recorded tie-break (`tie_break: "lexicographic"`).
2. Canonical identity (frozen selection fields; uuid5 `execution_id = uuid5(scena_id|effective_ir_hash)`).
3. Re-derivable selection: replay re-derives with all `selected_*` fields UNSET and evaluates equivalence against the frozen record.
4. Auditable frozen record (`RuntimeAuditRecord`).
5. Deterministic envelope: `{deterministic: True, canonical_hash, trace_hash, replay_hash}`.

## 4) Ownership boundaries

- **The RegistryHub owns no stage.** Its participation is carriage, enforcement hosting, and in-memory provenance/snapshot hosting within the persistence stage (ECOS-C:4 H8/H9, RH-6). Hub stores are in-memory only (U-C4-1).
- **Durable persistence is registry-level** at the single evidenced site; extension belongs to ECOS-E (P-6 versioning stubs; provider expansion: cognition & memory) — recorded boundary, not authorised work.
- **Cognition estate:** the HITL3-M mechanisms (capability inference, lineage, deterministic identity freeze, replay equivalence) are consumed as evidence and reference pattern for this lifecycle; they are preserved, not re-platformed (Cognition Protection Rule, VT-5).

## 5) Coexistence property

The freeze chain is the estate's existing mechanism by which semantic (trait/capability) selection coexists with identity-keyed deterministic execution (ECOS-C:3 TR-10): multiple deterministic selection policies resolve into one authoritative freeze → audit → replay → recovery model. This is the Single Resolution-compatible shape of the estate (C-R3 lens, interpretive only).

## 6) Open bounds (carried, unchanged)

- U-C2-2 activation/eviction lifecycle depth
- U-C1B-1 recovery-lifecycle depth beyond restart-audit surfaces
- U-C4-1 durable audit/provenance persistence beyond the single site (ECOS-E/P-6)
- U-C1-1 production usage share

---

*Mutable baseline — ECOS-C:6 DESIGN-03. Amendments via governance; decision record lives in ADR-0096 (proposed, awaiting ratification). Evidence locators inherited from the ECOS-C records.*