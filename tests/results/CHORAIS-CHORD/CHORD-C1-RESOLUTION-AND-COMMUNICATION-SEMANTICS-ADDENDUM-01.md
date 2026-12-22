# CHORD-C1-RESOLUTION-AND-COMMUNICATION-SEMANTICS-ADDENDUM-01

Authority: figurativelycthulhu — Executor: Zed (FM-M7 Fugue-Fast)
Recorded under: AUTHORITY-CHORD-FUTURE-LANGUAGE-EVOLUTION-C1-PROVENANCE-AND-COMMUNICATION-SEMANTICS-CLARIFICATION-01 (recorded verbatim in this directory; instrument §12 direction executed)
Parent package: D1-D8 of AUTHORITY-CHORD-FUTURE-LANGUAGE-EVOLUTION-COMMISSION-01
Classification: Provenance resolution and proposed-semantics recording — **NOT RATIFIED FOR IMPLEMENTATION; no keyword, runtime service or durability mechanism exists as a result of this addendum**
Baseline: commit `a507721c`; no tracked-source change made by this addendum
Date: 2026-12-22

**Status preamble.** This addendum records the Authority's C-1 clarification and integrates its semantic contracts into the D1-D8 package. It grants no implementation authority. All contracts below (EV/SIG/HOOK/CB) are *proposed future architectural semantics*. Every existing restriction stands: Pause #12 and the thirteen standing pauses, XM8 (`43060214…`/405/LOCKED), M7 and parser pins, FCQR statuses (R-31/R-32 OPEN/DEFERRED, R-17/R-27/R-29/R-30 OPEN, R-28 CLOSED), no second evaluator/resolver/scheduler, WS-7 supremacy for error taxonomy, WS-LE closure sequence per D7.

---

## 1. The three-source provenance distinction (clarification §1, recorded)

C-1 is resolved as a matter of **provenance, not contradiction**: the three sources are successive, complementary stages of architectural development. The later proposals SHALL NOT be retroactively attributed to the earlier transcript.

| Source | Primary contribution | Architectural status |
|---|---|---|
| **A — Original language-evolution transcript** | Computational language, distributed Mesh, portable compilation, typed errors, NATOS interoperability; seven distributed primitives (mesh, across, dispatch, gather, quorum, replicate, reconcile); **its "signals" = nonfatal execution diagnostics** | Original architectural exploration — *what Chord could become* |
| **B — Zed's post-MVP assessment** | Implementation feasibility, existing architecture, portability gaps, phased delivery; concrete limitations (no arithmetic, string-carried expressions, NATOS v1/v2 incompatibility, in-memory journal, no multi-node transport, blueprint failures) | Evidence-based technical assessment — *what the current architecture can realistically support* |
| **C — Subsequent Authority discussion** (Authority ↔ Copilot conversation) | Durable execution memory, internal callbacks, external event/signal/hook model, static capability extraction and host admission | Subsequent Authority design direction — *how durable internal execution and host-governed external communication should be distinguished* |

Source A did **not** establish callback/event/signal/hook as the external communication model; its diagnostics-signal distinction must be preserved. Source B did **not** define the later communication architecture. Source C introduced it as a design proposal. This is exactly the reconciliation D8 §3 recorded as contradiction C-1 — the Authority has now determined it was a provenance ambiguity, and the contradiction is superseded by this clarification.

## 2. Verbatim resolution recorded in the decision register (clarification §10)

The following text, as directed, is recorded as the authoritative resolution. D6 and D8 carry pointers to it; this addendum holds the full text.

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

## 3. The five communication and computation primitives (authoritative proposed distinction)

| Primitive | Purpose | Direction | Durability |
|---|---|---|---|
| `function` | Reusable typed computation | Internal | Governed by execution/effect contract |
| `callback` | Declared internal continuation | Internal | Accepted continuation effects participate in durable execution |
| `event` | Announces an occurrence | External outbound | Host-policy dependent |
| `signal` | Communicates intent or requests action | External outbound | Host-policy dependent |
| `hook` | Receives external communications | External inbound | Delivery host-governed; admitted execution durable |

Controlling distinction: **internal execution continuation and external communication must not become interchangeable mechanisms.**

This table supersedes the D2 §2 semantics matrices as the Authority's recommended recording of the proposed semantic distinction; D2 retains its status classifications (EXISTING/RESERVED-CONCEPT/etc.) and ratification boundary unchanged, now cross-referenced here.

## 4. Event semantic contract (proposed)

EV-1 Events represent externally communicable occurrences · EV-2 Event emission is asynchronous · EV-3 Emission does not imply delivery · EV-4 Delivery does not imply recipient admission · EV-5 Ordering, retention, redelivery and persistence depend on host policy · EV-6 An event cannot directly invoke an internal callback belonging to its originating execution · EV-7 Events may carry correlation and provenance identifiers without granting execution authority.

**Durability distinction (binding on all future work):** an event may *describe* a durable fact without itself being durably delivered. The durability of the underlying execution fact must never be confused with the durability of its announcement. (Consistent with D4 §4 delivery-phase rules and I-3.)

## 5. Signal semantic contract (proposed) and ND-3 terminology resolution

SIG-1 Signals express external intent, not completed facts · SIG-2 Signals are asynchronous and one-way · SIG-3 Signals cannot directly modify another execution's internal state · SIG-4 Signals cannot directly invoke an internal callback · SIG-5 Signals require independent recipient admission · SIG-6 Delivery and persistence are host-policy responsibilities · SIG-7 Correlation does not grant continuation authority · SIG-8 Signals requesting cancellation, resumption or other lifecycle changes require explicit recipient-side authority.

**ND-3 terminology resolution — ACCEPTED by this clarification:**

| Concept | Terminology |
|---|---|
| External asynchronous request or intent | `signal` |
| Nonfatal execution diagnostic | **execution notice** |
| Lattice's existing domain-specific Signals | **Lattice Signals**, unchanged |

Execution notices shall not become a second meaning of the Chord `signal` keyword. This acceptance applies to the *terminology resolution*; the `signal` keyword itself remains unratified (no grammar change).

## 6. Hook semantic contract (proposed)

HOOK-1 Hooks receive externally originating events or signals · HOOK-2 Hooks belong to an identifiable Scena, Assembly or other explicitly governed execution boundary · HOOK-3 Hooks declare the communication types and payload schemas they accept · HOOK-4 Hooks independently validate incoming communications · HOOK-5 Hooks require governance admission before initiating execution · HOOK-6 A hook cannot directly mutate arbitrary execution state · HOOK-7 A hook cannot be invoked as an ordinary local function · HOOK-8 Accepted hook-triggered execution receives an attributable execution identity · HOOK-9 Accepted outputs produced by that execution participate in the durable execution contract · HOOK-10 Hook delivery and retention remain host-policy responsibilities.

**Same-deployment qualification (refines D4 §4 rule 2 and D3 §7 rule 4):** a hook MAY receive a communication from another execution belonging to the same Scena or Assembly deployment, provided the communication originates **outside the hook's owning execution boundary**. The boundary is defined by **execution ownership** — not by process, machine or organisational location. Without this qualification the external-origin rule would inadvertently prohibit legitimate communication between independent executions hosted together. D4's H-6 detection rule is unaffected: the origin check is against the *ownership boundary*, not the host topology.

## 7. Callback semantic contract (proposed)

CB-1 Callbacks are internally owned continuations · CB-2 Callback declarations identify their trigger and owning execution context · CB-3 Callback parameters and effects are statically analysable · CB-4 Callback invocation occurs at an authorised execution boundary · CB-5 Accepted callback outputs are durable execution facts · CB-6 Replay reconstructs accepted callback outcomes without repeating accepted external effects · CB-7 Restart executes only eligible outstanding callbacks · CB-8 Callbacks cannot bypass existing error or governance contracts · CB-9 Callbacks do not provide an external communication endpoint · CB-10 Callback registration and invocation requirements must be represented during lowering.

This substantiates ND-5: the compiler must identify during lowering which internal continuations exist, what triggers them, what they may execute, what capabilities they require, and whether the host can support them — a lifecycle distinction ordinary functions do not carry. A dedicated keyword is justified only where that durable lifecycle exists (D6 ND-5 rule retained).

## 8. Communication architecture (proposed shape)

Internal execution: Scena/Assembly execution → `function` (computation), `callback` (internal continuation), accepted outputs → durable execution memory. External communication: Scena A → event/signal → host communication layer → external hook → independent admission → Scena B (functions/callbacks/accepted durable outputs).

Scena A and Scena B need only **distinct execution ownership boundaries** — not different machines. The same semantics therefore support independent local Scenas, Assemblies within one Chorais instance, separate Chorais processes, distributed runtimes and future federated environments — consistent with the transcript's location-transparency preference (transcript L2626-2657).

## 9. Determinism and durability boundaries

The key distinction is not that events/signals/hooks are inherently nondeterministic — it is that **their external delivery is not governed by Chord's deterministic execution guarantee**. Host-provided deterministic ordering or durable delivery are host capabilities, never universal language guarantees.

| Operation | Language/runtime guarantee | Host policy |
|---|---|---|
| Accepted computational output | Durable and replayable under proposed future contract | Storage implementation |
| Accepted callback result | Durable and replayable | Scheduling infrastructure |
| Event emission | Governed, attributable request | Delivery and retention |
| Signal emission | Governed, attributable request | Delivery and retention |
| Hook notification | Declared admission boundary | Transport and delivery |
| Hook-triggered execution | Accepted outputs become durable | Trigger delivery policy |

**Outbox edge case (new recorded requirement):** if an event is emitted as an effect of a durable stage and the process crashes before delivery, the runtime must distinguish five separate facts: (1) the stage output was accepted; (2) emission was requested; (3) the host accepted the emission; (4) delivery was attempted; (5) the recipient admitted the communication. A host MAY provide durable outbox semantics; Chord must not imply every host does. This extends D4 §3's attempt-evidence design (attempt records now subdivide into emission-requested / host-accepted / delivery-attempted) and is recorded as an addendum requirement for the Phase 4 substrate design (D5), still design-only under Pause #12.

## 10. Static capability extraction and the three gates (reaffirmed)

The compiler should determine a conservative set of programme requirements: `function` → computation/types/effects; `callback` → internal continuation and scheduling; `event` → outbound publication; `signal` → outbound routing; `hook` → external subscription and admission; `dispatch`/`gather`/`quorum` → distributed capabilities. The resulting capability manifest enables three **distinct gates**: compilation validation, host capability validation, governance admission. A host may support event routing yet prohibit a particular programme from publishing events; a host may support durable callbacks without distributed execution. **The compiler must not silently weaken a required capability to make the programme executable.** This independently reaffirms D3 §5-§7 exactly as drafted (ordered, independent gates; manifest = requirements, never permission).

## 11. ND disposition update (clarification §11)

| Decision | Disposition after clarification |
|---|---|
| ND-1 | Retained — language identity unchanged |
| ND-2 | Retained — reserved-semantics matrix incorporates this clarification |
| **ND-3** | **ACCEPTED** — three-way signal distinction accepted by the clarification (terminology only; keyword remains unratified) |
| ND-4 | Retained — hook-driven resumption remains a future GOV concern (SIG-8/HOOK-5 reinforce: recipient-side authority, never bypass) |
| ND-5 | Retained — dedicated callback semantics justified where durable lifecycle warrants (CB-1..CB-10 recorded) |
| ND-6 | Retained — mutable state continues deferred |
| ND-7 | Retained — distributed reconciliation continues deferred |
| ND-8 | Unchanged — RC arithmetic sequencing remains open |
| ND-9 | Unchanged — NATOS and blueprint work require separate commissions |

The clarification resolves the provenance issue **without automatically ratifying any proposed language feature**.

## 12. Cross-reference updates executed (clarification §12 items 5)

| Document | Update |
|---|---|
| D2 (`CHORD-FUTURE-PRIMITIVE-AND-SEMANTICS-MATRIX-01.md`) | Status-preamble note added: five-primitive semantic distinction now authoritatively recorded in this addendum §3-§7; D2 status classifications and ratification boundary unchanged |
| D3 (`CHORD-IR-AND-CAPABILITY-MANIFEST-CONTRACT-PROPOSAL-01.md`) | §7 note added: three-gate model independently reaffirmed by clarification §9; hook-origin negotiation rule refined per addendum §6 (ownership boundary, not topology) |
| D4 (`CHORD-DURABILITY-AND-COMMUNICATION-BOUNDARY-MODEL-01.md`) | §4 rule-2 note added: same-deployment qualification (ownership boundary); attempt-evidence design extended by the five-fact outbox edge case (addendum §9); EV/SIG/HOOK/CB contracts authoritative here |
| D6 (`CHORD-AD-RECONCILIATION-AND-DECISION-REGISTER-01.md`) | Part-2 note added: C-1 RESOLVED BY AUTHORITY CLARIFICATION (verbatim §2 above); ND-3 ACCEPTED; ND-1..ND-9 dispositions per §11 |
| D8 (`CHORD-EVIDENCE-AND-ACCEPTANCE-REPORT-01.md`) | §3 row C-1 marked RESOLVED BY AUTHORITY CLARIFICATION with pointer; contradictions C-2..C-7 unchanged (they are factual tree-vs-transcript drift, not provenance) |

## 13. Non-actions

No grammar, parser, AST, IR, runtime, NATOS, manifest, certified-surface or `.fugue/` change. No keyword exists. No durability mechanism exists. No FCQR/XM8/M7/pause change. All proposed semantics remain subjects of future separate ratification and implementation commissions.

**STOP at Authority review.**

---

End of Addendum.

CHORD-C1-RESOLUTION-AND-COMMUNICATION-SEMANTICS-ADDENDUM-01
