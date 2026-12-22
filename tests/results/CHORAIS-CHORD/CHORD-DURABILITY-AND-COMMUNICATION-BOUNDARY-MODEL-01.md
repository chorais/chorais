# CHORD-DURABILITY-AND-COMMUNICATION-BOUNDARY-MODEL-01

Commission: AUTHORITY-CHORD-FUTURE-LANGUAGE-EVOLUTION-COMMISSION-01 (D4)
Authority: figurativelycthulhu — Executor: Zed (FM-M7 Fugue-Fast)
Classification: Draft durability and communication boundary model — **NOT RATIFIED, NOT IMPLEMENTED**
Baseline: HEAD `38945003`; Pause #12 binding — design only, no checkpoint/restart work
Date: 2026-12-22

**Status preamble.** This document formalises durability and communication-boundary *proposals* (commission §3.3-3.5). It implements nothing. The current journal is **in-memory and execution-scoped** (`accepted_output_journal.py`; durable S-2 RESERVED); **checkpoint/resume is prohibited** (Pause #12; ADR-0162/RC-WS3D-1). Every mechanism below is conditional on that remaining true until separately commissioned. Where the transcript is cited, it is a design proposal recorded there — never current semantics. The transcript's "signals" usage is the nonfatal-diagnostics channel (L3631-3652, "kept distinct from Lattice's domain-level Signals" L3652); per D1/D2's resolution, the diagnostics channel is renamed **execution notices** (a runtime/observability construct, never a keyword) and the proposed outbound keyword is `signal`. This document carries that resolution consistently.

---

## 1. The accepted-output lifecycle invariant

Commission §3.4 states the invariant to formalise:

> **I-0 (invariant):** Accepted outputs are immutable durable execution facts, reusable on restart. Recorded replay does not reinvoke accepted external effects. Restart executes only eligible outstanding work.

**Honesty anchor:** today this invariant is only partially real. Accepted outputs are journaled **in memory per execution** (`accepted_output_journal.py`), zero-call recorded replay is enforced and evidenced (WS-7 M6, INT12), but there is **no restart** (Pause #12) and **no durable store** (S-2 RESERVED). The invariant below is therefore a *target contract* whose enforcement substrate is Phase 4 work (D5). Recording it now defines what future commissions must build toward and what must not be silently weakened in the meantime.

Sub-invariants (I-1..I-8, formalising D1 §7):

| # | Invariant | As-built anchor / gap |
|---|---|---|
| I-1 | Accepted outputs are immutable once accepted | Journal entries append-only; *in-memory only* |
| I-2 | Accepted outputs survive host process loss | **GAP** — requires durable S-2 substrate |
| I-3 | Recorded replay never reinvokes accepted external effects | Enforced today (zero-call replay, WS-7 M6) |
| I-4 | Replay is evidence playback, not re-execution | Enforced today (journal + evidence integrity) |
| I-5 | Restart re-executes only work without accepted outputs | **GAP** — no restart exists (Pause #12) |
| I-6 | An unaccepted effect attempt leaves evidence of the attempt | Partial: journal covers accepted outputs; *attempt* evidence is a design requirement below (§5) |
| I-7 | Identity + intent evidence precede any idempotent external re-attempt | **GAP** — design below (§5) |
| I-8 | Host event nondeterminism never contaminates accepted outputs | **GAP** — boundary model below (§4, §6) |

---

## 2. Four distinct lifecycle operations

The single most important boundary in this model: **recorded replay, restart-resume, new execution, and external delivery are four different operations** with different evidence regimes. The transcript states the distinction (restart-vs-replay L2984-3001; "I am not talking about re-executing the whole programme… I am asking how it resumes correctly" L2984ff) — this section formalises it.

| Operation | What it is | What it re-invokes | Evidence regime | Exists today? |
|---|---|---|---|---|
| **Recorded replay** | Evidence playback of a completed recorded execution for inspection/attribution | Nothing external — zero calls | Replays journal/evidence verbatim; any external call is a loud integrity failure | **YES** (WS-7 M6; INT12) |
| **Restart / resume** | Continuation of an interrupted execution from durable accepted outputs | Only outstanding (unaccepted) work; accepted outputs restored from durable journal | Requires: durable journal (I-2), attempt evidence (I-6), identity+intent (I-7) | **NO** (Pause #12; S-2 RESERVED) |
| **New execution** | A fresh run of the programme | Everything, per governance admission | Normal full evidence chain (as today) | YES |
| **External delivery** | Admission of an externally-originated communication into a running or resumable execution | N/A — it *is* the external act | Requires hook-admission evidence: origin, identity, correlation (§4, §6) | **NO** as a language concept — `hook` is a proposed primitive (D2), not grammar |

Binding rules:

1. No operation may be re-labelled as another. In particular, replay evidence must never be used to *resume* work (that would launder replay into restart), and external delivery must never masquerade as an internal continuation.
2. The four operations are distinguishable in evidence: every execution record declares which lifecycle it is, and mixed records are an integrity failure.
3. Existing on-disk contract preserved: recorded replay keeps its current precise meaning; nothing in this model weakens the zero-call guarantee.

---

## 3. Accepted-output lifecycle detail

Stages of an output's life, with the evidence required at each:

```
attempt → (external effect) → acceptance → immutability → (restart) reuse
        ↘ failure / indeterminacy → attempt evidence retained (I-6)
```

1. **Attempt.** Before an external effect, the runtime records invocation identity + declared intent (who, what, with which parameters, under which authority). Today's journal records *accepted outputs*; attempt records are a design addition so that "no accepted output" is distinguishable from "no attempt was made". *Addendum refinement (2026-12-22):* for event emission specifically, the Authority's outbox edge case (`CHORD-C1-RESOLUTION-AND-COMMUNICATION-SEMANTICS-ADDENDUM-01.md` §9) subdivides this into five separate facts — output accepted / emission requested / host accepted the emission / delivery attempted / recipient admitted — which a crash before delivery must not conflate. Durable outbox semantics are a host capability, never a universal language guarantee.
2. **Acceptance.** An output is accepted when it passes the existing canonical acceptance semantics. Acceptance is an act of the runtime under existing contracts — **memory providers and Abyss are storage abstractions, never authorities that redefine acceptance** (commission §3.4). A storage provider records and returns accepted facts; it cannot mint, alter or re-classify them.
3. **Immutability.** Accepted outputs are append-only facts; "the result of the first attempt is what you keep" (transcript L2948-2962, class-C external effects: "the runtime cannot safely assume it can reproduce the original result").
4. **Reuse on restart.** A resumed execution consumes accepted outputs instead of re-attempting their effects — the meaning of I-5. This is precisely what makes restart *safe* rather than merely possible.

---

## 4. Communication boundary: emission, delivery, admission

The transcript's diagnostics channel (L3631-3652) is **execution notices** — runtime-observable, non-fatal, never return values, never a keyword. Three *proposed* primitives (function/callback/event/signal/hook are commission-side proposals formalised in D1 §8 and D2 §2; the transcript contains none of them) require a strict three-phase boundary model:

| Phase | Meaning | Who controls | Determinism |
|---|---|---|---|
| **Emission** | The execution declares an occurrence (`event`) or intent/request (`signal`) | Programme, statically declared in the capability manifest (D3 §5) | **Recorded causal ordering** (AR-03 refinement, 2026-12-22, refinement instrument AUTHORITY-CHORD-FUTURE-LANGUAGE-REFINEMENT-AND-OPEN-PROGRAMME-DIRECTION-01): accepted emission decisions carry recorded causal order and attribution where an order is defined by the execution graph; concurrent independent emissions may be partially ordered — no artificial total order is inferred, and physical scheduling/transport order may differ |
| **Delivery** | The host transports the emission to its destination(s) | **Host policy, entirely** — routing, ordering, retention, redelivery, durability | **Nondeterministic by nature** — host policy, never a language guarantee (binding rule R-4 of D1) |
| **Admission** | A `hook` admits an externally-originated communication into the owning execution | Governance + hook contract | Admission is a recorded, attributable act — the moment nondeterminism *enters* durable execution |

### 4.1 Boundary rules

1. **Events and signals never synchronously call back into their originating execution** (commission §3.3). A self-addressed emission that returns synchronously is a violation, detectable and loud.
2. **Hooks admit only communications originating outside their owning execution boundary.** A hook that admits self-originated traffic breaks rule 1 and is a loud failure (see failure-mode matrix §7, row H-6). *Addendum refinement (2026-12-22, Authority C-1 clarification):* the boundary is defined by **execution ownership, not process, machine or organisational location** — a hook MAY receive communications from another execution of the same Scena/Assembly deployment provided they originate outside its owning execution boundary (HOOK-1..HOOK-10 authoritative in `CHORD-C1-RESOLUTION-AND-COMMUNICATION-SEMANTICS-ADDENDUM-01.md` §6).
3. **Correlation is not authority and not implicit continuation.** A correlation id links records; it neither authorises admission nor resumes execution. Resumption of a suspended execution by an externally received signal is possible **only** through the governance admission boundary (G3 of D3 §7) — never as a side-effect of delivery. The mechanism for how (and whether) external signals may request resumption is a future **GOV successor concern** (ND-4 of D6); this model only fixes that it cannot bypass governance. *(AR-04 refinement, 2026-12-22: hook-driven resumption is an optional candidate future model — default proposed behaviour is that admitted communications initiate new independently identified executions; resumption additionally requires an explicit GOV lifecycle contract, durable restart eligibility, a declared continuation and a separate Pause #12 disposition.)*
4. **Host event durability is host policy.** The language declares emission and admission; it does not promise delivery, ordering, retention or redelivery. Programmes requiring delivery guarantees declare them in the capability manifest as *requirements* the host must negotiate (D3 §6-§7) — the manifest still grants no permission.
5. **The moment of admission is the determinism frontier.** Everything before admission is deterministic evidence; everything admitted is external input that must be journaled, attributable and replayable (commission §3.3: "Once external input is admitted into durable execution, accepted decisions and outputs must be attributable and replayable").
6. **Execution notices stay in their lane.** Notices are emitted by the runtime about execution (diagnostics class of transcript L3631-3652); they are not `signal` emissions, not errors, not decisions ("errors ≠ decisions", transcript L3599-3629), and never reach the result/error channels of D3 §8.
7. **Callbacks are triggered by internal execution conditions only (AR-02 refinement, 2026-12-22).** An external event/signal never invokes a callback directly; it enters through a governed hook, and any consequence reaching internal continuation is an admitted internal condition under the owning execution's contract. This is rule 1's boundary expressed on the callback side. Callback distinctness derives from declared owner, trigger, identity, effects and continuation lifecycle — not duration alone (D2 §2.2).

---

## 5. Uncertainty and reconciliation

### 5.1 The core honesty rule

> **No accepted output is not proof that an external effect never happened.**

The transcript's class-C analysis (L2948-2962): for external effects, "the runtime cannot safely assume it can reproduce the original result" — a request may have landed even if no output was accepted. This single asymmetry drives the whole reconciliation design.

### 5.2 Indeterminate outcomes

- `OutcomeUnknown(execution_id)` is a **distinct channel state from `Timeout`** (transcript L3480-3500): a timeout means "the wait elapsed"; outcome-unknown means "the effect may or may not have occurred".
- Four restart possibilities after indeterminacy (transcript L3532-3567), formalised:

| # | Possibility | Handling |
|---|---|---|
| U-1 | Effect occurred, output was accepted before interruption | Restore accepted output (I-5); no re-attempt |
| U-2 | Effect occurred, output not accepted | **Reconciliation**: consult attempt evidence + intent; outcome reconciliation with the external system where it supports idempotency queries; never blind re-attempt |
| U-3 | Effect did not occur | Eligible outstanding work (I-5); safe re-attempt with same invocation identity |
| U-4 | Unknowable | Remains indeterminate; surfaced as `OutcomeUnknown` for authority/governance disposition — never silently resolved |

- Controlling rule: **"Chord must not blindly repeat the operation"** (transcript L3560-3567). Re-attempt is permitted only with invocation identity + intent evidence + declared idempotency or an outcome-reconciliation protocol (I-7).

### 5.3 Reconciliation is evidence, not guessing

A reconciliation act is itself a recorded, attributable runtime act with evidence (what was consulted, what was concluded, under which authority). Silent reconciliation — resolving indeterminacy without a record — is prohibited and would be an integrity failure.

---

## 6. Storage-provider abstraction and the three state classes

### 6.1 Providers are abstractions, not authorities

Memory providers and Abyss store accepted facts (§3.2); they are subject to **canonical acceptance/integrity semantics** (commission §3.4). A provider may be slow, replicated or unavailable — it may never redefine what acceptance means, rewrite accepted outputs, or inject state. This preserves the existing governance/evidence hierarchy regardless of storage backend.

### 6.2 Three state classes (transcript L2923-2962, formalised)

| Class | Definition | Lifetime | Evidence regime | Restart behaviour |
|---|---|---|---|---|
| **A — Immutable computational state** | `let`, `define` publications, pure computation results | Execution-scoped | Recomputable deterministically | Re-derived by re-execution of eligible work |
| **B — Mutable local state** | *Proposed only* (`let mut`, versioned state) — **not adopted**; separate assessment against immutable `let`/`define` contracts (D6 ND-6; transcript L2933-2947, L3199-3201: no shared distributed mutable state) | Would be execution-scoped, versioned | Would require version-history evidence | Would resume from latest version — design only |
| **C — External-effect state** | Effects on the world outside the runtime | Outside the runtime | Attempt + acceptance evidence; never assumed reproducible | Never re-executed blindly; §5 reconciliation |

**Durable accepted outputs are a fourth thing**, not class A: they are computation *results that have crossed the acceptance boundary* — immutable, journaled, reusable without re-execution (I-1..I-5). Local state (A) and versioned state (B, if ever adopted) live inside an execution; durable accepted outputs live across executions. Collapsing these is the classic replay/restart confusion (§7, row H-1).

---

## 6bis. Responsibility allocation

What each layer guarantees (commission §3.5 of the assessment; transcript's compiler/runtime/external split):

| Layer | Guarantees |
|---|---|
| **Compiler** | Static effect correctness (declared classes match usage); declaration-before-execution ("every reference must resolve unambiguously to a declared symbol before execution" — transcript L3223-3245 refinement of declaration-before-use); exhaustive error handling; manifest completeness; atomic publication checking. The compiler can guarantee *language-level properties* — "restart and replay [as] language-level properties rather than merely runtime features" (L3266-3275) — but not external reality. |
| **Runtime** | Journal integrity; acceptance semantics; zero-call replay (I-3/I-4); admission recording; attempt evidence; reconciliation execution (§5.3); enforcement of the emission/delivery/admission boundary (§4). |
| **External systems** | Honest idempotency where declared; truthful reconciliation responses. The runtime can *detect* violation (mismatch between declared idempotency and observed behaviour) and fail loud — it cannot *force* external honesty. |

---

## 7. Failure-mode matrix

Required deliverable. Each row: how the model fails, the detection, the required behaviour.

| ID | Failure mode | Detection | Required behaviour |
|---|---|---|---|
| H-1 | **Replay / restart / new-execution confusion** — replay evidence used to resume work, or a restart recorded as a replay | Lifecycle declaration on every execution record (§2 rule 2) | Loud integrity failure; no laundering of one lifecycle into another |
| H-2 | **Duplicate external effect** — an effect re-attempted after acceptance, or after OutcomeUnknown without reconciliation evidence | Invocation identity + attempt evidence (I-6/I-7); journal/attempt cross-check | Re-attempt blocked unless identity+intent+idempotency/reconciliation protocol present; violation is a loud failure ("must not blindly repeat", transcript L3560-3567) |
| H-3 | **OutcomeUnknown silently resolved** — indeterminacy papered over by guessing or retry | U-4 handling (§5.2) | OutcomeUnknown surfaced for authority disposition; reconciliation only as recorded evidence-bearing acts |
| H-4 | **Tampered journal** — accepted outputs altered, reordered or spliced | Journal integrity checks (as-built evidence-integrity contracts, WS-7 M6) | Verification failure = execution record rejected; tamper is never silently tolerated |
| H-5 | **Host event nondeterminism leaking into accepted outputs** — delivery-side nondeterminism (ordering, redelivery) influencing *what is accepted* | Determinism frontier (§4 rule 5): admission is the only nondeterminism entry point, and admitted input is journaled before use | Accepted outputs must be derivable from (programme + admitted-and-journaled inputs); a non-derivable output is an integrity failure |
| H-6 | **Hook admitting self-originated communication** | Origin check at admission (§4 rule 2) | Loud rejection; correlation id alone never satisfies origin (rule 3) |
| H-7 | **Correlation treated as authority or implicit continuation** | Governance admission boundary (§4 rule 3) | Correlation links records only; resumption requires G3 admission; violation is a governance failure |
| H-8 | **Storage provider redefining acceptance** | Provider abstraction contract (§6.1) | Provider records/returns facts only; acceptance authority stays with the runtime; provider-authored "acceptance" is rejected |
| H-9 | **Effect mis-declared `pure`** | Runtime effect/journal mismatch detection (D3 §4.3 rule 4) | Loud failure; replay of a mis-declared pure function that exhibits effects halts with an integrity error |
| H-10 | **Notices crossing channels** — execution notices treated as signals, errors, or decisions | Channel separation (D3 §8; §4 rule 6) | Notices stay runtime-observable only; cross-channel use is a design violation caught at compile time where declared, runtime otherwise |

---

## 8. What this model does NOT do

- No checkpoint/resume implementation, no durable-journal implementation, no S-2 promotion — Pause #12 binding; the substrate is Phase 4 work requiring separate commissioning (D5).
- No `hook`/`event`/`signal`/`callback` grammar exists; the primitives remain reserved semantics (D2).
- No resumption mechanism for externally-triggered continuation is designed in detail — that is ND-4, a future GOV concern.
- `let mut` and versioned state are not adopted (ND-6).
- Existing contracts untouched: recorded replay keeps its exact current meaning and zero-call guarantee; WS-7 evidence contracts; governance refusal precedence; XM8 (`43060214…`/405/LOCKED); M7 pins; thirteen standing pauses; FCQR statuses unchanged.

**STOP at Authority review.**

---

End of D4.

CHORD-DURABILITY-AND-COMMUNICATION-BOUNDARY-MODEL-01
