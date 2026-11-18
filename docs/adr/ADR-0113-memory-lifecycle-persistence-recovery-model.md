ADR-0113
Memory Lifecycle, Persistence & Recovery Model (Taxonomy / Retention / Execution Persistence / Replay / Recovery / Deletion / Expiration / Continuity)

Status: Ratified
 Date: 2026-11-06
 Category: Memory Architecture
 Depends On: APS-MEM-001, ADR-0107, ADR-0108, ADR-0109, ADR-0110, ADR-0111, ADR-0112
 Blocks: None
 Source Candidate: .fugue/work/adr-candidates/CAND-0113-memory-lifecycle-persistence-recovery-model.md
 Ratification: ADR Ratification Authority Act (figurativelycthulhu, 2026-11-06)

Evidence basis (by reference):
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-ADR-0112-0113-RATIFICATION-AUTHORITY-ACT.md` (ratifying act; ten Adopted Lifecycle Principles; Additional Clarification; PF confirmations)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-CAND-0113-ADR-CANDIDATE-AUTHORISATION.md` (candidate authorisation; ten Ratified Principles; dependency chain; non-goals; success criteria)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-8D-AUTHORITY-DISPOSITION.md` (PF-MEM-003; PF-MEM-004; per-area adoptions; unified-ADR direction)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-APS-MEM-001-MEMORY-AUTHORITY-POSITION-STATEMENT.md` (AP-1…AP-10)
    - `docs/adr/ADR-0107-memory-layer-separation.md` … `docs/adr/ADR-0112-memory-space-topology.md` (normative, unamended)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-8D-LIFECYCLE-TAXONOMY-REPORT.md`
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-8D-RETENTION-MODEL-REPORT.md`
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-8D-EXECUTION-PERSISTENCE-REPORT.md`
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-8D-REPLAY-MODEL-ASSESSMENT.md`
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-8D-RECOVERY-MODEL-ASSESSMENT.md`
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-8D-REVOCATION-DELETION-REPORT.md`
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-8D-EXPIRATION-RECLAMATION-REPORT.md`
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-8D-CONTINUITY-CLASSES-REPORT.md`
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-8D-ADR-IMPACT-ASSESSMENT.md`
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-8D-FINDINGS-REPORT.md`
The listed references constitute the evidence basis.

## Status

Ratified (Active).

Ratified by authority act recorded in
`.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-ADR-0112-0113-RATIFICATION-AUTHORITY-ACT.md`
(Authority: figurativelycthulhu, 2026-11-06); promoted from candidate
CAND-0113.

Authority adoption (act, verbatim intent): ADR-0113 Memory Lifecycle,
Persistence & Recovery Model ratified ACTIVE. The unified lifecycle
model established through ECOS-E:8D and codified by CAND-0113 is
adopted — Principles 1–10 (Lifecycle Taxonomy; Persistent Execution
Memory; Replay Model; Recovery Authority; Retention Authority;
Revocation/Deletion/Expiration Distinction; Deletion-Fact Provenance;
Policy/Mechanics Separation; Continuity Classes; Identity Allocation)
as the governing lifecycle model for the platform.

Authority clarification (act, programme guidance, interpretative — does
not amend ADR-0109, ADR-0110 or ADR-0113): provider capabilities may
expand without expanding provider semantics — Delete, TTL, Archive,
Retention Mechanics, and Storage Reclamation may become provider
capabilities; Retention Meaning, Expiration Meaning, Replay Meaning,
Recovery Meaning, Deletion Meaning, and Lifecycle Policy remain
Boundary-owned concerns.

## Context

ECOS-E:8D determined the memory lifecycle model across ten advisory
deliverables, and the Authority closed E:8D — SUCCESSFUL while recording
**PF-MEM-003** (Memory Semantics are Boundary-Owned; Memory Mechanics
are Provider-Owned) and **PF-MEM-004** (deletion is a first-class
lifecycle operation but not yet a first-class provider capability), and
authorising **ADR-0113** as a single unified lifecycle ADR ("shall
remain unified and shall not be fragmented into separate lifecycle
ADRs").

The ratified ADR-0107…0111 set governs layer separation, family
contracts, the Memory Boundary, and identity carriage; ADR-0112
(ratified 2026-11-06) governs space topology. None names lifecycle
states, retention authority, execution persistence facilities, replay
semantics, recovery validity conditions, deletion/revocation/expiration
distinctions, expiry policy mechanics, or continuity classes. Those
determinations currently exist only as E:8D assessment reports (advisory
records) and disposition adoptions (authority acts), not as an
architectural record successors can cite.

The lifecycle model is design, not implementation: no snapshot,
recovery, replay-memory, TTL, retention-enforcement, deletion-audit, or
reclamation machinery exists in code, and deletion is not a provider
capability (PF-MEM-004). The Authority has determined that post-E:8D
implementation planning is **approved** (Architecture ✓, Topology ✓,
Lifecycle ✓ all ratified), while boundary realisation, protocol
changes, provider changes, and repair work remain reserved to successor
implementation concerns.

## Problem Statement

Without a unified lifecycle ADR, successor work cannot cite an
architectural record for memory lifecycle semantics: ECOS-E:8E receives
execution persistence, replay enablement, identity carriage population,
deletion capability gaps, deletion-fact provenance, retention hint
realisation, PersistentExecutionMemory, namespace resolution, boundary
restoration, and the F-8A-1/payload translation repairs as *constraints*
without a ratified lifecycle record to implement against; ECOS-E:9
receives continuity classes as negotiable capabilities without a
governing definition; ECOS-E:10 receives lifecycle-preservation and
continuity-guarantee constraints without a citable decision; and the
adopted models (PF-MEM-003 semantics/mechanics split, the
revocation/deletion/expiration distinction, the replay/restore identity
allocation, the continuity lattice) remain authority-act statements
rather than governed decisions subject to the ADR lifecycle.

## Decision Drivers

1. PF-MEM-003 (semantics boundary-owned, mechanics provider-owned) and
   PF-MEM-004 (deletion capability gap) are adopted programme findings
   requiring a ratifiable record.
2. The Authority directed a **single unified ADR** — fragmentation into
   separate lifecycle ADRs is explicitly rejected (disposition,
   ADR-0113 Determination).
3. ADR-0107…0111 and ADR-0112 require **no amendment**; this ADR
   absorbs the lifecycle model without reopening any ratified decision
   (C-1…C-6 constraints; AP-1…AP-10; E:8C topology).
4. ECOS-E:8E, ECOS-E:9, and ECOS-E:10 successor routing consumes this
   ADR; post-E:8D implementation planning is approved and needs the
   lifecycle model as primary input.
5. The lifecycle model is design, not implementation — the ADR defines
   target state and semantics, not schedule or implementation ownership.
6. Deletion-fact provenance is the required accountability model:
   deleted content remains deleted; only the fact of deletion survives.

## Options Considered

1. **Create the unified Memory Lifecycle, Persistence & Recovery ADR** —
   one ADR ratifying taxonomy, retention, execution persistence, replay,
   recovery, deletion, expiration, and continuity classes as a single
   interdependent model.
2. **Fragment into multiple ADRs** (one per lifecycle area) —
   finer-grained ratification.
3. **No ADR** — rely on the E:8D reports and disposition as the
   operating record.

## Decision

**Adopt Option 1.** Ratify the unified Memory Lifecycle, Persistence &
Recovery model as ten authorised principles (per the CAND-0113 ADR
Candidate Authorisation; ratified verbatim by the authority act):

- **Principle 1 — Lifecycle Taxonomy.** Four record states — Ephemeral,
  Persistent, Archived, Deleted — with Hibernated recognised
  exclusively as an Execution Memory facility state, never a Provider
  Memory record state. Recovered, Restored, Promoted, and Reclaimed
  are transitions and SHALL NOT be treated as lifecycle states.
  Promotion, recovery/restoration, archival restore, and reclamation
  orchestration are Memory Boundary transitions (ADR-0110 duties);
  providers never initiate semantic transitions.
- **Principle 2 — Persistent Execution Memory.** Execution Snapshots,
  Execution Recovery, Execution Restoration, Execution Hibernation,
  and PersistentExecutionMemory are valid Execution Memory facilities.
  These facilities persist **through** Provider Memory and SHALL NOT
  become Provider Memory (AP-10; C-5); execution-private namespaces
  key on execution-unique identity outside L-2 shared space names;
  restored state re-enters through governance re-validation.
- **Principle 3 — Replay Model.** Replay = Deterministic Reconstruction
  by Selection. Replay SHALL NOT be interpreted as Private-State
  Resume, Checkpoint Resurrection, or Execution Continuation. Replay
  reconstructs memory visibility through deterministic identity
  selection and does not inherit private execution memory state.
- **Principle 4 — Recovery Authority.** Provider Memory is the sole
  authoritative recovery source; trace artefacts, replay envelopes,
  execution buffers, and transient runtime state are not
  authoritative. Recovery SHALL be Boundary-Owned and SHALL require:
  Attribution, Governance Validation, Valid Space, Reachable
  Substrate.
- **Principle 5 — Retention Authority.** Retention SHALL be
  Owner-Declared; space ownership determines retention authority.
  Write permission SHALL NOT imply retention authority. Per-space
  classes (S-1 long, S-2/S-3 lifecycle-anchored, S-4 explicit-only,
  S-5 long/permanent); the Retention Hint is the expected record-level
  declaration carrier with confirmed **Consume-As-Carrier** trajectory;
  expiry inherits from the space by default and is overridable only
  within owner-declared bounds.
- **Principle 6 — Revocation, Deletion and Expiration.** Revocation =
  Withdraw Access (operation-time governance enforcement; records
  persist); Deletion = Destroy Record; Expiration = Policy Maturation.
  These concepts SHALL remain distinct across all future work.
- **Principle 7 — Deletion Provenance.** Deleted data remains deleted;
  Deletion-Fact Provenance SHALL survive. The platform records: a
  record existed; a deletion occurred; who initiated deletion; when
  deletion occurred — without retaining deleted content. Reclamation
  is storage-level purge of policy-matured records with no semantic
  visibility.
- **Principle 8 — Policy / Mechanics Separation (PF-MEM-003).**
  Retention, Recovery, Replay, Deletion Meaning, and Expiration Meaning
  are **Boundary-Owned**; TTL, Purge, Eviction, Archive Storage, and
  Physical Deletion are **Provider-Owned**. Providers execute lifecycle
  mechanics; the Memory Boundary determines lifecycle meaning. TTL is a
  mechanism, never a semantic model; no ambient TTL, eviction,
  permanence, or reclamation of live records.
  Provider capabilities may expand without expanding provider semantics.
- **Principle 9 — Continuity Classes.** The lattice Execution-Only ⊂
  Restart-Survivable ⊂ Deployment-Survivable ⊆ Permanent, with
  Replay-Survivable defined as a distinct identity-carriage property.
  No recognised memory surface is currently Replay-Survivable until
  ADR-0111 carriage is populated during promotion. Continuity class
  derives from substrate durability + identity carriage + retention
  declaration — never assigned by fiat.
- **Principle 10 — Identity Allocation (per ADR-0111).**
  Execution-Unique Identity governs Restore, Attribution, and Execution
  Isolation; Replay-Deterministic Identity governs Replay and
  Equivalent-Run Selection. Deletion operates on both surfaces — point
  deletion by execution-unique identity, lineage-scoped deletion by
  deterministic identity, owner/governance-gated.

The ADR records the programme findings **PF-MEM-003** (Memory
Semantics are Boundary-Owned; Memory Mechanics are Provider-Owned) and
**PF-MEM-004** (Deletion is a first-class lifecycle operation but not
yet a first-class provider capability) as accepted findings, confirmed
as established programme findings by the ratification act.

**Non-goals:** ADR-0113 SHALL NOT implement snapshots, replay, recovery,
retention, or deletion; SHALL NOT modify protocols; SHALL NOT repair
F-8A-1. Those concerns remain implementation work (reserved to successor
implementation concerns per the E:8D disposition; ECOS-E:8E SHALL
implement against ADR-0107…0113 as normative authority).

## Consequences

- **Benefits:** successor implementation work (E:8E, post-E:8D planning)
  gains a single citable lifecycle record; capability negotiation (E:9)
  can treat continuity classes as defined, negotiable substrate facts;
  substrate evolution (E:10) inherits explicit preservation guarantees;
  the semantics/mechanics split keeps providers context-free and
  lifecycle-semantics-free while enabling substrate-level TTL/eviction
  mechanics under declared policy; the revocation/deletion/expiration
  distinction prevents the recurring conflation of access, record, and
  policy acts.
- **Costs / trade-offs:** lifecycle policy evaluation adds boundary
  responsibility surface (evaluation at promotion, restoration, and
  operation time); deletion-fact provenance adds a durable
  accountability surface that must be designed into trace/provenance
  machinery; retention declarations extend the declaration surface that
  providers, tooling, and documentation must honour.
- **Risks:** implementation may lag the ratified model (the
  design-not-reality caveat is recorded — PF-MEM-004 makes the deletion
  gap explicit as an E:8E constraint rather than silently assuming
  capability); continuity classification depends on substrate facts
  (e.g. Redis durability is configuration-dependent) that may change
  across deployments — mitigated by treating continuity as a derived,
  negotiable property rather than a static label.

## Risks

- If the boundary is not implemented, lifecycle semantics remain
  unrealised (as with ADR-0110/0111 carriage) — this ADR is
  intentionally dependent on the boundary and carriage decisions.
- Retention-hint realisation could drift from the confirmed
  Consume-As-Carrier trajectory if implementation reinterprets the
  inert surface; the ADR fixes the trajectory.
- Lineage-scoped deletion (deterministic-identity keyed) is powerful;
  it must remain owner/governance-gated to prevent accidental
  run-lineage erasure.

## Alternatives Rejected

- **Fragmentation (Option 2):** rejected — lifecycle semantics are one
  coherent model over one surface set; fragmenting would sever the
  state/transition/authority relationships (same rationale as the
  ADR-0112 unification direction).
- **No ADR (Option 3):** rejected — successor routing (E:8E/E:9/E:10)
  and approved implementation planning require a citable architectural
  record; advisory reports cannot carry ratification.

## Follow-On Considerations

- Ratification is recorded in the ADR Ratification Authority Act
  (2026-11-06); the ADR is normative within the Memory Governance Set
  (ADR-0107…0113) until superseded.
- ADR-0112 (topology) and ADR-0113 (lifecycle) are complementary
  attachment points: this ADR depends on the topology model (now
  ratified) and the two are inherited together by successor work.
- Implementation planning (approved) consumes this ADR as primary
  lifecycle input; boundary realisation, protocol changes, provider
  changes, and repair work remain reserved to successor implementation
  concerns per the E:8D disposition.
- The deletion capability gap (PF-MEM-004) is routed to ECOS-E:8E as an
  implementation constraint; any future protocol-level delete surface
  must remain context-free and policy-executing (ADR-0109 compliance),
  consistent with the act's Additional Clarification that provider
  capabilities may expand without expanding provider semantics.
