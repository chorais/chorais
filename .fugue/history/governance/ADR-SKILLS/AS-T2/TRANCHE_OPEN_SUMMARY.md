# AS-T2 — ADR Capability Suite Implementation

> Informational executive summary (FM-M1 — non-authoritative). The authoritative
> records of this tranche remain the session log, DECOR, ADRs, and authority
> records: `.fugue/history/governance/ADR-SKILLS/AS-T2/`.

## Purpose

AS-T2 turns the ratified AS-T1 design baseline into a working capability suite. AS-T1
specified — but did not implement (IC-5) — eight ADR capabilities: discover, analyse,
draft, quality, determine, decor, governance and lifecycle. AS-T2 creates those
capabilities as project-local agent skills, bootstraps the candidate-ADR working
surface (`.fugue/work/adr-candidates/`), implements the candidate-ADR model
(CAND-NNNN naming, mandatory provenance, review sidecars, supersession mechanics,
authority-gated promotion guidance), and executes the validation strategy so that the
suite is proven against real ADR artefacts — not merely specified.

## Success Criteria

- All eight ADR skills exist as project-local skills and operate against real repository artefacts
- The candidate area is operational and the candidate model functions end-to-end
- Validation is executed and evidenced: SC-01…SC-07 verified; positive control
  (suite generates a strong ADR, ADR-0101-style) and negative control (a seeded weak
  ADR is identified and concrete revisions recommended); the Q-10 governance-independence
  gate passes on suite-generated output; DECOR Path A (no DECOR) and Path B (with DECOR)
  are both exercised
- No AS-T1 design question is reopened; evidence is captured under
  `tests/results/ADR-SKILLS/AS-T2/` ready for reconciliation and closure

## In Scope

Implementation of the ratified baseline: repository bootstrap (D1); core authoring
skills — `adr-discover`, `adr-analyse`, `adr-draft` (D2); review skills — `adr-quality`,
`adr-determine` (D3); the DECOR skill — `adr-decor` (D4); governance and lifecycle
skills — `adr-governance`, `adr-lifecycle` (D5); the candidate model (D6); validation
execution (D7). Delivery follows the ratified D5-1 phase order; all capabilities remain
advisory — authority stays external.

## Out of Scope

No FM-M6, Project Scope formalisation, or themes. No ADR-SKILLS architecture redesign
and no D1–D5 revisit (unless implementation reveals a genuine contradiction, which is
surfaced for authority rather than silently resolved). No ADR-GOV modification,
restart or tranche opening (ADR-GOV remains OPEN · DORMANT, consumed by reference).
No FM-M5 modification; no registry semantics change. No ECOS work reopened (references
are validation-context only). No global (`~/.agents/skills/`) skills created —
project-local skills are authoritative for this commission. No writes to `docs/adr/` —
promotion of accepted ADRs is an authority act the suite can only recommend.

## Expected Deliverables

- `.fugue/work/`, `.fugue/work/adr-candidates/` with README (PWA-1…PWA-8)
- Eight project-local skills: `adr-discover`, `adr-analyse`, `adr-draft`, `adr-quality`, `adr-determine`, `adr-decor`, `adr-governance`, `adr-lifecycle`
- Candidate model operational: CAND-NNNN naming (next number 0107), provenance blocks, review sidecars, supersession metadata, promotion guidance
- Validation evidence corpus under `tests/results/ADR-SKILLS/AS-T2/` demonstrating SC-01…SC-07, AC-1…AC-7 posture, and boundary discipline

## Potential Follow-On Work

- AS-T2 reconciliation and closure (AS-T2-RC1 expected), completing programme outcome PO-7 and enabling ADR-SKILLS programme determination (CC-1…CC-6)
- Operational deployment of the suite to future programmes and repository ADR practice (Charter §10 successor direction)
- Global skill promotion — separate later authority act (IC-6), explicitly out of scope here
- FM-M6 (Project Scope formalisation) — recorded future concern only (`.fugue/future/`), not opened
- Return to ECOS: continue Plugin Foundation using ADR-0101 through ADR-0106 (DN-6 mapping, informational)

## Executive Summary

ADR-SKILLS' first tranche designed and ratified a complete methodology for producing
high-quality Architectural Decision Records whose value survives independently of any
governance process. AS-T2 is the implementation tranche: it builds the eight skills,
stands up the candidate-ADR workspace where drafts live until an external authority
accepts them into `docs/adr/`, and then proves the whole suite with controlled
validation evidence — a strong ADR generated and scored highly, a deliberately weak
ADR caught and critiqued, and the independence test (would this still be a good ADR if
Fugue disappeared?) passed. Everything the suite does is advisory; humans and recorded
authority acts remain the only path to acceptance. Opened 2026-11-04 under the
authorised AS-T2 Opening Commission (DECOR-ADR-SKILLS.T2; confidence 50 MEDIUM,
TIER-3 charter provenance).