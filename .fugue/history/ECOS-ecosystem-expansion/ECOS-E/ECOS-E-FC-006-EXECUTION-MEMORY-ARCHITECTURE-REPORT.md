# ECOS-E-FC-006 — Execution Memory Architecture Report

**Work Unit:** ECOS-E-FC-006 — Execution Memory and Persistence Boundary Architecture
**Assessment Area:** F6-1 Execution Memory Architecture
**Tranche:** ECOS-E
**Classification:** Architecture Assessment — recommendations only; ADR disposition reserved to authority
**Authority:** figurativelycthulhu

Consumes (normative): APS-MEM-001 (AP-1…AP-10; constraints C-1…C-6) ·
FC-005 Execution Memory / Boundary / Ownership / Duplication / Bridge
reports + Addendum A1 · E:8B Topology Recommendations (R-1…R-6) ·
direct code evidence cited below.

---

## F6-1 Question

Should the current runtime memory model formally become
**ExecutionMemoryAdapter** — and if so, what is the canonical Execution
Memory contract, what belongs inside it, and what must remain outside it?

## What Exists Today (verified)

Family A is production-wired and import-isolated
(`chorais/runtime/`, per FC-005 Addendum A1):

| Component | File / location | Role |
|---|---|---|
| `MemoryBackendProtocol` | `chorais/runtime/memory_adapter.py` L37 | Local protocol: `write(scope, entry, *, context: PersonaRuntimeContext)` |
| `MemoryAdapterProtocol` | same file L54 | Adapter protocol: scope-keyed ops returning typed results (`MemoryReadResult`…`MemoryDeleteResult`, L12–35) |
| `InMemoryBackend` | same file L69 | Scope-keyed store, fixed vocabulary `short_term / long_term / persona / session` |
| `DefaultMemoryAdapter` | same file L117 | Governance-enforcing adapter |
| `DefaultMemoryGovernanceEnforcer` | `chorais/runtime/memory_governance.py` | Per-scope policy: allow/deny, retention, rate limits, sensitive-data blocking |
| `DefaultStageExecutor` | `chorais/runtime/stage_executor.py` | Consumes adapter via Chord stage bindings (`_invoke_memory_adapter` L871+) |
| `ExecutionContext.memory_state` | `chorais/runtime/context.py` L475 | Execution-private buffer (persona/scena path); deep-copied with context L547 |
| `PersonaRuntimeContext` | runtime | Carries `memory_bindings` + `governanceMetadata`; carries `correlation_id` |

Bootstrap wiring: `chord/bootstrap/run_chord.py` L666–674 constructs
`InMemoryBackend → DefaultMemoryAdapter → DefaultStageExecutor`
independently of the provider family.

## Assessment Against APS-MEM-001

**Should the model formally become ExecutionMemoryAdapter? — Yes.**
The evidence supports formalising what already exists rather than
inventing a new architecture:

1. **AP-2 (adopted authority position)** already names the membership:
   ExecutionContext, PersonaRuntimeContext, DefaultMemoryAdapter,
   DefaultStageExecutor, InMemoryBackend, Memory Scopes. The code reality
   matches the adopted position exactly — formalisation is a naming and
   contract act, not a restructuring act.
2. **The contract already exists in code.** `MemoryAdapterProtocol` /
   `MemoryBackendProtocol` in `runtime/memory_adapter.py` are the de-facto
   canonical contracts; they are scope-keyed, governance-first, and
   context-carrying (`PersonaRuntimeContext` as a keyword-only parameter).
3. **Location is already correct** (Addendum A1): Family A is fully
   self-contained in `chorais/runtime/` with zero imports from
   `chorais.memory`. No movement is required.
4. **The context-carrying signature is legitimate here.** AP-6 makes
   *Provider Memory* context-free; Execution Memory is a *runtime* concern
   (AP-2) and consumes `PersonaRuntimeContext` for **governance validation
   only** — the context is an enforcement input, never stored payload
   (Execution Memory Report: "no execution identity in the stored
   payload"). This is consistent with the adopted position.

## Recommended Canonical Execution Memory Contract (advisory — ADR-006B content)

**Name:** the family is **Execution Memory**; its adapter surface is
**ExecutionMemoryAdapter** (the existing `DefaultMemoryAdapter` is its
first implementation; the formal name is a contract label, not a
mandatory rename).

**Inside the contract:**

| Concern | Basis |
|---|---|
| Scope-keyed operations (`read / write / search / delete`) over a fixed scope vocabulary | Existing `MemoryAdapterProtocol` |
| Governance validation as a mandatory pre-operation step | `DefaultMemoryGovernanceEnforcer`; per-scope policy from `capability_profile.memory_scopes` + `governanceMetadata` |
| Execution-private buffer surface (`memory_state`) with execution-owned lifecycle | context.py L475/L547; Ownership Report |
| Runtime-resident storage (currently `InMemoryBackend`; AP-10 permits future persistent execution stores) | AP-2, AP-10 |
| Context-carriage for governance (never persistence) | AP-2; C-4 applies to providers, not execution memory |

**Outside the contract (prohibited by adopted constraints):**

| Concern | Prohibition | Basis |
|---|---|---|
| Registry negotiation / selection participation | Execution Memory shall not become a Memory Provider | C-5, AP-9 |
| Provider protocol implementation | Not a `MemoryBackend` | AP-9 |
| Cross-execution sharing surfaces | Execution Memory is private | C-1, AP-4 (CM-1) |
| Sharing / namespace policy definition | Consumer: E:8C | Commission non-scope |
| Retention / lifecycle / hibernation policy definition | Consumer: E:8D | Commission non-scope |

## Findings Requiring Architectural Attention (recorded, not repaired)

1. **Name collision across families (E:8B R-6, A1 wrinkle 3).** Two
   different classes named `InMemoryBackend` exist: the Family A
   scope-keyed store (`runtime/memory_adapter.py` L69) and the Family B
   context-free provider (`memory/backends/in_memory.py`). Two different
   concepts named `MemoryAdapter` likewise. The canonical contract should
   **name the families explicitly** (Execution Memory vs Provider Memory
   vocabulary) so successors govern the right family; conflation was the
   root of the F-8A-1 drift (INV-8B-1 verdict: Historical Drift).
2. **The stage-executor scope store is process-global and execution-blind
   internally** (one `InMemoryBackend` instance serves all executions,
   partitioned by purpose scope). This is compatible with AP-2 (runtime
   working memory) but is the layer where any future execution-scoped
   isolation (E:8B R-1) would land. Recorded for ADR-006B consequences.
3. **The persona/scena buffer is a second, separate Execution Memory
   surface** with a different shape (plain dicts, no entry id, no
   identity) from the scope store. Both are Execution Memory under AP-2;
   their shape divergence is the payload-shape drift recorded in FC-005
   and is E:8E repair scope, not FC-006 implementation scope.

## Determination (advisory)

The current runtime model should **formally become
ExecutionMemoryAdapter**: an Execution Memory family with a canonical,
scope-keyed, governance-first, context-validating (never context-persisting)
contract, resident in `chorais/runtime/`, owning the buffer and scope
store, and excluded from registry negotiation and provider protocols by
adopted constraints C-1/C-5/AP-9. Formalisation requires **no code
movement** — it requires an ADR (ADR-006B) adopting the contract, naming
the family, and recording the prohibitions.

## Acceptance Matrix Coverage

| ID | Requirement | Status |
|---|---|---|
| ARC-1 | Execution architecture assessed | ✅ This report |

**Contract state unchanged:** no implementation authority exercised; no
protocol, runtime-wiring, or code modifications; ADR disposition remains
an authority act.
