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
