# WS-E-7-D3 — Replay Outcome Assignment Model

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-7-COMMISSION-01 (COMMISSIONED) §6 replay outcome architecture (RO-1..RO-5 as executable outcome classes); §7 deliverable D3 -->
<!-- Architectural basis: DG-10-DISPOSITION-01 §13 — the RO-1..RO-5 outcome space of record is closed; DG-10-COMMISSION-ADDENDUM-04 (RO criteria, RP-1..RP-5); RSQ sequencing of the WS-E-6 estate -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-7 Replay Execution Behaviour
- **Status:** CANDIDATE — implementation evidence attached, awaiting Authority review and disposition
- **Realisation:** `lattice/internal/stimulus/behaviour/replay.go` (`ReplayOutcomeRecord`, `replayCandidateLocked`, `classifyCandidateReplay`, `replayExecution`, `deriveChainDigest`, outcome-class constants `ReplayOutcomeReproduced` … `ReplayOutcomeEscalated`, `replayOutcomeClassLawful`)
- **Architectural basis:** commission §6 — RO-1..RO-5 realised as executable outcome classes whose meaning, retention class, replay class and lifecycle rules are declared in the outcome catalogue (WS-E-7-D7)

---

## 1. Assignment is exhaustive and closed

Every replay assigns exactly one class within the closed RO-1..RO-5 space of record; the space is closed (`replayOutcomeClassLawful`) and the ledger refuses any class outside it (RAT-E7-F6). Assignment happens exactly once per replay identity — a duplicate replay identity is refused, never overwritten (RAT-E7-D5).

## 2. Candidate targets — RO-1, RO-2, RO-3, RO-4

The candidate path re-derives the recorded candidate through its handler of record and classifies field-by-field:

1. **No candidate of record** → **RO-4 Failed** — recorded lawfully, never silently (RAT-E7-D2).
2. **Handler unresolvable or no `CandidateEmitter` capability** → **RO-4** — the derivation cannot run.
3. **Handler abstains on replay where recorded candidacy exists** → **RO-3 Diverged** — a materially different result, recorded and never corrected (replay would otherwise fabricate the candidacy).
4. **Replayed proposal refused** (RC-4/HR-5/reserved-governance-metadata; WS-E-4 nominated-trigger floors; WS-E-5 maturity nomination floors) → **RO-3**.
5. **Derived candidate identity does not reproduce the recorded identity** → **RO-3** (RAT-E7-F6 posture).
6. **Field-by-field comparison reproduces** → **RO-1 Reproduced**.
7. **A field differs** → **RO-2 Equivalent**, naming the first differing field.

**Classification exclusions of record:** the ledger-stamped timestamps (`CreatedAt`, `GovernanceIntake.At`) and the normalised Source (the Replay carriage) are excluded — a replay is expected to carry its own carriage and its own clock stamp; without these exclusions RO-1 would be unreachable.

**Derivation mirror disclosure:** the derived candidate is rebuilt through a disclosed mirror of the WS-E-3 production derivation (`candidate.go` remains untouched — the accepted WS-E-3..6 estates are fixed inputs); the tightening path is a shared-derivation-helper refactor in a future workstream.

## 3. Execution targets — RO-1, RO-4, RO-5

The execution path reconstructs the chain of record in RSQ order:

1. **No execution of record** → **RO-4** (RAT-E7-D2).
2. **Chain replay refuses** → **RO-5 Escalated** — recorded first, then the refusal propagates to the HR-8 dead-letter hop (WS-E-7-D2 §4).
3. **Chain replays** → **RO-1 Reproduced**, with `ChainDigest` — the derived digest over the chain's candidate, decision, execution and compensation identities — recorded on the outcome for audit re-verification.

**RO-2/RO-3 are unreachable for execution targets** (disclosed in WS-E-7-D7): chain replay is identity-derived — it reproduces or refuses; there is no partial-equivalence posture over a chain of record.

## 4. Fabrication resistance

Assignment is a derivation over records of record: no assignment path accepts a handler-supplied class, identity or digest. The ledger independently re-derives the replay identity and refuses mismatch (`WS-E7-R1`), the closed class space (`WS-E7-X1`), the Completed stage (`WS-E7-X1`; RAT-E7-F5) and the RET-3 Historical floor (RL-2).

Evidence: `TestRATE7G1` (RO-1 candidate), `TestRATE7G7` (RO-1 execution, deterministic), `TestWSER7CandidateReplayEquivalent` (RO-2 names the differing field), `TestWSER7CandidateReplayDiverged` (RO-3 over governance-metadata carriage), `TestRATE7D2` (RO-4, detail cites its dark-path test), `TestWSER7CandidateReplayFailedUnresolvableHandler` (RO-4 over an unresolvable handler of record), `TestWSER7ExecutionReplayEscalated` (RO-5), `TestRATE7F5`/`TestRATE7F6` (ledger floors) — all PASS.

*End of WS-E-7-D3.*
