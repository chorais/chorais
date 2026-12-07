# E3-R-D5 — Conformance Assessment (Section F · AC-E3-1..12)

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Act: AUTHORITY-ECOS-F-15-WS-E-3-REVIEW-01 (REVIEW EXECUTION AUTHORISED) §6, deliverable E3-R-D5 -->
<!-- Review executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Review:** WS-E-3 Review Candidate Generation
- **Scope:** Section F — Conformance Verification (WS-E-3-D6) · Acceptance criteria AC-E3-1..12, individually dispositioned · §4 no criterion skipped
- **Basis:** independent re-execution 2026-12-07 of the full test estate against the D6 verification pack's claims; source inspection of `candidate.go`, `runtime.go`, `ledger.go`

---

## 1. Fresh validation record (2026-12-07)

| Check | Result |
|---|---|
| gofmt (`internal/stimulus`) | clean |
| go vet (`./internal/stimulus/...`) | clean |
| `go test -count=1 ./internal/stimulus/...` | stimulus ok · behaviour ok · family ok |
| WS-E-3 suite (`-run 'RATE3\|WSER3' -v`) | **25/25 PASS** (G1–G6, D1–D4, F1–F6, I1–I5 + 4 guards) |
| WS-E-2 suite (untouched) | 17/17 PASS — behaviour package 42/42 total |
| WS-E-1 family suite (frozen estate) | 15/15 PASS unmodified |
| `go build ./... && go test -count=1 ./...` | 42 packages ok, **zero failures** (non-ok lines all `[no test files]`) |

## 2. Acceptance criteria disposition (AC-E3-1..12)

| Criterion | Status | Independent review evidence |
|---|---|---|
| AC-E3-1 Review Candidate generation operational | **SATISFIED** | `Runtime.produceCandidates` gated path; RAT-E3-G1, I1 PASS fresh (E3-R-D1 §1) |
| AC-E3-2 Candidate eligibility operational | **SATISFIED** | `validateProposal` (RC-4 kind, HR-5 attribution, RC-4 metadata) + F-4 scope gate WS-E3-E1; F2–F5 + scope guards PASS (E3-R-D1 §3) |
| AC-E3-3 Candidate lineage complete | **SATISFIED** | RL-1 identifiers embedded verbatim from envelope; four enforcement points; audit check 1; RAT-E3-G2, F1 PASS (E3-R-D3 §3) |
| AC-E3-4 Candidate attribution complete | **SATISFIED** | HR-5 at proposal, candidate, ledger and replay; RAT-E3-G3, F2 PASS (E3-R-D1 §2) |
| AC-E3-5 Candidate replay complete | **SATISFIED** | `ReplayCandidate` pure re-derivation, nine named refusal fields; RAT-E3-G5, D2, D3, I3, F6 PASS (E3-R-D2 §1) |
| AC-E3-6 Candidate audit complete | **SATISFIED** | Five-axis deterministic audit + cross-ledger traceability (WS-E3-A1); RAT-E3-G6, I4 PASS (E3-R-D3 §1–2) |
| AC-E3-7 Candidate governance intake operational | **SATISFIED** | Structural, identity-derived intake, disposition closed to Recorded; RAT-E3-G4, I2 PASS (E3-R-D1 §4) |
| AC-E3-8 Governance boundary preserved | **SATISFIED** | §5 verifications — no decision vocabulary, no governance state, no metadata path, no code path; audit check 5 as architecture-defect tripwire (E3-R-D4 §1–2) |
| AC-E3-9 No duplicate-candidate ambiguity | **SATISFIED** | Identity-derived de-dup (one candidate per trigger, HR-6); recorded collapses D1/D4; audit check 4; PASS (E3-R-D4 §5) |
| AC-E3-10 No silent candidate loss | **SATISFIED** | Three-resolution closure (candidate / recorded suppression / loud ET-1); dispatch fails loudly on refusal; determinism test (E3-R-D1 §1) |
| AC-E3-11 RL-1 preserved | **SATISFIED** | Envelope + production + ledger + replay + audit floors; suppressed records lineage-bearing; RAT-E3-F1 PASS (E3-R-D3 §3) |
| AC-E3-12 RL-2 preserved | **SATISFIED** | No retention/replay dimension moved; F-4 RET-4 Authoritative unchanged; WS-E-2 floor suite 17/17 unmodified (E3-R-D2 §3) |

No criterion skipped; no criterion NOT SATISFIED. The D6 pack's dispositions are independently confirmed by fresh execution and source inspection.

## 3. Commission test batteries (§8–§11) — all PASS

| Battery | Tests | Result |
|---|---|---|
| Golden RAT-E3-G1..G6 | G1 production · G2 lineage · G3 attribution · G4 intake · G5 replay · G6 audit | 6/6 PASS |
| Dark RAT-E3-D1..D4 | D1 duplicate stimulus · D2 historical replay · D3 minimal lineage · D4 already under review | 4/4 PASS |
| Failure RAT-E3-F1..F6 | F1 no lineage · F2 no attribution · F3 self-promotes · F4 becomes assertion · F5 governance metadata · F6 replay fabricates | 6/6 PASS — all refusals typed ET-1 |
| Integration RAT-E3-I1..I5 | I1 full chain · I2 intake · I3 replay · I4 audit · I5 evolution-consumption boundary | 5/5 PASS |
| Scope guards | F-4-only scope · observer non-consultation · lawful abstention · evidence determinism | 4/4 PASS |

## 4. §13 automatic failure conditions — structural exclusion verified

| Condition | Structural exclusion |
|---|---|
| Candidate becomes Assertion | Kind allow-list (RC-4); no assertion-producing code exists (E3-R-D4 §3) |
| Candidate becomes Governance Outcome | Closed status set; ledger/replay RC-3 refusals; audit check 5 (E3-R-D4 §2) |
| Replay fabricates lineage | Trigger/candidate identity re-derivation, WS-E3-R1 named refusals (E3-R-D2 §1) |
| Replay fabricates attribution | HR-5 replay refusal (E3-R-D2 §1) |
| Governance metadata accepted | Reserved-key refusal at proposal (RC-4); no intake field could carry it (E3-R-D4 §1) |
| RL-1 violated | Four enforcement points + audit check 1 (E3-R-D3 §3) |
| RL-2 violated | No dimension moved; WS-E-2 floor enforcement untouched (E3-R-D2 §3) |

## 5. Cross-artefact conformance

- **Family → Outcome:** F-4 outcome space untouched (frozen WS-E-1 estate, 15/15) — `Candidate` required outcome satisfied by production; suppressions are F-5 Operational, consistent with the family matrix.
- **Family → Retention:** F-4 RET-4 Authoritative unchanged; collapse records F-5 RET-3 — no retention rule altered (addendum §4 boundary: no MUT-1..8 rule touched).
- **Family → Replay:** `GuaranteeAuthoritative`/`MechanismPersisted` satisfaction mechanism strengthened by lineage-derivable candidates — no undershoot possible (RL-2).
- **Handler → Outcome:** production consults only Candidate-class contracts; observer/operational/observational handlers never emit candidates (HR-8 by construction — `TestWSER3CandidateEmitterNotConsultedForObservers`).
- **Boundary validation (addendum §4):** Candidate ≠ Governed and Operational ≠ Candidate and Observational ≠ Candidate all hold structurally; runtime does not govern; candidates only propose; governed outcomes reflect decisions made outside the runtime.

## 6. Findings

| # | Finding | Class | Detail |
|---|---|---|---|
| D5-F1 | In-memory candidate-ledger provider is the only provider of record | **DISCLOSED ACCEPTABLE DIFFERENCE** | `MemoryCandidateLedger` sits behind the fixed `CandidateLedger` interface; store-backed persistence is a later provider implementation (RETENTION-DISPOSITION-01 §8 — providers own storage mechanisms). Consistent with the carried WS-E-2 F-4 disclosure posture. No retention, replay or candidate defect. |
| D5-F2 | Carried WS-E-2 disclosures (F-1 foreign-handler fallback, F-2 serial deterministic posture, F-3 routing disclosure, F-5 escalation metadata posture) | **DISCLOSED ACCEPTABLE DIFFERENCE** | All carried unchanged into the WS-E-3 estate, where they are relied upon rather than altered (D1-F2); the F-3 routing disclosure remains visible per WS-E-1 Condition C-2. No corrective action. |

No CONTRACT DEFECT, CONFORMANCE DEFECT, RETENTION DEFECT or REPLAY DEFECT identified; AC-E3-1..12 ALL SATISFIED.
