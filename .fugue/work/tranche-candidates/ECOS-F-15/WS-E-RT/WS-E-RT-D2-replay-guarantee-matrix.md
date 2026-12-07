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
