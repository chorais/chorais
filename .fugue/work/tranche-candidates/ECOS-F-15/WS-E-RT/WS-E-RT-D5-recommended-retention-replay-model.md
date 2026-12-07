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
