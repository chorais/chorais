# SUCCESSOR TRANCHE CHARTER — ECOS-D (candidate) — Plugin Formalisation & Architecture — 1st Pass

## 1. Charter Status

```text
Status:      APPROVED WITH AMENDMENTS — AD-ECOS-D-CHARTER-01 (2026-10-21)
Origin:      Generated from ECOS-C closure evidence (fugue-tranche-closure v1.1,
             Phase 9 successor derivation + successor-charter-formation procedure v1.0)
Authority:   APPROVED WITH AMENDMENTS (AD-ECOS-D-CHARTER-01); Amendments A-1…A-3
             incorporated 2026-10-21 — see Amendment Record (end of file)
```

Originating tranche: ECOS-C — Registry Unification & Semantic Resolution (CLOSED WITH RECORDED RESERVATIONS 2026-10-21). Creation date: 2026-10-21. At generation this charter was successor-planning evidence only: it created no tranche, opened nothing, and granted no authority. **Approved with amendments by AD-ECOS-D-CHARTER-01 (2026-10-21)** following the ECOS-D Charter Consistency Review; Amendments A-1…A-3 incorporated the same day (original generation-time wording preserved in the Amendment Record). Charter approval is not an opening act: ECOS-D remains NOT OPENED; opening requires `fugue-tranche-open` with recorded verbatim grants (preconditions 6, 7 and 9 below remain UNMET).

## 2. Proposed Successor Identity

- **Proposed tranche identifier:** ECOS-D
- **Proposed tranche name:** Plugin Formalisation & Architecture — 1st Pass

Recorded topology basis: `.fugue/state/tranche-map.md` row "ECOS-D — Plugin Formalisation & Architecture — 1st Pass — deps: ECOS-A, ECOS-B, ECOS-C" (the ECOS-C dependency completed by ECOS-C closure, 2026-10-21). The identity is recorded, not invented; it is NOT OPENED.

## 3. Strategic Objective

The ECOS-C closure ratified the registry estate's semantic-resolution architecture (ADR-0095–0100) and approved its export to the provider-expansion line; the plugin ecosystem is the recorded next surface whose formalisation consumes that architecture. The programme problem for ECOS-D: plugin contracts, registration surfaces, registration authority, and dependency-expression concepts are presently evidenced in code and classified in records (`extra_registries` intake, capability advertisement via `required_tool_capabilities`, plugin-category entry points, the `get_entry` fallback population, the identity/trait/hybrid dependency-form classification of ECOS-C:3 TR-9) but have no ratified formalisation model aligned to the ECOS-C semantic foundation — leaving plugin behaviour governed by convention and scattered surfaces rather than by recorded contract, so downstream tranches (ECOS-E…H) and external plugin authors lack a stable alignment target.

## 4. Capability Objective

Close the capability gap between **classified** plugin-ecosystem knowledge and **formalised** plugin architecture. Traceable to:

- Capability record §3 (the classification estate delivered by ECOS-C — census, participation matrices, export package) — the raw material ECOS-D consumes;
- `SUCCESSOR_INPUTS.md` §1 rows 6–7 and §5 (the ECOS-aligned uncommissioned candidates: U-C1-2 plugin-category entry-point instances; U-C2-3 `required_tool_capabilities` consumer set; U-C3-2 Chord dependency/requirement grammar unsurveyed; U-C4-2 plugin-injected `get_entry` fallback population; 6:C tension row 1 — Trait Request → Identity Outcome);
- reconciliation §14 ECOS-D export row (mandatory alignment points: ADR-0095 no-collapse rule + ADR-0100 category model; dependency-expression concepts stay classified until commissioned) and its consumed design artefacts for ECOS-D — DESIGN-02 (`trait-capability-domain-model.md`) and DESIGN-05 (`ecos-resolution-alignment-guide.md`) (added per AD-ECOS-D-CHARTER-01 Amendment A-3).

The capability objective is a **1st Pass**: formalise the contract/registration/dependency architecture on the ratified baseline; it is not a mandate to implement plugin features.

## 5. Evidence Basis

Required categories, each with source:

- **Capability findings:** `BATCH_ECOS-C_CAPABILITY_ASSESSMENT.md` §3 (C-1…C-8 classification-and-architecture estate); §6 boundaries.
- **Deferred work:** reconciliation §7 rows 2–7 (`inheritance_sanity.py` standing input — not ECOS-D work; P-5/P-8 → DX; P-6 → ECOS-E; `_diag_golden.py` programme discretion; carried obligations; nine Future-Programme unknowns).
- **Routed work:** debt-register §A1 → ECOS-D (CLI Mode B transport wiring + operator-facing installed-CLI provider invocation — tranche-map opening rule: dispositioned at the earliest ECOS charter evaluation, never silently carried); the ECOS-C charter's recorded out-of-scope note — "ECOS-D routed items (CLI Mode B transport wiring; S7 stale pin) and plugin architecture formalisation (ECOS-D territory)" (`ECOS-C/TRANCHE_OPEN_SUMMARY.md` §Out of Scope).
- **Authority decisions:** AD-ECOS-C-CLOSE §PROGRAMME EXPORT (baseline export to ECOS-D approved, no new scope commissioned); criterion (e) determination (C-2 ADOPTED AS SUCCESSOR INPUT — the adoption decision rides to the successor charter evaluation); reconciliation grant Q2.
- **Closure findings:** the five recorded reservations (§RECORDED RESERVATIONS — bound posture claims); U-C5-1 blueprint Authority Reserved (no plugin artefact may assume a blueprint referent); AN-ECOS-C-01 scope-interpretation precedent (a classification/formalisation tranche is not judged as an implementation tranche).

## 6. Proposed Scope (candidate items only — recommendations, not approved work)

Candidate scope items, each evidence-backed:

1. **Plugin contract formalisation** — a ratified (or assessed) model of what a plugin is, what it may inject, and what boundaries it crosses (candidates: ADR-0097 §Decision 2 registration-is-not-a-hub-responsibility; the participation matrix; DESIGN-02 trait-capability domain model; DESIGN-05 ECOS resolution alignment guide).
2. **Registration surfaces & registration authority** — classify-then-formalise how plugins register (registry families, `extra_registries` intake, category entry points `{prefix}.registry_providers` — U-C1-2 census).
3. **Dependency-expression model** — consume ECOS-C:3 TR-9's identity/trait/hybrid classification and ADR-0095's domain separation (no-collapse) toward a dependency semantics for plugins (U-C3-2 grammar unsurveyed), aligned against DESIGN-02 and DESIGN-05; formalisation only as commissioned by the charter evaluation.
4. **Capability advertisement & consumer census** — `required_tool_capabilities` producer/consumer set (U-C2-3) as the input to capability-aware plugin contracts.
5. **Plugin-injected registry intake & fallback census** — the `get_entry` fallback population (U-C4-2) and H1 intake path.
6. **CLI Mode B transport wiring + §A1 disposition** — the recorded ECOS-D-owned debt-register item, dispositioned at this tranche's charter evaluation.
7. **XM8 S7 stale pin** — the recorded ECOS-D-routed item (handling only; XM8 freeze discipline itself unchanged and programme-close owned).

## 7. Proposed Non-Goals

```text
OUT OF SCOPE
```

- Registry unification or semantic-resolution rework — complete; the ratified ADR-0095–0100 baseline is consumed, never re-litigated.
- Memory/persistence (ECOS-E), knowledge/content (ECOS-F), data/flow (ECOS-G), identity/trust (ECOS-H) — routed-away estates stay routed (recorded consumption rule).
- P-5 upgrade chain / P-8 minor-chord expander (DX Programme); P-6 versioning stubs (ECOS-E).
- `chord/lowering/inheritance_sanity.py` retirement — standing successor input; RET-1 doctrine; no retirement authority exists.
- XM8 reconciliation and programme-close work (programme-close owned; no tranche-level refreeze; S7 handling is the only recorded ECOS-D touchpoint).
- "No ADR-RX-01 implementation" — standing pause IN FORCE; any lift is its own authority act.
- Blueprint domain — Authority Reserved (U-C5-1, Undefined Domain Concept); no plugin artefact assumes a blueprint referent.
- Cognition-engine redesign, refactoring, or migration — protection absolute (cognition is evidence, not ownership).
- A generic Trait→Identity resolution mechanism — recognised (ADR-0100 A5), not ratified; future ECOS class.
- Identity correlation surfaces — ADR-0100 A2 non-decision binds future consideration to separate evidence and authority direction.
- Distributed substrate, mesh, Sutarti, provider-path formalisation; HITL-4 multi-node validation.
- Hidden compatibility architecture (assimilation, not adaptation — inherited programme doctrine).

## 8. Authority Requirements

- **Authority Required (all currently absent — unknown until a recorded evaluation):** ECOS-D charter evaluation by authority (the APPROVED-WITH-AMENDMENTS pattern precedent: ECOS-C consumed its TIER-1 charter under C-R1…C-R6); ECOS-D opening authority granted verbatim via `fugue-tranche-open`; commissioning authority for any implementation stream; any ADR-RX-01 lift; any blueprint-domain interpretation; protected-area (`docs/`, ADR) write approvals beyond recorded-act execution.
- **Authority Already Present:** none carried into ECOS-D — ECOS-C's authority expired with its closure; the closure act authorises export consumption, not successor work ("No new scope is commissioned by this approval" — act verbatim).
- **Authority Missing (recorded as missing, never assumed):** all of the above. The C-2 adoption decision is an eligibility carried to evaluation, not authority.

## 9. Entry Preconditions

| # | Precondition | State | Evidence |
|---|---|---|---|
| 1 | ECOS programme OPEN | MET | `programme-charter.md` §13 (opened 2026-10-15) |
| 2 | Dependency ECOS-A closed | MET | `ECOS-A/closure-record.md`; tranche map `[✓]` |
| 3 | Dependency ECOS-B closed | MET | `ECOS-B/closure-record.md` §15; tranche map `[✓]` |
| 4 | Dependency ECOS-C closed | MET | `ECOS-C/closure-record.md` §15 (this closure); tranche map `[✓]` on update |
| 5 | ECOS-D charter evaluation performed by authority | **MET** (2026-10-21) | Performed and dispositioned by **AD-ECOS-D-CHARTER-01** — APPROVED WITH AMENDMENTS (A-1…A-3 incorporated) |
| 6 | ECOS-D opening authority granted verbatim | UNMET | Requires `fugue-tranche-open` with recorded grants |
| 7 | Debt-register §A1 disposition at charter evaluation | UNMET | Recorded rule: dispositioned at the earliest ECOS charter evaluation, never silently carried |
| 8 | Combined FM-M1/M2/M3 review disposition | **MET (RESOLVED 2026-10-21)** | AD-FM-M3-R1: FM-M3 **Ratified** · AD-FM-M12-R1: FM-M1 **Ratified**, FM-M2 **Ratified**, methodology set **Confirmed** · register §B17/§B18 RESOLVED (Notes 5–6). ECOS-D consumes the ratified methodology baseline; no re-review (AD-ECOS-D-CHARTER-01 Amendments A-1/A-2) |
| 9 | P-S re-adoption decision (standing matter) | UNMET (future A3 decision) | P-S4–P-S8 expired with ECOS-C closure; re-adoption is a fresh opening decision |

No precondition converts automatically; UNMET items remain UNMET until recorded authority resolves them.

## 10. Candidate Work Streams (recommendations only — not approved work units)

- **R-1 — Plugin contract & registration-surface formalisation.** Purpose: a ratified contract/registration model aligned to ADR-0095/0097/0100 and DESIGN-02/DESIGN-05. Evidence basis: export row alignment points; U-C1-2; ADR-0097 §Decision 2; DESIGN-02; DESIGN-05.
- **R-2 — Dependency-expression semantics (1st Pass).** Purpose: consume TR-9's identity/trait/hybrid classification toward plugin dependency semantics without creating a query language or resolver. Evidence basis: U-C3-2; ADR-0095 no-collapse rule; ADR-0100 Dependency Identity category; 6:C tension row 1; DESIGN-02; DESIGN-05.
- **R-3 — Capability advertisement census.** Purpose: `required_tool_capabilities` consumer set as contract input. Evidence basis: U-C2-3; SR-1/SR-3 capability-awareness evidence.
- **R-4 — Plugin-injected registry intake census.** Purpose: `extra_registries` + `get_entry` fallback population. Evidence basis: U-C4-2; H1.
- **R-5 — §A1 disposition + CLI Mode B transport wiring.** Purpose: the recorded ECOS-D-owned debt item. Evidence basis: tranche-map opening rule; carried-obligations row; charter out-of-scope note.
- **R-6 — XM8 S7 stale pin handling.** Purpose: the recorded ECOS-D-routed pin item, under unchanged XM8 discipline. Evidence basis: charter out-of-scope note; XM8 ledger recorded attribution surface.

## 11. Success Criteria

Measurable, no implementation detail assumed (final wording belongs to the ECOS-D charter evaluation):

- **Strategic Success:** the plugin ecosystem holds a recorded formalisation posture aligned against the ratified ECOS-C baseline such that downstream tranches (ECOS-E…I) and plugin authors consume recorded artefacts rather than reconstructing plugin intent from code and history (the ECOS-C AC1 pattern, applied to plugins); the §A1 debt item explicitly dispositioned; every declared unit terminal and reconciled at tranche end.
- **Capability Success:** measurable at evaluation — candidate shape: each commissioned stream closes with a recorded, accepted artefact (classification record, ADR, or validated formalisation as commissioned); no capability claim promoted between Planned/Implemented/Demonstrated/Operational/Production-Proven; `tests/results/ECOS/ECOS-D/` posture truthful for the chartered mode (the AN-ECOS-C-01 interpretation precedent available to the evaluator — scope interpretation is an authority act, recorded per tranche).

## 12. Deferred Work Consumed

| Item | Source | Rationale | Expected destination |
|---|---|---|---|
| C-2 provenance remainder (adoption decision) | AD-ECOS-C-CLOSE criterion (e); grant Q2; C-R7 | ADOPTED AS SUCCESSOR INPUT — a successor charter evaluation takes the adopt/defer/re-scope/reject decision with recorded justification; sole implementation-capable stream per ECOS-B | ECOS-D charter evaluation (decision); implementation, if commissioned, by whatever stream the charter designates |
| Debt-register §A1 (CLI Mode B transport wiring + operator-facing installed-CLI provider invocation) | Tranche-map opening rules; carried-obligations routing row | Recorded rule: dispositioned at the earliest ECOS charter evaluation, never silently carried | ECOS-D charter evaluation (disposition) |
| U-C1-2, U-C2-3, U-C3-2, U-C4-2 | Reconciliation §12 (FS-5 classes aligning ECOS-D); §14 export row | Ownership-fit recorded as ECOS-D-aligned | Candidate streams R-3/R-4/R-2/R-4 respectively (recommendations only) |
| XM8 S7 stale pin | ECOS-C charter out-of-scope note | Recorded ECOS-D-routed item | R-6 (handling only; XM8 discipline unchanged) |

## 13. Risks (evidence-backed only)

- **Authority risk:** opening ECOS-D without a recorded charter evaluation or verbatim opening grant would repeat no recorded precedent — every ECOS tranche opened under explicit acts; the DRAFT charter grants nothing.
- **Scope risk:** "1st Pass" is a recorded boundary — the topology records a 2nd Pass (ECOS-I) after ECOS-E…H; a 1st Pass that attempts full plugin formalisation would exceed its recorded shape.
- **Dependency risk:** ECOS-D consumes the ratified baseline; any change to ADR-0095–0100 is an authority act in a dedicated ADR — drift between plugin formalisation and the baseline is the recorded failure mode to watch.
- **Governance risk:** ADR-RX-01 in force; XM8 discipline unchanged (programme-close owned); blueprint domain Authority Reserved (plugin artefacts cannot lean on a blueprint referent); P-S re-adoption lapsed with ECOS-C closure.
- **Posture risk (recorded reservations):** usage-share and RegistryHub-definitiveness residuals bound posture claims — plugin formalisation posture statements inherit these bounds rather than resting on them.

## 14. Recommended DECOR Seed (advisory only — the opening DECOR remains a separate artefact)

- **Proposed DECOR anchor:** DECOR-ECOS.4 (ECOS-D Tranche Activation).
- **Proposed mandate summary (advisory):** plugin formalisation 1st Pass — classification-first consumption of the ratified ECOS-C baseline: census the plugin estate, formalise contract/registration/dependency architecture on evidence, disposition §A1 and the C-2 adoption decision, and align every artefact against ADR-0095–0100 without re-litigating them.
- **Proposed routing themes (advisory):** §A1 disposition; C-2 adoption decision; ECOS-D-class unknown intake (U-C1-2, U-C2-3, U-C3-2, U-C4-2); S7 stale-pin handling; P-S re-adoption decision. *(FM-M3 review disposition removed per AD-ECOS-D-CHARTER-01 Amendment A-2 — the C-R8 review is complete; ECOS-D consumes the ratified methodology baseline rather than re-reviewing it.)*

## Confidence Assessment

- **Tier 1 — explicit approved successor-charter inputs:** none exist. No approved ECOS-D charter is recorded; the tranche-map row and the ECOS-C charter's out-of-scope note are recorded references, not approvals. (Weight: none available.)
- **Tier 2 — closure evidence:** `SUCCESSOR_INPUTS.md` (routed rows, reservations, baseline), reconciliation §14 export row, `BATCH_ECOS-C_CAPABILITY_ASSESSMENT.md`, `closure-authority-record.md` §PROGRAMME EXPORT — recorded and authority-accepted. (Weight: HIGH for identity, dependency, and alignment items; MEDIUM for candidate-stream shape.)
- **Tier 3 — indirect documentary substitutes:** tranche-map topology row; ECOS-C charter out-of-scope note; debt-register references; the AD-ECOS-C-5/AD-ECOS-C-CLOSE recorded bounds. (Weight: MEDIUM individually; consistent in direction.)

**Overall confidence: MEDIUM-HIGH** — the successor identity, dependency structure, and mandatory alignment points are recorded and multi-sourced; the candidate scope shape is evidence-derived but unapproved; Tier-1 absence is recorded, not assumed away. Per existing Fugue confidence discipline this is a proceed-with-verification posture: the charter evaluation consumes the evidence and decides.

---

*Generated at ECOS-C closure, 2026-10-21, under the successor-charter-formation procedure v1.0. This charter approves nothing, opens nothing, and authorises nothing — ECOS-D remains NOT OPENED; opening requires its own recorded authority act via `fugue-tranche-open`.*

---

## Amendment Record — AD-ECOS-D-CHARTER-01 (2026-10-21)

**Disposition:** AD-ECOS-D-CHARTER-01 — ECOS-D Charter Evaluation — **APPROVED WITH AMENDMENTS** (recorded verbatim at `.fugue/history/governance/AD-ECOS-D-CHARTER-01_ECOS-D_CHARTER_EVALUATION_DISPOSITION.md`). Amendment of this ECOS-C-held record was executed under the act's explicit approval (ECOS-C record-protection rule: amendment only with explicit user approval). Opening Readiness per the act: Architectural Alignment PASS · Export Consumption PASS · Baseline Compatibility PASS · Reserved Concern Compliance PASS · Governance Compatibility PASS.

**A-1 — FM review status refresh.** §9 precondition 8 replaced. Superseded wording, preserved verbatim:

> `| 8 | Combined FM-M1/M2/M3 review disposition | UNKNOWN | Deferred at ECOS-C opening (C-R8); separately reviewable; scheduling is an authority matter |`

Recorded posture: FM-M3 **Ratified** (AD-FM-M3-R1); FM-M1 **Ratified**, FM-M2 **Ratified**, methodology set **Confirmed** (AD-FM-M12-R1); register §B17/§B18 **RESOLVED** (Notes 5–6).

**A-2 — obsolete FM routing removed.** §14 routing theme "FM-M3 review disposition (C-R8)" removed (superseded wording quoted in the §14 note). The C-R8 methodology review is complete; ECOS-D consumes the resulting methodology baseline rather than re-reviewing it.

**A-3 — baseline references completed.** DESIGN-02 (`trait-capability-domain-model.md`) and DESIGN-05 (`ecos-resolution-alignment-guide.md`) added alongside the referenced ADR set (§4, §6 items 1 and 3, §10 R-1/R-2), per the reconciliation §14 ECOS-D export row's consumed design artefacts.

**§9 precondition 5** is MET by the act itself (the charter evaluation was performed and dispositioned by AD-ECOS-D-CHARTER-01). Preconditions 6 (verbatim opening grant via `fugue-tranche-open`), 7 (debt-register §A1 disposition — not taken by this act; remains owed per the never-silently-carried rule) and 9 (P-S re-adoption decision) remain UNMET pending the opening event. The C-2 adoption decision (adopt / defer / re-scope / reject with recorded justification) was likewise not taken by this act, which reviewed the charter's consumption of it; it remains reserved to the opening.

Generation-time posture note: this file was generated DRAFT / NOT APPROVED at ECOS-C closure (2026-10-21); that posture is superseded by AD-ECOS-D-CHARTER-01. ECOS-D remains **NOT OPENED**.