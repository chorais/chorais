# AS-T1 — Tranche Open Summary

> Informational and non-authoritative (FM-M1). The authoritative records of
> this tranche remain the session log, DECOR, ADRs, closure records and
> ratification records.

## Purpose

ADR-SKILLS was opened as a standalone capability programme to turn ADR-GOV's governance corpus and FM-M5's validated lifecycle/registry capability into a working ADR skill suite. AS-T1 — the programme's first tranche — produces the complete design and specification for that suite: architecture and behavioural specification for eight capabilities (ADR-DISCOVER, ADR-ANALYSE, ADR-DRAFT, ADR-QUALITY, ADR-DECOR, ADR-DETERMINE, ADR-LIFECYCLE, ADR-GOVERNANCE), the Q-01…Q-10 quality methodology, the DECOR strategic-evaluation methodology (Q-11: Design, Extensions, Constraints, Opportunities, Risks), the repository/artefact mapping, and a validated implementation plan sufficient to authorise AS-T2 without reopening design questions. The central principle binds everything: **the ADR is the primary artefact; governance supports its quality; governance is not the goal** — and a generated ADR must remain valuable if all Fugue artefacts disappeared (Q-10 is the highest-order validation rule).

## Success Criteria

- Complete ADR capability architecture produced (SC-01)
- Capability specifications complete for all eight capabilities (SC-02)
- ADR quality methodology complete — Q-01…Q-10 (SC-03)
- DECOR methodology complete — Design, Extensions, Constraints, Opportunities, Risks (SC-04)
- Repository mapping determined, not assumed (SC-05)
- Implementation plan complete (SC-06)
- A future AS-T2 can implement the capability suite without reopening design questions (SC-07)
- Design questions DQ-01…DQ-07 explicitly answered throughout
- The ADR remains the primary artefact; architectural quality outranks process compliance in every produced methodology

## In Scope

Design and specification only: skill architecture (AS-T1-D1); full behavioural specifications — inputs, outputs, lifecycle, authority boundaries, failure modes, quality expectations (AS-T1-D2); ADR quality methodology (AS-T1-D3, Q-01…Q-10); DECOR evaluation framework (AS-T1-D3A, Q-11); repository and artefact mapping including promotion/approval workflows and skill interaction points, with the preferred model determined from evidence (AS-T1-D4); implementation plan — delivery order, dependencies, validation strategy, acceptance strategy, migration impacts, testing approach (AS-T1-D5). Evidence base: ADR-GOV corpus (accepted governance 0101–0105; dormancy record; question/concern populations), FM-M5 capability records and closure lessons, programme registry — all consumed by reference as dependencies.

## Out of Scope

Implementation of any skill; creation of any ADR; opening of AS-T2; modification or restart of ADR-GOV (OPEN · DORMANT — dependency only; no PROGRAMME-RESTART-01, no ADR-GOV-T5); modification of FM-M5 records or capability; registry-semantics changes; creation of governance models; global skill promotion (project-local outputs only — global promotion is a separate authority act).

## Expected Deliverables

- AS-T1-D1 — ADR Skill Architecture
- AS-T1-D2 — ADR Capability Specification (8 capabilities)
- AS-T1-D3 — ADR Quality Methodology (Q-01…Q-10)
- AS-T1-D3A — DECOR Evaluation Framework (Q-11)
- AS-T1-D4 — Repository & Artefact Mapping (preferred model determined, never assumed)
- AS-T1-D5 — Implementation Plan

## Potential Follow-On Work

AS-T2 (Implementation) is the expected successor tranche: execute the D5 plan, deliver the project-local skill suite, and demonstrate the programme's success criteria and acceptance criteria. It is **not opened and not authorised** by this tranche — it opens only under its own authorised opening commission, and only if implementation is not completed and demonstrated within AS-T1 (tranche map §3: if AS-T2 is not needed, its absence is an expected outcome, not variance). Global skill promotion remains a separate authority decision beyond AS-T2.

## Executive Summary

AS-T1 is ADR-SKILLS's design-and-specification tranche. It converts the established governance substrate (ADR-GOV corpus, FM-M5 dormancy/registry capability) into a complete blueprint for an ADR skill suite whose outputs are industry-standard ADRs valid independently of Fugue. Nothing is implemented and no ADR is created; the tranche ends with an architecture, eight capability specifications, two evaluation methodologies (Q-01…Q-10 and DECOR), a determined repository model, and an implementation plan precise enough that the implementation tranche needs no further architectural discovery.