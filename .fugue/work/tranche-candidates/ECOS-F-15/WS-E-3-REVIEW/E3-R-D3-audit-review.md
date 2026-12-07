# E3-R-D3 — Audit Review (Section E)

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Act: AUTHORITY-ECOS-F-15-WS-E-3-REVIEW-01 (REVIEW EXECUTION AUTHORISED) §6, deliverable E3-R-D3 -->
<!-- Review executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Review:** WS-E-3 Review Candidate Generation
- **Scope:** Section E — Audit Report (WS-E-3-D5) · Review question E3-RQ-4 · §5 specific verification: audit reconstruction
- **Ground truth:** `lattice/internal/stimulus/behaviour/candidate.go` (`AuditCandidates`, `VerifyCandidates`, `candidateAuditFindings` L669–717, `findingsExcludingDisclosures`), `candidate_test.go` (RAT-E3-G6, I4, evidence-determinism)

---

## 1. E3-RQ-4 — Are candidates auditable? **YES**

`AuditCandidates(rt)` produces a deterministic audit report composed in candidate-ledger append order, checking every recorded candidate against five independent axes (AC-E3-6; Gate B):

| # | Check | Rule | Defect class if violated |
|---|---|---|---|
| 1 | Lineage completeness — RL-1 identifiers present and well-formed | `RL-1` | Conformance defect |
| 2 | Replay reproduction — `ReplayCandidate` succeeds for every recorded candidate | `WS-E3-R1` | Conformance defect |
| 3 | Cross-ledger traceability — a delivered Candidate-class dispatch record exists with the same SignalID and Handler | `WS-E3-A1` — "lineage would dangle" | Conformance defect |
| 4 | De-duplication integrity — no duplicate candidate identity in the ledger | `AC-E3-9` — "de-duplication is ambiguous" | Conformance defect |
| 5 | RC-3 governance boundary — family/status/disposition/intake-consistency carry no governance outcome state | `RC-3` | **Architecture defect** |

Check 3 closes the loop between the candidate ledger and the dispatch ledger: every candidate must cross-reference its triggering delivered dispatch record, so audit detects a dangling candidate even where RL-1 identifiers happen to be present (RL-1 never dangles — E3-RQ-5 evidence below). Check 5 is classified as an *architecture* defect because a governance outcome state inside the candidate estate is a structural violation, not a record defect — the boundary is the stronger invariant (RC-3; commission §13).

## 2. §5 specific verification — audit reconstruction

`RAT-E3-G6 CandidateAuditReconstructionSucceeds` and `RAT-E3-I4 CandidateAudit` PASS: the audit reconstructs the full behavioural chain from persisted evidence alone — dispatch record (trigger) → candidate (RL-1 identifiers) → governance intake (derived identity) — with no access to runtime memory beyond the two ledgers. `VerifyCandidates` returns the same five checks over a ledger snapshot plus the WS-E-3 scope disclosure; identical runtimes produce identical reports (`TestWSER3CandidateEvidenceDeterministic` — bit-identical findings).

## 3. E3-RQ-5 — Does RL-1 remain satisfied? **YES**

RL-1 (Durable Witness) is enforced at four independent points, all executable:

1. **Envelope floor** — the dispatch-ledger record for the triggering delivery already carries the full RL-1 identifier set (WS-E-2 enforcement, untouched).
2. **Production floor** — `produceCandidates` re-validates lineage before deriving identity (defense-in-depth, L486–488; RAT-E3-F1).
3. **Ledger floor** — `RecordCandidate` refuses a candidate that cannot demonstrate its trigger lineage, never persisting incomplete (L271–274; RAT-E3-F1 ledger variant).
4. **Replay floor** — `ReplayCandidate` refuses lineage-free replay (L555–557).
5. **Audit check 1** continuously re-asserts the floor over the whole estate.

Every `ReviewCandidate` embeds SignalID, EventID, Source, Subjects and SignalType verbatim from the transient triggering envelope (L188–195) — lineage never dangles after transient retention expiry (RETENTION-DISPOSITION-01 §5). The F-5 `CandidateSuppressed` collapse record is likewise lineage-bearing (D1 pack §6). Evidence: RAT-E3-G2, F1, D3 PASS; RL-2 evidence in E3-R-D2 §3.

## 4. Report posture

- Findings carry section, rule, subject and detail; `Defects()` excludes the single declared disclosure (`KindDisclosed`) — the acceptance-blocking set is unambiguous.
- The report is deterministic over ledger append order; no wall-clock, map-iteration or pointer-identity dependence enters any finding.
- Audit operates read-only over the two ledgers — the audit surface itself cannot mutate behaviour (governance boundary preserved; E3-R-D4).

## 5. Findings

| # | Finding | Class | Detail |
|---|---|---|---|
| D3-F1 | Audit cross-reference (check 3) matches on SignalID + Handler + OutcomeClass, not on the dispatch record's full identity tuple | **DISCLOSED ACCEPTABLE DIFFERENCE** | The narrower match is deliberately conservative (flags more, hides nothing) and is stable under the serial deterministic posture where one delivered candidate-class record per signal is the only producible shape. A stricter tuple match would tighten nothing observable in the current estate. No audit defect. |

No CANDIDATE DEFECT, REPLAY DEFECT, AUDIT DEFECT or GOVERNANCE DEFECT identified in Section E.
