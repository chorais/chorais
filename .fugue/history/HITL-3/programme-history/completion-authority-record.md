# HITL-3 Completion Authority Record

| Field | Value |
| --- | --- |
| Programme | HITL-3 |
| Activity | Completion Authority (authority act) |
| Decision date | 2026-10-14 |
| Directive provenance | Tech Lead completion-authority directive, received 2026-10-14 |
| Outcome | **AUTHORISED_COMPLETE_WITH_ROUTED_DEBT** |
| Consumed by | A later programme-close execution (not performed by this record) |
| Successor destination | ECOS — authorised as destination only (see §10) |

This record performs one authority act: it decides whether HITL-3 is formally recognised as complete and whether ECOS is the authorised successor destination. It is not a determination activity, not a readiness determination, and not programme-close. It creates no tranche state, opens nothing, and closes nothing; it will be consumed by a later programme-close execution.

---

## 1. Authority Context

### 1.1 Nature of this activity

This record executes the HITL-3 Completion Authority under the directive of 2026-10-14. The directive defines the evaluation scopes (determination findings, readiness findings, debt posture, successor obligations, governance risks, material repository state), the five authority questions (Q1–Q5), the Legacy Programme Rule, the Material State Review requirement, the outcome set (exactly one decision from four), and the required output (this record, sections 1–10). The outcome recorded here is derived from evidence under that instruction; the instruction itself is the recorded authority for this act.

### 1.2 Hybrid programme context

HITL-3 is a hybrid programme: it began before programme-open, programme-determine, readiness-determine, and programme-close existed. It therefore cannot reasonably be required to satisfy artefact requirements that did not exist when the programme was opened. Missing programme-open artefacts are expected and, per the directive's Legacy Programme Rule, must not be treated as completion blockers. They are recorded as a Legacy Programme Governance Gap (§3).

### 1.3 Dating note

The decision date shown is the session system date (2026-10-14). The dating-authority question (FM-10) remains open in governance; no dating authority beyond the directive itself is relied upon.

---

## 2. Evidence Reviewed

### 2.1 Programme-level evidence

- `HITL_3_PROGRAMME_COMPLETION_DETERMINATION.md` — historical programme determination (analysis artefact; carries no authority of its own and was used read-only). Cited: Standing (L8–14); verification evidence (L35–39); Part 6 technical truth (L314–359); Part 7 debt ledger (L359–448); §B successor posture (L517, L521).
- `.fugue/state/fm-29-validation/readiness-determination.md` — CONDITIONALLY_READY, confidence 65; determination table T1–T8; gaps G1–G8; recommendations R1–R4; conditions C1–C6.
- `.fugue/state/fm-29-validation/readiness-gap-register.md`
- `.fugue/state/fm-29-validation/readiness-authority-brief.md`
- `.fugue/state/fm-29-validation/programme-close-checklist.md`
- `.fugue/state/fm-29-validation/closure-blockers.md` — blockers B1–B4 plus advisory B5.
- `.fugue/history/governance/FM-29_PROGRAMME_GOVERNANCE_LAYER.md` — status PROPOSED / PENDING VALIDATION. Not modified by this record; remains routed to the baseline-review FM queue.

### 2.2 Tranche-level evidence

- `.fugue/history/HITL-3/Batch-P/SUCCESSOR_INPUTS.md` — §2 routing table (12 rows); §3 deferred item; §4 boundary inventory (14); §5 pauses; §6 pre-existing destinations; §7 consumption notes and authority-decision queue (L137).
- `.fugue/history/HITL-3/Batch-P/SUCCESSOR_TRANCHE_CHARTER.md` — DRAFT / NOT APPROVED (L1–6); successor tranche identity TBD BY AUTHORITY (L14).
- `.fugue/history/HITL-3/Batch-P/closure-authority-record.md` — closure authority P-R15 (verbatim).
- `.fugue/history/HITL-3/Batch-P/closure-record.md`
- `.fugue/history/HITL-3/Batch-P/ratification-record.md` — ratification P-R14.
- `.fugue/history/HITL-3/Batch-P/BATCH_P_CAPABILITY_ASSESSMENT.md`
- `.fugue/state/prior-tranche.md` — P-R15 post-closure sequence; standing pauses; capability summary.
- `.fugue/state/tranche-map.md` — all batches CLOSED.

### 2.3 Repository evidence at decision time (2026-10-14)

- HEAD = `0d20ecba` ("HITL-3 Batch P items"), branch `main`, in sync with `origin/main` and `origin/HEAD` — committed **and pushed**.
- Batch P execution commits: `a5e2d52e` (2026-10-13 14:46:08 +0100) and `0d20ecba` (2026-10-13 14:47:36 +0100), both "HITL-3 Batch P items"; prior HEAD `b40c4439` (Batch O, 2026-10-12).
- `git diff --stat b40c4439..0d20ecba`: 91 files, +28,870/−111 — Batch P runtime surface (`chorus_executor.py`, `cognition/engine/orchestrator.py`, `cognition/engine/runtime.py`, `cli/cognition_integration.py`, `cognition_commands.py`), Batch P records (committed at `conversation_history/HITL-3/Batch-P/**` pre-migration), RC-Journey addendum and application records, `governance/BATCH_P_OPENING_AUTHORITY_PACKAGE.md`, Batch P tests (p3/p4/p4.5), and `test_runtime_surface_fencing_xm4.py`.
- Working-tree classification against `0d20ecba` (§6.3–6.4), including confirmation via `git status` that the programme governance skills under `.agents/skills/` are untracked.
- `.fugue/HISTORY_MIGRATION_REPORT.md` — history corpus migration (671 files, 115 directories, 11,969,830 bytes; non-destructive retirement to `archive/conversation_history/`).

No evidence outside §2.1–2.3 was relied upon. No governance state was modified by this record.

---

## 3. Legacy Programme Assessment

### 3.1 The gap

HITL-3 has no programme-open artefacts: no `programme-charter.md`, no `programme-completion-model.md`, no `programme-map.md`, no `programme-inputs.md`. The programme predates the governance layer that would have produced them.

### 3.2 Rule applied

Per the directive's Legacy Programme Rule, this absence is recorded as a **Legacy Programme Governance Gap** — and explicitly **not** as a completion blocker. This record so records it.

### 3.3 Authoritative substitutes

The directive permits historical reconstruction to substitute for programme-open artefacts. The following are accepted by this record as authoritative substitutes for the purposes of completion authority:

- `HITL_3_PROGRAMME_COMPLETION_DETERMINATION.md` — accepted as the **determination-of-record** for HITL-3. The acceptance act is this record's, not the document's; the determination file itself remains an analysis artefact and is not modified. This resolves the F7 ambiguity (whether an analysis artefact can serve as the programme determination) for this programme: it can, by acceptance of recorded authority.
- `SUCCESSOR_INPUTS.md` (Batch P) — accepted as the authoritative inventory of routed debt, deferred items, boundaries, pauses, and successor obligations.
- `tranche-map.md` and `prior-tranche.md` — accepted as the authoritative programme completion posture (all batches CLOSED; P-R15 post-closure sequence).
- The FM-29 validation outputs (readiness-determination, gap register, authority brief, close checklist, blockers) — accepted as the authoritative governance evaluation of the programme governance layer exercised against HITL-3.
- The Batch P closure records (closure-record, closure-authority-record P-R15, ratification-record P-R14, capability assessment) — accepted as the authoritative terminal-tranche evidence.

### 3.4 Effect on close preconditions

This acceptance satisfies, for programme-close consumption, PC-1 (a programme determination exists — via determination-of-record acceptance, §3.3) and establishes the programme-level successor identity for PC-4 (§10). PC-3 is already satisfied. The gap itself is recorded per §3.2 and must be restated by programme-close per §9(a).

---

## 4. Debt Assessment

### 4.1 Ledger

Determination Part 7 (L359–448): **14 resolved; 12 routed; 5 deferred/paused; 11 abandoned; 5 posture-unknown at determination time.** Verdict: COMPLETE WITH ROUTED DEBT (L436–444), under the standing principle "minimal debt is catalogued debt" (L444).

### 4.2 Routing inventory

`SUCCESSOR_INPUTS.md` §2: **12 routing rows, zero rows with unknown destination.** Routed debt classes and destination families: ECOS register items; R2/R3-owned items (remaining suite-green work); governance maintenance items (V-3 / grammar-gate); baseline-review FM queue (FM-29); RC SHA pinning; Batch-O destinations for CS5; post-closure authority decisions for posture forks.

### 4.3 Deferred and paused items

`SUCCESSOR_INPUTS.md` §3 (one deferred item) and §5 (pauses): these are **constraints in force, not open work**. ADR-RX-01 remains paused; standing pauses are carried in `prior-tranche.md`; P-S1/P-S2 have expired and no renewal action is implied or taken by this record.

### 4.4 Unknowns

The five items the determination recorded as posture-unknown each carry a recorded disposition path via `SUCCESSOR_INPUTS.md` (§2 routing, §6 pre-existing destinations, §7 consumption notes). None is orphaned.

### 4.5 Conclusion

Every item of programme debt is resolved, routed to a named destination, held as a constraint in force, or carries a recorded disposition path. **Q2: YES** — remaining debts are dispositioned, routed, and understood sufficiently for programme completion.

---

## 5. Successor Assessment

### 5.1 Recorded destination

ECOS is the recorded terminal destination across multiple independent records: `SUCCESSOR_INPUTS.md` §2 (routing row 3); the RC-Journey addendum §8 (row 4); P-R4 decision D2; the DRAFT successor tranche charter §2; and the determination §B.

### 5.2 Continuation question

**Q3: NO.** Every routed item's destination is external to HITL-3 (ECOS register, named owners R2/R3, governance maintenance, FM queue, RC pinning, Batch-O destinations, successor-stage authority decisions). No remaining issue requires continuation of HITL-3 rather than transfer into ECOS.

### 5.3 Successor question

**Q4: YES.** ECOS is the authorised successor destination, within the scope defined in §10.

### 5.4 What this record does not do

`SUCCESSOR_TRANCHE_CHARTER.md` remains DRAFT / NOT APPROVED (L1–6); the successor tranche identity remains TBD BY AUTHORITY (L14). This record does not approve the charter, does not name the tranche, and does not open ECOS. The charter is raw material for the successor stage (determination §B.5, L521).

---

## 6. Material State Assessment

### 6.1 Method

Per the directive, repository state was reviewed explicitly and classified as either **programme execution** or **post-programme repository evolution**. Repository activity is not automatically treated as programme incompletion.

### 6.2 Programme execution surface — committed and pushed

The entire Batch P execution surface is committed at `a5e2d52e` and `0d20ecba` ("HITL-3 Batch P items", 2026-10-13) and pushed to `origin/main` (HEAD `0d20ecba` in sync at decision time). The commit diff `b40c4439..0d20ecba` covers 91 files (+28,870/−111), including the Batch P runtime surface, the Batch P governance records, the Batch P opening authority package, and the Batch P tests including the runtime-surface fencing test. The Batch P execution is durably recorded in repository history.

This **supersedes the material provenance caveat** in the determination (L353–355): at determination time the Batch P surface was uncommitted; at decision time it is committed and pushed. That caveat is stale and must not be propagated to programme-close.

### 6.3 Post-programme repository evolution — classified, not execution

- **Migration reference updates (5 runtime files, one line each):** `conversation_history/` → `.fugue/history/` path updates in docstrings and `_log_path` in `runtime/output_conformance.py`, `runtime/parsing_robustness.py`, `runtime/structured_consumption.py`, `chord/ir/builder.py`, `cognition/verification/session_log.py`. Diffs read in full; purely referential.
- **Governance/config/skill updates (15 files, +577/−105):** the `fugue-governance` (+70), `fugue-initialise` (+8), `fugue-startup` (+113), and `fugue-tranche-open` (+236) skills; `.coveragerc`, `.dockerignore`, `.gitignore`, `CHANGELOG`, `README`; `.fugue/` architecture and reference documents; `.fugue/state/prior-tranche.md` and `.fugue/state/tranche-map.md` (the latter carrying the Batch P closure row, +113). These are governance-state and reference updates — post-programme governance evolution.

### 6.4 Untracked inventory — disposition recorded, no action taken here

Untracked at decision time: the migrated history corpus (`.fugue/history/`); the retirement copy (`archive/conversation_history/`); the FM-29 validation outputs (`.fugue/state/fm-29-validation/`); `HITL_3_PROGRAMME_COMPLETION_DETERMINATION.md`; `conversation_history/RELOCATED.md`; `.fugue/HISTORY_MIGRATION_REPORT.md`; ephemeral session artefacts (`AUDIT_SUMMARY.txt`, `FINAL_VERIFICATION.txt`, `_diag_golden.py`, `artefacts.txt`, `audit.jsonl`, `cognition-existing.txt`, `doc-files.txt`, `documentation-files.txt`, `vis.json`, `.venv_py312/`, `uv.lock`, `activate.sh`, `.github/`); 7 new `standard_library/personas/*.chord.txt`; and the programme governance skills under `.agents/skills/` — `programme-open/`, `fugue-programme-determine/`, `readiness-determine/`, `programme-close/`, plus `fugue-reconcile/` and `fugue-tranche-closure/` and new `fugue-governance` sub-documents — confirmed untracked (exist on disk, absent from HEAD).

Classification: the untracked governance outputs are inputs consumed by this record and should be committed or archived at programme-close; the ephemeral artefacts are working debris whose disposal or commit is a normal repository-hygiene decision at close; the untracked programme skills are successor-stage governance tooling — their commit state is a hygiene item, not a HITL-3 execution gap.

### 6.5 Conclusion

**Q5: NO** — nothing in repository state materially prevents completion authority. The programme execution surface is committed and pushed; the remainder is post-programme evolution, which is expected on a hybrid programme and belongs to the successor stage.

---

## 7. Authority Decision

**Decision: AUTHORISED_COMPLETE_WITH_ROUTED_DEBT** (exactly one outcome; the other three are expressly not made).

HITL-3 is recognised as **complete with routed debt**, effective 2026-10-14, subject to the conditions in §9. All routed debt passes to the destinations recorded in `SUCCESSOR_INPUTS.md` §2/§6, with ECOS recognised as the terminal successor destination (§10).

| Authority question | Answer |
| --- | --- |
| Q1 — Has HITL-3 substantially achieved the objectives established through execution and documented in the programme determination? | **YES** |
| Q2 — Are remaining debts dispositioned, routed, and understood sufficiently for completion? | **YES** |
| Q3 — Do any remaining issues require continuation of HITL-3 rather than transfer into ECOS? | **NO** |
| Q4 — Is ECOS the authorised successor destination for routed items? | **YES** |
| Q5 — Does repository state materially prevent completion authority? | **NO** |

---

## 8. Rationale

**Q1 — YES.** The final tranche, Batch P, closed as **CLOSED** (not CLOSED WITH VARIANCE) under closure authority P-R15 (`closure-authority-record.md`, verbatim) and ratification P-R14. The authorised Batch P objective was achieved within its recorded boundaries. Verification evidence: xm8 lockdown 3 + 409 green; P1/P3/P4.5 31 + 25 green; 18,929 tests collected (determination L35–39). The determination's Part 7 verdict — COMPLETE WITH ROUTED DEBT (L436–444) — explicitly excludes NOT_COMPLETE. Its demonstrated-capability table (Part 6, L318–335) and recorded boundaries (L337–346) jointly describe a programme that delivered its executed objectives and honestly fenced what it did not prove; honest fencing is completion, not incompletion.

**Q2 — YES.** Per §4: 12 routing rows with zero unknown destinations; deferred/paused items are constraints in force; the five posture-unknowns carry recorded disposition paths; minimal debt is catalogued debt (L444).

**Q3 — NO.** Per §5: every destination is external to HITL-3; nothing requires the programme to continue.

**Q4 — YES.** Per §5: ECOS is the multiply-attested recorded terminal destination.

**Q5 — NO.** Per §6: the Batch P execution surface is committed and pushed (`a5e2d52e`/`0d20ecba`); all remaining working-tree change is post-programme evolution (migration reference updates, governance-state updates) or untracked inventory with recorded disposition; the determination's stale provenance caveat is superseded.

**Why not the other outcomes:**

- Not **AUTHORISED_COMPLETE**: routed debt exists — 12 rows pass to named destinations beyond this programme. Recognition without the routed-debt qualification would misstate the programme's end state.
- Not **AUTHORISED_COMPLETE_WITH_CONDITIONS**: no condition gates the recognition itself. The conditions in §9 attach to how programme-close consumes this record and how the successor stage sequences; they are downstream execution constraints, not conditions precedent to completion. Making completion conditional on them would misplace where the conditions actually bind.
- Not **NOT_AUTHORISED_COMPLETE**: contradicted by terminal-tranche closure (P-R15/P-R14), the determination's Part 7 verdict, the routing inventory, and the commit evidence.

**Standing logic.** Determination §B.1 (L517): the structural conditions for completion are satisfied; what remains is precisely the ECOS Readiness Determination as an authority act. This record performs the completion stage of that authority sequence — and no other stage.

**Effect on recorded closure blockers** (`programme-close-checklist.md`, `closure-blockers.md`):

- **B1 (PC-2, completion authority)** — resolved by this record: this record is the completion authority.
- **B3 (PC-1, programme determination)** — resolved: the determination is accepted as determination-of-record (§3.3); the acceptance act is this record's; this resolves the F7 ambiguity for this programme.
- **B4 (missing programme-open artefacts)** — resolved as a gap, not a blocker: recorded as Legacy Programme Governance Gap (§3.2) per the directive's rule.
- **B2 (PC-4, successor programme recorded)** — resolved at programme level: successor programme = ECOS recorded (§10). The successor *tranche* identity remains TBD BY AUTHORITY at the next tranche-open; this is by design, not a deficiency.
- **PC-3** — already satisfied.
- **Advisory B5** (material-state concern) — answered by §6.2.

---

## 9. Conditions

These conditions bind downstream consumption. None gates the decision in §7.

**(a)** Programme-close must record the **Legacy Programme Governance Gap** (absence of `programme-charter.md`, `programme-completion-model.md`, `programme-map.md`, `programme-inputs.md`) and must not treat that absence as a completion blocker.

**(b)** Programme-close must record the material-state classification of §6: Batch P surface committed and pushed at `a5e2d52e`/`0d20ecba`; remaining working-tree modifications classified as post-programme repository evolution; untracked inventory dispositioned per §6.4.

**(c)** Sequencing: this record performs the completion stage only. The **ECOS Readiness Determination remains the next authority stage**; programme-close execution consumes this record. Neither is performed by this record.

**(d)** Constraints in force are unchanged: the ADR-RX-01 pause remains in force; post-closure cluster execution, activation, and unfencing each require separate recorded authority; P-S1/P-S2 have expired and no renewal is implied.

**(e)** The successor tranche charter remains DRAFT and unapproved; tranche identity remains TBD BY AUTHORITY. Nothing in this record approves, names, or opens any successor tranche.

**Readiness-condition mapping** (`readiness-determination.md`, C1–C6): C1 is satisfied by this record (completion authority now exists); C5 is satisfied by the Batch P commits (execution surface committed); C6 is accepted via the Legacy Programme Rule and is no longer blocking; **C2, C3, and C4 remain open and belong to the successor stage** (see `readiness-determination.md` for their content).

---

## 10. Successor Authorisation

**ECOS is recognised as the authorised successor destination** for all routed HITL-3 items (`SUCCESSOR_INPUTS.md` §2 and §6).

Scope of this authorisation — the destination, and nothing more:

- **Authorised:** ECOS as the destination to which routed debt, deferred context, boundary context, and successor obligations transfer.
- **Not authorised by this record:** the *opening* of ECOS as a programme; any ECOS tranche; approval of the DRAFT successor tranche charter; naming of the successor tranche; any readiness determination. Each is a separate future authority act — the ECOS Readiness Determination first, then charter approval and tranche-open, in the sequence recorded in `prior-tranche.md` (P-R15 post-closure sequence).

The DRAFT successor tranche charter remains raw material for that stage (determination §B.5, L521).

---

## Success Criteria

- **Is HITL-3 complete?** Yes — AUTHORISED_COMPLETE_WITH_ROUTED_DEBT.
- **Under what authority?** The Tech Lead completion-authority directive of 2026-10-14, executed by this record, applying the Legacy Programme Rule for a hybrid programme.
- **What debt remains?** 12 routed rows (zero unknown destinations), 1 deferred item, and standing pauses held as constraints in force; 5 posture-unknowns with recorded disposition paths; 11 items closed as abandoned; 14 items already resolved.
- **Where does remaining work belong?** In the destinations named in `SUCCESSOR_INPUTS.md` §2/§6 — the ECOS register, R2/R3 owners, governance maintenance (V-3 / grammar-gate), the baseline-review FM queue, RC SHA pinning, Batch-O destinations, and successor-stage authority decisions.
- **Is ECOS authorised as successor?** Yes — as destination. Opening ECOS, approving a successor charter, and the ECOS Readiness Determination remain separate future authority acts.

---

*End of record. This record is to be consumed by a later programme-close execution, which should archive it with the programme's historical records.*