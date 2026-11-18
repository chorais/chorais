ADR-0107
Memory Layer Separation (Execution Memory / Provider Memory)

Status: Ratified
 Date: 2026-11-06
 Category: Memory Architecture
 Depends On: None
 Blocks: ADR-0108, ADR-0109, ADR-0110, ADR-0111
 Source Candidate: .fugue/work/adr-candidates/CAND-0107-memory-layer-separation.md
 Ratification: FC-006 Authority Disposition (figurativelycthulhu, 2026-11-06)

Evidence basis (by reference):
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-APS-MEM-001-MEMORY-AUTHORITY-POSITION-STATEMENT.md` (normative authority, AP-1…AP-10)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-FC-006-EXECUTION-MEMORY-ARCHITECTURE-REPORT.md`
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-FC-006-PROVIDER-MEMORY-ARCHITECTURE-REPORT.md`
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-FC-005-MEMORY-BOUNDARY-REPORT.md` (+ Addendum A1)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-FC-005-FINDINGS-REPORT.md`
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-8B-TOPOLOGY-RECOMMENDATIONS.md`
The listed references constitute the evidence basis.

## Status

Ratified (Active).

Ratified by authority disposition recorded in
`.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-FC-006-AUTHORITY-DISPOSITION.md`
(Authority: figurativelycthulhu, 2026-11-06); promoted from candidate
CAND-0107.

Authority adoption (disposition, verbatim intent): Execution Memory,
Provider Memory, and Memory Boundary as distinct architectural concerns
within a single memory concept.

## Context

Chorais contains one memory concept implemented as two architectural
layers. The runtime layer ("Execution Memory") holds execution-private
working state: an execution-private buffer (`ExecutionContext.memory_state`)
and a governed, process-resident scope store (`DefaultMemoryAdapter` over
`InMemoryBackend`, scope vocabulary `short_term / long_term / persona /
session`), wired independently at bootstrap. The persistence layer
("Provider Memory") holds substrate-backed records behind a uniform
context-free protocol (`MemoryBackend.write(entry)` /
`retrieve(query, *, top_k, filters)`), resolved through the registry and
configured via provider declarations (SQLite / Redis / Qdrant, all
validated through registration, admission, configuration consumption,
execution, and observation).

The two layers are import-isolated at package level
(`chorais/runtime/` vs `chorais/memory/`; one-way dependency
runtime → memory, exception-types only in reverse). No architectural
record currently formalises this separation. The connection between the
layers is partial and broken at key hops (blocked provider write, stubbed
persistent queue, transient-only retrieval merge), and no component owns
the boundary between them.

## Problem Statement

Without a formalised separation decision, successive memory work units
cannot name which family a change governs; execution concerns continue to
drift across the persistence boundary (a legacy context-carrying adapter
ABC and execution-context-receiving bridge functions live inside the
provider package); and the platform cannot state — as an architectural
record rather than an assessment finding — that execution memory is
private, provider memory is shareable, and the boundary between them is a
first-class surface.

## Decision Drivers

1. The two layers have genuinely different lifetimes (execution/process vs
   substrate), governance models (per-scope enforcer vs declaration-level
   admission), identity models, and consumers (stage executor/predicates
   vs persona/scena paths) — merging would collapse a real two-step
   isolation gradient.
2. The layers are already deliberately bridged in code (writeback /
   retrieval with rule gating and declaration-config consumption) — strict
   separation would discard validated machinery.
3. Provider backends are uniform, validated, and context-free; no evidence
   supports execution-aware providers.
4. Cross-execution memory exchange must be possible (shared substrates are
   validated) but must be mediated, not ambient.
5. Downstream work (composition/sharing, lifecycle, operational behaviour)
   needs an authoritative statement of which family it is changing.

## Options Considered

1. **Adopt the two-layer separation as an architectural record** — name
   Execution Memory and Provider Memory as distinct concerns of one memory
   concept, assign ownership, and record the prohibitions each imposes on
   the other.
2. **Merge into a single memory system** — one contract, one owner.
3. **Strict separation (no relationship)** — two independent systems with
   no sanctioned bridge.

## Decision

**Adopt Option 1.** Chorais memory is one concept implemented as two
architectural layers:

- **Execution Memory** — runtime-owned: execution-private buffer, governed
  scope store, adapter, governance enforcer. Private, execution-bound,
  non-shareable. An execution shall not directly access, attach to, mount,
  consume, or mutate the execution memory of another execution.
- **Provider Memory** — persistence-owned, registry-participating,
  declaration-configured, context-free. The authorised cross-execution
  sharing surface.
- **The boundary between them** is a first-class architectural surface
  (promotion, persistence, restoration, attribution, identity carriage,
  translation) owned by neither layer.

Execution Memory shall not become a memory provider, participate in
provider negotiation, or depend on registry selection; it may persist
through provider memory. Provider memory remains context-free:
`ExecutionContext` and runtime handles are not provider concerns.

## Consequences

- **Benefits:** an authoritative vocabulary for all successor memory work;
  the isolation gradient (execution-private → process-resident →
  substrate-persistent) becomes governable; provider context-freedom
  becomes enforceable by review rather than by convention; cross-execution
  exchange acquires a single lawful route.
- **Costs / trade-offs:** the legacy context-carrying adapter ABC and the
  embedded bridge functions in the provider package are formally declared
  invalid, creating a documented retirement obligation (protocol changes
  remain implementation scope elsewhere); the boundary becomes a surface
  that must actually be built and owned, not merely described.
- **Risks:** teams may treat "separation" as licence to starve provider
  memory of legitimate runtime integration; mitigated by the boundary ADR
  (CAND-0110) which defines the sanctioned connection.

## Risks

- Ambiguity in edge cases (e.g. execution-persistence facilities that use
  provider substrates) — resolved by the substrate-vs-participation
  distinction recorded in the registry-boundary findings and CAND-0110.
- Existing code violates the adopted separation in two known places; until
  repaired, the ADR documents debt rather than reality in exactly those
  places.

## Alternatives Rejected

- **Merge (Option 2):** rejected on evidence — different lifetimes,
  governance, identity models, and consumers; merging collapses the
  two-step isolation gradient that protects deterministic runs from
  concurrent substrate mutation.
- **Strict separation (Option 3):** rejected on evidence — the bridge is
  intentional, partially working, and provider-validated in its working
  hops; total separation discards validated machinery and forecloses
  persistence for governed execution memory.

## Follow-On Considerations

- CAND-0108 (Execution Memory contract) and CAND-0109 (Provider Memory
  contract) operationalise each layer's membership and prohibitions.
- CAND-0110 (Memory Boundary Layer) creates the owned connection.
- Protocol/bridge repairs remain implementation scope for the operational
  memory work unit; this ADR constrains, but does not perform, them.
