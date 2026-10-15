# ECOS Readiness Authority Brief — HITL-3 → ECOS Entry

**Date:** 2026-10-15
**For:** recorded authority (tech lead) — decision support for the **ECOS Readiness Determination authority stage**
**Skill:** `readiness-determine` v0.2 — bound by Governance Core v1.1
**Standing:** This brief grants nothing, approves nothing, opens nothing, and performs no authority act. It surfaces decision items and routes unresolved questions; it resolves none.

---

## Readiness Result

**CONDITIONALLY_READY** — confidence 75 (MEDIUM).

HITL-3 is ready to transition to ECOS Entry only if a defined set of outstanding conditions is subsequently satisfied. No material capability blocker exists: the capability floor is evidenced (governed cluster cognition end-to-end, deterministic and provider-route LLM-executing within the ONE authoritative pipeline, evidence persisted and trace-hash-retrievable, installed deterministic reachability, provenance frozen), and the largest capability gap is routed by design into the ECOS entry-debt register — the successor's first work candidate, not a bar to entry.

**What changed since the FM-29 rehearsal (2026-10-14):** three of six conditions are now satisfied on fresh authority evidence — C1 (completion authority exercised: `AUTHORISED_COMPLETE_WITH_ROUTED_DEBT`, 2026-10-14), C5 (Batch P surface committed and pushed at `a5e2d52e`/`0d20ecba`), C6 (Legacy Programme Rule accepted) — the programme is CLOSED, and ECOS is authorised as successor **destination**. Confidence rises 65 → 75 accordingly. Full delta: `ECOS_READINESS_DETERMINATION.md` §Delta.

## Critical Gaps (summary; full register: `ECOS_READINESS_GAP_REGISTER.md`)

1. **G2 — governance:** the ECOS entry-debt register is recorded only as routing rows across Batch P closure records; not consolidated (condition C4).
2. **G4 — governance:** successor charter DRAFT / NOT APPROVED; identity TBD BY AUTHORITY (condition C3).
3. **G9 — roadmap divergence (positioning-derived):** post-ECOS lineage unresolved — two recorded readings, routed as CR-1 → AD-1.
4. **G1 — capability (carried, routed-by-design):** operator-facing installed-CLI provider invocation + CLI Mode B wiring NOT evidenced — ECOS entry-debt register, first debt candidate.
5. **G5 — debt (carried):** suite not green; R2/R3 ratified drift with recorded owners; early ECOS concern.

## Outstanding Conditions

- **C2** — the ECOS Readiness Determination authority act: acceptance (or supersession) of this assessment by recorded authority. *(This brief is that stage's decision support.)*
- **C3** — ECOS charter approval and successor identity fixed.
- **C4** — the ECOS entry-debt register consolidated as a standalone artefact.

*(C1, C5, C6 — satisfied per `completion-authority-record.md` §9 readiness-condition mapping.)*

---

## Authority Decisions Required

Each item in the required format: Question / Evidence / Options observed / Why readiness cannot resolve it / Required authority level.

### AD-1 — Post-ECOS programme lineage (G9, G10; roadmap divergence §7.2; contradiction CR-1)

- **Question:** Is HITL-4 retained as a programme, and is the post-ECOS sequence `ECOS → HITL-4 → GOV → RC` (recorded lineage) or `ECOS → GOV → DX → RC` (working model) — or another order?
- **Evidence:** `.fugue/history/RC-Journey/HITL-3-to-RC-Alignment.md` §8.1 as amended by the addendum (applied 2026-10-12, APPLIED AND VERIFIED) — programme record, higher standing under Governance Core §8; `.fugue/project-roadmap.md` §7.1/§7.2 (Project Artefact) whose own divergence record assigns resolution to "the ECOS Readiness Determination and charter-approval stage" (L248–252); HITL-4 scope recorded at alignment §5 (multi-node, mesh, provider/capability-negotiation validation); DX has substrate but no recorded programme definition (roadmap §8, U2).
- **Options observed:** (a) retain the recorded lineage; (b) adopt the working model, re-homing HITL-4's validation scope per roadmap L250–252 ("most plausibly into ECOS closure criteria and/or GOV entry criteria"); (c) defer the decision to ECOS closure, with the ECOS charter recording an explicit contingency; (d) reorder, split, or merge otherwise — the roadmap's mutability rules permit all of these as execution outcomes.
- **Why readiness cannot resolve it:** programme sequencing and definition are authority acts; the evidence supports both readings (one ratified instrument, one positioning reconstruction) and readiness analysis cannot adjudicate between them. The skill surfaces and routes — it never resolves.
- **Required authority level:** tech lead (programme-sequence authority). Any roadmap amendment follows only via the ratified-addendum mechanism (roadmap §13 items 1–3).

### AD-2 — ECOS charter approval and successor identity (G4; condition C3)

- **Question:** Is the successor charter approved, and what is the successor's identity — formed from the DRAFT charter raw material or via a fresh formation?
- **Evidence:** `SUCCESSOR_TRANCHE_CHARTER.md` L1–4 (DRAFT / NOT APPROVED), L14 (identity TBD BY AUTHORITY); closure record §7 (ECOS authorised as destination and nothing more — "opening, charter approval, successor tranche naming … remain separate future authority acts"); `completion-authority-record.md` §10; determination §B.5 (L521: consume the DRAFT charter as raw material, not commitment).
- **Options observed:** (a) approve a charter formed from the DRAFT raw material (via programme-open mechanics); (b) direct a new charter formation ignoring or amending the draft; (c) defer approval until AD-1/AD-3 are dispositioned.
- **Why readiness cannot resolve it:** charter approval is an authority act by design (closure-output contract §Class 3: a separate authority decision is mandatory).
- **Required authority level:** tech lead.

### AD-3 — Entry-debt register consolidation timing and mechanism (G2; condition C4)

- **Question:** How and when is the ECOS entry-debt register consolidated into a standalone artefact?
- **Evidence:** determination L431 ("no standalone file located") and §B.2 (L518: consolidate before ECOS opens); routing rows at `SUCCESSOR_INPUTS.md` §2–§4; determination Part 7 routed/deferred tables.
- **Options observed:** (a) consolidate as a pre-entry working-state artefact before any ECOS opening; (b) create it at ECOS programme-open as the programme debt-register artefact; (c) leave distributed (not recommended — contradicts the catalogued-debt principle the programme itself established).
- **Why readiness cannot resolve it:** the choice is a governance-act sequencing decision (when the artefact comes into existence, and as what class), not an evidence question — the evidence is complete and unambiguous about the current state.
- **Required authority level:** tech lead (execution delegable to programme-open once the choice is recorded).

### AD-4 — Standing-pause posture for ECOS entry

- **Question:** Do the standing pauses and expired authority bounds carry into ECOS unchanged, or is any pause lifted (each lift being its own authority act)?
- **Evidence:** `SUCCESSOR_INPUTS.md` §5 (ADR-RX-01 in force; P-S1/P-S2 expired with Batch P — post-closure cluster execution/activation/unfencing require separate recorded authority; P-R2 expired unexercised; O-R10 binding); `completion-authority-record.md` §9(d) (constraints in force unchanged); determination boundaries 4–5 (L342–343).
- **Options observed:** (a) carry all pauses into ECOS unchanged (default; nothing to waive); (b) lift a named pause by its own recorded act; (c) re-scope any bound as part of the ECOS charter (interacts with AD-2).
- **Why readiness cannot resolve it:** lifting, narrowing, or reclassifying any pause is an authority act — no readiness analysis can do it (`SUCCESSOR_INPUTS.md` §5: "Any lift or new grant is a separate recorded authority decision").
- **Required authority level:** tech lead.

### AD-5 — Acceptance of this readiness assessment (C2 — the stage itself)

- **Question:** Is this assessment accepted as the ECOS Readiness Determination stage's decision support (CONDITIONALLY_READY, 75), or superseded by a fresh run?
- **Evidence:** this determination and its companions; the P-R15 post-closure sequence (`SUCCESSOR_INPUTS.md` §2 row 1; `completion-authority-record.md` §9(c)) which reserves this stage to recorded authority; determination §B.1 (L517: "No analysis (including this one) substitutes for it").
- **Options observed:** (a) accept — the stage is exercised and C2 closes; (b) supersede with a fresh readiness run; (c) accept with modifications recorded by the authority.
- **Why readiness cannot resolve it:** the stage is an authority stage by recorded design; decision support performs no authority act.
- **Required authority level:** tech lead.

## Roadmap Divergences Requiring Authority Decision

- **CR-1 / AD-1** — recorded lineage vs working model (roadmap §7.2; `RC-Journey/HITL-3-to-RC-Alignment.md` §8.1). Surfaced in the §5 contradiction format with Confidence Impact −20 on the sequence claim; not absorbed by the readiness classification. Unresolved by this run.
- Supporting roadmap uncertainties routed inside AD-1/AD-2: U1 (HITL-4 retention), U2 (DX definition absence). U6 (grammar-gate posture) and U13 (x499 replay flake) are recorded as REQUIRES CLARIFICATION visibility items — governance maintenance and RC-era respectively; neither blocks ECOS entry.

## What Authority Would Be Asked to Accept (posture summary)

1. This assessment as the stage's decision support (AD-5/C2).
2. Routed-debt acceptance into the ECOS entry-debt register: G1 items; R2/R3 with recorded owners; register consolidation (C4) as a pre-entry task; FM queue to the next baseline review.
3. Capability boundaries as entry posture: installed-CLI provider invocation not evidenced; provider validation bounded DP-7; suite not green (ratified drift); CS5 Closed Not Exercised; ADR-RX-01 paused; multi-node unproven; xm8 freeze discipline in force.
4. The material-state classification recorded by the completion authority (§6).
5. The candidate target-requirement set T1–T8 (or replacement at charter approval).
6. The Legacy Programme Governance Gap as recorded and non-blocking (already accepted; restated per its own condition).

**Waive:** nothing recommended for waiver — the standing pauses remain in force by their own terms.

**Defer/sequence:** charter approval + successor identity (AD-2 — next stage per the P-R15 sequence); lineage resolution (AD-1 — now, or at charter approval with a recorded contingency).

## Recommended Next Step

Record the authority decisions — minimally **AD-5** (accept/supersede this assessment), **AD-2** (charter approval + successor identity), and **AD-3** (register consolidation mechanism); **AD-1** may be taken now or explicitly deferred with a recorded contingency at charter approval (risk R5 makes *recording* it either way the load-bearing act). Then proceed to the charter-approval stage consuming the DRAFT charter as raw material (§B.5), then programme-open (which, per AD-3's choice, consolidates the entry-debt register).

*No act in this brief authorises anything. The ECOS Readiness Determination stage is exercised only by recorded authority.*