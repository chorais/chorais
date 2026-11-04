# AS-T2-D5 Implementation Record — Governance & Lifecycle Skills

**Programme:** ADR-SKILLS
**Tranche:** AS-T2
**Deliverable:** AS-T2-D5
**Status:** COMPLETE
**Type:** Implementation Evidence Record (structural validation only — Addendum B)
**Date:** 2026-11-04

## 1. Purpose

Evidence record for the implementation of `adr-governance` and `adr-lifecycle` under AS-T2-D5. Per Addendum B, this record demonstrates **structural validation only**; no candidate ADRs were created, no governance analysis run, no lifecycle analysis run, no sidecars generated, no samples executed — those belong to AS-T2-D7.

## 2. Authority Basis (by reference)

| Authority | Locator | Consumed For |
|---|---|---|
| AS-T1-D2 Capability Specification (RATIFIED) | `.fugue/history/governance/ADR-SKILLS/AS-T1/AS-T1-D2-adr-capability-specification.md` — §3 (lifecycle model), §10 (ADR-GOVERNANCE), §11 (ADR-LIFECYCLE), §13 (CR-05), O-2 resolution (no ADR dormancy) | Behaviour, contracts, boundaries |
| AS-T1-D4 (RATIFIED AS AMENDED) | `.fugue/history/governance/ADR-SKILLS/AS-T1/AS-T1-D4-repository-artefact-mapping-proposal.md` §5–§6; `AS-T1-D4-REFINEMENT-01-project-scope-assessment.md` DA-1…DA-6 | Promotion workflow; PWA-6 disposition discipline |
| AS-T1-D5 Implementation Plan (RATIFIED) | `.fugue/history/governance/ADR-SKILLS/AS-T1/AS-T1-D5-implementation-plan.md` — CM-3 (sidecars), CM-4 (supersession mechanics), Phases 4–5 | Sidecar contracts; supersession guidance |
| AS-T2-D5 Commission + Addenda A/B | This commission (TIER-3, charter-of-record: session log) | Separation rule; structural validation scope |
| AS-T2 rulings | `.fugue/history/governance/ADR-SKILLS/AS-T2/session-log.md` §2 — T2-R2, T2-R3, T2-R6 | ADR-GOV dormant by-ref; FM-M5 consumed; advisory-only |

## 3. Files Created

| File | Role |
|---|---|
| `.agents/skills/adr-governance/SKILL.md` | Layer 7 — Governance Traceability Package producer (relationship knowledge only) |
| `.agents/skills/adr-lifecycle/SKILL.md` | Layer 8 — ADR Lifecycle Guidance Record producer (advisory only) |

Project-local only; global `~/.agents/skills/` untouched.

## 4. D5-A: adr-governance — Structural Evidence (Addendum B)

| Required element | Evidence |
|---|---|
| Governance traceability package defined | ✅ — Output Contract table: ADR/Question/Concern/Determination/Authority References, Dependency Map, Reference Gaps, Traceability Assessment |
| Reference discovery behaviour defined | ✅ — Behaviour steps 1–2: candidate reading; discovery of questions, concerns, determinations, authority acts, related ADRs |
| Relationship model defined | ✅ — relationship types (supports / depends / conflicts / supersedes); Dependency Map semantics (depends-on / depended-on-by / blocked-by) |
| Consume-by-reference behaviour defined | ✅ — Reference Discipline section: path + locator citations only; governance never restated as new authority; never modified; never justification (AP-10) |
| No governance creation paths exist | ✅ — may-not list: create questions/concerns/determinations/authority acts |
| No governance mutation paths exist | ✅ — "Modify governance — ADR-GOV remains `OPEN · DORMANT`; no mutation under any circumstances"; write boundary = traceability sidecar only |

**Addendum A compliance:** the skill answers only "What governance artefacts relate to this ADR?"; produces relationship knowledge only; does not assess readiness, lifecycle state, or next actions; "No Governance References Found" recorded as a valid complete outcome (Governance Independence Rule). Separation rule recorded verbatim with the drift warning.

**Governance Independence Rule:** package remains valid with zero governance artefacts; governance is context, never justification.

## 5. D5-B: adr-lifecycle — Structural Evidence (Addendum B)

| Required element | Evidence |
|---|---|
| Lifecycle guidance record defined | ✅ — Output Contract table: Current Lifecycle State, Evidence Supporting State, Promotion Guidance, Revision Guidance, Supersession Relationships, Related ADRs, Next Suggested Actions |
| Lifecycle-state model defined | ✅ — ratified D2 §3 model verbatim: IDEA → CANDIDATE → UNDER REVIEW → ACCEPTED; alternatives REQUIRES REVISION / DEFERRED / REJECTED / SUPERSEDED; **no DORMANT ADR state** (O-2) with the FM-M5 separation recorded |
| Promotion-guidance behaviour defined | ✅ — Behaviour step 3 (promotion readiness); AS-T1-D4 §6 Stages 5–6 promotion as external authority act |
| Supersession-guidance behaviour defined | ✅ — DN-4/CM-4 mechanics recorded: `Supersedes:` from draft; `Superseded-By:` within the single authority promotion act; skill advises, never writes back-pointers |
| No state-transition capability exists | ✅ — may-not list: promote / change state / accept / reject / supersede; State Recognition Rules: state derived from artefacts, never asserted; dispositions read, never written (PWA-6) |
| No disposition capability exists | ✅ — Disposition recorded only by external authority in candidate header; skill never predicts or recommends dispositions as outcomes |

**Addendum A compliance:** the skill answers only "Where is this ADR in its lifecycle?"; produces lifecycle guidance only; does not create transitions, authority outcomes, or governance; separation rule and drift warning recorded verbatim.

## 6. D5-C: Sidecar Contracts — Structural Evidence

| Sidecar | Producing skill | Contract fields (per commission) | Implemented |
|---|---|---|---|
| `CAND-<NNNN>-<slug>-governance-traceability.md` | adr-governance | Candidate, Inputs Consumed, Related Questions, Related Concerns, Related Determinations, Related Authority Acts, Dependency Map, Reference Gaps, Traceability Assessment | ✅ |
| `CAND-<NNNN>-<slug>-lifecycle-guidance.md` | adr-lifecycle | Candidate, Inputs Consumed, Current Lifecycle State, Promotion Guidance, Revision Guidance, Supersession Relationships, Related ADRs, Next Suggested Actions | ✅ |

Both located in `.fugue/work/adr-candidates/` **only**. These complete the five-sidecar CM-3 model: `-quality-review` (D3), `-decor-assessment` (D4), `-readiness-determination` (D3), `-governance-traceability` (D5), `-lifecycle-guidance` (D5). No sidecar was generated by this deliverable (Addendum B).

## 7. Boundary Rules — Structural Evidence

| Boundary | adr-governance | adr-lifecycle |
|---|---|---|
| Authority remains external (explicit) | ✅ recorded verbatim | ✅ recorded verbatim |
| No Accepted/Rejected/Deferred/Superceded outcomes created | ✅ — authority acts only | ✅ — authority acts only (CR-05) |
| ADR-GOV unmodified (`OPEN · DORMANT`, by-reference) | ✅ — T2-R2 honoured | ✅ — references governance corpus only via adr-governance patterns |
| FM-M5 unmodified | ✅ | ✅ — consumes lifecycle capability/registry by reference; no lifecycle redesign (T2-R3) |
| Write boundary | ✅ traceability sidecar only | ✅ lifecycle sidecar only |
| Governance/lifecycle creation | ❌ none | ❌ none |

## 8. Validation Requirements Confirmation (commission table)

| Requirement | Evidence |
|---|---|
| adr-governance implemented | ✅ §4 |
| adr-lifecycle implemented | ✅ §5 |
| Traceability sidecar implemented | ✅ §6 |
| Lifecycle sidecar implemented | ✅ §6 |
| Governance consumed by reference | ✅ §4 Reference Discipline |
| Lifecycle guidance advisory only | ✅ §5 Failure Modes ("Guidance as Act" defect defined) + Constraints |
| No authority-boundary violations | ✅ §7 |

## 9. Completion Test (Addendum B)

Can an independent reviewer, without executing the skills, answer:

| Question | Answer | Basis |
|---|---|---|
| Does the skill know how to produce governance traceability? | **YES** | Input contract, discovery/correlation/gap behaviour, output contract, sidecar contract (§4, §6) |
| Does the skill know how to produce lifecycle guidance? | **YES** | State model, recognition rules, guidance behaviours, output contract, sidecar contract (§5, §6) |
| Can either skill mutate governance or lifecycle state? | **NO** | May-not constraints, write boundaries, authority-external rules (§7) |

## 10. Explicit Non-Goals Verified

| Non-goal | Verified |
|---|---|
| ADR-GOV unmodified | ✅ — dormant by-ref; no file under ADR-GOV governance paths touched |
| FM-M5 unmodified | ✅ |
| Lifecycle semantics unmodified | ✅ — D2 §3 model reproduced verbatim; no new states (no DORMANT) |
| No governance artefacts created | ✅ |
| No candidate ADRs created | ✅ — candidate dir still READMEs only |
| No validation samples run | ✅ — structural only (Addendum B) |
| No registry entries created | ✅ — PWA-5: candidate discovery is direct-read, not registry-mediated |

## 11. Complete Suite Confirmation

All eight skills now exist as project-local contract-complete implementations:

```
DISCOVER (.agents/skills/adr-discover)
    ↓
ANALYSE (.agents/skills/adr-analyse)
    ↓
DRAFT (.agents/skills/adr-draft)
   ↙    ↘
QUALITY (.agents/skills/adr-quality)   DECOR (.agents/skills/adr-decor)
   ↘    ↙
DETERMINE (.agents/skills/adr-determine)
    ↓
GOVERNANCE (.agents/skills/adr-governance)
    ↓
LIFECYCLE (.agents/skills/adr-lifecycle)
```

No AS-T1 architectural rule violated: ADR-first (AP-01), governance supportive (AP-02), architecture before process (AP-03), governance independence (AP-04), evidence over assertion (AP-05), authority external (CR-05), pipeline discipline (D2 §12), DECOR optional (P-01), no ADR dormancy (O-2), repository model per ratified D4-as-amended (Model B, project-owned candidates, mandatory provenance).

The tranche proceeds to AS-T2-D6 (Candidate Model implementation) and AS-T2-D7 (Validation Execution).

AS-T2-D5

STATUS = COMPLETE

End of Implementation Record.