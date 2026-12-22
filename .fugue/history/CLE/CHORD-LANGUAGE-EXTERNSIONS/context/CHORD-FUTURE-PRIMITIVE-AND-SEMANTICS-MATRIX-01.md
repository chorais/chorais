# CHORD-FUTURE-PRIMITIVE-AND-SEMANTICS-MATRIX-01

Commission: AUTHORITY-CHORD-FUTURE-LANGUAGE-EVOLUTION-COMMISSION-01 (D2)
Authority: figurativelycthulhu — Executor: Zed (FM-M7 Fugue-Fast)
Classification: Primitive inventory and semantics matrix — design/evidence only, **no implementation claimed**
Baseline: HEAD `38945003`; Date: 2026-12-22

> **Addendum note (2026-12-22).** The Authority has resolved D8 §3 C-1 as a provenance question, not a contradiction (`AUTHORITY-CHORD-FUTURE-LANGUAGE-EVOLUTION-C1-PROVENANCE-AND-COMMUNICATION-SEMANTICS-CLARIFICATION-01`, recorded in this directory). The authoritative proposed semantic distinction for `function`/`callback`/`event`/`signal`/`hook` — including the EV/SIG/HOOK/CB contracts and the ACCEPTED ND-3 terminology resolution — is now recorded in `CHORD-C1-RESOLUTION-AND-COMMUNICATION-SEMANTICS-ADDENDUM-01.md` §3-§7. This matrix's status classifications and ratification boundary remain unchanged and binding: where detail differs, the addendum governs the *proposed semantics* (as the later Authority-directed recording) while this matrix governs *implementation status* — nothing is implemented.

---

## 1. Existing-versus-proposed status of the twelve names (AC-03)

None of the twelve names below is current executable grammar. Status classes:

- **EXISTING** — accepted grammar/semantics today (reserved word or construct).
- **RESERVED-CONCEPT** — a designed concept proposed for ratification; no grammar exists.
- **DESIGN-REFERENCE** — transcript sketches exist (exploratory, never ratified); concept adopted for formalisation with the sketch as reference only.
- **NOT-PROPOSED** — evaluated and recommended against, or deferred.

Verified reserved-word population today: 118 (progression 113→114→117→118 across LE-M2..M4); parser pins `8602cb31`/`ab94d675`/`f1bf628f`; ANTLR 4.13.2. No occurrence of `function`, `callback`, `event`, `signal`, `hook`, `mesh`, `across`, `dispatch`, `gather`, `replicate`, `reconcile` as grammar keywords exists. (`quorum` exists **only as a runtime strategy string** `quorum_<n>` in join scopes — `chorais/runtime/parallel_coordinator.py:71-130` — not as language syntax; `parallel`, `for each`, `with`, `if`/`else`, `let`, `define`, `on_error`, `error` stage anchor and `goto`/`when` are the existing executable vocabulary, per the BLOCK-SCOPE assessment.)

| Name | Status | Where proposed | Current grammar? |
| --- | --- | --- | --- |
| `function` | RESERVED-CONCEPT (DESIGN-REFERENCE) | transcript L2456-2624, L3043-3129; commission §3.3 | No |
| `callback` | RESERVED-CONCEPT (commission only) | commission §3.3 — **not in transcript** | No |
| `event` | RESERVED-CONCEPT (commission only) | commission §3.3 — **not in transcript** | No |
| `signal` | RESERVED-CONCEPT (commission only) | commission §3.3 — **not in transcript**; transcript's "signals" = nonfatal diagnostics channel (L3631-3652), renamed *execution notices* by this direction (D1 §8.1) | No |
| `hook` | RESERVED-CONCEPT (commission only) | commission §3.3 — **not in transcript** | No |
| `mesh` | RESERVED-CONCEPT (DESIGN-REFERENCE) | transcript L71-117, L451-459 (hybrid Option C), parked L1055-1069; commission §3.6 | No |
| `across` | RESERVED-CONCEPT (DESIGN-REFERENCE) | transcript L119-185 | No |
| `dispatch` | RESERVED-CONCEPT (DESIGN-REFERENCE) | transcript L187-236 | No |
| `gather` | RESERVED-CONCEPT (DESIGN-REFERENCE) | transcript L238-287 | No |
| `quorum` | RESERVED-CONCEPT; runtime strategy EXISTS | runtime `quorum_<n>` strategy exists (single-process join scopes); language-level `quorum 3 of 5` is transcript sketch L297-301 | Runtime strategy: yes. Language: no |
| `replicate` | RESERVED-CONCEPT (DESIGN-REFERENCE) | transcript L342-383 | No |
| `reconcile` | NOT-PROPOSED (deferred by transcript L415-417) | transcript L385-417 | No |

**Transcript syntax sketches are never grammar.** Every transcript code sample is self-disclaimed ("proposed language constructs, not claims about existing Chord syntax", L58; "entirely hypothetical syntax", L2450; "speculative syntax, not a proposed immediate grammar change", L2512; "exploratory, not a claim about the current Chord grammar", L2914). Full sketch inventory with line numbers: D8 §3.

---

## 2. Internal/communication primitives — full semantics matrix (AC-03/AC-04)

Formalisation of commission §3.3. Every cell is *proposed semantics for ratification*, not implemented behaviour.

### 2.1 `function` — typed reusable computation

| Dimension | Proposed semantics |
| --- | --- |
| Direction/boundary | Internal; ordinary call within an execution; no lifecycle of its own |
| Owner | The enclosing module/execution |
| Trigger | Explicit invocation |
| Effect | Declared: `pure` by default-eligible, or explicit effect classes (`invoke`, `memory`, `knowledge`, `network`, `authority` — transcript effect taxonomy L2576-2582) |
| Identity | Module-qualified stable function identity (required for replay-compatible compilation — D3 §3) |
| Admission | Functions are internal unless explicitly exported; exported functions become capability-manifest entries (D3 §5); ordinary internal functions are never Registry-visible (transcript L2674-2682) |
| Replay | Pure: recompute from preserved inputs. Effectful: per-effect-class replay table (transcript L3072-3078) |
| Failure | Typed errors on separate channel, WS-7-mapped, exhaustive handling |
| Host requirement | Typed expression evaluator; no additional runtime services for pure functions |

### 2.2 `callback` — statically declared internal continuation

| Dimension | Proposed semantics |
| --- | --- |
| Direction/boundary | **Internal continuation** — never crosses the execution boundary; the external analogue is the hook (§2.5) |
| Owner | The owning execution (exactly one) |
| Trigger | **Internal execution condition only (AR-02 refinement, 2026-12-22, refinement instrument AUTHORITY-CHORD-FUTURE-LANGUAGE-REFINEMENT-AND-OPEN-PROGRAMME-DIRECTION-01):** accepted stage/function completion, a declared internal continuation point, an authorised internal lifecycle transition, or a resolved internal dependency. The original drafting listed "a declared event within the execution's scope" — **withdrawn**: external `event`/`signal` communications can never invoke a callback directly; they enter through a governed `hook` (§2.5), and any admitted consequence is then represented as an internal condition under the owning execution's contract. A declared time bound, if ever proposed, requires separate host-capability and ratification treatment (timer semantics do not exist today) |
| Lifetime | Bounded by the owning execution's lifecycle; may outlive the code path that declared it — **this durable lifecycle is what distinguishes a callback from an ordinary function call** |
| Identity | Declared, addressable continuation identity within the execution |
| Effect | Declared effect class like any function |
| Admission | Appears in the programme capability manifest (internal callback entry — D3 §5); compilation-validated; governance-admitted like any execution |
| Replay | Continuation points are journalable: replay reconstructs pending continuations from the journal without re-executing accepted work |
| Failure | Typed errors; an unhandled callback failure follows the owning execution's disposition (`on_error` remains the final governed boundary — LE-M4 contract) |
| Host requirement | Durable pending-continuation tracking (journal-backed); a host that cannot track pending continuations must declare the capability unsupported (fail-closed) rather than approximate |

**Why not just functions:** a function call is synchronous, in-frame, and dies with the frame. A callback is a *declared resumption point* whose trigger may fire long after the declaring code path returned — the durable-lifecycle contract (owner/trigger/lifetime/identity/effect) is the entire difference. If a "callback" needs none of that, it is a function.

*AR-02 refinement (2026-12-22): the defining property is the **declared continuation lifecycle** (declared owner, trigger, identity, effects) — not necessarily duration. A callback need not be long-lived; an ordinary in-frame function that happens to persist is still a function. Triggers are internal execution conditions only.*

### 2.3 `event` — outbound occurrence announcement

| Dimension | Proposed semantics |
| --- | --- |
| Direction | Outbound only |
| Owner | Emitting execution |
| Trigger | Explicit emission at a declared point |
| Effect | Declared emission class; observable, not consumed |
| Response | **None expected.** An event never synchronously calls back into its originating execution (R-1) |
| Identity | Emission identity (execution + event id + declared event schema) |
| Admission | Event emissions declared in programme manifest (schema family + emission class); governance-admitted at emission per existing effect governance |
| Delivery | **Host policy**: ordering, retention, redelivery, durability are host-declared, not language guarantees (R-4) |
| Replay | Emissions are journalable execution facts; replay does not re-emit accepted emissions (I-2) |
| Failure | Emission failure is a typed error on the emission effect; downstream non-delivery is host policy, not an execution error |
| Host requirement | Event transport/persistence capability; hosts without it fail closed on programs whose event emissions are mandatory, or negotiate declared fallback |

*AR-03 refinement (2026-12-22, refinement instrument AUTHORITY-CHORD-FUTURE-LANGUAGE-REFINEMENT-AND-OPEN-PROGRAMME-DIRECTION-01): emission ordering within an execution is **recorded causal ordering**, not a universal deterministic emission order. Where an order is defined by the execution graph, accepted emission decisions carry recorded causal order and attribution; concurrent independent emissions may be partially ordered, and no artificial total order is inferred. Physical scheduling and transport order may differ. The five facts (accepted stage output / emission requested / host accepted emission / delivery attempted / recipient hook admitted) remain separate; a durable outbox is an optional host capability, never an unconditional Chord guarantee. Recorded replay does not re-emit accepted effects (I-2 unchanged).*

### 2.4 `signal` — outbound asynchronous intent/request

| Dimension | Proposed semantics |
| --- | --- |
| Direction | Outbound only |
| Owner | Sending execution |
| Trigger | Explicit send at a declared point |
| Effect | Declared routing class; request-shaped (expects eventual handling), unlike event (announcement-shaped) |
| Response | **Never synchronous.** Any response arrives as external input through a hook (R-1); the sender continues or suspends per its own declared semantics |
| Identity | Signal identity + correlation id; **correlation is not authority and never implies continuation** (R-3) |
| Admission | Signal routing declared in programme manifest (routes/classes); governance-admitted |
| Delivery | Host policy (R-4); no response is a normal outcome, not an error, unless the declared contract requires one |
| Replay | Sends journalable; replay does not re-send accepted signals (I-2) |
| Failure | Send failure typed error; response-absence handled per declared contract |
| Host requirement | Routing capability + correlation-record capability |

**Channel disambiguation (binding):** `signal` (this keyword, sense 2 of D1 §8.1) ≠ *execution notices* (transcript's nonfatal-diagnostics channel, renamed; runtime/observability construct, never a keyword) ≠ Lattice domain-level Signals (independent knowledge authority). None shares a channel with the error channel or with events.

### 2.5 `hook` — externally triggered inbound admission boundary

| Dimension | Proposed semantics |
| --- | --- |
| Direction | Inbound only — **the only external→execution admission boundary** |
| Owner | Owning execution (or programme, for pre-execution subscription) |
| Trigger | Externally originated communication **only** (R-2): a hook cannot be triggered by its own execution, and events/signals of the owning execution cannot synchronously re-enter through its own hooks |
| Effect | Declared admission class + admitted-schema family; admission is itself a governed effect |
| Identity | Hook identity + external-origin identity + correlation id (all recorded as admission evidence) |
| Authority | Correlation ≠ authority (R-3). Admission passes the three governance gates like any capability (D3 §5). An admitted input's *authority* (what it may decide/influence) is a governance determination, never implied by delivery |
| Resumption | If the target execution is suspended, resumption may occur **only** via governance-admitted hook delivery mapping to a declared callback continuation point (R-6) — a governance decision expressed through the hook, not a language side effect. Design position; requires future GOV ratification (D6, ND-4). *AR-04 refinement (2026-12-22, refinement instrument AUTHORITY-CHORD-FUTURE-LANGUAGE-REFINEMENT-AND-OPEN-PROGRAMME-DIRECTION-01): hook-driven resumption is one **optional candidate** future model, never an inevitable pathway. Default proposed behaviour is that an admitted hook communication initiates a NEW independently identified execution; resuming an existing suspended execution additionally requires an explicit GOV lifecycle contract, durable restart eligibility, a declared continuation and a separate Pause #12 disposition. Neither signal correlation nor delivery grants resumption authority (SIG-8)* |
| Replay | Admissions journalable with full external-origin evidence; replay re-derives state from the journal, never re-admits live external input (I-2/I-5) |
| Failure | Rejected/duplicate/ineligible admission is a typed refusal (existing governance refusal taxonomy applies); admitted-then-failed handling per declared contract |
| Host requirement | Inbound endpoint capability + admission-evidence recording; hosts without inbound endpoints declare the capability unsupported (fail-closed) |

**Unambiguous boundary statement (AC-04):** *callback = internal continuation inside one execution's lifecycle; hook = external admission boundary across executions. A callback never admits external input; a hook never continues internal computation except through governance-admitted delivery into a declared continuation point. Everything crossing the boundary is evidence-recorded and governance-gated; nothing inside the boundary needs governance admission to run.*

*AR-02 clause (2026-12-22): a callback's trigger is an internal execution condition; external communications reach internal continuation only after independent hook admission.*

---

## 3. Distributed primitives — full semantics matrix (AC-03/AC-11)

Adopted from the transcript's own analysis **with its de-scoping intact** (hybrid Option C, L451-459; parking decision L1055-1069; staged evolution MESH-A→D, L539-587). All syntax references are transcript sketches — design references only.

### 3.1 `mesh` — distributed execution context

| Dimension | Proposed semantics |
| --- | --- |
| Role | Contextual construct establishing a distributed execution context — "not a network"; "Distribution becomes a capability of execution, not a requirement imposed upon the author" (L117) |
| Membership | Attributable **membership snapshot by default**; Registry discovers candidates, the execution binds an attributable snapshot (L529-531); elastic membership future scope only |
| Realisation | **P5: local execution remains a valid mesh realisation** — mesh-aware syntax never forces physical distribution (L609-611) |
| Identity | Mesh context identity + participant identities (snapshot-attributed) |
| Admission | Mesh capability in programme manifest; participant capability classes declared conservatively; governance admission unchanged per participant |
| Topology | Logical/physical/failure-domain distribution are three distinct things never conflated (L179-185) |
| Status | **Parked for implementation** (transcript L1055-1069); design contracts only (AD-10) |

### 3.2 `across` — distribution qualifier

| Dimension | Proposed semantics |
| --- | --- |
| Role | Qualifier on existing constructs (`parallel across cluster|mesh`); hybrid design — extends existing grammar rather than new statements |
| Placement | `placement distinct` / `placement prefer_local` policies (L159-176) — declared, not implicit |
| Guarantee | Never implies per-participant physical machines (L157) |
| Status | Reserved; Phase-5-gated |

### 3.3 `dispatch` — declared distributed work operation

| Dimension | Proposed semantics |
| --- | --- |
| Role | Declares a distributed work operation with execution identity, selected participant, destination, lifecycle, timeout, retry policy, attributable result, replay record (L204-213) |
| Result | Addressable execution handle (L215); submission/awaiting separated; durable asynchronous execution possible (L228) |
| Why new | Cannot be naturally expressed by extending `parallel` — "distributed work need not be concurrent with other work" (L230-236) |
| Failure | Remote-execution error family incl. `OutcomeUnknown(execution_id)` (L3480-3500) — indeterminate outcomes handled per D4 §5 |
| Status | Strongest new-primitive candidate alongside `gather` (L451-459); Phase-5-gated |

### 3.4 `gather` — structured collection of distributed results

| Dimension | Proposed semantics |
| --- | --- |
| Role | Collects dispatched results into a structured object preserving member identity, execution identity, output identity, Registry resolution evidence, completion status, failure information, ordering (L265-275) — built on WS6-C investments, "rather than inventing a second addressing system" (L240-251) |
| Boundary | **Gather ≠ consensus**: "Gathering means collecting. Consensus means deciding." (L279-287) |
| Failure | Per-member failure information preserved; partial completion explicit |
| Status | Strongest new-primitive candidate; Phase-5-gated |

### 3.5 `quorum` — completion threshold (NOT decision authority)

| Dimension | Proposed semantics |
| --- | --- |
| Role | Completion threshold on fan-out/gather (`quorum 3 of 5`, L297-301); runtime analogue already exists (`quorum_<n>` join strategies, single-process) |
| **Separation** | **Execution quorum ≠ decision quorum**: "How many participants must complete successfully?" vs "How many participants must agree on a decision? These are not equivalent." (L306-316) — "A completion quorum must never silently become a governance quorum" (L340); P4 "Execution coordination is not governance" (L605-607) |
| Decision authority | Belongs to governance/arbitration constructs (transcript's `decide ... using cluster.arbiter` sketch L326-332) — a separate future concept, never a quorum parameter |
| Status | Runtime strategy exists today; language-level reserved; Phase-5-gated |

### 3.6 `replicate` — typed replication (five variants, never one statement)

| Dimension | Proposed semantics |
| --- | --- |
| Role | Replication with explicit type qualifiers — five variants: **execution / result / memory / Registry / knowledge** (L357-362); "I would not initially allow a single replicate statement to imply all five" (L364) |
| Safeguards | Execution replication "may also introduce duplicate side effects, so it would require much stronger execution safeguards" (L383) — interacts with idempotency/outcome-reconciliation (D4 §5) |
| Lattice constraint | "Replicating a reference must not imply creating another authoritative knowledge object" (L366) — Lattice retains independent knowledge authority |
| Status | Reserved; deferred with mesh family |

### 3.7 `reconcile` — NOT PROPOSED (deferred)

| Dimension | Position |
| --- | --- |
| Role | "The most ambitious primitive... potentially the most consequential" (L385-417) |
| Required distinctions | Reconciling execution outputs / memory state / Registry records / knowledge assertions / governance decisions — "different authority models" (L403-411) |
| Lattice boundary | Understanding "produces candidates rather than directly granting authoritative knowledge status. That separation must survive distribution." (L413) |
| Disposition | **Deferred**: "I would defer reconcile as an executable primitive until we have stronger distributed state and authority contracts. It is worth designing now, but not necessarily implementing." (L415-417). Commission §3.6 concurs: defer state reconciliation until authority/consistency contracts exist |
| Status | NOT-PROPOSED for any phase in D5 |

---

## 4. Composite guarantees across all twelve

- Governance admission and refusal semantics are unchanged for everything above; no construct bypasses the single resolver/scheduler architecture or weakens identity/provenance/replay (AC-14).
- Everything crossing an execution boundary (event, signal, hook, dispatch, remote invocation) produces evidence: identity, declared contract, governance disposition, journal entry.
- Everything staying inside an execution boundary (function, callback, quorum strategy) is governed by the existing per-invocation/per-iteration evidence architecture.
- Delivery/durability of communication is host policy declared through capability manifests (R-4); the language never promises what the host has not declared.

---

## 5. Ratification boundary

Acceptance of this matrix (if granted) ratifies **reserved semantics only**: names, meanings, boundary rules and contracts for future grammar work. It confers no grammar, parser, IR or runtime change. Every keyword above would enter the language through the established reserved-word/grammar-epoch discipline (separate commissions, per LE-M2..M4 precedent).

**STOP at Authority review.**

---

End of D2.

CHORD-FUTURE-PRIMITIVE-AND-SEMANTICS-MATRIX-01
