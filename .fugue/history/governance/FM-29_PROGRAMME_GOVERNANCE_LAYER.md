# FM-29 — Programme Governance Layer Introduction

**Record ID:** FM-29
**Series:** Fugue Model methodology findings (FM queue)
**Title:** Programme Governance Layer Introduction
**Date:** 2026-10-14 (per session clock; the FM-10 dating-authority question remains open and applies to this record's own dating)
**Status:** PROPOSED
**Validation:** PENDING VALIDATION
**Approved:** NO. This record is not approved and must not be treated as adopted. FM adoption decisions occur at baseline review (`.agents/skills/fugue-governance/procedures/baseline-review.md`); recording a finding is not the same as adopting a finding.

---

## Provenance

- **Directive:** user instruction (figurativelycthulhu, received 2026-10-13): "Create FM-XXX Programme Governance Layer Introduction… Status: PROPOSED… Validation Required: Execute the governance model against HITL-3 before requesting final approval… Do not mark approved. Mark: PENDING VALIDATION."
- **Numbering:** FM-29 is the next ID after FM-28 (`FUGUE_BASELINE.md` §7, 28 items, all dispositioned by `BASELINE_REVIEW.md` Part 1, 2026-10-12). Verified 2026-10-14 by direct search: no `FM-29` occurrence exists anywhere in the repository (zero matches). This search also falsifies the risk that the ID was already taken.
- **Placement:** `.fugue/history/governance/FM-29_PROGRAMME_GOVERNANCE_LAYER.md` — new file, matching the governance-record naming convention of that directory (all-caps filenames: `BASELINE_REVIEW.md`, `PROMOTION_APPLICATION_RECORD.md`, et al.). No existing record was overwritten. The write is made under the user directive cited above, which is the recorded approval for this specific creation.
- **Source material:** `HITL_3_PROGRAMME_COMPLETION_DETERMINATION.md` (2026-10-13, analysis artefact); `.fugue/HISTORY_MIGRATION_REPORT.md` (2026-10-13); the programme-governance skill suite v0.1 (`programme-open`, `fugue-programme-determine`, `readiness-determine`, `programme-close` — all `chorais/.agents/skills/<name>/SKILL.md`); `.fugue/state/prior-tranche.md` (P-R15 post-closure sequence).

---

## Objective

Document the introduction of the **programme governance layer** — the programme-level skills and artefacts that bracket tranche execution — as a methodology finding routed for review and validation.

The layer introduces a programme lifecycle stage above tranches:

```text
Programme Open → Programme Startup → Tranche Open → Execution → Reconciliation
→ Ratification → Tranche Closure → Programme Determine
→ Programme Completion Authority → Programme Close
```

(source: `.agents/skills/programme-open/SKILL.md` §Lifecycle Position)

---

## Scope

Seven components. Each currently exists only as a v0.1 draft skill spec or an operational migration record; none is adopted by this FM record.

| # | Component | Current state | Evidence |
|---|---|---|---|
| 1 | **History Root** — `.fugue/history/` as the canonical programme-record location; `conversation_history/` retired non-destructively to `archive/conversation_history/`; pointer at `conversation_history/RELOCATED.md` | Operational (migration completed 2026-10-13) | `.fugue/HISTORY_MIGRATION_REPORT.md` §1 (671 files / 115 dirs / 11,969,830 bytes copied, verified, retired without deletion) |
| 2 | **programme-open** — establishes a programme before any tranche work; repository discovery + user interview + completion model | v0.1 (Draft), Mutating | `.agents/skills/programme-open/SKILL.md` frontmatter; outputs: `programme-charter.md`, `programme-completion-model.md`, `programme-debt-register.md`, `programme-map.md` |
| 3 | **programme-determine** (`fugue-programme-determine`) — analyses a completed programme as a historical, technical, and governance artefact; analysis only, no governance mutation | v0.1 (Draft); body declares analysis-only | `.agents/skills/fugue-programme-determine/SKILL.md` §Purpose, §Principle 4 |
| 4 | **readiness-determine** — evaluates whether a completed programme is ready to transition to its target state; decision support only | v0.1 (Draft), Read-Only | `.agents/skills/readiness-determine/SKILL.md` frontmatter; classifications READY / READY_WITH_ACCEPTED_GAPS / CONDITIONALLY_READY / NOT_READY |
| 5 | **programme-close** — retires a completed programme and preserves it as a complete historical governance record; verifies preconditions PC-1…PC-4, freezes and archives, retires operational state | v0.1 (Draft), Mutating | `.agents/skills/programme-close/SKILL.md` §Preconditions, §Archive Mapping |
| 6 | **Startup integration** — `fugue-startup` consumes `programme-map.md`, `tranche-map.md`, `programme-charter.md`, `programme-debt-register.md`; startup reconstructs position and does not own programme topology | Proposed integration | `.agents/skills/programme-open/SKILL.md` §Relationship To Other Skills → fugue-startup |
| 7 | **Tranche integration** — `fugue-tranche-open` consumes `programme-charter.md`, `programme-completion-model.md`, `programme-debt-register.md`; programme context must inform tranche chartering | Proposed integration | `.agents/skills/programme-open/SKILL.md` §Relationship To Other Skills → fugue-tranche-open |

---

## Validation Required

Execute the governance model against **HITL-3** before requesting final approval.

HITL-3 is the only available completed programme, and it predates the layer. It is therefore the correct adversarial validation case: a completed programme with

- no programme-open artefacts (charter, completion model, debt register, programme map — none exist),
- a programme determination recorded only as a non-authoritative analysis artefact (`HITL_3_PROGRAMME_COMPLETION_DETERMINATION.md` §Standing of This Document),
- its two programme-level authority stages — the HITL-3 Completion Determination and the ECOS Readiness Determination — unexercised by design (P-R15 post-closure sequence; `.fugue/state/prior-tranche.md` §Successor-Input Location; `.fugue/history/HITL-3/Batch-P/SUCCESSOR_INPUTS.md` §2 rows 1–2).

---

## Validation Activities

| # | Activity | Status | Result / Output |
|---|---|---|---|
| 1 | Review FM artefact | DONE (2026-10-14) | Reviewed against governance-record conventions and FM-queue precedent before execution; scope grounded in the seven sources above |
| 2 | Run `readiness-determine` against HITL-3 | DONE (2026-10-14) | Result: **CONDITIONALLY_READY** (confidence 65, MODERATE). Outputs: `.fugue/state/fm-29-validation/readiness-determination.md`, `readiness-gap-register.md`, `readiness-authority-brief.md`. Target state: ECOS Entry (grounded in the P-R15 post-closure sequence) |
| 3 | Run `programme-close` against HITL-3 | DONE (2026-10-14, Phases 1–2 only) | Result: **STOP** at Phase 2 — mandatory conditions unsatisfied. Outputs: `.fugue/state/fm-29-validation/programme-close-checklist.md`, `closure-blockers.md` (blockers B1–B4 + advisory B5). Nothing was frozen, archived, or retired; no state mutated |
| 4 | Capture findings | DONE (2026-10-14) | Findings F1–F9 recorded in §Validation Findings below |
| 5 | Update governance artefacts if required | PARTIAL | F1 fixed this session (defect fix, user-approved category): `programme-close/SKILL.md` frontmatter description corrected. F2–F8 recorded as proposals for the baseline-review gate — recorded, not applied (recording ≠ adopting) |
| 6 | Route FM for final sign-off | DONE (2026-10-14) | Routed to baseline review per §Sign-Off Route. Status remains **PROPOSED / PENDING VALIDATION**; not approved |

---

## Validation Findings

Captured during validation activities 2–3 (2026-10-14). Each finding is recorded with evidence; none is applied to the target skills except F1 (defect fix, see activity 5).

| ID | Finding | Evidence | Class |
|---|---|---|---|
| F1 | `programme-close/SKILL.md` frontmatter description is a verbatim copy of `fugue-tranche-open`'s description ("Open a new tranche and perform the inter-tranche → active-tranche transition…") — it misdescribes the skill it introduces | `.agents/skills/programme-close/SKILL.md` L3 vs `.agents/skills/fugue-tranche-open/SKILL.md` L3 — verbatim-identical description text (read 2026-10-14) | **Defect — fixed this session** (description corrected to describe programme-close; one-line, factual) |
| F2 | `fugue-programme-determine/SKILL.md` frontmatter lacks the Version / Classification / State Impact metadata block present on the other three programme skills; its read-only posture is stated in body text only (§Purpose, §Principle 4) | Read of the four skill frontmatters, 2026-10-14 | Consistency defect — **proposed** |
| F3 | `readiness-determine` declares **State Impact: Read-Only** yet names three output files (`readiness-determination.md`, `readiness-gap-register.md`, `readiness-authority-brief.md`) with **no declared locations** — placement of decision-support outputs (working state vs programme records) is unspecified | `.agents/skills/readiness-determine/SKILL.md` frontmatter vs §Outputs | Draft inconsistency — **proposed** |
| F4 | `programme-close` Phase 2 names `closure-blockers.md` with no location, while Phase 8 specifies `.fugue/state/` for its outputs — inconsistent output specificity | `.agents/skills/programme-close/SKILL.md` §Phase 2 vs §Outputs | Minor — **proposed** |
| F5 | `programme-close` assumes programme-open artefacts exist; **no defined path for pre-layer programmes**. HITL-3 case: Phase 1 load fails on 5 of 6 artefacts (`programme-charter.md`, `programme-completion-model.md`, `programme-inputs.md`, `programme-debt-register.md`, `programme-map.md` all absent); the checklist's Artefacts section is unsatisfiable as written. The STOP-at-Phase-2 behaviour is nonetheless correct and evidence-aligned | Validation run 3 (`.fugue/state/fm-29-validation/programme-close-checklist.md` §Phase 1) | Gap — **proposed**: an explicit legacy-programme provision |
| F6 | `programme-close` has **no material-state (committed/pushed) check**. The rehearsal showed Phases 3–4 would archive records without surfacing that the Batch P capability state is uncommitted (64 modified files / ~12,431 insertions; HEAD `b40c4439`) — the archive would silently freeze a documentary state divergent from the material state. Matches determination recommendation §A.1 (observed twice: Batch M committed; Batch P not) | `HITL_3_PROGRAMME_COMPLETION_DETERMINATION.md` L353–355, L506 | Gap — **proposed**: closure checklist line for material state |
| F7 | PC-1's accepted examples ("programme determination, programme completion determination, programme review") do not state whether a **non-authoritative analysis artefact** qualifies. HITL-3 hits the ambiguity immediately: a completed determination exists, but it is declared analysis-only and sits outside programme-record locations | `.agents/skills/programme-close/SKILL.md` §PC-1; `HITL_3_PROGRAMME_COMPLETION_DETERMINATION.md` §Standing of This Document | Ambiguity — **proposed**: tighten PC-1 wording |
| F8 | Cross-skill procedure reference: `fugue-tranche-closure` Phase 9 references `procedures/successor-charter-formation.md` relative to its own directory, which contains only `SKILL.md` (verified by listing, 2026-10-14); the file exists at `.agents/skills/fugue-governance/procedures/successor-charter-formation.md`. Reference-resolution across skill directories is unspecified. This also explains the DRAFT successor charter's "missing procedure" note, which was directory-scoped and accurate for its own directory | `.agents/skills/fugue-tranche-closure/` (listing, 2026-10-14); `.agents/skills/fugue-tranche-closure/SKILL.md` L382–383 (reference verified by search, 2026-10-14); `.agents/skills/fugue-governance/procedures/` (listing, 2026-10-14); `.fugue/history/HITL-3/Batch-P/SUCCESSOR_TRANCHE_CHARTER.md` header note | Minor — **proposed** |
| F9 | **Positive validation result.** `readiness-determine` executed successfully against a pre-layer programme by anchoring to the determination + successor inputs (decision support delivered without programme-open artefacts); `programme-close`'s STOP-at-Phase-2 behaviour correctly blocked premature closure. The layer's value is demonstrated by the gaps themselves: programme-open artefacts would have answered PC-1/PC-2/PC-4 and the checklist's Artefacts section directly — programme-open's own success criterion (`programme-open/SKILL.md` §Success Criteria) | Validation runs 2–3 (outputs in `.fugue/state/fm-29-validation/`) | Validation evidence **for** the layer |

---

## Sign-Off Route

1. **Validation findings recorded** — this record, §Validation Findings (F1–F9), with validation outputs at `.fugue/state/fm-29-validation/`.
2. **Route: baseline-review gate.** Per `.agents/skills/fugue-governance/procedures/baseline-review.md`, FM decisions occur at review, never ad hoc. The next baseline review dispositions FM-29 (ADOPT / ADOPT WITH AMENDMENT / DEFER / SUPERSEDED / REJECT).
3. **If adopted:** promotion application (recording the approved text into target models) is a separate, authority-directed action — precedent: `BASELINE_REVIEW.md` §Scope Statement binding limits ("the *Recorded update* step … is a separate, authority-directed action").
4. **Final sign-off:** recorded authority (tech lead). This record never marks itself approved.

---

## Non-Goals

- This record does not mark the layer adopted or approved; status is exactly **PROPOSED / PENDING VALIDATION**.
- The validation runs against HITL-3 were rehearsals, not authority acts: `readiness-determine` is read-only decision support and performed no transition; `programme-close` was stopped at Phase 2 by design and archived nothing.
- This record creates no programme state for HITL-3, exercises no authority stage, lifts no pause, and opens no successor.
- This record does not modify ratified history; the only artefact edit performed under activity 5 is the F1 defect fix (frontmatter description).