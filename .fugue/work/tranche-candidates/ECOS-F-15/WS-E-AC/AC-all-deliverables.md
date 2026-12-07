# AC-D1 — Counterexample Catalogue

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-ASSUMPTION-CHALLENGE-01 (COMMISSIONED) §4 -->
<!-- Review executor session; no authority act is created by this pack. Awaiting Authority disposition. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation
- **Status:** RECOMMENDED — AWAITING AUTHORITY DISPOSITION
- **Assumption under test:** `Stimulus → Signal → Handler → Candidate → Governance → Evolution` as a universal behavioural law
- **Method:** attempted falsification. The catalogue seeks concrete cases where `Signal → Handler → Outcome` terminates **without** Candidate, Governance, or Evolution. Corpus-silent items are marked SILENT — never inferred into existence.

---

## 1. Primary finding (stated up front)

**Falsification succeeds.** The strongest counterexamples come from the challenged model's own source documents:

1. **The WS-E-SR review itself.** Behaviour Flow Matrix row BF-9 (Discovery telemetry, `WS-E-SR-D2` §2) records as its evolution consequence: *"None — telemetry never feeds admissibility"* (DP-2=A; ADR-0131). A flow already reviewed under the universal chain terminates at the handler with no candidate, no governance, no evolution. The universal framing was overreach even in the proposing pack.
2. **The realised dispatcher.** `DispatchOutcome` (delivered / failed / Unrouted — `lattice/internal/stimulus/dispatch.go`) is a **closed outcome space containing non-governed outcomes by design**. `Unrouted` terminates with no candidate path at all; `failed` terminates as a typed record after bounded retries (RET-1..4).
3. **SCR-9-2.** The closed handling rule for the ST-9 machinery plane mandates *exactly one of* REVAL request / lifecycle record / both / typed failure. Two of the four permitted resolutions (lifecycle record only; typed failure) are terminal — doctrine's own flagship closed-handling rule does not require candidacy.
4. **The realised handler contract.** HR-3 as written in `WS-E-SR-D4` §1 already permits handler outputs of *candidates, requests, records, or telemetry*. Three of the four permitted kinds terminate without governance intake. The contract was drafted universal-chain-compatible and still could not avoid admitting terminal outcomes.

## 2. Catalogue (commission §4 illustrative list, evaluated)

Each row: where the behaviour lives, which family serves it, what outcome class it terminates in (per AC-D2 §3 classification), and its grounding. "Grounding" cites ratified doctrine or marks the corpus SILENT.

| # | Behaviour | Signal → Handler → Outcome (terminal?) | Family / handler class | Outcome class | Grounding |
|---|---|---|---|---|---|
| CX-1 | **Tracing** | Dispatch/execution traces recorded per handler; terminate at the trace store | F-5 Runtime / Observer | Observational | SRP-3/CONC-1 boundedness; `DispatchOutcome` recording; ADDENDUM-05 §2 (record → interpret → evaluate) |
| CX-2 | **Metrics** | Counters/summaries of dispatch outcomes and handler latency; terminate | F-5 Runtime / Observer | Observational | ADR-0131 (telemetry posture; never feeds admissibility); F12-FC2 deferral |
| CX-3 | **Telemetry (general)** | Envelope-level observation telemetry; terminate | F-1/F-5/F-7 / Observer | Observational | IA-06.13/.14 (stimuli transient, never durable behavioural history by themselves) |
| CX-4 | **Replay Monitoring** | Progress/health of replay executions; terminate | F-8 Replay / Observer | Observational | DG-10 RO-1..RO-5; RAT-B4-3-15 (order-preserving re-dispatch) |
| CX-5 | **Replay Completion** | `REPLAY_COMPLETED` with RO-1..RO-5 assignment recorded; terminate — replay must never mutate the knowledge plane | F-8 Replay / Router | Observational | DG-10 replay outcomes; G-R1..G-R12; ADDENDUM-05 §7 (carriage preserved, history never re-produced) |
| CX-6 | **Audit Recording** | Outcome/lineage records of handler executions; terminate | F-8 Replay / Observer | Observational | DP-DA-F (lineage recorded without requiring candidacy); RET-2 (idempotent, no duplicate artefacts) |
| CX-7 | **Handler Failure Recovery** | Bounded retries then typed failure record; terminate | F-5 Runtime / Router | Operational | RET-1..4; `DispatchOutcome: failed`; SCR-9-2 typed-failure pattern |
| CX-8 | **Dead Letter Processing** | Unroutable signals recorded (`DISPATCH_UNROUTED`) into a bounded failure ledger; terminate — disposition of a dead signal is a recorded operational act, not a governance petition | F-5 Runtime / Router | Operational | `DispatchOutcome: Unrouted` (closed space, nothing silently dropped); HM-4 (zero-or-many handlers per type is legal posture) |
| CX-9 | **Health Monitoring** | Runtime/dispatch health signals; terminate | F-5 Runtime / Observer | Observational | SRP-3 (bounded dispatcher); F-MB44-A failure disclosure posture |
| CX-10 | **Alerting** | Threshold-breach notifications to operators; terminate at notification | F-5 Runtime / Router | Operational | Corpus SILENT on a dedicated alerting surface — classified conditionally; delivery of alerts is a consumer concern (WS-F); no candidate/governance required |
| CX-11 | **Security Monitoring / Security Watches** | Watch outcomes recorded; terminate | *No ratified family* | Observational (conditional) | Corpus SILENT — no ratified security-watch surface exists in F:15. If later commissioned, it classifies Observational/Operational with prohibited knowledge-plane effects; routed to Future Concern (see AC-D6 §4) |
| CX-12 | **Runtime Diagnostics** | Diagnostic capture of handler/route state; terminate | F-5 Runtime / Observer | Observational | CXL-1..3 (context honesty); CONC-2 (explicit outcomes) |
| CX-13 | **Usage telemetry without evidence consumption** | Usage signal observed and recorded; no IA-08 evidence carriage occurs for that emission | F-1 Usage / Observer | Observational | IA-06.13 (transient); F5 (reinforcement is evidence *vocabulary*, not an obligation) |
| CX-14 | **Governance-act observation** | `GOVERNANCE_ACT_OBSERVED` recorded as telemetry/lifecycle record; terminate — the act already happened; the signal only sees it | F-6 Governance / Governance Notifier | Observational + Governed (record) | DP-DA-C; BF-3 in WS-E-SR-D2 (evolution consequence: *recorded, never caused*) |
| CX-15 | **Threshold monitoring (runtime plane)** | Runtime health thresholds breached → alert/failure record; terminate | F-5 Runtime / Router | Operational | RET-1..4; closed outcome space |
| CX-16 | **Threshold monitoring (confidence plane) — the contrast case** | T-channel threshold crossed → Re-Evaluation Candidate created | F-4 Review / Candidate Producer | Candidate | WS-B-1-D1/D2 (T-1..T-5); DP-3=B; MUT-5 |

**CX-16 is the control row that completes the falsification:** the *same activity* (threshold monitoring) classifies Candidate on the knowledge plane (confidence channels) and Operational on the runtime plane (health thresholds). What separates them is not the activity but **which plane the outcome lands on**. The universal chain is therefore not a law about behaviour; it is the specialised law of the **knowledge-evolution plane**.

## 3. Catalogue discipline

- Every terminal outcome above is **recorded** — none is silent. Falsifying the universal chain does not falsify the closed-outcome discipline (HR-1); it refines it (AC-D5).
- No counterexample mutates the knowledge plane. That is the invariant the corpus actually protects (IA-06 §11.3; IA-05 §11.2; SR-5; MUT-1..8) — not candidacy.
- The catalogue is illustrative-complete for the commission's list plus estate-grounded additions (CX-13..CX-16); new families would repeat the method, not reopen it.

## 4. Acceptance contribution

Satisfies commission §4 (Counterexample Search) and feeds AC-D2 (assessment) and AC-D3 (family outcome matrices).

*End of AC-D1.*
# AC-D2 — Universal-Chain Assessment

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-ASSUMPTION-CHALLENGE-01 (COMMISSIONED) §§2–3, 8 -->
<!-- Review executor session; no authority act is created by this pack. Awaiting Authority disposition. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation
- **Status:** RECOMMENDED — AWAITING AUTHORITY DISPOSITION
- **Inputs:** `AC-D1-counterexample-catalogue.md` (falsification evidence); WS-E-SR report + D1–D8; DG-03/04/05/10; IA-05/06/07/08; ST-9/SCR-9-2; ADR-0131/0136; WS-B-1-D1/D2/D3

---

## 1. Determination

**The chain `Stimulus → Signal → Handler → Candidate → Governance → Evolution` is NOT universal. It is specialised.**

It is the governing law of exactly one behavioural pathway: **knowledge-plane evolution**. Behaviour in general is governed by the broader law:

```text
Stimulus → Signal → Handler → Outcome (recorded, classified, closed)
```

with `Candidate → Governance → Evolution` as one specialised branch of the outcome space.

The falsification evidence (AC-D1 §1) is internal to the challenged model's own sources: the SR pack's own flow BF-9, the realised dispatcher's closed outcome space, SCR-9-2's own resolution set, and the HR-3 contract as drafted. The corpus does not merely *permit* terminal outcomes; several ratified surfaces **require** them.

## 2. The four core questions (BR-1..BR-4, answered without ambiguity)

| Question | Answer | Grounding |
|---|---|---|
| **BR-1 — Must every signal produce a Candidate?** | **No.** Observational and Operational outcomes terminate at the handler without candidacy (AC-D1 CX-1..CX-15). SCR-9-2's own closed set permits lifecycle-record-only and typed-failure resolutions. IA-06.13 makes stimuli transient by default; candidacy is the exception that ratified doctrine grants to specific families. | SCR-9-2; IA-06.13; ADR-0136 D1; `dispatch.go` |
| **BR-2 — Must every signal reach Governance?** | **No.** Governance intake is reached only by outcomes of the Candidate class (and by doctrine-mandated requests, e.g. SCR-9-2 REVAL). Observational/Operational outcomes are governed by *rules*, not by *decisions*: their admissibility, shape and recording are fixed in advance by ratified closed sets. This is the decisive architectural distinction — governance-by-rule vs governance-by-decision. | SCR-9-2; ADR-0131; DP-2=A; DP-UE-C |
| **BR-3 — Must every signal cause Evolution?** | **No.** Evolution (governance-executed succession over immutable history) occurs only downstream of a governance decision. Most behavioural outcomes by volume — telemetry, audit, replay, failure handling — cause none. | MUT-1..8; DP-3=B; DG-10 §16 ("Governance decides. Lattice persists.") |
| **BR-4 — Are there valid behavioural outcomes that terminate earlier?** | **Yes — and they are first-class.** Terminal outcomes are valid iff: (a) recorded — never silent (HR-1, `DispatchOutcome`); (b) classified inside a closed outcome set; (c) knowledge-plane-inert (IA-06 §11.3; IA-05 §11.2); (d) replayable, auditable, explainable (SR review D6 requirements). Validity does not require candidacy; it requires recorded closure. | AC-D1 §3; WS-E-SR-D6 |

## 3. Per-family determination (commission §3: Required / Optional / Invalid)

For each WS-E-SR-D1 family, is the evolution chain `Candidate → Governance → Evolution` **Required** (family contract demands candidacy), **Optional** (family may terminate locally or produce candidates), or **Invalid** (the chain must not be applied to this family's outcomes as a requirement or default)?

| Family | Determination | Reason (grounding) |
|---|---|---|
| F-1 Usage | **Optional** | Usage may carry evidence toward maturity (BF-1) or terminate as telemetry (CX-13). Reinforcement is evidence vocabulary, not an obligation (F5; IA-06.13). |
| F-2 Interpretation | **Optional** | Carriage is mandatory (DP-UE-C lossless projection); candidacy is type-dependent — `DERIVED_ASSERTION_PRODUCED`/`DISSONANCE_DETECTED` feed candidate paths, `UNDERSTANDING_COMPLETED` primarily observes. |
| F-3 Lifecycle | **Optional** — by doctrine's own closed set | SCR-9-2 permits REVAL request (candidate path), lifecycle record only (terminal), or typed failure (terminal). The machinery plane was designed with non-evolution resolutions. |
| F-4 Review | **Required** | The family's ratified purpose is review candidacy (ADR-0136 D1: signals → review candidacy only). A Review signal that terminates as mere telemetry with no candidacy would defeat its family contract. Idempotent de-duplication (RET-2) records the collapse rather than terminating silently. |
| F-5 Runtime | **Invalid** | Runtime health, failures and routing are operational concerns. A runtime signal producing a knowledge candidate is a category error — runtime-plane concerns escalate by *emitting a new stimulus* (which may be an F-4 signal), never by self-candidacy. |
| F-6 Governance | **Optional** | Observation of governance acts terminates locally (CX-14); records may later feed review as *new stimuli*, but the observation itself never self-candidatises an already-executed act. |
| F-7 Discovery | **Invalid** | Discovery outcomes are telemetry only and must never feed admissibility (DP-2=A; ADR-0131). A candidate-producing discovery outcome is prohibited by doctrine. |
| F-8 Replay | **Invalid** | Replay must be side-effect-free on the knowledge plane (G-R1..G-R12; ADDENDUM-05 §7). Outcomes terminate as RO-classified records; discrepancies discovered during replay surface as **new stimuli**, not as replay-signal candidates. |

**Summary shape:** Required: 1 of 8 (Review). Optional: 3 (Usage, Interpretation, Lifecycle). Invalid: 3 (Runtime, Discovery, Replay) + Governance Optional. A "universal" law that is invalid for three of eight families and required for one is not a law — it is a branch.

## 4. Why the SR review over-generalised (honest accounting)

The WS-E-SR chain was derived for **evolution behaviour specifically** (the commission's core question there was "is WS-E an Evolution Engine?"). Two drafting choices carried it beyond its jurisdiction: (a) the D2 preamble said "all flows below instantiate the canonical chain", which BF-9 then contradicted; (b) HR-3's phrase "producing governed outcomes" conflated *governed* (by decision) with *governed* (by rule). The behavioural architecture was never wrong about the knowledge plane — it was wrong to claim jurisdiction over the whole plane. This pack corrects the claim, not the architecture (AC-D5/D6).

## 5. Commission §8 verdict

Of the two defensible conclusions offered:

- ~~"The current model is universal"~~ — **indefensible** (AC-D1 §1; three families Invalid).
- **"The current model is specialised and a broader model is required"** — **defended** (§1–§3 above).

The broader model is `Stimulus → Signal → Handler → Recorded Outcome` with a closed, family-governed outcome classification (AC-D3) and the evolution branch retained intact for the knowledge plane (AC-D5).

## 6. Authority-intent conformance (commission §9)

The revised model is **more replayable** (every terminal outcome recorded and classified), **more auditable** (closed outcome sets per family), **more minimal** (no forced candidacy — candidacy only where doctrine grants it), and **more correct** (each outcome class carries exactly the obligations its plane requires). It favours architectural truth over preservation of the previously proposed structure — including our own.

*End of AC-D2.*
# AC-D3 — Signal Family Outcome Matrix

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-ASSUMPTION-CHALLENGE-01 (COMMISSIONED) §5 -->
<!-- Review executor session; no authority act is created by this pack. Awaiting Authority disposition. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation
- **Status:** RECOMMENDED — AWAITING AUTHORITY DISPOSITION
- **Inputs:** `AC-D2` §3 (per-family chain determinations); `WS-E-SR-D1` (families F-1..F-8); `WS-E-SR-D2` (prohibitions); outcome classification per `BR-D2`/AC-D5 §2 (Observational / Operational / Candidate / Governed + the Recording invariant)

---

## 1. Determination (commission §5)

**YES — Signal Families should define Permitted, Required and Prohibited outcomes for all signal types within the family.** This extends the derivation authority established in WS-E-SR-D1 §5 (family → type, handler signature, replay projection, audit class) with a fifth governed dimension: **the outcome space**. The family is the correct unit because it is the doctrine-anchored grouping: each family's permitted outcomes cite the clauses that created the family.

Two cross-cutting invariants apply to every family and are not repeated per row:

- **Recording (R):** every outcome is recorded — no silent termination, no hidden state (HR-1; `DispatchOutcome`; SRP-3).
- **Closure (C):** each family's outcome space is closed; anything not Permitted is Prohibited, and a type outside its family's space is a conformance failure at registration (extends WS-E-1 family-conformance check).

## 2. Family outcome matrix

| Family | Permitted outcomes | Required outcomes | Prohibited outcomes | Grounding |
|---|---|---|---|---|
| **F-1 Usage** | Observational (usage telemetry, evidence vocabulary) | Recording of each emission (R) | Knowledge-plane mutation; operational mutation; governance acts by the signal | IA-05 §11.2; IA-06.13; F5 |
| **F-2 Interpretation** | Observational (carriage telemetry) · Candidate (derived-assertion, dissonance paths) | Lossless carriage preservation (ADDENDUM-05 §7); DP-ID-E attribution | Interpretation by the signal (ST-2 correction); mutation; admissibility feedback | DP-UE-C; SIG-3; DP-ID-E |
| **F-3 Lifecycle** | Exactly the SCR-9-2 closed set: Governed (ECOS-LIFECYCLE record) · Candidate (REVAL request) · Operational (typed failure) | Exactly-one resolution per execution (SCR-9-2) | Anything outside the closed set; silent outcomes | ST-9; SCR-9-2; SIG-4 |
| **F-4 Review** | Candidate (review candidacy — the family's contract) · Observational (recording of the observation itself) | **Candidacy or recorded de-duplication** — a Review signal resolves to a candidate or to a recorded collapse (RET-2), never to unrecorded silence | Governance execution by the handler; decay/promotion/re-eval mutation; local unrecorded termination | ADR-0136 D1; DP-3=B; RET-2 |
| **F-5 Runtime** | Observational (traces, metrics, health, diagnostics) · Operational (typed failure, dead-letter ledger, retries, alerts) | Recording; closed outcome space (delivered / failed / Unrouted) | **Candidacy** (category error — escalate by new stimulus, e.g. F-4, never self-candidacy); knowledge-plane effects; unbounded state | SRP-3/CONC-1; RET-1..4; HM-4 |
| **F-6 Governance** | Observational (act telemetry) · Governed (lifecycle records of executed acts) | Recording with act reference and preserved attribution | Self-candidacy of an executed act; ranking/scoring; mutation | DP-DA-C; ADR-0136 four-family set; IA-05 §11.2 |
| **F-7 Discovery** | **Observational only** | Recording (when the family is activated — Future WS-E) | **Everything else**: candidacy, operational effects, any feedback into admissibility | DP-2=A; DP-V10; ADR-0131 |
| **F-8 Replay** | Observational (RO-1..RO-5 outcome records, audit trails) · Operational (replay orchestration, bounded re-dispatch) | Source discipline (Historical/Replay never conflated); order preservation (RAT-B4-3-15) | **Candidacy and mutation** — replay is side-effect-free on the knowledge plane; discrepancies surface as new stimuli | G-R1..G-R12; ADDENDUM-05 §7; DG-10 |

## 3. Reading the matrix

1. **Permitted ≠ mandatory.** Permitted outcomes are the family's legal space; Required names what each execution must resolve to (most families require only Recording).
2. **F-4 is the sole Required-candidacy family** — this is the precise sense in which the SR chain survives: as the contract of the Review family, not of behaviour in general.
3. **Prohibitions are load-bearing.** F-5/F-7/F-8 prohibit candidacy for distinct doctrinal reasons (category error, admissibility purity, replay side-effect-freedom). Three independent grounds for the same prohibition is strong evidence the prohibition is architectural, not incidental (AC-D2 §3).
4. **Escalation path preserved.** Where an operational or observational outcome reveals something doctrinally reviewable, the escalation is always: **new Stimulus → new Signal** (correct family) — never the original handler self-elevating. This keeps the chain acyclic and keeps every escalation lineage-traceable (DP-DA-F).

## 4. Conformance consequences for WS-E

- Handler registration (WS-E-1) must verify a handler's declared outcome class(es) against its family's matrix — the conformance check gains an outcome-space dimension.
- Any handler needing an outcome outside its family's Permitted set must be reclassified to the family that permits it, or the family must be extended by a reviewable act. Neither is done silently.

## 5. Acceptance contribution

Satisfies commission §5 (Signal Family Reassessment) and feeds AC-D4 (handler outcome matrix) and AC-D5 (revised model).

*End of AC-D3.*
# AC-D4 — Handler Outcome Matrix

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-ASSUMPTION-CHALLENGE-01 (COMMISSIONED) §6 -->
<!-- Review executor session; no authority act is created by this pack. Awaiting Authority disposition. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation
- **Status:** RECOMMENDED — AWAITING AUTHORITY DISPOSITION
- **Inputs:** `WS-E-SR-D4` (handler classes and contract HR-1..HR-7); `AC-D3` (family outcome matrices); outcome classification per AC-D5 §2

---

## 1. Per-class assessment (commission §6 fields)

The four handler classes from WS-E-SR-D4 §2 survive the challenge **with amended output contracts**. "May Terminate Locally" means the execution completes with a recorded outcome and no governance intake — always lawful within the class's family matrix, never silent.

| Class | Input | Output (amended) | May Produce Candidate? | Requires Governance? | May Terminate Locally? |
|---|---|---|---|---|---|
| **Observer** | Cloned immutable `SignalEnvelope` (HR-2) | Recorded Observational outcome: telemetry, evidence carriage, traces, metrics | **No** — by class definition; evidence carriage ≠ candidacy (candidacy happens in the consuming family, via a new signal if needed) | No — outcomes are rule-governed | **Yes** — its normal resolution |
| **Candidate Producer** | Cloned envelope + family-specific context (T-channel refs, conflict digests) | Recorded Candidate outcome with mandatory lineage (HR-4/HR-5) | **Yes** — its defining purpose; may also record de-duplication (RET-2) | **Yes** — every candidate must be disposed by governance intake (DP-DA-F; DP-3=B); failure to dispose is a governance-plane concern, not handler licence | No — except as typed failure (Operational) after bounded retries |
| **Router** | Cloned envelope + typed identity / routing key | Recorded resolution of a **closed set** (SCR-9-2-style: request / record / both / typed failure; or dispatch outcome) | Conditionally — REVAL requests within closed sets (F-3) | Conditionally — only for the request/record resolutions the closed set directs to governance | **Yes** — typed-failure and record-only resolutions terminate locally |
| **Governance Notifier** | Cloned envelope + governance-act reference | Recorded Governed/Observational outcome: lifecycle record of the executed act, act telemetry | No — it observes executed acts; escalation is by new stimulus | No — the governance already occurred upstream | **Yes** — always |

## 2. Per-handler rows (candidate production set from WS-E-SR-D4 §3, reclassified)

| Handler | Was (SR-D4 class) | Amended classification | Candidate? | Governance intake? | Local termination? |
|---|---|---|---|---|---|
| `MATURITY-EVIDENCE` | Observer | Observer — unchanged | No (carries evidence; IA-08 consumes) | No | Yes |
| `REEVAL-CANDIDATE` | Candidate Producer | Candidate Producer — unchanged | Yes | Yes (candidate disposal) | No (typed failure only) |
| `GOVERNANCE-OBSERVER` | Governance Notifier | Governance Notifier — unchanged | No | No | Yes |
| `REPLAY-AUDIT` | Router | Router — unchanged | No | No | Yes |
| `LIFECYCLE-ROUTER` | Router | Router — unchanged | Conditionally (SCR-9-2 REVAL request) | Conditionally | Yes (record-only / typed failure) |
| `DISSONANCE-CANDIDATE` | Candidate Producer | Candidate Producer — unchanged | Yes | Yes | No (typed failure only) |
| *(new)* `DEAD-LETTER` | — | Router — operational ledger for `DISPATCH_UNROUTED` / typed failures (CX-8) | No | No (disposition is recorded operational act; resurrection is by new stimulus) | Yes |

The `DEAD-LETTER` handler formalises what `DispatchOutcome: Unrouted` already records; it is **new scope** (AC-D6 §2).

## 3. Class-level contracts (amendments to HR-1..HR-7)

1. **HR-1 (Closed handling) — retained, retitled:** every handler execution resolves to exactly one outcome of a **closed, family-matrixed set** and records it. "Governed outcome" → "recorded, classified outcome". The SCR-9-2 generalisation stands; only the vocabulary narrows correctly.
2. **HR-3 — amended:** handler outputs are **recorded outcomes of the closed classification** — Observational, Operational, Candidate, or Governed — per the handler's family matrix (AC-D3). The old wording ("candidates, requests, records, or telemetry") already admitted three of the four classes; this makes the space explicit and closed.
3. **HR-4/HR-5 (lineage, attribution) — unchanged and extended:** lineage attaches to *all* recorded outcomes, not only candidates; an unrecorded terminal outcome is a conformance failure.
4. **HR-6 (idempotent replay) — unchanged.**
5. **New HR-8 (escalation discipline):** a handler never self-elevates its outcome class. Cross-family escalation is by emitting a new Stimulus/Signal into the family that permits the target outcome (AC-D3 §3.4) — keeps chains acyclic and lineage-complete.

## 4. What does NOT change

- The four-class taxonomy of handlers; the realised `SignalHandler`/`Dispatcher` interfaces; RET/CXL/SRP bindings; the six-handler production set (plus one new operational handler).
- The knowledge-plane chain itself: `Candidate → Governance → Evolution` is untouched where it applies — falsifying universality strengthens, not weakens, the evolution branch's integrity (candidacy is now the *exception*, doctrine-granted, family-bounded).

## 5. Acceptance contribution

Satisfies commission §6 (Handler Signature Reassessment) and feeds AC-D5/AC-D6 and BR-D2/D5.

*End of AC-D4.*
# AC-D5 — Revised WS-E Behaviour Model

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-ASSUMPTION-CHALLENGE-01 (COMMISSIONED) §§7–8 -->
<!-- Review executor session; no authority act is created by this pack. Awaiting Authority disposition. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation
- **Status:** RECOMMENDED — AWAITING AUTHORITY DISPOSITION
- **Inputs:** AC-D1 (falsification), AC-D2 (assessment), AC-D3 (family outcome matrices), AC-D4 (handler outcome matrix); WS-E-SR-D1/D2/D4/D6

---

## 1. The revised model

```text
UNIVERSAL LAW (all behaviour):

    Stimulus → Signal → Handler → Outcome
                                   (recorded, classified, closed)

SPECIALISED BRANCH (knowledge-plane evolution only, family-permitted):

    ... → Outcome: Candidate → Governance → Evolution
```

**The universal chain is `Stimulus → Signal → Handler → Outcome`.**
**The evolution chain `Candidate → Governance → Evolution` is a specialised, doctrine-granted branch** — required for the Review family, optional where families permit candidacy, invalid for Runtime, Discovery and Replay (AC-D2 §3).

## 2. The outcome classification (adopted for BR-D2)

Four classes, two cross-cutting invariants. The commission's proposed taxonomy (BR §4) is adopted with sharpened definitions; no fifth class is added.

| Class | Definition | Knowledge plane | Governance relation | Examples (AC-D1 rows) |
|---|---|---|---|---|
| **Observational** | Recorded observation of the system for humans and downstream consumers; no effect on any durable behaviour | Inert | Governed by **rule** (closed sets, ADR-0131 posture) | Tracing, metrics, telemetry, replay monitoring, audit records, diagnostics (CX-1..CX-6, CX-9, CX-12..CX-14) |
| **Operational** | Bounded self-executed act keeping the behavioural machinery healthy, under pre-ratified closed rules | Inert | Governed by **rule** (RET-1..4; SCR-9-2 typed failures; `DispatchOutcome`) | Handler failure recovery, dead-letter processing, alerts, replay orchestration, runtime threshold response (CX-7, CX-8, CX-10, CX-15) |
| **Candidate** | A proposition placed into governance intake, with mandatory lineage, awaiting decision | Loads the knowledge plane | **Requires governance by decision** — every candidate must be disposed | Re-Evaluation Candidates, Dissonance/Transition Candidates, Review Candidates, SCR-9-2 REVAL requests (CX-16) |
| **Governed** | A durable record of an executed governance act, or a record materialised under a doctrine-mandated closed rule | Reflects the knowledge plane | **Is** governance (already decided) or doctrine-mandated | ECOS-LIFECYCLE records, `ENGRAM_PROMOTED_OBSERVED` lifecycle records (CX-14) |

**Invariants (apply to every class):**

- **Recording (R):** every outcome is recorded — unrecorded termination is a conformance failure (HR-1; `DispatchOutcome`; SRP-3).
- **Closure (C):** every family's outcome space is closed and matrixed (AC-D3 §2); conformance is checked at handler registration.

**Why not a fifth class ("Failure")?** Typed failures are bounded operational acts with pre-ratified shape (RET-1..4; SCR-9-2 typed-failure pattern). Separating them would fragment audit and imply failures escape classification — exactly the hidden-state posture the corpus forbids. A failure is an Operational (or, where SCR-9-2 mandates, Governed-record) outcome that happens to report a fault. The failed/Unrouted outcomes are already first-class members of the realised `DispatchOutcome` space.

**Why not "Governed" merged into "Candidate"?** The distinction is temporal and authoritative: a Candidate **awaits** a decision; a Governed outcome **records** a decision already taken (or a rule-mandated materialisation). Merging them would make telemetry of executed acts look like open petitions — a category error with real audit consequences.

## 3. Relationship to the ratified corpus — nothing is broken

- **The binding statement survives verbatim:** *"Stimulus records observation. Understanding interprets observation. Governance evaluates consequences."* (ADDENDUM-05 §2). The revised model adds the previously unstated completion: **and not every observation requires evaluated consequences.** Governance evaluates the consequences that doctrine routes to it.
- **IA-06 §11.3 / IA-05 §11.2** (no direct modification) were the corpus's real universal invariants all along — they are plane invariants, not chain invariants. The revised model promotes them to exactly that role.
- **SCR-9-2, `DispatchOutcome`, RET-1..4, DP-UE-C, ADR-0131** all already behave as the revised model prescribes; no realised code or ratified clause contradicts it. The challenge corrects our recommendation, not the estate.

## 4. What the revised model preserves from WS-E-SR

| Preserved | Because |
|---|---|
| Canonical evolution chain for the knowledge plane | It is the *specialised branch*, intact: Candidate → Governance → Evolution |
| Signal Family as primary behavioural abstraction (D1) | Gains a dimension: families now govern outcome spaces too (AC-D3 §1) |
| Handler classes and production set (D4) | Output contracts amended, structure unchanged (AC-D4) |
| Replay/audit/explain requirements (D6) | Strengthened — terminal outcomes are now explicitly recorded and classified |
| All prohibitions (D2 §3, D7 §3) | Reaffirmed; some sharpened (F-5/F-7/F-8 candidacy prohibitions) |

## 5. Acceptance contribution

Satisfies commission §§7–8 (Revised Model; §8 verdict: **specialised + broader model required** — defensible, see AC-D2 §5). Feeds AC-D6 (scope impact) and the BR pack (BR-D1..D5), which is dispositioned by this pack's conclusions.

*End of AC-D5.*
# AC-D6 — WS-E Scope Impact Assessment

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-ASSUMPTION-CHALLENGE-01 (COMMISSIONED) — impact of AC-D1..D5 on the WS-E-SR scope recommendation -->
<!-- Review executor session; no authority act is created by this pack. Awaiting Authority disposition. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation
- **Status:** RECOMMENDED — AWAITING AUTHORITY DISPOSITION
- **Inputs:** AC-D1..D5; WS-E-SR-D1..D8 (`../WS-E-SR/`)

---

## 1. Net effect on the WS-E-SR recommendation

The scope review's **architecture survives; its universality claim does not.** The SR recommendation ("YES — WS-E is an Evolution Engine") remains valid **for the knowledge-evolution branch**, which is where WS-E's commission (Engram Maturity · Derived Assertions · Re-Evaluation · Confidence-Aware Retrieval · Interpretive Discovery) actually lives. The amendments below re-scope the behavioural *plane* that branch runs on.

No WS-E-SR deliverable is invalidated. Six require amendment; the remaining two stand as written.

## 2. Amendment register

| SR artefact | Impact | Amendment (RECOMMENDED) |
|---|---|---|
| **D1 Signal Family Inventory** | Extended | Derivation authority gains a fifth dimension: families govern **outcome spaces** (Permitted/Required/Prohibited per AC-D3 §2). Inventory text otherwise stands. |
| **D2 Behaviour Flow Matrix** | Amended | Preamble reworded: flows instantiate the **universal law** `Stimulus → Signal → Handler → Outcome`, with the evolution branch as the specialised pathway. BF-9's "None" consequence is confirmed correct and becomes the exemplar, not the exception. CX-8 (dead-letter) added as a flow. |
| **D3 Signal Type Catalogue** | Minor | Each type's "Expected behaviour" cell gains its outcome class per its family matrix. No type added or removed. |
| **D4 Handler Signature Catalogue** | Amended | HR-1 retitled (recorded, classified outcome); HR-3 rewritten per AC-D4 §3.2; HR-8 (escalation discipline) added; `DEAD-LETTER` handler added to the production set (operational Router). |
| **D5 Evolution Ownership Matrix** | Unchanged | Concerns remain doctrine-owned; the matrix already described hybrid governance-driven execution — the challenge confirms candidacy/decision/execution as the *specialised branch*. |
| **D6 Replay & Audit Requirements** | Strengthened | Terminal outcomes (Observational/Operational) are explicitly within replay/audit/explain scope; RA-5 (Runtime) and RA-8 (Replay) gain the dead-letter ledger and outcome-class recording requirements. |
| **D7 Recommended Scope** | Amended | See §3. |
| **D8 Recommended Roadmap** | Amended | See §4. |

## 3. Scope changes (D7)

**Added to Core WS-E:**

1. **Outcome classification formalisation** — the four classes + Recording/Closure invariants (AC-D5 §2) adopted into the WS-E-1 governing model.
2. **Family outcome matrices** — Permitted/Required/Prohibited per family (AC-D3 §2) as part of the family-conformance check.
3. **`DEAD-LETTER` handler** — operational ledger for `DISPATCH_UNROUTED`/typed failures, formalising the realised closed outcome space (CX-8). Small, but it is the estate's dead-letter surface and belongs in the production set.

**Added to Future Concern:**

4. **Security monitoring / security watches** — corpus SILENT; no ratified security surface exists in F:15 (CX-11). If the Authority ever commissions one, it classifies Observational/Operational with prohibited knowledge-plane effects — but commissioning it is outside this review.
5. **Alerting surface** — the *outcome* class exists (Operational), but a dedicated alerting delivery surface is corpus SILENT; alert delivery remains a WS-F consumer concern until commissioned.

**Unchanged:** all nine original Core items (handlers, candidate machinery, RS-16 decision surfaces, replay execution, T-2 retrieval, audit trail, etc.); WS-F/WS-S consumer postures; the prohibited-scope list (reaffirmed and sharpened).

## 4. Roadmap changes (D8)

- **WS-E-1** gains: outcome-classification adoption + family outcome matrices in the conformance check.
- **WS-E-2** gains: `DEAD-LETTER` handler in the production set; handler declarations of outcome class verified against family matrices.
- **WS-E-3..E-7**: unchanged in content; WS-E-6 (replay execution) now explicitly records outcome classes for terminal outcomes (RA-5/RA-8 additions).
- Sequencing principle amended: *"candidacy before decision, decision before execution, replay throughout"* becomes *"**recording throughout**; candidacy before decision; decision before execution"* — terminal outcomes no longer wait on the evolution branch.

## 5. Risks the challenge retires (and one it creates)

- **Retired:** the risk that WS-E would force every operational/observational signal through governance intake — an over-governed, un-minimal behavioural plane the Authority explicitly signalled against (§9 intent).
- **Retired:** ambiguity in BF-9-class flows.
- **Created (manageable):** outcome-class misdeclaration at handler registration. Mitigated by the WS-E-1 conformance check; residual risk is low because the four classes are total over the realised outcome space (`DispatchOutcome` + SCR-9-2 + candidate intake + governance records).

## 6. Acceptance contribution

Closes the commission: the challenge's effect on WS-E scope is enumerated, bounded, and requires **no reopening of any closed gate** — every amendment cites ratified doctrine already in force.

*End of AC-D6.*
