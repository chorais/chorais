# AUTHORITY-CHORD-FUTURE-LANGUAGE-EVOLUTION-C1-PROVENANCE-AND-COMMUNICATION-SEMANTICS-CLARIFICATION-01

Recorded verbatim per clarification §12 (Direction to Zed). Recording note: in this instrument the Authority's use of "our conversation / our discussion" refers to the discussion between the Authority (figurativelycthulhu) and Copilot — the "subsequent Authority discussion" of Source C. Recorded by Zed (FM-M7 Fugue-Fast), 2026-12-22.

---

AUTHORITY CLARIFICATION: CHORD LANGUAGE EVOLUTION
Resolution of D8 §3, C-1: Source Provenance and Communication Semantics

Reference: AUTHORITY-CHORD-FUTURE-LANGUAGE-EVOLUTION-COMMISSION-01
Executor: Zed
Authority: figurativelycthulhu
Disposition: C-1 provenance ambiguity resolved at the Authority level, subject to Zed recording the clarification.
Implementation authority: None granted.

Zed's finding is correct. The original language-evolution transcript does not contain several architectural concepts that emerged during our subsequent discussion.

However, these are not contradictions between the sources. They represent three successive stages of architectural development.

The distinction matters because the later proposals should not be retroactively attributed to the earlier transcript.

## 1. The three sources and their respective authority

| Source | Primary contribution | Architectural status |
|---|---|---|
| A. Original language-evolution transcript | Computational language, distributed Mesh, portable compilation, typed errors, NATOS interoperability | Original architectural exploration |
| B. Zed's initial post-MVP assessment | Implementation feasibility, existing architecture, portability gaps and phased delivery | Evidence-based technical assessment |
| C. Our subsequent conversation | Durable execution memory, internal callbacks, external events/signals/hooks, static capability extraction and host admission | Subsequent Authority design direction |

These sources should be treated as complementary, but not interchangeable.

### Source A: Original language-evolution transcript

The original discussion established the ambition to evolve Chord beyond a declarative orchestration DSL.

Its principal proposals included:

- A small, statically analysable computational core.
- Functions, modules, types and explicit effects.
- Multiple named returns and typed errors.
- Portable compilation through a canonical IR.
- Python, Go, Rust and potentially native execution backends.
- NATOS as a common cross-runtime envelope.
- Distributed Mesh semantics.
- Registry-backed capability discovery.
- Sutarti-based communication.
- Explicit execution identity and attribution.

It also explored seven distributed primitives:

mesh, across, dispatch, gather, quorum, replicate, reconcile.

The original transcript did not establish callback, event, signal or hook as the external communication model we subsequently developed.

Its discussion of signals concerned nonfatal execution diagnostics.

That distinction must be preserved.

### Source B: Zed's initial technical assessment

The initial assessment evaluated what could realistically be implemented.

Its twelve determinations supported:

- An independently executable Chord kernel.
- A deliberately small computational language.
- Explicit types and declaration discipline.
- Multiple named returns and typed errors.
- Modules and separate compilation.
- Backend-independent execution representation.
- Python as reference backend.
- Go as the preferred first alternative.
- NATOS consolidation.
- Runtime-first Mesh/Fabric development.
- Pure/effectful distinctions.
- Incremental implementation.

Zed also identified concrete limitations:

- No arithmetic operators.
- Python-specific expression representation.
- NATOS v1/v2 incompatibility.
- In-memory execution journalling.
- No operational multi-node transport.
- Existing blueprint compatibility failures.

This report established feasibility and constraints. It did not define the later event, signal, hook or callback architecture.

### Source C: Subsequent Authority discussion

Our conversation introduced a more specific architectural model.

It began with your observation that Chord's developing execution-memory model should preserve accepted outputs durably.

We then progressively established:

- Accepted outputs should be immutable execution facts.
- Restart should reuse accepted results.
- Events, signals and hooks should not inherit unconditional durability guarantees.
- External communication should be asynchronous.
- Events and signals should not synchronously call back into their originating execution.
- Hooks should respond only to externally originating communications.
- Internal callbacks should be distinct from external hooks.
- function and callback should be considered distinct language constructs.
- Lowering should expose the programme's internal and external communication requirements.
- Host capability support should be checked before execution admission.

These are subsequent architectural proposals, not recovered content from the original transcript.

This resolves the provenance aspect of C-1.

## 2. The five communication and computation primitives

I recommend recording the following as the authoritative proposed semantic distinction.

| Primitive | Purpose | Direction | Durability |
|---|---|---|---|
| function | Reusable typed computation | Internal | Governed by execution/effect contract |
| callback | Declared internal continuation | Internal | Accepted continuation effects participate in durable execution |
| event | Announces an occurrence | External outbound | Host-policy dependent |
| signal | Communicates intent or requests action | External outbound | Host-policy dependent |
| hook | Receives external communications | External inbound | Delivery host-governed; admitted execution durable |

The most important distinction is between internal execution continuation and external communication.

These must not become interchangeable mechanisms.

## 3. Events: External occurrence announcements

An event communicates that something happened.

Examples include:

- A Scena completed an operation.
- An Assembly produced an accepted output.
- A capability became available.
- A participant published a result.
- An external resource changed.

An event is not a function call.

It does not provide an implicit return channel to its sender.

### Proposed semantic contract

- EV-1: Events represent externally communicable occurrences.
- EV-2: Event emission is asynchronous.
- EV-3: Emission does not imply delivery.
- EV-4: Delivery does not imply recipient admission.
- EV-5: Event ordering, retention, redelivery and persistence depend on host policy.
- EV-6: An event cannot directly invoke an internal callback belonging to its originating execution.
- EV-7: Events may carry correlation and provenance identifiers without granting execution authority.

### Important durability distinction

An event may describe a durable fact without itself being durably delivered.

For example:

- A Scena completes an operation and commits an accepted result.
- It then emits an event announcing completion.
- The accepted result remains durable.
- The event's delivery depends on host policy.

The durability of the underlying execution fact must not be confused with the durability of its announcement.

## 4. Signals: External requests and control intent

This is the most important terminology ambiguity identified by Zed.

In the original transcript, signals were discussed as nonfatal execution diagnostics.

In our later discussion, signals acquired a different proposed meaning:

> A signal is an asynchronous communication expressing intent or requesting an action from another execution context.

Examples include:

- Request another Scena to begin work.
- Ask an Assembly to evaluate a proposal.
- Request cancellation of externally owned work.
- Notify a coordinator that attention is required.

A signal does not itself authorise the requested action.

The recipient must evaluate it through its own admission and governance contracts.

### Proposed semantic contract

- SIG-1: Signals express external intent, not completed facts.
- SIG-2: Signals are asynchronous and one-way.
- SIG-3: Signals cannot directly modify another execution's internal state.
- SIG-4: Signals cannot directly invoke an internal callback.
- SIG-5: Signals require independent recipient admission.
- SIG-6: Delivery and persistence are host-policy responsibilities.
- SIG-7: Correlation does not grant continuation authority.
- SIG-8: Signals requesting cancellation, resumption or other lifecycle changes require explicit recipient-side authority.

### Resolution of the terminology conflict

I agree with Zed's proposed ND-3 resolution.

| Concept | Terminology |
|---|---|
| External asynchronous request or intent | signal |
| Nonfatal execution diagnostic | Execution notice |
| Lattice's existing domain-specific Signals | Lattice Signals, unchanged |

This is a clean separation.

Execution notices should not become a second meaning of the Chord signal keyword.

## 5. Hooks: External admission boundaries

Our conversation established a particularly strict interpretation of hooks.

A hook is an externally triggered, governed entry point into a Scena or Assembly.

It is not an ordinary callback.

It is not a general-purpose event handler operating inside an arbitrary execution.

It should not receive communications originating from its own owning execution boundary.

### Proposed semantic contract

- HOOK-1: Hooks receive externally originating events or signals.
- HOOK-2: Hooks belong to an identifiable Scena, Assembly or other explicitly governed execution boundary.
- HOOK-3: Hooks declare the communication types and payload schemas they accept.
- HOOK-4: Hooks independently validate incoming communications.
- HOOK-5: Hooks require governance admission before initiating execution.
- HOOK-6: A hook cannot directly mutate arbitrary execution state.
- HOOK-7: A hook cannot be invoked as an ordinary local function.
- HOOK-8: Accepted hook-triggered execution receives an attributable execution identity.
- HOOK-9: Accepted outputs produced by that execution participate in the durable execution contract.
- HOOK-10: Hook delivery and retention remain host-policy responsibilities.

### One necessary qualification

A hook may receive a communication from another execution belonging to the same Scena or Assembly deployment, provided the communication originates outside the hook's owning execution boundary.

The boundary should be defined by execution ownership, not merely by process, machine or organisational location.

Otherwise, the external-origin rule could inadvertently prohibit legitimate communication between independent executions hosted together.

## 6. Callbacks: Internal continuation

The reason you proposed a distinct callback keyword was particularly important.

You wanted the compiler to identify, during lowering:

- Which internal continuations exist.
- What triggers them.
- What they may execute.
- What capabilities they require.
- Whether the host can support them.

That provides a substantive reason to distinguish callbacks from ordinary functions.

### Proposed semantic contract

- CB-1: Callbacks are internally owned continuations.
- CB-2: Callback declarations identify their trigger and owning execution context.
- CB-3: Callback parameters and effects are statically analysable.
- CB-4: Callback invocation occurs at an authorised execution boundary.
- CB-5: Accepted callback outputs are durable execution facts.
- CB-6: Replay reconstructs accepted callback outcomes without repeating accepted external effects.
- CB-7: Restart executes only eligible outstanding callbacks.
- CB-8: Callbacks cannot bypass existing error or governance contracts.
- CB-9: Callbacks do not provide an external communication endpoint.
- CB-10: Callback registration and invocation requirements must be represented during lowering.

This is the proposed distinction that supports ND-5.

A dedicated keyword is justified where callbacks have lifecycle semantics that ordinary functions do not.

## 7. The resulting communication architecture

The combined model is:

```
Internal execution

Scena / Assembly execution
    |
    +-- function
    |      |
    |      +-- computation
    |
    +-- callback
    |      |
    |      +-- internal continuation
    |
    +-- accepted outputs
           |
           +-- durable execution memory


External communication

Scena A
    |
    +-- event / signal
             |
             v
       Host communication layer
             |
             v
       External hook
             |
             v
       Independent admission
             |
             v
          Scena B
             |
             +-- functions / callbacks
             |
             +-- accepted durable outputs
```

This architecture does not require Scena A and Scena B to run on different physical machines.

They only need distinct execution ownership boundaries.

Consequently, the same communication semantics can support:

- Independent local Scenas.
- Assemblies within one Chorais instance.
- Separate Chorais processes.
- Distributed Chorais runtimes.
- Future federated environments.

This is consistent with the original transcript's preference for location-transparent execution.

## 8. Determinism and durability boundaries

The key architectural distinction is not that events, signals and hooks are inherently nondeterministic.

It is that their external delivery is not governed by Chord's deterministic execution guarantee.

The host may choose to provide deterministic ordering or durable delivery, but those are host capabilities rather than universal language guarantees.

| Operation | Language/runtime guarantee | Host policy |
|---|---|---|
| Accepted computational output | Durable and replayable under proposed future contract | Storage implementation |
| Accepted callback result | Durable and replayable | Scheduling infrastructure |
| Event emission | Governed, attributable request | Delivery and retention |
| Signal emission | Governed, attributable request | Delivery and retention |
| Hook notification | Declared admission boundary | Transport and delivery |
| Hook-triggered execution | Accepted outputs become durable | Trigger delivery policy |

There is an important edge case.

Suppose an event is emitted as an effect of a durable stage, and the process crashes before delivery.

The runtime must distinguish:

- The stage output was accepted.
- Emission was requested.
- The host accepted the emission.
- Delivery was attempted.
- The recipient admitted the communication.

These are separate facts.

A host may provide durable outbox semantics, but Chord should not imply that every host does.

## 9. Static capability extraction

This is the central reason these primitives belong in the language architecture rather than existing exclusively as runtime conventions.

The compiler should be able to determine a conservative set of programme requirements.

For example:

| Declaration | Capability extracted |
|---|---|
| function | Computation, types and declared effects |
| callback | Internal continuation and scheduling |
| event | Outbound event publication |
| signal | Outbound signal routing |
| hook | External subscription and admission |
| dispatch | Distributed execution capability |
| gather | Distributed result collection |
| quorum | Completion-threshold coordination |

The resulting capability manifest allows three separate decisions.

1. Compilation validation — Is the programme structurally and semantically valid?
2. Host capability validation — Can the selected runtime support the programme?
3. Governance admission — Is the requested execution authorised?

These are distinct gates.

A host may support event routing but prohibit a particular programme from publishing events.

Similarly, a host may support durable callbacks without supporting distributed execution.

The compiler should not silently weaken a required capability to make the programme executable.

## 10. Proposed resolution of D8 §3, C-1

I recommend recording the following clarification verbatim in the decision register.

> **C-1: Source provenance and semantic reconciliation**
>
> **Disposition: RESOLVED BY AUTHORITY CLARIFICATION**
>
> The language-evolution transcript, the initial post-MVP technical assessment and the subsequent Authority discussion represent three distinct architectural inputs.
>
> The original transcript established the computational, portable and distributed language ambitions.
>
> The initial technical assessment established implementation feasibility, existing constraints and a phased development path.
>
> The subsequent Authority discussion introduced the proposed internal callback and external event/signal/hook architecture, deterministic durable execution-memory principles and static host-capability admission.
>
> These subsequent concepts SHALL NOT be attributed to the original transcript.
>
> For the proposed future language semantics:
>
> - function denotes reusable typed computation.
> - callback denotes an internally owned continuation with declared triggering and lifecycle requirements.
> - event denotes an asynchronous outbound occurrence announcement.
> - signal denotes an asynchronous outbound request or expression of intent.
> - hook denotes an externally triggered, governed admission boundary.
> - Events and signals do not provide synchronous callbacks into their originating execution.
> - Hooks receive communications originating outside their owning execution boundary.
> - External communication delivery, ordering, retention and persistence are governed by host policy.
> - Accepted execution consequences remain subject to the canonical durability and replay contract.
> - Nonfatal execution diagnostics are termed execution notices, not Chord signals.
> - Lattice Signals retain their existing domain-specific meaning.
> - The compiler shall be designed to extract declared execution and communication capability requirements for host admissibility.
>
> These are proposed future architectural semantics. They do not establish that corresponding keywords, runtime services or durability mechanisms currently exist.
>
> The original provenance discrepancy is resolved. Grammar ratification, implementation, hook-driven resumption and host-policy details remain separately governed.

## 11. Impact on Zed's proposed decisions

| Decision | Recommended disposition |
|---|---|
| ND-1 | Retain proposed language identity |
| ND-2 | Retain reserved-semantics matrix, incorporating this clarification |
| ND-3 | Accept three-way signal distinction |
| ND-4 | Retain hook-driven resumption as future GOV concern |
| ND-5 | Retain dedicated callback semantics where durable lifecycle warrants |
| ND-6 | Continue deferring mutable state |
| ND-7 | Continue deferring distributed reconciliation |
| ND-8 | Unchanged; RC arithmetic sequencing remains open |
| ND-9 | Unchanged; NATOS and blueprint work require separate commissions |

The clarification resolves the provenance issue without automatically ratifying every proposed language feature.

## 12. Direction to Zed

I would issue the following narrowly scoped instruction:

> Zed is authorised to record this clarification as an addendum to the future-language architecture package.
>
> Required actions:
>
> 1. Record the three-source provenance distinction.
> 2. Mark D8 §3 C-1 as RESOLVED BY AUTHORITY CLARIFICATION.
> 3. Incorporate the event, signal, hook and callback semantic boundaries.
> 4. Record the ND-3 terminology resolution.
> 5. Update the relevant D2, D3, D4, D6 and D8 cross-references.
> 6. Preserve all existing acceptance evidence and implementation restrictions.
> 7. Make no grammar, runtime, NATOS or certified-surface changes.
> 8. Return the updated package for Authority review.
>
> No new implementation authority is granted.

### Final Authority position

C-1 can be marked resolved because the apparent inconsistency is one of provenance, not architectural incompatibility.

The three inputs have distinct responsibilities:

- Original transcript: What Chord could become.
- Zed's initial assessment: What the current architecture can realistically support.
- Subsequent Authority discussion: How durable internal execution and host-governed external communication should be distinguished.

Together, they establish a coherent future direction without rewriting the history of how that direction emerged.

Signed: figurativelycthulhu

---

End of recorded instrument.

AUTHORITY-CHORD-FUTURE-LANGUAGE-EVOLUTION-C1-PROVENANCE-AND-COMMUNICATION-SEMANTICS-CLARIFICATION-01
