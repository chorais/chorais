# Candidate ADR Lifecycle Reference Model

**Programme:** ADR-SKILLS
**Tranche:** AS-T2
**Deliverable:** AS-T2-D6-F
**Status:** COMPLETE
**Type:** Consolidated Reference Model (no redesign; no behaviour change)
**Date:** 2026-11-04

This is the single consolidated reference for the candidate ADR lifecycle, consolidating the ratified model (AS-T1-D2 §3, D4 as amended, D5-3 CM-1…CM-5, DN-2…DN-4, DA-1…DA-6, PWA-1…PWA-8) with the artefacts expected at each stage. Operational summary also lives in `.fugue/work/adr-candidates/README.md`.

## Canonical Lifecycle

```text
IDEA → CANDIDATE → UNDER REVIEW → ACCEPTED
                        ↘ REQUIRES REVISION (loop back to CANDIDATE)
                        ↘ DEFERRED / REJECTED (retained in candidate area, disposition recorded)
                        ↘ SUPERSEDED (corpus-side, via authority promotion act)
```

**No `DORMANT` ADR state exists** (AS-T1-D2 O-2): programme dormancy is an FM-M5 programme-level capability, separate from ADR lifecycle state.

**All state transitions are applied only by external authority** (CR-05 / PWA-6 / AC-06). Skills recommend; authority disposes.

---

## IDEA

**Meaning:** an architectural question, proposal or analysis exists; no ADR artefact yet.

**Location:** none required (AS-T1-D4 §5 — "No repository placement required").

**Artefacts expected:**

| Artefact | Producer |
|---|---|
| ADR Context Package (Known/Unknown/Assumed) | adr-discover |
| Architecture Analysis Package (optional at this stage, mandatory before drafting) | adr-analyse |

**Exit:** an Architecture Analysis Package exists → drafting may begin.

---

## CANDIDATE

**Meaning:** a candidate ADR exists in the candidate area, awaiting review.

**Location:** `.fugue/work/adr-candidates/CAND-<NNNN>-<slug>.md` (CM-1; project-owned, PWA-2).

**Artefacts expected:**

| Artefact | Producer | Notes |
|---|---|---|
| Candidate ADR — 11 canonical sections + CM-5 provenance block | adr-draft | `Candidate Number:` = reserved corpus number (next free: **0107**); `Status:` Candidate |
| — | — | Review sidecars absent; number reserved at draft time; uniqueness verified against existing candidates |

**Exit paths:** review begins (→ UNDER REVIEW); revision or re-drafting remains here.

---

## UNDER REVIEW

**Meaning:** review sidecars exist beside the candidate.

**Location:** unchanged — sidecars live beside the candidate in `.fugue/work/adr-candidates/` (CM-3).

**Artefacts expected (cumulative as reviews run):**

| Artefact | Producer | Notes |
|---|---|---|
| `-quality-review.md` | adr-quality | Mandatory input: candidate + Architecture Analysis Package; Q-01…Q-10, AP register, DR-01, band |
| `-decor-assessment.md` | adr-decor | **Optional** (P-01); Path B; "Missing DECOR ≠ Failure" |
| `-readiness-determination.md` | adr-determine | Advisory: READY / REQUIRES REVISION / REQUIRES ADDITIONAL EVIDENCE / NOT READY |
| `-governance-traceability.md` | adr-governance | Consume-by-reference; "No Governance References Found" valid |
| `-lifecycle-guidance.md` | adr-lifecycle | State + evidence; promotion/revision guidance; advisory |

**Exit paths:**

| Outcome | Route |
|---|---|
| REQUIRES REVISION | Loop back to CANDIDATE — adr-draft re-drafts; review history preserved in provenance; sidecars updated by re-review |
| Authority act: ACCEPTED | → ACCEPTED (promotion) |
| Authority act: DEFERRED | → DEFERRED (retained here, `Disposition:` recorded) |
| Authority act: REJECTED | → REJECTED (retained here, `Disposition:` recorded) |

---

## ACCEPTED

**Meaning:** external authority accepted the decision; the candidate has been promoted into the corpus.

**Location:** `docs/adr/ADR-<NNNN>-<slug>.md` — **only** records live here.

**Artefacts expected:**

| Artefact | Actor | Notes |
|---|---|---|
| Promoted ADR with rich corpus header | External authority (promotion act) | `CAND-` prefix dropped; same reserved `NNNN`; provenance collapses into `Origin:` field + disposition-act reference (DA-5) |
| Supersession edits (if applicable) | External authority, within the same promotion act | Promoted ADR carries `Supersedes:`; superseded corpus ADR gains `Superseded-By:` + Status `Superseded` (DN-4/CM-4) |

Sidecars remain attached to the (now-empty) candidate slot for evidence continuity, or travel per authority practice; the corpus record is the authoritative artefact.

---

## DEFERRED

**Meaning:** external authority deferred the decision.

**Location:** remains in `.fugue/work/adr-candidates/` — never deleted.

**Artefacts expected:** candidate header `Disposition: Deferred` (written by external authority, PWA-6) + all review sidecars retained as evidence.

**Exit:** future revival by authority act → back to UNDER REVIEW; supersession by another decision.

---

## REJECTED

**Meaning:** external authority rejected the decision.

**Location:** remains in `.fugue/work/adr-candidates/` — never deleted (evidence of decisions considered and declined).

**Artefacts expected:** candidate header `Disposition: Rejected` + all review sidecars retained.

**Exit:** terminal; may be referenced by future candidates as a prior consideration.

---

## SUPERSEDED

**Meaning:** the corpus record has been replaced by a later accepted decision.

**Location:** remains in `docs/adr/` as architectural history (D4 §5) — superseded ADRs are part of the record, not removed.

**Artefacts expected:** corpus ADR with `Status: Superseded` + `Superseded-By: ADR-<NNNN>` back-pointer; the superseding record carries `Supersedes: ADR-<NNNN>`. Both writes occur within the single authority promotion act.

**Discovery:** `adr-discover` continues to surface superseded corpus ADRs, marked superseded.

---

## Stage × Skill × Sidecar Summary

| Stage | Skills that act | Sidecars present | Authority role |
|---|---|---|---|
| IDEA | adr-discover, adr-analyse | none | none |
| CANDIDATE | adr-draft | none | none |
| UNDER REVIEW | adr-quality, adr-decor (opt), adr-determine, adr-governance, adr-lifecycle | up to five | none (reviews advisory) |
| ACCEPTED | — (authority act) | — | **promotes** |
| DEFERRED | — (authority act) | retained | **records disposition** |
| REJECTED | — (authority act) | retained | **records disposition** |
| SUPERSEDED | — (authority act) | — | **promotion-act edits** |

---

## Authority-Required Actions (complete list)

1. ACCEPTED — promotion into `docs/adr/`
2. REJECTED / DEFERRED — `Disposition:` header writes
3. SUPERSEDED — status change + `Superseded-By:` back-pointer
4. Duplicate candidate-number resolution (if ever observed)

Everything else in the lifecycle is advisory capability. No skill performs any of the four actions above (AC-06 / T2-R6 / CR-05).

---

End of Candidate Lifecycle Reference Model — AS-T2-D6-F.