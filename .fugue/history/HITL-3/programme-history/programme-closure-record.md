# HITL-3 Programme Closure Record

**Artefact class:** programme-history record — the permanent historical interpretation of the programme
**Closure date:** 2026-10-14
**Executed by:** programme-close (programme governance layer), under the Tech Lead programme-close directive of 2026-10-14
**Predecessors consumed as inputs:** the HITL-3 Programme Completion Determination (accepted as determination-of-record), the Completion Authority record (AUTHORISED_COMPLETE_WITH_ROUTED_DEBT), the FM-29 validation outputs (readiness determination, gap register, authority brief, close checklist, blockers), Batch P closure records, `tranche-map.md`, routed-debt records, successor-input records
**Standing:** this record performs programme close only. It determines nothing new, evaluates no readiness, and grants no authority beyond recording the closure outcome authorised by the completion-authority record.

---

## 1. Programme Identity

| Field | Value |
| --- | --- |
| Programme | HITL-3 |
| Opened | 2026-09-07 — "HITL-3 — Critical Resolution & Hardening" (issue intake HITL-3-001…008) |
| Closed | 2026-10-14 (this record); final tranche Batch P closed 2026-10-13 (P-R15, ratified P-R14) |
| Lifecycle | A → P — executed batches A, B, C, C+1, D, D+1, E, F, G, H, I, J, K, L, M, N, O, P (D+2 announced, never executed; G.7 planned, never recorded) |
| Classification | **Hybrid Programme** |
| Original objective | Fix eight blocking production issues; "100% determinism, zero regressions"; prepare for GA |
| Final realised objective (P charter, verbatim) | "Complete governed cluster cognition as LLM-executing and deployment-reachable while retiring remaining HITL-owned capability and governance debt prior to ECOS consideration." |
| Determination | COMPLETE WITH ROUTED DEBT |
| Completion authority | AUTHORISED_COMPLETE_WITH_ROUTED_DEBT (2026-10-14) |
| Successor | ECOS — authorised as destination (§7) |

There was no single stable objective: the determination records at least four material re-scopes and a stable throughline — determinism and governance-first reliability of the runtime — around which the objective escalated roughly once per week for five weeks (determination Part 1, L69–106).

## 2. Hybrid Programme Assessment

This section exists so that no future reviewer mistakes governance evolution for programme failure.

**Which modern programme artefacts did not exist:** `programme-charter.md`, `programme-completion-model.md`, `programme-inputs.md`, `programme-map.md` — and, additionally, `programme-debt-register.md` and `programme-open-report.md`.

**Why they did not exist:** HITL-3 opened on 2026-09-07, before programme-open, programme-determine, readiness-determine, and programme-close existed. It evolved through multiple Fugue governance generations and gained formal tranche governance only in its later lifecycle — the Fugue Governance Core v1.0 was created 2026-10-06 and the first Fugue-governed tranche was Batch N. Requirements that post-date a programme's opening cannot be retroactively applied to it.

**Which authoritative records substituted for them** (per the directive Legacy Programme Rule; accepted as authoritative by the Completion Authority record §3.3):

| Absent artefact | Authoritative substitute |
| --- | --- |
| programme-charter.md | determination findings — `HITL_3_PROGRAMME_COMPLETION_DETERMINATION.md` Part 1 (objective evolution, L69–106) |
| programme-completion-model.md | determination outcome (Part 7 verdict, L436–448) + readiness findings (T1–T8; conditions C1–C6) |
| programme-inputs.md | historical tranche lineage (`tranche-map.md`; determination lineage L46–69) + successor inputs and routed debt (`Batch-P/SUCCESSOR_INPUTS.md` §2–§6) + governance records (FM-29 validation outputs) |
| programme-map.md | `tranche-map.md` + determination lineage analysis (Parts 1–2; Programme Lineage at a Glance, L46–69) |
| programme-debt-register.md | determination Part 7 ledger + `SUCCESSOR_INPUTS.md` §2 routing table (12 rows, 0 UNKNOWN destinations) |
| programme-open-report.md | tranche records (Batch-N onward) + determination lineage analysis |

**Are the substitutions sufficient for closure?** **Yes.** The Completion Authority exercised under the directive's Legacy Programme Rule accepted exactly these records as authoritative substitutes, answered Q1–Q5 on them, and recorded the absence of programme-open artefacts as a **Legacy Programme Governance Gap** — explicitly not a completion blocker (completion-authority-record.md §3.2, §9(a)). This closure record restates that recording, as required. The substitutions are observations of governance evolution, not closure defects.

**Corollary provenance note:** the programme governance layer itself — programme-determine, readiness-determine, programme-open, programme-close — was designed against, validated on, or first exercised through HITL-3 (FM-29 validation ran readiness-determine and programme-close rehearsal against HITL-3; the completion authority and this close were executed against it). HITL-3 could not have possessed the layer's artefacts, because the layer was built from HITL-3's experience. See §10.

## 3. Determination Result

**COMPLETE WITH ROUTED DEBT** — `programme-history/HITL_3_PROGRAMME_COMPLETION_DETERMINATION.md` Part 7 (L436–448).

Standing: the determination is an analysis artefact by its own declaration (L8–14); as a document it grants no authority. Under the directive's rule for hybrid programmes, the Completion Authority **accepted it as the determination-of-record** for HITL-3 (completion-authority-record.md §3.3) — the acceptance act was the authority's, recorded 2026-10-14. This resolves the F7 standing ambiguity for this programme.

Key justification, as recorded (L442–444): not NOT COMPLETE — the final tranche's authorised objective was achieved within recorded boundaries and Batch P closed with disposition CLOSED, explicitly not CLOSED WITH RECORDED VARIANCE, with compliance review at 0 variance; not plain COMPLETE — a standing pause (ADR-RX-01) was never lifted, catalogued debt is routed to named destinations, the full suite is not green (R2/R3 ratified drift with recorded owners), and the register is recorded but not consolidated. The programme's own principle governs the label: "Minimal debt is catalogued debt, not silent debt."

## 4. Completion Authority

**AUTHORISED_COMPLETE_WITH_ROUTED_DEBT** — `programme-history/completion-authority-record.md`, decision date 2026-10-14, Tech Lead directive provenance.

Authority questions: Q1 objectives substantially achieved — **YES**; Q2 debts sufficiently dispositioned — **YES**; Q3 any issue requiring HITL-3 continuation — **NO**; Q4 ECOS authorised successor destination — **YES**; Q5 repository state materially prevents completion — **NO**.

Conditions binding downstream consumption (record §9, unchanged by close): (a) the Legacy Programme Governance Gap is recorded and is not a blocker — restated here per §2; (b) the material-state classification is recorded — Batch P surface committed and pushed at `a5e2d52e`/`0d20ecba`, remaining working-tree changes classified as post-programme evolution; (c) sequencing — the completion stage only was performed; the ECOS Readiness Determination remains the next authority stage; (d) constraints in force unchanged — ADR-RX-01 pause in force; post-closure cluster execution/activation/unfencing require separate recorded authority; P-S1/P-S2 expired; (e) the successor tranche charter remains DRAFT and unapproved.

FM-29 rehearsal blockers, for the record (closure-blockers.md): B1 resolved by the completion-authority record (PC-2); B3 resolved by determination-of-record acceptance (PC-1); B4 resolved as the Legacy Programme Governance Gap; B2 resolved at programme level (PC-4 — successor programme recorded; tranche identity TBD BY AUTHORITY at next tranche-open, by design); PC-3 already satisfied; advisory B5 answered by fresh git evidence (§6 of the authority record).

## 5. Readiness Result

**CONDITIONALLY_READY** — confidence 65 (MODERATE) — `programme-history/readiness-determination.md` (FM-29 Validation Activity 2; decision support only; it does not perform the ECOS Readiness Determination). Companion artefacts: `readiness-authority-brief.md` (archived); `readiness-gap-register.md`, `programme-close-checklist.md` (rehearsal), and `closure-blockers.md` preserved in place at `.fugue/state/fm-29-validation/` and cited from here.

Requirements posture at rehearsal: T5 capability floor, T6 corpus consumable, T7 pauses carried — SATISFIED; T1 determination of record, T3 destinations/owners — PARTIALLY SATISFIED (both subsequently satisfied: T1 by the completion authority's determination-of-record acceptance; T3 was already complete at 0 UNKNOWN, the partial flag concerned physical distribution); T2 register consolidation, T4 successor charter approved, T8 material state — UNSATISFIED at rehearsal time.

Condition mapping (completion-authority-record.md §9): **C1** satisfied — the completion authority record exists; **C5** satisfied — the Batch P execution surface is committed and pushed (`a5e2d52e`/`0d20ecba`; the rehearsal's T8/G6 uncommitted-state finding is superseded by this evidence); **C6** accepted via the Legacy Programme Rule; **C2, C3, C4** remain open for the successor stage — acceptance/supersession of this readiness assessment by the ECOS Readiness Determination act; ECOS charter approval and successor identity; consolidation of the entry-debt register as a standalone artefact.

## 6. Debt State

Final debt classifications (determination Part 7 + `Batch-P/SUCCESSOR_INPUTS.md` §2–§5; full detail frozen in `programme-state-summary.md` §3):

| Class | Count | Terminal disposition |
| --- | --- | --- |
| Resolved | 14 | consumed within HITL-3 |
| Routed | 12 rows | destinations recorded, **0 UNKNOWN** — ECOS entry-debt register (CLI Mode B + operator-facing installed-CLI provider invocation); Batch-M legacy deferred items (R2); verification-suite owning authority (R3); governance maintenance (V-3; grammar-gate posture); baseline-review FM queue (FM-29); RC SHA pinning; Batch-O destinations (CS5 underlying decisions); next-opening charter evaluation (P-S4–P-S8 re-adoption); authority stages (Completion Determination — exercised 2026-10-14; ECOS Readiness Determination — successor stage) |
| Deferred | 1 | CLI Mode B transport wiring + operator-facing claim — ECOS entry-debt register (§3 of SUCCESSOR_INPUTS) |
| Paused (constraints in force) | 4 | ADR-RX-01 (standing pause, in force); post-closure cluster execution/activation + unfencing (separate recorded authority required; P-S1/P-S2 expired); O-R10 consensus-before-arbitration (binding); artifact-set-wide SHA pinning (RC-owned) |
| Abandoned | 11 | closed as abandoned with recorded evidence |
| Unknown | 5 | each with a recorded disposition path (one — register consolidation — is itself the successor-stage item C4) |

Plus 14 capability boundaries in three groups (authority-gated; implementation/engineering; programme-process), each with recorded destination (`SUCCESSOR_INPUTS.md` §4). Claim triage preserved: 11 Reasonable / 5 Premature / 6 False. No debt was created, closed, or re-routed by programme close; this record freezes the ledger as it stood at the completion authority.

## 7. Successor State

**SUCCESSOR AUTHORISED: ECOS** — recognised as the authorised successor **destination** for all routed HITL-3 items (completion-authority-record.md §10; attested independently by `SUCCESSOR_INPUTS.md` §2 row 3, the RC-Journey addendum §8 row 4, P-R4 D2, the DRAFT successor charter §2, and determination §B).

Scope of authorisation — the destination, and nothing more: ECOS programme opening, charter approval, successor tranche naming (TBD BY AUTHORITY), and the ECOS Readiness Determination remain **separate future authority acts**, sequenced per the P-R15 post-closure sequence (Completion Determination — exercised; ECOS Readiness Determination — next; charter approval; tranche-open consuming `SUCCESSOR_INPUTS.md` through fugue-tranche-open).

Handoff inventory the successor consumes without rediscovery: `Batch-P/SUCCESSOR_INPUTS.md` (routing, deferred, boundaries, pauses, destinations, consumption notes); `SUCCESSOR_TRANCHE_CHARTER.md` (DRAFT — raw material only, determination §B.5); the archived readiness outputs (§5); this archive. Recorded first entry-debt candidate: CLI Mode B wiring + operator-facing provider invocation (determination §B.3). Carried constraints: §6 paused items, unchanged by close.

## 8. Archive Verification

**Archive location:** `.fugue/history/HITL-3/` — History Root programme root, with `programme-state/` and `programme-history/` created and populated 2026-10-14.

**programme-state/ (4 files):**

| File | Bytes | Provenance |
| --- | --- | --- |
| tranche-map.md | 9,960 | copied from `.fugue/state/tranche-map.md` (original preserved in place) |
| programme-summary.md | 7,728 | generated at close |
| closure-checklist.md | 6,710 | generated at close (working-state copy at `.fugue/state/programme-close-checklist.md`) |
| programme-state-summary.md | 9,485 | generated at close |

**programme-history/ (5 files):**

| File | Bytes | Provenance |
| --- | --- | --- |
| HITL_3_PROGRAMME_COMPLETION_DETERMINATION.md | 65,584 | copied from repository root (root original preserved) |
| completion-authority-record.md | 22,352 | copied from `.fugue/history/HITL-3/completion-authority-record.md` (programme-root original preserved in place) |
| readiness-determination.md | 12,637 | copied from `.fugue/state/fm-29-validation/` (original preserved in place) |
| readiness-authority-brief.md | 3,322 | copied from `.fugue/state/fm-29-validation/` (original preserved in place) |
| programme-closure-record.md | (this record) | generated at close |

**Verification method and result:** post-copy byte-count listing of both directories (2026-10-14) — **9 archived files total**, all present with non-zero sizes; every copied artefact verified against its preserved original. **No file was deleted, overwritten, or rewritten.** Pre-existing equivalents were preserved and cited, per the directive: the batch corpora (`.fugue/history/HITL-3/batch-*`, `Batch-*` — including the complete Batch P closure record set and `Batch-P/state/` verbatim preservation), the FM-29 validation workspace (`.fugue/state/fm-29-validation/` — gap register, rehearsal checklist, blockers), the programme-root `completion-authority-record.md`, the root determination file, and `.fugue/HISTORY_MIGRATION_REPORT.md`. Batch P execution surface committed and pushed at `a5e2d52e`/`0d20ecba` (origin/main in sync).

## 9. Closure Decision

**PROGRAMME CLOSED.**

HITL-3 is retired from active programme status to historical programme status, effective 2026-10-14, under completion authority AUTHORISED_COMPLETE_WITH_ROUTED_DEBT. All closure preconditions were verified (PC-1 through PC-4 and the five directive validations — see `closure-checklist.md`); no blockers existed; the Legacy Programme Governance Gap is recorded as a governance-evolution observation, not a closure defect.

**SUCCESSOR AUTHORISED: ECOS** (as destination — §7 scope).

State retirement: no file under `.fugue/state/` presents HITL-3 as ACTIVE, OPEN, or CURRENT (verified by directory listing and content review — `tranche-map.md` all CLOSED; `prior-tranche.md` a post-closure inter-tranche reference; no active-tranche state file exists). Retirement of programme-level status is recorded by this closure record, the frozen `programme-state-summary.md`, and the working-state report at `.fugue/state/programme-close-report.md`. The FM-29 validation workspace remains at `.fugue/state/fm-29-validation/` as live decision-support material for the successor stage, cited rather than duplicated. No historical artefact was modified by programme close; corrections belong in new records.

## 10. Lessons For Programme Governance

**Provenance declaration (explicit, per the close directive):** HITL-3 is the provenance source for **programme-determine, readiness-determine, programme-open, programme-close, and History Root governance**. Evidence: the determination records that programme-level skills "had no procedure at all" and that HITL-3 performed open/determine/close informally (Part 8, L489–500); FM-29 Validation ran readiness-determine (Activity 2) and programme-close rehearsal (Activity 3) against HITL-3 as the validation programme; the Completion Authority and this close were executed against HITL-3 under the Legacy Programme Rule; the History Root itself was canonicalised from HITL-3's record corpus (671 files / 115 dirs / 11,969,830 bytes) with HITL-3 as the first programme fully resident in it. The governance layer did not precede HITL-3 — it was distilled from HITL-3.

**What the close itself demonstrated (observations, grounded):**

1. **The Legacy Programme Rule works.** A programme that pre-dates its own governance tooling can be closed honestly if substitution rules are written down before they are needed. Without the rule, closure would have been either blocked by anachronistic requirements or waved through without evidence.
2. **Rehearsal before authority pays.** The FM-29 validation identified blockers B1–B4 as rehearsal outputs; the completion-authority record then resolved all of them in a single act. Each stage consumed the previous stage's outputs without rediscovery — the same pattern that made SUCCESSOR_INPUTS effective at tranche boundaries.
3. **State retirement was already done by design.** fugue-tranche-closure Phase 13 (state retirement + prior-tranche promotion) meant programme close found no active state to retire — only a post-closure reference, a fully-CLOSED map, and a validation workspace. Closing a programme is cheap when every tranche boundary was closed properly.
4. **Non-destructive archival preserves trust.** Every archive action in this close was a copy; originals remain in place and are cited. This continues the programme's own hard-won lesson that governance corrections belong in new records, never in rewritten history.
5. **Remaining gaps are successor-stage work, and they are known by name:** the ECOS entry-debt register is recorded as routing rows but not consolidated as a standalone artefact (T2/C4 — determination §B.2); the ECOS Readiness Determination is unexercised; the successor charter is DRAFT; the dating-authority question (FM-10) remains open. Programme close froze these as recorded, routed items — it did not need to resolve them, because the debt ledger made them visible without ambiguity.

**From the programme's own lessons (determination Part 8), the ones programme close most directly confirms:** governance that catches things pays for itself; verbatim authority capture at the moment of exercise is the cure for the entire waiver-culture failure class; honest non-promotion (boundaries recorded, never upgraded) is what makes an archival record trustworthy; debt needs terminal destinations, not deferral chains; and successor formation is a distinct, error-prone step that must precede successor opening.

---

**Closure outcome:** PROGRAMME CLOSED · SUCCESSOR AUTHORISED: ECOS (destination) · Closure date 2026-10-14.

*End of closure record. This record archives; it does not reopen, re-determine, or re-authorise. Future programmes should consume HITL-3 through this archive and the batch corpora cited within it.*