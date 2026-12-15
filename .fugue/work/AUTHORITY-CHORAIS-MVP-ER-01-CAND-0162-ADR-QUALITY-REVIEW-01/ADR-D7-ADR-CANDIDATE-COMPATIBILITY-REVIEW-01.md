# ADR-D7 — Existing ADR and Candidate Compatibility Review

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-ADR-QUALITY-REVIEW-01
**Executor:** Zed · **Date:** 2026-12-15
**Classification:** Advisory compatibility determination. Governing rule: a candidate must be compatible with the *verbatim ratified text* of accepted ADRs and must not misstate the status of other candidates.

## ADR-0113 (memory lifecycle, persistence and recovery model) — BINDING

Verbatim ratified provisions bearing on CAND-0162:

- **P2:** "Execution Snapshots, Execution Recovery, Execution Restoration, Execution Hibernation, and PersistentExecutionMemory are valid Execution Memory facilities. These facilities persist **through** Provider Memory and SHALL NOT become Provider Memory (AP-10; C-5); execution-private namespaces key on execution-unique identity outside L-2 shared space names; restored state re-enters through governance re-validation."
  - **Effect:** P2 pre-authorises the *kind* of facility CAND-0162 proposes. The candidate originally cited only P3/P4; **revised in place (ADR-D9)** to consume P2 — this closes the largest compatibility gap found by the review.
- **P3 (candidate L154–158 ref):** execution-memory continuity doctrine — `boundary.py:24–26` realises it.
- **P4:** boundary mechanism (attribution, governance validation, valid space, reachable substrate) — `chorais/memory/boundary.py` is the realisation; recovery routes through it.
- **P9:** continuity classes are **derived, never assigned by fiat** — checkpoint continuity class must be derived, which REC-AD-03 (as revised) now states.

**Compatibility after revision: FULL, modulo the unresolved REC-AD-03 substrate decision** (which is an Authority choice within the space P2 authorises, not a conflict).

## CAND-0144 (knowledge-estate preservation) — adjacent, no overlap

- **Status corrected (ADR-D9):** Candidate/Draft — not "PROPOSED" as the candidate previously implied. Readiness determination READY (2026-11-12); promotion target ADR-0137; authority external. It must never be represented as ratified.
- **Scope:** knowledge-estate preservation, not execution checkpointing. Zero textual overlap.
- **Interaction:** Determination 2 classifies runtime state as **Tier 4** — "transient; need not survive restart … never authoritative". If execution checkpointing is ratified, runtime state gains a persistence path, which **supersedes that tiering for the checkpoint facility only** — by explicit Authority act, never by implication. Recorded as a watch-item; CAND-0144's promotion (ADR-0137) should carry a cross-reference note.

## ED-15 (federation proof boundary) — related but not equivalent

- Federation proof-boundary concern; Mandatory Opening Constraint **TOC-ECOS-01** governs joint claims. CAND-0162's revised §3 states "related but not equivalent" and claims to consume or resolve nothing of ED-15. **Compatibility: satisfied with the caveat recorded.**

## Other adjacent candidates — no overlap

CAND-0107, 0108, 0109, 0110 (memory boundary carriage — adjacent to REC-AD-04, consumed not replaced), 0111, 0112, 0114: reviewed; none addresses execution suspension, checkpointing, rehydration or recovery. **No duplicate ADR exists** (ADR-AC-02 satisfied; H1-D4 allocation under CM-1 confirmed; corpus at ADR-0160).

## Future acceptance gates (REC-G1..G12) mapped to candidate REC-01..14

| Gate | Candidate test(s) |
|---|---|
| REC-G1 safe stage-boundary suspension | REC-01 |
| REC-G2 durable checkpoint | REC-02 |
| REC-G3 independent-process rehydration | REC-03 + REC-04 |
| REC-G4 correct resume position | REC-05 |
| REC-G5 completed-output preservation | REC-06 |
| REC-G6 interrupted-stage classification | REC-07 |
| REC-G7 side-effect safety | REC-08 |
| REC-G8 governance reauthorisation | REC-10 |
| REC-G9 execution identity continuity | REC-11 |
| REC-G10 checkpoint compatibility | REC-12 |
| REC-G11 replay attribution | REC-13 |
| REC-G12 explicit unsafe-recovery refusal | REC-14 (and the REC-AD-08 deferral guard) |

These are **specified future requirements, not passing tests** (ADR-AC-11: measurable, not claimed).

## ADR-AC criteria traceability

AC-01/02 (lifecycle, no duplicate) — this document + H1-D4. AC-03..05 — ADR-D2/D3/D4. AC-06..08 — ADR-D2/D5. AC-09 — ADR-D6. AC-10 — this document. AC-11 — REC-G table above. AC-12 — ADR-D8. AC-13/14 — status footer of CAND-0162 and every deliverable's posture line.

**Posture:** CAND-0162 remains CANDIDATE / PROPOSED ONLY. `docs/adr/` untouched. No implementation performed.
