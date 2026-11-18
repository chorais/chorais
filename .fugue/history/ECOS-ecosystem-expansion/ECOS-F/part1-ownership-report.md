# ECOS-F Part 1 Consistency Review

## Deliverable 2 — Ownership Report

Status: Authority-Directed Review Output (Identify Only)

This report lists Confirmed Ownership, Conflicting Ownership and Missing
Ownership across the ECOS-F Part 1 Knowledge Substrate corpus. It assigns
nothing and changes nothing.

---

# Part A — Confirmed Ownership

Ownership confirmed by ratified ADRs or consistent multi-document evidence.

## OC-01 — Lattice

```text
Owns:        Knowledge substrate, assertion persistence, knowledge
             lifecycle structure, perspective evaluation surfaces
Evidence:    F:2 (knowledge-foundations.md); PSU-001; ADR-0115;
             ADR-0139 (aggregates as derived materialised views)
Status:      Consistent across SU and ADR corpus
```

## OC-02 — Synaptic

```text
Owns:        Relationships, relationship meaning, relationship
             lifecycle (strengthen, weaken, decay, split, merge,
             supersede, archive)
Evidence:    F:3 (synaptic-model.md) §6; PSU-007 relationship
             mutability findings; consistent with ADR-0115 substrate
             separation
Status:      Consistent
```

## OC-03 — Governance Framework

```text
Owns:        Acceptance authority, trust doctrine, governance traceability
Evidence:    governance-model.md (F:7); ADR-0124 (resolved F5-OQ3/OQ4/
             OQ5, F6-OQ1/OQ4, F7-OQ7; deferred F7-OQ1-OQ5 to GOV);
             ADR-0141
Status:      Consistent, subject to OR-04 note on "peer-owner" language
```

## OC-04 — RegistryHub

```text
Owns:        Canonical definitions, canonical contract register surface
Evidence:    ADR-0115 (Ratified); Canonical Contract Register
             (FF-A, FF-B, FF-C under ADR-0140 authority)
Status:      Confirmed at ADR level; contradicted at PSU level (see CR-01)
```

## OC-05 — Discovery / Pathfinder

```text
Owns:        Discovery surfaces; candidate involvement
Evidence:    discovery-model.md; ADR-0126 (fail-closed discovery);
             ADR-0129 (D-10 traversal budget route)
Status:      Confirmed; wording reconciliation noted in AR-13
```

## OC-06 — Synthesis / Understanding

```text
Owns:        Engram generation, understanding production
Evidence:    understanding-model.md (F:6); engram-model.md (F:5);
             ADR-0124 dispositions
Status:      Consistent
```

## OC-07 — Iceberg / Preservation

```text
Owns:        Archives, snapshots, retention
Evidence:    service-nomenclature-and-stewardship-model.md (N-series)
Status:      Confirmed within the N-map; conflicts with F:2's archival
             claim (see OR-02)
```

## OC-08 — Placement

```text
Owns:        Placement doctrine — carriage assignment, locality
             evaluation, traversal budgets, policy precedence
Evidence:    ADR-0144 (Ratified); ADR-0142 (D-9 ownership grant);
             ADR-0143
Status:      Confirmed at ADR level; absent from the steward map (MR-01)
```

---

# Part B — Conflicting Ownership

## OR-01 — Contract Registry / Canonical Definitions

```text
Claimant A:  Lattice Core — PSU-001 L141-161, PSU-002 L105-137,
             PSU-006 L186-202
Claimant B:  RegistryHub — ADR-0115 (Ratified)
Disposition: Ratified ADR wins; PSU statements require authority
             reconciliation. Recorded as CR-01.
```

## OR-02 — Archival

```text
Claimant A:  Lattice — knowledge-foundations.md (F:2) "Lattice owns Archival"
Claimant B:  Iceberg — service-nomenclature "Iceberg owns Archives,
             Snapshots, Retention"
Disposition: SU ↔ SU conflict; no ADR resolves it. Additionally,
             F:12.2 lifecycle stages are split across Lattice, Iceberg
             and Governance with no owner of the overall sequence
             (related MR-02). Recorded as CR-06.
```

## OR-03 — Reference Resolution

```text
Claimant A:  Lattice Core — PSU-002 (Reference Resolution owned in Core)
Claimant B:  Discovery layer — PSU-006.18, PSU-007.3
Disposition: Inter-PSU conflict; no split (local vs remote, identity vs
             location resolution) is defined anywhere. Recorded as CR-03.
```

## OR-04 — Candidate Identification vs Construction

```text
Claimant A:  Pathfinder "identifies candidates and does not create
             knowledge" — service-nomenclature N-map
Claimant B:  "Discovery constructs candidates" — ADR-0126 doctrine line
Disposition: Wording-level reconciliation needed; the operational
             difference (identification vs construction) is load-bearing
             for ownership of candidate records.
```

---

# Part C — Missing Ownership

## MR-01 — Placement Steward

```text
Gap:      The service-nomenclature steward map defines 7 stewards
          (Lattice, Synaptic, Pathfinder, Synthesis, Iceberg, RegistryHub,
          Governance Framework) and includes no Placement steward,
          despite ADR-0144 ratifying placement doctrine and carriage
          responsibility.
Evidence: N-series map vs ADR-0144
```

## MR-02 — Lifecycle Sequence Owner

```text
Gap:      F:12.2 lifecycle stages are distributed across Lattice,
          Iceberg and Governance; no document owns the end-to-end
          lifecycle sequence itself.
Evidence: operational-model.md (F:12); knowledge-foundations (F:2);
          service-nomenclature
```

## MR-03 — Stimulus / Behavioural Signals

```text
Gap:      Confidence, trust, priority, decay, corroboration, challenge,
          review and maturity signals have no conceptual home in
          Knowledge, Registry or Governance domains.
Evidence: PSU-008 evidence review; ED-31 (registered to investigate,
          not to own)
```

## MR-04 — Maturity

```text
Gap:      No owner for understanding maturity, reinforcement or
          confidence progression exists anywhere in the corpus.
Evidence: PSU-008 Area A assessment — Unresolved
```

## MR-05 — Weak References

```text
Gap:      Weak reference semantics (PSU-007 residue) have no owner
          and no registered concern.
Evidence: PSU-007 follow-on analysis — Unresolved residue
```

## MR-06 — Archived/Retired Node Traversal Rules

```text
Gap:      Whether traversal follows archived, retired, weak or
          unresolved references is defined nowhere. ADR-0144 supplies
          traversal budgets (D-8, degrade-or-suspend) but not traversal
          eligibility rules for lifecycle states.
Evidence: PSU-007 Area B assessment — Unresolved
```

## MR-07 — Unconsigned Governance Open Questions

```text
Gap:      F7-OQ6, F7-OQ7 and F7-OQ8 remain without a recorded consigned
          destination in the concern registers. (F7-OQ7 was resolved by
          ADR-0124; the register routing for OQ6/OQ8 is unrecorded.)
Evidence: governance-model.md (F:7) OQ listing; ADR-0124 disposition;
          concern-register inventory
```

## MR-08 — Identity / Locator / Discovery Expression Boundary

```text
Gap:      No document owns the boundary between identifier, locator and
          discovery expression. "Independently addressable" and "Remote
          Resolution" appear in F:11 with no supporting model.
Evidence: knowledge-exchange-model.md (F:11); ED-30 (registered to
          investigate)
```

---

# Summary Counts

```text
Confirmed:    8   (OC-01 … OC-08)
Conflicting:  4   (OR-01 … OR-04)
Missing:      8   (MR-01 … MR-08)
```

No ownership was assigned, reassigned or closed by this report.
