# AS-T2 Tranche DECOR

> Authoritative programme record — promoted from `.fugue/state/adr-skills/tranche-decor.md`
> (working-state staging copy) at opening, 2026-11-04. Promotion is verbatim; the staging
> copy in working state is not authoritative.

Status: ACTIVE
DECOR anchor: DECOR-ADR-SKILLS.T2 (AS-T2 Tranche Activation) — activated 2026-11-04 by the programme authority (user) under the AS-T2 Opening Commission (Status: AUTHORISED)
Charter provenance: TIER-3 (user-supplied AS-T2 Opening Commission; session-log.md serves as charter-of-record)

## Governance Rulings (recorded at activation, binding)

| # | Ruling | Content |
|---|---|---|
| T2-R1 | Implement the ratified baseline — no redesign | AS-T2 implements the AS-T1 baseline ratified as amended (AS-T1-CLOSE-01 §4–§5: D1 architecture; D2 capability specification; D3 quality methodology Q-01…Q-10 + DR-01; D3A DECOR methodology Q-11; D4 Model B as amended; D5 implementation plan). No further architectural discovery is authorised unless implementation reveals a genuine contradiction (commission AC-01; Authority Basis "AS-T2 Readiness: YES") |
| T2-R2 | ADR-GOV dormant by reference | ADR-GOV remains OPEN · DORMANT; consumed by reference only; no mutation, no transition, no restart, never evaluated for ADR-GOV-0106 (commission AC-02; Charter IC-2; AS-T1 DECOR R1) |
| T2-R3 | FM-M5 consumed, not modified | FM-M5 lifecycle capability (dormancy, registry, restartability) is consumed as the operational environment; no lifecycle, dormancy or registry redesign (commission AC-03; Charter IC-4; AS-T1 DECOR R2) |
| T2-R4 | FM-M6 future concern only | No FM-M6 design work, no project-scope formalisation, no themes implementation within AS-T2 (commission AC-04; AS-T1-CLOSE-01 §7 — FM-M6 RATIFIED AS FUTURE CONCERN, `.fugue/future/FM-M6-CANDIDATE-project-scope-future-concern.md`) |
| T2-R5 | ECOS not reopened | ECOS is not reopened within AS-T2; ECOS references are permitted solely for validation and readiness mapping (commission AC-05; DN-6 informational only per AS-T1-CLOSE-01 §4) |
| T2-R6 | Advisory only — authority external | All capabilities remain advisory; no skill may directly accept ADRs, reject ADRs, modify governance, or promote ADRs into `docs/adr/` without an explicit authority act (commission AC-06; D4 promotion Stage 5 authority gate; AS-T1 DECOR R6/R7 principles preserved: ADR First, Architecture Before Process, Governance Is Supportive, Authority Remains External, Governance Independence, Evidence Over Assertion) |

Commission scope note (binding, from the Out of Scope section): project-local skills are the authoritative agent skill location for this commission — no global (`~/.agents/skills/`) skill is created or modified; global versions are separately aligned later (Charter IC-6).

## Mandate and Scope

Mandate (commission Tranche Objective): implement the complete ADR capability suite described by AS-T1 — "Create, Validate, Document, Operationalise … the ADR capability suite defined by AS-T1-D1 … AS-T1-D5" — target outcome: the architect-facing pipeline DISCOVER → ANALYSE → DRAFT → QUALITY/DECOR → DETERMINE → GOVERNANCE → LIFECYCLE operating against real repository artefacts.

Scope (commission Deliverables):

- AS-T2-D1 — Repository Bootstrap: create `.fugue/work/`, `.fugue/work/adr-candidates/`, README implementing PWA-1…PWA-8; candidate area operational
- AS-T2-D2 — Core Authoring Skills: implement `adr-discover`, `adr-analyse`, `adr-draft` per D5-2; candidate ADR generated end-to-end
- AS-T2-D3 — Review Skills: implement `adr-quality`, `adr-determine` including Q-01…Q-10, AP-01…AP-10, DR-01 and dual-path determination behaviour; readiness recommendation produced
- AS-T2-D4 — DECOR Skill: implement `adr-decor` including Q-11, the five lenses and D3A ratified logic; Path B operational
- AS-T2-D5 — Governance & Lifecycle Skills: implement `adr-governance`, `adr-lifecycle`; traceability and lifecycle guidance operational
- AS-T2-D6 — Candidate Model Implementation: CAND-NNNN naming, provenance blocks, review sidecars, supersession mechanics, promotion guidance per DA-1…DA-6 and DN-2…DN-4; candidate model fully operational
- AS-T2-D7 — Validation Execution: execute the D5 validation strategy — SC-01…SC-07, positive controls, negative controls, independence gate, DECOR Path A and Path B; validation evidence recorded

D5-1 ratified delivery order is preserved: Phase 1 core authoring (DISCOVER, ANALYSE, DRAFT); Phase 2 review (QUALITY + DETERMINE — DETERMINE sits in Phase 2, dual-path with "Missing DECOR ≠ Failure"); Phase 3 DECOR; Phase 4 governance integration; Phase 5 lifecycle support.

## Programme Alignment

Supported Programme Outcomes

- PO-7 (implemented, project-local skill suite demonstrating SC-01…SC-07, proven against real ADR artefacts) — the AS-T2 outcome (Completion Model §2; PO-1…PO-6 were delivered and ratified by AS-T1)

Programme Acceptance Criteria Supported

- AC-1 suite generates a structurally complete ADR (minimum structure per Charter §4 — 11 sections incl. Alternatives Rejected) → D2 + D7
- AC-2 suite critiques a supplied ADR with full Q-01…Q-10 review, ADR Strength Score, six required assessment outputs, exactly one determination band → D3 + D7
- AC-3 suite identifies weak ADRs and recommends concrete revisions → D3 + D7 (negative control SR-2)
- AC-4 governance independence demonstrated — at least one suite-generated ADR passes Q-10 → D7 independence gate
- AC-5 governance integration demonstrated by consumption — ADR-GOVERNANCE consumes ADR-GOV corpus concepts and FM-M5 capability by reference without modifying either → D5 + D7
- AC-6 evaluation logic ranks architectural quality above process compliance (SC-07) → D3/D4 validation
- AC-7 all skills project-local (IC-6); no global skill modified; no ADR-GOV or FM-M5 record mutated → boundary discipline across D1–D7

Inherited Programme Obligations

- None inherited (Debt Register §1–2: INHERITED DEBT: NONE; Inputs Report §2) — carry-in populations are consumed by reference, not owned

Relevant Programme Constraints

- IC-1 state-domain exclusivity (`.fugue/state/adr-skills/`); IC-2 ADR-GOV dependency-only (dormant); IC-3 separation from ADR-GOV; IC-4 no new governance frameworks, no ADR-GOV/FM-M5 modification; IC-5 accepted governance by reference; IC-6 project-local skills only; IC-7 protected areas respected (Charter §7; Inputs Report §3) — all restated as rulings T2-R1…T2-R6 where binding on this tranche

### Non-Goals

- Do not create FM-M6, formalise Project Scope, or implement themes
- Do not redesign ADR-SKILLS architecture or revisit D1–D5 (absent a genuine implementation contradiction)
- Do not modify ADR-GOV, restart ADR-GOV, or open any ADR-GOV tranche
- Do not modify FM-M5 records or capability, or registry semantics
- Do not reopen ECOS work
- Do not create global skills (project-local only; IC-6)
- Do not write to `docs/adr/` — promotion is authority-gated (T2-R6); the suite produces guidance, not promotions

## Routed DECOR Items

| Source (predecessor ref + locator) | Item | Destination | Disposition |
|---|---|---|---|
| AS-T1-CLOSE-01 §4 (ratification outcomes) | Ratified design baseline — ED-1…ED-6, RV-1…RV-3, DA-1…DA-6, DN-1…DN-6 (D1–D5/D3A as amended) | Implementation inputs for AS-T2-D1…D7 | Adopted |
| AS-T1-CLOSE-01 §6 / RC1-D3 (readiness assessment) | AS-T2 readiness YES — implementable from AS-T1 outputs alone | Opening authorisation evidence (consumed by this open) | Adopted |
| AS-T1-CLOSE-01 §7 | FM-M6 future concern | `.fugue/future/FM-M6-CANDIDATE-project-scope-future-concern.md` — remains there; not routed into AS-T2 work | Still Open (future concern; T2-R4 forbids work) |
| AS-T1-CLOSE-01 §4 (DN-6) | ECOS readiness mapping (ADR-0101…0106 → future ECOS workstreams) | Validation context only (D5-6 informational) | Adopted (informational only — no ECOS scope, T2-R5) |
| AS-T1 DECOR R4 / Charter IC-6 | Global skill promotion deferred | Separate later authority act | Deferred (outside ADR-SKILLS scope) |

Carry-in populations (Debt Register §3) are consumed by reference as dependencies, not routed work: ADR-GOV accepted governance 0101–0105 and dormant state; FM-M5 capability set; programme registry.

## Inherited Constraints and Standing Pauses

- IC-1…IC-7 (Charter §7; restated as rulings T2-R1…T2-R6 where binding)
- ADR-RX-01 standing pause — in force, does not name AS-T2, not lifted, carried (`.fugue/state/programme-close-report.md` L50)
- Post-closure cluster execution/activation authority — ungranted, carried (`.fugue/state/prior-tranche.md` §Standing Pauses item 2)
- Protected areas: `archive/` always protected; `docs/architecture/`, `docs/design/`, `docs/adr/` approval-gated (IC-7) — AS-T2 creates skills and candidate-space only; any future promotion of an accepted ADR into `docs/adr/` is an authority act outside skill capability (T2-R6)

## Exit Expectations

Closure/ratification will require (commission Completion Criteria):

- All eight ADR skills exist as project-local skills (`.agents/skills/adr-*` per D5-2): discover, analyse, draft, quality, determine, decor, governance, lifecycle
- Repository bootstrap exists and the candidate model functions: `.fugue/work/`, `.fugue/work/adr-candidates/`, README per PWA-1…PWA-8; CAND-NNNN naming, provenance, sidecars, supersession, promotion guidance operational (D1 + D6)
- Validation completed with evidence captured under `tests/results/ADR-SKILLS/AS-T2/`: SC-01…SC-07 verified; positive control (SR-1: ADR-0101-style generation) and negative control (SR-2: seeded weak ADR identified and revision recommended); Q-10 independence gate passed (score ≥ 4 on suite-generated output); DECOR Path A (no DECOR — "Missing DECOR ≠ Failure") and Path B (with DECOR) both exercised (D7)
- No AS-T1 design question reopened; any genuine implementation contradiction surfaced as a recorded finding for authority, never silently redesigned (T2-R1)
- Boundary discipline verified at reconciliation: ADR-GOV unchanged (OPEN · DORMANT), FM-M5 unchanged, no global skill modified, no `docs/adr/` write, IC-1…IC-7 unviolated
- An architect can discover context, analyse a problem, draft an ADR, assess quality, assess strategy, determine readiness, link governance and manage lifecycle without reopening any AS-T1 design question

---

End of Tranche DECOR — DECOR-ADR-SKILLS.T2