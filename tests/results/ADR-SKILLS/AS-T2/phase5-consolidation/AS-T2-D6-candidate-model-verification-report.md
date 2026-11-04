# AS-T2-D6 Candidate Model Verification Report

**Programme:** ADR-SKILLS
**Tranche:** AS-T2
**Deliverable:** AS-T2-D6
**Status:** COMPLETE
**Type:** Candidate Model Verification & Consolidation (structural — no workflow execution)
**Date:** 2026-11-04

## 1. Purpose

Consolidate and verify the single candidate ADR operating model implemented across AS-T2-D1…D5, per the ratified AS-T1 baseline (D4 as amended, D4-R1, D5; DA-1…DA-6, DN-2…DN-4, CM-1…CM-5, PWA-1…PWA-8). This deliverable creates no new architecture; it verifies, corrects where inconsistent, and consolidates.

**Artefacts reviewed** (all read in full this session):

| Artefact | Relevance |
|---|---|
| `.fugue/work/README.md` | Surface rules (PWA-1…PWA-8) |
| `.fugue/work/adr-candidates/README.md` | Candidate model operational rules (CM-1…CM-5, PWA-2/3/5/6/7) |
| `.agents/skills/adr-discover/SKILL.md` | Corpus + candidate search behaviour |
| `.agents/skills/adr-analyse/SKILL.md` | Analysis input to drafting |
| `.agents/skills/adr-draft/SKILL.md` | Naming, reservation, provenance, write boundary |
| `.agents/skills/adr-quality/SKILL.md` | Quality sidecar |
| `.agents/skills/adr-decor/SKILL.md` | DECOR sidecar |
| `.agents/skills/adr-determine/SKILL.md` | Readiness sidecar; dual path |
| `.agents/skills/adr-governance/SKILL.md` | Traceability sidecar; consume-by-reference |
| `.agents/skills/adr-lifecycle/SKILL.md` | Lifecycle sidecar; state model |
| Ratified baseline | AS-T1-D4 (as amended), D4-R1, D5 §D5-3/§D5-4/§D5-5, D2 §3, AS-T1-CLOSE-01 §4 |

---

## 2. D6-A — Candidate Model Verification

### 2.1 Verified Elements

| Element | Verified across | Consistent |
|---|---|---|
| **Candidate Naming** `CAND-<NNNN>-<slug>.md` | adr-draft (§Behaviour, §Output Contract), candidate README (CM-1), all sidecar-producing skills (sidecar names) | ✅ |
| **Candidate Ownership** — project scope, programme-independent | README PWA-2/3/7; adr-draft Origin rules (no artificial programme ownership, D4 §8); adr-lifecycle state derivation from artefacts not programme state | ✅ |
| **Candidate Location** — `.fugue/work/adr-candidates/` only | Every skill's write boundary; README; D1 verification record | ✅ |
| **Candidate Provenance** — CM-5 block | adr-draft (mandatory block, Origin ∈ {programme, authority-act, strategic-work, unaffiliated}, Source Refs by reference, Disposition Authority external, optional Supersedes/Disposition); README CM-5; adr-governance Source Refs by-reference; DA-5 promotion collapse | ✅ |
| **Candidate Sidecars** — five-sidecar model | adr-quality, adr-decor, adr-determine, adr-governance, adr-lifecycle each name their exact sidecar; README consolidated (see Correction C-1) | ✅ |
| **Promotion Guidance** — authority-gated, move+status-change | adr-draft (never promotes), adr-determine (READY ≠ acceptance), adr-lifecycle (promotion is external authority act, D4 §6 Stages 5–6), README CM-2/CM-4 | ✅ |
| **Supersession Guidance** — DN-4/CM-4 mechanics | adr-draft (optional `Supersedes:` from draft), adr-lifecycle (back-pointer within single authority promotion act; never writes it), adr-governance (supersession relationships traced by reference), README CM-4 | ✅ |

### 2.2 Inconsistencies Found

| # | Inconsistency | Location | Severity |
|---|---|---|---|
| C-1 | D1 candidate README listed only the original three CM-3 sidecars and stated "all other skills are read-only" — contradicting the five-sidecar model implemented by D5 (adr-governance and adr-lifecycle each write their sidecar) | `.fugue/work/adr-candidates/README.md` — CM-3 and Writers sections | Documentation inconsistency; would mislead an operator about who may write |
| C-2 | adr-draft number reservation checked only `docs/adr/` for the highest number, without verifying uniqueness against candidates already present in the candidate area — leaving duplicate numbering possible under concurrent drafting | `.agents/skills/adr-draft/SKILL.md` — Behaviour step 1 | Operational gap; CM-1's prevention intent (D4 V-4 incident) was only partially implemented |

No other inconsistencies found. No contradictory skill behaviour, no contradictory candidate contracts, no authority-boundary violations detected anywhere else in the surface.

### 2.3 Required Corrections (applied this deliverable)

| # | Correction Applied | Where |
|---|---|---|
| C-1 fix | CM-3 section updated to the consolidated five-sidecar set with producers; Writers section updated to include `adr-governance` / `adr-lifecycle` sidecar writes | `.fugue/work/adr-candidates/README.md` |
| C-2 fix | Reservation step now requires a uniqueness scan of existing `CAND-` files in `.fugue/work/adr-candidates/`; collision → increment and re-check — duplicates prevented, not reconciled | `.agents/skills/adr-draft/SKILL.md` — Behaviour step 1 |

Both corrections are consolidation of the ratified model (CM-1, CM-3), not redesign. No methodology, scoring, banding, lifecycle or authority rule changed.

### 2.4 Implementation Conformance Assessment

**CONFORMANT.** After corrections C-1 and C-2, every implemented contract implements the same candidate model as the ratified baseline. The eight skills, two READMEs and one candidate surface now share a single consistent model with unambiguous authority boundaries.

---

## 3. D6-B — Naming Consolidation

**Format:** `CAND-<NNNN>-<slug>.md` (CM-1, DN-2) — verified in adr-draft and the candidate README.

### Validation Questions

**How is the next candidate number determined?**
At draft time, the drafting session reads `docs/adr/` for the highest existing ADR number; next free = `highest + 1`. Currently **0107** (ADR-0106 is the highest corpus entry; confirmed unchanged at D1, D2, D4 and this verification).

**How is the number reserved?**
The reserved number is recorded in the candidate header (`**Candidate Number:** CAND-<NNNN>`) at draft creation. Reserving at draft time makes promotion a **move + status change, not a rename**, and prevents duplicate-number recurrence (D4 V-4 discipline). Reservation additionally requires a uniqueness scan of existing candidates (Correction C-2).

**How is promotion naming derived?**
On authority promotion, the candidate becomes `ADR-<NNNN>-<slug>.md` in `docs/adr/` — the `CAND-` prefix is dropped, the same `NNNN` corpus number is used, and the provenance block collapses into the corpus `Origin:` field plus the disposition-act reference (DA-5; README CM-2).

**Can duplicate numbering occur?**
Only under concurrent drafting, and now only if the uniqueness scan is skipped — the CM-1 discipline (corpus read + candidate-scan + record-at-draft-time) prevents duplicates by construction. If a collision is ever observed, it is detected by direct read of the candidate directory (both files visibly claim the same number) and resolved by authority, not by silent renumbering. Candidate numbering and corpus numbering are the same sequence (reserved corpus numbers), so a candidate never collides with the corpus.

---

## 4. D6-C — Provenance Model Consolidation

Header model verified (CM-5, DA-3/DA-4/DA-5):

```
**Candidate Number:** CAND-<NNNN>
**Status:** Candidate
**Created:** <date>
**Provenance:**
- Origin: <programme | authority-act | strategic-work | unaffiliated>
- Source Refs: <by reference>
- Disposition Authority: external
  Supersedes: <optional — ADR or CAND identifier>
  Disposition: <optional — recorded only by external authority>
```

### Validation Questions

| Question | Confirmation |
|---|---|
| Project ownership preserved | ✅ — Origin never implies programme ownership; README PWA-2/3/7; ownership persists after programme closure/dormancy |
| Cross-cutting origin supported | ✅ — `strategic-work` / multi-programme `programme` origin names participating programmes/tranches/acts **by reference** without forced programme ownership (DA-4) |
| Unaffiliated origin supported | ✅ — `unaffiliated` is a first-class Origin value (adr-draft; D4 §8) |
| Source references remain by-reference | ✅ — adr-draft ("cite paths and locators; do not copy content") and adr-governance Reference Discipline agree |
| Authority ownership remains external | ✅ — `Disposition Authority: external`; `Disposition:` written only by external authority (adr-draft constraint; PWA-6; T2-R6) |

---

## 5. D6-D — Sidecar Contract Matrix

All five sidecars, consolidated:

| Sidecar | Producer | Consumer | Location | Purpose | Authority Boundary |
|---|---|---|---|---|---|
| `CAND-<NNNN>-<slug>-quality-review.md` | adr-quality | adr-determine; adr-draft (re-drafting); adr-lifecycle | `.fugue/work/adr-candidates/` | ADR Quality Assessment (Q-01…Q-10, AP register, DR-01, band) | Advisory — evaluates; never accepts/rejects/determines readiness; candidate read-only |
| `CAND-<NNNN>-<slug>-decor-assessment.md` | adr-decor | adr-determine (Path B); adr-lifecycle | `.fugue/work/adr-candidates/` | Strategic architectural assessment (Q-11 five lenses, overrides, derived profiles) | Advisory — optional (P-01); never determines validity or readiness; never merged into the ADR |
| `CAND-<NNNN>-<slug>-readiness-determination.md` | adr-determine | External authority; adr-lifecycle | `.fugue/work/adr-candidates/` | Readiness recommendation (READY / REQUIRES REVISION / REQUIRES ADDITIONAL EVIDENCE / NOT READY + rationale) | Advisory — READY ≠ acceptance; NOT READY ≠ rejection; no disposition |
| `CAND-<NNNN>-<slug>-governance-traceability.md` | adr-governance | External authority; adr-lifecycle | `.fugue/work/adr-candidates/` | Governance Traceability Package (references, dependency map, gaps, traceability assessment) | Advisory — consume-by-reference only; creates no governance; "No Governance References Found" valid |
| `CAND-<NNNN>-<slug>-lifecycle-guidance.md` | adr-lifecycle | External authority; adr-draft (re-drafting) | `.fugue/work/adr-candidates/` | Lifecycle Guidance Record (state + evidence, promotion/revision guidance, supersession, next actions) | Advisory — derives state from artefacts; never changes state, promotes, or records dispositions |

Consistency verified: every skill names exactly one sidecar; no skill writes another's sidecar; no skill writes outside `.fugue/work/adr-candidates/`; no skill writes `docs/adr/`; all sidecars survive REJECTED/DEFERRED disposition (evidence continuity, README CM-3).

---

## 6. D6-E — Promotion & Supersession Consolidation

The complete candidate-to-corpus model, verified consistent against D4, DN-4, CM-4:

```
Candidate (adr-draft, CAND-NNNN, provenance)
    ↓
Review (adr-quality; optional adr-decor — Path A/B)
    ↓
Determination (adr-determine — advisory)
    ↓
AUTHORITY ACT (external — accept / defer / reject)
    ↓
Promotion (authority act — ADR-NNNN into docs/adr/, provenance collapses to Origin)
    ↓
Supersession (where applicable — within the same authority promotion act)
```

### Validation Questions

| Question | Answer |
|---|---|
| **Who may promote?** | External authority only — via an explicit authority act. No skill promotes (AC-06 / T2-R6 / CR-05; every skill's may-not list; README CM-2). |
| **Who may supersede?** | External authority — supersession is realised through the promotion act of the superseding ADR (it carries `Supersedes:` from draft time, written by adr-draft as a *claim*; the status change is the authority's). |
| **Who writes Disposition?** | External authority only — into the candidate header `Disposition:` field for REJECTED/DEFERRED, or via the promotion act for ACCEPTED. adr-draft explicitly never writes it; adr-lifecycle reads it. |
| **Who writes Superseded-By?** | The external authority, within the single approval-gated promotion act (DN-4/CM-4) — the back-pointer write is part of the authority's disposition, never a skill action, because `docs/adr/` is protected. |
| **Which actions require authority?** | Acceptance (promotion into `docs/adr/`), rejection, deferral, supersession status change, `Superseded-By:` back-pointer, duplicate-number resolution. *Everything else* — discovery, analysis, drafting, review, determination, traceability, lifecycle guidance — is advisory capability. |

---

## 7. D6-F — Candidate Lifecycle Reference Model

Produced as a standalone consolidated reference:
**`tests/results/ADR-SKILLS/AS-T2/phase5-consolidation/AS-T2-D6-candidate-lifecycle-reference.md`**

It consolidates the ratified lifecycle (AS-T1-D2 §3) with the artefacts expected at each stage. It is a reference model, not a redesign; it introduces no new states (no ADR-dormancy, per O-2) and changes no behaviour.

---

## 8. Structural Validation Requirements Confirmation

| Requirement | Evidence |
|---|---|
| Naming Model Verified | §3 |
| Provenance Model Verified | §4 |
| Sidecar Model Verified | §5 |
| Promotion Model Verified | §6 |
| Supersession Model Verified | §6 |
| Lifecycle Model Verified | §7 + reference model deliverable |
| No contradictory skill behaviour exists | §2.2 — none found (C-1/C-2 were artefact-level, both corrected) |
| No contradictory candidate contracts exist | §2.4 |
| No authority-boundary violations exist | §5 matrix, §6 table — all boundaries intact |

## 9. Boundary Rules Verification

| Rule | Verified |
|---|---|
| No candidate ADRs created | ✅ — candidate dir still README only |
| No skills executed | ✅ — contract review only |
| No validation samples run | ✅ — reserved for D7 |
| No authority acts created | ✅ |
| No ADRs promoted | ✅ — `docs/adr/` untouched (highest remains ADR-0106) |
| No D4/D5 modification | ✅ — ratified baseline docs untouched; corrections touched only implemented artefacts (README, adr-draft step) |
| No FM-M5 modification | ✅ |

## 10. Conclusion

AS-T2-D6 is complete. A single consolidated candidate model now exists across the surface, READMEs and eight skills; the two inconsistencies found were corrected (five-sidecar README consolidation; duplicate-numbering prevention); promotion and supersession mechanics are unambiguous; authority boundaries are intact.

Tranche deliverable status: D1–D6 COMPLETE. The only remaining deliverable is **AS-T2-D7 — Validation Execution**, the first end-to-end behavioural proof of the suite.

AS-T2-D6

STATUS = COMPLETE

End of Verification Report.