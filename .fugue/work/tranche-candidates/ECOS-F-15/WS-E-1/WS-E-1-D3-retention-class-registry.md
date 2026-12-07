# WS-E-1-D3 — Retention Class Registry

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-1-COMMISSION-01 (COMMISSIONED) §4, deliverable D3 -->
<!-- Checklist: AUTHORITY-ECOS-F-15-WS-E-1-COMMISSION-01 ADDENDUM-01 §2 (D3) -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Milestone:** WS-E-1 Signal Family Contracts
- **Status:** CANDIDATE — implementation evidence attached, awaiting Authority acceptance
- **Realisation:** `lattice/internal/stimulus/family/retention.go` (`RetentionClass`, `AtLeast`, `DurableFloor`, `EffectiveRetention`) · `family.go` (`DefaultRetention`, `RetentionByOutcome`, `RetentionFor`) · `verify.go` (Retention section)
- **Architectural basis:** RETENTION-DISPOSITION-01 §§4–7 (adopted); ARCHITECTURE-ADOPTION-01 §§4–5, 7, 9 (adopted)

---

## 1. Retention classes of record

Code-level identifiers are **RET-1..RET-4** per ARCHITECTURE-ADOPTION-01 §9 (RETAIN AND DISAMBIGUATE — RT-1..RT-9 denote Repository Truth in `lattice/internal/platform`). Governance artefacts keep RT-1..RT-4; the mapping is one-to-one.

| Code | Governance ID | Name | Guarantees | Examples |
|---|---|---|---|---|
| `RetentionTransient` | RT-1 | Transient | May be emitted, observed, discarded; no replay obligation | Metrics, traces, health signals, replay requests |
| `RetentionAggregated` | RT-2 | Aggregated | May be compacted/summarised; replay by aggregate only | Telemetry, usage summaries |
| `RetentionHistorical` | RT-3 | Historical | Persisted, replayable, auditable | Replay outcomes, ledgers, typed failure records |
| `RetentionAuthoritative` | RT-4 | Authoritative | Persisted, replayable, lineage-bearing, audit-bearing | Candidates, governed outcomes, governance records |

## 2. RT-4 ⊃ RT-3 relationship (ADOPTION-01 §5)

- [x] Relationship documented — `AtLeast` implements the strict-superset ordering (`retentionRank`); `CheckFloor` refuses AUTHORITATIVE from anything below RET-4 and from any non-Persisted mechanism (RAT-E1-G4 proves both refusals fire).
- [x] Ambiguity handling documented — `DurableFloor`: Candidate and Governed outcomes are **always RET-4** under ambiguity; `EffectiveRetention` raises declared retention to the floor and never lowers it (RAT-E1-G3, RAT-E1-D4 prove the raise fires — F-6 governed outcomes retain RET-4 despite RET-2 telemetry).
- [x] Durable vs transient examples present — §4 below.

## 3. Per-family retention declarations (adopted matrices)

| Family | Default | Per-outcome overrides | Replay-bearing retention |
|---|---|---|---|
| F-1 Usage | RET-2 | — | RET-2 (SUMMARY by aggregate) |
| F-2 Interpretation | RET-2 | — | RET-2 (HISTORICAL **by derivation**) |
| F-3 Lifecycle | RET-4 | Operational → RET-3 (typed failures) | RET-4 |
| F-4 Review | RET-4 | Observational → RET-2 (de-duplication observations) | RET-4 |
| F-5 Runtime | RET-3 | Observational → RET-1 (traces) | RET-3 (ledger) |
| F-6 Governance | RET-4 | Observational → RET-2 (act telemetry) | RET-4 |
| F-7 Discovery | RET-2 | — | RET-2 (SUMMARY by aggregate) |
| F-8 Replay | RET-3 | Operational → RET-1 (replay requests) | RET-3 (outcomes + audit) |

Model of record: `RetentionFor(outcome) = AtLeast(override-or-default, DurableFloor(outcome))`. The family's Replay Guarantee binds the explicitly declared **ReplayRetention** (the replay-bearing class), never the per-outcome overrides — which is exactly how RET-1 traces and RET-1 requests coexist with an HISTORICAL family guarantee (F-5, F-8), and RET-3 typed failures coexist with AUTHORITATIVE records (F-3).

## 4. Durable vs transient classification (RETENTION-DISPOSITION-01 §9)

- **Durable (RET-3/RET-4):** lifecycle records, governance records, replay outcomes, audit trails, candidates, dead-letter ledger entries, dispatch ledger — lineage-bearing, governance-relevant or replay-required.
- **Transient (RET-1):** handler traces, replay requests, health pings — operational, ephemeral, replay-optional; **recorded but not persisted** (Recording ≠ Persist Forever).
- **Aggregated (RET-2):** usage summaries, discovery telemetry, act telemetry, review de-duplication observations — replay by aggregate only.

## 5. RL-1 acknowledgement

- [x] RL-1 Durable Witness Rule acknowledged and enforced: `RL1MinimumIdentifiers = [SignalID, EventID, Subjects, Source]` (`handler.go`); any contract declaring `DurableOutcomes` must embed the full minimum set in `LineageFields` or registration is refused (RAT-E1-F3 proves the refusal fires). Lineage never depends on preservation of transient signal instances.

## 6. Boundary validation (ADDENDUM-01 §4, Retention Boundary)

- [x] Signals remain non-record classes — the package mints no SIGNAL record class (SIG-2); retention declarations are contract metadata, not records.
- [x] Record-class retention unaffected — the package declares retention only for behavioural outcomes; it owns no knowledge-plane storage.
- [x] No retention rule alters MUT-1..8 — the package holds no mutation path; `EffectiveRetention` raises declarations, never estate state. MUT-1..8 are untouched doctrine.

## 7. Acceptance

- [x] AC-E1-2 satisfied — every family declares a valid RET class (RAT-E1-G3; `ParseRetentionClass` refuses unknown classes, ET-1 AC-E1-2).

*End of WS-E-1-D3.*
