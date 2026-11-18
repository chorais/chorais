# ECOS-E:9 — ADR Impact Assessment

Work Unit: ECOS-E:9
Status: Executed — awaiting authority disposition

## Per-ADR assessment

### ADR-0109 — Provider Memory Contract

**No amendment.** `capabilities()` is already a member of the five-method
contract; the declaration model (single source of truth, projected into
`capabilities_contract` at registration) exercises an existing surface.
Negotiation, selection, versioning, and the capability taxonomy are additive
metadata over the contract — no method signature changes. C-3 honoured by
construction. Per the commission's own caution, capability convenience alone
would not justify contract expansion; none is required.

### ADR-0110 — Memory Boundary Layer

**No amendment.** The capability model assigns no Boundary responsibility to
providers and no provider responsibility to the Boundary. Replay-survivability
remains Boundary-derived (carriage + selection + persistence); retention and
deletion semantics remain Boundary-owned. The derived/invalid capability
class (Class D) exists precisely to keep ADR-0110's responsibility mapping
unchanged.

### ADR-0113 — Memory Lifecycle, Persistence & Recovery Model

**No amendment.** The Ratification Act clarification already governs this
exact case: *"Provider capabilities may expand without expanding provider
semantics. Therefore: Delete, TTL, Archive, Retention Mechanics, Storage
Reclamation may become provider capabilities. However: Retention Meaning,
Expiration Meaning, Replay Meaning, Recovery Meaning, Deletion Meaning,
Lifecycle Policy remain Boundary-owned."* The capability model is the
operationalisation of that clarification, not a change to it. PF-MEM-004's
routing of the delete question to E:9 is discharged by the Delete Assessment.

## New ADR recommendation (ADR-1…ADR-5)

**Recommendation: create ADR-0114 — Memory Provider Capability Model.**

Purpose: ratify as a single unified model —

- the four-class capability taxonomy (contract-core / behavioural /
  declarative / derived-rejected);
- the declaration model (`capabilities()` as single source of truth,
  registry projection, controlled vocabulary, X7A misadvertisement
  diagnostics);
- the negotiation model (Discover → Match → Resolve → Fallback → Reject;
  required/preferred/optional; declared-only fallback chains);
- the selection model (name-primary resolution with capability verification
  at resolution; capability requirements separate from
  `configuration_requirements`);
- the delete capability verdict (`supports_delete` optional capability,
  optional capability-gated protocol operation, silent no-op prohibited);
- continuity facts (`continuity_class` + `durability_conditions`;
  replay-survivability Boundary-derived, never provider-declared);
- versioning rules (source-versioned, additive evolution, tolerant readers,
  loud failures, registry-identity impact).

**Candidate-generation pathway:** per the established process (as with
CAND-0112 and CAND-0113), ADR-0114 proceeds through candidate generation for
authority ratification. This concern does not create the candidate file;
it recommends authorisation.

**Dependency chain:** ADR-0114 depends upon ADR-0107…0113 and APS-MEM-001,
and shall not reopen any ratified decision.

**Unity constraint:** as with ADR-0112 and ADR-0113, the capability model
shall remain a single unified ADR, not fragmented into per-concern partial
ADRs (taxonomy, negotiation, versioning are one model).

## Findings needing no ADR action

INV-9-5…9-11 (decorative capabilities, misadvertisement, unverified
durability, JSON CRUD gaps, wrong-key hazard, embedder incomparability,
namespace asymmetry) are implementation defects and inventory corrections —
routed to the E:8E implementation roadmap phases, requiring no ADR change.

## Constraint compliance

No assessment above rests on implementation convenience: the justification
for ADR-0114 is that capability declaration/negotiation is currently absent
(decorative `capabilities()`, two disconnected capability systems) while the
ratified E:8E roadmap already depends on capability gating for delete,
translation, and retention work. The architecture needs the model; the
model needs ratification.
