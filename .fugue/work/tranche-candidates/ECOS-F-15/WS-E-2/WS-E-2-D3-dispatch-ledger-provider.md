# WS-E-2-D3 — Dispatch Ledger Provider

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-2-COMMISSION-01 (COMMISSIONED) §4, deliverable D3 -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-2 Handler Framework & Registration
- **Status:** CANDIDATE — implementation evidence attached, awaiting Authority acceptance gate (commission §12)
- **Realisation:** `lattice/internal/stimulus/behaviour/ledger.go` — `DispatchRecord`, `DispatchLedger`, `MemoryLedger`, `NewMemoryLedger`, `WithLedgerClock`, `validateLineage`; `Disposition` constants
- **Architectural basis:** WS-E-RETENTION-DISPOSITION-01 §§4–9 (adopted: outcome class / retention class / replay guarantee as independent dimensions; provider split §8); WS-E-ARCHITECTURE-ADOPTION-01 §§4–6; WS-E-RT-D5 (recommended model, adopted)

---

## 1. Provider model of record

ADOPTION-01 §8 fixes the provider split: **doctrine owns replay guarantees** (family package), **deployment owns retention behaviour** (`RetentionPolicy`, D5), **providers own storage mechanisms** (this deliverable). The `DispatchLedger` interface is the doctrine seam — it fixes what must be recorded and replayed; the provider fixes how it is stored:

```go
type DispatchLedger interface {
    Record(ctx context.Context, record DispatchRecord) error
    Entries() []DispatchRecord
}
```

WS-E-2 ships the **`MemoryLedger`** provider: append-only, replayable by enumeration, auditable by inspection, deterministic under an injectable clock. Store-backed persistence (SQLite/Postgres, both already present in the lattice estate) is a later milestone **behind the same interface** — no call site in the runtime knows which provider is installed.

## 2. The record of record — `DispatchRecord`

One durable, replayable F-5 ledger entry per dispatch attempt. Every dimension of the adopted architecture appears as an independent field:

| Field | Dimension | Doctrine |
|---|---|---|
| `SignalID`, `EventID`, `Source`, `Subjects` | RL-1 durable witness identifiers | RETENTION-DISPOSITION-01 §5 |
| `SignalType`, `Handler` (`type#n`), `Err` | dispatch fact (DG-10; CONC-2) | WS-E-1-D1 §2 |
| `OutcomeClass` | outcome class — contract's declared class when delivered; Operational for runtime dispositions | ADOPTION-01 §3 |
| `Retention` | retention class — family's effective retention for the class; F-5 RET-3 for runtime dispositions | ADOPTION-01 §4 (independent dimension) |
| `Disposition` | `Delivered` / `Failed` / `Unrouted` / `DeadLettered` — the explicit runtime outcome (no silent path) | CONC-2; HR-8 |
| `EscalationOf` | lineage of bounded escalation — SignalID of the escalated dispatch, empty for primaries | HR-8 |
| `Timestamp` | ledger-stamped when unset; injectable clock for deterministic evidence | AC-E2-10 |

Recording = Resolved + Classified + Observable — the ledger records classification and observability, **not** persist-forever: retention mechanics beyond the class declarations (compaction, expiry, store-backed persistence) belong to later providers behind the same interface. The ledger never records a handler's estate effects (candidates, governance records); those belong to the handler's own contract and estate — the ledger is the dispatch fact, not the behavioural outcome itself.

## 3. RL-1 enforcement at the provider (commission §6)

`MemoryLedger.Record` enforces the RL-1 durable witness floor on **every** accepted record via `validateLineage` — the same rule the runtime pre-checks and the dead-letter handler enforces. A record that cannot demonstrate lineage is refused as a typed ET-1, **never persisted incomplete**:

- missing `SignalID` → refused RL-1 (*lineage would dangle after transient retention expiry*)
- missing `EventID` → refused RL-1 (*emitters without an owning event record must supply a stable correlation identifier* — the strict RL-1 reading: every durable record carries an event identity or a correlation identifier)
- missing `Source` → refused RL-1 (*Historical and Replay observation would be conflatable* — ADDENDUM-05 §10)
- empty `Subjects` → refused RL-1 (*no observed artefact is reconstructible*)

Evidence: `TestRATE2F3DurableMissingLineage` (ledger refuses a Subjects-empty record at the provider, same rule as the registration gate).

## 4. Determinism and auditability

- Append-only; `Entries()` returns a defensive copy in append order — the replayable, auditable history.
- `WithLedgerClock` injects the stamping clock; unset timestamps are stamped at Record time. `TestRuntimeEvidenceDeterministic` proves two independently constructed runtimes produce byte-identical ledger evidence and identical conformance reports over the same envelope script (DeepEqual on ledger entries; AC-E2-10).
- Subjects are defensively copied at Record time — no aliasing of the (immutable) envelope's slices into ledger state.

## 5. Checklist disposition (commission §4, D3)

- [x] Dispatch Ledger operational — interface + MemoryLedger provider (AC-E2-3)
- [x] Every outcome recorded: delivered, failed, unrouted, dead-lettered — append-only evidence (AC-E2-7)
- [x] RL-1 durable witness floor enforced at the provider (AC-E2-6; commission §6)
- [x] Provider owns storage only — no doctrine or deployment logic in the provider (ADOPTION-01 §8)
- [x] Replayable by enumeration, auditable by inspection, deterministic under injected clock (AC-E2-10)

## 6. Boundary validation (ADDENDUM-01 §4, retention boundary)

- Signals remain non-record classes — the ledger records dispatch facts, never signal payloads.
- Record-class retention unaffected — no `RT-*` (Repository Truth) semantics are touched; code identifiers are `RET-1..RET-4` only (naming determination ADOPTION-01 §9).
- No retention rule alters MUT-1..8 — the ledger holds no mutation path over the repository estate.

## 7. Test evidence

`go test ./internal/stimulus/behaviour/` — RAT-E2-G2/G3 (delivered + Candidate ledger records with RL-1 fields) PASS; TestRATE2F3 (provider RL-1 refusal) PASS; TestRuntimeEvidenceDeterministic PASS. Full `go test ./...` green.

*End of WS-E-2-D3.*
