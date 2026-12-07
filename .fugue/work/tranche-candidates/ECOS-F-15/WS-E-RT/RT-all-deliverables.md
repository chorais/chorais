# WS-E-RT-D1 — Retention Policy Architecture

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-ARCHITECTURE-DISPOSITION-01 §§4–6 -->
<!-- Parent disposition: AUTHORITY-ECOS-F-15-WS-E-ARCHITECTURE-DISPOSITION-01 (DISPOSITION ISSUED · PASS) — universal chain, four outcome classes, Recording/Closure invariants adopted -->
<!-- Review executor session; this pack disposes nothing. Awaiting Authority disposition of THIS review. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation
- **Status:** RECOMMENDED — AWAITING AUTHORITY DISPOSITION
- **Inputs:** AC-D1..D6, BR-D1..D5 (accepted by parent disposition); DG-03/04/05/10; IA-05/06; ST-9/SCR-9-2; MUT-1..8; SIG-2; ADR-0131; WS-B-1

---

## 1. The new dimension

Per the parent disposition §4, **Recorded must not be interpreted as Persist Forever**. Retention Policy is adopted as a dimension **orthogonal to outcome class**: an Observational outcome may be Authoritative-retained; a Governed record's carriage may be compacted. The two axes are independent and independently declared (§5 of the disposition).

## 2. The Recording invariant — amended, not weakened

The Recording invariant is restated to admit the new dimension without losing its force:

> **Recording = the outcome resolves, is classified, and is observable at emission. Retention = what survives thereafter.**

"No silent outcome" (HR-1; `DispatchOutcome`) is untouched — nothing escapes resolution or classification. "No discarded trace" was never the invariant, and the disposition now says so explicitly. A discarded metric violates nothing; an *unresolved* outcome violates HR-1. The Closure invariant is likewise unchanged: family outcome spaces stay closed; retention classes are declared per family within that closure.

## 3. The hard boundary: what retention may never touch

The retention architecture governs the **behavioural plane's carriage and outcome traces**. It must never be construed over ratified record classes:

| Untouchable | Why | Grounding |
|---|---|---|
| FA-UNDERSTANDING-EVENT records | Immutable execution records; the replay source of the estate | DG-03; DG-10 D3.2; no-removal invariant |
| FA-ENGRAM / FA-ASSERTION / FA-RELATIONSHIP and their succession history | MUT-1..8: history is never rewritten or removed | MUT-1..8 |
| Governance-materialised records (ECOS-LIFECYCLE, candidates, governance records) | Governance acts and their materialisations are the estate's authority trail | DP-DA-C; DP-DA-F; DP-3=B |
| Anything a ratified gate declared persisted | Gate dispositions bind retention | Each pack's disposition |

**Retention can never become a mechanism for removal of ratified history.** Discard applies only to signal instances, carriage copies, and outcome traces that the corpus never raised to record class — and SIG-2 already declares signals are **not** record classes. The estate was retention-stratified before this review; this architecture makes the stratification explicit and decidable.

## 4. The three declarations (disposition §5)

Every signal family declares, **independently**:

1. **Retention Provider** — the mechanism that stores (or declines to store) the family's outcome traces (e.g. dispatch ledger, telemetry backend, event-record projection). Mechanism, not policy.
2. **Retention Policy** — the behaviour: what is kept, compacted, aggregated, or discarded, and for how long.
3. **Replay Guarantee** — the doctrine-level floor: what must be reconstructible, forever, regardless of deployment.

**Independence is not nominal — the estate exercises it:** F-2 Interpretation envelopes are **transient carriage** (IA-06.13; SIG-2), yet the family's Replay Guarantee is **HISTORICAL**, satisfied *by derivation*: `understandingevent/signals.go` projects envelopes losslessly (DP-UE-C) from the completed Event's verbatim carriage (ADDENDUM-05 §7), and Events persist under the no-removal invariant. Discard the envelope copies; lose nothing. **Derivation-based replay is the escape hatch that defeats both Persist Everything and Persist Nothing** (disposition §11): persist the records; let derivable traces evaporate.

## 5. Retention classes (disposition §6) — adopted, with the derivation overlay

| Class | Definition | Replay posture |
|---|---|---|
| **RT-1 Transient** | May be emitted, observed, discarded; no replay guarantee | NONE |
| **RT-2 Aggregated** | May be compacted/summarised; replay by aggregate only | SUMMARY |
| **RT-3 Historical** | Persisted, replayable, auditable | HISTORICAL |
| **RT-4 Authoritative** | Persisted, replayable, lineage-bearing, audit-bearing | AUTHORITATIVE |

Default RT→Replay-class alignment holds (RT-n ↔ the disposition §7 class of the same tier), but the two declarations remain independent — the F-2 derivation case (RT-2 carriage, HISTORICAL guarantee) is the standing counterexample proving independence is load-bearing.

**Naming caution (surfaced, not silently resolved):** `RT-1..RT-9` already denotes Repository Truth in `lattice/internal/platform/` (WS-E-SR report §8.5). These retention classes are doctrine-side and context-disambiguated ("Retention Class RT-n"), but durable records should carry the full phrase, and an alias (e.g. `RET-1..RET-4`) is RECOMMENDED for code-side identifiers. No realised code is affected.

## 6. The durable-witness rule (load-bearing for lineage)

**RL-1:** A durable outcome that references a transient input must **embed that input's identifiers** (SignalID, EventID, Subjects, Source) within itself. The record carries the lineage, so lineage never dangles when carriage is discarded.

Grounding: DP-DA-F (mandatory candidate lineage) already requires candidates to carry SignalID/EventID/Subjects/Source — RL-1 generalises the same discipline to *all* RT-3/RT-4 outcomes and makes it the reason transient retention is safe: the durable witnesses hold the references. Without RL-1, discarding envelope copies would orphan candidate lineage; with it, transient retention and AUTHORITATIVE lineage coexist.

## 7. Discard discipline

1. Discard is a declared policy behaviour, never an ad-hoc act — a family may discard only what its declared Retention Policy says it may discard.
2. Discard never applies to RT-3/RT-4 content.
3. Aggregation/compaction (RT-2) must preserve the declared SUMMARY guarantee — the aggregate must be sufficient for the family's replay posture.
4. Deployment policies may retain *more* than declared; what they may never do is undershoot the family's Replay Guarantee (D3 §3 — the floor constraint).

## 8. Acceptance contribution

Satisfies disposition §§4–5 (retention dimension; three declarations; "retention determines retention") and anchors D2 (matrix), D3 (provider architecture), D5 (recommended model).

*End of WS-E-RT-D1.*
# WS-E-RT-D2 — Replay Guarantee Matrix

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-ARCHITECTURE-DISPOSITION-01 §§5–7 -->
<!-- Parent disposition: AUTHORITY-ECOS-F-15-WS-E-ARCHITECTURE-DISPOSITION-01 (DISPOSITION ISSUED · PASS) -->
<!-- Review executor session; this pack disposes nothing. Awaiting Authority disposition of THIS review. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation
- **Status:** RECOMMENDED — AWAITING AUTHORITY DISPOSITION
- **Inputs:** WS-E-RT-D1 §4–6; AC-D3 (family outcome matrices); WS-E-SR-D1 (families); WS-E-SR-D6 (RA-1..RA-8)

---

## 1. Separation of Outcome Type from Replay Guarantee (disposition §7)

The disposition's directive is implemented as: **outcome class** (Observational/Operational/Candidate/Governed — what the outcome *is*) and **Replay Guarantee** (NONE/SUMMARY/HISTORICAL/AUTHORITATIVE — what must be *reconstructible*) are declared independently per family. Neither implies the other; the matrix below is the per-family reconciliation and the artefact of record for the question **"Which outcomes must replay? Which may disappear?"**

## 2. Family replay & retention matrix

| Family | Outcome types flowing through | Retention class (default) | Replay Guarantee (doctrine floor) | Satisfaction mechanism | May disappear |
|---|---|---|---|---|---|
| **F-1 Usage** | Observational telemetry; evidence carriage | RT-2 Aggregated (summaries); evidence-carriage outcomes RT-3 when materialised into evidence records | **SUMMARY** (usage aggregates); HISTORICAL only where a materialised evidence record exists | Aggregates; materialised evidence records persist as RT-3 | Raw per-access telemetry (RT-2 compaction) |
| **F-2 Interpretation** | Carriage telemetry; candidate-intake carriage | **RT-2 Aggregated** (envelope instances are transient carriage — IA-06.13; SIG-2) | **HISTORICAL — by derivation** (DP-UE-C lossless projection from Event's verbatim carriage, ADDENDUM-05 §7; Events persist under no-removal) | Derivation from FA-UNDERSTANDING-EVENT | Envelope copies — nothing is lost |
| **F-3 Lifecycle** | SCR-9-2 resolutions: REVAL request, ECOS-LIFECYCLE record, typed failure | ECOS-LIFECYCLE records **RT-4 Authoritative**; typed-failure records RT-3 Historical; signal instances RT-2 | **AUTHORITATIVE** for lifecycle records; **HISTORICAL** for typed failures | Records persist (MUT-1..8 domain); failures land in the operational ledger | Signal instances |
| **F-4 Review** | Review observations; **Candidates** | Candidates **RT-4 Authoritative** (lineage-bearing, DP-DA-F); observation instances RT-2 | **AUTHORITATIVE** — every candidate and its full lineage replayable | Candidates persist with embedded lineage (RL-1: SignalID/EventID/Subjects/Source embedded, so transient carriage loss orphans nothing) | Observation instances |
| **F-5 Runtime** | Traces, metrics, health, diagnostics; dispatch outcomes; typed failures; dead-letter ledger | Traces/metrics/health **RT-1 Transient**; dispatch-outcome ledger **RT-3 Historical**; typed failures RT-3; dead-letter ledger RT-3 | **NONE** for transient traces/metrics/health; **HISTORICAL** for dispatch ledger, failures, dead-letter | Operational ledger persists summaries + failures + unrouted records | Traces, metrics, health pings, dispatch notifications — by declared policy |
| **F-6 Governance** | Act telemetry; lifecycle records of executed acts | Act telemetry RT-2; records of acts **RT-4 Authoritative** (governed outcomes, disposition §6) | **AUTHORITATIVE** for governed outcomes; SUMMARY for act telemetry | Governance records persist (authority trail — MUT domain) | Telemetry instances |
| **F-7 Discovery** | Admission/visibility telemetry only | **RT-2 Aggregated** | **SUMMARY** — and never individual-level persistence feeding admissibility (DP-2=A; ADR-0131) | Aggregates only | Individual admission telemetry — per declared policy |
| **F-8 Replay** | Replay requests; RO-1..RO-5 outcomes; audit trails | Requests RT-1; outcomes **RT-3 Historical** (disposition §6 example); audit trails RT-3 | **HISTORICAL** — replay outcomes and audit trails must be reconstructible | Outcome records persist with digest references | Request instances |

## 3. Reading rules

1. **The guarantee is the floor, not the storage.** Deployment policy may exceed (retain more) but never undershoot the Replay Guarantee column (RT-D1 §7.4; D3 §3).
2. **Derivation satisfies guarantees.** Where the mechanism column says "by derivation", RT-1/RT-2 storage is fully compliant — HISTORICAL does not force persisting signal copies (the F-2 standing case).
3. **The matrix answers the disposition §11 questions directly:**
   - *Must replay:* candidates + lineage (AUTHORITATIVE), lifecycle/governance records (AUTHORITATIVE), replay outcomes + audit trails (HISTORICAL), dispatch ledger incl. dead-letter (HISTORICAL), typed failures (HISTORICAL), materialised evidence records (HISTORICAL), usage/telemetry aggregates (SUMMARY), Event-derived signal reconstruction (HISTORICAL, by derivation).
   - *May disappear:* per-access raw telemetry, traces, metrics, health pings, dispatch notifications, envelope copies where derivation exists, replay request instances.
   - *Who decides:* doctrine fixes the floors (families, by reviewable act — Authority disposes); deployment policy realises behaviour within floors; providers are mechanism (D3).
4. **Amendment to WS-E-SR-D6 (RA rows):** RA-1 gains SUMMARY-by-aggregate; RA-2 gains the derivation mechanism; RA-5 gains the ledger/dead-letter HISTORICAL requirement; others unchanged in force. This implements AC-D6 §4's "recording throughout" at retention level.

## 4. Both extremes avoided (disposition §11)

- **Persist Everything** is avoided by: transient carriage with derivation (F-2), RT-1 traces/metrics/health, RT-2 compaction, and SIG-2 (signals were never record classes).
- **Persist Nothing** is avoided by: the no-removal invariant domain (records), AUTHORITATIVE candidates and governed records, HISTORICAL ledgers, and RL-1 lineage embedding.

*End of WS-E-RT-D2.*
# WS-E-RT-D3 — Signal Provider Architecture Assessment

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-ARCHITECTURE-DISPOSITION-01 §8 -->
<!-- Parent disposition: AUTHORITY-ECOS-F-15-WS-E-ARCHITECTURE-DISPOSITION-01 (DISPOSITION ISSUED · PASS) -->
<!-- Review executor session; this pack disposes nothing. Awaiting Authority disposition of THIS review. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation
- **Status:** RECOMMENDED — AWAITING AUTHORITY DISPOSITION
- **Inputs:** WS-E-RT-D1 (three declarations; floor constraint); WS-E-RT-D2 (matrix); WS-E-SR-D1 §5 (family derivation authority); DG-10 (runtime guarantees)

---

## 1. The three ownership models evaluated (disposition §8)

| Model | Shape | Strengths | Failures |
|---|---|---|---|
| **Family-Owned Retention** | Each family declares provider + policy + guarantee and owns the machinery | Doctrine-anchored; one declaration per family; replay obligations sit with the doctrine that created them | Families would own infrastructure: storage backends, compaction cadences, environment concerns — governance doctrine degrades into deployment config; eight families re-implementing ledgers |
| **Provider-Owned Retention** | The storage mechanism (ledger, telemetry backend) owns retention unilaterally | Operational simplicity; single implementation | The provider cannot know replay obligations — lineage and audit requirements are *family* knowledge (DP-DA-F). Risks Persist-Everything (provider hoards) or Persist-Nothing (provider evicts); replay guarantees become whatever the mechanism happens to do |
| **Policy-Owned Retention** | Deployment policy owns retention entirely | Environment-appropriate behaviour; cost/ops control | Replay class becomes deployment-dependent — "can it replay?" would differ per environment, breaking the estate's audit posture (G-R guarantees cannot vary by where you deployed) |

**All three fail as sole owners.** The failure of each is the same failure the Authority's §11 names: it collapses "what must replay" (doctrine) into "how storage behaves" (deployment).

## 2. Candidate question answered (disposition §8)

> Can Signal Family define **default Replay Class**, while Deployment Policy **overrides retention behaviour**?

**YES — RECOMMENDED, with one binding refinement: the floor constraint.**

- The **Family declares the Replay Guarantee** (doctrine floor: NONE/SUMMARY/HISTORICAL/AUTHORITATIVE, per RT-D2 §2) — invariant across every deployment.
- **Deployment Policy owns retention behaviour** — provider selection, storage medium, compaction, aggregation, cadence — and may override the family's *default retention class* upward (retain more than declared).
- **Floor constraint (RL-2):** policy may never undershoot the declared Replay Guarantee. A deployment whose policy would make an AUTHORITATIVE candidate un-replayable is a **conformance failure**, not a configuration choice.

Why the refinement is necessary: without RL-2, "override" could silently degrade replay — the exact Persist-Nothing extreme §11 forbids, reached not by decision but by configuration drift. With RL-2, the split model gives the Authority's preferred shape while keeping the guarantees non-negotiable.

**Answer to "who decides?" (disposition §11):** Doctrine decides what must replay (families declare; Authority disposes). Deployment decides how persistence is realised, within floors. Providers are mechanism, never policy.

## 3. Retention Provider placement

Providers are **family-neutral infrastructure** realising policy:

- `DISPATCH-LEDGER` — records dispatch outcomes, typed failures, dead-letter entries (RT-3). Formalises the realised `DispatchOutcome` recording; new Core WS-E scope (already routed via AC-D6 §3 `DEAD-LETTER` handler).
- `EVENT-PROJECTION` — the existing derivation path: envelope reconstruction from FA-UNDERSTANDING-EVENT carriage (`understandingevent/signals.go`; ADDENDUM-05 §7). Already realised; requires no new surface.
- `TELEMETRY-SINK` — RT-1/RT-2 traces, metrics, health, aggregates (F12-FC2 posture when formalised).
- `RECORD-ANCHOR` — not a new surface: RT-4 content persists in the ratified record classes it belongs to (candidates, lifecycle records, governance records). Providers never duplicate record-class storage; they reference it.

Providers never own guarantees and never mutate record classes — they are plumbing between the closed outcome spaces and storage, bounded by the same SRP-3/CONC-1 discipline as the dispatcher.

## 4. Conformance integration

Handler registration (WS-E-1 conformance check) gains: declared outcome class ∈ family matrix (AC-D3) **and** declared retention/replay conformance — policy floor ≥ family guarantee (RL-2), provider declared for any RT-2/RT-3/RT-4 outcome. A handler whose family is RT-1-only declares nothing to persist, which is itself the declaration.

## 5. Verdict

The **split model — Family-owned Replay Guarantees + Deployment-owned Retention Policy within floors + Provider-owned mechanism** — is RECOMMENDED as the Signal Provider Architecture. It matches the Authority's stated belief (§8), survives all three single-owner failure modes, and needs no new record classes, gates, or authorities (RL-2 is a conformance rule, not a governance surface).

*End of WS-E-RT-D3.*
# WS-E-RT-D4 — Durable Event vs Transient Signal Classification

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-ARCHITECTURE-DISPOSITION-01 §9 -->
<!-- Parent disposition: AUTHORITY-ECOS-F-15-WS-E-ARCHITECTURE-DISPOSITION-01 (DISPOSITION ISSUED · PASS) -->
<!-- Review executor session; this pack disposes nothing. Awaiting Authority disposition of THIS review. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation
- **Status:** RECOMMENDED — AWAITING AUTHORITY DISPOSITION
- **Inputs:** WS-E-RT-D1 §3 (hard boundary), §6 (RL-1); WS-E-RT-D2 (matrix); SIG-2; MUT-1..8; IA-06.13; DG-03; DP-DA-F

---

## 1. The distinction, grounded in doctrine the estate already holds

The durable/transient boundary is **not new doctrine** — it is the record-class/signal-carriage boundary made explicit:

- **SIG-2** already rules that signals are *not* a record class — signal instances were never meant to be the estate's durable furniture.
- **IA-06.13/.14** already rule Stimulus Events transient — "never durable behavioural history by themselves".
- **MUT-1..8** already rule record history immutable and unerasable.

This review adds the **decision rule** that assigns every behavioural artefact to one side, and the lineage discipline (RL-1) that lets the two coexist.

## 2. Decision rule

An artefact is **Durable** iff it satisfies the disposition §9 durable characteristics; it is **Transient** iff it fails replay-required. Formally:

> **Durable ⟺ lineage-bearing ∧ audit-bearing ∧ governance-relevant ∧ replay-required**
> **Transient ⟺ operational ∧ ephemeral ∧ replay-optional**

The four durable characteristics are conjunctive — an artefact that is audit-bearing but not lineage-bearing (a usage summary) is not Durable. Ambiguity resolves toward Durable **only** when a ratified clause grants replay-required status; otherwise the family's declared Retention Policy governs.

## 3. Classification (disposition §9 examples + estate additions)

**Durable Events** (RT-3/RT-4; persist under ratified record discipline):

| Artefact | Class | Why durable | Grounding |
|---|---|---|---|
| ECOS-LIFECYCLE records | RT-4 | Governance-materialised; lineage-bearing | SCR-9-2; ST-9 |
| Governance records (acts, ratifications) | RT-4 | The authority trail itself | DP-DA-C; MUT domain |
| Governed outcomes (records of executed acts) | RT-4 | Audit-bearing, lineage-bearing | disposition §6 |
| Candidates (Re-Evaluation, Transition, Review, Dissonance, Derived-Assertion intake) | RT-4 | Lineage-bearing by mandate (DP-DA-F); governance-relevant by definition | DP-DA-F; DP-3=B |
| Replay outcomes (RO-1..RO-5) | RT-3 | Audit-bearing; replay-required | DG-10 |
| Dispatch ledger: outcomes, typed failures, dead-letter entries | RT-3 | Audit-bearing; nothing silently dropped must vanish | HR-1; `DispatchOutcome`; CX-8 |
| Materialised evidence records (usage → maturity evidence) | RT-3 | Lineage-bearing once they feed IA-08 | IA-08; F5 |
| FA-UNDERSTANDING-EVENT and all record-class history | (record class — outside the retention dimension entirely, RT-D1 §3) | The no-removal domain | MUT-1..8; DG-03 |

**Transient Signals** (RT-1/RT-2; governed by declared policy):

| Artefact | Class | Why transient | Grounding |
|---|---|---|---|
| Tracing, tracing spans | RT-1 | Operational, ephemeral; no lineage obligation | CX-1; SRP-3 |
| Metrics | RT-1 (or RT-2 where summarised) | Aggregates optional per policy | CX-2; ADR-0131 |
| Health pings / health signals | RT-1 | Ephemeral; state is re-observable | CX-9 |
| Dispatch notifications | RT-1 | Disposition §9 example; the *ledger row* is durable, the notification is not | HR-1 |
| Envelope instances (where derivable) | RT-2 | Transient carriage; derivable from Event records (DP-UE-C; ADDENDUM-05 §7) | IA-06.13; SIG-2 |
| Usage telemetry (raw per-access) | RT-2 | Summary guarantee only | F5; RT-D2 F-1 row |
| Discovery admission telemetry | RT-2 | Summary only; never individual-level feeding admissibility | DP-2=A; ADR-0131 |
| Replay request instances | RT-1 | The *outcome* is durable; the request is not | RT-D2 F-8 row |

## 4. The coexistence rule (RL-1, restated for this classification)

Transient signals and durable events coexist safely because **durable artefacts embed the identifiers of the transient inputs that triggered them** (SignalID, EventID, Subjects, Source). Consequences:

1. Lineage never dangles when carriage is discarded (DP-DA-F satisfied on durable ground).
2. Audit chains reconstruct: durable witness → embedded identifiers → (derivable or aggregate) context.
3. "Can it explain itself?" (SR review D6) is answered from durable witnesses alone — no transient artefact is load-bearing for explanation.

## 5. Boundary cases resolved

| Case | Resolution |
|---|---|
| Alert (CX-10) | Transient notification; if an alert is audit-relevant, the *ledger row* recording that it fired is RT-3 — the alert delivery itself is not |
| Security watches (CX-11, corpus SILENT) | If ever commissioned: watch *outcomes* would need an explicit durable ruling before activation; default posture transient — routed to Future Concern (AC-D6 §3.4) |
| Aggregated telemetry that later becomes evidence | The *aggregate* stays transient; the moment usage evidence is materialised into an evidence record (RT-3), that record is Durable — the materialisation act, not the telemetry, crosses the boundary |
| Governance act telemetry | Transient; the *record of the act* is Durable (RT-4) |

## 6. Acceptance contribution

Satisfies disposition §9 (explicit distinction; characteristics; examples) and feeds D5.

*End of WS-E-RT-D4.*
# WS-E-RT-D5 — Recommended Retention & Replay Model

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-ARCHITECTURE-DISPOSITION-01 §10 -->
<!-- Parent disposition: AUTHORITY-ECOS-F-15-WS-E-ARCHITECTURE-DISPOSITION-01 (DISPOSITION ISSUED · PASS) -->
<!-- Review executor session; this pack disposes nothing. Awaiting Authority disposition of THIS review. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation
- **Status:** RECOMMENDED — AWAITING AUTHORITY DISPOSITION
- **Consolidates:** WS-E-RT-D1 (architecture), D2 (matrix), D3 (provider split), D4 (durable/transient)

---

## 1. The recommended model

```text
BEHAVIOURAL ARTEFACT
        │
        ├── Outcome Class:   Observational | Operational | Candidate | Governed   (disposition §3 — what it IS)
        │
        ├── Retention Class: RT-1 Transient | RT-2 Aggregated | RT-3 Historical | RT-4 Authoritative
        │                    (declared per family; deployment may exceed, never undershoot — RL-2)
        │
        └── Replay Guarantee: NONE | SUMMARY | HISTORICAL | AUTHORITATIVE
                             (doctrine floor, family-declared, deployment-invariant)
```

**Ownership split:** Family declares Replay Guarantees (doctrine floors). Deployment Policy owns retention behaviour within floors. Providers are mechanism (DISPATCH-LEDGER, EVENT-PROJECTION, TELEMETRY-SINK, RECORD-ANCHOR).

**Two load-bearing rules:**

- **RL-1 (durable witness):** durable outcomes embed the identifiers of transient inputs — lineage never dangles.
- **RL-2 (floor constraint):** retention policy ≥ declared Replay Guarantee, always; undershoot is a conformance failure.

**One escape hatch:** **derivation-based replay** — where content is deterministically derivable from durable records (the F-2 case), transient storage is fully HISTORICAL-compliant.

## 2. Per-family declaration summary (full matrix in D2 §2)

| Family | Retention (default) | Replay Guarantee (floor) |
|---|---|---|
| F-1 Usage | RT-2 (evidence materialisations RT-3) | SUMMARY |
| F-2 Interpretation | RT-2 (transient carriage) | HISTORICAL — by derivation |
| F-3 Lifecycle | RT-4 records / RT-3 failures | AUTHORITATIVE (records) / HISTORICAL (failures) |
| F-4 Review | RT-4 (candidates) / RT-2 (observations) | AUTHORITATIVE |
| F-5 Runtime | RT-1 traces/metrics/health; RT-3 ledger | NONE (transient) / HISTORICAL (ledger, failures, dead-letter) |
| F-6 Governance | RT-2 telemetry / RT-4 records | SUMMARY / AUTHORITATIVE |
| F-7 Discovery | RT-2 | SUMMARY |
| F-8 Replay | RT-1 requests / RT-3 outcomes+audit | HISTORICAL |

## 3. The disposition §11 questions — final answers

- **Which outcomes must replay?** Candidates with full lineage; lifecycle and governance records; governed outcomes; replay outcomes and audit trails; dispatch ledger including dead-letter and typed failures; materialised evidence records; usage/telemetry aggregates (SUMMARY); signal content derivable from Events (HISTORICAL by derivation).
- **Which outcomes may disappear?** Raw per-access telemetry, traces, metrics, health pings, dispatch notifications, envelope copies where derivation exists, replay request instances — each by its family's declared policy, never by ad-hoc act.
- **Who decides?** Doctrine fixes the floors (families declare via reviewable acts; the Authority disposes). Deployment realises retention within floors (RL-2). Providers execute. No actor may undershoot a guarantee; no doctrine may reach into deployment mechanics.

## 4. Both extremes structurally excluded (disposition §11)

- **Persist Everything** — excluded by SIG-2 (signals were never record classes), IA-06.13 transience, the derivation escape hatch, and RT-1/RT-2 classes.
- **Persist Nothing** — excluded by the no-removal invariant domain, AUTHORITATIVE candidates and governed records, HISTORICAL ledgers, and RL-1 lineage embedding.

The result is **replayable, auditable, minimal, correct — per family** (the Authority's stated target), and it costs no new record classes, no new gates, no new governance surfaces: RL-1/RL-2 are conformance rules joining the WS-E-1 registration check.

## 5. Scope and roadmap deltas (inherits AC-D6 §3/§4)

**Added to Core WS-E:** retention/replay declarations in the family catalogue (WS-E-1); `DISPATCH-LEDGER` provider realisation alongside the `DEAD-LETTER` handler (WS-E-2); RL-1/RL-2 conformance checks (WS-E-1); derivation-replay verification in the WS-E-6 replay-execution milestone (replay must re-derive envelopes from Events and confirm HISTORICAL-by-derivation holds).

**Unchanged:** all prior Core WS-E items; WS-F/WS-S consumer postures; prohibited-scope list (retention never touches the no-removal domain — RT-D1 §3).

## 6. Naming caution (carried from D1 §5)

`RT-1..RT-9` collides with `lattice/internal/platform/` Repository Truth. Durable records should carry "Retention Class RT-n" in full; alias `RET-1..RET-4` RECOMMENDED for code-side identifiers. Surfaced for the Authority; not silently resolved.

*End of WS-E-RT-D5.*
