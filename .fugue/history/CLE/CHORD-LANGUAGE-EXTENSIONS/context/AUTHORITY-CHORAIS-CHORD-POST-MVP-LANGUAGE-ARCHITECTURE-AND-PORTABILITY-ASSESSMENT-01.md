# AUTHORITY-CHORAIS-CHORD-POST-MVP-LANGUAGE-ARCHITECTURE-AND-PORTABILITY-ASSESSMENT-01

Authority: figurativelycthulhu
Executor: Zed
Classification: Architectural investigation and strategic direction
Status: Commissioned for assessment only
Implementation authority: NONE
Programme context: Post-MVP, post-WS-LE, beyond existing RC scope

---

## 1. Purpose

Following completion of the recent MVP Language Evolution (WS-LE) workstreams, undertake a bounded architectural assessment of Chord's evolution from a predominantly declarative orchestration language into a standalone, compilable, portable and potentially distributed agent-native programming language.

The objective is to establish a technically grounded direction of travel without authorising implementation, changing existing language semantics or reopening completed MVP workstreams.

The assessment must distinguish:

- Capabilities already supported by Chord.
- Capabilities partially represented but not executable.
- Capabilities requiring language extensions.
- Capabilities requiring compiler, IR or runtime changes.
- Capabilities better implemented through Chorais, Registry, Sutarti, NATOS or plugins.

Existing implementation truth takes precedence over architectural aspiration.

---

## 2. Assessment scope

### A. Conventional programming capabilities

Assess the feasibility, syntax, semantics and runtime requirements for:

| Area | Required investigation |
| --- | --- |
| Functions | Parameters, return values, recursion, scope, invocation |
| Multiple returns | Positional and named returns, destructuring, atomic publication |
| Errors | Typed errors, propagation, recovery, indeterminate outcomes |
| Structures | Structs, records, typed fields, construction and mutation |
| Objects | Identity, encapsulation, methods and lifecycle |
| Arrays | Construction, indexing, slicing, iteration and mutation |
| Maps | Construction, lookup, insertion, deletion and iteration |
| Collections | Collection operations, transformations and comprehensions |
| Types | Primitive types, user-defined types, inference and validation |
| Modules | Namespaces, imports, exports, visibility and dependencies |
| Files | Multi-file parsing, symbol resolution, linking and compilation |
| State | Declaration-before-use, lexical scope, mutability and persistence |

Explicitly assess Pascal-inspired declaration discipline, Go-inspired multiple returns and a stronger statically checked error model.

Determine whether objects and classes are actually necessary or whether structs, modules, functions and interfaces provide a cleaner computational core.

Do not assume any proposed syntax is already supported.

### B. Module and compilation architecture

Investigate:

- `module`, `import`, `require` and equivalent constructs.
- Multi-file Chord projects.
- Module dependency graphs.
- Cyclic dependencies.
- Separate compilation.
- Public and private symbols.
- Module versioning and compatibility.
- Package and library distribution.
- Parser and AST implications.
- Canonical IR and EffectiveIR compatibility.
- Multi-module linking and executable entry points.

Determine whether Chord's existing parser, AST and IR architecture can accommodate these capabilities without fundamental reconstruction.

### C. Portable execution and compilation

Assess the feasibility of:

- Existing Python lowering.
- Go lowering and native compilation.
- Rust lowering and native compilation.
- .NET lowering.
- WebAssembly.
- Standalone executable packaging.
- Eventual direct native machine-code compilation.

Identify which Chord semantics must become independent of Python.

Investigate whether a minimal portable Chord execution kernel can be separated from the broader Chorais platform.

Distinguish standalone deployment from complete runtime independence.

No alternative backend implementation is authorised.

---

## 3. Mesh and fabric language evolution

Assess future language primitives and operations for distributed computation and agentic execution.

Candidate concepts include:

- mesh
- fabric
- across
- dispatch
- gather
- quorum
- replicate
- reconcile

These are exploratory candidates, not approved syntax.

The assessment must determine:

- Whether mesh and fabric represent different abstractions.
- Whether either requires a first-class language construct.
- Whether existing parallel, about, using and Registry mechanisms can express the required behaviour.
- Whether functions, modules, personas, scenas and clusters can share a common executable-capability abstraction.
- How ordinary computation could execute across nodes.
- How distributed state, errors and partial completion would behave.
- Which capabilities belong in Chord versus the distributed runtime.

Standing constraint: No mesh or fabric language implementation is authorised before the relevant ECOS, DX and GOV architectural foundations are established.

---

## 4. NATOS and heterogeneous runtime interoperability

Investigate whether existing NATOS contracts could support interoperable execution across:

- Python-hosted Chord.
- Go-compiled Chord.
- Rust-compiled Chord.
- Future native Chord executables.
- External framework adapters.

Assess:

- Portable invocation envelopes.
- Typed arguments and multiple return values.
- Typed error envelopes.
- Execution and participant identity.
- Programme and module provenance.
- Runtime capability manifests.
- Cross-runtime replay.
- Portable checkpoints.
- Remote invocation and cancellation.
- Governance and authority propagation.

Verify NATOS' existing authoritative definition before proposing extensions.

Explicitly distinguish:

- Cross-runtime invocation.
- Cross-runtime deterministic replay.
- Cross-runtime checkpoint migration.

These must not be treated as equivalent capabilities.

---

## 5. Restart, replay and language-level correctness

Determine whether stronger language discipline could improve Chord's restart and replay guarantees.

Investigate:

- Declaration-before-use.
- Explicit variable lifetime.
- Typed and serialisable execution state.
- Pure versus effectful functions.
- Explicit mutation.
- Stable module and function identities.
- Deterministic computational semantics.
- External-effect recording.
- Safe checkpoint boundaries.
- Idempotency and indeterminate execution outcomes.
- Atomic publication of multiple returns.

Evaluate whether a language-level effect model is justified.

The assessment must not equate repeatability with deterministic re-execution of external effects.

Identify what the compiler can guarantee, what the runtime must enforce and what remains dependent on external systems.

---

## 6. Ecosystem and competitor interoperability

Assess how a standalone Chord language could interact with external execution frameworks through the existing plugin architecture.

Reference candidates:

- LangGraph.
- CrewAI.
- Microsoft Agent Framework.
- Google ADK.
- Letta.
- Graphiti.
- MCP and A2A-compatible systems.

Determine whether Chord programmes could:

- Invoke foreign executable capabilities.
- Expose compiled Chord functions as capabilities.
- Participate in heterogeneous clusters.
- Execute without a full Chorais installation.
- Retain Chorais governance and attribution guarantees.

Distinguish capability adapters, execution adapters and subsystem adapters.

Do not propose recreating functionality already available through suitable interoperable components without justification.

---

## 7. Required deliverables

Produce a concise assessment package.

| Deliverable | Required content |
| --- | --- |
| D1: Current Language Baseline | Verified grammar, AST, IR, runtime and WS-LE capability inventory |
| D2: Language Gap Matrix | Existing, partial, absent and proposed capabilities |
| D3: Standalone Architecture Options | Hosted, embedded, portable and native execution alternatives |
| D4: Computational Language Proposal | Functions, returns, errors, types, structs, objects, collections and modules |
| D5: Mesh/Fabric Assessment | Candidate primitives, distributed operations and runtime boundaries |
| D6: NATOS and Backend Portability | Cross-runtime interoperability, envelopes and semantic conformance |
| D7: Restart and Replay Assessment | Declaration discipline, state, effects and checkpoint implications |
| D8: Strategic Roadmap | Recommended phases, dependencies, risks and decision gates |

D8 must recommend a minimal viable computational core and distinguish essential capabilities from desirable future language features.

---

## 8. Acceptance criteria

The commission is complete only when:

- AC-01: Existing Chord capabilities are verified against production code, grammar, AST, IR, tests and completed WS-LE evidence.
- AC-02: Every proposed language capability is classified as existing, partial, absent or requiring investigation.
- AC-03: Functions, multiple returns, typed errors, structs, objects, arrays, maps and modules receive explicit feasibility dispositions.
- AC-04: Multi-file loading, parsing, dependency resolution and compilation requirements are documented.
- AC-05: Python-specific runtime and lowering assumptions are identified.
- AC-06: At least three standalone compilation architectures are compared.
- AC-07: Mesh and fabric primitives are assessed against existing Chord constructs to prevent semantic duplication.
- AC-08: NATOS interoperability is assessed against existing authoritative contracts, with proposed extensions clearly separated.
- AC-09: Restart, replay and distributed failure guarantees are distinguished and evaluated.
- AC-10: Proposed language evolution does not silently invalidate existing Chord, scena, cluster or governance semantics.
- AC-11: A phased roadmap identifies dependencies on ECOS, DX, GOV and future distributed infrastructure.
- AC-12: Every recommendation identifies its evidence, architectural consequences, implementation complexity and unresolved decisions.
- AC-13: The assessment identifies what can be implemented incrementally through Python lowering before alternative backends are introduced.
- AC-14: No implementation, grammar mutation, parser regeneration or protected artefact modification occurs.

---

## 9. Required architectural recommendations

Zed must conclude with explicit recommendations concerning:

- AD-01: Should Chord become independently executable?
- AD-02: Should Chord adopt a small conventional computational core?
- AD-03: Should declaration-before-use and explicit typing become language principles?
- AD-04: Should functions support multiple named returns and statically checked typed errors?
- AD-05: Should Chord adopt modules and separate compilation?
- AD-06: Should a canonical, backend-independent IR become the compilation authority?
- AD-07: Should Python remain the reference execution backend?
- AD-08: Should Go or Rust be the first alternative compilation backend?
- AD-09: Should NATOS become a common cross-runtime execution envelope?
- AD-10: Should mesh and fabric remain runtime capabilities until explicit language requirements are demonstrated?
- AD-11: Should Chord distinguish pure computation from effectful operations?
- AD-12: What is the smallest credible path from today's Chord to a standalone, portable agent-native language?

For each determination, provide:

- Recommended position.
- Supporting implementation evidence.
- Alternatives considered.
- Risks and dependencies.
- Confidence level.
- Proposed decision timing.

These are recommendations for future ratification, not decisions delegated to the executor.

---

## 10. Authority constraints

This commission is read-only and non-implementing.

Zed shall not:

- Amend Chord grammar or normative specifications.
- Change AST, IR or runtime implementations.
- Introduce new language keywords.
- Begin Go, Rust or native compilation work.
- Modify NATOS contracts.
- Reopen completed MVP or WS-LE workstreams.
- Create new programme commitments without subsequent authority.

Existing ratified architectural decisions remain authoritative.

Any conflict must be recorded and referred for disposition rather than silently overridden.

---

## 11. Final assessment requirement

The final recommendation must answer one overarching question:

Can Chord evolve from a declarative Chorais orchestration language into a standalone, statically analysable, portable and eventually distributed agent-native programming language, while preserving its existing execution, governance, restart and replay semantics?

The answer must distinguish:

- Technically feasible.
- Architecturally desirable.
- Compatible with existing implementation.
- Worth implementing.
- Appropriate implementation sequence.

These are separate judgements.

The preferred outcome is not a predetermined endorsement of Chord becoming a general-purpose language.

It is an evidence-based architectural direction that preserves Chord's distinctive strengths while identifying the minimum extensions needed for independent computation and execution.

---

## Authority disposition

APPROVED FOR ARCHITECTURAL ASSESSMENT ONLY

No implementation authority is conveyed.

Signed: figurativelycthulhu
Authority: CHORAIS / CHORD

---

## Drafting rationale (Authority)

I've deliberately kept this as a strategic assessment rather than a premature Chord 2.0 implementation commission.

The important additions are the explicit computational-language gap analysis, backend-independent compilation, NATOS interoperability, and language-level restart/replay semantics.

The twelve architectural determinations give Zed a concrete decision framework without allowing the investigation to become an open-ended language redesign.

Most importantly, it preserves our existing programme sequence while giving us a baseline against which future RC, DX, GOV and post-MVP language decisions can be assessed.

---

End of Authority Instrument.

AUTHORITY-CHORAIS-CHORD-POST-MVP-LANGUAGE-ARCHITECTURE-AND-PORTABILITY-ASSESSMENT-01
