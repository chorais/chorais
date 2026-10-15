# ECOS Readiness Gap Register — HITL-3 → ECOS Entry

**Date:** 2026-10-15
**Companion to:** `ECOS_READINESS_DETERMINATION.md` and `ECOS_READINESS_AUTHORITY_BRIEF.md` (same directory)
**Skill:** `readiness-determine` v0.2 — bound by Governance Core v1.1
**Standing:** Decision support only — no authority act; no disposition is applied by this register. "Proposed disposition" columns are recommendations for recorded authority. Roadmap-derived rows are labelled `positioning-derived` (Governance Core §8: Project Artefacts are non-binding positioning; Programme Records take precedence).

---

## Resolved Since the FM-29 Rehearsal (recorded for traceability)

| ID | Requirement | Resolution | Evidence |
|---|---|---|---|
| G3 | Programme-open artefacts exist for the completing programme | **RESOLVED as recorded gap** — Legacy Programme Governance Gap recorded; explicitly not a completion blocker; authoritative substitutes accepted | `completion-authority-record.md` §3.2, §3.3, §9(a); `programme-closure-record.md` §2 |
| G6 | Material state committed or absence recorded as variance | **RESOLVED** — Batch P execution surface committed and pushed at `a5e2d52e`/`0d20ecba`; remaining working-tree change classified post-programme evolution | `completion-authority-record.md` §6.2–§6.4; closure record §8 |
| G7 | Programme determination of record exercised | **RESOLVED** — `AUTHORISED_COMPLETE_WITH_ROUTED_DEBT` recorded 2026-10-14; determination-of-record acceptance resolves the F7 ambiguity | `completion-authority-record.md` §7, §3.3; closure record §3, §4 |

---

## Open Gaps

| ID | Requirement | Current State | Gap | Recommended Owner | Proposed Disposition |
|---|---|---|---|---|---|
| G1 | Operator-facing provider invocation from the installed CLI + CLI Mode B transport wiring (the recorded first user-visible ECOS goal) | NOT evidenced — the installed evidence run exercised the transport-absent deterministic path; the provider capability ships in the packaged engine and is host-wired at the runtime surface (determination L339; `SUCCESSOR_TRANCHE_CHARTER.md` §3; assessment §5 L143) | The most-deferred item in HITL-3 (three deferrals; terminal-routed at Batch P) — the exact gap between "installed deterministic reachability evidenced" and "operator-invocable provider execution evidenced" | ECOS entry-debt register (recorded destination — `SUCCESSOR_INPUTS.md` §2 row 3, §3, §4.2 item 5) | Accept as ECOS entry debt; first debt candidate per determination §B.3 (L519). Routed-by-design: not a bar to entry. Any early work touches a certified surface and requires its own recorded authority (charter §3; risk R6) |
| G2 | ECOS entry-debt register physically consolidated (candidate requirement T2; condition C4) | Register exists as routing rows across Batch P closure records; no standalone file located (determination L431, §B.2 L518) | "Catalogued in one place is stronger than catalogued in several" (§B.2) | ECOS programme-open (a programme-open run would create the debt-register artefact), or pre-entry working-state consolidation per authority choice (AD-3) | Consolidate before ECOS opens; source rows: `SUCCESSOR_INPUTS.md` §2–§4 + determination Part 7 routed/deferred tables |
| G4 | Successor identity and charter approved (T4; condition C3) | DRAFT / NOT APPROVED; identity TBD BY AUTHORITY (`SUCCESSOR_TRANCHE_CHARTER.md` L1–4, L14); closure record §7 authorises the destination only | No recorded successor state for readiness to transition into | Recorded authority (tech lead) — charter-approval stage, next after this determination's acceptance per the P-R15 sequence | Consume the DRAFT charter as raw material, not commitment (§B.5, L521); route identity questions to AD-2 |
| G5 | Verification suite green (entry posture) | Not green — R2 (Batch-M M5S4A timeouts ×2) and R3 (fastlane CLI intermittent failure) ratified as recorded drift with recorded owners (`SUCCESSOR_INPUTS.md` §2 rows 4–5; determination L341); 18,929 collected tests inherited | Known drift inherited by the successor; the taxonomy-back-to-zero ritual (K→L pattern) should be available early | Owners already recorded: Batch-M legacy deferred items (R2); verification-suite owning authority (R3) | Carry with recorded owners; make suite-green an early ECOS concern (§B.4 L520; roadmap §11 A5 — positioning-consistent) |
| G8 | Methodology findings dispositioned | 18 deferred FM items + 2 open methodology questions (`BASELINE_REVIEW` routing; determination L407); the FM-29 programme-governance-layer record is PROPOSED / PENDING VALIDATION / Approved NO (`FM-29_PROGRAMME_GOVERNANCE_LAYER.md` L7–9) | Adoption decisions outstanding at baseline review; the layer this run executes under is skill-level (v0.2) bound by adopted Governance Core v1.1 | Next baseline review | Route; not ECOS-blocking; recorded for governance-posture visibility |
| G9 *(positioning-derived)* | Post-ECOS programme lineage resolved (roadmap §7.2 assigns resolution to "the ECOS Readiness Determination and charter-approval stage", L248–252) | Two recorded readings: **ECOS → HITL-4 → GOV → RC** (`RC-Journey/HITL-3-to-RC-Alignment.md` §8.1 as amended, applied 2026-10-12 — programme record, higher standing) vs **ECOS → GOV → DX → RC** (`.fugue/project-roadmap.md` §7.2 working model — Project Artefact). Resolution Status: Unresolved. Recorded as contradiction CR-1 (§5 format, Confidence Impact −20 on the sequence claim) | No recorded authority decision; HITL-4 retention and re-homing unanswered | Recorded authority (tech lead) — programme-sequence decision; roadmap amendment only via the ratified-addendum mechanism (roadmap §13 items 1–3) after any decision | Route to AD-1; do not resolve in readiness. Not a bar to ECOS entry (entry conditions are independent of post-ECOS ordering), but record the decision or an explicit contingency at charter approval to keep ECOS closure criteria evaluable (risk R5) |
| G10 *(positioning-derived)* | HITL-4 re-homing scope assigned (contingent on G9) | Recorded HITL-4 validation scope: multi-node correctness, mesh governance, provider and capability-negotiation validation (roadmap §7.1 L214; `HITL-3-to-RC-Alignment.md` §5); multi-node itself is a recorded unproven boundary (determination boundary 6, L344; roadmap U14) | If HITL-4 is not retained, its scope must land somewhere — "most plausibly into ECOS closure criteria and/or GOV entry criteria" (roadmap L250–252) — currently unassigned | Recorded authority with the charter-approval stage | Route with AD-1/AD-2; surface only — no re-homing performed by this register |

---

## Notes

- Every `positioning-derived` row inherits the skill's labelling rules: it never becomes an entry criterion or readiness condition without confirmation at a charter or authority stage (skill v0.2 Roadmap Positioning Context).
- G9/G10 originate in a Project Artefact; the higher-standing programme record (`HITL-3-to-RC-Alignment.md` §8.1) is cited inside CR-1. Precedence Programme Records > Project Artefacts is respected: the divergence is surfaced, not adjudicated.
- No gap in this register was created, closed, or re-routed against any programme record; resolutions cite the authority records that resolved them.