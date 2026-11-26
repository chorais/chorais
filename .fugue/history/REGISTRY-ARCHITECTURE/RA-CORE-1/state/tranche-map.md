# REGISTRY-ARCHITECTURE — Tranche Map

> Working State (Governance Core §8). Operational artefact created by
> `programme-open` Phase 9 on 2026-11-25. Derived from
> `.fugue/history/REGISTRY-ARCHITECTURE/programme-map.md`. May evolve during
> programme execution; not a completion artefact.

---

## Topology

Designators per AD-REGISTRY-ARCHITECTURE-A1 (TRANCHE DESIGNATORS):
architecture-centric identifiers, sequentially compatible. They supersede
the determination's generic `RA:1..RA:5` labels; scope and sequence
unchanged.

| Tranche | Name | Outputs | Acceptance focus | Status | Opening act |
|---|---|---|---|---|---|
| RA-CORE:1 | Registry Core | `registry-core-v1.md` · `registry-object-v1.md` · `registry-identity-v1.md` · `registry-architecture-corpus-review-v1.md` | Registry exists independent of any implementation | [>] ACTIVE | OPENED 2026-11-25 (DECOR anchor `DECOR-REGISTRY-ARCHITECTURE.RA-CORE-1`); opening act RA-1-COMMISSION-01; records: `.fugue/history/REGISTRY-ARCHITECTURE/RA-CORE-1/` |
| RA-TAX:2 | Registry Taxonomy | `registry-taxonomy-v1.md` · `registry-family-v1.md` · `registry-type-v1.md` | Registry families, types and allocation rules fully defined | NOT OPENED | — |
| RA-REL:3 | Registry Relationships | `registry-relationships-v1.md` | Relationship model stable and internally coherent | NOT OPENED | — |
| RA-API:4 | Registry APIs | `registry-api-v1.md` | Implementation-neutral contract established | NOT OPENED | — |
| RA-FED:5 | Registry Federation | `registry-federation-v1.md` · `registry-convergence-v1.md` · `registry-compliance-v1.md` | One Logical Registry Surface · Across Many Nodes · Across Many Implementations | NOT OPENED | — |

## Sequencing Notes

- Tranches proceed sequentially (RA-CORE:1 → RA-FED:5). RA-CORE:1's corpus
  review (`registry-architecture-corpus-review-v1.md`) is the single
  authoritative input set for the remainder of the programme
  (AD-REGISTRY-ARCHITECTURE-OPEN-01 §9A; CC-1).
- No tranche opening is authorised by programme-open. Each tranche requires
  its own authority commission. The **RA-1 COMMISSION** event occurred
  2026-11-25 (RA-1-COMMISSION-01, APPROVED TO OPEN) and RA-CORE:1 was
  opened the same day by `fugue-tranche-open` under RA-1-COMMISSION-01 as
  confirmed by the Phase 3A response. The next authority event is the
  **RA-CORE:1 Review Determination**; RA-TAX:2 requires its own
  commission.
- A2's cross-family relationship rules (subsumed by revised CC-6 "Related")
  should be carried in the RA-TAX:2 and RA-REL:3 tranche charters
  (`programme-completion-model.md` CC-6 note).

## Prior Tranche

None — the programme opened 2026-11-25 and no tranche has opened or closed.

*End of tranche map.*
