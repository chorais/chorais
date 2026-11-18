ADR-0114
Memory Provider Capability Model (Taxonomy / Declaration / Negotiation / Selection / Delete / Continuity / Versioning)

Status: Ratified
 Date: 2026-11-06
 Category: Memory Architecture
 Depends On: APS-MEM-001, ADR-0107, ADR-0108, ADR-0109, ADR-0110, ADR-0111, ADR-0112, ADR-0113
 Blocks: None
 Source Candidate: .fugue/work/adr-candidates/CAND-0114-memory-provider-capability-model.md
 Ratification: ADR Ratification Authority Act (figurativelycthulhu, 2026-11-06)

Evidence basis (by reference):
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-ADR-0114-RATIFICATION-AUTHORITY-ACT.md` (ratifying act; seven Determinations; Capability Governance ESTABLISHED; Memory Governance Stack COMPLETE)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-9-AUTHORITY-DISPOSITION.md` (authorising act; per-area determinations; unified-ADR direction; successor routing)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-9-provider-capability-negotiation-and-feature-model.md` (commission; C-1…C-4 constraints; negotiation matrix mandate)
    - `docs/adr/ADR-0107-memory-layer-separation.md` … `docs/adr/ADR-0113-memory-lifecycle-persistence-recovery-model.md` (normative, unamended)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-9-CAPABILITY-TAXONOMY-REPORT.md`
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-9-CAPABILITY-DECLARATION-REPORT.md`
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-9-CAPABILITY-NEGOTIATION-REPORT.md`
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-9-PROVIDER-SELECTION-REPORT.md`
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-9-DELETE-CAPABILITY-ASSESSMENT.md`
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-9-CONTINUITY-CAPABILITY-ASSESSMENT.md`
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-9-CAPABILITY-VERSIONING-REPORT.md`
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-9-CAPABILITY-NEGOTIATION-MATRIX.md`
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-9-ADR-IMPACT-ASSESSMENT.md`
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-9-FINDINGS-REPORT.md` (INV-9-5…9-12, accepted of record)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-PROGRAMME-DIRECTION-UPDATE.md` (E:10 governance/evidence classification; E:11+ implementation realignment)
The listed references constitute the evidence basis.

## Status

Ratified (ACTIVE) — 2026-11-06, ADR Ratification Authority Act.
Normative for the Memory Programme and successor concerns; superseded
only by formal supersession.

## Context

ECOS-E:9 determined the provider capability model across ten advisory
deliverables, and the Authority closed E:9 — SUCCESSFUL, adopting the
four-class capability model, the declaration/negotiation/selection
models, the delete and continuity verdicts, and the versioning rules,
while accepting findings of record INV-9-5…9-12 as inventory and
evidence refinements, and authorising **ADR-0114** as a single unified
capability ADR ("shall remain a unified ADR and shall not be fragmented
into multiple capability ADRs").

The ratified ADR-0107…0113 set governs layer separation, family
contracts, the Memory Boundary, identity carriage, space topology, and
the lifecycle model. None names which capabilities exist, how providers
advertise them, how consumers negotiate them, how selection verifies
them, whether delete is a capability, how continuity is declared, or how
capability vocabulary evolves. Those determinations currently exist only
as E:9 assessment reports (advisory records) and disposition adoptions
(authority acts), not as an architectural record successors can cite.

The capability model is design, not implementation: `capabilities()` is
implemented by all five providers but is decorative — its only consumer
is the write gate (INV-9-5); the registry holds a separate
`MemoryCapabilities` structure never projected to consumers; no
negotiation, verification, vocabulary registration, or versioning
machinery exists. The Authority has determined ECOS-E:10 remains
Governance + Operational Evidence (capability verification, operational
evidence, maturity, evolution, P-6 disposition) and that E:11+ is the
implementation sweep that will realise the model in code.

## Problem Statement

Without a unified capability ADR, successor work cannot cite an
architectural record for provider capability governance: ECOS-E:10
receives capability verification, operational evidence, capability
evolution, substrate consumption, capability maturity, and provider
evolution as successor concerns without a ratified record defining what
a capability is, how claims are declared, or how absence is expressed;
the E:11+ implementation sweep receives capability projection,
capability negotiation wiring, and delete capability support as
implementation activities without a governing contract; and the adopted
models (four-class taxonomy, capabilities()-as-source-of-truth,
declared-only fallbacks, name-primary capability-verified selection,
optional capability-gated delete, derived replay-survivability,
source-versioned additive evolution) remain authority-act statements
rather than governed decisions subject to the ADR lifecycle.

## Decision Drivers

1. The Authority adopted the four-class capability model and the
   per-area E:9 determinations; they require a ratifiable record.
2. The Authority directed a **single unified ADR** — fragmentation into
   multiple capability ADRs is explicitly rejected (disposition,
   ADR-0114 Determination).
3. ADR-0109, ADR-0110, and ADR-0113 require **no amendment**; this
   candidate must absorb the capability model without reopening any
   ratified decision (C-1 capabilities ≠ semantics; C-2 no
   execution-awareness; C-3 ADR-0109 compliance; C-4 absence
   expressible).
4. ECOS-E:10 successor routing consumes this ADR; the E:11+
   implementation sweep (boundary realisation, capability projection,
   negotiation wiring, namespace enforcement, delete support) implements
   against it.
5. The capability model is design, not implementation — the ADR defines
   target state and governance, not schedule or implementation
   ownership.
6. No provider currently supports the complete capability set
   (capability matrix, accepted); capability absence must remain
   expressible as a first-class state.

## Options Considered

1. **Create the unified Memory Provider Capability Model ADR** — one
   ADR ratifying taxonomy, declaration, negotiation, selection, delete,
   continuity, and versioning as a single interdependent model.
2. **Fragment into multiple ADRs** (one per capability concern) —
   finer-grained ratification.
3. **No ADR** — rely on the E:9 reports and disposition as the
   operating record.

## Decision

**Adopt Option 1.** Ratify the unified Memory Provider Capability model
as seven governing determination areas (per the ECOS-E:9 Authority
Disposition and the Ratification Authority Act):

- **Determination 1 — Capability Model (Taxonomy).** Four classes:
  **Class A Contract-Core** — the mandatory provider floor (the five
  protocol methods); every provider implements all five; absence is not
  expressible there by design. **Class B Behavioural** — optional,
  capability-flagged operational features (`supports_delete`,
  `supports_archive`, `supports_ttl`, `supports_vector_search`,
  `supports_namespace_filter`); absence MUST be expressible. **Class C
  Declarative** — provider-declared facts, not behaviours
  (`continuity_class`, `durability_conditions`,
  `embedding_model`/`embedding_dimension`). **Class D Derived** —
  computed properties and derived capabilities, **never
  provider-advertised**: `replay_survivable` and identity carriage are
  rejected as provider capabilities (carriage is Boundary-owned per
  ADR-0110/0111); `supports_provenance` and `supports_retention_metadata`
  are aliased to metadata passthrough — storage all providers already
  satisfy, with meaning remaining Boundary-owned.
- **Determination 2 — Declaration.** Provider → `capabilities()` →
  Registry Projection is the governing declaration model.
  `capabilities()` is the **single source of truth** for capability
  advertisement; the registry maintains a structured projected view but
  shall never become an independent declaration source — projection is
  **derivative, not authoritative**. Capability names enter through a
  controlled vocabulary (extensible-registration precedent); capability
  misadvertisement is an admission diagnostic (X7A continuation).
- **Determination 3 — Negotiation.** Lifecycle: Discover → Match →
  Resolve → Fallback → Reject. Requirement strengths: **required**
  (fail loud on mismatch), **preferred** (rank and record shortfall),
  **optional** (consumer adapts). Requirement expression lives with the
  consumer — providers advertise, consumers require; neither side learns
  anything about executions. **Fallbacks shall be declared or they shall
  not exist**; ambient fallback behaviour is prohibited; silent
  degradation is prohibited; capability mismatch shall fail loudly.
- **Determination 4 — Selection.** **Name-Primary, Kind-Refined,
  Capability-Verified**: resolution remains explicit name-based
  selection with declared capabilities verified at resolution time.
  Capability-driven provider discovery is **rejected** as the primary
  resolution strategy — capabilities influence suitability,
  verification, and fallback; they do not replace explicit provider
  identity. Capability requirements remain separate from configuration
  requirements.
- **Determination 5 — Delete Capability.** `supports_delete` is a
  **Class B optional capability**; `delete` is an **optional
  capability-gated protocol operation**, subject to implementation-time
  authority review. Deletion **meaning** remains Boundary-owned;
  deletion **mechanics** may become a provider capability. Silent
  delete success is prohibited; capability absence shall be explicit
  and observable. Deletion-fact provenance (ADR-0113 Principle 7) is
  implemented Boundary-side.
- **Determination 6 — Continuity Capability.** `continuity_class` and
  `durability_conditions` are valid **Class C declarative capability
  facts** mapping the ADR-0113 continuity lattice. **Replay-Survivable
  is Derived, not Declared** — it is the outcome of Identity Carriage +
  Boundary Selection + Provider Durability and shall not be
  provider-advertised; this preserves ADR-0110, ADR-0111, and ADR-0113
  without amendment. Unconditioned durability claims are treated as
  unconditional; deployment-dependent claims carry conditions.
- **Determination 7 — Versioning.** Capabilities are **source-versioned**
  (version declared at `capabilities()` and propagated through the
  projection). Governing rules: **additive evolution** (new keys only
  within a version), **tolerant readers** (unknown keys never error),
  **controlled vocabulary** (names registered, not adopted ad hoc),
  **loud failure** (required-mismatch and version mismatch reject with
  typed diagnostics, never silently). **Capability removal is prohibited
  absent supersession-level authority review.** Identity-affecting
  capability changes (the registry identity payload includes the
  capabilities contract) shall be treated as deliberate migrations.

The ADR records findings of record **INV-9-5…9-12** (capabilities
decorative with two disconnected systems; Faiss misadvertisement;
Qdrant durability unverified; JSON CRUD gaps and wrong-key read hazards;
embedder heterogeneity; namespace enforcement asymmetry; fallback
machinery absent; delete falsified at runtime through silent no-op) as
accepted evidence and inventory refinements, routed to implementation
and operational-governance concerns as directed.

**Non-goals:** ADR-0114 SHALL NOT implement capability projection,
negotiation wiring, vocabulary registration, or the delete operation;
SHALL NOT modify provider behaviour or protocols; SHALL NOT reopen
architecture, topology, or lifecycle. No implementation authority is
granted by this ADR; those concerns remain implementation work under
successor governance (ECOS-E:10 governance and operational evidence;
E:11+ implementation sweep).

## Consequences

- **Benefits:** ECOS-E:10 gains a single citable capability record for
  verification, operational evidence, maturity, and evolution governance;
  the E:11+ implementation sweep implements against a governed contract
  instead of authority-act statements; capability misadvertisement
  becomes detectable rather than ambient; absence is a first-class,
  expressible state; the delete path is defined without forcing any
  provider to implement it; replay-survivability stays correctly
  Boundary-owned, preventing semantic leakage into providers.
- **Costs / trade-offs:** registry projection and vocabulary
  registration are new implementation surface; capability verification
  adds a resolution-time check on every resolution path; honest
  capability updates are identity-affecting and require deliberate hash
  migration discipline; the declared-only fallback rule removes
  today's accidental soft behaviours, which some callers may have
  inadvertently relied upon.
- **Risks:** the model may remain descriptive until wired (the
  design-not-reality caveat is recorded — INV-9-5 makes the decorative
  state explicit rather than silently assuming negotiation exists);
  matrix evidence ages as providers evolve, mitigated by the versioning
  rules and E:10 operational-evidence machinery; continuity claims may
  remain unverifiable until E:10 defines verification — the ADR fixes
  the declaratory model, not the evidence apparatus.

## Risks

- If capability projection and negotiation wiring are not implemented,
  the capability model remains decorative (as today) — this ADR is
  intentionally dependent on the E:11+ implementation sweep.
- Misadvertisement detection depends on admission diagnostics being
  realised; until then, honesty relies on provider candour (the Faiss
  and Qdrant findings are the standing examples).
- Registry identity-hash sensitivity could discourage providers from
  honestly updating capability declarations; mitigated by the deliberate
  migration discipline ratified under Determination 7.
- Capability-vocabulary growth without governance could fragment the
  model; mitigated by the controlled vocabulary and additive-only
  evolution rules.

## Alternatives Rejected

- **Fragmentation (Option 2):** rejected — the capability model is one
  coherent model over one advertisement surface; the Authority directed
  it "shall remain a unified ADR and shall not be fragmented into
  multiple capability ADRs" (same unification rationale as ADR-0112 and
  ADR-0113).
- **No ADR (Option 3):** rejected — E:10 successor routing and the
  E:11+ implementation sweep require a citable architectural record;
  advisory reports cannot carry ratification.

## Follow-On Considerations

- ECOS-E:10 consumes this ADR as the successor-concern record for
  capability verification, operational evidence, capability evolution,
  substrate consumption, capability maturity, provider evolution, and
  P-6 disposition; it proceeds as Governance + Operational Evidence +
  Provider Evolution, not as an implementation tranche.
- The E:11+ implementation sweep (boundary realisation, capability
  projection, capability negotiation wiring, delete capability support,
  namespace enforcement, retention enforcement, execution persistence)
  implements against ADR-0107…0114 as normative authority.
- The optional `delete` protocol operation remains subject to
  implementation-time authority review per the ratification act; no
  protocol change is authorised by this ADR.
- Capability verification machinery (how claims become trusted, what
  evidence is required) is E:10 scope; this ADR fixes the declaratory
  and governance model only.
