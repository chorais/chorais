# WS-E-1-D4 — Replay Guarantee Registry

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-1-COMMISSION-01 (COMMISSIONED) §4, deliverable D4 -->
<!-- Checklist: AUTHORITY-ECOS-F-15-WS-E-1-COMMISSION-01 ADDENDUM-01 §2 (D4) -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Milestone:** WS-E-1 Signal Family Contracts
- **Status:** CANDIDATE — implementation evidence attached, awaiting Authority acceptance
- **Realisation:** `lattice/internal/stimulus/family/replay.go` (`ReplayGuarantee`, `SatisfactionMechanism`, `GuaranteeCapable`, `CheckFloor`) · `family.go` (`Replay`, `ReplayRetention`, `Satisfaction`, `ReplayDetail`) · `handler.go` (`ReplayRequirement` floor check)
- **Architectural basis:** RETENTION-DISPOSITION-01 §§6–8 (adopted); ARCHITECTURE-ADOPTION-01 §§6–7 (adopted); WS-E-RT-D2 §2 (accepted)

---

## 1. Replay guarantees of record

| Guarantee | Obligation |
|---|---|
| `NONE` | No replay obligation |
| `SUMMARY` | Aggregated replay only (compaction/summary) |
| `HISTORICAL` | Full historical replay |
| `AUTHORITATIVE` | Replay required for audit **and** lineage |

`ParseReplayGuarantee` refuses unknown or empty guarantees (ET-1, AC-E1-3).

## 2. Satisfaction mechanisms of record

| Mechanism | Meaning |
|---|---|
| `Persisted` | Replay-bearing artefacts persisted directly at the guarantee's retention class |
| `Aggregate` | Replay satisfied by compaction/summary of retained material (SUMMARY families) |
| `Derivation` | History replayed losslessly by projection from a durable carrier elsewhere in the estate, even though signal instances are transient |

`ParseSatisfactionMechanism` refuses unknown mechanisms (ET-1, AC-E1-3).

## 3. Capability model (AC-E1-3, RL-2)

`GuaranteeCapable` / `CheckFloor` (`replay.go`):

- NONE — always capable.
- SUMMARY — RET-2+ retention, **or** Aggregate/Derivation mechanism.
- HISTORICAL — RET-3+ retention, **or** Derivation mechanism.
- AUTHORITATIVE — RET-4 retention **with direct persistence alone**; neither aggregation nor derivation may stand in for lineage- and audit-bearing replay (RT-4 strict-superset clarification, ADOPTION-01 §5).

## 4. Per-family declarations

| Family | Guarantee (floor) | Satisfaction | Replay-bearing retention | Standing mechanism of record |
|---|---|---|---|---|
| F-1 Usage | SUMMARY | Aggregate | RET-2 | Usage summaries replay by aggregate; evidence materialisations are RET-3 under the emitting evidence contract |
| F-2 Interpretation | HISTORICAL | **Derivation** | RET-2 | Standing derivation case (WS-E-RT-D2 §2): RT-2 transient carriage, HISTORICAL replay via lossless projection from the FA-UNDERSTANDING-EVENT carriage record |
| F-3 Lifecycle | AUTHORITATIVE | Persisted | RET-4 | Lifecycle records RET-4; typed failures RET-3 replay alongside the records they reference |
| F-4 Review | AUTHORITATIVE | Persisted | RET-4 | Candidates RET-4 with full lineage; observational de-duplications replay by RT-2 aggregate |
| F-5 Runtime | HISTORICAL | Persisted | RET-3 | Dispatch ledger (delivery, failures, dead-letter) RET-3 replayable; Observational traces RET-1 carry no replay obligation |
| F-6 Governance | AUTHORITATIVE | Persisted | RET-4 | Governance records RET-4 under the ambiguity rule; act telemetry replays by RT-2 aggregate |
| F-7 Discovery | SUMMARY | Aggregate | RET-2 | Aggregate-only telemetry; no signal feeds admissibility (ADR-0131) |
| F-8 Replay | HISTORICAL | Persisted | RET-3 | Replay outcomes and audit trails RET-3; requests RET-1 — outcomes, not requests, bear the guarantee |

## 5. Checklist disposition (ADDENDUM-01 §2, D4)

- [x] NONE / SUMMARY / HISTORICAL / AUTHORITATIVE declared as the closed guarantee set
- [x] Replay Guarantee declared for every family (§4; AC-E1-3, RAT-E1-G4)
- [x] Satisfaction Mechanism declared for every family (§4)
- [x] Derivation-based replay documented where applicable — F-2 standing case (`ReplayDetail`), proven by RAT-E1-D2 (capable from RET-2 carriage; direct persistence from RET-2 correctly refused)

Acceptance:
- [x] AC-E1-3 satisfied — RAT-E1-G4 (per-family `CheckFloor` passes; guarantee/mechanism pair of record asserted for all eight)
- [x] RL-2 satisfied — floor constraint executable: `CheckFloor` refusal (ET-1 RL-2) proven at handler level (RAT-E1-F2: HISTORICAL requirement against F-4's AUTHORITATIVE floor refused) and family level (RAT-E1-F2: AUTHORITATIVE declared against RET-2 direct persistence refused); `ReplayRequirement` on durable handler contracts may exceed, never undershoot, the family floor

## 6. Doctrine ownership (RETENTION-DISPOSITION-01 §8)

- [x] Doctrine owns replay guarantees — guarantees live in the family declarations (`adoptedFamilies`), not in deployment configuration.
- [x] Deployment owns retention behaviour — deployment may exceed guarantees upward; undershoot is a Conformance Failure, never a deployment choice (RL-2).
- [x] Providers own storage mechanisms — this package owns no storage; mechanisms are declarations, satisfaction is future WS-E work (commission §2: contracts only).

*End of WS-E-1-D4.*
