# ADR-CONVERGENCE-d2 — Promotion Analysis

**Deliverable:** D-2 of 6 · Analysis-only. Creates, promotes, merges or retires nothing.
**Consumes:** D-1 inventory; `.fugue/work/adr-candidates/README.md` lifecycle rules; promoted-ADR provenance headers; the accepted F:12 estate.

---

## 1. Classification Scheme (per commission)

| Class | Meaning |
|---|---|
| P-1 | Already promoted |
| P-2 | Promotion recommended |
| P-3 | Merge into another ADR |
| P-4 | Superseded by accepted doctrine |
| P-5 | Requires redesign |
| P-6 | Historical only |

Classes apply to **candidate mains**. Supporting artefacts (sidecars, packages) are not ADRs and are dispositioned separately in §6. Convergence recommendations for the *promoted* corpus are carried in D-4 (the commission's merge/supersede analysis at corpus level).

---

## 2. Classification of Candidate Mains

### 2.1 P-1 — Already promoted (37 mains)

CAND-0107..0115, CAND-0117..0124, CAND-0126, CAND-0128, CAND-0130..0132, CAND-0134..0137, CAND-0139, CAND-0140, CAND-0141, CAND-0143..0145, CAND-0149, CAND-0150, DF-A, DF-B, DF-C — 37 mains, each with a verified promoted counterpart (D-1 §3.1):

- CAND-0107..0114 → ADR-0107..0114 (Ratified).
- CAND-0115..0150 chain → ADR-0115..0140 (Ratified via ECOS-F Architecture Authority dispositions).
- CAND-0149 → ADR-0141; CAND-0150 → ADR-0140.
- DF-A → ADR-0142; DF-B → ADR-0143; **DF-C → ADR-0144** (Ratified 2026-11-13 — see §5).

Rationale: title and provenance match at every position; the candidates are stage artefacts of promoted records under the PWA-2 lifecycle (candidate state is frozen at promotion; candidates never become programme state).

### 2.2 P-2 — Promotion recommended (1 main)

**CAND-0146** — Operator surface consolidation into Sutarti / demonstration truthfulness (revision D1, status Candidate, origin DEMO-ALIGNMENT).

Rationale:
- Live, non-superseded draft (its draft-r1 was superseded *within* the candidate by D1; the candidate itself is active).
- Subject matter (operator HTTP surface consolidation into Sutarti, Chorais Web retirement, demonstration truthfulness) is outside the F:12 knowledge-architecture estate — F:12 neither supersedes nor consumes it. No overlap with any F:12 determination (D-3).
- **Ownership is already recorded and live** (verified at source): promotion is registered as **DA-FC-18** in the Future Concerns & Open Questions Register (`.fugue/future/fcqr/INDEX.md` Stream E — External Governance Dependencies, priority Medium, P2 grouping, destination Architecture Authority, "separate act"); the promotion itself is **authority-reserved** (DEMO-ALIGNMENT prior-tranche record, "XM8 re-freeze A4"; AD-DA-01 holds pre-promotion execution authority). The owning programme DEMO-ALIGNMENT retired 2026-11-25 (MISSION ACHIEVED, `programme-retired.md`), with DA-FC-01..19 inherited by the FCQR as its recorded successor.
- It is therefore **not F:13-blocking** (consistent with the :12:8 D-1 = EMPTY determination) and its timing belongs to the Architecture Authority acting under DA-FC-18, not to F:12, F:13 or any cleanup pass.

### 2.3 P-6 — Historical only (2 mains)

**CAND-0160** (Registry Architecture Implementation Assessment, IMP-01) and **CAND-0161** (Registry Conformance Pathways, CON-01).

Rationale:
- These are **not ADR drafts**. Both are REGISTRY-ARCHITECTURE realisation-phase deliverables (D-IMP-2, D-CON-1), status SUBMITTED 2026-11-26 — assessment and conformance records, not architectural decisions.
- They consume ADR-0151..0159 and the F:12 registry estate; they do not propose new architecture and have no promotion target.
- Classified P-6 as *ADR candidates* (historical working artefacts) while remaining **valid, live inputs for realisation and F:13 certification work** — P-6 here means "no ADR future", not "no value".

### 2.4 P-3 / P-4 / P-5 — nil among candidate mains

No candidate main is un-promoted-yet-superseded (P-4): everything superseded was promoted first, and supersession happened in the promoted corpus. No main requires redesign (P-5): the two defective drafts (CAND-0146-r1, CAND-0149 pre-remediation) were remediated or superseded within the candidate discipline. No merge candidate (P-3) exists at candidate level; merging applies to the *promoted* corpus via convergence ADRs (D-4).

---

## 3. Promoted-Corpus Disposition Signals (feeding D-4)

The commission's P-3/P-4 classes find their real application here:

- **Merge signals (→ convergence ADRs):** the registry core band 0001–0009 (largely *Proposed*-status legacy doctrine now redefined by REG-1..REG-18 and ADR-0151..0159), the legacy federation-readiness pair (0008/0046, with 0046 already `# Superseded ADR`), and the addressing/resolution scatter (ADR-0095..0099, ADR-0151..0153, ADR-0156) which now coexists with the AM-1..AM-8 and DM-1..DM-10 estates.
- **Supersession signals:** 0014 and 0046 are already `# Superseded ADR`; ADR-0155 carries the FED-1 supersession of federation-readiness doctrine; :12:6 FD-1..FD-4 is now the governing federation doctrine.
- **No signal:** memory (0107–0114), relationship (0116–0120, 0139), engram/understanding (0122/0123), lifecycle/tiering/preservation (0136/0137), operational governance (0138), canonical schema (0140), governance form (0141) families are untouched by F:12 and remain authoritative as-promoted.

---

## 4. Answer to Q2 (which candidates should still be promoted independently)

Exactly one: **CAND-0146**, deferred to its owning concern. Everything else is either already promoted, a non-ADR assessment record, or a stage artefact. No F:12-driven independent promotions are required — F:12's determinations enter the corpus through convergence ADRs (D-4), not through new candidate flows.

---

## 5. The DF-C / ADR-0144 Doctrine Conflict (P-class irrelevant, records-hygiene finding)

Recap from D-1 §4 (verified at source):

- ADR-0144 (Placement Policy Framework) is **Ratified** (2026-11-13) and resolved F10-OQ3 (re-evaluation deployment/placement), F10-OQ4, F10-OQ5, F10-OQ6 and F9-FC10 routing.
- The accepted **:12:8-d3** deferred-concern record instead consumed DF-C via "ADR-0142 AD-05" and candidate-grade F10-OQ standings (`distributed-fabric-model.md` L4225–4418), classifying DF-C as *UNCOMMISSIONED, pause-listed* and routing F10-OQ3..OQ6 to **D-3 (future-programme candidates)**.
- **:12:7-d6** likewise carries F10-OQ3 as Deferred/Unassigned in its deferred-concern accounting.

Assessment:

- ADR-0142 AD-05 ("DF-C as successor consumer only, neither commissioned nor implied") was a **point-in-time** statement superseded the following day by the Stage-6 commission; the F:12-A analysis estate read AD-05 as standing, and :12:7/:12:8 accepted it. Root cause: the terminal work units consumed candidate-grade/shared-understanding standings instead of re-verifying the ratified plane.
- Consequence: the closed :12:8 deferred-concern record contains a **factual error** (DF-C *was* commissioned, executed and ratified) and two D-3 classifications (F10-OQ3, and by extension OQ4–OQ6) that are already resolved at the ratified plane.
- This is **not** a reopened architectural question: ADR-0144's doctrine and the F:12 mesh/placement boundaries (MD-1..MD-5) are compatible — ADR-0144 governs placement policy *within* the fabric; F:12 determined that mesh/placement exercises no authority. The conflict is **records hygiene**, not doctrine.

Disposition route (for Authority/GOV; not executed here): a records-hygiene correction note against the :12:8 deferred-concern record (and :12:7-d6's F10-OQ3 accounting), confirming DF-C = ADR-0144 ratified, moving F10-OQ3..OQ6 from D-3 to resolved-at-ratified-plane. This does not reopen :12:8 determinations (Lattice 1.0 completeness is unaffected: ADR-0144 is *realisation-adjacent placement policy*, not an architectural determination).

---

## 6. Supporting Artefacts (non-ADR) Disposition

| Group | Count | Disposition |
|---|---|---|
| Quality reviews + readiness determinations of promoted candidates | ~74 | Historical stage evidence; retain per revision discipline; never promote |
| Remediation reports (CAND-0149, CAND-0150, DF-B) | 3 | Historical stage evidence |
| Validation check (DF-B) | 1 | Historical stage evidence |
| CAND-0151..0159 analysis + discovery packages | 18 | Pre-promotion stage artefacts of ADR-0151..0159 (P-1 estate); historical |
| CAND-0146 analysis package | 1 | Live sidecar of the P-2 candidate |
| CAND-0160/0161 artefacts | 6 | Counted with their mains (P-6); live realisation inputs |

---

## 7. Promotion Analysis Verdict

| Class | Mains |
|---|---|
| P-1 Already promoted | 37 |
| P-2 Promotion recommended | 1 (CAND-0146 — non-F:12, deferred to owning concern) |
| P-3 Merge | 0 (merge operates at promoted-corpus level via convergence ADRs) |
| P-4 Superseded | 0 |
| P-5 Redesign | 0 |
| P-6 Historical only | 2 (CAND-0160, CAND-0161 — live realisation inputs, no ADR future) |
| **Total** | **40** |

Supporting artefacts: 91 — all historical stage evidence or live sidecars; no ADR classification.

One records-hygiene finding (DF-C/ADR-0144 vs :12:8-d3) routed to Authority/GOV; no doctrine correction performed under this commission.
