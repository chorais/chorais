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
