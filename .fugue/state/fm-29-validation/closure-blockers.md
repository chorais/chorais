# Closure Blockers — HITL-3 Programme Close (FM-29 Validation Rehearsal)

**Date:** 2026-10-14
**Generated at:** Phase 2 STOP (companion: `programme-close-checklist.md`, same directory)
**Standing:** Rehearsal output. Records why programme-close cannot proceed against HITL-3 today. Remediation of these blockers is an authority matter (the P-R15 post-closure sequence); this record directs no action and grants none.

---

| # | Blocker | Precondition | Evidence |
|---|---|---|---|
| B1 | **No recorded programme completion authority.** The HITL-3 Completion Determination authority stage is unexercised by design; programme-close may not act as the completing authority | PC-2 | `.fugue/history/HITL-3/Batch-P/SUCCESSOR_INPUTS.md` §2 row 1 (with post-recording status note); `.fugue/state/prior-tranche.md` §Successor-Input Location; skill §PC-2 |
| B2 | **Successor state not explicitly recorded.** Successor identity "TBD BY AUTHORITY"; the only charter artefact is DRAFT / NOT APPROVED | PC-4 | `.fugue/history/HITL-3/Batch-P/SUCCESSOR_TRANCHE_CHARTER.md` L1–6, L14; `SUCCESSOR_INPUTS.md` §7.1; skill §PC-4 |
| B3 | **Determination of record not in a programme-record location.** The completed determination is a non-authoritative analysis artefact at the repository root, not archived under the history root's programme records; PC-1's examples do not state whether such an artefact qualifies | PC-1 (+ checklist Historical Readiness) | `HITL_3_PROGRAMME_COMPLETION_DETERMINATION.md` §Standing (L8–14); FM-29 finding F7 (PC-1 ambiguity) |
| B4 | **Programme-open artefacts absent** (charter, completion model, debt register, programme map, programme inputs) — the programme predates the layer; the checklist's Artefacts section is unsatisfiable as written; the skill defines no legacy-programme provision | Checklist Artefacts; Phase 1 load | FM-29 finding F5; checklist Phase 1 table (five ABSENT rows) |
| B5 (advisory) | **Material state uncommitted.** Phases 3–4 would have archived records without surfacing that the Batch P capability state is uncommitted (64 files / ~12,431 insertions; HEAD `b40c4439`); the skill has no material-state check | (no precondition — discovered gap) | determination L353–355, L40; §A.1 L506; FM-29 finding F6 |

---

## Interpretation

- The STOP behaviour itself is **correct and evidence-aligned**: every blocker is real, recorded, and independently corroborated.
- Blockers B1–B3 are precisely the authority stages the P-R15 post-closure sequence reserves (the HITL-3 Completion Determination; the ECOS Readiness Determination; the successor decision) — programme-close's preconditions correctly refuse to let an archival act substitute for them.
- Blocker B4 is a layer-era gap, not a HITL-3 failure: programme-open artefacts would have satisfied the checklist directly (FM-29 finding F9).
- Blocker B5 validates determination recommendation §A.1 (observed twice across the programme: Batch M committed and pushed; Batch P not) — a closure checklist line for material state would have surfaced it mechanically.
- **Nothing was frozen, archived, or retired by this rehearsal.** A genuine programme close remains blocked until B1–B3 are satisfied by recorded authority and B4 is either waived or remediated.