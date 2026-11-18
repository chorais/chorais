ADR-0108
Execution Memory Contract (ExecutionMemoryAdapter)

Status: Ratified
 Date: 2026-11-06
 Category: Memory Architecture
 Depends On: ADR-0107
 Blocks: None
 Source Candidate: .fugue/work/adr-candidates/CAND-0108-execution-memory-contract.md
 Ratification: FC-006 Authority Disposition (figurativelycthulhu, 2026-11-06)

Evidence basis (by reference):
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-APS-MEM-001-MEMORY-AUTHORITY-POSITION-STATEMENT.md` (AP-2, AP-4, AP-9, AP-10)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-FC-006-EXECUTION-MEMORY-ARCHITECTURE-REPORT.md`
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-FC-005-EXECUTION-MEMORY-REPORT.md`
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-FC-005-MEMORY-BOUNDARY-REPORT-ADDENDUM-A1-LOCATION-DISPOSITION.md`
    - Code evidence: `chorais/runtime/memory_adapter.py` (protocols L12–69, adapter L117), `chorais/runtime/context.py` (L475, L547), `chord/bootstrap/run_chord.py` (L666–674)
The listed references constitute the evidence basis.

## Status

Ratified (Active).

Ratified by authority disposition recorded in
`.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-FC-006-AUTHORITY-DISPOSITION.md`
(Authority: figurativelycthulhu, 2026-11-06); promoted from candidate
CAND-0108.

Authority adoption (disposition, verbatim intent): ExecutionMemoryAdapter
adopted as the canonical execution-memory contract. Execution Memory
remains: Runtime-Owned, Governance-First, Execution-Bound, Private.

## Context

The runtime memory family already exists as working, production-wired
code: a governance-enforcing adapter (`DefaultMemoryAdapter`) over a
scope-keyed store (`InMemoryBackend`, vocabulary `short_term /
long_term / persona / session`), local protocols
(`MemoryBackendProtocol` / `MemoryAdapterProtocol`, scope-keyed
operations returning typed results), a per-scope governance enforcer,
an execution-private buffer (`ExecutionContext.memory_state`, deep-copied
with the context), and stage-executor consumption via Chord-declared
bindings. Bootstrap wiring constructs the stack independently of the
provider family. The family is fully self-contained in `chorais/runtime/`
with zero imports from the provider package.

No architectural record defines the family's canonical contract, its
membership, or what is excluded from it. Two different classes named
`InMemoryBackend` and two different concepts named `MemoryAdapter` exist
across the two families, and a historical conflation of the families was
the root cause of a recorded protocol-mismatch defect.

## Problem Statement

The Execution Memory family has no canonical contract. Without one,
successor work cannot determine which surface is authoritative, which
concerns belong inside the family, and which are prohibited; the naming
collision across families persists; and the family's legitimate
context-carrying (for governance) risks being confused with the
provider family's prohibited context-carrying (for persistence).

## Decision Drivers

1. The runtime layer is adopted authority position: Execution Memory is a
   runtime concern owned by the runtime subsystem (buffer, scope store,
   adapter, enforcer, execution contexts, memory scopes).
2. Execution memory must remain private: no cross-execution access,
   mutation, or mounting of another execution's memory surface.
3. The family consumes `PersonaRuntimeContext` for governance validation
   only — an enforcement input, never stored payload.
4. The family must never become a memory provider, participate in
   provider negotiation, or depend on registry selection.
5. The family may persist through provider memory and may gain future
   persistent facilities (snapshots, recovery, hibernation) that remain
   execution-memory facilities regardless of the storage they use.

## Options Considered

1. **Formalise the existing model as the canonical ExecutionMemoryAdapter
   contract** — adopt the existing protocols and membership as the
   contract; record inclusions, exclusions, and naming.
2. **Redesign a new execution memory architecture** — new protocols,
   new scope model.
3. **Leave the contract informal** — continue with de-facto code reality.

## Decision

**Adopt Option 1.** The canonical Execution Memory contract is:

- **Surface:** scope-keyed operations (`read / write / search / delete`)
  over the fixed scope vocabulary, returning typed results.
- **Governance-first:** every operation passes per-scope governance
  validation (allow/deny, retention flags, rate limits, sensitive-data
  blocking) driven by declared scope policy before any state change.
- **Context-validating, never context-persisting:** `PersonaRuntimeContext`
  is a lawful parameter of execution-memory operations as a governance
  input; no execution context is stored in memory payloads.
- **Membership:** execution-private buffer; governed scope store; adapter;
  governance enforcer; stage-executor and predicate-evaluator consumption;
  bootstrap wiring.
- **Exclusions (prohibited):** registry participation; provider protocol
  implementation; cross-execution sharing surfaces; sharing/namespace
  policy definition (separate concern); retention/hibernation policy
  definition (separate concern).
- **Naming:** the family is "Execution Memory"; its adapter surface is
  "ExecutionMemoryAdapter". Implementations should carry family-explicit
  names to end the `InMemoryBackend` / `MemoryAdapter` collision with the
  provider family.

No code movement is required to adopt this contract: the location
(`chorais/runtime/`) and the protocols already match.

## Consequences

- **Benefits:** an authoritative contract for all runtime memory work;
  governance-first semantics become reviewable; the family collision
  (root cause of a recorded defect) is resolved at the vocabulary level;
  future persistent execution facilities have a defined home.
- **Costs / trade-offs:** renaming implementations touches identifiers
  across runtime code and tests (a bounded, mechanical change deferred to
  implementation scope); the process-global internals of the current scope
  store remain execution-blind, so any future execution-scoped isolation
  is additional work inside this contract, not covered by it.
- **Risks:** contract adoption without the boundary ADR could invite
  ad-hoc persistence paths; mitigated by requiring persistence to traverse
  the boundary layer.

## Risks

- Scope vocabulary is fixed today; new scopes require a governance-model
  extension, which this ADR deliberately does not define.
- The buffer and scope store have divergent payload shapes; the contract
  covers both as Execution Memory surfaces but defers shape convergence to
  the recorded repair scope.

## Alternatives Rejected

- **Redesign (Option 2):** rejected — the existing model is
  production-wired, governance-complete, and matches the adopted
  authority position exactly; redesign would discard validated machinery
  for no evidenced benefit.
- **Informal contract (Option 3):** rejected — the recorded defect history
  demonstrates that an unnamed family conflates with the provider family;
  informality is the root cause, not a neutral state.

## Follow-On Considerations

- Implementation-scope rename of colliding class names (family-explicit
  vocabulary).
- Execution-scoped isolation inside the scope store is a downstream model
  decision (composition/sharing work unit).
- Persistent execution facilities build on this contract and on the
  boundary layer (CAND-0110) with identity carriage (CAND-0111).
