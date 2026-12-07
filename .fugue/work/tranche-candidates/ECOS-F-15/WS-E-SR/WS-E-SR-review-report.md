# WS-E Scope Review — Behaviour Realisation Architecture & Scope Review

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-SCOPE-REVIEW-01 (COMMISSIONED) -->
<!-- Review executor session; no authority act is created by this pack -->
<!-- Candidate location: .fugue/work/tranche-candidates/ECOS-F-15/WS-E-SR/ (promotion only by Authority disposition) -->
<!-- AMENDED 2026-12-07: the canonical chain in §1.1 was superseded by AUTHORITY-ECOS-F-15-WS-E-ARCHITECTURE-DISPOSITION-01 and AUTHORITY-ECOS-F-15-WS-E-RETENTION-DISPOSITION-01 — the governing behavioural law is Stimulus → Signal → Handler → Classified Outcome, with the evolution chain (Correction 1) valid as a specialised branch. Deliverables D1–D8 amended per the approved change register (RETENTION-DISPOSITION-01 §9); see AMENDMENT-REGISTER-APPLICATION.md. -->

- **Authority:** ECOS Authority
- **Commission:** AUTHORITY-ECOS-F-15-WS-E-SCOPE-REVIEW-01
- **Programme:** ECOS-F:15 Understanding Realisation (OPEN · ACTIVE-TRANCHE)
- **Status:** REVIEW COMPLETE — behavioural model superseded and adopted per ARCHITECTURE-DISPOSITION-01 and RETENTION-DISPOSITION-01; D1–D8 amended per the approved change register (RETENTION-DISPOSITION-01 §9)
- **Deliverables:** WS-E-SR-D1 … WS-E-SR-D8 (this directory)
- **Evidence classification:** every determination carries citations (`artefact path + locator`). Where the corpus is silent this is stated as SILENT — never inferred into existence. Recommendations are labelled RECOMMENDED and remain subject to Authority disposition. No gate is closed, no scope is granted, and no work is authorised by this review; only the Authority's disposition act does that.

---

## 0. Review posture and evidence base

The review was conducted against the ratified semantic gates and the realised estate:

| Review input | Status verified this session | Locator |
|---|---|---|
| DG-03 Understanding Event | CLOSED (DP-UE-A..G adopted) | `Tranche-15-Understanding-Realisation/DG-03-understanding-event-determination-pack.md` |
| DG-04 Derived Assertions | CLOSED (DP-DA-A..H + ADDENDUM-01 DA-1..5) | `Tranche-15-Understanding-Realisation/DG-04-derived-assertion-determination-pack.md` |
| DG-05 Signal Class | CLOSED (SIG-1..12, ratified as RC-15-4) | `Tranche-15-Understanding-Realisation/WS-A-D3-signal-class-determination-pack.md` |
| DG-10 Understanding Runtime | CLOSED (DP-R1..R10, G-R1..G-R12, RS-1..RS-16) | `Tranche-15-Understanding-Realisation/DG-10-understanding-runtime-determination-pack.md` |
| WS-B Foundations | COMPLETE · ACCEPTED · PRESERVED | `.fugue/state/ecos/active-tranche.md` §74; WS-B closure disposition |
| WS-C Behaviour | COMPLETE · ACCEPTED · PRESERVED | `AUTHORITY-ECOS-F-15-WS-C-CLOSURE-DISPOSITION-01.md` |
| WS-D Generation | COMPLETE · ACCEPTED · PRESERVED (incl. real-LLM validation, Lattice commit 47facab) | `AUTHORITY-ECOS-F-15-WS-D-CLOSURE-DISPOSITION-01.md`; active-tranche §156 |
| Realised code estate | Read-only inventory of `lattice/internal/{stimulus,understandingevent,perspective,lens,generation,evolution,reeval,assessment,discovery,behaviour}` | WS-E-SR-D1 §3; code locators throughout |

**Fact:** the commission's premise holds — the Foundation, Behaviour and Generation layers are complete and the Understanding Runtime is realised (16-stage RS-1..RS-16 model with 12 binding guarantees G-R1..G-R12; WS-D closure demonstrates the full chain end-to-end with replay).

---

## 1. The Core Review Question

> Is WS-E best understood as an Evolution Engine operating over Events, Engrams, Candidates and Knowledge through a Stimulus → Signal → Handler → Behaviour → Evolution processing model?

**RECOMMENDED determination: YES — WS-E is an Evolution Engine — with two mandatory corrections to the commission's model.**

### 1.1 What "Evolution Engine" means here (and what it must never mean)

WS-E is the workstream that makes evolution behaviour executable. It is **not** a second runtime beside the Understanding Runtime, and it is **not** a mutation authority. The governing partition is already recorded: WS-B creates execution records, WS-C interpretation state, WS-D understanding outputs, **WS-E creates evolution behaviour**, WS-F exposes services (`AUTHORITY-ECOS-F-15-DG-10-RUNTIME-MAPPING.md` L29–47).

The ratified runtime invariant already contains WS-E's boundary:

> *The IES is accumulated. The Lens Chain interprets. Understanding generates. Governance decides. Lattice persists.* (DG-10 pack §16)

Evolution in this estate is a **candidate-producing, governance-decided, succession-executed** behaviour — never a compute-and-commit engine:

- "Understanding creates candidates. Governance decides. Lattice persists. Knowledge emerges." (DG-04 pack header, ratified governing interpretation)
- Re-evaluation never auto-executes; confidence deltas create Re-Evaluation Candidates only (D13 DP-3=B; MUT-5; DG-10 DP-R9).
- Signals drive review candidacy; the only lifecycle consequence of decay is review candidacy (ADR-0136 D1).
- Promotion is governed, never automatic, never confidence- or threshold-driven (DP-DA-C).

**Correction 1 — the processing chain.** The commission's chain omits the governance step that every ratified doctrine requires. RECOMMENDED canonical chain for WS-E:

```text
Stimulus → Signal → Handler → Candidate(s) → Governance → Evolution
```

Behaviour is candidate emission plus governed consequence; evolution itself is a governance-executed succession, never a handler effect. A handler that could evolve knowledge directly would violate SR-5, INV-3, DP-3=B and ADR-0136 D1 simultaneously.

### 1.2 What WS-E operates over

The commission's operand list is correct and maps onto ratified record surfaces:

| Commission operand | Ratified surface |
|---|---|
| Events | FA-UNDERSTANDING-EVENT — immutable execution records, the replay source (DG-03; DG-10 D3.2) |
| Engrams | FA-ENGRAM + Engram Candidates (RS-14; governance-materialised Engrams only) |
| Candidates | Derived Assertion Candidates (RS-13), Engram Candidates, Re-Evaluation Candidates (DP-3=B), Maturity/Dissonance Transition Candidates (IA-08 AC9/AC10), FF-EVOLUTION-CANDIDATE |
| Knowledge | FA-ASSERTION, FA-RELATIONSHIP, promoted knowledge — mutated only by governance through succession, never in place (MUT-1..8; no-removal invariant) |

### 1.3 The processing model is already half-built

**Fact:** the Stimulus → Signal → Handler stage of the commission's model is already realised and accepted (WS-B-4 M-B4-3, RAT-B4-3-1..21 PASS, ratified):

- `lattice/internal/stimulus/envelope.go` — `SignalEnvelope` (immutable, IA-06 §4 canonical fields, categories aligned to IA-06 §5, replay sources Historical/Replay) and `SignalHandler` interface.
- `lattice/internal/stimulus/dispatch.go` — `Dispatcher` with bounded concurrency, serial/concurrent delivery, panic isolation, and a **closed outcome space** (`DispatchOutcome`: delivered / failed / Unrouted — nothing silently dropped).
- Binding statement (ADDENDUM-05 §2): *"Stimulus records observation. Understanding interprets observation. Governance evaluates consequences."*

**Fact:** the evolution half is dormant-but-contracted: `internal/evolution` assembles inputs and persists trigger records with `re_evaluation_executed: false` (ECOS-F:7:3 foundation-only); `internal/reeval` is a full RE-EVALUATE engine (F:9:4); FF-EVOLUTION/FF-MATURITY classes are contracted but generation-deferred (TA-01 exclusions); maturity machinery exists as assessment axes only (`internal/assessment` B-11).

**Therefore WS-E's realisation task is primarily inhabitation and binding, not construction:** register the first production handlers, bind the dormant evolution machinery to the live handler plane, and execute the evolution chain under governance — without minting new record classes, new governance surfaces, or new confidence authority (all three are prohibited by SIG-2, DP-DA-C/D13, and the runtime prohibitions D7).

---

## 2. Stimulus Architecture (ST-1 / ST-2 / ST-3)

### ST-1 — Stimulus

**Commission candidate definition:** "An observed occurrence capable of generating behavioural change."

**RECOMMENDED determination (corrected):** A Stimulus is **an immutable observation, admissible to a stimulus surface, capable of producing behavioural candidates — never direct change.**

The correction is doctrinally forced. The corpus holds two stimulus planes, ratified as separate and non-unifiable (SIG-1):

1. **IA-06 Observation Stimuli** — "A Stimulus Event is an immutable observation" (IA-06 §3.1); transient, never durable behavioural history by themselves (IA-06.13/.14); "Stimulus Events shall not directly modify" Assertions, Relationships, Engrams, Confidence, Trust, Maturity (IA-06 §11.3, AC14). Realised as the WS-B-4 Stimulus Surface (`internal/stimulus`, emitter-agnostic).
2. **ST-9 Trigger Stimuli** — the closed seven-class machinery plane (ST-9-1..7), typed identity SIF-9-1..6, fail-closed handling under SCR-9-2 (exactly one of: REVAL request / lifecycle record / both / typed failure), materialising as ECOS-LIFECYCLE records. In force and untouched (SIG-4).

"Capable of generating behavioural change" would collapse the ratified stimulus→candidate→governance chain and contradict IA-06 §11.3, SCR-9-2 and DP-3=B. The examples in the commission (§4: new evidence, contradiction, approval, promotion, relationship change, confidence shift, lifecycle change) are all valid **stimulus sources**; each reaches behaviour only as a candidate through a handler.

### ST-2 — Signal

**Commission candidate definition:** "A typed runtime interpretation of one or more Stimuli."

**RECOMMENDED determination (corrected):** A Signal is **the typed, immutable carriage of one or more stimulus observations onto the stimulus surface** — typed for routing and audit, never an interpretation, never a record class.

**Conflict Detected** (surfaced, not silently resolved):

```text
Confidence Impact: -10 (definition-level only; no evidence conflict)

Source A: Commission §4 ST-2 — "A typed runtime interpretation of one or more Stimuli."
Source B: WS-B-4 ADDENDUM-05 §2 binding statement — "Stimulus records observation.
          Understanding interprets observation. Governance evaluates consequences."
          (lattice/internal/stimulus/envelope.go L11–15) + IA-06 §9.1 advisory delivery +
          IA-05 §11.2 "Signals describe utilisation. Signals do not directly modify Knowledge."

Reason For Conflict: "Interpretation" is a ratified term of art reserved to the
Understanding Runtime (RS-3..RS-6) and IA-05 Understanding Signals are expressly
carriage-only (SIG-1/SIG-3; FA-UNDERSTANDING descriptive block). Calling a Signal a
"runtime interpretation" would (a) collide with the ratified Interpretation boundary,
(b) imply signals carry semantics rather than observations, and (c) blur the
carriage-only posture that SIG-3 confirmed and DP-UE-C implemented as pass-through
(lattice/internal/understandingevent/signals.go — lossless projection, uninterpreted).
Resolution Status: Unresolved — RECOMMENDED resolution adopted in D3: Signal = typed
observation carriage; "interpretation" remains an Understanding Runtime word.
```

The realised type structure supports exactly this: `SignalEnvelope` carries `SignalType` (routing label), `SignalCategory` (IA-06 §5 grouping), `Subjects[]`, `EventID` (lineage anchor ER-S2), `Source` (Historical/Replay), `Magnitude` (uninterpreted, IA-06 §4.4), `Context`/`Metadata`/`Provenance`, and attribution (DP-ID-E on Understanding emissions). Categories group types "without affecting event semantics (IA-06.4) and never act as registry classes (DP-UE-C)" (`envelope.go` L77–79).

### ST-3 — Handler

**Commission candidate definition:** "A behavioural consumer of Signals."

**RECOMMENDED determination (confirmed, with the ratified boundary made explicit):** A Handler is **an explicitly registered behavioural consumer of Signals that observes, consumes and reacts by producing governed outcomes — it never governs, promotes or mutates knowledge except through a separate governed process** (SR-5, ADDENDUM-05 §6; `envelope.go` L176–183).

Grounded properties already ratified and tested (M-B4-3): handlers are extensions not the surface (SRP-4/HM-1); interface-driven, replaceable, composable (HM-1); explicit registration (HM-3); zero-or-many handlers per type (HM-4); context/cancellation honoured (CXL-1..3); handler-level bounded retries (RET-1..4); no duplicate artefact creation on retry (RET-2). The surface is correct with zero handlers (RAT-B4-3-19) — **WS-E is the first inhabitant** (code inventory gap #3: no production handler is registered today; no dispatch-to-runtime bridge exists).

---

## 3. The Signal Family model (commission §5 and §15)

> Should Signal Family become the primary behavioural abstraction — Family → Signal Type → Handler Signature as the governing model — from which downstream event types and handler signatures are derived?

**RECOMMENDED determination: YES — as the routing, audit and derivation contract of the behavioural plane; NO as a register taxonomy.**

1. **Families already exist as the grouping mechanism.** IA-06 §5 category alignment is implemented (`CategoryUsage/Interpretation/Lifecycle/Review/Runtime`, `envelope.go` L77–86) and ADDENDUM-05 §8 already speaks of "the Runtime family". WS-E should formalise this into a reviewed **Signal Family Inventory** (D1) as the primary behavioural abstraction.
2. **Derivation direction is correct.** Family governs: (a) signal-type naming and routing labels, (b) handler signature class and required lineage, (c) replay projection semantics, (d) audit/telemetry classification, (e) the closed outcome space. Signal types and handler signatures are derived from, and must remain conformant to, their family — this is exactly the "governing model" the Authority asks about.
3. **Families must never become:** registry classes (SIG-2: no first-class SIGNAL record class in F:15; DP-UE-C: categories never act as registry classes), governance authorities, a ranking surface, or a tenth knowledge surface (ED-31 §7 anti-pattern boundary; ADR-0128 no-tenth-surface; ADR-0131 no analytics feedback into admissibility).
4. **The five-concept stratification is preserved, not unified** (SIG-1). The Family model governs the *behavioural plane* (stimulus surface carriage); IA-05 Understanding Signals, IA-06 observation stimuli, ST-9 machinery stimuli, reinforcement-as-evidence-vocabulary and deferred telemetry keep their ratified postures and feed the plane as emitters/carriers. D1 records the family↔stratum mapping explicitly.

**Divergence surfaced (not silently resolved):** the commission's minimum family list (Evidence, Knowledge, Relationship, Confidence, Lifecycle, Governance, Replay, Discovery) does not match the realised IA-06 §5 categories (Usage, Interpretation, Lifecycle, Review, Runtime). D1 produces the reconciled inventory — eight families, of which five align with the implemented categories and three (Review, Governance, Discovery) extend the realised set along ratified doctrine (ADR-0136 four-family set; ADR-0131 telemetry) — with an explicit mapping table. No realised code is invalidated; the two category constants already present (Review, Lifecycle) are joined by families that are observational extensions of the same envelope.

---

## 4. Maturity, evolution, decay, re-evaluation, discovery ownership (summary; full matrix in D5)

Every concern the commission §10 names is already owned by ratified doctrine. WS-E realises; it does not re-own:

| Concern | Owning doctrine | Driver classification |
|---|---|---|
| Engram Maturity | IA-08 (ACA-07 D-2 supersession: IA-07 supplies evidence only); transition only via Transition Candidates (IA-08 AC9/AC10) | Hybrid: signal-driven intake · handler-driven candidacy · governance-driven transition |
| Re-Evaluation | D13 DP-3=B; MUT-5; DG-10 DP-R9/SD-5; ST-9 SCR-9-2; `internal/reeval` | Hybrid: signal/threshold-driven trigger · handler-driven candidate · governance-driven execution |
| Knowledge Decay | ADR-0136 D1 (six-state lifecycle; signals → review candidacy only); ADR-0117 D10; ADR-0118 D7 (Synaptic-owned relationship decay, reversible) | Signal-driven observation · governance-driven consequence; no decay engine mutates anything |
| Confidence Evolution | WS-B-1-D1/D2/D3 (channels, thresholds T-1..T-5); DP-6=HYBRID; DP-7=B | Governance-channel-driven; signals nominate, thresholds create candidates, governance decides; no formula (corpus SILENT) |
| Interpretive Discovery | DG-09 chain (Governance → Visibility → Discovery → Addressing → Retrieval → Interpretation); DP-V10; ADR-0131; DP-2=A (confidence never a discovery admission stage) | Governance-driven admission · signal-driven telemetry only |

**Architectural implication (load-bearing for D7):** there is no mutation-engine work in WS-E. Every evolution behaviour WS-E implements produces **candidates and governance inputs**. The "evolution" the Authority will observe at WS-E exit is governance executing succession — new Events, new Candidates, Transition Candidates, Confidence Candidates, lifecycle records — over immutable history.

---

## 5. What must replay (summary; full requirements in D6)

Every signal family and handler must answer: can it replay, can it audit, can it explain itself. The ratified baseline already forces the answer structure:

- **Signals replay** — envelopes project losslessly from the completed Event's signal carriage (`understandingevent/signals.go` SignalEnvelopes; ADDENDUM-05 §7 carriage preservation verbatim under `Metadata["carriage"]`); replay distinguishes Historical from Replay sources (`envelope.go` L70–75) and re-dispatch preserves generation order (RAT-B4-3-15).
- **Handlers replay** — handler-level idempotency (RET-2: retries never duplicate Events/Engrams/Assertions), bounded retries (RET-3), explicit outcomes (CONC-2: delivered/failed/Unrouted).
- **Behaviour is auditable** — every handler outcome is recorded (`DispatchOutcome`); SCR-9-2-class closed output sets; candidate lineage mandatory (DP-DA-F).
- **Behaviour is explainable** — the binding statement (record → interpret → evaluate) plus provenance fields give a per-signal explanation chain.
- **Rejections hold by construction** — no hidden state (bounded dispatcher, no unbounded queues/goroutines, SRP-3/CONC-1); no untracked mutation (SR-5; mutation only via governed processes); no non-replayable behaviour (envelope immutability RAT-B4-3-17; clone-per-handler delivery).

**Open runtime surface inherited by WS-E (code inventory gap #1):** RO-1..RO-5 replay outcome vocabulary is operational, but **no replay-execution surface assigns outcomes** — assignment currently exists only as test-level digest re-derivation. D6/D7 route replay execution as a Core WS-E deliverable (it is also an implementation-checklist acceptance item: "DG-10 replay outcomes implemented").

---

## 6. Acceptance criteria self-check (commission §14)

| Question | Answer (RECOMMENDED, unambiguous) | Anchor |
|---|---|---|
| What is a Stimulus? | An immutable observation, admissible to a stimulus surface, capable of producing behavioural candidates — never direct change. Two ratified planes: IA-06 observation stimuli (transient) and ST-9 trigger stimuli (machinery, closed seven classes). | §2 ST-1; WS-A-D3 D3.2/D3.3 |
| What is a Signal? | The typed, immutable carriage of one or more stimulus observations onto the stimulus surface — typed for routing/audit, never an interpretation, never a record class. | §2 ST-2; SIG-1..3; `envelope.go` |
| What is a Signal Family? | The primary behavioural abstraction of the stimulus surface: a routing/audit/derivation grouping of signal types that governs handler signatures, replay projection and audit classification — never a registry class or governance authority. | §3; D1 |
| What is a Handler? | An explicitly registered behavioural consumer of signals producing governed outcomes only (candidates, requests, records, telemetry) — never direct knowledge change. | §2 ST-3; SR-5; `dispatch.go` |
| How does behaviour evolve? | Stimulus → Signal → Handler → Candidate(s) → Governance → Evolution. Handlers produce candidates under closed outcome rules; governance decides; Lattice persists via succession; history is never rewritten. | §1.1; DP-3=B; MUT-5; ADR-0136 D1 |
| What must replay? | Every emitted signal (lossless projection), every handler execution (idempotent, outcome-recorded), every produced candidate (mandatory lineage), and every evolution consequence (replayable from recorded inputs; RO-1..RO-5 classification). | §5; D6 |
| What belongs in WS-E? | Core: signal family catalogue, production handlers, evolution candidate machinery, re-evaluation integration, governance decision surfaces (promotion path), replay execution, confidence-aware retrieval (T-2), behaviour audit. Deferred/Future: stimulus persistence review (FC-R1), dissonance full realisation, discovery telemetry family, telemetry formality (F12-FC2). | D7, D8 |

---

## 7. Required-outcome classification and scope boundary (summary; full in D7)

For every proposed capability (commission §13): **Core WS-E** — signal family catalogue + handler contract formalisation; production handler set (maturity evidence, re-eval candidacy, governance observation, replay audit); evolution candidate machinery; re-evaluation end-to-end (SD-5); governance decision surface (RS-16 promotion path tooling); replay execution surface; confidence-aware retrieval (T-2). **Future WS-E** — dissonance machinery expansion; discovery telemetry family activation; stimulus persistence (post FC-R1 review). **WS-F Consumer** — behaviour outcomes surfaced through services/surfaces; withholding disclosures (C-4). **WS-S Consumer** — scenario corpus exercises behaviour; corpus changes only via COND-DS-C reviewable act; LS-1..LS-7 / G-1..G-10 untouched (A-5 entry criteria). **Future Concern** — memory telemetry formality (F12-FC2), synaptic derived-knowledge term reconciliation (DP-DA-F), C-2 confidence review pass, F5-FC1 memory reinforcement.

## 8. Conflicts and risks surfaced by this review

1. **ST-2 definition conflict** (commission "interpretation" vs ratified carriage-only posture) — §2, RECOMMENDED resolution recorded.
2. **Commission family list vs realised IA-06 §5 categories** — §3 and D1 mapping table; no silent resolution; the inventory is the reconciliation artefact.
3. **Registry/state discrepancy (R-4):** the programme registry row still shows "DG-06/DG-09/DG-10 OPEN (refresh 170 posture)" while the state domain (`active-tranche.md`) records all three CLOSED (2026-12-03) — state domain wins; a registry refresh is proposed, not performed here (R-2: rows are written only by state-changing acts).
4. **Open runtime surfaces WS-E inherits:** no replay-execution outcome assignment; no dispatch-to-runtime bridge (no signal enters RS-1 today); no handler registered in production; `Failed` Event lifecycle disclosed but uncommissioned (F-MB44-A). All four are scoped in D7/D8.
5. **Name-collision caution:** `RT-1..RT-9` in `lattice/internal/platform/` means Repository Truth (packaging provenance), unrelated to DG-07 lens execution contracts. WS-E records should cite lens contracts by stage (RS-5/RS-6) or milestone reference, not bare `RT-n`.

## 9. What this review does not do

- It does not close, open, authorise or commission anything — the Authority's disposition act does.
- It does not modify code, contracts, register, or any ratified record (read-only review; deliverables are candidates).
- It does not amend the registry (R-2 discipline).
- It does not reopen any closed gate; every determination consumed here is cited from its dispositioned pack.

*End of WS-E-SR review report.*
