# WS-E-7-D7 — Replay Outcome Catalogue

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-7-COMMISSION-01 (COMMISSIONED) §7 deliverable D7; §6 replay outcome architecture; §14 capability-map inputs -->
<!-- Architectural basis: DG-10-DISPOSITION-01 §13 — the closed RO-1..RO-5 space of record; DG-10-COMMISSION-ADDENDUM-04 (RO criteria); WS-E-5-D6 capability map (CP-1..CP-4) -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-7 Replay Execution Behaviour
- **Status:** CANDIDATE — implementation evidence attached, awaiting Authority review and disposition
- **Realisation:** `lattice/internal/stimulus/behaviour/replay.go` (`ReplayOutcomeCatalogue`, `ReplayOutcomeRow`, `ReplayOutcomeClasses`)
- **Architectural basis:** five outcome classes, no blank rows, no invented classes (AC-E7-7; RAT-E7-G6)

---

## 1. The catalogue of record

| Class | Name | Meaning (of record) | Retention | Replay guarantee | Lifecycle rule | Assignment |
|---|---|---|---|---|---|---|
| RO-1 | Reproduced | replay reproduced the recorded artefact from identical inputs, runtime and output | RET-3 Historical | HISTORICAL / Persisted | immutable outcome of record; duplicate requests collapse onto it without re-execution (HR-6) | Candidate and Execution targets |
| RO-2 | Equivalent | replay produced semantically equivalent output over different runtime artefacts; the differing field is disclosed, never corrected | RET-3 Historical | HISTORICAL / Persisted | immutable outcome of record; the disclosure is part of the record of the replay | Candidate targets only (disclosed: chain replay is identity-derived — it reproduces or refuses) |
| RO-3 | Diverged | replay produced a materially different result; divergence is recorded and disclosed, never corrected | RET-3 Historical | HISTORICAL / Persisted | immutable outcome of record; divergence is never auto-corrected and never silently accepted | Candidate targets only |
| RO-4 | Failed | replay could not complete | RET-3 Historical | HISTORICAL / Persisted | immutable outcome of record; the recorded failure is the replay outcome — never a silent termination | Candidate and Execution targets |
| RO-5 | Escalated | replay generated a governance concern: recorded, then escalated one bounded hop to the dead-letter sink (HR-8) | RET-3 Historical | HISTORICAL / Persisted | immutable outcome of record; the DeadLettered disposition is the concern trigger of record — replay never resolves the concern itself | Execution targets only |

Every outcome record carries the RET-3 Historical class and the HISTORICAL/Persisted replay guarantee — the outcome record, not the transient request carriage, bears the F-8 replay guarantee (RL-2).

## 2. Reachability posture (disclosed)

- **RO-2/RO-3 are Candidate-only of record.** Chain replay is identity-derived: an execution chain of record reproduces (RO-1) or refuses (RO-4/RO-5); there is no partial-equivalence posture over a chain. The audit defects an RO-2/RO-3 execution-target outcome as unreachable if ever observed (`WS-E7-X1`).
- **RO-5 is Execution-only of record** — a refused chain of record is the only replay posture that generates a governance concern.
- **RO-1 is the reproduction claim** and is therefore the only class whose recorded `ChainDigest` is re-verified by audit over the chain of record.

## 3. Capability-map treatment (commission §14)

The WS-E-5-D6 capability-map observations, treated as formal inputs (disclosed as `KindDisclosed` in `VerifyReplays`, Rule `WS-E7-X1`, Subject "Capability Map CP-1..CP-4"):

- **CP-1 Retention & Replay Conformance Surveillance** — **consumed partially**: the WS-E-7 verification and audit estate (`AuditReplays`, `VerifyReplays`, `ReadinessReplays`) is itself an executable conformance-surveillance surface over the replay and retention floors; full standalone surveillance remains a future WS-E concern.
- **CP-2 Escalation & Dead-Letter Evolution Behaviour** — **boundary-observed**: the RO-5 escalation posture exercises the existing HR-8 one-hop escalation and dead-letter estate without extending it; evolution of the escalation behaviour itself remains estate-unchanged and future-scoped.
- **CP-3 Family & Contract Lifecycle Behaviour** — **not consumed**: family and contract lifecycle remain future WS-E concerns; the replay estate treats adopted contracts as fixed inputs.
- **CP-4 Suppression & De-duplication Aggregate Lifecycle** — **not consumed**: replay de-duplication is per-identity collapse (HR-6 posture, RAT-E7-D1/D4/D5); aggregate suppression lifecycle remains future-scoped.

No capability outside the commissioned scope was implemented; no stimulus catalogue beyond RO-1..RO-5 was self-authorised.

Evidence: `TestRATE7G6ReplayOutcomeCatalogueComplete` (five rows, no blanks, class order matches the closed space), `TestWSER7ReplayOutcomeClosure` (closure posture over lawful and unlawful class candidates) — PASS.

*End of WS-E-7-D7.*
