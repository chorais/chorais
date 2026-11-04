# ADR-SKILLS Programme Summary

> Frozen programme-state artefact created by `programme-close` (ADR-SKILLS-CLOSE-01), 2026-11-04.
> This directory preserves the final operational state exactly as it existed at programme closure.

## Identity

| Field | Value |
|---|---|
| Programme | ADR-SKILLS — ADR Capability Suite Design and Implementation |
| Type | Capability Creation Programme (standalone; NOT a sub-programme of ADR-GOV — Charter IC-3) |
| Opened | 2026-11-04 |
| Closed | 2026-11-04 |
| Duration | Single day, two tranches (AS-T1 design; AS-T2 implementation) |
| Final status | **CLOSED · RETIRED** |
| Working-state domain (retired, held in place) | `.fugue/state/adr-skills/` |
| Historical record | `.fugue/history/governance/ADR-SKILLS/` |

## Purpose

Design, specify and implement a complete ADR skill suite — DISCOVER, ANALYSE, DRAFT, QUALITY, DECOR, DETERMINE, GOVERNANCE, LIFECYCLE — capable of producing, evaluating, scoring, improving and managing industry-standard Architectural Decision Records that remain valid entirely independent of Fugue, while consuming (never recreating or modifying) the ADR-GOV governance corpus and FM-M5 lifecycle capability.

## Final Determination

**COMPLETE**

Determination basis (documented substitution — see checklist): AS-T2-RC1 reconciliation accepted by the Programme Authority as the Closure Basis of ADR-SKILLS-CLOSE-01. Completion-model evidence:

- **CC-1 (deliverables)** — AS-T1: D1, D2, D3, D3A, D4 (ratified as amended), D5 all COMPLETE and ratified via AS-T1-CLOSE-01; AS-T2: D1–D7 all COMPLETE via AS-T2-CLOSE-01.
- **AC-1…AC-7 (acceptance criteria)** — demonstrated by AS-T2-D7: end-to-end authoring (AC-1/SC-01), full quality review (AC-2/SC-02), weak-ADR detection with revision guidance (AC-3/SC-03, negative control), governance independence Q-10 strip test (AC-4/SC-07·D7-F), governance integration by consumption only (AC-5, SC-06 + boundary verification), quality-over-process ranking (AC-6/SC-07), project-local only with no governance mutation (AC-7, boundary verification throughout).

## Notable Outcomes

- Eight operational project-local skills at `.agents/skills/adr-*/SKILL.md` — 8/8 implemented, 8/8 behaviourally validated (SC-01…SC-07 PASS)
- Candidate ADR model operational: `.fugue/work/adr-candidates/` (CAND-NNNN naming, CM-5 provenance, five-sidecar review model, authority-gated promotion/supersession; next candidate number 0109)
- Validation evidence archive preserving the behavioural proof: `.fugue/history/governance/ADR-SKILLS/AS-T2/validation/` (SR-1 positive control READY advisory; SR-2 negative control NOT READY with 7 anti-patterns)
- Ratified methodology baseline: Q-01…Q-10 quality methodology, Q-11 DECOR five-lens methodology (optional supplement), D2 §3 lifecycle model (no ADR-dormancy), D4 Model B repository model as amended
- Programme findings PF-1…PF-5 (ADR-SKILLS-CLOSE-01 §8) all CONFIRMED

## Successor

**Operational Transfer** — no successor programme. Ownership passes from Programme Delivery to Repository Operational Use. Next authorised direction: Return to ECOS (plugin foundation, ADR-0101…0106) using the operational suite. Recorded future items outside this programme: FM-M6 project-scope concern (`.fugue/future/`, RECORDED, not scheduled); RC-F4 global `~/.agents/skills/` alignment (separate authority required).

## Debt State

**INHERITED DEBT: NONE; register empty** (programme-debt-register.md). No routed, deferred or abandoned debt. Carry-in populations (ADR-GOV, FM-M5 capability, registry) were consumed by reference and remain untouched.

## Archive Contents

`programme-state/` (frozen operational state): programme-charter.md, programme-completion-model.md, programme-debt-register.md, programme-map.md, tranche-map.md, programme-inputs.md, programme-open-report.md, tranche-open-report.md, tranche-decor.md, prior-tranche.md, active-tranche.md (Status: CLOSED), programme-close-checklist.md.

`programme-history/`: programme-closure-record.md (ADR-SKILLS-CLOSE-01).

Tranche records: `AS-T1/` (13 files) and `AS-T2/` (session log, DECOR, open summary, RC1 reconciliation, closure record, validation archive).

---

End of ADR-SKILLS programme summary.