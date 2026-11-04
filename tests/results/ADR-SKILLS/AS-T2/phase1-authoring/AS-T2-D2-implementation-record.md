# AS-T2-D2 Implementation Record — Core Authoring Skills

**Programme:** ADR-SKILLS
**Tranche:** AS-T2
**Deliverable:** AS-T2-D2
**Status:** COMPLETE
**Type:** Implementation Evidence Record
**Date:** 2026-11-04

## 1. Purpose

Evidence record for the implementation of the core authoring skills (`adr-discover`, `adr-analyse`, `adr-draft`) under AS-T2-D2, per the AS-T2-D2 Implementation Commission and the ratified AS-T1 baseline.

## 2. Authority Basis (by reference)

| Authority | Locator | Consumed For |
|---|---|---|
| AS-T1-D1 ADR Skill Architecture | `.fugue/history/governance/ADR-SKILLS/AS-T1/` — §5 Layers 1–3, §7 B-05 | Layer responsibilities, no repository assumptions |
| AS-T1-D2 Capability Specification | `.fugue/history/governance/ADR-SKILLS/AS-T1/` — §4 (ADR-DISCOVER), §5 (ADR-ANALYSE), §6 (ADR-DRAFT), §12 (relationship model), §2 (canonical structure), O-1 | Behaviour, output contracts, authority boundaries, failure modes |
| AS-T1-D3 ADR Quality Methodology | `.fugue/history/governance/ADR-SKILLS/AS-T1/` — §4 evidence taxonomy E-1…E-6 | Evidence classification inherited by adr-analyse |
| AS-T1-D4 (Ratified As Amended) | `.fugue/history/governance/ADR-SKILLS/AS-T1/` — Model B, §8 governance independence | Candidate location, write boundary |
| AS-T1-D4-REFINEMENT-01 | `.fugue/history/governance/ADR-SKILLS/AS-T1/` — DA-1…DA-6 | Project-owned candidates, mandatory provenance |
| AS-T1-D5 Implementation Plan | `.fugue/history/governance/ADR-SKILLS/AS-T1/` — D5-2 skill inventory, Phase 1 | Skill-to-implementation mapping, entry points |
| AS-T2-D1 Bootstrap | `tests/results/ADR-SKILLS/AS-T2/bootstrap/AS-T2-D1-bootstrap-verification.md` | Candidate surface exists; CM-1 next-free-number = 0107 |
| AS-T2 Opening Commission Rulings | `.fugue/history/governance/ADR-SKILLS/AS-T2/session-log.md` — T2-R1…T2-R6 | Baseline fidelity, dormancy by-ref, advisory-only (T2-R6/AC-06) |

## 3. Files Created

| File | Role |
|---|---|
| `.agents/skills/adr-discover/SKILL.md` | Layer 1 — ADR Context Package producer (read-only) |
| `.agents/skills/adr-analyse/SKILL.md` | Layer 2 — Architecture Analysis Package producer (read-only) |
| `.agents/skills/adr-draft/SKILL.md` | Layer 3 — Candidate ADR generator (writes only to `.fugue/work/adr-candidates/`) |

Project-local skills only, per commission IC-4 / AS-T2 constraint (global `~/.agents/skills/` untouched).

## 4. Contract Fidelity

### 4.1 adr-discover

- Output contract implemented in full: Question, Known, Unknown, Assumed, Related ADRs, Dependencies, Blocked By, Governance References, Evidence References (AS-T1-D2 §4).
- Known/Unknown/Assumed classification mandatory with path + locator citations.
- Explicit constraints recorded: does not analyse, draft, or determine readiness; read-only.
- Failure modes per AS-T1-D2 §4: insufficient context, missing evidence, conflicting sources, traceability gaps.
- Anti-hallucination rules: never invent records; Unknown preferred over invention; absence reported as absence.

### 4.2 adr-analyse

- Output contract implemented in full: Problem, Options, Recommended Option, Alternatives Rejected, Benefits, Risks, Consequences, Dependencies, Constraints (AS-T1-D2 §5).
- Evidence taxonomy E-1…E-6 (Observed / Measured / Referenced / Experienced / Assumed / Speculative) inherited from AS-T1-D3 §4, including the six-level refinement affirmed by the D3A Authority Direction (O-3 resolution).
- Speculation (E-6) explicitly prohibited from being presented as decision evidence.
- Explicit constraints recorded: no ADR files, no quality scoring, no readiness determination; read-only.
- Failure modes per AS-T1-D2 §5: evidence gaps, unjustified assumptions, alternative blindness, weak trade-off logic.

### 4.3 adr-draft

- Output contract implemented in full: candidate ADR with 11-section canonical structure (Title, Status, Context, Problem Statement, Decision Drivers, Options Considered, Decision, Consequences, Risks, Alternatives Rejected, Follow-On Considerations) plus header metadata (AS-T1-D2 §2, §6).
- **Alternatives Rejected restored as first-class section** per AS-T1-D2 O-1 resolution, with the Options-Considered / Alternatives-Rejected distinction recorded.
- Mandatory provenance block per CM-5: Candidate Number, Status: Candidate, Created, Provenance (Origin ∈ {programme, authority-act, strategic-work, unaffiliated}, Source Refs by reference, Disposition Authority external); optional Supersedes / Disposition.
- CM-1 number reservation: highest `docs/adr/` number + 1 (currently 0107 per D1 verification).
- Write boundary: `.fugue/work/adr-candidates/` only; `docs/adr/` prohibited.
- Pipeline discipline per AS-T1-D2 §12: requires Architecture Analysis Package; no bypass.
- Revision / refinement / re-drafting modes supported with provenance preservation.

## 5. Scope Decision — Capability vs Demonstration

The commission's success criterion states that `DISCOVER → ANALYSE → DRAFT` "can produce a valid CAND-0107-<slug>.md". This is capability language: D2 implements the capability. The end-to-end demonstration (generating a candidate, consuming number 0107) is the **D7 validation execution** (SC-01 / SR-1 positive control), per AS-T1-D5 validation strategy. Consuming 0107 in D2 would double-reserve the corpus number and exceed the D2 commission's "and no more" boundary. This interpretation is recorded here and in the session log.

## 6. Success Criteria Assessment

| Criterion (AS-T2-D2) | Result | Evidence |
|---|---|---|
| Skill files exist | ✅ | Three SKILL.md files at `.agents/skills/adr-{discover,analyse,draft}/` |
| Skill contracts exist | ✅ | Purpose / inputs / behaviour / output contract / constraints / failure modes in each |
| Artefact contracts exist | ✅ | ADR Context Package and Architecture Analysis Package tables; canonical 11-section candidate structure with CM-5 provenance |
| Skills respect authority boundaries | ✅ | discover + analyse read-only; draft writes only to candidate dir; no accept/reject/promote/disposition anywhere (T2-R6, AC-06) |
| Pipeline capability (CAND-0107) | ✅ capability / deferred demonstration | Demonstration assigned to D7 (SC-01, SR-1 positive control) |

## 7. Boundary Verification

| Boundary | Verified |
|---|---|
| No write to `docs/adr/` | ✅ — prohibited in adr-draft constraints; no files written by this deliverable |
| ADR-GOV untouched (`OPEN · DORMANT`) | ✅ — consumed by reference only (T2-R2) |
| FM-M5 untouched | ✅ — consumed by reference only (T2-R3) |
| FM-M6 not implemented | ✅ — no project-scope schema, no themes, no sixth record class (T2-R4, AC-04, PWA-8) |
| ECOS not reopened | ✅ — no ECOS references in skills (T2-R5, AC-05) |
| Global skills untouched | ✅ — project-local only |
| Repository placement not assumed beyond ratified Model B | ✅ — locations per AS-T1-D4 as amended |

## 8. Conclusion

AS-T2-D2 is complete. The core authoring pipeline exists as three contract-complete, advisory-only, project-local skills implementing Layers 1–3 of the ratified AS-T1 architecture. The tranche proceeds to AS-T2-D3 (Review Skills: `adr-quality`, `adr-determine`).

AS-T2-D2

STATUS = COMPLETE

End of Implementation Record.