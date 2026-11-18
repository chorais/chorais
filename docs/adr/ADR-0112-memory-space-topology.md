ADR-0112
Memory Space Topology (Taxonomy / Ownership / Visibility / Sharing / Composition / Namespace / Governance)

Status: Ratified
 Date: 2026-11-06
 Category: Memory Architecture
 Depends On: ADR-0107, ADR-0108, ADR-0109, ADR-0110, ADR-0111
 Blocks: None
 Source Candidate: .fugue/work/adr-candidates/CAND-0112-memory-space-topology.md
 Ratification: ADR Ratification Authority Act (figurativelycthulhu, 2026-11-06)

Evidence basis (by reference):
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-ADR-0112-0113-RATIFICATION-AUTHORITY-ACT.md` (ratifying act; governing topology principles; PF confirmations)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-8C-AUTHORITY-DISPOSITION.md` (PF-MEM-002; per-area adoptions; unified-ADR direction)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-APS-MEM-001-MEMORY-AUTHORITY-POSITION-STATEMENT.md` (AP-1…AP-10)
    - `docs/adr/ADR-0107-memory-layer-separation.md` … `docs/adr/ADR-0111-identity-carriage-model.md` (normative, unamended)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-8C-MEMORY-SPACE-TAXONOMY-REPORT.md`
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-8C-OWNERSHIP-MODEL-REPORT.md`
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-8C-VISIBILITY-MODEL-REPORT.md`
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-8C-SHARING-MODEL-ASSESSMENT.md`
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-8C-COMPOSITION-MODEL-ASSESSMENT.md`
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-8C-NAMESPACE-MODEL-REPORT.md`
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-8C-GOVERNANCE-SURFACE-REPORT.md`
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-8C-INV-8C-2-GLOBAL-MEMORY-VIABILITY.md`
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-8C-ADR-IMPACT-ASSESSMENT.md`
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-8C-FINDINGS-REPORT.md`
The listed references constitute the evidence basis.

## Status

Ratified (Active).

Ratified by authority act recorded in
`.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-ADR-0112-0113-RATIFICATION-AUTHORITY-ACT.md`
(Authority: figurativelycthulhu, 2026-11-06); promoted from candidate
CAND-0112.

Authority adoption (act, verbatim intent): ADR-0112 Memory Space
Topology ratified ACTIVE. Adopted as normative: Memory Space Taxonomy,
Ownership Model, Visibility Model, Sharing Model, Composition Model,
Namespace Model, and Governance Surface Model — including Persona
Space, Scena Space, Assembly Space, Shared Lane, and Global Space as
recognised Provider Memory space kinds. Governing topology principles
adopted: Explicit Sharing, Singular Ownership, Declared Visibility,
Declared Composition. The E:8C topology model enters the ADR corpus as
the authoritative topology record.

## Context

ECOS-E:8C determined the memory topology operating model across ten
advisory deliverables, and the Authority closed E:8C — SUCCESSFUL while
recording **PF-MEM-002** (Memory Spaces exist only within Provider
Memory; Execution Memory contains scopes, not spaces) as a normative
interpretation of ADR-0107/0108/0109, and authorising **ADR-0112** as a
single unified topology ADR ("shall remain a unified ADR and shall not
be fragmented into multiple partial ADRs").

The ratified ADR-0107…0111 set governs layer separation, family
contracts, the Memory Boundary, and identity carriage — but names no
memory spaces, owners, visibility rules, sharing model, composition
semantics, namespace layering, or governance surfaces. Those
determinations currently exist only as E:8C assessment reports (advisory
records) and disposition adoptions (authority acts), not as an
architectural record successors can cite.

The topology model is design, not implementation: L-2 space names,
grants, composition resolution, and space observation do not exist in
code. The Authority deferred implementation planning until after
ECOS-E:8D closure and ADR-0112 ratification; both gates are now
satisfied (E:8D closed 2026-11-06; this ADR ratified 2026-11-06), and
implementation planning is approved for programme preparation purposes.

## Problem Statement

Without a unified topology ADR, successor work cannot cite an
architectural record for memory spaces, ownership, visibility, sharing,
composition, namespaces, or governance surfaces: ECOS-E:8D receives the
taxonomy/ownership/visibility/namespace/global/revocation/persistence
determinations as *normative design inputs* and ECOS-E:8E receives the
implementation inputs, but the record they would consume is advisory;
PF-MEM-002 lacks a ratifying architecture record; and the adopted
models (explicit sharing, singular ownership, default-deny visibility,
one-level composition, three-layer namespaces) remain authority-act
statements rather than governed decisions subject to the ADR lifecycle.

## Decision Drivers

1. PF-MEM-002 is adopted as normative interpretation of ADR-0107/0108/
   0109 and requires a ratifiable record.
2. The Authority directed a **single unified ADR** — fragmentation into
   partial ADRs is explicitly rejected (disposition, ADR-0112
   Determination).
3. ADR-0107…0111 require **no amendment**; this ADR absorbs the
   topology model without reopening any ratified decision (C-1…C-6
   constraints; AP-1…AP-10).
4. ECOS-E:8D and ECOS-E:8E successor routing consumes this ADR as
   normative input; both are blocked on lifecycle/implementation
   decisions the topology model shapes.
5. Implementation planning is authority-deferred until after E:8D
   closure and this ADR's ratification — the ADR defines target state,
   not schedule.
6. Implicit sharing is rejected as a ratified model; today's ambient
   co-tenancy must be recorded as disclosed transitional behaviour, not
   topology.

## Options Considered

1. **Create the unified Memory Space Topology ADR** — one ADR ratifying
   taxonomy, ownership, visibility, sharing, composition, namespaces,
   and governance as a single interdependent model.
2. **Fragment into multiple ADRs** (one per model area) — finer-grained
   ratification.
3. **No ADR** — rely on the E:8C reports and disposition as the
   operating record.

## Decision

**Adopt Option 1.** Ratify the unified Memory Space Topology model:

- **Taxonomy (PF-MEM-002 normative).** Memory spaces exist only within
  Provider Memory; Execution Memory contains scopes, not spaces, and
  remains Private, Execution-Bound, Non-Hierarchical — positioned
  outside the Provider Memory topology. Five space kinds: **S-1 Persona
  Space** (persona-owned), **S-2 Scena Space** (scena-owned), **S-3
  Assembly Space** (assembly-owned), **S-4 Shared Lane**
  (owner-declared sharing surface), **S-5 Global Space**
  (deployment-owned). Project Space is rejected (no construct exists);
  "session" is a Family A scope name only; chorus is a governance
  scope, not a space owner.
- **Hierarchy.** Global (S-5) → Shared Lane (S-4) → Assembly (S-3) →
  Scena (S-2) → Persona (S-1). Execution Memory is not a hierarchy
  level (authority explicitly accepts the amendment and rejects
  restoration).
- **Ownership — singular.** Each memory space possesses exactly one
  owner. Ownership cannot be shared, cannot be transferred at runtime,
  cannot be inherited. Access (read, write, observe) may be granted by
  the owner. Ownership ≠ Access is a governance boundary.
- **Visibility — declared, default deny.** Four levels: owner-private
  (default), granted, member-scoped, global-read (S-5 only). Reference
  ≠ Visibility: a space may be referenced without conferring access;
  ungoverned access remains prohibited.
- **Sharing — explicit, target model.** All sharing shall be
  owner-declared, grant-based, and governable. Implicit sharing is
  rejected as a ratified platform model and reclassified as **Disclosed
  Co-tenancy** — documented current behaviour, superseded per declared
  space, never topology.
- **Composition — declared, one-level.** Spaces contain records; spaces
  do not contain spaces. Composition is a declared view over spaces,
  not nested storage. Composition-of-composition is rejected pending
  future evidence.
- **Namespaces — three layers, Compose Never Conflate.** L-1 Substrate
  Partition (declaration config) → L-2 Memory Space (derived from
  declared construct identities; execution-unique segments excluded) →
  L-3 Execution Scope (fixed Family A vocabulary).
  Namespace-scoped entry IDs are the intended resolution direction for
  the P-B2 overwrite surface; reserved metadata keys are namespaced
  under a platform prefix (documentation duty per ADR-0111).
- **Global memory.** S-5 is valid and recognised. Ambient Globality is
  rejected: global memory exists only through explicit declaration and
  governance, with mandatory constraints Declared, Attributed,
  Governed, Write-Restricted.
- **Governance surfaces.** Read, Write, Share, Compose, Delegate,
  Observe are recognised governance surfaces. Share, Compose, Delegate
  are declaration-time actions; Read, Write remain operation-time
  actions. Providers remain governance-neutral; governance remains a
  platform concern.

The ADR defines the target architecture only. Implementation (namespace
resolution, grant enforcement, composition resolution, space governance,
the `write_visibility` disposition, space-observation surfaces) is
routed to ECOS-E:8E implementation inputs and planned only after E:8D
closure and this ADR's ratification.

## Consequences

- **Benefits:** a single citable normative record for all memory
  topology work; PF-MEM-002 anchored in the ADR corpus; ECOS-E:8D
  lifecycle/retention policy and ECOS-E:8E implementation acquire their
  mandated design inputs; implementation planning has a defined
  ratification gate; future provider/engine families inherit the
  topology through the family onboarding machinery.
- **Costs / trade-offs:** until implemented, the ADR documents direction
  rather than behaviour in the space layer (the ADR-0107 debt caveat
  applies mutatis mutandis); documentation alignment duties (reserved
  keys, space configuration surfaces) attach to the FC-004B docs
  machinery; one ADR carries seven interdependent determinations, so a
  future change to any one is an amendment to the whole.
- **Risks:** implementation pressure before E:8D closure — mitigated by
  the Authority's explicit sequencing determination; lifecycle work
  (E:8D) discovering topology needs — amendment route through authority;
  drift between declared spaces and ambient co-tenancy during the
  transition — mitigated by the disclosed co-tenancy classification and
  per-space supersession.

## Risks

- The unified scope means partial ratification is impossible: if any
  model element fails assessment, the entire ADR requires revision
  (accepted — the Authority directed unification).
- Reserved-key namespacing in `MemoryEntry.metadata` must preserve
  round-trip compatibility with older records (ADR-0111 risk carried
  forward).
- Space-name derivation depends on construct-id uniqueness in the
  registries; any future weakening of that invariant undermines L-2
  collision-freedom.

## Alternatives Rejected

- **Fragmentation (Option 2):** rejected by authority direction — the
  topology model is one interdependent operating model and co-dependent
  decisions are to be inherited together (FC-006 disposition precedent).
- **No ADR (Option 3):** rejected — advisory assessment reports and
  disposition adoptions are not architecture records; successor
  concerns require a citable normative decision subject to the ADR
  lifecycle.

## Follow-On Considerations

- Ratification is recorded in the ADR Ratification Authority Act
  (2026-11-06); the ADR is normative within the Memory Governance Set
  until superseded.
- ECOS-E:8D consumes taxonomy/ownership/visibility/namespace/global/
  revocation/persistence constraints as normative (E:8D now closed —
  consumed and recorded in the E:8D disposition and ADR-0113);
  ECOS-E:8E consumes implementation inputs (namespace resolution, grant
  enforcement, composition resolution, space governance,
  `write_visibility` disposition, boundary translation constraints).
- The implementation roadmap gate is satisfied (E:8D closure and this
  ADR's ratification); implementation planning is approved for
  programme preparation purposes, with implementation work governed by
  successor commissions.
- Provider documentation alignment (reserved-key scheme, space
  configuration surfaces) lands on the FC-004B documentation surface at
  implementation time.
